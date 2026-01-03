"""
KIBO Requirements Auditor - Google Colab Backend
Flask REST API to run in Google Colab notebook
"""

from flask import Flask, request, jsonify
from flask_cors import CORS
from krr1 import KIBORequirementsAuditor, RISK_PROTOTYPES, RISK_CATEGORIES, get_risk_level
import json
from datetime import datetime
import io
import base64
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

app = Flask(__name__)
CORS(app)  # Enable CORS for GitHub Pages frontend

# Initialize the auditor (load models once at startup)
print("Initializing KIBO Requirements Auditor...")
auditor = KIBORequirementsAuditor(RISK_PROTOTYPES)
print("Auditor ready!")

def generate_heatmap_base64(results_data):
    """Generate a heatmap image from batch results and return as base64 string."""
    try:
        rows = []
        for i, result in enumerate(results_data):
            row = {'requirement': f'R{i+1}'}
            for k, v in result['scores'].items():
                row[k] = v
            rows.append(row)
        
        df = pd.DataFrame(rows)
        score_cols = [col for col in RISK_CATEGORIES if col in df.columns]
        if not score_cols:
            return None
        
        scores = df[score_cols].values
        fig, ax = plt.subplots(figsize=(14, max(6, len(df) * 0.5)))
        im = ax.imshow(scores, aspect="auto", cmap="coolwarm", vmin=0, vmax=1)
        plt.colorbar(im, ax=ax, label="Risk Score")
        
        col_labels = [col.replace("access_security", "SECURITY").replace("_", " ").title() for col in score_cols]
        ax.set_xticks(range(len(score_cols)))
        ax.set_xticklabels(col_labels, rotation=45, ha="right")
        ax.set_yticks(range(len(df)))
        ax.set_yticklabels(df["requirement"].tolist())
        
        for i in range(len(df)):
            for j in range(len(score_cols)):
                text = ax.text(j, i, f'{scores[i, j]:.2f}',
                             ha="center", va="center", color="black", fontsize=8)
        
        ax.set_title("Risk Assessment Heatmap", fontsize=14, fontweight='bold')
        plt.tight_layout()
        
        # Convert to base64
        buf = io.BytesIO()
        plt.savefig(buf, format='png', dpi=100, bbox_inches='tight')
        buf.seek(0)
        img_base64 = base64.b64encode(buf.read()).decode('utf-8')
        plt.close()
        
        return img_base64
    except Exception as e:
        print(f"Error generating heatmap: {e}")
        return None

@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint."""
    return jsonify({'status': 'healthy', 'auditor_ready': True})

@app.route('/assess', methods=['POST'])
def assess():
    """Assess a single requirement."""
    try:
        data = request.get_json()
        requirement = data.get('requirement', '').strip()
        
        if not requirement:
            return jsonify({'error': 'Requirement text is required'}), 400
        
        # Assess the requirement
        result = auditor.assess_requirement(requirement)
        
        # Get sprint readiness gate (includes COBIT alignment)
        gate = auditor.assess_for_sprint_readiness(requirement)
        
        # Format response
        response = {
            'requirement': requirement,
            'scores': result.scores,
            'overall_risk': result.overall,
            'overall_score': result.overall,  # Alias for compatibility
            'overall_risk_level': get_risk_level(result.overall),
            'confidence': result.confidence,
            'sprint_ready': bool(gate['sprint_ready']),
            'gate_decision': str(gate['gate_decision']),
            'gate_reason': str(gate.get('gate_reason', '')),
            'risk_levels': {k: get_risk_level(v) for k, v in result.scores.items()},
            'explanations': result.explanations,
            'mitigations': result.mitigations,
            'cobit_alignment': gate.get('cobit_alignment', {})
        }
        
        return jsonify(response)
    
    except Exception as e:
        return jsonify({'error': f'Assessment failed: {str(e)}'}), 500

@app.route('/assess_batch', methods=['POST'])
def assess_batch():
    """Assess multiple requirements."""
    try:
        data = request.get_json()
        requirements = data.get('requirements', [])
        
        if not requirements:
            return jsonify({'error': 'Requirements list is required'}), 400
        
        # Filter out empty requirements
        requirements = [r.strip() for r in requirements if r.strip()]
        
        if not requirements:
            return jsonify({'error': 'No valid requirements provided'}), 400
        
        # Assess batch
        results = auditor.assess_batch(requirements)
        
        # Format response
        response_data = []
        for result in results:
            # Get sprint readiness gate (includes COBIT alignment)
            gate = auditor.assess_for_sprint_readiness(result.requirement)
            
            # Extract COBIT alignment status (simplified format)
            cobit_alignment = {}
            if 'cobit_alignment' in gate:
                cobit_sigs = gate['cobit_alignment']
                # Convert detailed format to simple status format
                if isinstance(cobit_sigs, dict):
                    for obj, info in cobit_sigs.items():
                        if isinstance(info, dict):
                            cobit_alignment[obj] = info.get('status', 'OK')
                        else:
                            cobit_alignment[obj] = str(info)
            
            response_data.append({
                'requirement': result.requirement,
                'scores': result.scores,
                'overall_risk': result.overall,
                'overall_score': result.overall,  # Alias for compatibility
                'overall_risk_level': get_risk_level(result.overall),
                'confidence': result.confidence,
                'sprint_ready': bool(gate['sprint_ready']),
                'gate_decision': str(gate['gate_decision']),
                'gate_reason': str(gate.get('gate_reason', '')),
                'risk_levels': {k: get_risk_level(v) for k, v in result.scores.items()},
                'explanations': result.explanations,
                'mitigations': result.mitigations,
                'cobit_alignment': cobit_alignment
            })
        
        # Generate heatmap
        heatmap_base64 = generate_heatmap_base64(response_data)
        
        response = {
            'results': response_data,
            'count': len(response_data),
            'heatmap': heatmap_base64
        }
        
        return jsonify(response)
    
    except Exception as e:
        return jsonify({'error': f'Batch assessment failed: {str(e)}'}), 500

if __name__ == '__main__':
    # Run with ngrok or localtunnel for public access
    print("\n" + "="*60)
    print("KIBO Requirements Auditor - Colab Backend")
    print("="*60)
    print("\nTo expose this API publicly, use one of these methods:")
    print("\n1. Using ngrok:")
    print("   !pip install pyngrok")
    print("   from pyngrok import ngrok")
    print("   public_url = ngrok.connect(5000)")
    print("   print(f'Public URL: {public_url}')")
    print("\n2. Using localtunnel:")
    print("   !npm install -g localtunnel")
    print("   !lt --port 5000")
    print("\n3. Using flask-ngrok (easiest):")
    print("   !pip install flask-ngrok")
    print("   from flask_ngrok import run_with_ngrok")
    print("   run_with_ngrok(app)")
    print("\n" + "="*60 + "\n")
    
    app.run(host='0.0.0.0', port=5000, debug=False)

