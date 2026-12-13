
import streamlit as st
from supabase import create_client, Client

@st.cache_resource
def initialize_supabase() -> Client:
    """Initialize and cache the Supabase connection."""

    supabase_url = st.secrets["SUPABASE_URL"]
    supabase_key = st.secrets["SUPABASE_KEY"]

    client = create_client(
        supabase_url,
        supabase_key
    )

    return client


def get_supabase():
    """Return the Supabase client."""
    return initialize_supabase()
