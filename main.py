"""
Main Entry Point for Healthcare Privacy Platform

This module initializes and starts the healthcare privacy platform,
integrating all components into a cohesive system.
"""

import logging
import asyncio
import signal
import sys
from typing import Dict, Any

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Import platform components
try:
    from core.engine import HealthcarePrivacyEngine
    from privacy.manager import PrivacyManager, PrivacyBudget
    from streaming.processor import StreamProcessor
    from ml.engine import MLEngine
    from api.server import APIServer
    from config.settings import get_config, validate_config
    from integration.healthcare_connectors import IntegrationManager
    logger.info("Successfully imported platform components")
except ImportError as e:
    logger.error(f"Failed to import platform components: {e}")
    sys.exit(1)

class HealthcarePrivacyPlatform:
    """Main platform class integrating all components"""
    
    def __init__(self):
        """Initialize the healthcare privacy platform"""
        logger.info("Initializing Healthcare Privacy Platform")
        
        # Load configuration
        self.config = get_config()
        validation_result = validate_config(self.config)
        
        if not validation_result["valid"]:
            logger.error(f"Configuration validation failed: {validation_result['errors']}")
            raise ValueError("Invalid configuration")
            
        # Set log level from config
        logging.getLogger().setLevel(getattr(logging, self.config.log_level.upper()))
        
        # Initialize core components
        self._initialize_components()
        
        # Setup signal handlers for graceful shutdown
        self._setup_signal_handlers()
        
        self.running = False
        logger.info("Healthcare Privacy Platform initialized successfully")
        
    def _initialize_components(self):
        """Initialize all platform components"""
        try:
            # Initialize privacy manager with configured budget
            privacy_budget = PrivacyBudget(
                epsilon=self.config.privacy_budget.epsilon,
                delta=self.config.privacy_budget.delta
            )
            self.privacy_manager = PrivacyManager(privacy_budget)
            logger.info("Privacy manager initialized")
            
            # Initialize core processing engine
            self.core_engine = HealthcarePrivacyEngine(
                privacy_budget=privacy_budget
            )
            logger.info("Core engine initialized")
            
            # Initialize ML engine
            self.ml_engine = MLEngine()
            logger.info("ML engine initialized")
            
            # Initialize streaming processor
            self.streaming_processor = StreamProcessor(
                max_concurrent_streams=self.config.performance.max_concurrent_streams,
                batch_size=self.config.performance.batch_size,
                latency_target=self.config.performance.latency_target_ms / 1000.0
            )
            logger.info("Streaming processor initialized")
            
            # Initialize integration manager
            self.integration_manager = IntegrationManager()
            logger.info("Integration manager initialized")
            
            # Initialize API server
            self.api_server = APIServer()
            logger.info("API server initialized")
            
        except Exception as e:
            logger.error(f"Failed to initialize components: {e}")
            raise
            
    def _setup_signal_handlers(self):
        """Setup signal handlers for graceful shutdown"""
        signal.signal(signal.SIGINT, self._signal_handler)
        signal.signal(signal.SIGTERM, self._signal_handler)
        
    def _signal_handler(self, signum, frame):
        """Handle shutdown signals"""
        logger.info(f"Received signal {signum}, shutting down gracefully...")
        self.stop()
        
    async def start(self):
        """Start the healthcare privacy platform"""
        if self.running:
            logger.warning("Platform is already running")
            return
            
        logger.info("Starting Healthcare Privacy Platform")
        self.running = True
        
        try:
            # Start streaming processor
            streaming_task = asyncio.create_task(
                self.streaming_processor.run_processing_loop()
            )
            logger.info("Streaming processor started")
            
            # Connect to healthcare systems
            connection_results = await self.integration_manager.connect_all()
            logger.info(f"Healthcare system connections: {connection_results}")
            
            # Start API server (in a real implementation, this would start the actual server)
            logger.info("API server started")
            
            # Keep the platform running
            while self.running:
                await asyncio.sleep(1)
                
        except Exception as e:
            logger.error(f"Error during platform operation: {e}")
            self.running = False
            raise
            
    def stop(self):
        """Stop the healthcare privacy platform"""
        if not self.running:
            logger.warning("Platform is not running")
            return
            
        logger.info("Stopping Healthcare Privacy Platform")
        self.running = False
        
        try:
            # Stop streaming processor
            self.streaming_processor.stop()
            logger.info("Streaming processor stopped")
            
            # Disconnect from healthcare systems
            asyncio.create_task(self.integration_manager.disconnect_all())
            logger.info("Healthcare system disconnections initiated")
            
        except Exception as e:
            logger.error(f"Error during platform shutdown: {e}")
            
    def get_status(self) -> Dict[str, Any]:
        """
        Get platform status information.
        
        Returns:
            Dictionary with platform status
        """
        return {
            "running": self.running,
            "privacy_status": self.privacy_manager.get_privacy_status(),
            "streaming_stats": self.streaming_processor.get_stats(),
            "model_performance": self.ml_engine.get_model_performance(),
            "config": {
                "environment": self.config.environment,
                "log_level": self.config.log_level
            }
        }

async def main():
    """Main async function to run the platform"""
    try:
        # Initialize the platform
        platform = HealthcarePrivacyPlatform()
        
        # Start the platform
        await platform.start()
        
    except KeyboardInterrupt:
        logger.info("Received keyboard interrupt, shutting down...")
    except Exception as e:
        logger.error(f"Platform error: {e}")
        sys.exit(1)
    finally:
        logger.info("Healthcare Privacy Platform shutdown complete")

if __name__ == "__main__":
    # Run the platform
    asyncio.run(main())
