"""مولّد تلقائياً — مكتبة viztracer لـ APL.

تتبع وتصور التنفيذ.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية viztracer، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

VIZTRACER_FUNCS = {
    "فيز_تريسر_اتاتش_إيقاف_اتاتش": "viztracer.attach.stop_attach",
    "فيز_تريسر_اتاتش_اتاتش_ستاتوس": "viztracer.attach.AttachStatus",
    "فيز_تريسر_اتاتش_بدء_اتاتش": "viztracer.attach.start_attach",
    "فيز_تريسر_اتاتش_بروسيس_أضف_كود_إلى_بيثون_بروسيس_تيست": "viztracer.attach_process.add_code_to_python_process.test",
    "فيز_تريسر_اتاتش_بروسيس_أضف_كود_إلى_بيثون_بروسيس_جد_هيلبير_سكريبت": "viztracer.attach_process.add_code_to_python_process.find_helper_script",
    "فيز_تريسر_اتاتش_بروسيس_أضف_كود_إلى_بيثون_بروسيس_جلب_تارجيت_فيلينام": "viztracer.attach_process.add_code_to_python_process.get_target_filename",
    "فيز_تريسر_اتاتش_بروسيس_أضف_كود_إلى_بيثون_بروسيس_شغّل_بيثون_كود_لينوكس": "viztracer.attach_process.add_code_to_python_process.run_python_code_linux",
    "فيز_تريسر_اتاتش_بروسيس_أضف_كود_إلى_بيثون_بروسيس_شغّل_بيثون_كود_ماك": "viztracer.attach_process.add_code_to_python_process.run_python_code_mac",
    "فيز_تريسر_اتاتش_بروسيس_أضف_كود_إلى_بيثون_بروسيس_شغّل_بيثون_كود_نوافذ": "viztracer.attach_process.add_code_to_python_process.run_python_code_windows",
    "فيز_تريسر_اتاتش_بروسيس_أضف_كود_إلى_بيثون_بروسيس_مين": "viztracer.attach_process.add_code_to_python_process.main",
    "فيز_تريسر_اتاتش_بروسيس_أضف_كود_إلى_بيثون_بروسيس_يس_بيثون_64_بيت": "viztracer.attach_process.add_code_to_python_process.is_python_64bit",
    "فيز_تريسر_اتاتش_ونينستال_اتاتش": "viztracer.attach.uninstall_attach",
    "فيز_تريسر_باتش_باتش_سباونيد_بروسيس": "viztracer.patch.patch_spawned_process",
    "فيز_تريسر_باتش_باتش_سوبروسيس": "viztracer.patch.patch_subprocess",
    "فيز_تريسر_باتش_باتش_مولتيبروسيسينج": "viztracer.patch.patch_multiprocessing",
    "فيز_تريسر_باتش_سباون_بروسيس": "viztracer.patch.SpawnProcess",
    "فيز_تريسر_باتش_سباون_بروسيس_شغّل": "viztracer.patch.SpawnProcess.run",
    "فيز_تريسر_باتش_صفّي_ارجس": "viztracer.patch.filter_args",
    "فيز_تريسر_باتش_ينستال_كل_هوكس": "viztracer.patch.install_all_hooks",
    "فيز_تريسر_ريبورت_بويلدير_جلب_جسون": "viztracer.report_builder.get_json",
    "فيز_تريسر_ريبورت_بويلدير_ريبورت_بويلدير": "viztracer.report_builder.ReportBuilder",
    "فيز_تريسر_ريبورت_بويلدير_ريبورت_بويلدير_اليجن_يفينتس": "viztracer.report_builder.ReportBuilder.align_events",
    "فيز_تريسر_ريبورت_بويلدير_ريبورت_بويلدير_بريبار_جسون": "viztracer.report_builder.ReportBuilder.prepare_json",
    "فيز_تريسر_ريبورت_بويلدير_ريبورت_بويلدير_برينت_ميساجيس": "viztracer.report_builder.ReportBuilder.print_messages",
    "فيز_تريسر_ريبورت_بويلدير_ريبورت_بويلدير_جلب_ساورك_فروم_فيلينام": "viztracer.report_builder.ReportBuilder.get_source_from_filename",
    "فيز_تريسر_ريبورت_بويلدير_ريبورت_بويلدير_جينيرات_ريبورت": "viztracer.report_builder.ReportBuilder.generate_report",
    "فيز_تريسر_ريبورت_بويلدير_ريبورت_بويلدير_حمّل_جسونس": "viztracer.report_builder.ReportBuilder.load_jsons",
    "فيز_تريسر_ريبورت_بويلدير_ريبورت_بويلدير_ساف": "viztracer.report_builder.ReportBuilder.save",
    "فيز_تريسر_ريبورت_بويلدير_ريبورت_بويلدير_كومبين_جسون": "viztracer.report_builder.ReportBuilder.combine_json",
    "فيز_تريسر_سيلماجيك_حمّل_يبيثون_يكستينسيون": "viztracer.cellmagic.load_ipython_extension",
    "فيز_تريسر_فكومبريسور_ديكومبريس": "viztracer.vcompressor.decompress",
    "فيز_تريسر_فكومبريسور_كومبريس": "viztracer.vcompressor.compress",
    "فيز_تريسر_فونكتري_فونك_تري": "viztracer.functree.FuncTree",
    "فيز_تريسر_فونكتري_فونك_تري_أضف_يفينت": "viztracer.functree.FuncTree.add_event",
    "فيز_تريسر_فونكتري_فونك_تري_أول_تس": "viztracer.functree.FuncTree.first_ts",
    "فيز_تريسر_فونكتري_فونك_تري_أول_نود": "viztracer.functree.FuncTree.first_node",
    "فيز_تريسر_فونكتري_فونك_تري_نود": "viztracer.functree.FuncTreeNode",
    "فيز_تريسر_فونكتري_فونك_تري_نود_ادوبت": "viztracer.functree.FuncTreeNode.adopt",
    "فيز_تريسر_فونكتري_فونك_تري_نود_حسب_تيميستامب": "viztracer.functree.FuncTree.node_by_timestamp",
    "فيز_تريسر_فونكتري_فونك_تري_نود_يس_انسيستور": "viztracer.functree.FuncTreeNode.is_ancestor",
    "فيز_تريسر_فونكتري_فونك_تري_نود_يس_سام": "viztracer.functree.FuncTreeNode.is_same",
    "فيز_تريسر_فونكتري_فونك_تري_نورماليز": "viztracer.functree.FuncTree.normalize",
    "فيز_تريسر_فونكتري_فونك_تري_يس_سام": "viztracer.functree.FuncTree.is_same",
    "فيز_تريسر_فونكتري_فونك_تري_ينوردير_ترافيرس": "viztracer.functree.FuncTree.inorder_traverse",
    "فيز_تريسر_فيزبلوجين_فيز_بلوجين_أساس": "viztracer.vizplugin.VizPluginBase",
    "فيز_تريسر_فيزبلوجين_فيز_بلوجين_أساس_سوبورت_فيرسيون": "viztracer.vizplugin.VizPluginBase.support_version",
    "فيز_تريسر_فيزبلوجين_فيز_بلوجين_أساس_ميساج": "viztracer.vizplugin.VizPluginBase.message",
    "فيز_تريسر_فيزبلوجين_فيز_بلوجين_خطأ": "viztracer.vizplugin.VizPluginError",
    "فيز_تريسر_فيزبلوجين_فيز_بلوجين_ماناجير": "viztracer.vizplugin.VizPluginManager",
    "فيز_تريسر_فيزبلوجين_فيز_بلوجين_ماناجير_اسيرت_سوكسيس": "viztracer.vizplugin.VizPluginManager.assert_success",
    "فيز_تريسر_فيزبلوجين_فيز_بلوجين_ماناجير_تيرمينات": "viztracer.vizplugin.VizPluginManager.terminate",
    "فيز_تريسر_فيزبلوجين_فيز_بلوجين_ماناجير_ريسولف": "viztracer.vizplugin.VizPluginManager.resolve",
    "فيز_تريسر_فيزبلوجين_فيز_بلوجين_ماناجير_كوماند": "viztracer.vizplugin.VizPluginManager.command",
    "فيز_تريسر_فيزبلوجين_فيز_بلوجين_ماناجير_يفينت": "viztracer.vizplugin.VizPluginManager.event",
    "فيز_تريسر_فيزتراسير_جلب_تراسير": "viztracer.viztracer.get_tracer",
    "فيز_تريسر_فيزتراسير_فيز_تراسير": "viztracer.viztracer.VizTracer",
    "فيز_تريسر_فيزتراسير_فيز_تراسير_أضف_جارباج_كوليكتيون": "viztracer.viztracer.VizTracer.add_garbage_collection",
    "فيز_تريسر_فيزتراسير_فيز_تراسير_أضف_فاريابل": "viztracer.viztracer.VizTracer.add_variable",
    "فيز_تريسر_فيزتراسير_فيز_تراسير_أضف_فونك_يكسيك": "viztracer.viztracer.VizTracer.add_func_exec",
    "فيز_تريسر_فيزتراسير_فيز_تراسير_إيقاف": "viztracer.viztracer.VizTracer.stop",
    "فيز_تريسر_فيزتراسير_فيز_تراسير_بارس": "viztracer.viztracer.VizTracer.parse",
    "فيز_تريسر_فيزتراسير_فيز_تراسير_بدء": "viztracer.viztracer.VizTracer.start",
    "فيز_تريسر_فيزتراسير_فيز_تراسير_تيرمينات": "viztracer.viztracer.VizTracer.terminate",
    "فيز_تريسر_فيزتراسير_فيز_تراسير_ريجيستير_جلوبال": "viztracer.viztracer.VizTracer.register_global",
    "فيز_تريسر_فيزتراسير_فيز_تراسير_ريجيستير_يكسيت": "viztracer.viztracer.VizTracer.register_exit",
    "فيز_تريسر_فيزتراسير_فيز_تراسير_ريستور_برينت": "viztracer.viztracer.VizTracer.restore_print",
    "فيز_تريسر_فيزتراسير_فيز_تراسير_ساف": "viztracer.viztracer.VizTracer.save",
    "فيز_تريسر_فيزتراسير_فيز_تراسير_سجل_فار": "viztracer.viztracer.VizTracer.log_var",
    "فيز_تريسر_فيزتراسير_فيز_تراسير_سجل_يفينت": "viztracer.viztracer.VizTracer.log_event",
    "فيز_تريسر_فيزتراسير_فيز_تراسير_سجل_ينستانت": "viztracer.viztracer.VizTracer.log_instant",
    "فيز_تريسر_فيزتراسير_فيز_تراسير_شغّل": "viztracer.viztracer.VizTracer.run",
    "فيز_تريسر_فيزتراسير_فيز_تراسير_شيلد_يجنور": "viztracer.viztracer.VizTracer.shield_ignore",
    "فيز_تريسر_فيزتراسير_فيز_تراسير_ضبط_افتيرفورك": "viztracer.viztracer.VizTracer.set_afterfork",
    "فيز_تريسر_فيزتراسير_فيز_تراسير_فورك_ساف": "viztracer.viztracer.VizTracer.fork_save",
    "فيز_تريسر_فيزتراسير_فيز_تراسير_لابيل_ملف_إلى_اكتب": "viztracer.viztracer.VizTracer.label_file_to_write",
    "فيز_تريسر_فيزتراسير_فيز_تراسير_وفيرلود_برينت": "viztracer.viztracer.VizTracer.overload_print",
    "فيز_تريسر_فيزتراسير_فيز_تراسير_يكسيت_راوتين": "viztracer.viztracer.VizTracer.exit_routine",
    "فيز_تريسر_فيزتراسير_فيز_تراسير_ينابل_ثريد_تراسينج": "viztracer.viztracer.VizTracer.enable_thread_tracing",
    "فيز_تريسر_فيزتراسير_فيز_تراسير_ينستال": "viztracer.viztracer.VizTracer.install",
    "فيز_تريسر_فيزكاونتير_فيز_كاونتير": "viztracer.vizcounter.VizCounter",
    "فيز_تريسر_فيزلوجينج_فيز_تسجيل_هاندلير": "viztracer.vizlogging.VizLoggingHandler",
    "فيز_تريسر_فيزلوجينج_فيز_تسجيل_هاندلير_ضبط_تراسير": "viztracer.vizlogging.VizLoggingHandler.setTracer",
    "فيز_تريسر_فيزلوجينج_فيز_تسجيل_هاندلير_يميت": "viztracer.vizlogging.VizLoggingHandler.emit",
    "فيز_تريسر_فيزوبجيكت_فيز_وبجيكت": "viztracer.vizobject.VizObject",
    "فيز_تريسر_فيزيفينت_فيز_يفينت": "viztracer.vizevent.VizEvent",
    "فيز_تريسر_فيوير_بيرفيتو_هاندلير": "viztracer.viewer.PerfettoHandler",
    "فيز_تريسر_فيوير_بيرفيتو_هاندلير_دو_GET": "viztracer.viewer.PerfettoHandler.do_GET",
    "فيز_تريسر_فيوير_تشدير_تيمب": "viztracer.viewer.chdir_temp",
    "فيز_تريسر_فيوير_ديريكتوري_فيوير": "viztracer.viewer.DirectoryViewer",
    "فيز_تريسر_فيوير_ديريكتوري_فيوير_إنشاء_سيرفير": "viztracer.viewer.DirectoryViewer.create_server",
    "فيز_تريسر_فيوير_ديريكتوري_فيوير_جلب_لينك": "viztracer.viewer.DirectoryViewer.get_link",
    "فيز_تريسر_فيوير_ديريكتوري_فيوير_شغّل": "viztracer.viewer.DirectoryViewer.run",
    "فيز_تريسر_فيوير_ديريكتوري_فيوير_كلين_سيرفيرس": "viztracer.viewer.DirectoryViewer.clean_servers",
    "فيز_تريسر_فيوير_ديريكتوري_هاندلير": "viztracer.viewer.DirectoryHandler",
    "فيز_تريسر_فيوير_ديريكتوري_هاندلير_دو_GET": "viztracer.viewer.DirectoryHandler.do_GET",
    "فيز_تريسر_فيوير_ديريكتوري_هاندلير_سيند_رأس": "viztracer.viewer.DirectoryHandler.send_head",
    "فيز_تريسر_فيوير_ديريكتوري_هاندلير_قائمة_ديريكتوري": "viztracer.viewer.DirectoryHandler.list_directory",
    "فيز_تريسر_فيوير_سيرفير_ثريد": "viztracer.viewer.ServerThread",
    "فيز_تريسر_فيوير_سيرفير_ثريد_شغّل": "viztracer.viewer.ServerThread.run",
    "فيز_تريسر_فيوير_سيرفير_ثريد_عرض": "viztracer.viewer.ServerThread.view",
    "فيز_تريسر_فيوير_سيرفير_ثريد_نوتيفي_اكتيف": "viztracer.viewer.ServerThread.notify_active",
    "فيز_تريسر_فيوير_سيرفير_ثريد_يس_بورت_ين_وس": "viztracer.viewer.ServerThread.is_port_in_use",
    "فيز_تريسر_فيوير_فيز_فيوير_TCP_سيرفير": "viztracer.viewer.VizViewerTCPServer",
    "فيز_تريسر_فيوير_فيز_فيوير_TCP_سيرفير_هاندل_مهلة": "viztracer.viewer.VizViewerTCPServer.handle_timeout",
    "فيز_تريسر_فيوير_فيوير_مين": "viztracer.viewer.viewer_main",
    "فيز_تريسر_فيوير_هتب_هاندلير": "viztracer.viewer.HttpHandler",
    "فيز_تريسر_فيوير_هتب_هاندلير_سجل_ميساج": "viztracer.viewer.HttpHandler.log_message",
    "فيز_تريسر_فيوير_هتب_هاندلير_نهاية_هيديرس": "viztracer.viewer.HttpHandler.end_headers",
    "فيز_تريسر_فيوير_هتمل_هاندلير": "viztracer.viewer.HtmlHandler",
    "فيز_تريسر_فيوير_هتمل_هاندلير_دو_GET": "viztracer.viewer.HtmlHandler.do_GET",
    "فيز_تريسر_فيوير_يكستيرنال_بروسيسور_بروسيس": "viztracer.viewer.ExternalProcessorProcess",
    "فيز_تريسر_فيوير_يكستيرنال_بروسيسور_بروسيس_إيقاف": "viztracer.viewer.ExternalProcessorProcess.stop",
    "فيز_تريسر_فيوير_يكستيرنال_بروسيسور_هاندلير": "viztracer.viewer.ExternalProcessorHandler",
    "فيز_تريسر_فيوير_يكستيرنال_بروسيسور_هاندلير_دو_GET": "viztracer.viewer.ExternalProcessorHandler.do_GET",
    "فيز_تريسر_كود_مونكي_است_ترانسفورمير": "viztracer.code_monkey.AstTransformer",
    "فيز_تريسر_كود_مونكي_است_ترانسفورمير_انسخ_نود_ويث_حمّل": "viztracer.code_monkey.AstTransformer.copy_node_with_load",
    "فيز_تريسر_كود_مونكي_است_ترانسفورمير_جلب_أضف_فاريابل_نود": "viztracer.code_monkey.AstTransformer.get_add_variable_node",
    "فيز_تريسر_كود_مونكي_است_ترانسفورمير_جلب_أضف_فونك_يكسيك_نود": "viztracer.code_monkey.AstTransformer.get_add_func_exec_node",
    "فيز_تريسر_كود_مونكي_است_ترانسفورمير_جلب_اسيجن_تارجيتس": "viztracer.code_monkey.AstTransformer.get_assign_targets",
    "فيز_تريسر_كود_مونكي_است_ترانسفورمير_جلب_اسيجن_تارجيتس_ويث_اتر": "viztracer.code_monkey.AstTransformer.get_assign_targets_with_attr",
    "فيز_تريسر_كود_مونكي_است_ترانسفورمير_جلب_اسيجن_سجل_نوديس": "viztracer.code_monkey.AstTransformer.get_assign_log_nodes",
    "فيز_تريسر_كود_مونكي_است_ترانسفورمير_جلب_نص_من_يكسبر": "viztracer.code_monkey.AstTransformer.get_string_of_expr",
    "فيز_تريسر_كود_مونكي_است_ترانسفورمير_جلب_ينسترومينت_نود": "viztracer.code_monkey.AstTransformer.get_instrument_node",
    "فيز_تريسر_كود_مونكي_است_ترانسفورمير_جلب_ينسترومينت_نود_حسب_نود": "viztracer.code_monkey.AstTransformer.get_instrument_node_by_node",
    "فيز_تريسر_كود_مونكي_است_ترانسفورمير_فيسيت_اسيجن": "viztracer.code_monkey.AstTransformer.visit_Assign",
    "فيز_تريسر_كود_مونكي_است_ترانسفورمير_فيسيت_ان_اسيجن": "viztracer.code_monkey.AstTransformer.visit_AnnAssign",
    "فيز_تريسر_كود_مونكي_است_ترانسفورمير_فيسيت_اوج_اسيجن": "viztracer.code_monkey.AstTransformer.visit_AugAssign",
    "فيز_تريسر_كود_مونكي_است_ترانسفورمير_فيسيت_ريس": "viztracer.code_monkey.AstTransformer.visit_Raise",
    "فيز_تريسر_كود_مونكي_است_ترانسفورمير_فيسيت_فور": "viztracer.code_monkey.AstTransformer.visit_For",
    "فيز_تريسر_كود_مونكي_است_ترانسفورمير_فيسيت_فونكتيون_ديف": "viztracer.code_monkey.AstTransformer.visit_FunctionDef",
    "فيز_تريسر_كود_مونكي_ساورك_بروسيسور": "viztracer.code_monkey.SourceProcessor",
    "فيز_تريسر_كود_مونكي_ساورك_بروسيسور_بروسيس": "viztracer.code_monkey.SourceProcessor.process",
    "فيز_تريسر_كود_مونكي_ساورك_بروسيسور_سطر_ترانسفورم": "viztracer.code_monkey.SourceProcessor.line_transform",
    "فيز_تريسر_كود_مونكي_ساورك_بروسيسور_سطر_ترانسفورم_شرط": "viztracer.code_monkey.SourceProcessor.line_transform_condition",
    "فيز_تريسر_كود_مونكي_ساورك_بروسيسور_ينلين_ترانسفورم": "viztracer.code_monkey.SourceProcessor.inline_transform",
    "فيز_تريسر_كود_مونكي_ساورك_بروسيسور_ينلين_ترانسفورم_شرط": "viztracer.code_monkey.SourceProcessor.inline_transform_condition",
    "فيز_تريسر_كود_مونكي_كود_مونكي": "viztracer.code_monkey.CodeMonkey",
    "فيز_تريسر_كود_مونكي_كود_مونكي_أضف_ساورك_بروسيسور": "viztracer.code_monkey.CodeMonkey.add_source_processor",
    "فيز_تريسر_كود_مونكي_كود_مونكي_أضف_ينسترومينت": "viztracer.code_monkey.CodeMonkey.add_instrument",
    "فيز_تريسر_كود_مونكي_كود_مونكي_كومبيل": "viztracer.code_monkey.CodeMonkey.compile",
    "فيز_تريسر_مزخرف_تراك_اند_ساف": "viztracer.decorator.trace_and_save",
    "فيز_تريسر_مزخرف_سجل_سبارس": "viztracer.decorator.log_sparse",
    "فيز_تريسر_مزخرف_يجنور_فونكتيون": "viztracer.decorator.ignore_function",
    "فيز_تريسر_مين_فيز_UI": "viztracer.main.VizUI",
    "فيز_تريسر_مين_فيز_UI_إنشاء_بارسير": "viztracer.main.VizUI.create_parser",
    "فيز_تريسر_مين_فيز_UI_اتاتش": "viztracer.main.VizUI.attach",
    "فيز_تريسر_مين_فيز_UI_اتاتش_ينستاليد": "viztracer.main.VizUI.attach_installed",
    "فيز_تريسر_مين_فيز_UI_انتظار_تشيلدرين_فينيش": "viztracer.main.VizUI.wait_children_finish",
    "فيز_تريسر_مين_فيز_UI_بارس": "viztracer.main.VizUI.parse",
    "فيز_تريسر_مين_فيز_UI_حمّل_إعداد_ملف": "viztracer.main.VizUI.load_config_file",
    "فيز_تريسر_مين_فيز_UI_ساف": "viztracer.main.VizUI.save",
    "فيز_تريسر_مين_فيز_UI_سيرتش_ملف": "viztracer.main.VizUI.search_file",
    "فيز_تريسر_مين_فيز_UI_شغّل": "viztracer.main.VizUI.run",
    "فيز_تريسر_مين_فيز_UI_شغّل_ديكومبريس": "viztracer.main.VizUI.run_decompress",
    "فيز_تريسر_مين_فيز_UI_شغّل_كود": "viztracer.main.VizUI.run_code",
    "فيز_تريسر_مين_فيز_UI_شغّل_كوماند": "viztracer.main.VizUI.run_command",
    "فيز_تريسر_مين_فيز_UI_شغّل_كومبريس": "viztracer.main.VizUI.run_compress",
    "فيز_تريسر_مين_فيز_UI_شغّل_كومبين": "viztracer.main.VizUI.run_combine",
    "فيز_تريسر_مين_فيز_UI_شغّل_مودول": "viztracer.main.VizUI.run_module",
    "فيز_تريسر_مين_فيز_UI_شغّل_نص": "viztracer.main.VizUI.run_string",
    "فيز_تريسر_مين_فيز_UI_شو_فيرسيون": "viztracer.main.VizUI.show_version",
    "فيز_تريسر_مين_فيز_UI_ونينستال": "viztracer.main.VizUI.uninstall",
    "فيز_تريسر_مين_فيز_UI_يكسيت_راوتين": "viztracer.main.VizUI.exit_routine",
    "فيز_تريسر_مين_مين": "viztracer.main.main",
    "فيز_تريسر_وتيل_بيد_يكسيستس": "viztracer.util.pid_exists",
    "فيز_تريسر_وتيل_حجم_فمت": "viztracer.util.size_fmt",
    "فيز_تريسر_وتيل_سام_سطر_برينت": "viztracer.util.same_line_print",
    "فيز_تريسر_وتيل_فرام_ستاك_يملك_فونك": "viztracer.util.frame_stack_has_func",
    "فيز_تريسر_وتيل_فريد_ملف_اسم": "viztracer.util.unique_file_name",
    "فيز_تريسر_وتيل_كولور_برينت": "viztracer.util.color_print",
    "فيز_تريسر_وتيل_كومبار_فيرسيون": "viztracer.util.compare_version",
    "فيز_تريسر_وتيل_وقت_نص_إلى_وس": "viztracer.util.time_str_to_us",
}

VIZTRACER_CONSTS = {
    "فيز_تريسر_اتاتش_بروسيس_أضف_كود_إلى_بيثون_بروسيس_IS_LINUX": "viztracer.attach_process.add_code_to_python_process.IS_LINUX",
    "فيز_تريسر_اتاتش_بروسيس_أضف_كود_إلى_بيثون_بروسيس_IS_MAC": "viztracer.attach_process.add_code_to_python_process.IS_MAC",
    "فيز_تريسر_اتاتش_بروسيس_أضف_كود_إلى_بيثون_بروسيس_IS_نوافذ": "viztracer.attach_process.add_code_to_python_process.IS_WINDOWS",
    "فيز_تريسر_فيزبلوجين_TYPE_تشيكينج": "viztracer.vizplugin.TYPE_CHECKING",
    "فيز_تريسر_فيزيفينت_TYPE_تشيكينج": "viztracer.vizevent.TYPE_CHECKING",
    "فيز_تريسر_وتيل_ERROR_اكسيس_دينيد": "viztracer.util.ERROR_ACCESS_DENIED",
    "فيز_تريسر_وتيل_STILL_اكتيف": "viztracer.util.STILL_ACTIVE",
    "فيز_تريسر_وتيل_بروسيس_QUERY_ليميتيد_ينفورماتيون": "viztracer.util.PROCESS_QUERY_LIMITED_INFORMATION",
}

IMPORT_MODULES = ['viztracer', 'viztracer.attach', 'viztracer.attach_process.add_code_to_python_process', 'viztracer.cellmagic', 'viztracer.code_monkey', 'viztracer.decorator', 'viztracer.functree', 'viztracer.main', 'viztracer.patch', 'viztracer.report_builder', 'viztracer.util', 'viztracer.vcompressor', 'viztracer.viewer', 'viztracer.vizcounter', 'viztracer.vizevent', 'viztracer.vizlogging', 'viztracer.vizobject', 'viztracer.vizplugin', 'viztracer.viztracer']
IMPORT_CHECK = r"(?<![\w.])(?:viztracer)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

VIZTRACER_HELP = [
    "# viztracer - تتبع وتصور التنفيذ",
]

_VIZTRACER_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _viztracer_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in VIZTRACER_CONSTS:
        return VIZTRACER_CONSTS[word]
    if word in VIZTRACER_FUNCS:
        return VIZTRACER_FUNCS[word] + (open_paren or "")
    return match.group(0)


def VIZTRACER_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _VIZTRACER_TOKEN.sub(_viztracer_replace, text)
