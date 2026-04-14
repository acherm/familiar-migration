---
title: ForeverseSynthesis
updated: 2026-01-10 00:35:26Z
created: 2026-01-10 00:24:32Z
latitude: 48.85661400
longitude: 2.35222190
altitude: 0.0000
---

cd ..

git clone https://github.com/gbecan/FOReverSE-KSynthesis.git
Cloning into 'FOReverSE-KSynthesis'...
remote: Enumerating objects: 1864, done.
remote: Total 1864 (delta 0), reused 0 (delta 0), pack-reused 1864 (from 1)
Receiving objects: 100% (1864/1864), 44.96 MiB | 4.60 MiB/s, done.
Resolving deltas: 100% (592/592), done.
cd FOReverSE-KSynthesis

mvn clean install
[INFO] Scanning for projects...
[INFO] ------------------------------------------------------------------------
[INFO] BUILD FAILURE
[INFO] ------------------------------------------------------------------------
[INFO] Total time:  0.024 s
[INFO] Finished at: 2026-01-07T22:08:07+01:00
[INFO] ------------------------------------------------------------------------
[ERROR] The goal you specified requires a project to execute but there is no POM in this directory (/Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis). Please verify you invoked Maven from the correct directory. -> [Help 1]
[ERROR] 
[ERROR] To see the full stack trace of the errors, re-run Maven with the -e switch.
[ERROR] Re-run Maven using the -X switch to enable full debug logging.
[ERROR] 
[ERROR] For more information about the errors and possible solutions, please read the following articles:
[ERROR] [Help 1] http://cwiki.apache.org/confluence/display/MAVEN/MissingProjectException
ls
Evaluation	KSynthesis	README.md	plugins
ls KSynthesis/
install-libs.py	lib		pom.xml		src
cd KSynthesis/

mvn clean install
[INFO] Scanning for projects...
[INFO] 
[INFO] ---------------< fr.inria.familiar.foreverse:KSynthesis >---------------
[INFO] Building KSynthesis 0.0.1-SNAPSHOT
[INFO]   from pom.xml
[INFO] --------------------------------[ jar ]---------------------------------
Downloading from central: https://repo.maven.apache.org/maven2/org/apache/maven/plugins/maven-compiler-plugin/3.1/maven-compiler-plugin-3.1.pom
Downloaded from central: https://repo.maven.apache.org/maven2/org/apache/maven/plugins/maven-compiler-plugin/3.1/maven-compiler-plugin-3.1.pom (10 kB at 44 kB/s)
Downloading from central: https://repo.maven.apache.org/maven2/org/apache/maven/plugins/maven-plugins/24/maven-plugins-24.pom
Downloaded from central: https://repo.maven.apache.org/maven2/org/apache/maven/plugins/maven-plugins/24/maven-plugins-24.pom (11 kB at 144 kB/s)
Downloading from central: https://repo.maven.apache.org/maven2/org/apache/maven/plugins/maven-compiler-plugin/3.1/maven-compiler-plugin-3.1.jar
Downloaded from central: https://repo.maven.apache.org/maven2/org/apache/maven/plugins/maven-compiler-plugin/3.1/maven-compiler-plugin-3.1.jar (43 kB at 409 kB/s)
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/fr/inria/familiar/FAMILIAR-Standalone/1.0.10/FAMILIAR-Standalone-1.0.10.pom
Downloading from central: https://repo.maven.apache.org/maven2/fr/inria/familiar/FAMILIAR-Standalone/1.0.10/FAMILIAR-Standalone-1.0.10.pom
[WARNING] The POM for fr.inria.familiar:FAMILIAR-Standalone:jar:1.0.10 is missing, no dependency information available
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/emf/org.eclipse.emf.common/maven-metadata.xml
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/platform/org.eclipse.osgi/maven-metadata.xml
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/emf/org.eclipse.emf.ecore/maven-metadata.xml
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/com/google/code/gson/gson/maven-metadata.xml
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/net/sf/extjwnl/extjwnl/1.7.1/extjwnl-1.7.1.pom
Downloading from central: https://repo.maven.apache.org/maven2/net/sf/extjwnl/extjwnl/1.7.1/extjwnl-1.7.1.pom
Downloaded from central: https://repo.maven.apache.org/maven2/net/sf/extjwnl/extjwnl/1.7.1/extjwnl-1.7.1.pom (7.3 kB at 13 kB/s)
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/net/sf/extjwnl/extjwnl-parent/1.7.1/extjwnl-parent-1.7.1.pom
Downloading from central: https://repo.maven.apache.org/maven2/net/sf/extjwnl/extjwnl-parent/1.7.1/extjwnl-parent-1.7.1.pom
Downloaded from central: https://repo.maven.apache.org/maven2/net/sf/extjwnl/extjwnl-parent/1.7.1/extjwnl-parent-1.7.1.pom (11 kB at 35 kB/s)
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/slf4j/slf4j-api/1.7.5/slf4j-api-1.7.5.pom
Downloading from central: https://repo.maven.apache.org/maven2/org/slf4j/slf4j-api/1.7.5/slf4j-api-1.7.5.pom
Downloaded from central: https://repo.maven.apache.org/maven2/org/slf4j/slf4j-api/1.7.5/slf4j-api-1.7.5.pom (2.7 kB at 36 kB/s)
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/slf4j/slf4j-parent/1.7.5/slf4j-parent-1.7.5.pom
Downloading from central: https://repo.maven.apache.org/maven2/org/slf4j/slf4j-parent/1.7.5/slf4j-parent-1.7.5.pom
Downloaded from central: https://repo.maven.apache.org/maven2/org/slf4j/slf4j-parent/1.7.5/slf4j-parent-1.7.5.pom (12 kB at 153 kB/s)
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/slf4j/slf4j-log4j12/1.7.5/slf4j-log4j12-1.7.5.pom
Downloading from central: https://repo.maven.apache.org/maven2/org/slf4j/slf4j-log4j12/1.7.5/slf4j-log4j12-1.7.5.pom
Downloaded from central: https://repo.maven.apache.org/maven2/org/slf4j/slf4j-log4j12/1.7.5/slf4j-log4j12-1.7.5.pom (1.6 kB at 24 kB/s)
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/com/googlecode/concurrentlinkedhashmap/concurrentlinkedhashmap-lru/1.3.2/concurrentlinkedhashmap-lru-1.3.2.pom
Downloading from central: https://repo.maven.apache.org/maven2/com/googlecode/concurrentlinkedhashmap/concurrentlinkedhashmap-lru/1.3.2/concurrentlinkedhashmap-lru-1.3.2.pom
Downloaded from central: https://repo.maven.apache.org/maven2/com/googlecode/concurrentlinkedhashmap/concurrentlinkedhashmap-lru/1.3.2/concurrentlinkedhashmap-lru-1.3.2.pom (13 kB at 141 kB/s)
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/net/sourceforge/javacsv/javacsv/2.0/javacsv-2.0.pom
Downloading from central: https://repo.maven.apache.org/maven2/net/sourceforge/javacsv/javacsv/2.0/javacsv-2.0.pom
Downloaded from central: https://repo.maven.apache.org/maven2/net/sourceforge/javacsv/javacsv/2.0/javacsv-2.0.pom (865 B at 11 kB/s)
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/local/jgraphx/1.0/jgraphx-1.0.pom
Downloaded from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/local/jgraphx/1.0/jgraphx-1.0.pom (454 B at 91 kB/s)
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/local/opennlp-tools-1.5.0/1.0/opennlp-tools-1.5.0-1.0.pom
Downloaded from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/local/opennlp-tools-1.5.0/1.0/opennlp-tools-1.5.0-1.0.pom (466 B at 155 kB/s)
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/local/servlet-api/1.0/servlet-api-1.0.pom
Downloaded from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/local/servlet-api/1.0/servlet-api-1.0.pom (458 B at 153 kB/s)
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/local/weka/1.0/weka-1.0.pom
Downloaded from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/local/weka/1.0/weka-1.0.pom (451 B at 226 kB/s)
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/local/trove-2.1.0/1.0/trove-2.1.0-1.0.pom
Downloaded from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/local/trove-2.1.0/1.0/trove-2.1.0-1.0.pom (458 B at 458 kB/s)
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/local/commons-lang-2.4/1.0/commons-lang-2.4-1.0.pom
Downloaded from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/local/commons-lang-2.4/1.0/commons-lang-2.4-1.0.pom (463 B at 463 kB/s)
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/local/guava-17.0/1.0/guava-17.0-1.0.pom
Downloaded from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/local/guava-17.0/1.0/guava-17.0-1.0.pom (457 B at 457 kB/s)
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/local/maxent-3.0.0/1.0/maxent-3.0.0-1.0.pom
Downloaded from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/local/maxent-3.0.0/1.0/maxent-3.0.0-1.0.pom (459 B at 459 kB/s)
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/local/simmetrics_jar_v1_6_2_d07_02_07/1.0/simmetrics_jar_v1_6_2_d07_02_07-1.0.pom
Downloaded from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/local/simmetrics_jar_v1_6_2_d07_02_07/1.0/simmetrics_jar_v1_6_2_d07_02_07-1.0.pom (478 B at 478 kB/s)
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/local/wikipedia-miner/1.0/wikipedia-miner-1.0.pom
Downloaded from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/local/wikipedia-miner/1.0/wikipedia-miner-1.0.pom (462 B at 462 kB/s)
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/local/commons-logging/1.0/commons-logging-1.0.pom
Downloaded from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/local/commons-logging/1.0/commons-logging-1.0.pom (462 B at 462 kB/s)
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/local/xercesImpl/1.0/xercesImpl-1.0.pom
Downloaded from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/local/xercesImpl/1.0/xercesImpl-1.0.pom (457 B at 457 kB/s)
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/local/commons-cli-1.2/1.0/commons-cli-1.2-1.0.pom
Downloaded from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/local/commons-cli-1.2/1.0/commons-cli-1.2-1.0.pom (462 B at 462 kB/s)
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/local/wikipedia-miner-1.6/1.0/wikipedia-miner-1.6-1.0.pom
Downloaded from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/local/wikipedia-miner-1.6/1.0/wikipedia-miner-1.6-1.0.pom (466 B at 466 kB/s)
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/local/jsc/1.0/jsc-1.0.pom
Downloaded from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/local/jsc/1.0/jsc-1.0.pom (450 B at 450 kB/s)
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/local/hadoop-0.20.2-core/1.0/hadoop-0.20.2-core-1.0.pom
Downloaded from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/local/hadoop-0.20.2-core/1.0/hadoop-0.20.2-core-1.0.pom (465 B at 465 kB/s)
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/local/hac/1.0/hac-1.0.pom
Downloaded from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/local/hac/1.0/hac-1.0.pom (450 B at 450 kB/s)
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/local/weka-wrapper-1.0/1.0/weka-wrapper-1.0-1.0.pom
Downloaded from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/local/weka-wrapper-1.0/1.0/weka-wrapper-1.0-1.0.pom (463 B at 463 kB/s)
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/local/commons-io-1.4/1.0/commons-io-1.4-1.0.pom
Downloaded from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/local/commons-io-1.4/1.0/commons-io-1.4-1.0.pom (461 B at 461 kB/s)
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/local/log4j-1.2.16/1.0/log4j-1.2.16-1.0.pom
Downloaded from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/local/log4j-1.2.16/1.0/log4j-1.2.16-1.0.pom (459 B at 459 kB/s)
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/local/je-4.0.103/1.0/je-4.0.103-1.0.pom
Downloaded from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/local/je-4.0.103/1.0/je-4.0.103-1.0.pom (457 B at 457 kB/s)
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/fr/inria/familiar/FAMILIAR-Standalone/1.0.10/FAMILIAR-Standalone-1.0.10.jar
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/net/sf/extjwnl/extjwnl/1.7.1/extjwnl-1.7.1.jar
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/slf4j/slf4j-api/1.7.5/slf4j-api-1.7.5.jar
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/slf4j/slf4j-log4j12/1.7.5/slf4j-log4j12-1.7.5.jar
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/com/googlecode/concurrentlinkedhashmap/concurrentlinkedhashmap-lru/1.3.2/concurrentlinkedhashmap-lru-1.3.2.jar
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/net/sourceforge/javacsv/javacsv/2.0/javacsv-2.0.jar
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/junit/junit/4.11/junit-4.11.jar
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/local/jgraphx/1.0/jgraphx-1.0.jar
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/local/opennlp-tools-1.5.0/1.0/opennlp-tools-1.5.0-1.0.jar
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/local/servlet-api/1.0/servlet-api-1.0.jar
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/local/weka/1.0/weka-1.0.jar
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/local/trove-2.1.0/1.0/trove-2.1.0-1.0.jar
Downloaded from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/local/servlet-api/1.0/servlet-api-1.0.jar (98 kB at 14 MB/s)
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/local/commons-lang-2.4/1.0/commons-lang-2.4-1.0.jar
Downloaded from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/local/opennlp-tools-1.5.0/1.0/opennlp-tools-1.5.0-1.0.jar (542 kB at 68 MB/s)
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/local/guava-17.0/1.0/guava-17.0-1.0.jar
Downloaded from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/local/jgraphx/1.0/jgraphx-1.0.jar (625 kB at 69 MB/s)
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/local/maxent-3.0.0/1.0/maxent-3.0.0-1.0.jar
Downloaded from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/local/commons-lang-2.4/1.0/commons-lang-2.4-1.0.jar (262 kB at 33 MB/s)
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/local/simmetrics_jar_v1_6_2_d07_02_07/1.0/simmetrics_jar_v1_6_2_d07_02_07-1.0.jar
Downloaded from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/local/trove-2.1.0/1.0/trove-2.1.0-1.0.jar (821 kB at 103 MB/s)
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/local/wikipedia-miner/1.0/wikipedia-miner-1.0.jar
Downloaded from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/local/maxent-3.0.0/1.0/maxent-3.0.0-1.0.jar (94 kB at 12 MB/s)
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/local/commons-logging/1.0/commons-logging-1.0.jar
Downloaded from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/local/simmetrics_jar_v1_6_2_d07_02_07/1.0/simmetrics_jar_v1_6_2_d07_02_07-1.0.jar (134 kB at 17 MB/s)
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/local/xercesImpl/1.0/xercesImpl-1.0.jar
Downloaded from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/local/commons-logging/1.0/commons-logging-1.0.jar (38 kB at 4.2 MB/s)
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/local/commons-cli-1.2/1.0/commons-cli-1.2-1.0.jar
Downloaded from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/local/commons-cli-1.2/1.0/commons-cli-1.2-1.0.jar (41 kB at 4.6 MB/s)
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/local/wikipedia-miner-1.6/1.0/wikipedia-miner-1.6-1.0.jar
Downloaded from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/local/wikipedia-miner/1.0/wikipedia-miner-1.0.jar (413 kB at 46 MB/s)
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/local/jsc/1.0/jsc-1.0.jar
Downloaded from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/local/wikipedia-miner-1.6/1.0/wikipedia-miner-1.6-1.0.jar (428 kB at 36 MB/s)
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/local/hadoop-0.20.2-core/1.0/hadoop-0.20.2-core-1.0.jar
Downloaded from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/local/xercesImpl/1.0/xercesImpl-1.0.jar (1.2 MB at 80 MB/s)
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/local/hac/1.0/hac-1.0.jar
Downloaded from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/local/jsc/1.0/jsc-1.0.jar (1.1 MB at 72 MB/s)
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/local/weka-wrapper-1.0/1.0/weka-wrapper-1.0-1.0.jar
Downloaded from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/local/weka-wrapper-1.0/1.0/weka-wrapper-1.0-1.0.jar (21 kB at 1.3 MB/s)
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/local/commons-io-1.4/1.0/commons-io-1.4-1.0.jar
Downloaded from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/local/guava-17.0/1.0/guava-17.0-1.0.jar (2.2 MB at 140 MB/s)
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/local/log4j-1.2.16/1.0/log4j-1.2.16-1.0.jar
Downloaded from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/local/commons-io-1.4/1.0/commons-io-1.4-1.0.jar (109 kB at 6.4 MB/s)
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/local/je-4.0.103/1.0/je-4.0.103-1.0.jar
Downloaded from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/local/hac/1.0/hac-1.0.jar (15 kB at 887 kB/s)
Downloaded from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/local/log4j-1.2.16/1.0/log4j-1.2.16-1.0.jar (482 kB at 27 MB/s)
Downloaded from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/local/hadoop-0.20.2-core/1.0/hadoop-0.20.2-core-1.0.jar (2.7 MB at 134 MB/s)
Downloaded from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/local/weka/1.0/weka-1.0.jar (4.6 MB at 192 MB/s)
Downloaded from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/local/je-4.0.103/1.0/je-4.0.103-1.0.jar (2.1 MB at 81 MB/s)
Downloading from central: https://repo.maven.apache.org/maven2/fr/inria/familiar/FAMILIAR-Standalone/1.0.10/FAMILIAR-Standalone-1.0.10.jar
Downloading from central: https://repo.maven.apache.org/maven2/net/sf/extjwnl/extjwnl/1.7.1/extjwnl-1.7.1.jar
Downloading from central: https://repo.maven.apache.org/maven2/org/slf4j/slf4j-api/1.7.5/slf4j-api-1.7.5.jar
Downloading from central: https://repo.maven.apache.org/maven2/org/slf4j/slf4j-log4j12/1.7.5/slf4j-log4j12-1.7.5.jar
Downloading from central: https://repo.maven.apache.org/maven2/com/googlecode/concurrentlinkedhashmap/concurrentlinkedhashmap-lru/1.3.2/concurrentlinkedhashmap-lru-1.3.2.jar
Downloaded from central: https://repo.maven.apache.org/maven2/org/slf4j/slf4j-api/1.7.5/slf4j-api-1.7.5.jar (26 kB at 318 kB/s)
Downloading from central: https://repo.maven.apache.org/maven2/net/sourceforge/javacsv/javacsv/2.0/javacsv-2.0.jar
Downloaded from central: https://repo.maven.apache.org/maven2/com/googlecode/concurrentlinkedhashmap/concurrentlinkedhashmap-lru/1.3.2/concurrentlinkedhashmap-lru-1.3.2.jar (55 kB at 318 kB/s)
Downloading from central: https://repo.maven.apache.org/maven2/junit/junit/4.11/junit-4.11.jar
Downloaded from central: https://repo.maven.apache.org/maven2/org/slf4j/slf4j-log4j12/1.7.5/slf4j-log4j12-1.7.5.jar (8.9 kB at 50 kB/s)
Downloaded from central: https://repo.maven.apache.org/maven2/net/sourceforge/javacsv/javacsv/2.0/javacsv-2.0.jar (13 kB at 76 kB/s)
Downloaded from central: https://repo.maven.apache.org/maven2/junit/junit/4.11/junit-4.11.jar (245 kB at 833 kB/s)
Downloaded from central: https://repo.maven.apache.org/maven2/net/sf/extjwnl/extjwnl/1.7.1/extjwnl-1.7.1.jar (237 kB at 412 kB/s)
[INFO] ------------------------------------------------------------------------
[INFO] BUILD FAILURE
[INFO] ------------------------------------------------------------------------
[INFO] Total time:  3.460 s
[INFO] Finished at: 2026-01-07T22:08:28+01:00
[INFO] ------------------------------------------------------------------------
[ERROR] Failed to execute goal on project KSynthesis: Could not resolve dependencies for project fr.inria.familiar.foreverse:KSynthesis:jar:0.0.1-SNAPSHOT
[ERROR] dependency: fr.inria.familiar:FAMILIAR-Standalone:jar:1.0.10 (provided)
[ERROR] 	Could not find artifact fr.inria.familiar:FAMILIAR-Standalone:jar:1.0.10 in lib (file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib)
[ERROR] 	Could not find artifact fr.inria.familiar:FAMILIAR-Standalone:jar:1.0.10 in central (https://repo.maven.apache.org/maven2)
[ERROR] 
[ERROR] -> [Help 1]
[ERROR] 
[ERROR] To see the full stack trace of the errors, re-run Maven with the -e switch.
[ERROR] Re-run Maven using the -X switch to enable full debug logging.
[ERROR] 
[ERROR] For more information about the errors and possible solutions, please read the following articles:
[ERROR] [Help 1] http://cwiki.apache.org/confluence/display/MAVEN/DependencyResolutionException
mvn clean install
[INFO] Scanning for projects...
[INFO] 
[INFO] ---------------< fr.inria.familiar.foreverse:KSynthesis >---------------
[INFO] Building KSynthesis 0.0.1-SNAPSHOT
[INFO]   from pom.xml
[INFO] --------------------------------[ jar ]---------------------------------
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/ui/maven-metadata.xml
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/core/runtime/maven-metadata.xml
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/osgi/maven-metadata.xml
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/equinox/common/maven-metadata.xml
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/core/jobs/maven-metadata.xml
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/equinox/registry/maven-metadata.xml
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/equinox/preferences/maven-metadata.xml
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/core/contenttype/maven-metadata.xml
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/equinox/app/maven-metadata.xml
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/swt/maven-metadata.xml
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/jface/maven-metadata.xml
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/core/commands/maven-metadata.xml
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/ui/workbench/maven-metadata.xml
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/help/maven-metadata.xml
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/core/expressions/maven-metadata.xml
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/jface/databinding/maven-metadata.xml
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/core/databinding/maven-metadata.xml
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/jface/text/maven-metadata.xml
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/text/maven-metadata.xml
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/ui/workbench/texteditor/maven-metadata.xml
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/core/filesystem/maven-metadata.xml
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/core/variables/maven-metadata.xml
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/platform/org.eclipse.core.runtime/maven-metadata.xml
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/platform/org.eclipse.equinox.common/maven-metadata.xml
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/platform/org.eclipse.core.jobs/maven-metadata.xml
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/platform/org.eclipse.equinox.registry/maven-metadata.xml
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/platform/org.eclipse.equinox.preferences/maven-metadata.xml
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/osgi/org.osgi.service.prefs/maven-metadata.xml
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/platform/org.eclipse.core.contenttype/maven-metadata.xml
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/platform/org.eclipse.equinox.app/maven-metadata.xml
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/platform/org.eclipse.core.resources/maven-metadata.xml
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/platform/org.eclipse.core.expressions/maven-metadata.xml
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/platform/org.eclipse.core.filesystem/maven-metadata.xml
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/jdt/org.eclipse.jdt.core/maven-metadata.xml
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/platform/org.eclipse.text/maven-metadata.xml
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/platform/org.eclipse.core.commands/maven-metadata.xml
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/jdt/org.eclipse.jdt.launching/maven-metadata.xml
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/platform/org.eclipse.debug.core/maven-metadata.xml
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/platform/org.eclipse.core.variables/maven-metadata.xml
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/jdt/org.eclipse.jdt.debug/maven-metadata.xml
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/emf/org.eclipse.emf.codegen/maven-metadata.xml
Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/emf/org.eclipse.emf.ecore.xmi/maven-metadata.xml
[INFO] 
[INFO] --- clean:3.2.0:clean (default-clean) @ KSynthesis ---
[INFO] 
[INFO] --- resources:3.3.1:resources (default-resources) @ KSynthesis ---
[WARNING] Using platform encoding (UTF-8 actually) to copy filtered resources, i.e. build is platform dependent!
[INFO] skip non existing resourceDirectory /Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/src/main/resources
[INFO] 
[INFO] --- compiler:3.1:compile (default-compile) @ KSynthesis ---
Downloading from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-plugin-api/2.0.9/maven-plugin-api-2.0.9.pom
Downloaded from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-plugin-api/2.0.9/maven-plugin-api-2.0.9.pom (1.5 kB at 4.8 kB/s)
Downloading from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven/2.0.9/maven-2.0.9.pom
Downloaded from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven/2.0.9/maven-2.0.9.pom (19 kB at 320 kB/s)
Downloading from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-parent/8/maven-parent-8.pom
Downloaded from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-parent/8/maven-parent-8.pom (24 kB at 271 kB/s)
Downloading from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-artifact/2.0.9/maven-artifact-2.0.9.pom
Downloaded from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-artifact/2.0.9/maven-artifact-2.0.9.pom (1.6 kB at 28 kB/s)
Downloading from central: https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-utils/1.5.1/plexus-utils-1.5.1.pom
Downloaded from central: https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-utils/1.5.1/plexus-utils-1.5.1.pom (2.3 kB at 31 kB/s)
Downloading from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-core/2.0.9/maven-core-2.0.9.pom
Downloaded from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-core/2.0.9/maven-core-2.0.9.pom (7.8 kB at 120 kB/s)
Downloading from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-settings/2.0.9/maven-settings-2.0.9.pom
Downloaded from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-settings/2.0.9/maven-settings-2.0.9.pom (2.1 kB at 33 kB/s)
Downloading from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-model/2.0.9/maven-model-2.0.9.pom
Downloaded from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-model/2.0.9/maven-model-2.0.9.pom (3.1 kB at 54 kB/s)
Downloading from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-plugin-parameter-documenter/2.0.9/maven-plugin-parameter-documenter-2.0.9.pom
Downloaded from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-plugin-parameter-documenter/2.0.9/maven-plugin-parameter-documenter-2.0.9.pom (2.0 kB at 31 kB/s)
Downloading from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-profile/2.0.9/maven-profile-2.0.9.pom
Downloaded from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-profile/2.0.9/maven-profile-2.0.9.pom (2.0 kB at 24 kB/s)
Downloading from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-repository-metadata/2.0.9/maven-repository-metadata-2.0.9.pom
Downloaded from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-repository-metadata/2.0.9/maven-repository-metadata-2.0.9.pom (1.9 kB at 31 kB/s)
Downloading from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-error-diagnostics/2.0.9/maven-error-diagnostics-2.0.9.pom
Downloaded from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-error-diagnostics/2.0.9/maven-error-diagnostics-2.0.9.pom (1.7 kB at 32 kB/s)
Downloading from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-project/2.0.9/maven-project-2.0.9.pom
Downloaded from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-project/2.0.9/maven-project-2.0.9.pom (2.7 kB at 43 kB/s)
Downloading from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-artifact-manager/2.0.9/maven-artifact-manager-2.0.9.pom
Downloaded from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-artifact-manager/2.0.9/maven-artifact-manager-2.0.9.pom (2.7 kB at 33 kB/s)
Downloading from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-plugin-registry/2.0.9/maven-plugin-registry-2.0.9.pom
Downloaded from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-plugin-registry/2.0.9/maven-plugin-registry-2.0.9.pom (2.0 kB at 31 kB/s)
Downloading from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-plugin-descriptor/2.0.9/maven-plugin-descriptor-2.0.9.pom
Downloaded from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-plugin-descriptor/2.0.9/maven-plugin-descriptor-2.0.9.pom (2.1 kB at 35 kB/s)
Downloading from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-monitor/2.0.9/maven-monitor-2.0.9.pom
Downloaded from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-monitor/2.0.9/maven-monitor-2.0.9.pom (1.3 kB at 19 kB/s)
Downloading from central: https://repo.maven.apache.org/maven2/org/apache/maven/shared/maven-shared-utils/0.1/maven-shared-utils-0.1.pom
Downloaded from central: https://repo.maven.apache.org/maven2/org/apache/maven/shared/maven-shared-utils/0.1/maven-shared-utils-0.1.pom (4.0 kB at 55 kB/s)
Downloading from central: https://repo.maven.apache.org/maven2/org/apache/maven/shared/maven-shared-components/18/maven-shared-components-18.pom
Downloaded from central: https://repo.maven.apache.org/maven2/org/apache/maven/shared/maven-shared-components/18/maven-shared-components-18.pom (4.9 kB at 87 kB/s)
Downloading from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-parent/22/maven-parent-22.pom
Downloaded from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-parent/22/maven-parent-22.pom (30 kB at 458 kB/s)
Downloading from central: https://repo.maven.apache.org/maven2/org/apache/apache/11/apache-11.pom
Downloaded from central: https://repo.maven.apache.org/maven2/org/apache/apache/11/apache-11.pom (15 kB at 251 kB/s)
Downloading from central: https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-compiler-api/2.2/plexus-compiler-api-2.2.pom
Downloaded from central: https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-compiler-api/2.2/plexus-compiler-api-2.2.pom (865 B at 14 kB/s)
Downloading from central: https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-compiler/2.2/plexus-compiler-2.2.pom
Downloaded from central: https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-compiler/2.2/plexus-compiler-2.2.pom (3.6 kB at 66 kB/s)
Downloading from central: https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-utils/3.0.8/plexus-utils-3.0.8.pom
Downloaded from central: https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-utils/3.0.8/plexus-utils-3.0.8.pom (3.1 kB at 44 kB/s)
Downloading from central: https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-compiler-manager/2.2/plexus-compiler-manager-2.2.pom
Downloaded from central: https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-compiler-manager/2.2/plexus-compiler-manager-2.2.pom (690 B at 11 kB/s)
Downloading from central: https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-compiler-javac/2.2/plexus-compiler-javac-2.2.pom
Downloaded from central: https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-compiler-javac/2.2/plexus-compiler-javac-2.2.pom (769 B at 13 kB/s)
Downloading from central: https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-compilers/2.2/plexus-compilers-2.2.pom
Downloaded from central: https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-compilers/2.2/plexus-compilers-2.2.pom (1.2 kB at 14 kB/s)
Downloading from central: https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-container-default/1.5.5/plexus-container-default-1.5.5.pom
Downloaded from central: https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-container-default/1.5.5/plexus-container-default-1.5.5.pom (2.8 kB at 44 kB/s)
Downloading from central: https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-classworlds/2.2.2/plexus-classworlds-2.2.2.pom
Downloaded from central: https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-classworlds/2.2.2/plexus-classworlds-2.2.2.pom (4.0 kB at 68 kB/s)
Downloading from central: https://repo.maven.apache.org/maven2/org/apache/xbean/xbean-reflect/3.4/xbean-reflect-3.4.pom
Downloaded from central: https://repo.maven.apache.org/maven2/org/apache/xbean/xbean-reflect/3.4/xbean-reflect-3.4.pom (2.8 kB at 51 kB/s)
Downloading from central: https://repo.maven.apache.org/maven2/org/apache/xbean/xbean/3.4/xbean-3.4.pom
Downloaded from central: https://repo.maven.apache.org/maven2/org/apache/xbean/xbean/3.4/xbean-3.4.pom (19 kB at 325 kB/s)
Downloading from central: https://repo.maven.apache.org/maven2/log4j/log4j/1.2.12/log4j-1.2.12.pom
Downloaded from central: https://repo.maven.apache.org/maven2/log4j/log4j/1.2.12/log4j-1.2.12.pom (145 B at 2.5 kB/s)
Downloading from central: https://repo.maven.apache.org/maven2/commons-logging/commons-logging-api/1.1/commons-logging-api-1.1.pom
Downloaded from central: https://repo.maven.apache.org/maven2/commons-logging/commons-logging-api/1.1/commons-logging-api-1.1.pom (5.3 kB at 52 kB/s)
Downloading from central: https://repo.maven.apache.org/maven2/com/google/collections/google-collections/1.0/google-collections-1.0.pom
Downloaded from central: https://repo.maven.apache.org/maven2/com/google/collections/google-collections/1.0/google-collections-1.0.pom (2.5 kB at 36 kB/s)
Downloading from central: https://repo.maven.apache.org/maven2/com/google/google/1/google-1.pom
Downloaded from central: https://repo.maven.apache.org/maven2/com/google/google/1/google-1.pom (1.6 kB at 24 kB/s)
Downloading from central: https://repo.maven.apache.org/maven2/junit/junit/3.8.2/junit-3.8.2.pom
Downloaded from central: https://repo.maven.apache.org/maven2/junit/junit/3.8.2/junit-3.8.2.pom (747 B at 12 kB/s)
Downloading from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-plugin-api/2.0.9/maven-plugin-api-2.0.9.jar
Downloading from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-artifact/2.0.9/maven-artifact-2.0.9.jar
Downloading from central: https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-utils/1.5.1/plexus-utils-1.5.1.jar
Downloading from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-core/2.0.9/maven-core-2.0.9.jar
Downloading from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-settings/2.0.9/maven-settings-2.0.9.jar
Downloaded from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-artifact/2.0.9/maven-artifact-2.0.9.jar (89 kB at 917 kB/s)
Downloading from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-plugin-parameter-documenter/2.0.9/maven-plugin-parameter-documenter-2.0.9.jar
Downloaded from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-plugin-parameter-documenter/2.0.9/maven-plugin-parameter-documenter-2.0.9.jar (21 kB at 118 kB/s)
Downloading from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-profile/2.0.9/maven-profile-2.0.9.jar
Downloaded from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-plugin-api/2.0.9/maven-plugin-api-2.0.9.jar (13 kB at 68 kB/s)
Downloading from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-model/2.0.9/maven-model-2.0.9.jar
Downloaded from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-settings/2.0.9/maven-settings-2.0.9.jar (49 kB at 243 kB/s)
Downloading from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-repository-metadata/2.0.9/maven-repository-metadata-2.0.9.jar
Downloaded from central: https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-utils/1.5.1/plexus-utils-1.5.1.jar (211 kB at 836 kB/s)
Downloading from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-error-diagnostics/2.0.9/maven-error-diagnostics-2.0.9.jar
Downloaded from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-core/2.0.9/maven-core-2.0.9.jar (160 kB at 576 kB/s)
Downloading from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-project/2.0.9/maven-project-2.0.9.jar
Downloaded from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-profile/2.0.9/maven-profile-2.0.9.jar (35 kB at 124 kB/s)
Downloading from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-plugin-registry/2.0.9/maven-plugin-registry-2.0.9.jar
Downloaded from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-model/2.0.9/maven-model-2.0.9.jar (87 kB at 284 kB/s)
Downloading from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-plugin-descriptor/2.0.9/maven-plugin-descriptor-2.0.9.jar
Downloaded from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-repository-metadata/2.0.9/maven-repository-metadata-2.0.9.jar (25 kB at 78 kB/s)
Downloading from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-artifact-manager/2.0.9/maven-artifact-manager-2.0.9.jar
Downloaded from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-error-diagnostics/2.0.9/maven-error-diagnostics-2.0.9.jar (14 kB at 42 kB/s)
Downloading from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-monitor/2.0.9/maven-monitor-2.0.9.jar
Downloaded from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-plugin-registry/2.0.9/maven-plugin-registry-2.0.9.jar (29 kB at 80 kB/s)
Downloading from central: https://repo.maven.apache.org/maven2/org/apache/maven/shared/maven-shared-utils/0.1/maven-shared-utils-0.1.jar
Downloaded from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-project/2.0.9/maven-project-2.0.9.jar (122 kB at 311 kB/s)
Downloading from central: https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-compiler-api/2.2/plexus-compiler-api-2.2.jar
Downloaded from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-plugin-descriptor/2.0.9/maven-plugin-descriptor-2.0.9.jar (37 kB at 91 kB/s)
Downloading from central: https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-compiler-manager/2.2/plexus-compiler-manager-2.2.jar
Downloaded from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-monitor/2.0.9/maven-monitor-2.0.9.jar (10 kB at 25 kB/s)
Downloading from central: https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-compiler-javac/2.2/plexus-compiler-javac-2.2.jar
Downloaded from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-artifact-manager/2.0.9/maven-artifact-manager-2.0.9.jar (58 kB at 137 kB/s)
Downloading from central: https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-container-default/1.5.5/plexus-container-default-1.5.5.jar
Downloaded from central: https://repo.maven.apache.org/maven2/org/apache/maven/shared/maven-shared-utils/0.1/maven-shared-utils-0.1.jar (155 kB at 327 kB/s)
Downloading from central: https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-classworlds/2.2.2/plexus-classworlds-2.2.2.jar
Downloaded from central: https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-compiler-api/2.2/plexus-compiler-api-2.2.jar (25 kB at 52 kB/s)
Downloading from central: https://repo.maven.apache.org/maven2/org/apache/xbean/xbean-reflect/3.4/xbean-reflect-3.4.jar
Downloaded from central: https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-compiler-javac/2.2/plexus-compiler-javac-2.2.jar (19 kB at 37 kB/s)
Downloading from central: https://repo.maven.apache.org/maven2/log4j/log4j/1.2.12/log4j-1.2.12.jar
Downloaded from central: https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-compiler-manager/2.2/plexus-compiler-manager-2.2.jar (4.6 kB at 8.3 kB/s)
Downloading from central: https://repo.maven.apache.org/maven2/commons-logging/commons-logging-api/1.1/commons-logging-api-1.1.jar
Downloaded from central: https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-classworlds/2.2.2/plexus-classworlds-2.2.2.jar (46 kB at 82 kB/s)
Downloading from central: https://repo.maven.apache.org/maven2/com/google/collections/google-collections/1.0/google-collections-1.0.jar
Downloaded from central: https://repo.maven.apache.org/maven2/org/apache/xbean/xbean-reflect/3.4/xbean-reflect-3.4.jar (134 kB at 225 kB/s)
Downloading from central: https://repo.maven.apache.org/maven2/junit/junit/3.8.2/junit-3.8.2.jar
Downloaded from central: https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-container-default/1.5.5/plexus-container-default-1.5.5.jar (217 kB at 362 kB/s)
Downloaded from central: https://repo.maven.apache.org/maven2/commons-logging/commons-logging-api/1.1/commons-logging-api-1.1.jar (45 kB at 67 kB/s)
Downloaded from central: https://repo.maven.apache.org/maven2/log4j/log4j/1.2.12/log4j-1.2.12.jar (358 kB at 493 kB/s)
Downloaded from central: https://repo.maven.apache.org/maven2/junit/junit/3.8.2/junit-3.8.2.jar (121 kB at 162 kB/s)
Downloaded from central: https://repo.maven.apache.org/maven2/com/google/collections/google-collections/1.0/google-collections-1.0.jar (640 kB at 757 kB/s)
[INFO] Changes detected - recompiling the module!
[WARNING] File encoding has not been set, using platform encoding UTF-8, i.e. build is platform dependent!
[INFO] Compiling 70 source files to /Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/target/classes
[INFO] -------------------------------------------------------------
[ERROR] COMPILATION ERROR : 
[INFO] -------------------------------------------------------------
[ERROR] Source option 5 is no longer supported. Use 8 or later.
[ERROR] Target option 5 is no longer supported. Use 8 or later.
[INFO] 2 errors 
[INFO] -------------------------------------------------------------
[INFO] ------------------------------------------------------------------------
[INFO] BUILD FAILURE
[INFO] ------------------------------------------------------------------------
[INFO] Total time:  4.534 s
[INFO] Finished at: 2026-01-07T22:50:29+01:00
[INFO] ------------------------------------------------------------------------
[ERROR] Failed to execute goal org.apache.maven.plugins:maven-compiler-plugin:3.1:compile (default-compile) on project KSynthesis: Compilation failure: Compilation failure: 
[ERROR] Source option 5 is no longer supported. Use 8 or later.
[ERROR] Target option 5 is no longer supported. Use 8 or later.
[ERROR] -> [Help 1]
[ERROR] 
[ERROR] To see the full stack trace of the errors, re-run Maven with the -e switch.
[ERROR] Re-run Maven using the -X switch to enable full debug logging.
[ERROR] 
[ERROR] For more information about the errors and possible solutions, please read the following articles:
[ERROR] [Help 1] http://cwiki.apache.org/confluence/display/MAVEN/MojoFailureException
claude

╭─── Claude Code v2.1.1 ─────────────────────────────────────────────────────────────────────────────────────────────────╮
│                                                    │ Tips for getting started                                          │
│                    Welcome back!                   │ Run /init to create a CLAUDE.md file with instructions for Claude │
│                                                    │ ───────────────────────────────────────────────────────────────── │
│                       ▐▛███▜▌                      │ Recent activity                                                   │
│                      ▝▜█████▛▘                     │ No recent activity                                                │
│                        ▘▘ ▝▝                       │                                                                   │
│                                                    │                                                                   │
│  Opus 4.5 · Claude Max · mathieu.acher@irisa.fr's  │                                                                   │
│  Organization                                      │                                                                   │
│      ~/SANDBOX/FOReverSE-KSynthesis/KSynthesis     │                                                                   │
╰────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────╯

❯ mvn clean install                                                                                                   
  [INFO] Scanning for projects...                                                                                     
  [INFO]                                                                                                              
  [INFO] ---------------< fr.inria.familiar.foreverse:KSynthesis >---------------                                     
  [INFO] Building KSynthesis 0.0.1-SNAPSHOT                                                                           
  [INFO]   from pom.xml                                                                                               
  [INFO] --------------------------------[ jar ]---------------------------------                                     
  Downloading from lib:                                                                                               
  file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/ui/maven-metadata.xml            
  Downloading from lib:                                                                                               
  file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/core/runtime/maven-metadata.xml  
  Downloading from lib:                                                                                               
  file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/osgi/maven-metadata.xml          
  Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/equinox/co 
  mmon/maven-metadata.xml                                                                                             
  Downloading from lib:                                                                                               
  file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/core/jobs/maven-metadata.xml     
  Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/equinox/re 
  gistry/maven-metadata.xml                                                                                           
  Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/equinox/pr 
  eferences/maven-metadata.xml                                                                                        
  Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/core/conte 
  nttype/maven-metadata.xml                                                                                           
  Downloading from lib:                                                                                               
  file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/equinox/app/maven-metadata.xml   
  Downloading from lib:                                                                                               
  file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/swt/maven-metadata.xml           
  Downloading from lib:                                                                                               
  file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/jface/maven-metadata.xml         
  Downloading from lib:                                                                                               
  file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/core/commands/maven-metadata.xml 
  Downloading from lib:                                                                                               
  file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/ui/workbench/maven-metadata.xml  
  Downloading from lib:                                                                                               
  file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/help/maven-metadata.xml          
  Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/core/expre 
  ssions/maven-metadata.xml                                                                                           
  Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/jface/data 
  binding/maven-metadata.xml                                                                                          
  Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/core/datab 
  inding/maven-metadata.xml                                                                                           
  Downloading from lib:                                                                                               
  file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/jface/text/maven-metadata.xml    
  Downloading from lib:                                                                                               
  file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/text/maven-metadata.xml          
  Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/ui/workben 
  ch/texteditor/maven-metadata.xml                                                                                    
  Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/core/files 
  ystem/maven-metadata.xml                                                                                            
  Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/core/varia 
  bles/maven-metadata.xml                                                                                             
  Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/platform/o 
  rg.eclipse.core.runtime/maven-metadata.xml                                                                          
  Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/platform/o 
  rg.eclipse.equinox.common/maven-metadata.xml                                                                        
  Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/platform/o 
  rg.eclipse.core.jobs/maven-metadata.xml                                                                             
  Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/platform/o 
  rg.eclipse.equinox.registry/maven-metadata.xml                                                                      
  Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/platform/o 
  rg.eclipse.equinox.preferences/maven-metadata.xml                                                                   
  Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/osgi/org.osgi.serv 
  ice.prefs/maven-metadata.xml                                                                                        
  Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/platform/o 
  rg.eclipse.core.contenttype/maven-metadata.xml                                                                      
  Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/platform/o 
  rg.eclipse.equinox.app/maven-metadata.xml                                                                           
  Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/platform/o 
  rg.eclipse.core.resources/maven-metadata.xml                                                                        
  Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/platform/o 
  rg.eclipse.core.expressions/maven-metadata.xml                                                                      
  Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/platform/o 
  rg.eclipse.core.filesystem/maven-metadata.xml                                                                       
  Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/jdt/org.ec 
  lipse.jdt.core/maven-metadata.xml                                                                                   
  Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/platform/o 
  rg.eclipse.text/maven-metadata.xml                                                                                  
  Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/platform/o 
  rg.eclipse.core.commands/maven-metadata.xml                                                                         
  Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/jdt/org.ec 
  lipse.jdt.launching/maven-metadata.xml                                                                              
  Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/platform/o 
  rg.eclipse.debug.core/maven-metadata.xml                                                                            
  Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/platform/o 
  rg.eclipse.core.variables/maven-metadata.xml                                                                        
  Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/jdt/org.ec 
  lipse.jdt.debug/maven-metadata.xml                                                                                  
  Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/emf/org.ec 
  lipse.emf.codegen/maven-metadata.xml                                                                                
  Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/emf/org.ec 
  lipse.emf.ecore.xmi/maven-metadata.xml                                                                              
  [INFO]                                                                                                              
  [INFO] --- clean:3.2.0:clean (default-clean) @ KSynthesis ---                                                       
  [INFO]                                                                                                              
  [INFO] --- resources:3.3.1:resources (default-resources) @ KSynthesis ---                                           
  [WARNING] Using platform encoding (UTF-8 actually) to copy filtered resources, i.e. build is platform dependent!    
  [INFO] skip non existing resourceDirectory                                                                          
  /Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/src/main/resources                                      
  [INFO]                                                                                                              
  [INFO] --- compiler:3.1:compile (default-compile) @ KSynthesis ---                                                  
  Downloading from central:                                                                                           
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-plugin-api/2.0.9/maven-plugin-api-2.0.9.pom             
  Downloaded from central:                                                                                            
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-plugin-api/2.0.9/maven-plugin-api-2.0.9.pom (1.5 kB at  
  4.8 kB/s)                                                                                                           
  Downloading from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven/2.0.9/maven-2.0.9.pom         
  Downloaded from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven/2.0.9/maven-2.0.9.pom (19 kB   
  at 320 kB/s)                                                                                                        
  Downloading from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-parent/8/maven-parent-8.pom   
  Downloaded from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-parent/8/maven-parent-8.pom    
  (24 kB at 271 kB/s)                                                                                                 
  Downloading from central:                                                                                           
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-artifact/2.0.9/maven-artifact-2.0.9.pom                 
  Downloaded from central:                                                                                            
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-artifact/2.0.9/maven-artifact-2.0.9.pom (1.6 kB at 28   
  kB/s)                                                                                                               
  Downloading from central:                                                                                           
  https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-utils/1.5.1/plexus-utils-1.5.1.pom                  
  Downloaded from central:                                                                                            
  https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-utils/1.5.1/plexus-utils-1.5.1.pom (2.3 kB at 31    
  kB/s)                                                                                                               
  Downloading from central:                                                                                           
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-core/2.0.9/maven-core-2.0.9.pom                         
  Downloaded from central:                                                                                            
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-core/2.0.9/maven-core-2.0.9.pom (7.8 kB at 120 kB/s)    
  Downloading from central:                                                                                           
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-settings/2.0.9/maven-settings-2.0.9.pom                 
  Downloaded from central:                                                                                            
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-settings/2.0.9/maven-settings-2.0.9.pom (2.1 kB at 33   
  kB/s)                                                                                                               
  Downloading from central:                                                                                           
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-model/2.0.9/maven-model-2.0.9.pom                       
  Downloaded from central:                                                                                            
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-model/2.0.9/maven-model-2.0.9.pom (3.1 kB at 54 kB/s)   
  Downloading from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-plugin-parameter-documenter/2 
  .0.9/maven-plugin-parameter-documenter-2.0.9.pom                                                                    
  Downloaded from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-plugin-parameter-documenter/2. 
  0.9/maven-plugin-parameter-documenter-2.0.9.pom (2.0 kB at 31 kB/s)                                                 
  Downloading from central:                                                                                           
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-profile/2.0.9/maven-profile-2.0.9.pom                   
  Downloaded from central:                                                                                            
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-profile/2.0.9/maven-profile-2.0.9.pom (2.0 kB at 24     
  kB/s)                                                                                                               
  Downloading from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-repository-metadata/2.0.9/mav 
  en-repository-metadata-2.0.9.pom                                                                                    
  Downloaded from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-repository-metadata/2.0.9/mave 
  n-repository-metadata-2.0.9.pom (1.9 kB at 31 kB/s)                                                                 
  Downloading from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-error-diagnostics/2.0.9/maven 
  -error-diagnostics-2.0.9.pom                                                                                        
  Downloaded from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-error-diagnostics/2.0.9/maven- 
  error-diagnostics-2.0.9.pom (1.7 kB at 32 kB/s)                                                                     
  Downloading from central:                                                                                           
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-project/2.0.9/maven-project-2.0.9.pom                   
  Downloaded from central:                                                                                            
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-project/2.0.9/maven-project-2.0.9.pom (2.7 kB at 43     
  kB/s)                                                                                                               
  Downloading from central:                                                                                           
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-artifact-manager/2.0.9/maven-artifact-manager-2.0.9.pom 
  Downloaded from central:                                                                                            
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-artifact-manager/2.0.9/maven-artifact-manager-2.0.9.pom 
  (2.7 kB at 33 kB/s)                                                                                                 
  Downloading from central:                                                                                           
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-plugin-registry/2.0.9/maven-plugin-registry-2.0.9.pom   
  Downloaded from central:                                                                                            
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-plugin-registry/2.0.9/maven-plugin-registry-2.0.9.pom   
  (2.0 kB at 31 kB/s)                                                                                                 
  Downloading from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-plugin-descriptor/2.0.9/maven 
  -plugin-descriptor-2.0.9.pom                                                                                        
  Downloaded from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-plugin-descriptor/2.0.9/maven- 
  plugin-descriptor-2.0.9.pom (2.1 kB at 35 kB/s)                                                                     
  Downloading from central:                                                                                           
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-monitor/2.0.9/maven-monitor-2.0.9.pom                   
  Downloaded from central:                                                                                            
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-monitor/2.0.9/maven-monitor-2.0.9.pom (1.3 kB at 19     
  kB/s)                                                                                                               
  Downloading from central:                                                                                           
  https://repo.maven.apache.org/maven2/org/apache/maven/shared/maven-shared-utils/0.1/maven-shared-utils-0.1.pom      
  Downloaded from central:                                                                                            
  https://repo.maven.apache.org/maven2/org/apache/maven/shared/maven-shared-utils/0.1/maven-shared-utils-0.1.pom (4.0 
  kB at 55 kB/s)                                                                                                      
  Downloading from central: https://repo.maven.apache.org/maven2/org/apache/maven/shared/maven-shared-components/18/m 
  aven-shared-components-18.pom                                                                                       
  Downloaded from central: https://repo.maven.apache.org/maven2/org/apache/maven/shared/maven-shared-components/18/ma 
  ven-shared-components-18.pom (4.9 kB at 87 kB/s)                                                                    
  Downloading from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-parent/22/maven-parent-22.pom 
  Downloaded from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-parent/22/maven-parent-22.pom  
  (30 kB at 458 kB/s)                                                                                                 
  Downloading from central: https://repo.maven.apache.org/maven2/org/apache/apache/11/apache-11.pom                   
  Downloaded from central: https://repo.maven.apache.org/maven2/org/apache/apache/11/apache-11.pom (15 kB at 251      
  kB/s)                                                                                                               
  Downloading from central:                                                                                           
  https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-compiler-api/2.2/plexus-compiler-api-2.2.pom        
  Downloaded from central:                                                                                            
  https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-compiler-api/2.2/plexus-compiler-api-2.2.pom (865 B 
  at 14 kB/s)                                                                                                         
  Downloading from central:                                                                                           
  https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-compiler/2.2/plexus-compiler-2.2.pom                
  Downloaded from central:                                                                                            
  https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-compiler/2.2/plexus-compiler-2.2.pom (3.6 kB at 66  
  kB/s)                                                                                                               
  Downloading from central:                                                                                           
  https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-utils/3.0.8/plexus-utils-3.0.8.pom                  
  Downloaded from central:                                                                                            
  https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-utils/3.0.8/plexus-utils-3.0.8.pom (3.1 kB at 44    
  kB/s)                                                                                                               
  Downloading from central: https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-compiler-manager/2.2/plex 
  us-compiler-manager-2.2.pom                                                                                         
  Downloaded from central: https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-compiler-manager/2.2/plexu 
  s-compiler-manager-2.2.pom (690 B at 11 kB/s)                                                                       
  Downloading from central:                                                                                           
  https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-compiler-javac/2.2/plexus-compiler-javac-2.2.pom    
  Downloaded from central:                                                                                            
  https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-compiler-javac/2.2/plexus-compiler-javac-2.2.pom    
  (769 B at 13 kB/s)                                                                                                  
  Downloading from central:                                                                                           
  https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-compilers/2.2/plexus-compilers-2.2.pom              
  Downloaded from central:                                                                                            
  https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-compilers/2.2/plexus-compilers-2.2.pom (1.2 kB at   
  14 kB/s)                                                                                                            
  Downloading from central: https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-container-default/1.5.5/p 
  lexus-container-default-1.5.5.pom                                                                                   
  Downloaded from central: https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-container-default/1.5.5/pl 
  exus-container-default-1.5.5.pom (2.8 kB at 44 kB/s)                                                                
  Downloading from central:                                                                                           
  https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-classworlds/2.2.2/plexus-classworlds-2.2.2.pom      
  Downloaded from central:                                                                                            
  https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-classworlds/2.2.2/plexus-classworlds-2.2.2.pom (4.0 
  kB at 68 kB/s)                                                                                                      
  Downloading from central:                                                                                           
  https://repo.maven.apache.org/maven2/org/apache/xbean/xbean-reflect/3.4/xbean-reflect-3.4.pom                       
  Downloaded from central:                                                                                            
  https://repo.maven.apache.org/maven2/org/apache/xbean/xbean-reflect/3.4/xbean-reflect-3.4.pom (2.8 kB at 51 kB/s)   
  Downloading from central: https://repo.maven.apache.org/maven2/org/apache/xbean/xbean/3.4/xbean-3.4.pom             
  Downloaded from central: https://repo.maven.apache.org/maven2/org/apache/xbean/xbean/3.4/xbean-3.4.pom (19 kB at    
  325 kB/s)                                                                                                           
  Downloading from central: https://repo.maven.apache.org/maven2/log4j/log4j/1.2.12/log4j-1.2.12.pom                  
  Downloaded from central: https://repo.maven.apache.org/maven2/log4j/log4j/1.2.12/log4j-1.2.12.pom (145 B at 2.5     
  kB/s)                                                                                                               
  Downloading from central:                                                                                           
  https://repo.maven.apache.org/maven2/commons-logging/commons-logging-api/1.1/commons-logging-api-1.1.pom            
  Downloaded from central:                                                                                            
  https://repo.maven.apache.org/maven2/commons-logging/commons-logging-api/1.1/commons-logging-api-1.1.pom (5.3 kB at 
  52 kB/s)                                                                                                            
  Downloading from central:                                                                                           
  https://repo.maven.apache.org/maven2/com/google/collections/google-collections/1.0/google-collections-1.0.pom       
  Downloaded from central:                                                                                            
  https://repo.maven.apache.org/maven2/com/google/collections/google-collections/1.0/google-collections-1.0.pom (2.5  
  kB at 36 kB/s)                                                                                                      
  Downloading from central: https://repo.maven.apache.org/maven2/com/google/google/1/google-1.pom                     
  Downloaded from central: https://repo.maven.apache.org/maven2/com/google/google/1/google-1.pom (1.6 kB at 24 kB/s)  
  Downloading from central: https://repo.maven.apache.org/maven2/junit/junit/3.8.2/junit-3.8.2.pom                    
  Downloaded from central: https://repo.maven.apache.org/maven2/junit/junit/3.8.2/junit-3.8.2.pom (747 B at 12 kB/s)  
  Downloading from central:                                                                                           
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-plugin-api/2.0.9/maven-plugin-api-2.0.9.jar             
  Downloading from central:                                                                                           
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-artifact/2.0.9/maven-artifact-2.0.9.jar                 
  Downloading from central:                                                                                           
  https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-utils/1.5.1/plexus-utils-1.5.1.jar                  
  Downloading from central:                                                                                           
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-core/2.0.9/maven-core-2.0.9.jar                         
  Downloading from central:                                                                                           
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-settings/2.0.9/maven-settings-2.0.9.jar                 
  Downloaded from central:                                                                                            
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-artifact/2.0.9/maven-artifact-2.0.9.jar (89 kB at 917   
  kB/s)                                                                                                               
  Downloading from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-plugin-parameter-documenter/2 
  .0.9/maven-plugin-parameter-documenter-2.0.9.jar                                                                    
  Downloaded from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-plugin-parameter-documenter/2. 
  0.9/maven-plugin-parameter-documenter-2.0.9.jar (21 kB at 118 kB/s)                                                 
  Downloading from central:                                                                                           
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-profile/2.0.9/maven-profile-2.0.9.jar                   
  Downloaded from central:                                                                                            
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-plugin-api/2.0.9/maven-plugin-api-2.0.9.jar (13 kB at   
  68 kB/s)                                                                                                            
  Downloading from central:                                                                                           
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-model/2.0.9/maven-model-2.0.9.jar                       
  Downloaded from central:                                                                                            
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-settings/2.0.9/maven-settings-2.0.9.jar (49 kB at 243   
  kB/s)                                                                                                               
  Downloading from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-repository-metadata/2.0.9/mav 
  en-repository-metadata-2.0.9.jar                                                                                    
  Downloaded from central:                                                                                            
  https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-utils/1.5.1/plexus-utils-1.5.1.jar (211 kB at 836   
  kB/s)                                                                                                               
  Downloading from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-error-diagnostics/2.0.9/maven 
  -error-diagnostics-2.0.9.jar                                                                                        
  Downloaded from central:                                                                                            
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-core/2.0.9/maven-core-2.0.9.jar (160 kB at 576 kB/s)    
  Downloading from central:                                                                                           
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-project/2.0.9/maven-project-2.0.9.jar                   
  Downloaded from central:                                                                                            
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-profile/2.0.9/maven-profile-2.0.9.jar (35 kB at 124     
  kB/s)                                                                                                               
  Downloading from central:                                                                                           
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-plugin-registry/2.0.9/maven-plugin-registry-2.0.9.jar   
  Downloaded from central:                                                                                            
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-model/2.0.9/maven-model-2.0.9.jar (87 kB at 284 kB/s)   
  Downloading from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-plugin-descriptor/2.0.9/maven 
  -plugin-descriptor-2.0.9.jar                                                                                        
  Downloaded from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-repository-metadata/2.0.9/mave 
  n-repository-metadata-2.0.9.jar (25 kB at 78 kB/s)                                                                  
  Downloading from central:                                                                                           
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-artifact-manager/2.0.9/maven-artifact-manager-2.0.9.jar 
  Downloaded from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-error-diagnostics/2.0.9/maven- 
  error-diagnostics-2.0.9.jar (14 kB at 42 kB/s)                                                                      
  Downloading from central:                                                                                           
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-monitor/2.0.9/maven-monitor-2.0.9.jar                   
  Downloaded from central:                                                                                            
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-plugin-registry/2.0.9/maven-plugin-registry-2.0.9.jar   
  (29 kB at 80 kB/s)                                                                                                  
  Downloading from central:                                                                                           
  https://repo.maven.apache.org/maven2/org/apache/maven/shared/maven-shared-utils/0.1/maven-shared-utils-0.1.jar      
  Downloaded from central:                                                                                            
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-project/2.0.9/maven-project-2.0.9.jar (122 kB at 311    
  kB/s)                                                                                                               
  Downloading from central:                                                                                           
  https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-compiler-api/2.2/plexus-compiler-api-2.2.jar        
  Downloaded from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-plugin-descriptor/2.0.9/maven- 
  plugin-descriptor-2.0.9.jar (37 kB at 91 kB/s)                                                                      
  Downloading from central: https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-compiler-manager/2.2/plex 
  us-compiler-manager-2.2.jar                                                                                         
  Downloaded from central:                                                                                            
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-monitor/2.0.9/maven-monitor-2.0.9.jar (10 kB at 25      
  kB/s)                                                                                                               
  Downloading from central:                                                                                           
  https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-compiler-javac/2.2/plexus-compiler-javac-2.2.jar    
  Downloaded from central:                                                                                            
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-artifact-manager/2.0.9/maven-artifact-manager-2.0.9.jar 
  (58 kB at 137 kB/s)                                                                                                 
  Downloading from central: https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-container-default/1.5.5/p 
  lexus-container-default-1.5.5.jar                                                                                   
  Downloaded from central:                                                                                            
  https://repo.maven.apache.org/maven2/org/apache/maven/shared/maven-shared-utils/0.1/maven-shared-utils-0.1.jar (155 
  kB at 327 kB/s)                                                                                                     
  Downloading from central:                                                                                           
  https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-classworlds/2.2.2/plexus-classworlds-2.2.2.jar      
  Downloaded from central:                                                                                            
  https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-compiler-api/2.2/plexus-compiler-api-2.2.jar (25 kB 
  at 52 kB/s)                                                                                                         
  Downloading from central:                                                                                           
  https://repo.maven.apache.org/maven2/org/apache/xbean/xbean-reflect/3.4/xbean-reflect-3.4.jar                       
  Downloaded from central:                                                                                            
  https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-compiler-javac/2.2/plexus-compiler-javac-2.2.jar    
  (19 kB at 37 kB/s)                                                                                                  
  Downloading from central: https://repo.maven.apache.org/maven2/log4j/log4j/1.2.12/log4j-1.2.12.jar                  
  Downloaded from central: https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-compiler-manager/2.2/plexu 
  s-compiler-manager-2.2.jar (4.6 kB at 8.3 kB/s)                                                                     
  Downloading from central:                                                                                           
  https://repo.maven.apache.org/maven2/commons-logging/commons-logging-api/1.1/commons-logging-api-1.1.jar            
  Downloaded from central:                                                                                            
  https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-classworlds/2.2.2/plexus-classworlds-2.2.2.jar (46  
  kB at 82 kB/s)                                                                                                      
  Downloading from central:                                                                                           
  https://repo.maven.apache.org/maven2/com/google/collections/google-collections/1.0/google-collections-1.0.jar       
  Downloaded from central:                                                                                            
  https://repo.maven.apache.org/maven2/org/apache/xbean/xbean-reflect/3.4/xbean-reflect-3.4.jar (134 kB at 225 kB/s)  
  Downloading from central: https://repo.maven.apache.org/maven2/junit/junit/3.8.2/junit-3.8.2.jar                    
  Downloaded from central: https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-container-default/1.5.5/pl 
  exus-container-default-1.5.5.jar (217 kB at 362 kB/s)                                                               
  Downloaded from central:                                                                                            
  https://repo.maven.apache.org/maven2/commons-logging/commons-logging-api/1.1/commons-logging-api-1.1.jar (45 kB at  
  67 kB/s)                                                                                                            
  Downloaded from central: https://repo.maven.apache.org/maven2/log4j/log4j/1.2.12/log4j-1.2.12.jar (358 kB at 493    
  kB/s)                                                                                                               
  Downloaded from central: https://repo.maven.apache.org/maven2/junit/junit/3.8.2/junit-3.8.2.jar (121 kB at 162      
  kB/s)                                                                                                               
  Downloaded from central:                                                                                            
  https://repo.maven.apache.org/maven2/com/google/collections/google-collections/1.0/google-collections-1.0.jar (640  
  kB at 757 kB/s)                                                                                                     
  [INFO] Changes detected - recompiling the module!                                                                   
  [WARNING] File encoding has not been set, using platform encoding UTF-8, i.e. build is platform dependent!          
  [INFO] Compiling 70 source files to /Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/target/classes      
  [INFO] -------------------------------------------------------------                                                
  [ERROR] COMPILATION ERROR :                                                                                         
  [INFO] -------------------------------------------------------------                                                
  [ERROR] Source option 5 is no longer supported. Use 8 or later.                                                     
  [ERROR] Target option 5 is no longer supported. Use 8 or later.                                                     
  [INFO] 2 errors                                                                                                     
  [INFO] -------------------------------------------------------------                                                
  [INFO] ------------------------------------------------------------------------                                     
  [INFO] BUILD FAILURE                                                                                                
  [INFO] ------------------------------------------------------------------------                                     
  [INFO] Total time:  4.534 s                                                                                         
  [INFO] Finished at: 2026-01-07T22:50:29+01:00                                                                       
  [INFO] ------------------------------------------------------------------------                                     
  [ERROR] Failed to execute goal org.apache.maven.plugins:maven-compiler-plugin:3.1:compile (default-compile) on      
  project KSynthesis: Compilation failure: Compilation failure:                                                       
  [ERROR] Source option 5 is no longer supported. Use 8 or later.                                                     
  [ERROR] Target option 5 is no longer supported. Use 8 or later.                                                     
  [ERROR] -> [Help 1]                                                                                                 
  [ERROR]                                                                                                             
  [ERROR] To see the full stack trace of the errors, re-run Maven with the -e switch.                                 
  [ERROR] Re-run Maven using the -X switch to enable full debug logging.                                              
  [ERROR]                                                                                                             
  [ERROR] For more information about the errors and possible solutions, please read the following articles:           
  [ERROR] [Help 1] http://cwiki.apache.org/confluence/display/MAVEN/MojoFailureException please fix it                

⏺ The build is failing because the project is configured to use Java 5, which is no longer supported. I need to update the pom.xml to use Java 8 or later.

⏺ Read(pom.xml)
  ⎿  Read 199 lines

⏺ I see the issue. The <source/> and <target/> tags are empty in the maven-compiler-plugin configuration. I'll update them to use Java 8.

⏺ Update(pom.xml)
  ⎿  Added 2 lines, removed 2 lines                                                                                
      166          <artifactId>maven-compiler-plugin</artifactId>
      167          <version>3.1</version>
      168          <configuration>
      169 -          <source/>                                                                                     
      170 -          <target/>                                                                                     
      169 +          <source>1.8</source>                                                                          
      170 +          <target>1.8</target>                                                                          
      171          </configuration>
      172        </plugin>
      173        

⏺ I've updated the Java source and target version to 1.8. Now run the build again:

⏺ Bash(mvn clean install) timeout: 5m 0s
  ⎿  Error: Exit code 1
     [INFO] Scanning for projects...
     [INFO] 
     [INFO] ---------------< fr.inria.familiar.foreverse:KSynthesis >---------------
     [INFO] Building KSynthesis 0.0.1-SNAPSHOT
     [INFO]   from pom.xml
     [INFO] --------------------------------[ jar ]---------------------------------
     [INFO] 
     [INFO] --- clean:3.2.0:clean (default-clean) @ KSynthesis ---
     [INFO] Deleting /Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/target
     … +81 lines (ctrl+o to see all)

⏺ The Java version is fixed, but now there are compilation errors due to missing FAMILIAR dependency packages. The project depends on FAMILIAR-Standalone and FAMILIAR-Test with provided scope, but those classes appear to be missing. Let me check the lib folder.

⏺ Bash(ls -la /Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/)
  ⎿  total 14608                                                
     drwxr-xr-x@ 11 mathieuacher  staff      352 Jan  7 22:07 .
     drwxr-xr-x@ 10 mathieuacher  staff      320 Jan  7 22:52 ..
     … +9 lines (ctrl+o to expand)

⏺ The FAMILIAR jars are not present in the lib folder. The project depends on FAMILIAR-Standalone and FAMILIAR-Test (version 1.0.10) which are marked as provided scope but aren't available.

  The compilation errors are mainly in GUI-related classes that depend on FAMILIAR's GUI components. You have a few options:

  1. Get the FAMILIAR jars: If you have access to the FAMILIAR project, install the jars into your local Maven repository or add them to the lib folder.
  2. Exclude GUI sources: If you only need the core functionality (not the GUI), I can exclude the gui package from compilation.
  3. Skip tests: The -DskipTests flag won't help here since this is a compile error, not a test failure.

  Which approach would you prefer? If you have the FAMILIAR jars available, I can help configure them. Otherwise, I can exclude the problematic GUI files from the build.

✻ Brewed for 1m 6s

╭─── Claude Code v2.1.1 ─────────────────────────────────────────────────────────────────────────────────────────────────╮
│                                                    │ Tips for getting started                                          │
│                    Welcome back!                   │ Run /init to create a CLAUDE.md file with instructions for Claude │
│                                                    │ ───────────────────────────────────────────────────────────────── │
│                       ▐▛███▜▌                      │ Recent activity                                                   │
│                      ▝▜█████▛▘                     │ No recent activity                                                │
│                        ▘▘ ▝▝                       │                                                                   │
│                                                    │                                                                   │
│  Opus 4.5 · Claude Max · mathieu.acher@irisa.fr's  │                                                                   │
│  Organization                                      │                                                                   │
│      ~/SANDBOX/FOReverSE-KSynthesis/KSynthesis     │                                                                   │
╰────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────╯
─────────────────────────────────────────── Ctrl+E to show 11 previous messages ──────────────────────────────────────────

⏺ I've updated the Java source and target version to 1.8. Now run the build agai10:51 PM  claude-opus-4-5-20251101

⏺ Bash(mvn clean install) timeout: 5m 0s
  ⎿  Error: Exit code 1
     [INFO] Scanning for projects...
     [INFO] 
     [INFO] ---------------< fr.inria.familiar.foreverse:KSynthesis >---------------
     [INFO] Building KSynthesis 0.0.1-SNAPSHOT
     [INFO]   from pom.xml
     [INFO] --------------------------------[ jar ]---------------------------------
     [INFO] 
     [INFO] --- clean:3.2.0:clean (default-clean) @ KSynthesis ---
     [INFO] Deleting /Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/target
     [INFO] 
     [INFO] --- resources:3.3.1:resources (default-resources) @ KSynthesis ---
     [WARNING] Using platform encoding (UTF-8 actually) to copy filtered resources, i.e. build is platform dependent!
     [INFO] skip non existing resourceDirectory 
     /Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/src/main/resources
     [INFO] 
     [INFO] --- compiler:3.1:compile (default-compile) @ KSynthesis ---
     [INFO] Changes detected - recompiling the module!
     [WARNING] File encoding has not been set, using platform encoding UTF-8, i.e. build is platform dependent!
     [INFO] Compiling 70 source files to /Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/target/classes
     [INFO] -------------------------------------------------------------
     [WARNING] COMPILATION WARNING : 
     [INFO] -------------------------------------------------------------
     [WARNING] 
     /Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/src/foreverse/ksynthesis/InteractiveFMSynthesizer.java: 
     Some input files use or override a deprecated API.
     [WARNING] 
     /Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/src/foreverse/ksynthesis/InteractiveFMSynthesizer.java: 
     Recompile with -Xlint:deprecation for details.
     [WARNING] /Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/src/foreverse/ksynthesis/gui/CommonParentSelecti
     onDialog.java: /Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/src/foreverse/ksynthesis/gui/CommonParentSe
     lectionDialog.java uses unchecked or unsafe operations.
     [WARNING] /Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/src/foreverse/ksynthesis/gui/CommonParentSelecti
     onDialog.java: Recompile with -Xlint:unchecked for details.
     [INFO] 4 warnings 
     [INFO] -------------------------------------------------------------
     [INFO] -------------------------------------------------------------
     [ERROR] COMPILATION ERROR : 
     [INFO] -------------------------------------------------------------
     [ERROR] /Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/src/foreverse/ksynthesis/gui/ClusteringMetricSelec
     tionListener.java:[18,23] package fr.familiar.gui does not exist
     [ERROR] /Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/src/foreverse/ksynthesis/gui/ClusteringMetricSelec
     tionListener.java:[19,23] package fr.familiar.gui does not exist
     [ERROR] /Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/src/foreverse/ksynthesis/gui/FMSynthesisEnvironmen
     t.java:[33,23] package fr.familiar.gui does not exist
     [ERROR] /Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/src/foreverse/ksynthesis/gui/FMSynthesisEnvironmen
     t.java:[34,23] package fr.familiar.gui does not exist
     [ERROR] /Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/src/foreverse/ksynthesis/metrics/ZhangEditDistance
     .java:[3,36] package fr.familiar.fm.converter.tvl does not exist
     [ERROR] /Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/src/foreverse/ksynthesis/metrics/ZhangEditDistance
     .java:[225,44] cannot find symbol
       symbol:   class Couple
       location: class foreverse.ksynthesis.metrics.ZhangEditDistance
     [ERROR] /Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/src/foreverse/ksynthesis/gui/WordNetPropertyFileCh
     ooser.java:[11,23] package fr.familiar.gui does not exist
     [ERROR] /Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/src/foreverse/ksynthesis/gui/SimilarityMetricSelec
     tionListener.java:[18,23] package fr.familiar.gui does not exist
     [ERROR] /Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/src/foreverse/ksynthesis/gui/SimilarityMetricSelec
     tionListener.java:[19,23] package fr.familiar.gui does not exist
     [ERROR] /Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/src/foreverse/ksynthesis/gui/ClusteringMetricSelec
     tionListener.java:[31,43] package Tab2EnvVar does not exist
     [ERROR] /Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/src/foreverse/ksynthesis/gui/ClusteringMetricSelec
     tionListener.java:[68,73] cannot find symbol
       symbol:   variable FamiliarEditor
       location: class foreverse.ksynthesis.gui.ClusteringMetricSelectionListener
     [ERROR] /Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/src/foreverse/ksynthesis/gui/FMSynthesisEnvironmen
     t.java:[72,32] package FamiliarConsole does not exist
     [ERROR] /Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/src/foreverse/ksynthesis/gui/FMSynthesisEnvironmen
     t.java:[73,27] package Tab2EnvVar does not exist
     [ERROR] /Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/src/foreverse/ksynthesis/gui/FMSynthesisEnvironmen
     t.java:[167,32] package FamiliarConsole does not exist
     [ERROR] /Users/mathieu

     ... [2896 characters truncated] ...

     her/SANDBOX/FOReverSE-KSynthesis/KSynthesis/src/foreverse/ksynthesis/gui/ClusteringMetricSelectionListener.java:[19,23
     ] package fr.familiar.gui does not exist
     [ERROR] /Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/src/foreverse/ksynthesis/gui/FMSynthesisEnvironmen
     t.java:[33,23] package fr.familiar.gui does not exist
     [ERROR] /Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/src/foreverse/ksynthesis/gui/FMSynthesisEnvironmen
     t.java:[34,23] package fr.familiar.gui does not exist
     [ERROR] /Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/src/foreverse/ksynthesis/metrics/ZhangEditDistance
     .java:[3,36] package fr.familiar.fm.converter.tvl does not exist
     [ERROR] /Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/src/foreverse/ksynthesis/metrics/ZhangEditDistance
     .java:[225,44] cannot find symbol
     [ERROR]   symbol:   class Couple
     [ERROR]   location: class foreverse.ksynthesis.metrics.ZhangEditDistance
     [ERROR] /Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/src/foreverse/ksynthesis/gui/WordNetPropertyFileCh
     ooser.java:[11,23] package fr.familiar.gui does not exist
     [ERROR] /Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/src/foreverse/ksynthesis/gui/SimilarityMetricSelec
     tionListener.java:[18,23] package fr.familiar.gui does not exist
     [ERROR] /Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/src/foreverse/ksynthesis/gui/SimilarityMetricSelec
     tionListener.java:[19,23] package fr.familiar.gui does not exist
     [ERROR] /Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/src/foreverse/ksynthesis/gui/ClusteringMetricSelec
     tionListener.java:[31,43] package Tab2EnvVar does not exist
     [ERROR] /Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/src/foreverse/ksynthesis/gui/ClusteringMetricSelec
     tionListener.java:[68,73] cannot find symbol
     [ERROR]   symbol:   variable FamiliarEditor
     [ERROR]   location: class foreverse.ksynthesis.gui.ClusteringMetricSelectionListener
     [ERROR] /Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/src/foreverse/ksynthesis/gui/FMSynthesisEnvironmen
     t.java:[72,32] package FamiliarConsole does not exist
     [ERROR] /Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/src/foreverse/ksynthesis/gui/FMSynthesisEnvironmen
     t.java:[73,27] package Tab2EnvVar does not exist
     [ERROR] /Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/src/foreverse/ksynthesis/gui/FMSynthesisEnvironmen
     t.java:[167,32] package FamiliarConsole does not exist
     [ERROR] /Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/src/foreverse/ksynthesis/gui/FMSynthesisEnvironmen
     t.java:[170,27] package Tab2EnvVar does not exist
     [ERROR] /Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/src/foreverse/ksynthesis/gui/FMSynthesisEnvironmen
     t.java:[212,59] package Tab2EnvVar does not exist
     [ERROR] /Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/src/foreverse/ksynthesis/gui/FMSynthesisEnvironmen
     t.java:[235,59] package Tab2EnvVar does not exist
     [ERROR] /Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/src/foreverse/ksynthesis/gui/FMSynthesisEnvironmen
     t.java:[251,59] package Tab2EnvVar does not exist
     [ERROR] /Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/src/foreverse/ksynthesis/gui/FMSynthesisEnvironmen
     t.java:[270,27] package Tab2EnvVar does not exist
     [ERROR] 
     /Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/src/foreverse/ksynthesis/gui/ClusterViewer.java:[163,84] 
     incompatible types: java.util.Enumeration<javax.swing.tree.TreeNode> cannot be converted to 
     java.util.Enumeration<javax.swing.tree.DefaultMutableTreeNode>
     [ERROR] 
     /Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/src/foreverse/ksynthesis/gui/CliqueViewer.java:[113,84] 
     incompatible types: java.util.Enumeration<javax.swing.tree.TreeNode> cannot be converted to 
     java.util.Enumeration<javax.swing.tree.DefaultMutableTreeNode>
     [ERROR] /Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/src/foreverse/ksynthesis/gui/WordNetPropertyFileCh
     ooser.java:[27,57] cannot find symbol
     [ERROR]   symbol:   variable FamiliarEditor
     [ERROR]   location: class foreverse.ksynthesis.gui.WordNetPropertyFileChooser
     [ERROR] /Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/src/foreverse/ksynthesis/gui/SimilarityMetricSelec
     tionListener.java:[31,43] package Tab2EnvVar does not exist
     [ERROR] /Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/src/foreverse/ksynthesis/gui/SimilarityMetricSelec
     tionListener.java:[77,73] cannot find symbol
     [ERROR]   symbol:   variable FamiliarEditor
     [ERROR]   location: class foreverse.ksynthesis.gui.SimilarityMetricSelectionListener
     [ERROR] -> [Help 1]
     [ERROR] 
     [ERROR] To see the full stack trace of the errors, re-run Maven with the -e switch.
     [ERROR] Re-run Maven using the -X switch to enable full debug logging.
     [ERROR] 
     [ERROR] For more information about the errors and possible solutions, please read the following articles:
     [ERROR] [Help 1] http://cwiki.apache.org/confluence/display/MAVEN/MojoFailureException

⏺ The Java version is fixed, but now there are compilation errors due to missing10:52 PMR claude-opus-4-5-20251101 project depends on FAMILIAR-Standalone and FAMILIAR-Test with provided scope, but those classes appear to be missing. Let me check the lib folder.

⏺ Bash(ls -la /Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/)
  ⎿  total 14608                                                                                    
     drwxr-xr-x@ 11 mathieuacher  staff      352 Jan  7 22:07 .
     drwxr-xr-x@ 10 mathieuacher  staff      320 Jan  7 22:52 ..
     -rw-r--r--@  1 mathieuacher  staff   235304 Jan  7 22:07 extjwnl-1.6.9.jar
     -rw-r--r--@  1 mathieuacher  staff  2243036 Jan  7 22:07 guava-17.0.jar
     -rw-r--r--@  1 mathieuacher  staff    15084 Jan  7 22:07 hac.jar
     -rw-r--r--@  1 mathieuacher  staff    13582 Jan  7 22:07 javacsv.jar
     -rw-r--r--@  1 mathieuacher  staff   625140 Jan  7 22:07 jgraphx.jar
     drwxr-xr-x@ 26 mathieuacher  staff      832 Jan  7 22:07 local
     -rw-r--r--@  1 mathieuacher  staff   133555 Jan  7 22:07 simmetrics_jar_v1_6_2_d07_02_07.jar
     -rw-r--r--@  1 mathieuacher  staff  4199427 Jan  7 22:07 sspace-2.0.3-jar-with-dependencies.jar
     drwxr-xr-x@ 19 mathieuacher  staff      608 Jan  7 22:07 wikipedia-miner

∴ Thinking…

  I don't see the FAMILIAR jars in the lib directory. The pom.xml references:
  - fr.inria.familiar:FAMILIAR-Standalone:1.0.10 (provided scope)
  - fr.inria.familiar:FAMILIAR-Test:1.0.10 (provided scope)

  But these aren't in the lib folder. They would need to be available either from Maven Central or from the local
  repository. The provided scope means they should be available during compilation but won't be packaged.

  Since these classes are missing and FAMILIAR seems to be an external project, the options are:
  1. Find and include the FAMILIAR jars in the lib folder
  2. Exclude the GUI-related source files that depend on FAMILIAR GUI (since they're GUI-specific)
  3. See if the FAMILIAR project is available elsewhere

  Let me check if there's a way to install the FAMILIAR dependency or if we can exclude the problematic files. First, let
  me see what files are causing issues:
  - foreverse/ksynthesis/gui/ClusteringMetricSelectionListener.java
  - foreverse/ksynthesis/gui/FMSynthesisEnvironment.java
  - foreverse/ksynthesis/metrics/ZhangEditDistance.java
  - foreverse/ksynthesis/gui/WordNetPropertyFileChooser.java
  - foreverse/ksynthesis/gui/SimilarityMetricSelectionListener.java
  - foreverse/ksynthesis/gui/ClusterViewer.java
  - foreverse/ksynthesis/gui/CliqueViewer.java

  Most of these are in the gui package. One approach would be to exclude the gui package from compilation if the FAMILIAR
  dependency isn't available. But that seems like a significant change to the project structure.

  Let me check if this is an expected issue or if there's documentation about how to build this project.

⏺ The FAMILIAR jars are not present in the lib folder. The project depends on FA10:52 PMtaclaude-opus-4-5-20251101t (version 1.0.10) which are marked as provided scope but aren't available.

  The compilation errors are mainly in GUI-related classes that depend on FAMILIAR's GUI components. You have a few options:

  1. Get the FAMILIAR jars: If you have access to the FAMILIAR project, install the jars into your local Maven repository or add them to the lib folder.
  2. Exclude GUI sources: If you only need the core functionality (not the GUI), I can exclude the gui package from compilation.
  3. Skip tests: The -DskipTests flag won't help here since this is a compile error, not a test failure.

  Which approach would you prefer? If you have the FAMILIAR jars available, I can help configure them. Otherwise, I can exclude the problematic GUI files from the build.

✻ Worked for 1m 6s

╭─── Claude Code v2.1.1 ─────────────────────────────────────────────╮
│                                                    │ Tips for      │
│                    Welcome back!                   │ getting       │
│                                                    │ started       │
│                       ▐▛███▜▌                      │ Run /init to… │
│                      ▝▜█████▛▘                     │ ───────────── │
│                        ▘▘ ▝▝                       │ Recent        │
│                                                    │ activity      │
│  Opus 4.5 · Claude Max · mathieu.acher@irisa.fr's  │ No recent ac… │
│  Organization                                      │               │
│      ~/SANDBOX/FOReverSE-KSynthesis/KSynthesis     │               │
╰────────────────────────────────────────────────────────────────────╯

❯ mvn clean install                                               
  [INFO] Scanning for projects...                                 
  [INFO]                                                          
  [INFO] ---------------< fr.inria.familiar.foreverse:KSynthesis  
  >---------------                                                
  [INFO] Building KSynthesis 0.0.1-SNAPSHOT                       
  [INFO]   from pom.xml                                           
  [INFO] --------------------------------[ jar                    
  ]---------------------------------                              
  Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReve 
  rSE-KSynthesis/KSynthesis/lib/org/eclipse/ui/maven-metadata.xml 
  Downloading from lib:                                           
  file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthe 
  sis/lib/org/eclipse/core/runtime/maven-metadata.xml             
  Downloading from lib:                                           
  file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthe 
  sis/lib/org/eclipse/osgi/maven-metadata.xml                     
  Downloading from lib:                                           
  file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthe 
  sis/lib/org/eclipse/equinox/common/maven-metadata.xml           
  Downloading from lib:                                           
  file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthe 
  sis/lib/org/eclipse/core/jobs/maven-metadata.xml                
  Downloading from lib:                                           
  file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthe 
  sis/lib/org/eclipse/equinox/registry/maven-metadata.xml         
  Downloading from lib:                                           
  file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthe 
  sis/lib/org/eclipse/equinox/preferences/maven-metadata.xml      
  Downloading from lib:                                           
  file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthe 
  sis/lib/org/eclipse/core/contenttype/maven-metadata.xml         
  Downloading from lib:                                           
  file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthe 
  sis/lib/org/eclipse/equinox/app/maven-metadata.xml              
  Downloading from lib:                                           
  file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthe 
  sis/lib/org/eclipse/swt/maven-metadata.xml                      
  Downloading from lib:                                           
  file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthe 
  sis/lib/org/eclipse/jface/maven-metadata.xml                    
  Downloading from lib:                                           
  file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthe 
  sis/lib/org/eclipse/core/commands/maven-metadata.xml            
  Downloading from lib:                                           
  file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthe 
  sis/lib/org/eclipse/ui/workbench/maven-metadata.xml             
  Downloading from lib:                                           
  file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthe 
  sis/lib/org/eclipse/help/maven-metadata.xml                     
  Downloading from lib:                                           
  file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthe 
  sis/lib/org/eclipse/core/expressions/maven-metadata.xml         
  Downloading from lib:                                           
  file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthe 
  sis/lib/org/eclipse/jface/databinding/maven-metadata.xml        
  Downloading from lib:                                           
  file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthe 
  sis/lib/org/eclipse/core/databinding/maven-metadata.xml         
  Downloading from lib:                                           
  file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthe 
  sis/lib/org/eclipse/jface/text/maven-metadata.xml               
  Downloading from lib:                                           
  file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthe 
  sis/lib/org/eclipse/text/maven-metadata.xml                     
  Downloading from lib:                                           
  file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthe 
  sis/lib/org/eclipse/ui/workbench/texteditor/maven-metadata.xml  
  Downloading from lib:                                           
  file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthe 
  sis/lib/org/eclipse/core/filesystem/maven-metadata.xml          
  Downloading from lib:                                           
  file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthe 
  sis/lib/org/eclipse/core/variables/maven-metadata.xml           
  Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReve 
  rSE-KSynthesis/KSynthesis/lib/org/eclipse/platform/org.eclipse. 
  core.runtime/maven-metadata.xml                                 
  Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReve 
  rSE-KSynthesis/KSynthesis/lib/org/eclipse/platform/org.eclipse. 
  equinox.common/maven-metadata.xml                               
  Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReve 
  rSE-KSynthesis/KSynthesis/lib/org/eclipse/platform/org.eclipse. 
  core.jobs/maven-metadata.xml                                    
  Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReve 
  rSE-KSynthesis/KSynthesis/lib/org/eclipse/platform/org.eclipse. 
  equinox.registry/maven-metadata.xml                             
  Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReve 
  rSE-KSynthesis/KSynthesis/lib/org/eclipse/platform/org.eclipse. 
  equinox.preferences/maven-metadata.xml                          
  Downloading from lib:                                           
  file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthe 
  sis/lib/org/osgi/org.osgi.service.prefs/maven-metadata.xml      
  Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReve 
  rSE-KSynthesis/KSynthesis/lib/org/eclipse/platform/org.eclipse. 
  core.contenttype/maven-metadata.xml                             
  Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReve 
  rSE-KSynthesis/KSynthesis/lib/org/eclipse/platform/org.eclipse. 
  equinox.app/maven-metadata.xml                                  
  Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReve 
  rSE-KSynthesis/KSynthesis/lib/org/eclipse/platform/org.eclipse. 
  core.resources/maven-metadata.xml                               
  Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReve 
  rSE-KSynthesis/KSynthesis/lib/org/eclipse/platform/org.eclipse. 
  core.expressions/maven-metadata.xml                             
  Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReve 
  rSE-KSynthesis/KSynthesis/lib/org/eclipse/platform/org.eclipse. 
  core.filesystem/maven-metadata.xml                              
  Downloading from lib:                                           
  file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthe 
  sis/lib/org/eclipse/jdt/org.eclipse.jdt.core/maven-metadata.xml 
  Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReve 
  rSE-KSynthesis/KSynthesis/lib/org/eclipse/platform/org.eclipse. 
  text/maven-metadata.xml                                         
  Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReve 
  rSE-KSynthesis/KSynthesis/lib/org/eclipse/platform/org.eclipse. 
  core.commands/maven-metadata.xml                                
  Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReve 
  rSE-KSynthesis/KSynthesis/lib/org/eclipse/jdt/org.eclipse.jdt.l 
  aunching/maven-metadata.xml                                     
  Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReve 
  rSE-KSynthesis/KSynthesis/lib/org/eclipse/platform/org.eclipse. 
  debug.core/maven-metadata.xml                                   
  Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReve 
  rSE-KSynthesis/KSynthesis/lib/org/eclipse/platform/org.eclipse. 
  core.variables/maven-metadata.xml                               
  Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReve 
  rSE-KSynthesis/KSynthesis/lib/org/eclipse/jdt/org.eclipse.jdt.d 
  ebug/maven-metadata.xml                                         
  Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReve 
  rSE-KSynthesis/KSynthesis/lib/org/eclipse/emf/org.eclipse.emf.c 
  odegen/maven-metadata.xml                                       
  Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReve 
  rSE-KSynthesis/KSynthesis/lib/org/eclipse/emf/org.eclipse.emf.e 
  core.xmi/maven-metadata.xml                                     
  [INFO]                                                          
  [INFO] --- clean:3.2.0:clean (default-clean) @ KSynthesis ---   
  [INFO]                                                          
  [INFO] --- resources:3.3.1:resources (default-resources) @      
  KSynthesis ---                                                  
  [WARNING] Using platform encoding (UTF-8 actually) to copy      
  filtered resources, i.e. build is platform dependent!           
  [INFO] skip non existing resourceDirectory /Users/mathieuacher/ 
  SANDBOX/FOReverSE-KSynthesis/KSynthesis/src/main/resources      
  [INFO]                                                          
  [INFO] --- compiler:3.1:compile (default-compile) @ KSynthesis  
  ---                                                             
  Downloading from central:                                       
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-plu 
  gin-api/2.0.9/maven-plugin-api-2.0.9.pom                        
  Downloaded from central:                                        
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-plu 
  gin-api/2.0.9/maven-plugin-api-2.0.9.pom (1.5 kB at 4.8 kB/s)   
  Downloading from central: https://repo.maven.apache.org/maven2/ 
  org/apache/maven/maven/2.0.9/maven-2.0.9.pom                    
  Downloaded from central: https://repo.maven.apache.org/maven2/o 
  rg/apache/maven/maven/2.0.9/maven-2.0.9.pom (19 kB at 320 kB/s) 
  Downloading from central: https://repo.maven.apache.org/maven2/ 
  org/apache/maven/maven-parent/8/maven-parent-8.pom              
  Downloaded from central: https://repo.maven.apache.org/maven2/o 
  rg/apache/maven/maven-parent/8/maven-parent-8.pom (24 kB at 271 
  kB/s)                                                           
  Downloading from central: https://repo.maven.apache.org/maven2/ 
  org/apache/maven/maven-artifact/2.0.9/maven-artifact-2.0.9.pom  
  Downloaded from central: https://repo.maven.apache.org/maven2/o 
  rg/apache/maven/maven-artifact/2.0.9/maven-artifact-2.0.9.pom   
  (1.6 kB at 28 kB/s)                                             
  Downloading from central: https://repo.maven.apache.org/maven2/ 
  org/codehaus/plexus/plexus-utils/1.5.1/plexus-utils-1.5.1.pom   
  Downloaded from central: https://repo.maven.apache.org/maven2/o 
  rg/codehaus/plexus/plexus-utils/1.5.1/plexus-utils-1.5.1.pom    
  (2.3 kB at 31 kB/s)                                             
  Downloading from central: https://repo.maven.apache.org/maven2/ 
  org/apache/maven/maven-core/2.0.9/maven-core-2.0.9.pom          
  Downloaded from central: https://repo.maven.apache.org/maven2/o 
  rg/apache/maven/maven-core/2.0.9/maven-core-2.0.9.pom (7.8 kB   
  at 120 kB/s)                                                    
  Downloading from central: https://repo.maven.apache.org/maven2/ 
  org/apache/maven/maven-settings/2.0.9/maven-settings-2.0.9.pom  
  Downloaded from central: https://repo.maven.apache.org/maven2/o 
  rg/apache/maven/maven-settings/2.0.9/maven-settings-2.0.9.pom   
  (2.1 kB at 33 kB/s)                                             
  Downloading from central: https://repo.maven.apache.org/maven2/ 
  org/apache/maven/maven-model/2.0.9/maven-model-2.0.9.pom        
  Downloaded from central: https://repo.maven.apache.org/maven2/o 
  rg/apache/maven/maven-model/2.0.9/maven-model-2.0.9.pom (3.1 kB 
  at 54 kB/s)                                                     
  Downloading from central: https://repo.maven.apache.org/maven2/ 
  org/apache/maven/maven-plugin-parameter-documenter/2.0.9/maven- 
  plugin-parameter-documenter-2.0.9.pom                           
  Downloaded from central: https://repo.maven.apache.org/maven2/o 
  rg/apache/maven/maven-plugin-parameter-documenter/2.0.9/maven-p 
  lugin-parameter-documenter-2.0.9.pom (2.0 kB at 31 kB/s)        
  Downloading from central: https://repo.maven.apache.org/maven2/ 
  org/apache/maven/maven-profile/2.0.9/maven-profile-2.0.9.pom    
  Downloaded from central: https://repo.maven.apache.org/maven2/o 
  rg/apache/maven/maven-profile/2.0.9/maven-profile-2.0.9.pom     
  (2.0 kB at 24 kB/s)                                             
  Downloading from central:                                       
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-rep 
  ository-metadata/2.0.9/maven-repository-metadata-2.0.9.pom      
  Downloaded from central:                                        
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-rep 
  ository-metadata/2.0.9/maven-repository-metadata-2.0.9.pom (1.9 
  kB at 31 kB/s)                                                  
  Downloading from central:                                       
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-err 
  or-diagnostics/2.0.9/maven-error-diagnostics-2.0.9.pom          
  Downloaded from central:                                        
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-err 
  or-diagnostics/2.0.9/maven-error-diagnostics-2.0.9.pom (1.7 kB  
  at 32 kB/s)                                                     
  Downloading from central: https://repo.maven.apache.org/maven2/ 
  org/apache/maven/maven-project/2.0.9/maven-project-2.0.9.pom    
  Downloaded from central: https://repo.maven.apache.org/maven2/o 
  rg/apache/maven/maven-project/2.0.9/maven-project-2.0.9.pom     
  (2.7 kB at 43 kB/s)                                             
  Downloading from central:                                       
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-art 
  ifact-manager/2.0.9/maven-artifact-manager-2.0.9.pom            
  Downloaded from central:                                        
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-art 
  ifact-manager/2.0.9/maven-artifact-manager-2.0.9.pom (2.7 kB at 
  33 kB/s)                                                        
  Downloading from central:                                       
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-plu 
  gin-registry/2.0.9/maven-plugin-registry-2.0.9.pom              
  Downloaded from central:                                        
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-plu 
  gin-registry/2.0.9/maven-plugin-registry-2.0.9.pom (2.0 kB at   
  31 kB/s)                                                        
  Downloading from central:                                       
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-plu 
  gin-descriptor/2.0.9/maven-plugin-descriptor-2.0.9.pom          
  Downloaded from central:                                        
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-plu 
  gin-descriptor/2.0.9/maven-plugin-descriptor-2.0.9.pom (2.1 kB  
  at 35 kB/s)                                                     
  Downloading from central: https://repo.maven.apache.org/maven2/ 
  org/apache/maven/maven-monitor/2.0.9/maven-monitor-2.0.9.pom    
  Downloaded from central: https://repo.maven.apache.org/maven2/o 
  rg/apache/maven/maven-monitor/2.0.9/maven-monitor-2.0.9.pom     
  (1.3 kB at 19 kB/s)                                             
  Downloading from central:                                       
  https://repo.maven.apache.org/maven2/org/apache/maven/shared/ma 
  ven-shared-utils/0.1/maven-shared-utils-0.1.pom                 
  Downloaded from central:                                        
  https://repo.maven.apache.org/maven2/org/apache/maven/shared/ma 
  ven-shared-utils/0.1/maven-shared-utils-0.1.pom (4.0 kB at 55   
  kB/s)                                                           
  Downloading from central:                                       
  https://repo.maven.apache.org/maven2/org/apache/maven/shared/ma 
  ven-shared-components/18/maven-shared-components-18.pom         
  Downloaded from central:                                        
  https://repo.maven.apache.org/maven2/org/apache/maven/shared/ma 
  ven-shared-components/18/maven-shared-components-18.pom (4.9 kB 
  at 87 kB/s)                                                     
  Downloading from central: https://repo.maven.apache.org/maven2/ 
  org/apache/maven/maven-parent/22/maven-parent-22.pom            
  Downloaded from central: https://repo.maven.apache.org/maven2/o 
  rg/apache/maven/maven-parent/22/maven-parent-22.pom (30 kB at   
  458 kB/s)                                                       
  Downloading from central: https://repo.maven.apache.org/maven2/ 
  org/apache/apache/11/apache-11.pom                              
  Downloaded from central: https://repo.maven.apache.org/maven2/o 
  rg/apache/apache/11/apache-11.pom (15 kB at 251 kB/s)           
  Downloading from central:                                       
  https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus 
  -compiler-api/2.2/plexus-compiler-api-2.2.pom                   
  Downloaded from central:                                        
  https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus 
  -compiler-api/2.2/plexus-compiler-api-2.2.pom (865 B at 14      
  kB/s)                                                           
  Downloading from central: https://repo.maven.apache.org/maven2/ 
  org/codehaus/plexus/plexus-compiler/2.2/plexus-compiler-2.2.pom 
  Downloaded from central: https://repo.maven.apache.org/maven2/o 
  rg/codehaus/plexus/plexus-compiler/2.2/plexus-compiler-2.2.pom  
  (3.6 kB at 66 kB/s)                                             
  Downloading from central: https://repo.maven.apache.org/maven2/ 
  org/codehaus/plexus/plexus-utils/3.0.8/plexus-utils-3.0.8.pom   
  Downloaded from central: https://repo.maven.apache.org/maven2/o 
  rg/codehaus/plexus/plexus-utils/3.0.8/plexus-utils-3.0.8.pom    
  (3.1 kB at 44 kB/s)                                             
  Downloading from central:                                       
  https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus 
  -compiler-manager/2.2/plexus-compiler-manager-2.2.pom           
  Downloaded from central:                                        
  https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus 
  -compiler-manager/2.2/plexus-compiler-manager-2.2.pom (690 B at 
  11 kB/s)                                                        
  Downloading from central:                                       
  https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus 
  -compiler-javac/2.2/plexus-compiler-javac-2.2.pom               
  Downloaded from central:                                        
  https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus 
  -compiler-javac/2.2/plexus-compiler-javac-2.2.pom (769 B at 13  
  kB/s)                                                           
  Downloading from central:                                       
  https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus 
  -compilers/2.2/plexus-compilers-2.2.pom                         
  Downloaded from central:                                        
  https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus 
  -compilers/2.2/plexus-compilers-2.2.pom (1.2 kB at 14 kB/s)     
  Downloading from central:                                       
  https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus 
  -container-default/1.5.5/plexus-container-default-1.5.5.pom     
  Downloaded from central:                                        
  https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus 
  -container-default/1.5.5/plexus-container-default-1.5.5.pom     
  (2.8 kB at 44 kB/s)                                             
  Downloading from central:                                       
  https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus 
  -classworlds/2.2.2/plexus-classworlds-2.2.2.pom                 
  Downloaded from central:                                        
  https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus 
  -classworlds/2.2.2/plexus-classworlds-2.2.2.pom (4.0 kB at 68   
  kB/s)                                                           
  Downloading from central: https://repo.maven.apache.org/maven2/ 
  org/apache/xbean/xbean-reflect/3.4/xbean-reflect-3.4.pom        
  Downloaded from central: https://repo.maven.apache.org/maven2/o 
  rg/apache/xbean/xbean-reflect/3.4/xbean-reflect-3.4.pom (2.8 kB 
  at 51 kB/s)                                                     
  Downloading from central: https://repo.maven.apache.org/maven2/ 
  org/apache/xbean/xbean/3.4/xbean-3.4.pom                        
  Downloaded from central: https://repo.maven.apache.org/maven2/o 
  rg/apache/xbean/xbean/3.4/xbean-3.4.pom (19 kB at 325 kB/s)     
  Downloading from central: https://repo.maven.apache.org/maven2/ 
  log4j/log4j/1.2.12/log4j-1.2.12.pom                             
  Downloaded from central: https://repo.maven.apache.org/maven2/l 
  og4j/log4j/1.2.12/log4j-1.2.12.pom (145 B at 2.5 kB/s)          
  Downloading from central:                                       
  https://repo.maven.apache.org/maven2/commons-logging/commons-lo 
  gging-api/1.1/commons-logging-api-1.1.pom                       
  Downloaded from central:                                        
  https://repo.maven.apache.org/maven2/commons-logging/commons-lo 
  gging-api/1.1/commons-logging-api-1.1.pom (5.3 kB at 52 kB/s)   
  Downloading from central:                                       
  https://repo.maven.apache.org/maven2/com/google/collections/goo 
  gle-collections/1.0/google-collections-1.0.pom                  
  Downloaded from central:                                        
  https://repo.maven.apache.org/maven2/com/google/collections/goo 
  gle-collections/1.0/google-collections-1.0.pom (2.5 kB at 36    
  kB/s)                                                           
  Downloading from central: https://repo.maven.apache.org/maven2/ 
  com/google/google/1/google-1.pom                                
  Downloaded from central: https://repo.maven.apache.org/maven2/c 
  om/google/google/1/google-1.pom (1.6 kB at 24 kB/s)             
  Downloading from central: https://repo.maven.apache.org/maven2/ 
  junit/junit/3.8.2/junit-3.8.2.pom                               
  Downloaded from central: https://repo.maven.apache.org/maven2/j 
  unit/junit/3.8.2/junit-3.8.2.pom (747 B at 12 kB/s)             
  Downloading from central:                                       
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-plu 
  gin-api/2.0.9/maven-plugin-api-2.0.9.jar                        
  Downloading from central: https://repo.maven.apache.org/maven2/ 
  org/apache/maven/maven-artifact/2.0.9/maven-artifact-2.0.9.jar  
  Downloading from central: https://repo.maven.apache.org/maven2/ 
  org/codehaus/plexus/plexus-utils/1.5.1/plexus-utils-1.5.1.jar   
  Downloading from central: https://repo.maven.apache.org/maven2/ 
  org/apache/maven/maven-core/2.0.9/maven-core-2.0.9.jar          
  Downloading from central: https://repo.maven.apache.org/maven2/ 
  org/apache/maven/maven-settings/2.0.9/maven-settings-2.0.9.jar  
  Downloaded from central: https://repo.maven.apache.org/maven2/o 
  rg/apache/maven/maven-artifact/2.0.9/maven-artifact-2.0.9.jar   
  (89 kB at 917 kB/s)                                             
  Downloading from central: https://repo.maven.apache.org/maven2/ 
  org/apache/maven/maven-plugin-parameter-documenter/2.0.9/maven- 
  plugin-parameter-documenter-2.0.9.jar                           
  Downloaded from central: https://repo.maven.apache.org/maven2/o 
  rg/apache/maven/maven-plugin-parameter-documenter/2.0.9/maven-p 
  lugin-parameter-documenter-2.0.9.jar (21 kB at 118 kB/s)        
  Downloading from central: https://repo.maven.apache.org/maven2/ 
  org/apache/maven/maven-profile/2.0.9/maven-profile-2.0.9.jar    
  Downloaded from central:                                        
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-plu 
  gin-api/2.0.9/maven-plugin-api-2.0.9.jar (13 kB at 68 kB/s)     
  Downloading from central: https://repo.maven.apache.org/maven2/ 
  org/apache/maven/maven-model/2.0.9/maven-model-2.0.9.jar        
  Downloaded from central: https://repo.maven.apache.org/maven2/o 
  rg/apache/maven/maven-settings/2.0.9/maven-settings-2.0.9.jar   
  (49 kB at 243 kB/s)                                             
  Downloading from central:                                       
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-rep 
  ository-metadata/2.0.9/maven-repository-metadata-2.0.9.jar      
  Downloaded from central: https://repo.maven.apache.org/maven2/o 
  rg/codehaus/plexus/plexus-utils/1.5.1/plexus-utils-1.5.1.jar    
  (211 kB at 836 kB/s)                                            
  Downloading from central:                                       
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-err 
  or-diagnostics/2.0.9/maven-error-diagnostics-2.0.9.jar          
  Downloaded from central: https://repo.maven.apache.org/maven2/o 
  rg/apache/maven/maven-core/2.0.9/maven-core-2.0.9.jar (160 kB   
  at 576 kB/s)                                                    
  Downloading from central: https://repo.maven.apache.org/maven2/ 
  org/apache/maven/maven-project/2.0.9/maven-project-2.0.9.jar    
  Downloaded from central: https://repo.maven.apache.org/maven2/o 
  rg/apache/maven/maven-profile/2.0.9/maven-profile-2.0.9.jar (35 
  kB at 124 kB/s)                                                 
  Downloading from central:                                       
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-plu 
  gin-registry/2.0.9/maven-plugin-registry-2.0.9.jar              
  Downloaded from central: https://repo.maven.apache.org/maven2/o 
  rg/apache/maven/maven-model/2.0.9/maven-model-2.0.9.jar (87 kB  
  at 284 kB/s)                                                    
  Downloading from central:                                       
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-plu 
  gin-descriptor/2.0.9/maven-plugin-descriptor-2.0.9.jar          
  Downloaded from central:                                        
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-rep 
  ository-metadata/2.0.9/maven-repository-metadata-2.0.9.jar (25  
  kB at 78 kB/s)                                                  
  Downloading from central:                                       
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-art 
  ifact-manager/2.0.9/maven-artifact-manager-2.0.9.jar            
  Downloaded from central:                                        
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-err 
  or-diagnostics/2.0.9/maven-error-diagnostics-2.0.9.jar (14 kB   
  at 42 kB/s)                                                     
  Downloading from central: https://repo.maven.apache.org/maven2/ 
  org/apache/maven/maven-monitor/2.0.9/maven-monitor-2.0.9.jar    
  Downloaded from central:                                        
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-plu 
  gin-registry/2.0.9/maven-plugin-registry-2.0.9.jar (29 kB at 80 
  kB/s)                                                           
  Downloading from central:                                       
  https://repo.maven.apache.org/maven2/org/apache/maven/shared/ma 
  ven-shared-utils/0.1/maven-shared-utils-0.1.jar                 
  Downloaded from central: https://repo.maven.apache.org/maven2/o 
  rg/apache/maven/maven-project/2.0.9/maven-project-2.0.9.jar     
  (122 kB at 311 kB/s)                                            
  Downloading from central:                                       
  https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus 
  -compiler-api/2.2/plexus-compiler-api-2.2.jar                   
  Downloaded from central:                                        
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-plu 
  gin-descriptor/2.0.9/maven-plugin-descriptor-2.0.9.jar (37 kB   
  at 91 kB/s)                                                     
  Downloading from central:                                       
  https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus 
  -compiler-manager/2.2/plexus-compiler-manager-2.2.jar           
  Downloaded from central: https://repo.maven.apache.org/maven2/o 
  rg/apache/maven/maven-monitor/2.0.9/maven-monitor-2.0.9.jar (10 
  kB at 25 kB/s)                                                  
  Downloading from central:                                       
  https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus 
  -compiler-javac/2.2/plexus-compiler-javac-2.2.jar               
  Downloaded from central:                                        
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-art 
  ifact-manager/2.0.9/maven-artifact-manager-2.0.9.jar (58 kB at  
  137 kB/s)                                                       
  Downloading from central:                                       
  https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus 
  -container-default/1.5.5/plexus-container-default-1.5.5.jar     
  Downloaded from central:                                        
  https://repo.maven.apache.org/maven2/org/apache/maven/shared/ma 
  ven-shared-utils/0.1/maven-shared-utils-0.1.jar (155 kB at 327  
  kB/s)                                                           
  Downloading from central:                                       
  https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus 
  -classworlds/2.2.2/plexus-classworlds-2.2.2.jar                 
  Downloaded from central:                                        
  https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus 
  -compiler-api/2.2/plexus-compiler-api-2.2.jar (25 kB at 52      
  kB/s)                                                           
  Downloading from central: https://repo.maven.apache.org/maven2/ 
  org/apache/xbean/xbean-reflect/3.4/xbean-reflect-3.4.jar        
  Downloaded from central:                                        
  https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus 
  -compiler-javac/2.2/plexus-compiler-javac-2.2.jar (19 kB at 37  
  kB/s)                                                           
  Downloading from central: https://repo.maven.apache.org/maven2/ 
  log4j/log4j/1.2.12/log4j-1.2.12.jar                             
  Downloaded from central:                                        
  https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus 
  -compiler-manager/2.2/plexus-compiler-manager-2.2.jar (4.6 kB   
  at 8.3 kB/s)                                                    
  Downloading from central:                                       
  https://repo.maven.apache.org/maven2/commons-logging/commons-lo 
  gging-api/1.1/commons-logging-api-1.1.jar                       
  Downloaded from central:                                        
  https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus 
  -classworlds/2.2.2/plexus-classworlds-2.2.2.jar (46 kB at 82    
  kB/s)                                                           
  Downloading from central:                                       
  https://repo.maven.apache.org/maven2/com/google/collections/goo 
  gle-collections/1.0/google-collections-1.0.jar                  
  Downloaded from central: https://repo.maven.apache.org/maven2/o 
  rg/apache/xbean/xbean-reflect/3.4/xbean-reflect-3.4.jar (134 kB 
  at 225 kB/s)                                                    
  Downloading from central: https://repo.maven.apache.org/maven2/ 
  junit/junit/3.8.2/junit-3.8.2.jar                               
  Downloaded from central:                                        
  https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus 
  -container-default/1.5.5/plexus-container-default-1.5.5.jar     
  (217 kB at 362 kB/s)                                            
  Downloaded from central:                                        
  https://repo.maven.apache.org/maven2/commons-logging/commons-lo 
  gging-api/1.1/commons-logging-api-1.1.jar (45 kB at 67 kB/s)    
  Downloaded from central: https://repo.maven.apache.org/maven2/l 
  og4j/log4j/1.2.12/log4j-1.2.12.jar (358 kB at 493 kB/s)         
  Downloaded from central: https://repo.maven.apache.org/maven2/j 
  unit/junit/3.8.2/junit-3.8.2.jar (121 kB at 162 kB/s)           
  Downloaded from central:                                        
  https://repo.maven.apache.org/maven2/com/google/collections/goo 
  gle-collections/1.0/google-collections-1.0.jar (640 kB at 757   
  kB/s)                                                           
  [INFO] Changes detected - recompiling the module!               
  [WARNING] File encoding has not been set, using platform        
  encoding UTF-8, i.e. build is platform dependent!               
  [INFO] Compiling 70 source files to /Users/mathieuacher/SANDBOX 
  /FOReverSE-KSynthesis/KSynthesis/target/classes                 
  [INFO]                                                          
  -------------------------------------------------------------   
  [ERROR] COMPILATION ERROR :                                     
  [INFO]                                                          
  -------------------------------------------------------------   
  [ERROR] Source option 5 is no longer supported. Use 8 or later. 
  [ERROR] Target option 5 is no longer supported. Use 8 or later. 
  [INFO] 2 errors                                                 
  [INFO]                                                          
  -------------------------------------------------------------   
  [INFO] -------------------------------------------------------- 
  ----------------                                                
  [INFO] BUILD FAILURE                                            
  [INFO] -------------------------------------------------------- 
  ----------------                                                
  [INFO] Total time:  4.534 s                                     
  [INFO] Finished at: 2026-01-07T22:50:29+01:00                   
  [INFO] -------------------------------------------------------- 
  ----------------                                                
  [ERROR] Failed to execute goal                                  
  org.apache.maven.plugins:maven-compiler-plugin:3.1:compile      
  (default-compile) on project KSynthesis: Compilation failure:   
  Compilation failure:                                            
  [ERROR] Source option 5 is no longer supported. Use 8 or later. 
  [ERROR] Target option 5 is no longer supported. Use 8 or later. 
  [ERROR] -> [Help 1]                                             
  [ERROR]                                                         
  [ERROR] To see the full stack trace of the errors, re-run Maven 
  with the -e switch.                                             
  [ERROR] Re-run Maven using the -X switch to enable full debug   
  logging.                                                        
  [ERROR]                                                         
  [ERROR] For more information about the errors and possible      
  solutions, please read the following articles:                  
  [ERROR] [Help 1] http://cwiki.apache.org/confluence/display/MAV 
  EN/MojoFailureException please fix it                           

⏺ The build is failing because the project is configured to use Java 5, which is no longer supported. I need to update the pom.xml to use Java 8 or later.

⏺ Read(pom.xml)
  ⎿  Read 199 lines

⏺ I see the issue. The <source/> and <target/> tags are empty in the maven-compiler-plugin configuration. I'll update them to use Java 8.

⏺ Update(pom.xml)
  ⎿  Added 2 lines, removed 2 lines                            
      166          <artifactId>maven-compiler-plugin</artifactI
           d>
      167          <version>3.1</version>
      168          <configuration>
      169 -          <source/>                                 
      170 -          <target/>                                 
      169 +          <source>1.8</source>                      
      170 +          <target>1.8</target>                      
      171          </configuration>
      172        </plugin>
      173        

⏺ I've updated the Java source and target version to 1.8. Now run the build again:

⏺ Bash(mvn clean install) timeout: 5m 0s
  ⎿  Error: Exit code 1
     [INFO] Scanning for projects...
     [INFO] 
     [INFO] ---------------< fr.inria.familiar.foreverse:KSynthesis 
     >---------------
     [INFO] Building KSynthesis 0.0.1-SNAPSHOT
     [INFO]   from pom.xml
     [INFO] --------------------------------[ jar 
     ]---------------------------------
     [INFO] 
     [INFO] --- clean:3.2.0:clean (default-clean) @ KSynthesis ---
     [INFO] Deleting 
     /Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/target

     … +81 lines (ctrl+o to see all)

⏺ The Java version is fixed, but now there are compilation errors due to missing FAMILIAR dependency packages. The project depends on FAMILIAR-Standalone and FAMILIAR-Test with provided scope, but those classes appear to be missing. Let me check the lib folder.

⏺ Bash(ls -la /Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthe
      sis/lib/)
  ⎿ total 14608                                                
    drwxr-xr-x@ 11 mathieuacher  staff      352 Jan  7 22:07 .
    drwxr-xr-x@ 10 mathieuacher  staff      320 Jan  7 22:52 ..
    … +18 lines (ctrl+o to expand)


⏺ The FAMILIAR jars are not present in the lib folder. The project depends on FAMILIAR-Standalone and FAMILIAR-Test (version 1.0.10) which are marked as provided scope but aren't available.

  The compilation errors are mainly in GUI-related classes that depend on FAMILIAR's GUI components. You have a few options:

  1. Get the FAMILIAR jars: If you have access to the FAMILIAR project, install the jars into your local Maven repository or add them to the lib folder.
  2. Exclude GUI sources: If you only need the core functionality (not the GUI), I can exclude the gui package from compilation.
  3. Skip tests: The -DskipTests flag won't help here since this is a compile error, not a test failure.

  Which approach would you prefer? If you have the FAMILIAR jars available, I can help configure them. Otherwise, I can exclude the problematic GUI files from the build.

✻ Brewed for 1m 6s

❯ I have access to the FAMILIAR project, and jars are installed locally... how to copy them to the lib folder? 

⏺ Let me check if the FAMILIAR jars are in your local Maven repository.

⏺ Bash(ls -la ~/.m2/repository/fr/inria/familiar/)
  ⎿  total 0                                               
     drwxr-xr-x@ 9 mathieuacher  staff  288 Jan  7 22:04 .
     drwxr-xr-x@ 3 mathieuacher  staff   96 Jan  7 14:44 ..
     … +7 lines (ctrl+o to expand)

⏺ The FAMILIAR jars are there. Let me find the exact jar files.

⏺ Bash(find ~/.m2/repository/fr/inria/familiar -name "*.jar" -type f)
  ⎿ /Users/mathieuacher/.m2/repository/fr/inria/familiar/FML3rdPartiesMisc/1.0.10/FML3rdPartiesMisc-1.0.10.jar     
    /Users/mathieuacher/.m2/repository/fr/inria/familiar/FML3rdPartiesForSynthesis/1.0.10/FML3rdPartiesForSynthesis-
    1
    .0.10.jar
    … +6 lines (ctrl+o to expand)

╭─── Claude Code v2.1.1 ─────────────────────────────────────────────────────────────────────────────────────────────────╮
│                                                    │ Tips for getting started                                          │
│                    Welcome back!                   │ Run /init to create a CLAUDE.md file with instructions for Claude │
│                                                    │ ───────────────────────────────────────────────────────────────── │
│                       ▐▛███▜▌                      │ Recent activity                                                   │
│                      ▝▜█████▛▘                     │ No recent activity                                                │
│                        ▘▘ ▝▝                       │                                                                   │
│                                                    │                                                                   │
│  Opus 4.5 · Claude Max · mathieu.acher@irisa.fr's  │                                                                   │
│  Organization                                      │                                                                   │
│      ~/SANDBOX/FOReverSE-KSynthesis/KSynthesis     │                                                                   │
╰────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────╯
─────────────────────────────────────────── Ctrl+E to show 21 previous messages ──────────────────────────────────────────

❯ I have access to the FAMILIAR project, and jars are installed locally... how to copy them to the lib folder? 

⏺ Let me check if the FAMILIAR jars are in your local Maven repository.         10:54 PM  claude-opus-4-5-20251101

⏺ Bash(ls -la ~/.m2/repository/fr/inria/familiar/)
  ⎿  total 0                                                                      
     drwxr-xr-x@ 9 mathieuacher  staff  288 Jan  7 22:04 .
     drwxr-xr-x@ 3 mathieuacher  staff   96 Jan  7 14:44 ..
     drwxr-xr-x@ 4 mathieuacher  staff  128 Jan  7 14:44 FAMILIAR
     drwxr-xr-x@ 5 mathieuacher  staff  160 Jan  7 22:15 FAMILIAR-Standalone
     drwxr-xr-x@ 4 mathieuacher  staff  128 Jan  7 18:46 FAMILIAR-Test
     drwxr-xr-x@ 4 mathieuacher  staff  128 Jan  7 14:44 FML3rdPartiesForSynthesis
     drwxr-xr-x@ 4 mathieuacher  staff  128 Jan  7 14:44 FML3rdPartiesMisc
     drwxr-xr-x@ 4 mathieuacher  staff  128 Jan  7 14:44 SPLAR-plugin
     drwxr-xr-x@ 4 mathieuacher  staff  128 Jan  7 14:44 parent

⏺ The FAMILIAR jars are there. Let me find the exact jar files.                 10:54 PM  claude-opus-4-5-20251101

⏺ Bash(find ~/.m2/repository/fr/inria/familiar -name "*.jar" -type f)
  ⎿ /Users/mathieuacher/.m2/repository/fr/inria/familiar/FML3rdPartiesMisc/1.0.10/FML3rdPartiesMisc-1.0.10.jar     
    /Users/mathieuacher/.m2/repository/fr/inria/familiar/FML3rdPartiesForSynthesis/1.0.10/FML3rdPartiesForSynthesis-
    1.0.10.jar
    /Users/mathieuacher/.m2/repository/fr/inria/familiar/FAMILIAR-Standalone/1.0.10/FAMILIAR-Standalone-1.0.10-jar-w
    ith-dependencies.jar
    /Users/mathieuacher/.m2/repository/fr/inria/familiar/FAMILIAR-Standalone/1.0.10/FAMILIAR-Standalone-1.0.10.jar
    /Users/mathieuacher/.m2/repository/fr/inria/familiar/FAMILIAR-Test/1.0.10/FAMILIAR-Test-1.0.10.jar
    /Users/mathieuacher/.m2/repository/fr/inria/familiar/FAMILIAR/1.0.10/FAMILIAR-1.0.10.jar
    /Users/mathieuacher/.m2/repository/fr/inria/familiar/SPLAR-plugin/1.0.10/SPLAR-plugin-1.0.10.jar

╭─── Claude Code v2.1.1 ─────────────────────────────────────────────────────────────────────────────────────────────────╮
│                                                    │ Tips for getting started                                          │
│                    Welcome back!                   │ Run /init to create a CLAUDE.md file with instructions for Claude │
│                                                    │ ───────────────────────────────────────────────────────────────── │
│                       ▐▛███▜▌                      │ Recent activity                                                   │
│                      ▝▜█████▛▘                     │ No recent activity                                                │
│                        ▘▘ ▝▝                       │                                                                   │
│                                                    │                                                                   │
│  Opus 4.5 · Claude Max · mathieu.acher@irisa.fr's  │                                                                   │
│  Organization                                      │                                                                   │
│      ~/SANDBOX/FOReverSE-KSynthesis/KSynthesis     │                                                                   │
╰────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────╯

❯ mvn clean install                                                                                                   
  [INFO] Scanning for projects...                                                                                     
  [INFO]                                                                                                              
  [INFO] ---------------< fr.inria.familiar.foreverse:KSynthesis >---------------                                     
  [INFO] Building KSynthesis 0.0.1-SNAPSHOT                                                                           
  [INFO]   from pom.xml                                                                                               
  [INFO] --------------------------------[ jar ]---------------------------------                                     
  Downloading from lib:                                                                                               
  file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/ui/maven-metadata.xml            
  Downloading from lib:                                                                                               
  file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/core/runtime/maven-metadata.xml  
  Downloading from lib:                                                                                               
  file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/osgi/maven-metadata.xml          
  Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/equinox/co 
  mmon/maven-metadata.xml                                                                                             
  Downloading from lib:                                                                                               
  file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/core/jobs/maven-metadata.xml     
  Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/equinox/re 
  gistry/maven-metadata.xml                                                                                           
  Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/equinox/pr 
  eferences/maven-metadata.xml                                                                                        
  Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/core/conte 
  nttype/maven-metadata.xml                                                                                           
  Downloading from lib:                                                                                               
  file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/equinox/app/maven-metadata.xml   
  Downloading from lib:                                                                                               
  file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/swt/maven-metadata.xml           
  Downloading from lib:                                                                                               
  file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/jface/maven-metadata.xml         
  Downloading from lib:                                                                                               
  file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/core/commands/maven-metadata.xml 
  Downloading from lib:                                                                                               
  file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/ui/workbench/maven-metadata.xml  
  Downloading from lib:                                                                                               
  file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/help/maven-metadata.xml          
  Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/core/expre 
  ssions/maven-metadata.xml                                                                                           
  Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/jface/data 
  binding/maven-metadata.xml                                                                                          
  Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/core/datab 
  inding/maven-metadata.xml                                                                                           
  Downloading from lib:                                                                                               
  file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/jface/text/maven-metadata.xml    
  Downloading from lib:                                                                                               
  file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/text/maven-metadata.xml          
  Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/ui/workben 
  ch/texteditor/maven-metadata.xml                                                                                    
  Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/core/files 
  ystem/maven-metadata.xml                                                                                            
  Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/core/varia 
  bles/maven-metadata.xml                                                                                             
  Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/platform/o 
  rg.eclipse.core.runtime/maven-metadata.xml                                                                          
  Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/platform/o 
  rg.eclipse.equinox.common/maven-metadata.xml                                                                        
  Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/platform/o 
  rg.eclipse.core.jobs/maven-metadata.xml                                                                             
  Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/platform/o 
  rg.eclipse.equinox.registry/maven-metadata.xml                                                                      
  Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/platform/o 
  rg.eclipse.equinox.preferences/maven-metadata.xml                                                                   
  Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/osgi/org.osgi.serv 
  ice.prefs/maven-metadata.xml                                                                                        
  Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/platform/o 
  rg.eclipse.core.contenttype/maven-metadata.xml                                                                      
  Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/platform/o 
  rg.eclipse.equinox.app/maven-metadata.xml                                                                           
  Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/platform/o 
  rg.eclipse.core.resources/maven-metadata.xml                                                                        
  Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/platform/o 
  rg.eclipse.core.expressions/maven-metadata.xml                                                                      
  Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/platform/o 
  rg.eclipse.core.filesystem/maven-metadata.xml                                                                       
  Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/jdt/org.ec 
  lipse.jdt.core/maven-metadata.xml                                                                                   
  Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/platform/o 
  rg.eclipse.text/maven-metadata.xml                                                                                  
  Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/platform/o 
  rg.eclipse.core.commands/maven-metadata.xml                                                                         
  Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/jdt/org.ec 
  lipse.jdt.launching/maven-metadata.xml                                                                              
  Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/platform/o 
  rg.eclipse.debug.core/maven-metadata.xml                                                                            
  Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/platform/o 
  rg.eclipse.core.variables/maven-metadata.xml                                                                        
  Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/jdt/org.ec 
  lipse.jdt.debug/maven-metadata.xml                                                                                  
  Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/emf/org.ec 
  lipse.emf.codegen/maven-metadata.xml                                                                                
  Downloading from lib: file:///Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/org/eclipse/emf/org.ec 
  lipse.emf.ecore.xmi/maven-metadata.xml                                                                              
  [INFO]                                                                                                              
  [INFO] --- clean:3.2.0:clean (default-clean) @ KSynthesis ---                                                       
  [INFO]                                                                                                              
  [INFO] --- resources:3.3.1:resources (default-resources) @ KSynthesis ---                                           
  [WARNING] Using platform encoding (UTF-8 actually) to copy filtered resources, i.e. build is platform dependent!    
  [INFO] skip non existing resourceDirectory                                                                          
  /Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/src/main/resources                                      
  [INFO]                                                                                                              
  [INFO] --- compiler:3.1:compile (default-compile) @ KSynthesis ---                                                  
  Downloading from central:                                                                                           
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-plugin-api/2.0.9/maven-plugin-api-2.0.9.pom             
  Downloaded from central:                                                                                            
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-plugin-api/2.0.9/maven-plugin-api-2.0.9.pom (1.5 kB at  
  4.8 kB/s)                                                                                                           
  Downloading from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven/2.0.9/maven-2.0.9.pom         
  Downloaded from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven/2.0.9/maven-2.0.9.pom (19 kB   
  at 320 kB/s)                                                                                                        
  Downloading from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-parent/8/maven-parent-8.pom   
  Downloaded from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-parent/8/maven-parent-8.pom    
  (24 kB at 271 kB/s)                                                                                                 
  Downloading from central:                                                                                           
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-artifact/2.0.9/maven-artifact-2.0.9.pom                 
  Downloaded from central:                                                                                            
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-artifact/2.0.9/maven-artifact-2.0.9.pom (1.6 kB at 28   
  kB/s)                                                                                                               
  Downloading from central:                                                                                           
  https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-utils/1.5.1/plexus-utils-1.5.1.pom                  
  Downloaded from central:                                                                                            
  https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-utils/1.5.1/plexus-utils-1.5.1.pom (2.3 kB at 31    
  kB/s)                                                                                                               
  Downloading from central:                                                                                           
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-core/2.0.9/maven-core-2.0.9.pom                         
  Downloaded from central:                                                                                            
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-core/2.0.9/maven-core-2.0.9.pom (7.8 kB at 120 kB/s)    
  Downloading from central:                                                                                           
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-settings/2.0.9/maven-settings-2.0.9.pom                 
  Downloaded from central:                                                                                            
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-settings/2.0.9/maven-settings-2.0.9.pom (2.1 kB at 33   
  kB/s)                                                                                                               
  Downloading from central:                                                                                           
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-model/2.0.9/maven-model-2.0.9.pom                       
  Downloaded from central:                                                                                            
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-model/2.0.9/maven-model-2.0.9.pom (3.1 kB at 54 kB/s)   
  Downloading from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-plugin-parameter-documenter/2 
  .0.9/maven-plugin-parameter-documenter-2.0.9.pom                                                                    
  Downloaded from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-plugin-parameter-documenter/2. 
  0.9/maven-plugin-parameter-documenter-2.0.9.pom (2.0 kB at 31 kB/s)                                                 
  Downloading from central:                                                                                           
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-profile/2.0.9/maven-profile-2.0.9.pom                   
  Downloaded from central:                                                                                            
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-profile/2.0.9/maven-profile-2.0.9.pom (2.0 kB at 24     
  kB/s)                                                                                                               
  Downloading from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-repository-metadata/2.0.9/mav 
  en-repository-metadata-2.0.9.pom                                                                                    
  Downloaded from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-repository-metadata/2.0.9/mave 
  n-repository-metadata-2.0.9.pom (1.9 kB at 31 kB/s)                                                                 
  Downloading from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-error-diagnostics/2.0.9/maven 
  -error-diagnostics-2.0.9.pom                                                                                        
  Downloaded from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-error-diagnostics/2.0.9/maven- 
  error-diagnostics-2.0.9.pom (1.7 kB at 32 kB/s)                                                                     
  Downloading from central:                                                                                           
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-project/2.0.9/maven-project-2.0.9.pom                   
  Downloaded from central:                                                                                            
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-project/2.0.9/maven-project-2.0.9.pom (2.7 kB at 43     
  kB/s)                                                                                                               
  Downloading from central:                                                                                           
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-artifact-manager/2.0.9/maven-artifact-manager-2.0.9.pom 
  Downloaded from central:                                                                                            
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-artifact-manager/2.0.9/maven-artifact-manager-2.0.9.pom 
  (2.7 kB at 33 kB/s)                                                                                                 
  Downloading from central:                                                                                           
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-plugin-registry/2.0.9/maven-plugin-registry-2.0.9.pom   
  Downloaded from central:                                                                                            
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-plugin-registry/2.0.9/maven-plugin-registry-2.0.9.pom   
  (2.0 kB at 31 kB/s)                                                                                                 
  Downloading from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-plugin-descriptor/2.0.9/maven 
  -plugin-descriptor-2.0.9.pom                                                                                        
  Downloaded from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-plugin-descriptor/2.0.9/maven- 
  plugin-descriptor-2.0.9.pom (2.1 kB at 35 kB/s)                                                                     
  Downloading from central:                                                                                           
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-monitor/2.0.9/maven-monitor-2.0.9.pom                   
  Downloaded from central:                                                                                            
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-monitor/2.0.9/maven-monitor-2.0.9.pom (1.3 kB at 19     
  kB/s)                                                                                                               
  Downloading from central:                                                                                           
  https://repo.maven.apache.org/maven2/org/apache/maven/shared/maven-shared-utils/0.1/maven-shared-utils-0.1.pom      
  Downloaded from central:                                                                                            
  https://repo.maven.apache.org/maven2/org/apache/maven/shared/maven-shared-utils/0.1/maven-shared-utils-0.1.pom (4.0 
  kB at 55 kB/s)                                                                                                      
  Downloading from central: https://repo.maven.apache.org/maven2/org/apache/maven/shared/maven-shared-components/18/m 
  aven-shared-components-18.pom                                                                                       
  Downloaded from central: https://repo.maven.apache.org/maven2/org/apache/maven/shared/maven-shared-components/18/ma 
  ven-shared-components-18.pom (4.9 kB at 87 kB/s)                                                                    
  Downloading from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-parent/22/maven-parent-22.pom 
  Downloaded from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-parent/22/maven-parent-22.pom  
  (30 kB at 458 kB/s)                                                                                                 
  Downloading from central: https://repo.maven.apache.org/maven2/org/apache/apache/11/apache-11.pom                   
  Downloaded from central: https://repo.maven.apache.org/maven2/org/apache/apache/11/apache-11.pom (15 kB at 251      
  kB/s)                                                                                                               
  Downloading from central:                                                                                           
  https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-compiler-api/2.2/plexus-compiler-api-2.2.pom        
  Downloaded from central:                                                                                            
  https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-compiler-api/2.2/plexus-compiler-api-2.2.pom (865 B 
  at 14 kB/s)                                                                                                         
  Downloading from central:                                                                                           
  https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-compiler/2.2/plexus-compiler-2.2.pom                
  Downloaded from central:                                                                                            
  https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-compiler/2.2/plexus-compiler-2.2.pom (3.6 kB at 66  
  kB/s)                                                                                                               
  Downloading from central:                                                                                           
  https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-utils/3.0.8/plexus-utils-3.0.8.pom                  
  Downloaded from central:                                                                                            
  https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-utils/3.0.8/plexus-utils-3.0.8.pom (3.1 kB at 44    
  kB/s)                                                                                                               
  Downloading from central: https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-compiler-manager/2.2/plex 
  us-compiler-manager-2.2.pom                                                                                         
  Downloaded from central: https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-compiler-manager/2.2/plexu 
  s-compiler-manager-2.2.pom (690 B at 11 kB/s)                                                                       
  Downloading from central:                                                                                           
  https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-compiler-javac/2.2/plexus-compiler-javac-2.2.pom    
  Downloaded from central:                                                                                            
  https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-compiler-javac/2.2/plexus-compiler-javac-2.2.pom    
  (769 B at 13 kB/s)                                                                                                  
  Downloading from central:                                                                                           
  https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-compilers/2.2/plexus-compilers-2.2.pom              
  Downloaded from central:                                                                                            
  https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-compilers/2.2/plexus-compilers-2.2.pom (1.2 kB at   
  14 kB/s)                                                                                                            
  Downloading from central: https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-container-default/1.5.5/p 
  lexus-container-default-1.5.5.pom                                                                                   
  Downloaded from central: https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-container-default/1.5.5/pl 
  exus-container-default-1.5.5.pom (2.8 kB at 44 kB/s)                                                                
  Downloading from central:                                                                                           
  https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-classworlds/2.2.2/plexus-classworlds-2.2.2.pom      
  Downloaded from central:                                                                                            
  https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-classworlds/2.2.2/plexus-classworlds-2.2.2.pom (4.0 
  kB at 68 kB/s)                                                                                                      
  Downloading from central:                                                                                           
  https://repo.maven.apache.org/maven2/org/apache/xbean/xbean-reflect/3.4/xbean-reflect-3.4.pom                       
  Downloaded from central:                                                                                            
  https://repo.maven.apache.org/maven2/org/apache/xbean/xbean-reflect/3.4/xbean-reflect-3.4.pom (2.8 kB at 51 kB/s)   
  Downloading from central: https://repo.maven.apache.org/maven2/org/apache/xbean/xbean/3.4/xbean-3.4.pom             
  Downloaded from central: https://repo.maven.apache.org/maven2/org/apache/xbean/xbean/3.4/xbean-3.4.pom (19 kB at    
  325 kB/s)                                                                                                           
  Downloading from central: https://repo.maven.apache.org/maven2/log4j/log4j/1.2.12/log4j-1.2.12.pom                  
  Downloaded from central: https://repo.maven.apache.org/maven2/log4j/log4j/1.2.12/log4j-1.2.12.pom (145 B at 2.5     
  kB/s)                                                                                                               
  Downloading from central:                                                                                           
  https://repo.maven.apache.org/maven2/commons-logging/commons-logging-api/1.1/commons-logging-api-1.1.pom            
  Downloaded from central:                                                                                            
  https://repo.maven.apache.org/maven2/commons-logging/commons-logging-api/1.1/commons-logging-api-1.1.pom (5.3 kB at 
  52 kB/s)                                                                                                            
  Downloading from central:                                                                                           
  https://repo.maven.apache.org/maven2/com/google/collections/google-collections/1.0/google-collections-1.0.pom       
  Downloaded from central:                                                                                            
  https://repo.maven.apache.org/maven2/com/google/collections/google-collections/1.0/google-collections-1.0.pom (2.5  
  kB at 36 kB/s)                                                                                                      
  Downloading from central: https://repo.maven.apache.org/maven2/com/google/google/1/google-1.pom                     
  Downloaded from central: https://repo.maven.apache.org/maven2/com/google/google/1/google-1.pom (1.6 kB at 24 kB/s)  
  Downloading from central: https://repo.maven.apache.org/maven2/junit/junit/3.8.2/junit-3.8.2.pom                    
  Downloaded from central: https://repo.maven.apache.org/maven2/junit/junit/3.8.2/junit-3.8.2.pom (747 B at 12 kB/s)  
  Downloading from central:                                                                                           
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-plugin-api/2.0.9/maven-plugin-api-2.0.9.jar             
  Downloading from central:                                                                                           
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-artifact/2.0.9/maven-artifact-2.0.9.jar                 
  Downloading from central:                                                                                           
  https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-utils/1.5.1/plexus-utils-1.5.1.jar                  
  Downloading from central:                                                                                           
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-core/2.0.9/maven-core-2.0.9.jar                         
  Downloading from central:                                                                                           
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-settings/2.0.9/maven-settings-2.0.9.jar                 
  Downloaded from central:                                                                                            
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-artifact/2.0.9/maven-artifact-2.0.9.jar (89 kB at 917   
  kB/s)                                                                                                               
  Downloading from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-plugin-parameter-documenter/2 
  .0.9/maven-plugin-parameter-documenter-2.0.9.jar                                                                    
  Downloaded from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-plugin-parameter-documenter/2. 
  0.9/maven-plugin-parameter-documenter-2.0.9.jar (21 kB at 118 kB/s)                                                 
  Downloading from central:                                                                                           
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-profile/2.0.9/maven-profile-2.0.9.jar                   
  Downloaded from central:                                                                                            
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-plugin-api/2.0.9/maven-plugin-api-2.0.9.jar (13 kB at   
  68 kB/s)                                                                                                            
  Downloading from central:                                                                                           
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-model/2.0.9/maven-model-2.0.9.jar                       
  Downloaded from central:                                                                                            
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-settings/2.0.9/maven-settings-2.0.9.jar (49 kB at 243   
  kB/s)                                                                                                               
  Downloading from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-repository-metadata/2.0.9/mav 
  en-repository-metadata-2.0.9.jar                                                                                    
  Downloaded from central:                                                                                            
  https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-utils/1.5.1/plexus-utils-1.5.1.jar (211 kB at 836   
  kB/s)                                                                                                               
  Downloading from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-error-diagnostics/2.0.9/maven 
  -error-diagnostics-2.0.9.jar                                                                                        
  Downloaded from central:                                                                                            
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-core/2.0.9/maven-core-2.0.9.jar (160 kB at 576 kB/s)    
  Downloading from central:                                                                                           
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-project/2.0.9/maven-project-2.0.9.jar                   
  Downloaded from central:                                                                                            
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-profile/2.0.9/maven-profile-2.0.9.jar (35 kB at 124     
  kB/s)                                                                                                               
  Downloading from central:                                                                                           
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-plugin-registry/2.0.9/maven-plugin-registry-2.0.9.jar   
  Downloaded from central:                                                                                            
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-model/2.0.9/maven-model-2.0.9.jar (87 kB at 284 kB/s)   
  Downloading from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-plugin-descriptor/2.0.9/maven 
  -plugin-descriptor-2.0.9.jar                                                                                        
  Downloaded from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-repository-metadata/2.0.9/mave 
  n-repository-metadata-2.0.9.jar (25 kB at 78 kB/s)                                                                  
  Downloading from central:                                                                                           
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-artifact-manager/2.0.9/maven-artifact-manager-2.0.9.jar 
  Downloaded from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-error-diagnostics/2.0.9/maven- 
  error-diagnostics-2.0.9.jar (14 kB at 42 kB/s)                                                                      
  Downloading from central:                                                                                           
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-monitor/2.0.9/maven-monitor-2.0.9.jar                   
  Downloaded from central:                                                                                            
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-plugin-registry/2.0.9/maven-plugin-registry-2.0.9.jar   
  (29 kB at 80 kB/s)                                                                                                  
  Downloading from central:                                                                                           
  https://repo.maven.apache.org/maven2/org/apache/maven/shared/maven-shared-utils/0.1/maven-shared-utils-0.1.jar      
  Downloaded from central:                                                                                            
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-project/2.0.9/maven-project-2.0.9.jar (122 kB at 311    
  kB/s)                                                                                                               
  Downloading from central:                                                                                           
  https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-compiler-api/2.2/plexus-compiler-api-2.2.jar        
  Downloaded from central: https://repo.maven.apache.org/maven2/org/apache/maven/maven-plugin-descriptor/2.0.9/maven- 
  plugin-descriptor-2.0.9.jar (37 kB at 91 kB/s)                                                                      
  Downloading from central: https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-compiler-manager/2.2/plex 
  us-compiler-manager-2.2.jar                                                                                         
  Downloaded from central:                                                                                            
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-monitor/2.0.9/maven-monitor-2.0.9.jar (10 kB at 25      
  kB/s)                                                                                                               
  Downloading from central:                                                                                           
  https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-compiler-javac/2.2/plexus-compiler-javac-2.2.jar    
  Downloaded from central:                                                                                            
  https://repo.maven.apache.org/maven2/org/apache/maven/maven-artifact-manager/2.0.9/maven-artifact-manager-2.0.9.jar 
  (58 kB at 137 kB/s)                                                                                                 
  Downloading from central: https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-container-default/1.5.5/p 
  lexus-container-default-1.5.5.jar                                                                                   
  Downloaded from central:                                                                                            
  https://repo.maven.apache.org/maven2/org/apache/maven/shared/maven-shared-utils/0.1/maven-shared-utils-0.1.jar (155 
  kB at 327 kB/s)                                                                                                     
  Downloading from central:                                                                                           
  https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-classworlds/2.2.2/plexus-classworlds-2.2.2.jar      
  Downloaded from central:                                                                                            
  https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-compiler-api/2.2/plexus-compiler-api-2.2.jar (25 kB 
  at 52 kB/s)                                                                                                         
  Downloading from central:                                                                                           
  https://repo.maven.apache.org/maven2/org/apache/xbean/xbean-reflect/3.4/xbean-reflect-3.4.jar                       
  Downloaded from central:                                                                                            
  https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-compiler-javac/2.2/plexus-compiler-javac-2.2.jar    
  (19 kB at 37 kB/s)                                                                                                  
  Downloading from central: https://repo.maven.apache.org/maven2/log4j/log4j/1.2.12/log4j-1.2.12.jar                  
  Downloaded from central: https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-compiler-manager/2.2/plexu 
  s-compiler-manager-2.2.jar (4.6 kB at 8.3 kB/s)                                                                     
  Downloading from central:                                                                                           
  https://repo.maven.apache.org/maven2/commons-logging/commons-logging-api/1.1/commons-logging-api-1.1.jar            
  Downloaded from central:                                                                                            
  https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-classworlds/2.2.2/plexus-classworlds-2.2.2.jar (46  
  kB at 82 kB/s)                                                                                                      
  Downloading from central:                                                                                           
  https://repo.maven.apache.org/maven2/com/google/collections/google-collections/1.0/google-collections-1.0.jar       
  Downloaded from central:                                                                                            
  https://repo.maven.apache.org/maven2/org/apache/xbean/xbean-reflect/3.4/xbean-reflect-3.4.jar (134 kB at 225 kB/s)  
  Downloading from central: https://repo.maven.apache.org/maven2/junit/junit/3.8.2/junit-3.8.2.jar                    
  Downloaded from central: https://repo.maven.apache.org/maven2/org/codehaus/plexus/plexus-container-default/1.5.5/pl 
  exus-container-default-1.5.5.jar (217 kB at 362 kB/s)                                                               
  Downloaded from central:                                                                                            
  https://repo.maven.apache.org/maven2/commons-logging/commons-logging-api/1.1/commons-logging-api-1.1.jar (45 kB at  
  67 kB/s)                                                                                                            
  Downloaded from central: https://repo.maven.apache.org/maven2/log4j/log4j/1.2.12/log4j-1.2.12.jar (358 kB at 493    
  kB/s)                                                                                                               
  Downloaded from central: https://repo.maven.apache.org/maven2/junit/junit/3.8.2/junit-3.8.2.jar (121 kB at 162      
  kB/s)                                                                                                               
  Downloaded from central:                                                                                            
  https://repo.maven.apache.org/maven2/com/google/collections/google-collections/1.0/google-collections-1.0.jar (640  
  kB at 757 kB/s)                                                                                                     
  [INFO] Changes detected - recompiling the module!                                                                   
  [WARNING] File encoding has not been set, using platform encoding UTF-8, i.e. build is platform dependent!          
  [INFO] Compiling 70 source files to /Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/target/classes      
  [INFO] -------------------------------------------------------------                                                
  [ERROR] COMPILATION ERROR :                                                                                         
  [INFO] -------------------------------------------------------------                                                
  [ERROR] Source option 5 is no longer supported. Use 8 or later.                                                     
  [ERROR] Target option 5 is no longer supported. Use 8 or later.                                                     
  [INFO] 2 errors                                                                                                     
  [INFO] -------------------------------------------------------------                                                
  [INFO] ------------------------------------------------------------------------                                     
  [INFO] BUILD FAILURE                                                                                                
  [INFO] ------------------------------------------------------------------------                                     
  [INFO] Total time:  4.534 s                                                                                         
  [INFO] Finished at: 2026-01-07T22:50:29+01:00                                                                       
  [INFO] ------------------------------------------------------------------------                                     
  [ERROR] Failed to execute goal org.apache.maven.plugins:maven-compiler-plugin:3.1:compile (default-compile) on      
  project KSynthesis: Compilation failure: Compilation failure:                                                       
  [ERROR] Source option 5 is no longer supported. Use 8 or later.                                                     
  [ERROR] Target option 5 is no longer supported. Use 8 or later.                                                     
  [ERROR] -> [Help 1]                                                                                                 
  [ERROR]                                                                                                             
  [ERROR] To see the full stack trace of the errors, re-run Maven with the -e switch.                                 
  [ERROR] Re-run Maven using the -X switch to enable full debug logging.                                              
  [ERROR]                                                                                                             
  [ERROR] For more information about the errors and possible solutions, please read the following articles:           
  [ERROR] [Help 1] http://cwiki.apache.org/confluence/display/MAVEN/MojoFailureException please fix it                

⏺ The build is failing because the project is configured to use Java 5, which is no longer supported. I need to update the pom.xml to use Java 8 or later.

⏺ Read(pom.xml)
  ⎿  Read 199 lines

⏺ I see the issue. The <source/> and <target/> tags are empty in the maven-compiler-plugin configuration. I'll update them to use Java 8.

⏺ Update(pom.xml)
  ⎿  Added 2 lines, removed 2 lines                                                                                
      166          <artifactId>maven-compiler-plugin</artifactId>
      167          <version>3.1</version>
      168          <configuration>
      169 -          <source/>                                                                                     
      170 -          <target/>                                                                                     
      169 +          <source>1.8</source>                                                                          
      170 +          <target>1.8</target>                                                                          
      171          </configuration>
      172        </plugin>
      173        

⏺ I've updated the Java source and target version to 1.8. Now run the build again:

⏺ Bash(mvn clean install) timeout: 5m 0s
  ⎿  Error: Exit code 1
     [INFO] Scanning for projects...
     [INFO] 
     [INFO] ---------------< fr.inria.familiar.foreverse:KSynthesis >---------------
     [INFO] Building KSynthesis 0.0.1-SNAPSHOT
     [INFO]   from pom.xml
     [INFO] --------------------------------[ jar ]---------------------------------
     [INFO] 
     [INFO] --- clean:3.2.0:clean (default-clean) @ KSynthesis ---
     [INFO] Deleting /Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/target
     … +81 lines (ctrl+o to see all)

⏺ The Java version is fixed, but now there are compilation errors due to missing FAMILIAR dependency packages. The project depends on FAMILIAR-Standalone and FAMILIAR-Test with provided scope, but those classes appear to be missing. Let me check the lib folder.

⏺ Bash(ls -la /Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis/lib/)
  ⎿  total 14608                                                
     drwxr-xr-x@ 11 mathieuacher  staff      352 Jan  7 22:07 .
     drwxr-xr-x@ 10 mathieuacher  staff      320 Jan  7 22:52 ..
     … +9 lines (ctrl+o to expand)

⏺ The FAMILIAR jars are not present in the lib folder. The project depends on FAMILIAR-Standalone and FAMILIAR-Test (version 1.0.10) which are marked as provided scope but aren't available.

  The compilation errors are mainly in GUI-related classes that depend on FAMILIAR's GUI components. You have a few options:

  1. Get the FAMILIAR jars: If you have access to the FAMILIAR project, install the jars into your local Maven repository or add them to the lib folder.
  2. Exclude GUI sources: If you only need the core functionality (not the GUI), I can exclude the gui package from compilation.
  3. Skip tests: The -DskipTests flag won't help here since this is a compile error, not a test failure.

  Which approach would you prefer? If you have the FAMILIAR jars available, I can help configure them. Otherwise, I can exclude the problematic GUI files from the build.

✻ Sautéed for 1m 6s

❯ I have access to the FAMILIAR project, and jars are installed locally... how to copy them to the lib folder? 

⏺ Let me check if the FAMILIAR jars are in your local Maven repository.

⏺ Bash(ls -la ~/.m2/repository/fr/inria/familiar/)
  ⎿  total 0                                               
     drwxr-xr-x@ 9 mathieuacher  staff  288 Jan  7 22:04 .
     drwxr-xr-x@ 3 mathieuacher  staff   96 Jan  7 14:44 ..
     … +7 lines (ctrl+o to expand)

⏺ The FAMILIAR jars are there. Let me find the exact jar files.

⏺ Bash(find ~/.m2/repository/fr/inria/familiar -name "*.jar" -type f)
  ⎿ /Users/mathieuacher/.m2/repository/fr/inria/familiar/FML3rdPartiesMisc/1.0.10/FML3rdPartiesMisc-1.0.10.jar     
    /Users/mathieuacher/.m2/repository/fr/inria/familiar/FML3rdPartiesForSynthesis/1.0.10/FML3rdPartiesForSynthesis-
    1
    .0.10.jar
    … +6 lines (ctrl+o to expand)

⏺ The jars are already in your local Maven repository (~/.m2/repository), so Maven should find them automatically - you don't actually need to copy them to the lib folder.

  Let me verify that these jars contain the missing classes by checking their contents.

⏺ Bash(jar tf ~/.m2/repository/fr/inria/familiar/FAMILIAR-Standalone/1.0.10/FAMILIAR-Standalone-1.0.10.jar | grep -E
      "(fr/familiar/gui|fr/familiar/fm/converter/tvl)" |…)
  ⎿  (No content)

⏺ The packages are not in the standard jar. Let me check the jar-with-dependencies version.

⏺ Bash(jar tf
      ~/.m2/repository/fr/inria/familiar/FAMILIAR-Standalone/1.0.10/FAMILIAR-Standalone-1.0.10-jar-with-dependencies.jar |
       grep -E "(fr/familiar/gui|fr/familia…)
  ⎿  (No content)

⏺ Bash(jar tf ~/.m2/repository/fr/inria/familiar/FAMILIAR-Standalone/1.0.10/FAMILIAR-Standalone-1.0.10.jar | grep
      "fr/familiar" | head -30)
  ⎿  (No content)

⏺ Bash(jar tf ~/.m2/repository/fr/inria/familiar/FAMILIAR-Standalone/1.0.10/FAMILIAR-Standalone-1.0.10.jar | head -50)
  ⎿  META-INF/                    
     META-INF/MANIFEST.MF
     META-INF/maven/
     … +4 lines (ctrl+o to expand)

⏺ The FAMILIAR-Standalone jar is essentially empty (just metadata). Let me check the main FAMILIAR jar.

⏺ Bash(jar tf ~/.m2/repository/fr/inria/familiar/FAMILIAR/1.0.10/FAMILIAR-1.0.10.jar | grep "fr/familiar" | head -50)
  ⎿  fr/familiar/                  
     fr/familiar/interpreter/
     fr/familiar/experimental/
     … +47 lines (ctrl+o to expand)

⏺ Bash(jar tf ~/.m2/repository/fr/inria/familiar/FAMILIAR/1.0.10/FAMILIAR-1.0.10.jar | grep -E "(gui|tvl|Couple)" )
  ⎿  No matches found

⏺ The problem is that the missing packages (fr.familiar.gui, fr.familiar.fm.converter.tvl) don't exist in any of your FAMILIAR jars. These appear to be GUI-related classes that may have been part of an Eclipse plugin version of FAMILIAR, not the standalone version.

  The missing classes are:
  - fr.familiar.gui.FamiliarEditor
  - fr.familiar.gui.Tab2EnvVar
  - fr.familiar.gui.FamiliarConsole
  - fr.familiar.fm.converter.tvl.Couple

  You have two options:

  1. Exclude the GUI files from compilation - Since these are GUI-specific files that depend on unavailable classes, we can exclude them from the build.
  2. Find the GUI module - If you have another FAMILIAR jar/module that contains the GUI classes.

  Would you like me to exclude the problematic GUI files from the build so the core functionality compiles?

✻ Cogitated for 1m 35s

❯ ok, in fact fr.familiar.gui, fr.familiar.fm.converter.tvl have been removed recently in the FAMILIAR project... and 
  so the jars. Please update the code accordingly                                                                     

⏺ I'll update the code to remove dependencies on the removed FAMILIAR packages. Let me first identify all affected files and then fix them.

⏺ Read(src/foreverse/ksynthesis/gui/ClusteringMetricSelectionListener.java)
  ⎿  Read 92 lines

⏺ Read(src/foreverse/ksynthesis/gui/SimilarityMetricSelectionListener.java)
  ⎿  Read 97 lines

⏺ Read(src/foreverse/ksynthesis/gui/FMSynthesisEnvironment.java)
  ⎿  Read 350 lines

⏺ Read(src/foreverse/ksynthesis/gui/WordNetPropertyFileChooser.java)
  ⎿  Read 43 lines

⏺ Read(src/foreverse/ksynthesis/metrics/ZhangEditDistance.java)
  ⎿  Read 233 lines

⏺ Read(src/foreverse/ksynthesis/gui/ClusterViewer.java)
  ⎿  Read 266 lines

⏺ Read(src/foreverse/ksynthesis/gui/CliqueViewer.java)
  ⎿  Read 159 lines

⏺ Now I understand all the issues. I'll fix them systematically. The GUI files heavily depend on FAMILIAR's GUI components that were removed. The cleanest approach is to:
  1. Remove or disable the GUI integration code
  2. Create a local Couple class in ZhangEditDistance
  3. Fix the Enumeration type issues

  Let me start with the fixes:

⏺ Update(src/foreverse/ksynthesis/gui/ClusteringMetricSelectionListener.java)
  ⎿  Added 58 lines, removed 56 lines                                                                              
      1  package foreverse.ksynthesis.gui;
      2  
      3 -import java.awt.Component;                                                                                
      3  import java.awt.event.ActionEvent;
      4  import java.awt.event.ActionListener;
      5  import java.io.File;
     ...
      14  import foreverse.ksynthesis.metrics.SmithWatermanMetric;
      15  import foreverse.ksynthesis.metrics.WikipediaMinerMetric;
      16  import foreverse.ksynthesis.metrics.WuPalmerMetric;
      18 -import fr.familiar.gui.FamiliarEditor;                                                                   
      19 -import fr.familiar.gui.Tab2EnvVar;                                                                       
      17  
      18  public class ClusteringMetricSelectionListener implements ActionListener {
      19  
      20    private MetricName metric;
      21 +  private FMSynthesisEnvironment environment;                                                            
      22  
      23    public ClusteringMetricSelectionListener(MetricName metric) {
      24      this.metric = metric;
      25    }
      26  
      27 +  public ClusteringMetricSelectionListener(MetricName metric, FMSynthesisEnvironment environment) {      
      28 +    this.metric = metric;                                                                                
      29 +    this.environment = environment;                                                                      
      30 +  }                                                                                                      
      31 +                                                                                                         
      32 +  public void setEnvironment(FMSynthesisEnvironment environment) {                                       
      33 +    this.environment = environment;                                                                      
      34 +  }                                                                                                      
      35 +                                                                                                         
      36    @Override
      37    public void actionPerformed(ActionEvent e) {
      31 -    Component tab = Tab2EnvVar.INSTANCE.getTab().getSelectedComponent();                                 
      38 +    if (environment == null) {                                                                           
      39 +      return;                                                                                            
      40 +    }                                                                                                    
      41  
      33 -    if (tab instanceof FMSynthesisEnvironment) {                                                         
      34 -      FMSynthesisEnvironment environment = (FMSynthesisEnvironment) tab;                                 
      35 -      switch (metric) {                                                                                  
      36 -      case ALWAYS_ZERO:                                                                                  
      37 -        environment.setClusteringMetric(new AlwaysZeroMetric());                                         
      38 -        break;                                                                                           
      39 -      case RANDOM:                                                                                       
      40 -        environment.setClusteringMetric(new RandomMetric());                                             
      41 -        break;                                                                                           
      42 -      case SIMMETRICS_SMITHWATERMAN:                                                                     
      43 -//				environment.setClusteringMetric(new SimmetricsMetric(metric));                                     


      44 -        environment.setClusteringMetric(new SmithWatermanMetric());                                      
      45 -        break;                                                                                           
      46 -      case SIMMETRICS_LEVENSHTEIN:                                                                       
      47 -//				environment.setClusteringMetric(new SimmetricsMetric(metric));                                     


      48 -        environment.setClusteringMetric(new LevenshteinMetric());                                        
      49 -        break;                                                                                           
      50 -      case WORDNET_WUP:                                                                                  
      51 -        File dictionaryWUP = WordNetPropertyFileChooser.getInstance();                                   
      52 -        if (dictionaryWUP != null) {                                                                     
      53 -          WuPalmerMetric wup = new WuPalmerMetric();                                                     
      54 -          wup.init(dictionaryWUP);                                                                       
      55 -          environment.setClusteringMetric(wup);	                                                         


      42 +    switch (metric) {                                                                                    
      43 +    case ALWAYS_ZERO:                                                                                    
      44 +      environment.setClusteringMetric(new AlwaysZeroMetric());                                           
      45 +      break;                                                                                             
      46 +    case RANDOM:                                                                                         
      47 +      environment.setClusteringMetric(new RandomMetric());                                               
      48 +      break;                                                                                             
      49 +    case SIMMETRICS_SMITHWATERMAN:                                                                       
      50 +      environment.setClusteringMetric(new SmithWatermanMetric());                                        
      51 +      break;                                                                                             
      52 +    case SIMMETRICS_LEVENSHTEIN:                                                                         
      53 +      environment.setClusteringMetric(new LevenshteinMetric());                                          
      54 +      break;                                                                                             
      55 +    case WORDNET_WUP:                                                                                    
      56 +      File dictionaryWUP = WordNetPropertyFileChooser.getInstance();                                     
      57 +      if (dictionaryWUP != null) {                                                                       
      58 +        WuPalmerMetric wup = new WuPalmerMetric();                                                       
      59 +        wup.init(dictionaryWUP);                                                                         
      60 +        environment.setClusteringMetric(wup);                                                            
      61 +      }                                                                                                  
      62 +      break;                                                                                             
      63 +    case WORDNET_PATHLENGTH:                                                                             
      64 +      File dictionaryPL = WordNetPropertyFileChooser.getInstance();                                      
      65 +      if (dictionaryPL != null) {                                                                        
      66 +        PathLengthMetric pl = new PathLengthMetric();                                                    
      67 +        pl.init(dictionaryPL);                                                                           
      68 +        environment.setClusteringMetric(pl);                                                             
      69 +      }                                                                                                  
      70 +      break;                                                                                             
      71 +    case WIKIPEDIA_MINER:                                                                                
      72 +      JFileChooser fileChooser = new JFileChooser();                                                     
      73 +      int choice = fileChooser.showOpenDialog(null);                                                     
      74 +      if (choice == JFileChooser.APPROVE_OPTION) {                                                       
      75 +        File propertiesFile = fileChooser.getSelectedFile();                                             
      76 +        try {                                                                                            
      77 +          WikipediaMinerMetric wikipediaMinerMetric = new WikipediaMinerMetric();                        
      78 +          wikipediaMinerMetric.init(propertiesFile);                                                     
      79 +          environment.setClusteringMetric(wikipediaMinerMetric);                                         
      80 +        } catch (Exception e1) {                                                                         
      81 +          e1.printStackTrace();                                                                          
      82          }
      57 -        break;                                                                                           
      58 -      case WORDNET_PATHLENGTH:                                                                           
      59 -        File dictionaryPL = WordNetPropertyFileChooser.getInstance();                                    
      60 -        if (dictionaryPL != null) {                                                                      
      61 -          PathLengthMetric pl = new PathLengthMetric();                                                  
      62 -          pl.init(dictionaryPL);                                                                         
      63 -          environment.setClusteringMetric(pl);	                                                          


      64 -        }                                                                                                
      65 -        break;                                                                                           
      66 -      case WIKIPEDIA_MINER:                                                                              
      67 -        JFileChooser fileChooser = new JFileChooser();                                                   
      68 -        int choice = fileChooser.showOpenDialog(FamiliarEditor.INSTANCE);                                
      69 -        if (choice == JFileChooser.APPROVE_OPTION) {                                                     
      70 -          File propertiesFile = fileChooser.getSelectedFile();                                           
      71 -          try {                                                                                          
      72 -            WikipediaMinerMetric wikipediaMinerMetric = new WikipediaMinerMetric();                      
      73 -            wikipediaMinerMetric.init(propertiesFile);                                                   
      74 -            environment.setClusteringMetric(wikipediaMinerMetric);                                       
      75 -          } catch (Exception e1) {                                                                       
      76 -            e1.printStackTrace();                                                                        
      77 -          }                                                                                              
      78 -        }	                                                                                               

      79 -        break;                                                                                           
      80 -                                                                                                         
      81 -        // TODO : add LSA when ready                                                                     
      82 -      default:                                                                                           
      83 -        break;                                                                                           
      84 -                                                                                                         
      83        }
      86 -                                                                                                         
      84 +      break;                                                                                             
      85 +                                                                                                         
      86 +    default:                                                                                             
      87 +      break;                                                                                             
      88 +                                                                                                         
      89      }
      90  
      91    }

⏺ Update(src/foreverse/ksynthesis/gui/SimilarityMetricSelectionListener.java)
  ⎿  Added 57 lines, removed 62 lines                                                                              
      1  package foreverse.ksynthesis.gui;
      2  
      3 -import java.awt.Component;                                                                                
      3  import java.awt.event.ActionEvent;
      4  import java.awt.event.ActionListener;
      5  import java.io.File;
     ...
      14  import foreverse.ksynthesis.metrics.SmithWatermanMetric;
      15  import foreverse.ksynthesis.metrics.WikipediaMinerMetric;
      16  import foreverse.ksynthesis.metrics.WuPalmerMetric;
      18 -import fr.familiar.gui.FamiliarEditor;                                                                   
      19 -import fr.familiar.gui.Tab2EnvVar;                                                                       
      17  
      18  public class SimilarityMetricSelectionListener implements ActionListener {
      19  
      20    private MetricName metric;
      21 +  private FMSynthesisEnvironment environment;                                                            
      22  
      23    public SimilarityMetricSelectionListener(MetricName metric) {
      24      this.metric = metric;
      25    }
      26  
      27 +  public SimilarityMetricSelectionListener(MetricName metric, FMSynthesisEnvironment environment) {      
      28 +    this.metric = metric;                                                                                
      29 +    this.environment = environment;                                                                      
      30 +  }                                                                                                      
      31 +                                                                                                         
      32 +  public void setEnvironment(FMSynthesisEnvironment environment) {                                       
      33 +    this.environment = environment;                                                                      
      34 +  }                                                                                                      
      35 +                                                                                                         
      36    @Override
      37    public void actionPerformed(ActionEvent e) {
      31 -    Component tab = Tab2EnvVar.INSTANCE.getTab().getSelectedComponent();                                 
      38 +    if (environment == null) {                                                                           
      39 +      return;                                                                                            
      40 +    }                                                                                                    
      41  
      33 -    if (tab instanceof FMSynthesisEnvironment) {                                                         
      34 -      FMSynthesisEnvironment environment = (FMSynthesisEnvironment) tab;                                 
      35 -      switch (metric) {                                                                                  
      36 -      case ALWAYS_ZERO:                                                                                  
      37 -        environment.setParentSimilarityMetric(new AlwaysZeroMetric());                                   
      38 -        break;                                                                                           
      39 -      case RANDOM:                                                                                       
      40 -        environment.setParentSimilarityMetric(new RandomMetric());                                       
      41 -        break;                                                                                           
      42 -      case SIMMETRICS_SMITHWATERMAN:                                                                     
      43 -//				environment.setParentSimilarityMetric(new SimmetricsMetric(metric));                               


      44 -        environment.setParentSimilarityMetric(new SmithWatermanMetric());                                
      45 -        break;                                                                                           
      46 -      case SIMMETRICS_LEVENSHTEIN:                                                                       
      47 -//				environment.setParentSimilarityMetric(new SimmetricsMetric(metric));                               


      48 -        environment.setParentSimilarityMetric(new LevenshteinMetric());                                  
      49 -        break;                                                                                           
      50 -      case WORDNET_WUP:                                                                                  
      51 -        File dictionaryWUP = WordNetPropertyFileChooser.getInstance();                                   
      52 -        if (dictionaryWUP != null) {                                                                     
      53 -          WuPalmerMetric wup = new WuPalmerMetric();                                                     
      54 -          wup.init(dictionaryWUP);                                                                       
      55 -          environment.setParentSimilarityMetric(wup);	                                                   


      42 +    switch (metric) {                                                                                    
      43 +    case ALWAYS_ZERO:                                                                                    
      44 +      environment.setParentSimilarityMetric(new AlwaysZeroMetric());                                     
      45 +      break;                                                                                             
      46 +    case RANDOM:                                                                                         
      47 +      environment.setParentSimilarityMetric(new RandomMetric());                                         
      48 +      break;                                                                                             
      49 +    case SIMMETRICS_SMITHWATERMAN:                                                                       
      50 +      environment.setParentSimilarityMetric(new SmithWatermanMetric());                                  
      51 +      break;                                                                                             
      52 +    case SIMMETRICS_LEVENSHTEIN:                                                                         
      53 +      environment.setParentSimilarityMetric(new LevenshteinMetric());                                    
      54 +      break;                                                                                             
      55 +    case WORDNET_WUP:                                                                                    
      56 +      File dictionaryWUP = WordNetPropertyFileChooser.getInstance();                                     
      57 +      if (dictionaryWUP != null) {                                                                       
      58 +        WuPalmerMetric wup = new WuPalmerMetric();                                                       
      59 +        wup.init(dictionaryWUP);                                                                         
      60 +        environment.setParentSimilarityMetric(wup);                                                      
      61 +      }                                                                                                  
      62 +      break;                                                                                             
      63 +    case WORDNET_PATHLENGTH:                                                                             
      64 +      File dictionaryPL = WordNetPropertyFileChooser.getInstance();                                      
      65 +      if (dictionaryPL != null) {                                                                        
      66 +        PathLengthMetric pl = new PathLengthMetric();                                                    
      67 +        pl.init(dictionaryPL);                                                                           
      68 +        environment.setParentSimilarityMetric(pl);                                                       
      69 +      }                                                                                                  
      70 +      break;                                                                                             
      71 +    case WIKIPEDIA_MINER:                                                                                
      72 +      JFileChooser fileChooser = new JFileChooser();                                                     
      73 +      int choice = fileChooser.showOpenDialog(null);                                                     
      74 +      if (choice == JFileChooser.APPROVE_OPTION) {                                                       
      75 +        File propertiesFile = fileChooser.getSelectedFile();                                             
      76 +        try {                                                                                            
      77 +          WikipediaMinerMetric wikipediaMinerMetric = new WikipediaMinerMetric();                        
      78 +          wikipediaMinerMetric.init(propertiesFile);                                                     
      79 +          environment.setParentSimilarityMetric(wikipediaMinerMetric);                                   
      80 +        } catch (Exception e1) {                                                                         
      81 +          e1.printStackTrace();                                                                          
      82          }
      57 -        break;                                                                                           
      58 -      case WORDNET_PATHLENGTH:                                                                           
      59 -        File dictionaryPL = WordNetPropertyFileChooser.getInstance();                                    
      60 -        if (dictionaryPL != null) {                                                                      
      61 -          PathLengthMetric pl = new PathLengthMetric();                                                  
      62 -          pl.init(dictionaryPL);                                                                         
      63 -          environment.setParentSimilarityMetric(pl);	                                                    


      64 -        }                                                                                                
      65 -        break;                                                                                           
      66 -//			case LSA_LSI: // TODO : restore this when LSA is ready                                              


      67 -//				WeightedImplicationGraph<String> originalBig = environment.getSynthesizer().getOriginalBig();      

      68 -//				try {                                                                                              


      69 -//					environment.setParentSimilarityMetric(new LatentSemanticMetric());                                


      70 -//				} catch (Exception e1) {                                                                           


      71 -//					// TODO Auto-generated catch block                                                                


      72 -//					e1.printStackTrace();                                                                             


      73 -//				}                                                                                                  


      74 -//				break;                                                                                             


      75 -      case WIKIPEDIA_MINER:                                                                              
      76 -        JFileChooser fileChooser = new JFileChooser();                                                   
      77 -        int choice = fileChooser.showOpenDialog(FamiliarEditor.INSTANCE);                                
      78 -        if (choice == JFileChooser.APPROVE_OPTION) {                                                     
      79 -          File propertiesFile = fileChooser.getSelectedFile();                                           
      80 -          try {                                                                                          
      81 -            WikipediaMinerMetric wikipediaMinerMetric = new WikipediaMinerMetric();                      
      82 -            wikipediaMinerMetric.init(propertiesFile);                                                   
      83 -            environment.setParentSimilarityMetric(wikipediaMinerMetric);                                 
      84 -          } catch (Exception e1) {                                                                       
      85 -                                                                                                         
      86 -          }                                                                                              
      87 -        }	                                                                                               

      88 -        break;                                                                                           
      89 -      default:                                                                                           
      90 -        break;                                                                                           
      91 -                                                                                                         
      83        }
      84 +      break;                                                                                             
      85 +    default:                                                                                             
      86 +      break;                                                                                             
      87 +                                                                                                         
      88      }
      89    }
      90  

⏺ Update(src/foreverse/ksynthesis/gui/FMSynthesisEnvironment.java)
  ⎿  Removed 2 lines                                                                                               
      30  import foreverse.ksynthesis.gui.actions.SetRootAction;
      31  import foreverse.ksynthesis.gui.actions.SynthesisAction;
      32  import foreverse.ksynthesis.metrics.MetricName;
      33 -import fr.familiar.gui.FamiliarConsole;                                                                  
      34 -import fr.familiar.gui.Tab2EnvVar;                                                                       
      33  import fr.familiar.variable.FeatureModelVariable;
      34  
      35  

⏺ Update(src/foreverse/ksynthesis/gui/FMSynthesisEnvironment.java)
  ⎿  Added 1 line, removed 4 lines                                                                                 
      65      JSplitPane globalSplitPane = new JSplitPane(JSplitPane.HORIZONTAL_SPLIT, leftSplitPane, fmViewer);
      66      this.add(globalSplitPane);
      67  
      68 -    // Create a new tab with the environment and add the new FM to the variables                         
      69 -    FeatureModelVariable newFmv = synthesizer.getFeatureModelVariable();                                 
      70 -    FamiliarConsole.INSTANCE.addOrReplaceFMVariable(newFmv);                                             
      71 -    Tab2EnvVar.INSTANCE.createNewTab(newFmv.getIdentifier(), this);                                      
      68 +    // Note: Tab/console integration removed - FAMILIAR GUI no longer available                          
      69  
      70      update(synthesizer, null); // Initialize display
      71  

⏺ Update(src/foreverse/ksynthesis/gui/FMSynthesisEnvironment.java)
  ⎿  Added 1 line, removed 3 lines                                                                                 
      159  
      160    public void computeCompleteFeatureModel() {
      161      FeatureModelVariable computedFM = synthesizer.computeCompleteFeatureModel();
      162 -    FamiliarConsole.INSTANCE.addOrReplaceFMVariable(computedFM);                                        
      162      FMViewer computedFMViewer = new JGraphXFMViewer();
      163      computedFMViewer.updateFM(computedFM);
      165 -    Tab2EnvVar.INSTANCE.createNewTab(computedFM.getIdentifier(), computedFMViewer);                     
      166 -                                                                                                        
      164 +    // Note: Tab/console integration removed - FAMILIAR GUI no longer available                         
      165    }
      166  
      167  

⏺ Read(src/foreverse/ksynthesis/gui/FMSynthesisEnvironment.java)
  ⎿  Read 120 lines

⏺ Update(src/foreverse/ksynthesis/gui/FMSynthesisEnvironment.java)
  ⎿  Added 15 lines, removed 34 lines                                                                              
      165    }
      166  
      167  
      168 -  public static JMenu createSynthesisMenu() {                                                           
      168 +  public JMenu createSynthesisMenu() {                                                                  
      169  
      170      // Parent similarity metric selection
      171      JMenu parentSimilarityMetricMenu = new JMenu("Similarity metric");
     ...
      173  
      174      for (MetricName metric : MetricName.values()) {
      175        JRadioButtonMenuItem metricItem = new JRadioButtonMenuItem(metric.toString());
      176 -      metricItem.addActionListener(new SimilarityMetricSelectionListener(metric));                      
      176 +      metricItem.addActionListener(new SimilarityMetricSelectionListener(metric, this));                
      177        parentSimilarityMetricMenu.add(metricItem);
      178        parentSimilarityMetricGroup.add(metricItem);
      179        if (metric.equals(InteractiveFMSynthesizer.defaultParentSimilarityMetric)) {
      180 -        metricItem.setSelected(true);	                                                                  


      180 +        metricItem.setSelected(true);                                                                   
      181        }
      182      }
      183  
     ...
      188  
      189      for (MetricName metric : MetricName.values()) {
      190        JRadioButtonMenuItem metricItem = new JRadioButtonMenuItem(metric.toString());
      191 -      metricItem.addActionListener(new ClusteringMetricSelectionListener(metric));                      
      191 +      metricItem.addActionListener(new ClusteringMetricSelectionListener(metric, this));                
      192        clusteringMetricMenu.add(metricItem);
      193        clusteringMetricGroup.add(metricItem);
      194 -      if (metric.equals(InteractiveFMSynthesizer.defaultClusteringSimilarityMetric)) {                  
      194 +      if (metric.equals(InteractiveFMSynthesizer.defaultClusteringSimilarityMetric)) {                  
      195          metricItem.setSelected(true);
      196        }
      197      }
      198  
      199      // Clustering threshold selection
      200 +    final FMSynthesisEnvironment self = this;                                                           
      201      JMenuItem clusteringThreshold= new JMenuItem("Define clustering threshold...");
      202      clusteringThreshold.addActionListener(new ActionListener() {
      203  
      204        @Override
      205        public void actionPerformed(ActionEvent e) {
      205 -        Component tab = Tab2EnvVar.INSTANCE.getTab().getSelectedComponent();                            
      206 +        // Display a input dialog to enter the threshold                                                
      207 +        ThresholdValueDialog dialog = new ThresholdValueDialog();                                       
      208  
      207 -        if (tab instanceof FMSynthesisEnvironment) {                                                    
      208 -          FMSynthesisEnvironment environment = (FMSynthesisEnvironment) tab;                            
      209 -                                                                                                        
      210 -          // Display a input dialog to enter the threshold                                              
      211 -          ThresholdValueDialog dialog = new ThresholdValueDialog();                                     
      212 -                                                                                                        
      213 -          double threshold = dialog.getValue();                                                         
      214 -          if (threshold != -1) {                                                                        
      215 -            environment.setClusteringThreshold(threshold);	                                             


      216 -          }                                                                                             
      217 -                                                                                                        
      209 +        double threshold = dialog.getValue();                                                           
      210 +        if (threshold != -1) {                                                                          
      211 +          self.setClusteringThreshold(threshold);                                                       
      212          }
      213        }
      214      });
     ...
      219  
      220        @Override
      221        public void actionPerformed(ActionEvent e) {
      228 -        Component tab = Tab2EnvVar.INSTANCE.getTab().getSelectedComponent();                            
      229 -                                                                                                        
      230 -        if (tab instanceof FMSynthesisEnvironment) {                                                    
      231 -          FMSynthesisEnvironment environment = (FMSynthesisEnvironment) tab;                            
      232 -          environment.undo();                                                                           
      233 -        }                                                                                               
      222 +        self.undo();                                                                                    
      223        }
      224      });
      236 -                                                                                                        
      237 -                                                                                                        
      225 +                                                                                                        
      226 +                                                                                                        
      227      // Complete FM according to a heuristic
      228      JMenuItem completeFM = new JMenuItem("Complete FM");
      229      completeFM.addActionListener(new ActionListener() {
      230  
      231        @Override
      232        public void actionPerformed(ActionEvent e) {
      244 -        Component tab = Tab2EnvVar.INSTANCE.getTab().getSelectedComponent();                            
      245 -                                                                                                        
      246 -        if (tab instanceof FMSynthesisEnvironment) {                                                    
      247 -          FMSynthesisEnvironment environment = (FMSynthesisEnvironment) tab;                            
      248 -          environment.computeCompleteFeatureModel();                                                    
      249 -        }                                                                                               
      233 +        self.computeCompleteFeatureModel();                                                             
      234        }
      235      });
      236  
     ...
      243      synthesisMenu.add(completeFM);
      244      synthesisMenu.add(undo);
      245  
      262 -    // Enable the menu only when the active tab is a synthesis environment                              
      263 -    Tab2EnvVar.INSTANCE.getTab().addChangeListener(new SynthesisTabListener(synthesisMenu));            
      264 -                                                                                                        
      246      return synthesisMenu;
      247    }
      248  

⏺ Update(src/foreverse/ksynthesis/gui/FMSynthesisEnvironment.java)
  ⎿  Removed 1 line                                                                                                
      1  package foreverse.ksynthesis.gui;
      2  
      3 -import java.awt.Component;                                                                                
      3  import java.awt.GridLayout;
      4  import java.awt.event.ActionEvent;
      5  import java.awt.event.ActionListener;

⏺ Update(src/foreverse/ksynthesis/gui/WordNetPropertyFileChooser.java)
  ⎿  Added 2 lines, removed 16 lines                                                                               
       1  package foreverse.ksynthesis.gui;
       2  
       3  import java.io.File;
       4 -import java.io.FileInputStream;                                                                          
       5 -import java.io.FileNotFoundException;                                                                    
       4  
       5  import javax.swing.JFileChooser;
       6  
       9 -import net.sf.extjwnl.JWNLException;                                                                     
      10 -import net.sf.extjwnl.dictionary.Dictionary;                                                             
      11 -import fr.familiar.gui.FamiliarEditor;                                                                   
       7  
      13 -                                                                                                         
       8  public class WordNetPropertyFileChooser {
       9  
      10    private WordNetPropertyFileChooser() {
     ...
      18    public static File getInstance() {
      19      File propertiesFile = null;
      20      JFileChooser fileChooser = new JFileChooser();
      27 -    int choice = fileChooser.showOpenDialog(FamiliarEditor.INSTANCE);                                    
      21 +    int choice = fileChooser.showOpenDialog(null);                                                       
      22      if (choice == JFileChooser.APPROVE_OPTION) {
      23        propertiesFile = fileChooser.getSelectedFile();
      30 -      //				try {                                                                                        


      31 -      //					dictionary = Dictionary.getInstance(new FileInputStream(propertiesFile));                   

      32 -      //					Dictionary.setInstance(dictionary);                                                         


      33 -      //				} catch (FileNotFoundException e) {                                                          


      34 -      //					e.printStackTrace();                                                                        


      35 -      //				} catch (JWNLException e) {                                                                  


      36 -      //					e.printStackTrace();                                                                        


      37 -      //				}                                                                                            


      38 -    }	                                                                                                   


      24 +    }                                                                                                    
      25      return propertiesFile;
      26    }
      27  

⏺ Update(src/foreverse/ksynthesis/metrics/ZhangEditDistance.java)
  ⎿  Removed 1 line                                                                                                
      1  package foreverse.ksynthesis.metrics;
      2  
      3 -import fr.familiar.fm.converter.tvl.Couple;                                                               
      3  import fr.familiar.variable.FeatureModelVariable;
      4  import gsd.synthesis.FeatureGraph;
      5  import gsd.synthesis.FeatureNode;

⏺ Update(src/foreverse/ksynthesis/metrics/ZhangEditDistance.java)
  ⎿  Added 32 lines, removed 3 lines                                                                               
      221      }
      222    }
      223  
      224 -  private class ForestCouple extends Couple<Forest, Forest>{                                            
      224 +  private class ForestCouple {                                                                          
      225 +    private final Forest first;                                                                         
      226 +    private final Forest second;                                                                        
      227  
      228      public ForestCouple(Forest first, Forest second) {
      227 -      super(first, second);                                                                             
      229 +      this.first = first;                                                                               
      230 +      this.second = second;                                                                             
      231      }
      229 -                                                                                                        
      232 +                                                                                                        
      233 +    @Override                                                                                           
      234 +    public int hashCode() {                                                                             
      235 +      final int prime = 31;                                                                             
      236 +      int result = 1;                                                                                   
      237 +      result = prime * result + getOuterType().hashCode();                                              
      238 +      result = prime * result + ((first == null) ? 0 : first.hashCode());                               
      239 +      result = prime * result + ((second == null) ? 0 : second.hashCode());                             
      240 +      return result;                                                                                    
      241 +    }                                                                                                   
      242 +                                                                                                        
      243 +    @Override                                                                                           
      244 +    public boolean equals(Object obj) {                                                                 
      245 +      if (obj instanceof ForestCouple) {                                                                
      246 +        ForestCouple that = (ForestCouple) obj;                                                         
      247 +        boolean firstEquals = (this.first == null && that.first == null) ||                             
      248 +          (this.first != null && this.first.equals(that.first));                                        
      249 +        boolean secondEquals = (this.second == null && that.second == null) ||                          
      250 +          (this.second != null && this.second.equals(that.second));                                     
      251 +        return firstEquals && secondEquals;                                                             
      252 +      }                                                                                                 
      253 +      return false;                                                                                     
      254 +    }                                                                                                   
      255 +                                                                                                        
      256 +    private ZhangEditDistance getOuterType() {                                                          
      257 +      return ZhangEditDistance.this;                                                                    
      258 +    }                                                                                                   
      259    }
      260  }

⏺ Update(src/foreverse/ksynthesis/gui/ClusterViewer.java)
  ⎿  Added 2 lines, removed 1 line                                                                                 
      160    }
      161  
      162    private void updateSelectedClusters(List<String> selectedFeatures, List<String> unselectedFeatures, JT
           ree tree, DefaultMutableTreeNode root) {
      163 -    Enumeration<DefaultMutableTreeNode> it = root.depthFirstEnumeration();                              
      163 +    @SuppressWarnings("unchecked")                                                                      
      164 +    Enumeration<DefaultMutableTreeNode> it = (Enumeration<DefaultMutableTreeNode>) (Enumeration<?>) root
          +.depthFirstEnumeration();                                                                               
      165      while (it.hasMoreElements()) {
      166        DefaultMutableTreeNode node = it.nextElement();
      167        if (selectedFeatures.contains(node.toString())) {

⏺ Update(src/foreverse/ksynthesis/gui/CliqueViewer.java)
  ⎿  Added 2 lines, removed 1 line                                                                                 
      110    }
      111  
      112    public void updateSelectedCliques(List<String> selectedFeatures, List<String> unselectedFeatures) {
      113 -    Enumeration<DefaultMutableTreeNode> it = root.depthFirstEnumeration();                              
      113 +    @SuppressWarnings("unchecked")                                                                      
      114 +    Enumeration<DefaultMutableTreeNode> it = (Enumeration<DefaultMutableTreeNode>) (Enumeration<?>) root
          +.depthFirstEnumeration();                                                                               
      115      while (it.hasMoreElements()) {
      116        DefaultMutableTreeNode node = it.nextElement();
      117        if (selectedFeatures.contains(node.toString())) {

⏺ Bash(mvn clean install) timeout: 5m 0s
  ⎿  [INFO] Scanning for projects...                                                
     [INFO]
     [INFO] ---------------< fr.inria.familiar.foreverse:KSynthesis >---------------
     … +213 lines (ctrl+o to expand)

⏺ Build successful. Let me update the todo list.

⏺ BUILD SUCCESS

  I've updated the code to remove dependencies on the removed FAMILIAR packages. Here's a summary of the changes:
  File: pom.xml
  Changes: Updated Java source/target version from 5 to 1.8
  ────────────────────────────────────────
  File: ClusteringMetricSelectionListener.java
  Changes: Removed fr.familiar.gui imports, refactored to accept environment via constructor/setter
  ────────────────────────────────────────
  File: SimilarityMetricSelectionListener.java
  Changes: Removed fr.familiar.gui imports, refactored to accept environment via constructor/setter
  ────────────────────────────────────────
  File: FMSynthesisEnvironment.java
  Changes: Removed FamiliarConsole and Tab2EnvVar usage, changed createSynthesisMenu() from static to instance method
  ────────────────────────────────────────
  File: WordNetPropertyFileChooser.java
  Changes: Removed FamiliarEditor import, uses null as parent for file chooser
  ────────────────────────────────────────
  File: ZhangEditDistance.java
  Changes: Removed fr.familiar.fm.converter.tvl.Couple import, created local ForestCouple class with equals/hashCode
  ────────────────────────────────────────
  File: ClusterViewer.java
  Changes: Fixed Enumeration<TreeNode> to Enumeration<DefaultMutableTreeNode> cast
  ────────────────────────────────────────
  File: CliqueViewer.java
  Changes: Fixed Enumeration<TreeNode> to Enumeration<DefaultMutableTreeNode> cast
  The project now compiles successfully and the jar files have been installed to your local Maven repository.

✻ Cooked for 5m 58s

❯ commit the changes 

⏺ Bash(git -C /Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis status)
  ⎿  On branch master                               
     Your branch is up to date with 'origin/master'.
     … +13 lines (ctrl+o to expand)

⏺ Bash(git -C /Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis diff)
  ⎿  diff --git a/KSynthesis/pom.xml b/KSynthesis/pom.xml
     index 4e875b4..6943745 100644
     --- a/KSynthesis/pom.xml
     … +590 lines (ctrl+o to expand)

⏺ Bash(git -C /Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis log --oneline -5)
  ⎿  eca9dec Merge pull request #1 from fcoulon/familiar-test                                      
     45a1546 Fix maven config to take in acount the extraction of the tests of the FAMILIAR project
     6c320bd put FAMILIAR in provided scope
     … +2 lines (ctrl+o to expand)

⏺ Bash(git add pom.xml src/foreverse/ksynthesis/gui/CliqueViewer.java src/foreverse/ksynthesis/gui/ClusterViewer.java
      src/foreverse/ksynthesis/gui/ClusteringMetricSele…)
  ⎿  [master 9693bc9] Remove dependencies on removed FAMILIAR GUI packages
      8 files changed, 172 insertions(+), 186 deletions(-)

⏺ Bash(git -C /Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis log -1)
  ⎿  commit 9693bc98a58aa61fb8f8d0dbaaf657c2d3108527
     Author: Mathieu Acher <mathieu.acher@irisa.fr>
     Date:   Wed Jan 7 23:10:07 2026 +0100
     … +10 lines (ctrl+o to expand)

⏺ Done. Commit created successfully:

  9693bc9 Remove dependencies on removed FAMILIAR GUI packages

  The commit includes all 8 modified files with the changes to remove the deprecated FAMILIAR GUI dependencies and update the Java version.

✻ Cooked for 44s

❯ I'd like to push it, but I am not sure I have the push rights on https://github.com/gbecan/FOReverSE-KSynthesis 

⏺ Bash(git -C /Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis remote -v)
  ⎿  origin	https://github.com/gbecan/FOReverSE-KSynthesis.git (fetch) 
     origin	https://github.com/gbecan/FOReverSE-KSynthesis.git (push)

⏺ The remote origin points to gbecan/FOReverSE-KSynthesis. You have a few options:

  1. Try pushing - If you're a collaborator, it will work:
  git push origin master
  2. Fork and push - If you don't have push rights:
    - Fork the repo to your GitHub account (e.g., mathieuacher/FOReverSE-KSynthesis)
    - Add your fork as a remote and push there
    - Open a pull request to the original repo
  3. Create a PR from your fork - I can help set this up if you already have a fork or want to create one.

  Would you like me to try pushing, or help you set up a fork?

❯ try pushing 

⏺ Bash(git -C /Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis push origin master)
  ⎿  Error: Exit code 128
     remote: Permission to gbecan/FOReverSE-KSynthesis.git denied to acherm.
     fatal: unable to access 'https://github.com/gbecan/FOReverSE-KSynthesis.git/': The requested URL returned error: 403

⏺ As expected, you don't have push rights to gbecan/FOReverSE-KSynthesis.

  To contribute your changes, you can:

  1. Fork the repository on GitHub (go to https://github.com/gbecan/FOReverSE-KSynthesis and click "Fork")
  2. Add your fork as a remote and push:
  git remote add myfork https://github.com/mathieuacher/FOReverSE-KSynthesis.git
  git push myfork master
  3. Open a pull request from your fork to the original repo

  Would you like me to help set this up once you've created the fork?

❯ please push onto https://github.com/FAMILIAR-project/FOReverSE-KSynthesis 

⏺ Bash(git -C /Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis remote add familiar
      https://github.com/FAMILIAR-project/FOReverSE-KSynthesis.git && git -C /U…)
  ⎿  Error: Exit code 128
     remote: Permission to FAMILIAR-project/FOReverSE-KSynthesis.git denied to acherm.
     fatal: unable to access 'https://github.com/FAMILIAR-project/FOReverSE-KSynthesis.git/': The requested URL returned 
     error: 403

⏺ Same permission issue with HTTPS. Let me try with SSH instead:

⏺ Bash(git -C /Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis remote set-url familiar
      git@github.com:FAMILIAR-project/FOReverSE-KSynthesis.git && git -C /U…)
  ⎿  Error: Exit code 128
     git@github.com: Permission denied (publickey).
     fatal: Could not read from remote repository.

     Please make sure you have the correct access rights
     and the repository exists.

⏺ Both HTTPS and SSH authentication failed. This suggests either:

  1. No push access to FAMILIAR-project/FOReverSE-KSynthesis for your GitHub account
  2. Authentication issue - your credentials aren't configured for this terminal session

  You may need to:
  - Verify you're a member of the FAMILIAR-project organization with write access
  - Use a personal access token (for HTTPS) or configure SSH keys
  - Run gh auth login if you have GitHub CLI installed

  Would you like me to check if the repository exists and if you can authenticate via gh?

❯ sorry, push onto https://github.com/acherm/FOReverSE-KSynthesis 

⏺ Bash(git -C /Users/mathieuacher/SANDBOX/FOReverSE-KSynthesis/KSynthesis remote add acherm
      https://github.com/acherm/FOReverSE-KSynthesis.git && git -C /Users/mathieu…)
  ⎿  To https://github.com/acherm/FOReverSE-KSynthesis.git
        eca9dec..9693bc9  master -> master

⏺ Pushed successfully to your fork:

  eca9dec..9693bc9  master -> master

  Your changes are now at https://github.com/acherm/FOReverSE-KSynthesis

──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
❯ create a pull request                                                                                            ↵ send
──────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
  ⏵⏵ accept edits on (shift+tab to cycle)



