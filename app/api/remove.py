from flask import Blueprint, request, send_file, jsonify, current_app
from app.services.remover import remove_background_from_image
import uuid

remove_bp = Blueprint('remove_bp', __name__)

@remove_bp.route('/api/remove-background', methods=['POST'])
def remove_background_api():
    """
    API endpoint to remove the background from an uploaded image.
    """
    request_id = str(uuid.uuid4())
    current_app.logger.info(f"[{request_id}] Received request to remove background.")

    if 'file' not in request.files:
        current_app.logger.warning(f"[{request_id}] No file part in the request")
        return jsonify({'error': 'No file part in the request'}), 400
    
    file = request.files['file']
    
    if file.filename == '':
        current_app.logger.warning(f"[{request_id}] No selected file")
        return jsonify({'error': 'No selected file'}), 400
    
    if file:
        try:
            current_app.logger.info(f"[{request_id}] Processing file: {file.filename}")
            image_bytes = file.read()
            processed_image_stream = remove_background_from_image(image_bytes)
            current_app.logger.info(f"[{request_id}] Successfully processed image: {file.filename}")
            return send_file(processed_image_stream, mimetype='image/png')
        except Exception as e:
            current_app.logger.error(f"[{request_id}] Error processing image {file.filename}: {e}", exc_info=True)
            return jsonify({'error': 'Error processing image'}), 500
    
    current_app.logger.warning(f"[{request_id}] Invalid file provided.")
    return jsonify({'error': 'Invalid file'}), 400
