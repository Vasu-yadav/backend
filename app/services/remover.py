from rembg import remove
import io
from flask import current_app

def remove_background_from_image(image_bytes):
    """
    Removes the background from an image.

    :param image_bytes: The input image as bytes.
    :return: The processed image as a BytesIO stream.
    """
    current_app.logger.info("Starting background removal process.")
    
    input_stream = io.BytesIO(image_bytes)
    
    # Process the image to remove the background
    current_app.logger.info("Calling rembg.remove to process the image.")
    output_image_bytes = remove(input_stream.read())
    current_app.logger.info("Background removal complete.")
    
    # Create a BytesIO stream for the output image
    output_stream = io.BytesIO(output_image_bytes)
    output_stream.seek(0)
    
    current_app.logger.info("Returning processed image stream.")
    return output_stream
