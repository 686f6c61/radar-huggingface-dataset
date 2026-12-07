# Omundu/colministral3-3b-v1

## Resumen

ColMinistral3 3B v1 es un modelo de recuperación visual de documentos (visual document retrieval) desarrollado por Omundu en colaboración con Antemeta y Hewlett Packard Enterprise. Se basa en Ministral-3-3B-Instruct-2512 de Mistral AI y adopta la arquitectura ColPali de interacción tardía (late interaction), lo que permite indexar páginas de documentos directamente como imágenes, sin necesidad de extracción de texto, análisis de maquetación ni generación de descripciones.

El modelo transforma cada página en aproximadamente 1.156 vectores de 320 dimensiones (hasta un máximo de 1.572), mientras que una consulta de texto se convierte en un vector por token. La relevancia se calcula mediante MaxSim sobre los vectores, lo que permite buscar directamente en gráficos, tablas, escaneos y diapositivas. Está disponible en la librería ColPali y soporta seis idiomas: inglés, francés, alemán, español, italiano y portugués.

Con 3,85 mil millones de parámetros (3,4 B de modelo de lenguaje más 0,4 B de codificador visual), el modelo obtiene la puntuación más alta de la familia ColMinistral3 en ViDoRe v2 (64,40 nDCG@5) y ofrece un coste de codificación de páginas notablemente inferior al de su hermano de 8B, manteniendo el mismo tamaño de índice. Es relevante para pipelines de búsqueda documental multimodal donde el coste por página indexada y la cobertura multilingüe son factores críticos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ColPali (late interaction) sobre transformer Ministral-3-3B-Instruct-2512 con adaptadores DoRA y torre visual reentrenada |
| Parámetros totales | 3,85 B (3,4 B modelo de lenguaje + 0,4 B codificador visual) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en bf16 según el protocolo de evaluación) |
| Idiomas soportados | en, fr, de, es, it, pt |
| Licencia | no disponible |
| Formato de pesos | safetensors (repositorio de 9,6 GB; incluye adaptador, modelo base en `base/`, procesador y código de carga y puntuación) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma ColPali: un codificador visual procesa la imagen de la página y genera un conjunto de embeddings multi-vector (aproximadamente 1.156 vectores de 320 dimensiones por página, con un máximo de 1.572), mientras que el modelo de lenguaje codifica la consulta como un vector por token. La puntuación de relevancia se obtiene mediante interacción tardía con MaxSim, lo que evita por completo las etapas de OCR, análisis de maquetación y captioning.

Sobre el modelo base Ministral-3-3B-Instruct-2512 se aplicaron adaptadores DoRA sobre el modelo de lenguaje y se reentrenó la torre visual. El repositorio es autocontenido: incluye el adaptador, el modelo base, el procesador, el código de carga y puntuación y los resultados de evaluación por tarea. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO. La evaluación se realizó con MTEB 2.3.2, benchmarks completos, GPU NVIDIA H100 y precisión bf16.

## Capacidades

- Recuperación visual de documentos: indexa páginas como imágenes y las clasifica frente a consultas de texto mediante late interaction (MaxSim).
- Búsqueda directa en gráficos, tablas, escaneos, diapositivas y documentos maquetados sin extracción de texto ni parsing de layout.
- Representación multi-vector compacta: 320 dimensiones por vector, aproximadamente 0,74 MB por página en bf16.
- Capacidades multilingües en inglés, francés, alemán, español, italiano y portugués, tanto en documentos como en consultas.
- Generalización a idiomas y escrituras no vistas en entrenamiento (árabe, hindi, japonés, chino, ruso) y a tipos de documento no vistos (periódicos históricos, recetas médicas, mapas, formularios).
- No se documentan en la información disponible capacidades de generación de texto, tool calling, agentes ni modo de razonamiento; el modelo está especializado en recuperación.

## Casos de uso

- Búsqueda documental empresarial multilingüe: indexar informes ESG, memorias financieras y documentación interna en seis idiomas europeos y recuperar páginas relevantes directamente desde su imagen, sin pipeline de OCR.
- Gestión documental en atención al cliente: localizar páginas concretas de manuales, pólizas o contratos escaneados a partir de consultas en lenguaje natural, aprovechando la puntuación de 90,70 en ViDoRe v1.
- Digitalización de archivos históricos: búsqueda sobre periódicos y escaneos históricos en alemán, español, francés e italiano, con resultados de control de 58,91, 76,29, 49,12 y 71,11 respectivamente.
- Procesamiento de documentación médica: recuperación en recetas y formularios médicos (100,00 y 57,7 en las tareas de control), útil en sistemas de gestión clínica que manejan documentos escaneados.
- Búsqueda en documentación técnica y científica: recuperación sobre artículos (ArxivQA 89,18), documentación industrial (51,49) y literatura farmacéutica (62,19) sin necesidad de convertir PDFs a texto.
- Indexación de repositorios y documentación de desarrolladores: búsqueda sobre READMEs de GitHub en 17 idiomas (84,66), útil para asistentes de documentación técnica.
- Análisis de informes financieros y económicos: recuperación de páginas en informes trimestrales y estudios económicos (EconomicsReports 57,30, FinanceEn 60,90, FinanceFr 45,42) para equipos de análisis.
- Sistemas RAG multimodales: uso como recuperador de primera etapa que alimenta un generador, con un coste de almacenamiento de aproximadamente 0,74 MB por página en bf16.

## Benchmarks y rendimiento

Protocolo: MTEB 2.3.2, benchmarks completos, NVIDIA H100, bf16. Puntuación nDCG@5 × 100, promediada sobre los subconjuntos de idioma de cada tarea y luego sobre las tareas de cada benchmark.

| Benchmark (nDCG@5) | ColMinistral3 3B v1 | ColMinistral3 8B v1 |
|---|---:|---:|
| ViDoRe v1 (10 tareas) | 90,70 | 91,40 |
| ViDoRe v2 (4 tareas, 4 idiomas) | 64,40 | 63,06 |
| ViDoRe v3 (8 tareas, 6 idiomas) | 57,38 | 59,41 |
| Control A: idiomas/escrituras ausentes del entrenamiento (9 tareas) | 72,49 | 73,32 |
| Control B: tipos de documento ausentes del entrenamiento (10 tareas) | 63,53 | 62,17 |

Resultados por idioma en ViDoRe v3:

| Idioma | Inglés | Francés | Alemán | Español | Italiano | Portugués |
|---|---:|---:|---:|---:|---:|---:|
| ColMinistral3 3B v1 | 58,34 | 57,19 | 56,63 | 57,29 | 57,42 | 57,42 |
| ColMinistral3 8B v1 | 60,25 | 59,80 | 59,05 | 59,58 | 59,16 | 58,64 |

Resultados por idioma en ViDoRe v2 (tareas multilingües; ESG Reports HL es solo en inglés y no se incluye):

| Idioma | Inglés | Francés | Alemán | Español |
|---|---:|---:|---:|---:|
| ColMinistral3 3B v1 | 61,39 | 59,18 | 60,05 | 59,94 |
| ColMinistral3 8B v1 | 62,39 | 59,08 | 60,51 | 59,57 |

Resultados por tarea en ViDoRe v1:

| Tarea | ColMinistral3 3B v1 | ColMinistral3 8B v1 |
|---|---:|---:|
| ArxivQA | 89,18 | 90,64 |
| DocVQA | 65,47 | 66,46 |
| InfoVQA | 89,69 | 90,32 |
| ShiftProject | 90,80 | 91,00 |
| SyntheticDocQA AI | 99,63 | 99,63 |
| SyntheticDocQA Energy | 96,15 | 97,13 |
| SyntheticDocQA Government | 97,89 | 98,26 |
| SyntheticDocQA Healthcare | 99,26 | 100,00 |
| TabFQuAD (fr) | 97,21 | 97,66 |
| TAT-DQA | 81,69 | 82,95 |

Resultados por tarea en ViDoRe v2:

| Tarea | ColMinistral3 3B v1 | ColMinistral3 8B v1 |
|---|---:|---:|
| BioMedicalLectures | 64,16 | 63,79 |
| ESGReportsHL | 77,19 | 71,07 |
| ESGReports | 58,96 | 56,52 |
| EconomicsReports | 57,30 | 60,84 |

Resultados por tarea en ViDoRe v3:

| Tarea | ColMinistral3 3B v1 | ColMinistral3 8B v1 |
|---|---:|---:|
| ComputerScience | 72,16 | 75,39 |
| Energy | 63,44 | 65,73 |
| FinanceEn | 60,90 | 61,01 |
| FinanceFr | 45,42 | 46,23 |
| Hr | 59,30 | 62,38 |
| Industrial | 51,49 | 54,49 |
| Pharmaceuticals | 62,19 | 63,89 |
| Physics | 44,15 | 46,17 |

Resultados de control A (idiomas/escrituras ausentes del entrenamiento):

| Tarea | ColMinistral3 3B v1 | ColMinistral3 8B v1 |
|---|---:|---:|
| Arabic charts | 56,24 | 52,52 |
| Arabic infographics | 76,98 | 86,68 |
| Hindi government documents | 21,61 | 23,31 |
| Japanese documents | 73,93 | 74,61 |
| Japanese car catalogue | 75,92 | 72,25 |
| Japanese menus | 79,34 | 79,06 |
| Chinese urban planning | 96,76 | 98,70 |
| Russian product catalogue | 86,93 | 87,29 |
| GitHub READMEs (17 idiomas) | 84,66 | 85,45 |

Resultados de control B (tipos de documento ausentes del entrenamiento):

| Tarea | ColMinistral3 3B v1 | ColMinistral3 8B v1 |
|---|---:|---:|
| Historical newspapers (de) | 58,91 | 59,46 |
| Historical newspapers (es) | 76,29 | 73,48 |
| Historical newspapers (fr) | 49,12 | 45,83 |
| Historical scans (it) | 71,11 | 72,66 |
| Historical legal documents (nl) | 57,06 | 57,66 |
| Medical prescriptions | 100,00 | 99,63 |
| Medical forms | 57,7 | no disponible (dato truncado en la información disponible) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. Con 3,85 B parámetros, en bf16 los pesos ocupan aproximadamente 7,7 GB; en cuantizaciones de 8 bits o 4 bits el requisito se reduciría, pero no se documentan tipos de cuantización soportados.
- GPU recomendadas: la evaluación oficial se realizó en NVIDIA H100 en bf16. No se especifican otras GPU recomendadas.
- GPU de consumo: no confirmado en la información disponible; por tamaño de pesos en bf16 (unos 7,7 GB) podría caber en GPU de consumo con 12 GB o más de VRAM, pero no hay validación publicada.
- Opciones de despliegue: la librería indicada es ColPali; el repositorio incluye código de carga y puntuación. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El coste de codificación de páginas es inferior al del modelo de 8B (2,3 veces menos parámetros), pero no se publican cifras de latencia.
- Almacenamiento del índice: aproximadamente 0,74 MB por página en bf16, con el mismo tamaño de índice que el modelo de 8B.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | ViDoRe v1 | ViDoRe v2 | ViDoRe v3 | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---:|---|---|
| ColMinistral3 3B v1 | 3,85 B | no disponible | 90,70 | 64,40 | 57,38 | no disponible | Hugging Face (ColPali) |
| ColMinistral3 8B v1 | 8,9 B | no disponible | 91,40 | 63,06 | 59,41 | no disponible | Hugging Face |
| Otros modelos ColPali/ColQwen | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | MTEB leaderboard |

La model card remite al leaderboard de MTEB (ViDoRe v1, v2 y v3) para comparar con otros modelos; no se proporcionan en la información disponible resultados de terceros alternativos.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es imprescindible verificar la licencia antes de desplegar en producción.
- Modelo especializado exclusivamente en recuperación visual de documentos; no genera texto ni soporta tool calling, agentes o razonamiento multi-paso.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de falsos positivos en el ranking de páginas; la puntuación nDCG@5 no garantiza precisión perfecta.
- Rendimiento desigual por tarea: Physics (44,15), FinanceFr (45,42) e Industrial (51,49) en ViDoRe v3 son notablemente inferiores a las tareas mejor puntuadas.
- Idiomas no soportados oficialmente: aunque generaliza a árabe, hindi, japonés, chino y ruso, el rendimiento cae drásticamente en algunos casos (hindi: 21,61), por lo que no debe usarse como solución multilingüe universal.
- Las puntuaciones obtenidas en otro entorno de evaluación pueden diferir hasta aproximadamente un punto por benchmark.
- El repositorio ocupa 9,6 GB e incluye el modelo base; el despliegue requiere gestionar el adaptador y el modelo base conjuntamente.
- No se documentan la longitud de contexto, los tipos de cuantización ni los requisitos exactos de hardware, lo que dificulta la planificación de capacidad.
- El modelo tiene solo 7 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Omundu/colministral3-3b-v1
- Modelo hermano ColMinistral3 8B v1: https://huggingface.co/Omundu/colministral3-8b-v1
- Modelo base Ministral-3-3B-Instruct-2512: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512
- Leaderboard MTEB (ViDoRe v1, v2 y v3): https://huggingface.co/spaces/mteb/leaderboard
