# Yuqicheng/CP4KGE-models

## Resumen

CP4KGE-models es un repositorio de checkpoints de modelos de embedding de grafos de conocimiento (KGE) entrenados para los experimentos de la librería CP4KGE, desarrollada por Yuqicheng Zhu y colaboradores. CP4KGE convierte las puntuaciones de un modelo KGE en conjuntos de predicción que contienen la respuesta verdadera con una probabilidad elegida (por ejemplo, el 90 %) y transforma la confianza predicha de un triple de un grafo de conocimiento incierto en un intervalo con cobertura garantizada.

El repositorio contiene 105 checkpoints en formato LibKGE: 45 modelos de predicción de enlaces (DistMult, ComplEx y RESCAL sobre Nations, UMLS y Kinship, 5 semillas cada uno) y 60 modelos de grafos inciertos (UKGE con salida logística y rectificada, PASSLEAF y BEUrRE sobre CN15k, NL27k y PPI5k, 5 semillas cada uno). No es un modelo de lenguaje: es un conjunto de modelos de graph machine learning supervisados por tarea y dataset, con un tamaño total de repositorio de 0,9 GB.

Su relevancia actual radica en que implementa los métodos de tres artículos publicados en 2025 (KGCP en NAACL, CondKGCP en Findings of ACL y UnKGCP en EMNLP) y ofrece checkpoints verificados que reproducen las métricas de los papers, lo que facilita la comparación y la reutilización en investigación sobre cuantificación de incertidumbre en grafos de conocimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelos KGE bilineales y basados en cajas: DistMult, ComplEx, RESCAL, UKGE (salida logística y rectificada), PASSLEAF y BEUrRE |
| Parametros totales | No disponible (depende del dataset y del modelo; el repositorio ocupa 0,9 GB en total) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelos de embedding de entidades y relaciones, no de secuencias) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje; los nombres de entidades y relaciones provienen de los datasets) |
| Licencia | MIT para los pesos; los nombres de entidades y relaciones mantienen la licencia de sus datasets de origen (por ejemplo, CC BY-NC-ND 3.0 para Kinship y CC BY-SA 4.0 para ConceptNet/CN15k) |
| Formato de pesos | Checkpoints empaquetados de LibKGE (`.pt` de PyTorch con pesos, configuración e identificadores de entidades y relaciones) |

## Arquitectura y entrenamiento

Los 45 modelos de predicción de enlaces emplean tres arquitecturas KGE clásicas: DistMult (producto bilineal diagonal), ComplEx (producto bilineal en espacio complejo) y RESCAL (producto bilineal completo). Se entrenaron con LibKGE, parcheado para PyTorch reciente y Apple Silicon, y se ajustaron por dataset siguiendo el protocolo de Ruffinelli et al. (ICLR 2020) adaptado a grafos pequeños. Cada configuración se entrenó con 5 semillas.

Los 60 modelos de grafos inciertos predicen la confianza en [0, 1] de un triple: UKGE con salida logística y con rectificador acotado (Chen et al., AAAI 2019), PASSLEAF (Chen et al., AAAI 2021), que entrena UKGE con un pool de muestras pseudoetiquetadas, y BEUrRE (Chen et al., NAACL 2021), basado en embeddings de cajas probabilísticos. Estos checkpoints son conversiones de los modelos originales entrenados por los autores de UnKGCP con TensorFlow 1 (UKGE y PASSLEAF) y PyTorch (BEUrRE), no entrenamientos nuevos. Cada archivo registra los ficheros originales, sus tamaños y sus sumas SHA-256 en `checkpoint["source"]`. La verificación muestra que los modelos UKGE y PASSLEAF reproducen la fórmula de UKGE sobre los arrays originales con diferencias de hasta 2,4e-7 en float32, y que los modelos BEUrRE devuelven exactamente las confidencias del código original.

## Capacidades

- Predicción de enlaces en grafos de conocimiento: puntuación de triples (cabeza, relación, cola) para ranking de entidades candidatas.
- Generación de conjuntos de predicción conformes con cobertura garantizada (KGCP), es decir, conjuntos de respuestas que contienen la respuesta verdadera con una probabilidad elegida.
- Conjuntos de predicción con cobertura condicionada por relación (CondKGCP).
- Predicción de confianza en [0, 1] de triples en grafos de conocimiento inciertos (UKGE, PASSLEAF, BEUrRE).
- Intervalos de confianza con garantía estadística para las confidencias predichas (UnKGCP).
- Carga directa de checkpoints LibKGE mediante `cp4kge.load`, sin necesidad de instalar LibKGE.
- Descarga gestionada de modelos y datasets mediante la CLI de CP4KGE (`cp4kge list`, `cp4kge download`).
- No dispone de generación de texto, razonamiento en lenguaje natural, código, visión, tool calling ni capacidades multilingües.

## Casos de uso

- Predicción de enlaces con control de error en grafos biomédicos: usar los modelos UMLS (DistMult, ComplEx, RESCAL) para proponer relaciones entre conceptos médicos y aplicar KGCP para entregar conjuntos de candidatos con cobertura del 90 %, útil en curación de ontologías donde un falso positivo tiene coste alto.
- Completado de grafos de parentesco: los modelos Kinship permiten predecir relaciones familiares faltantes en grafos pequeños; la cobertura condicional por relación de CondKGCP es adecuada porque las relaciones de parentesco tienen distribuciones muy distintas entre sí.
- Razonamiento sobre conocimiento incierto extraído de texto: los modelos UKGE y PASSLEAF sobre CN15k (ConceptNet) asignan confianza a triples extraídos de fuentes no estructuradas, y UnKGCP convierte esa confianza en intervalos con garantía estadística para filtrar tripletas antes de integrarlas en una base de conocimiento.
- Verificación de hechos en pipelines de extracción de información: usar los modelos sobre NL27k (NELL) para puntuar candidatos generados por un extractor y descartar los que caen por debajo del límite inferior del intervalo de confianza.
- Análisis de redes de interacción proteína-proteína: los modelos sobre PPI5k (STRING) predicen la confianza de interacciones; los intervalos de UnKGCP permiten priorizar experimentos de validación en laboratorio según el grado de certeza.
- Evaluación reproducible de métodos conformes: los 105 checkpoints con 5 semillas permiten reproducir los experimentos de KGCP, CondKGCP y UnKGCP y comparar nuevos métodos de cuantificación de incertidumbre con líneas base fijas.
- Integración en investigación sobre LibKGE: los checkpoints incluyen configuración e identificadores, por lo que se pueden cargar con LibKGE o con `cp4kge.load` para análisis de embeddings, ablaciones o extracción de representaciones de entidades.

## Benchmarks y rendimiento

La model card no incluye una tabla de benchmarks completa, pero sí datos de verificación de los modelos convertidos de grafos inciertos. Los errores de test de los modelos convertidos están en `models/unkgcp/verify-<dataset>.md`: 17 de los 18 valores de la Tabla 2 del paper de UnKGCP coinciden con el redondeo publicado; la excepción es el MSE de UKGE en PPI5k, que es 0,004999 frente al 0,01 del paper. Los resultados de todos los modelos están documentados en https://cp4kge.readthedocs.io/en/latest/benchmarks.html. No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni benchmarks de lenguaje, por no ser modelos de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; los modelos de predicción de enlaces ocupan 32 MB en disco y los de grafos inciertos 884 MB, por lo que la inferencia cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; el entrenamiento se realizó con LibKGE parcheado para Apple Silicon, lo que indica que los modelos pequeños se entrenan y ejecutan en hardware de consumo.
- Cabe en GPU consumer: sí, con gran margen, dado el tamaño de los checkpoints.
- Opciones de despliegue: `cp4kge` (Python 3.10 o superior, PyTorch 2.0 o superior) para carga e inferencia; LibKGE para los modelos de predicción de enlaces. Los modelos de grafos inciertos solo puntúan en LibKGE (no hay código de entrenamiento para ellos en la librería).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Categoria | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CP4KGE-models | KGE para predicción de enlaces y grafos inciertos | No disponible (32 MB + 884 MB en disco) | No aplica | MIT (pesos); nombres sujetos a licencias de datasets | Hugging Face (105 checkpoints) |
| Checkpoints de LibKGE (FB15k-237, WN18RR, FB15k, WN18) | KGE para predicción de enlaces | No disponible | No aplica | Según LibKGE y los datasets | Servidor propio de los autores de LibKGE (24 modelos; CP4KGE los descarga de ahí) |
| Checkpoints originales de UKGE y PASSLEAF | KGE para grafos inciertos | No disponible | No aplica | Según los repositorios originales | Código original en TensorFlow 1 |
| Checkpoints originales de BEUrRE | KGE para grafos inciertos (cajas probabilísticas) | No disponible | No aplica | Según el repositorio original | Módulos PyTorch serializados |

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona en lenguaje natural y no tiene capacidades de código, visión ni tool calling.
- Los modelos de grafos inciertos son conversiones de checkpoints originales, no entrenamientos nuevos; su validez depende de la fidelidad de la conversión, documentada con sumas SHA-256 y verificación numérica.
- Los modelos de grafos inciertos solo pueden puntuar en LibKGE: no hay código de entrenamiento para ellos en la librería CP4KGE.
- Restricción de licencia: los pesos son MIT, pero los nombres de entidades y relaciones conservan los términos de sus datasets (CC BY-NC-ND 3.0 para Kinship, CC BY-SA 4.0 para ConceptNet/CN15k), lo que puede limitar el uso comercial de los ficheros que los contienen.
- Los modelos están ajustados a datasets concretos y pequeños (Nations, UMLS, Kinship) o de dominio específico (CN15k, NL27k, PPI5k); no se ha validado su generalización fuera de esos grafos.
- No hay información sobre sesgos, tasas de alucinación ni comportamiento multilingüe, al no tratarse de un modelo generativo.
- El repositorio no incluye los 24 checkpoints de FB15k-237, WN18RR, FB15k y WN18, que CP4KGE descarga del servidor de los autores de LibKGE.
- Los modelos de predicción de enlaces se ajustaron con el protocolo de LibKGE adaptado a grafos pequeños, por lo que los hiperparámetros no son directamente transferibles a grafos grandes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Yuqicheng/CP4KGE-models
- Código de CP4KGE: https://github.com/ZhuYuqicheng/CP4KGE
- Documentación de CP4KGE: https://cp4kge.readthedocs.io/en/latest/
- Resultados de todos los modelos: https://cp4kge.readthedocs.io/en/latest/benchmarks.html
- Términos y fuentes de datasets y modelos: https://cp4kge.readthedocs.io/en/latest/guide/datasets-and-models.html#sources-and-terms
- Paper KGCP (NAACL 2025): https://aclanthology.org/2025.naacl-long.32/
- Paper CondKGCP (Findings of ACL 2025): https://aclanthology.org/2025.findings-acl.215/
- Paper UnKGCP (EMNLP 2025): https://aclanthology.org/2025.emnlp-main.441/
- LibKGE: https://github.com/uma-pi1/kge
