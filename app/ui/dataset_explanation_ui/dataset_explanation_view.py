import pandas as pd
import streamlit as st

from app.components.buttons import navigation_button
from app.ui.base_ui.base_view import BaseView


class DatasetExplanationView(BaseView):
    """View for the dataset explanation page."""

    def create_layout(self):
        """Creates the layout for the dataset explanation page."""
        super().create_layout()
        _, self.content_column, _ = st.columns([1, 6, 1])

    def display_dataset_file(self, file_content: str):
        """Displays the content of a documentation file of the demo dataset.

        Parameters
        ----------
        file_content : str
            The content of the documentation file.
        """
        with self.content_column:
            st.markdown(file_content)

    def display_process_steps(self, steps: list[tuple[str, str, pd.DataFrame]]):
        """Displays the steps of the demo dataset process, each with the wireframe of its screen
        and the resulting rows in the event log.

        Parameters
        ----------
        steps : list[tuple[str, str, pd.DataFrame]]
            The description, the path of the wireframe and the events of the example order of each step.
            The path and the events are None if they are not available.
        """
        with self.content_column:
            for description, wireframe_path, events in steps:
                st.markdown(description)
                if wireframe_path is not None:
                    st.image(wireframe_path)
                if events is not None and not events.empty:
                    st.write(
                        f"Resulting row(s) in the event log (example order {events['case_id'].iloc[0]}):"
                    )
                    st.dataframe(events, hide_index=True)

    def display_back_button(self):
        """Displays the back button to navigate back to the home page."""
        with self.content_column:
            navigation_button(
                "Back to Home Page",
                route="Home",
                type="secondary",
                width="stretch",
            )
