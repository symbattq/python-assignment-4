from analytics import FileManager, DataLoader, ResultSaver, Report
from analytics.analyser import SleepAnalyser, GpaAnalyser

fm = FileManager("students.csv")

if fm.check_file():
    fm.create_output_folder()

    dl = DataLoader("students.csv")
    dl.load()
    dl.preview()

    analysers = [
        SleepAnalyser(dl.students),
        GpaAnalyser(dl.students)
    ]

    print("------------------------------")
    print("Running all analysers:")
    print("------------------------------")

    for analyser in analysers:
        print(analyser)

        analyser.analyse()
        analyser.print_results()

    saver = ResultSaver({}, "output/result.json")

    report = Report(analysers[0], saver)
    report.generate()