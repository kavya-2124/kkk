# Flickr8K Image Captioning using CNNs+LSTMs (Streamlit App)

This is a Streamlit web app for image captioning on the Flickr8k dataset using a trained CNN+LSTM model.

## Dataset Used

This project uses the **Flickr8k dataset**, which contains 8,000 images and corresponding captions.  
The dataset was downloaded from the following sources:

- [Flickr8k Dataset on Kaggle](https://www.kaggle.com/datasets/adityajn105/flickr8k)
- [Flickr8k Official Dataset by Jason Brownlee](https://github.com/jbrownlee/Datasets)

Please make sure to download the images and captions files from one of these sources and place them in the following folders:

- Images: `data/Flickr8k_images/`
- Captions file: `data/Flickr8k_text/`

## How to Use

1. Download the Flickr8k dataset (images + captions) from the links above.
2. Place images in `data/Flickr8k_images/`.
3. Place captions file in `data/Flickr8k_text/`.
4. Add your trained model and model loading/inference code in `app.py` (replace the mock `generate_caption` function).
5. Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```
6. Run the app:
    ```bash
    streamlit run app.py
    ```

## Deployment

Deploy easily on [Streamlit Cloud](https://streamlit.io/cloud) or any cloud VM.

## License

This project and the included code are provided under the MIT License.  
Please check the Flickr8k dataset license for data usage terms.