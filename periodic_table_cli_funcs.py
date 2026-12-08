"""مولّد تلقائياً — مكتبة periodic_table_cli لـ APL.

مكتبة periodic_table_cli للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية periodic_table_cli، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

PERIODIC_TABLE_CLI_FUNCS = {
    "بيريوديك_تابل_كلي_اب_اب": "periodic_table_cli.app.App",
    "بيريوديك_تابل_كلي_اب_اب_بدء": "periodic_table_cli.app.App.start",
    "بيريوديك_تابل_كلي_اب_اب_يكسيت": "periodic_table_cli.app.App.exit",
    "بيريوديك_تابل_كلي_اب_مفتاح_طبّق": "periodic_table_cli.app.KeyMap",
    "بيريوديك_تابل_كلي_اب_مينيموم_سوبورتيد_ديمينسيونس": "periodic_table_cli.app.MinimumSupportedDimensions",
    "بيريوديك_تابل_كلي_بيانات_بروسيسور_بوكس_تشاراكتيرس": "periodic_table_cli.data_processor.BoxCharacters",
    "بيريوديك_تابل_كلي_بيانات_بروسيسور_بيانات_بروسيسور": "periodic_table_cli.data_processor.DataProcessor",
    "بيريوديك_تابل_كلي_بيانات_بروسيسور_بيانات_بروسيسور_فورمات_بيانات": "periodic_table_cli.data_processor.DataProcessor.format_data",
    "بيريوديك_تابل_كلي_بيانات_بروسيسور_كولومن_عنصر": "periodic_table_cli.data_processor.ColumnItem",
    "بيريوديك_تابل_كلي_تشارت_بروسيسور_بوينت": "periodic_table_cli.chart_processor.Point",
    "بيريوديك_تابل_كلي_تشارت_بروسيسور_تشارت_بروسيسور": "periodic_table_cli.chart_processor.ChartProcessor",
    "بيريوديك_تابل_كلي_تشارت_بروسيسور_تشارت_بروسيسور_فورمات_تشارت": "periodic_table_cli.chart_processor.ChartProcessor.format_chart",
    "بيريوديك_تابل_كلي_تشارت_بروسيسور_ديمينسيونس": "periodic_table_cli.chart_processor.Dimensions",
    "بيريوديك_تابل_كلي_حالة_كونترولير_بانيل_إعداد": "periodic_table_cli.state_controller.PanelConfig",
    "بيريوديك_تابل_كلي_حالة_كونترولير_بانيل_عنصر": "periodic_table_cli.state_controller.PanelItem",
    "بيريوديك_تابل_كلي_حالة_كونترولير_بورد_عنصر_إعداد": "periodic_table_cli.state_controller.BoardItemConfig",
    "بيريوديك_تابل_كلي_حالة_كونترولير_حالة_كونترولير": "periodic_table_cli.state_controller.StateController",
    "بيريوديك_تابل_كلي_حالة_كونترولير_حالة_كونترولير_بروسيس_باكسباك": "periodic_table_cli.state_controller.StateController.process_backspace",
    "بيريوديك_تابل_كلي_حالة_كونترولير_حالة_كونترولير_بروسيس_باكسلاش": "periodic_table_cli.state_controller.StateController.process_backslash",
    "بيريوديك_تابل_كلي_حالة_كونترولير_حالة_كونترولير_بروسيس_دون": "periodic_table_cli.state_controller.StateController.process_down",
    "بيريوديك_تابل_كلي_حالة_كونترولير_حالة_كونترولير_بروسيس_سلاش": "periodic_table_cli.state_controller.StateController.process_slash",
    "بيريوديك_تابل_كلي_حالة_كونترولير_حالة_كونترولير_بروسيس_سيرتش_ينبوت": "periodic_table_cli.state_controller.StateController.process_search_input",
    "بيريوديك_تابل_كلي_حالة_كونترولير_حالة_كونترولير_بروسيس_وب": "periodic_table_cli.state_controller.StateController.process_up",
    "بيريوديك_تابل_كلي_حالة_كونترولير_حالة_كونترولير_بروسيس_يسار": "periodic_table_cli.state_controller.StateController.process_left",
    "بيريوديك_تابل_كلي_حالة_كونترولير_حالة_كونترولير_بروسيس_يمين": "periodic_table_cli.state_controller.StateController.process_right",
    "بيريوديك_تابل_كلي_حالة_كونترولير_حالة_كونترولير_بروسيس_ينتير": "periodic_table_cli.state_controller.StateController.process_enter",
    "بيريوديك_تابل_كلي_حالة_كونترولير_حالة_كونترولير_جلب_ريندير_إعداد": "periodic_table_cli.state_controller.StateController.get_render_config",
    "بيريوديك_تابل_كلي_حالة_كونترولير_حالة_كونترولير_ينيت_ميتير_إعداد": "periodic_table_cli.state_controller.StateController.init_meter_config",
    "بيريوديك_تابل_كلي_حالة_كونترولير_ديسبلي_موديس": "periodic_table_cli.state_controller.DisplayModes",
    "بيريوديك_تابل_كلي_حالة_كونترولير_ديسبلي_نمط": "periodic_table_cli.state_controller.DisplayMode",
    "بيريوديك_تابل_كلي_حالة_كونترولير_ريندير_إعداد": "periodic_table_cli.state_controller.RenderConfig",
    "بيريوديك_تابل_كلي_حالة_كونترولير_سيرتش_إعداد": "periodic_table_cli.state_controller.SearchConfig",
    "بيريوديك_تابل_كلي_حالة_كونترولير_سيليكت_موديس": "periodic_table_cli.state_controller.SelectModes",
    "بيريوديك_تابل_كلي_حالة_كونترولير_فوكوس_إعداد": "periodic_table_cli.state_controller.FocusConfig",
    "بيريوديك_تابل_كلي_حالة_كونترولير_قائمة_إعداد": "periodic_table_cli.state_controller.ListConfig",
    "بيريوديك_تابل_كلي_حالة_كونترولير_لياوت": "periodic_table_cli.state_controller.Layout",
    "بيريوديك_تابل_كلي_حالة_كونترولير_ميتير_عنصر": "periodic_table_cli.state_controller.MeterItem",
    "بيريوديك_تابل_كلي_حالة_كونترولير_يليمينت_عنصر": "periodic_table_cli.state_controller.ElementItem",
    "بيريوديك_تابل_كلي_داشبورد_أدنى_أقصى_كولورس": "periodic_table_cli.dashboard.MinMaxColors",
    "بيريوديك_تابل_كلي_داشبورد_بورد_عنصر": "periodic_table_cli.dashboard.BoardItem",
    "بيريوديك_تابل_كلي_داشبورد_بورد_عنصر_إعداد": "periodic_table_cli.dashboard.BoardItemConfig",
    "بيريوديك_تابل_كلي_داشبورد_بورد_عنصر_إعداد_امسح": "periodic_table_cli.dashboard.BoardItemConfig.clear",
    "بيريوديك_تابل_كلي_داشبورد_بوينت": "periodic_table_cli.dashboard.Point",
    "بيريوديك_تابل_كلي_داشبورد_بوينت_طول": "periodic_table_cli.dashboard.PointLength",
    "بيريوديك_تابل_كلي_داشبورد_بوينت_طول_كولور": "periodic_table_cli.dashboard.PointLengthColor",
    "بيريوديك_تابل_كلي_داشبورد_داشبورد": "periodic_table_cli.dashboard.Dashboard",
    "بيريوديك_تابل_كلي_داشبورد_داشبورد_جلب_رقم_من_أسطر": "periodic_table_cli.dashboard.Dashboard.get_number_of_lines",
    "بيريوديك_تابل_كلي_داشبورد_داشبورد_حدّث_سكرولينج_عند_ريسيز": "periodic_table_cli.dashboard.Dashboard.update_scrolling_on_resize",
    "بيريوديك_تابل_كلي_داشبورد_داشبورد_ريندير": "periodic_table_cli.dashboard.Dashboard.render",
    "بيريوديك_تابل_كلي_داشبورد_داشبورد_سكرول_دون": "periodic_table_cli.dashboard.Dashboard.scroll_down",
    "بيريوديك_تابل_كلي_داشبورد_داشبورد_سكرول_وب": "periodic_table_cli.dashboard.Dashboard.scroll_up",
    "بيريوديك_تابل_كلي_داشبورد_داشبورد_سكرول_يسار": "periodic_table_cli.dashboard.Dashboard.scroll_left",
    "بيريوديك_تابل_كلي_داشبورد_داشبورد_سكرول_يمين": "periodic_table_cli.dashboard.Dashboard.scroll_right",
    "بيريوديك_تابل_كلي_داشبورد_داشبورد_ضبط_نافذة": "periodic_table_cli.dashboard.Dashboard.set_window",
    "بيريوديك_تابل_كلي_داشبورد_كولور_إعداد": "periodic_table_cli.dashboard.ColorConfig",
    "بيريوديك_تابل_كلي_داشبورد_كولورس_إعداد": "periodic_table_cli.dashboard.ColorsConfig",
    "بيريوديك_تابل_كلي_رينديرير_رينديرير": "periodic_table_cli.renderer.Renderer",
    "بيريوديك_تابل_كلي_رينديرير_رينديرير_جينيرات_ستاندارد": "periodic_table_cli.renderer.Renderer.generate_standard",
    "بيريوديك_تابل_كلي_رينديرير_رينديرير_جينيرات_وبتيميزيد": "periodic_table_cli.renderer.Renderer.generate_optimized",
    "بيريوديك_تابل_كلي_سيرتش_بروسيسور_سيرتش_بروسيسور": "periodic_table_cli.search_processor.SearchProcessor",
    "بيريوديك_تابل_كلي_سيرتش_بروسيسور_سيرتش_بروسيسور_كويري": "periodic_table_cli.search_processor.SearchProcessor.query",
    "بيريوديك_تابل_كلي_سيرتش_بروسيسور_سيرتش_نتيجة": "periodic_table_cli.search_processor.SearchResult",
    "بيريوديك_تابل_كلي_سيرتش_بروسيسور_سيرتش_نتيجة_نوع": "periodic_table_cli.search_processor.SearchResultType",
    "بيريوديك_تابل_كلي_كلي_MODES": "periodic_table_cli.cli.MODES",
    "بيريوديك_تابل_كلي_كلي_اب_إعداد": "periodic_table_cli.cli.AppConfig",
    "بيريوديك_تابل_كلي_كلي_برينت_وساج": "periodic_table_cli.cli.print_usage",
    "بيريوديك_تابل_كلي_كلي_بيانات_إعداد": "periodic_table_cli.cli.DataConfig",
    "بيريوديك_تابل_كلي_كلي_تشارت_إعداد": "periodic_table_cli.cli.ChartConfig",
    "بيريوديك_تابل_كلي_كلي_جلب_أعلام": "periodic_table_cli.cli.get_flags",
    "بيريوديك_تابل_كلي_كلي_جلب_اتوميك_رقم": "periodic_table_cli.cli.get_atomic_number",
    "بيريوديك_تابل_كلي_كلي_جلب_اسم": "periodic_table_cli.cli.get_name",
    "بيريوديك_تابل_كلي_كلي_جلب_سيمبول": "periodic_table_cli.cli.get_symbol",
    "بيريوديك_تابل_كلي_كلي_جلب_فيرسيون": "periodic_table_cli.cli.get_version",
    "بيريوديك_تابل_كلي_كلي_جلب_نمط": "periodic_table_cli.cli.get_mode",
    "بيريوديك_تابل_كلي_كلي_حمّل_بيانات": "periodic_table_cli.cli.load_data",
    "بيريوديك_تابل_كلي_كلي_سيتوب_تيرمينال_كولورس": "periodic_table_cli.cli.setup_terminal_colors",
    "بيريوديك_تابل_كلي_كلي_مين": "periodic_table_cli.cli.main",
    "بيريوديك_تابل_كلي_كلي_هل_سمال": "periodic_table_cli.cli.is_small",
    "بيريوديك_تابل_كلي_كلي_هل_فيربوس": "periodic_table_cli.cli.is_verbose",
    "بيريوديك_تابل_كلي_كلي_هل_فيرسيون": "periodic_table_cli.cli.is_version",
    "بيريوديك_تابل_كلي_كلي_هل_هيلب": "periodic_table_cli.cli.is_help",
    "بيريوديك_تابل_كلي_كولورس_كولور": "periodic_table_cli.colors.Color",
    "بيريوديك_تابل_كلي_كولورس_كولورس": "periodic_table_cli.colors.Colors",
    "بيريوديك_تابل_كلي_كولورس_كولورس_جلب_كولور_زوج_يد": "periodic_table_cli.colors.Colors.get_color_pair_id",
    "بيريوديك_تابل_كلي_كولورس_كولورس_ينيت_كولورس": "periodic_table_cli.colors.Colors.init_colors",
    "بيريوديك_تابل_كلي_وتيلس_وتيلس": "periodic_table_cli.utils.Utils",
    "بيريوديك_تابل_كلي_وتيلس_وتيلس_بارس_رقم": "periodic_table_cli.utils.Utils.parse_number",
    "بيريوديك_تابل_كلي_وتيلس_وتيلس_جلب_أدنى_قيمة": "periodic_table_cli.utils.Utils.get_min_value",
    "بيريوديك_تابل_كلي_وتيلس_وتيلس_جلب_أقصى_قيمة": "periodic_table_cli.utils.Utils.get_max_value",
    "بيريوديك_تابل_كلي_وتيلس_وتيلس_جلب_بوكيت_قيمة": "periodic_table_cli.utils.Utils.get_bucket_value",
    "بيريوديك_تابل_كلي_وتيلس_وتيلس_جلب_شيلس": "periodic_table_cli.utils.Utils.get_shells",
    "بيريوديك_تابل_كلي_وتيلس_وتيلس_جلب_فاميليس": "periodic_table_cli.utils.Utils.get_families",
    "بيريوديك_تابل_كلي_وتيلس_وتيلس_جلب_قيم_فور_يليمينت_فيلد": "periodic_table_cli.utils.Utils.get_values_for_element_field",
    "بيريوديك_تابل_كلي_وتيلس_وتيلس_جلب_ميتير_قيمة": "periodic_table_cli.utils.Utils.get_meter_value",
    "بيريوديك_تابل_كلي_وتيلس_وتيلس_جلب_يليمينت_حسب_اتوميك_رقم": "periodic_table_cli.utils.Utils.get_element_by_atomic_number",
    "بيريوديك_تابل_كلي_وتيلس_وتيلس_جلب_يليمينت_حسب_اسم": "periodic_table_cli.utils.Utils.get_element_by_name",
    "بيريوديك_تابل_كلي_وتيلس_وتيلس_جلب_يليمينت_حسب_سيمبول": "periodic_table_cli.utils.Utils.get_element_by_symbol",
    "بيريوديك_تابل_كلي_وتيلس_وتيلس_جلب_يليمينتس": "periodic_table_cli.utils.Utils.get_elements",
    "بيريوديك_تابل_كلي_وتيلس_وتيلس_سلسلة_رتّب": "periodic_table_cli.utils.Utils.chain_sort",
    "بيريوديك_تابل_كلي_وتيلس_وتيلس_هل_بوتوم_سيكتيون": "periodic_table_cli.utils.Utils.is_bottom_section",
    "بيريوديك_تابل_كلي_وتيلس_وتيلس_هل_رقم": "periodic_table_cli.utils.Utils.is_number",
    "بيريوديك_تابل_كلي_وتيلس_وتيلس_هل_فاليد_اتوميك_رقم": "periodic_table_cli.utils.Utils.is_valid_atomic_number",
    "بيريوديك_تابل_كلي_وتيلس_وتيلس_هل_فاليد_يليمينت_اسم": "periodic_table_cli.utils.Utils.is_valid_element_name",
    "بيريوديك_تابل_كلي_وتيلس_وتيلس_هل_فاليد_يليمينت_سيمبول": "periodic_table_cli.utils.Utils.is_valid_element_symbol",
}

PERIODIC_TABLE_CLI_CONSTS = {
    "بيريوديك_تابل_كلي_اب_DEGUG_MODE": "periodic_table_cli.app.DEGUG_MODE",
    "بيريوديك_تابل_كلي_اب_مفتاح_طبّق_COMMA": "periodic_table_cli.app.KeyMap.COMMA",
    "بيريوديك_تابل_كلي_اب_مفتاح_طبّق_ENTER_CR": "periodic_table_cli.app.KeyMap.ENTER_CR",
    "بيريوديك_تابل_كلي_اب_مفتاح_طبّق_ENTER_LF": "periodic_table_cli.app.KeyMap.ENTER_LF",
    "بيريوديك_تابل_كلي_اب_مفتاح_طبّق_ESC": "periodic_table_cli.app.KeyMap.ESC",
    "بيريوديك_تابل_كلي_اب_مفتاح_طبّق_LEFT_كاروت": "periodic_table_cli.app.KeyMap.LEFT_CARROT",
    "بيريوديك_تابل_كلي_اب_مفتاح_طبّق_RIGHT_كاروت": "periodic_table_cli.app.KeyMap.RIGHT_CARROT",
    "بيريوديك_تابل_كلي_اب_مفتاح_طبّق_SLASH": "periodic_table_cli.app.KeyMap.SLASH",
    "بيريوديك_تابل_كلي_اب_مفتاح_طبّق_احذف": "periodic_table_cli.app.KeyMap.DELETE",
    "بيريوديك_تابل_كلي_اب_مفتاح_طبّق_باكسباك": "periodic_table_cli.app.KeyMap.BACKSPACE",
    "بيريوديك_تابل_كلي_اب_مفتاح_طبّق_باكسلاش": "periodic_table_cli.app.KeyMap.BACKSLASH",
    "بيريوديك_تابل_كلي_اب_مفتاح_طبّق_بيريود": "periodic_table_cli.app.KeyMap.PERIOD",
    "بيريوديك_تابل_كلي_اب_مينيموم_سوبورتيد_ديمينسيونس_ROWS": "periodic_table_cli.app.MinimumSupportedDimensions.ROWS",
    "بيريوديك_تابل_كلي_اب_مينيموم_سوبورتيد_ديمينسيونس_كولومنس": "periodic_table_cli.app.MinimumSupportedDimensions.COLUMNS",
    "بيريوديك_تابل_كلي_بيانات_بروسيسور_بوكس_تشاراكتيرس_CROSS": "periodic_table_cli.data_processor.BoxCharacters.CROSS",
    "بيريوديك_تابل_كلي_بيانات_بروسيسور_بوكس_تشاراكتيرس_فيرتيكال": "periodic_table_cli.data_processor.BoxCharacters.VERTICAL",
    "بيريوديك_تابل_كلي_بيانات_بروسيسور_بوكس_تشاراكتيرس_هوريزونتال": "periodic_table_cli.data_processor.BoxCharacters.HORIZONTAL",
    "بيريوديك_تابل_كلي_تابليس_بيريوديك_TABLE": "periodic_table_cli.tables.PERIODIC_TABLE",
    "بيريوديك_تابل_كلي_تابليس_بيريوديك_TABLE_SMALL": "periodic_table_cli.tables.PERIODIC_TABLE_SMALL",
    "بيريوديك_تابل_كلي_تابليس_داشبورد": "periodic_table_cli.tables.DASHBOARD",
    "بيريوديك_تابل_كلي_تشارت_بروسيسور_بيريوديك_TABLE": "periodic_table_cli.chart_processor.PERIODIC_TABLE",
    "بيريوديك_تابل_كلي_تشارت_بروسيسور_بيريوديك_TABLE_SMALL": "periodic_table_cli.chart_processor.PERIODIC_TABLE_SMALL",
    "بيريوديك_تابل_كلي_تشارت_بروسيسور_تشارت_بروسيسور_OFF": "periodic_table_cli.chart_processor.ChartProcessor.OFF",
    "بيريوديك_تابل_كلي_تشارت_بروسيسور_تشارت_بروسيسور_هيغليغت": "periodic_table_cli.chart_processor.ChartProcessor.HIGHLIGHT",
    "بيريوديك_تابل_كلي_حالة_كونترولير_سيليكت_موديس_SHELL": "periodic_table_cli.state_controller.SelectModes.SHELL",
    "بيريوديك_تابل_كلي_حالة_كونترولير_سيليكت_موديس_سيرتش": "periodic_table_cli.state_controller.SelectModes.SEARCH",
    "بيريوديك_تابل_كلي_حالة_كونترولير_سيليكت_موديس_فاميلي": "periodic_table_cli.state_controller.SelectModes.FAMILY",
    "بيريوديك_تابل_كلي_حالة_كونترولير_سيليكت_موديس_يليمينت": "periodic_table_cli.state_controller.SelectModes.ELEMENT",
    "بيريوديك_تابل_كلي_داشبورد_داشبورد_2": "periodic_table_cli.dashboard.DASHBOARD",
    "بيريوديك_تابل_كلي_داشبورد_داشبورد_فيرتيكال_RATIO": "periodic_table_cli.dashboard.Dashboard.VERTICAL_RATIO",
    "بيريوديك_تابل_كلي_داشبورد_داشبورد_هوريزونتال_RATIO": "periodic_table_cli.dashboard.Dashboard.HORIZONTAL_RATIO",
    "بيريوديك_تابل_كلي_داشبورد_داشبورد_يليمينت_WIDTH": "periodic_table_cli.dashboard.Dashboard.ELEMENT_WIDTH",
    "بيريوديك_تابل_كلي_داشبورد_داشبورد_يليمينت_هيغت": "periodic_table_cli.dashboard.Dashboard.ELEMENT_HEIGHT",
    "بيريوديك_تابل_كلي_سيرتش_بروسيسور_سيرتش_نتيجة_نوع_SHELL": "periodic_table_cli.search_processor.SearchResultType.SHELL",
    "بيريوديك_تابل_كلي_سيرتش_بروسيسور_سيرتش_نتيجة_نوع_فاميلي": "periodic_table_cli.search_processor.SearchResultType.FAMILY",
    "بيريوديك_تابل_كلي_سيرتش_بروسيسور_سيرتش_نتيجة_نوع_يليمينت": "periodic_table_cli.search_processor.SearchResultType.ELEMENT",
    "بيريوديك_تابل_كلي_كلي_DATA_FILE": "periodic_table_cli.cli.DATA_FILE",
    "بيريوديك_تابل_كلي_كلي_MODES_APP": "periodic_table_cli.cli.MODES.APP",
    "بيريوديك_تابل_كلي_كلي_MODES_CHART": "periodic_table_cli.cli.MODES.CHART",
    "بيريوديك_تابل_كلي_كلي_MODES_DATA": "periodic_table_cli.cli.MODES.DATA",
}

IMPORT_MODULES = ['periodic_table_cli', 'periodic_table_cli.app', 'periodic_table_cli.chart_processor', 'periodic_table_cli.cli', 'periodic_table_cli.colors', 'periodic_table_cli.dashboard', 'periodic_table_cli.data_processor', 'periodic_table_cli.renderer', 'periodic_table_cli.search_processor', 'periodic_table_cli.state_controller', 'periodic_table_cli.tables', 'periodic_table_cli.utils']
IMPORT_CHECK = r"(?<![\w.])(?:periodic_table_cli)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

PERIODIC_TABLE_CLI_HELP = [
    "# periodic_table_cli - مكتبة periodic_table_cli للغة APL",
]

_PERIODIC_TABLE_CLI_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _periodic_table_cli_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in PERIODIC_TABLE_CLI_CONSTS:
        return PERIODIC_TABLE_CLI_CONSTS[word]
    if word in PERIODIC_TABLE_CLI_FUNCS:
        return PERIODIC_TABLE_CLI_FUNCS[word] + (open_paren or "")
    return match.group(0)


def PERIODIC_TABLE_CLI_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _PERIODIC_TABLE_CLI_TOKEN.sub(_periodic_table_cli_replace, text)
