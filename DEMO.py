"""
Demonstration Script for Healthcare Privacy Platform

This script demonstrates the core functionality of the Enterprise Healthcare
Privacy Intelligence Platform.
"""

import logging
from typing import List, Dict

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def demonstrate_platform():
    """Demonstrate the healthcare privacy platform functionality"""
    print("=" * 60)
    print("Enterprise Healthcare Privacy Intelligence Platform")
    print("=" * 60)
    
    # Import platform components
    from core.engine import HealthcarePrivacyEngine
    from privacy.manager import PrivacyBudget
    from ml.engine import MLEngine
    from streaming.processor import StreamProcessor
    
    print("\n1. Initializing Platform Components")
    print("-" * 40)
    
    # Initialize privacy budget
    budget = PrivacyBudget(epsilon=1.0, delta=1e-5)
    print(f"   Privacy budget initialized: ε={budget.epsilon}, δ={budget.delta}")
    
    # Initialize core engine
    engine = HealthcarePrivacyEngine(budget)
    print("   Core processing engine initialized")
    
    # Initialize ML engine
    ml_engine = MLEngine()
    print("   ML engine initialized")
    
    # Initialize streaming processor
    stream_processor = StreamProcessor()
    print("   Streaming processor initialized")
    
    print("\n2. Processing Sample Healthcare Data")
    print("-" * 40)
    
    # Sample healthcare data
    sample_data = [
        {
            "type": "clinical_note",
            "data": "Patient John Smith, DOB: 03/15/1975, visited clinic on 08/20/2025. Diagnosis: Diabetes Mellitus Type 2. Prescribed medication: Metformin 500mg twice daily. SSN: 123-45-6789. Contact: john.smith@email.com, Phone: 555-123-4567.",
            "modality": "text"
        },
        {
            "type": "radiology_report",
            "data": "MRI Report for Patient ID: MR987654321. Patient Jane Doe, DOB 12/05/1980. Scan performed on 08/19/2025. Findings: Normal brain MRI with no acute abnormalities. Radiologist: Dr. Sarah Johnson, NPI: 1234567890.",
            "modality": "text"
        },
        {
            "type": "audio_transcription",
            "data": b"simulated_audio_data",  # In practice, this would be actual audio bytes
            "modality": "audio"
        }
    ]
    
    # Process each data sample
    for i, sample in enumerate(sample_data, 1):
        print(f"\n   Processing {sample['type']} (Sample {i}):")
        
        if sample['modality'] == 'text':
            # Process with core engine
            result = engine.process_data(sample['data'], sample['modality'])
            print(f"     Entities detected: {len(result.detected_entities)}")
            print(f"     Processing time: {result.processing_time:.4f}s")
            print(f"     Redacted text: {result.redacted_data}")
            
            # Process with ML engine for comparison
            ml_result = ml_engine.process_data(sample['data'], sample['modality'])
            print(f"     ML engine detected: {len(ml_result.entities)} entities")
            
        elif sample['modality'] == 'audio':
            # Process audio data
            ml_result = ml_engine.process_data(sample['data'], sample['modality'])
            print(f"     Audio transcription entities: {len(ml_result.entities)}")
    
    print("\n3. Privacy and Compliance Features")
    print("-" * 40)
    
    # Check privacy status
    privacy_status = engine.get_privacy_status()
    print(f"   Privacy budget status:")
    print(f"     Total: ε={privacy_status['budget']['total']['epsilon']}, δ={privacy_status['budget']['total']['delta']}")
    print(f"     Consumed: ε={privacy_status['budget']['consumed']['epsilon']}, δ={privacy_status['budget']['consumed']['delta']}")
    
    # Check compliance status
    compliance = privacy_status['compliance']
    print(f"   Compliance regulations: {', '.join(compliance['regulations'])}")
    print(f"   Audit events logged: {compliance['total_events']}")
    
    print("\n4. Streaming Processor Status")
    print("-" * 40)
    
    # Check streaming processor status
    stream_stats = stream_processor.get_stats()
    print(f"   Active streams: {stream_stats['active_streams']}")
    print(f"   Processed events: {stream_stats['processed_events']}")
    print(f"   Average latency: {stream_stats['avg_latency']:.4f}s")
    
    print("\n5. Pseudonymization Demonstration")
    print("-" * 40)
    
    # Demonstrate pseudonymization consistency
    from privacy.manager import PrivacyManager
    privacy_manager = PrivacyManager(budget)
    
    patient_name = "John Smith"
    context = {"hospital": "General Hospital", "department": "Cardiology"}
    
    # Generate pseudonym multiple times
    pseudonyms = []
    for i in range(3):
        pseudonym = privacy_manager.pseudonymization.pseudonymize(
            patient_name, "NAME", context
        )
        pseudonyms.append(pseudonym)
        print(f"   Pseudonym generation {i+1}: {pseudonym}")
    
    # Check consistency
    consistent = all(p == pseudonyms[0] for p in pseudonyms)
    print(f"   Pseudonym consistency: {'PASS' if consistent else 'FAIL'}")
    
    print("\n" + "=" * 60)
    print("Demonstration Complete - All Systems Operational")
    print("=" * 60)

if __name__ == "__main__":
    try:
        demonstrate_platform()
    except Exception as e:
        logger.error(f"Demonstration failed: {e}")
        print(f"Error: {e}")
