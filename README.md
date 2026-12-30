# MYR / EUR Converter

A minimal Streamlit app that converts Malaysian ringgit (MYR) to euros (EUR) and back, using an up-to-date daily exchange rate.

## Installation

```bash
pip install -r requirements.txt
```

## Usage

```bash
streamlit run convertisseur.py
```

Choose the conversion direction and enter an amount.

## Exchange rate

Rates come from the [Frankfurter API](https://frankfurter.dev) (no API key required) and are cached for one hour. They are daily reference rates, not real-time quotes: banks and exchange offices will apply different rates.

## Note

The app interface is in French.
