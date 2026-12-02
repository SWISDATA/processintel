import os
import pandas as pd

from app.config import (
    demo_dataset_description_path,
    demo_dataset_exploration_path,
    demo_dataset_path,
    demo_dataset_process_steps,
    demo_dataset_statistics_path,
)
from app.io_operations.import_operations import ImportOperations
from app.logger import get_logger
from app.ui.base_ui.base_controller import BaseController


class DatasetExplanationController(BaseController):
    """Controller for the dataset explanation page."""

    def __init__(self, views=None, import_model=None):
        """Initializes the controller for the dataset explanation page.

        Parameters
        ----------
        views : List[BaseView] | BaseView, optional
            The views for the dataset explanation page. If None is passed, the default view is used, by default None
        import_model : ImportOperations, optional
            The import operations model for reading files. If None is passed, a new instance is created, by default None
        """

        if views is None:
            from app.ui.dataset_explanation_ui.dataset_explanation_view import (
                DatasetExplanationView,
            )

            views = [DatasetExplanationView()]

        if import_model is None:
            import_model = ImportOperations()

        self.import_model = import_model
        super().__init__(views)

        self.logger = get_logger("DatasetExplanationController")

    def get_page_title(self) -> str:
        """Returns the page title. Here a title is not needed as the title is written in the markdown file.

        Returns
        -------
        str
            The page title. In this case, an empty string is returned.
        """
        return ""

    def read_dataset_file(self, file_path: str) -> str:
        """Reads the content of a documentation file of the demo dataset.
        An empty string is returned if the file does not exist.

        Parameters
        ----------
        file_path : str
            Path to the documentation file of the demo dataset.

        Returns
        -------
        str
            The content of the documentation file.
        """
        try:
            return self.import_model.read_file(file_path)
        except FileNotFoundError as e:
            self.logger.exception(e)
            return ""

    def read_process_steps(self) -> list[tuple[str, str, pd.DataFrame]]:
        """Reads the steps of the demo dataset process. The wireframe of a step is None if the image does not exist.
        The events of a step are the rows of its example order in the demo dataset.

        Returns
        -------
        list[tuple[str, str, pd.DataFrame]]
            The description, the path of the wireframe and the events of the example order of each step.
        """
        try:
            df = self.import_model.read_csv(demo_dataset_path, ",")
        except Exception as e:
            self.logger.exception(e)
            df = None

        steps = []
        for (
            description_path,
            wireframe_path,
            case_id,
            activities,
        ) in demo_dataset_process_steps:
            description = self.read_dataset_file(description_path)
            if not os.path.exists(wireframe_path):
                wireframe_path = None
            events = None
            if df is not None:
                events = df[
                    (df["case_id"] == case_id) & df["activity"].isin(activities)
                ]
            steps.append((description, wireframe_path, events))
        return steps

    def run(self, selected_view, index):
        """Runs the controller. It reads the documentation files of the demo dataset and displays them in the view.

        Parameters
        ----------
        selected_view : BaseView
            The selected view.
        index : int
            The index of the selected view in the views list.
        """
        self.selected_view = selected_view
        selected_view.display_back_button()
        selected_view.display_dataset_file(
            self.read_dataset_file(demo_dataset_description_path)
        )
        selected_view.display_process_steps(self.read_process_steps())
        selected_view.display_dataset_file(
            self.read_dataset_file(demo_dataset_statistics_path)
        )
        selected_view.display_dataset_file(
            self.read_dataset_file(demo_dataset_exploration_path)
        )
