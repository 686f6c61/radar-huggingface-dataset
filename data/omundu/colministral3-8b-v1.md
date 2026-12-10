# Omundu/colministral3-8b-v1

## Resumen

ColMinistral3 8B v1 es un modelo de recuperación visual de documentos (visual document retrieval) desarrollado por Omundu con la colaboración de Antemeta y Hewlett Packard Enterprise. Se basa en Ministral-3-8B-Instruct-2512 (8.900 millones de parámetros: 8.500 millones del modelo de lenguaje más 400 millones del codificador visual) y emplea la arquitectura ColPali con interacción tardía (late interaction) y puntuación MaxSim. El modelo convierte una página de documento en aproximadamente 1.157 vectores de 320 dimensiones (hasta un máximo de 1.572), mientras que una consulta textual se transforma en un vector por token.

Su relevancia radica en que elimina la necesidad de extraer texto, analizar el layout o generar descripciones: las páginas se procesan directamente como imágenes, de modo que gráficos, tablas, escaneos y diapositivas se pueden buscar sin preprocesamiento. Esto simplifica enormemente las canalizaciones de búsqueda documental y mejora la robustez ante documentos visualmente complejos.

El modelo obtiene los mejores resultados de la familia ColMinistral3 en ViDoRe v1 (91,40) y ViDoRe v3 (59,41), y destaca en documentos en francés (TabFQuAD 97,66). Soporta seis idiomas (inglés, francés, alemán, español, italiano y portugués) y se distribuye con adaptadores DoRA sobre el modelo de lenguaje y una torre de visión reentrenada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ColPali con interacción tardía (MaxSim) sobre Ministral-3-8B-Instruct-2512 (transformer multimodal con adaptadores DoRA y torre de visión reentrenada) |
| Parámetros totales | 8.900 millones (8.500 M de lenguaje + 400 M de visión) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | bf16 (referencia en la model card); otras cuantizaciones no disponibles |
| Idiomas soportados | Inglés, francés, alemán, español, italiano, portugués |
| Licencia | No disponible |
| Formato de pesos | safetensors (con código de carga y puntuación incluido en el repositorio) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma ColPali: en lugar de generar un único vector por documento, produce una matriz de embeddings por página (aproximadamente 1.157 vectores de 320 dimensiones, con un máximo de 1.572) y una matriz de vectores por consulta (un vector por token). La relevancia se calcula mediante interacción tardía con MaxSim, lo que permite una recuperación precisa sin necesidad de extracción de texto ni análisis de layout. Sobre la base Ministral-3-8B-Instruct-2512 se aplicaron adaptadores DoRA en el modelo de lenguaje y se reentrenó la torre de visión.

No se detalla en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset. La model card indica que se utilizaron tareas del corpus JinaVDR para entrenamiento y selección de checkpoint, y que 19 tareas de ese mismo corpus (idiomas y tipos de documento ausentes del entrenamiento) se reservaron como control fuera de distribución. No se especifica si hubo RLHF o DPO. Como innovación destacable, el modelo evita por completo las etapas de extracción de texto, parsing de layout y captioning, y produce un índice compacto de aproximadamente 0,74 MB por página en bf16.

## Capacidades

- Recuperación visual de documentos: procesa páginas como imágenes y las indexa en vectores multi-vector de 320 dimensiones.
- Búsqueda directa sobre gráficos, tablas, escaneos, diapositivas e infografías sin OCR ni extracción de texto.
- Interacción tardía (MaxSim) para puntuar la relevancia entre consulta y página.
- Multilingüe en seis idiomas: inglés, francés, alemán, español, italiano y portugués.
- Generalización a idiomas y escrituras no vistos en entrenamiento (árabe, hindi, japonés, chino, ruso) y a tipos de documento no vistos (periódicos históricos, recetas médicas, mapas, formularios).
- Capacidad de manejar documentos con estructura visual compleja (tablas francesas, informes ESG, documentación técnica).
- No se documentan en la información disponible capacidades de generación de texto, tool calling, agentes ni modo thinking; el modelo está especializado en recuperación.

## Casos de uso

- Búsqueda documental empresarial: indexar informes anuales, memorandos y presentaciones como imágenes y recuperar páginas relevantes ante consultas en lenguaje natural, sin necesidad de OCR ni de mantener un pipeline de extracción de texto.
- Gestión documental multilingüe: una organización con documentación en inglés, francés, alemán, español, italiano y portugués puede usar un único índice y un único modelo para buscar en todos esos idiomas, con puntuaciones ViDoRe v3 entre 58,64 y 60,25.
- Recuperación sobre tablas financieras: los informes económicos y las tablas francesas (TabFQuAD 97,66) se pueden buscar directamente, lo que resulta útil en auditoría, análisis financiero y due diligence.
- Digitalización de archivos históricos: los controles muestran buen rendimiento en periódicos históricos en alemán (59,46), español (73,48) y francés (45,83), así como en escaneos históricos en italiano (72,66), lo que permite buscar en fondos digitalizados sin transcripción previa.
- Búsqueda en documentación técnica y científica: los resultados en ComputerScience (75,39), Physics (46,17) y Energy (65,73) de ViDoRe v3 lo hacen adecuado para repositorios de artículos, manuales de ingeniería y documentación técnica con figuras y ecuaciones.
- Atención al cliente sobre base documental visual: recuperar páginas concretas de manuales, fichas de producto o pólizas escaneadas para alimentar un sistema de respuestas, aprovechando que el índice ocupa aproximadamente 0,74 MB por página en bf16.
- Cumplimiento normativo y sector sanitario: los formularios y recetas médicas se pueden indexar y buscar directamente (recetas médicas 99,63 en el control), lo que facilita la localización de registros en procesos de auditoría.

## Benchmarks y rendimiento

Resultados medidos por el autor con MTEB 2.3.2, benchmarks completos, NVIDIA H100 y bf16. Puntuación: nDCG@5 × 100.

| Benchmark (nDCG@5) | ColMinistral3 8B v1 | ColMinistral3 3B v1 |
|---|---:|---:|
| ViDoRe v1 (10 tareas) | 91,40 | 90,70 |
| ViDoRe v2 (4 tareas, 4 idiomas) | 63,06 | 64,40 |
| ViDoRe v3 (8 tareas, 6 idiomas) | 59,41 | 57,38 |
| Control A: idiomas/escrituras ausentes del entrenamiento (9 tareas) | 73,32 | 72,49 |
| Control B: tipos de documento ausentes del entrenamiento (10 tareas) | 62,17 | 63,53 |

ViDoRe v3 por idioma:

| Idioma | Inglés | Francés | Alemán | Español | Italiano | Portugués |
|---|---:|---:|---:|---:|---:|---:|
| ColMinistral3 8B v1 | 60,25 | 59,80 | 59,05 | 59,58 | 59,16 | 58,64 |
| ColMinistral3 3B v1 | 58,34 | 57,19 | 56,63 | 57,29 | 57,42 | 57,42 |

ViDoRe v2 por idioma (tareas multilingües):

| Idioma | Inglés | Francés | Alemán | Español |
|---|---:|---:|---:|---:|
| ColMinistral3 8B v1 | 62,39 | 59,08 | 60,51 | 59,57 |
| ColMinistral3 3B v1 | 61,39 | 59,18 | 60,05 | 59,94 |

Resultados por tarea de ViDoRe v1 (selección): ArxivQA 90,64; DocVQA 66,46; InfoVQA 90,32; ShiftProject 91,00; SyntheticDocQA AI 99,63; SyntheticDocQA Energy 97,13; SyntheticDocQA Government 98,26; SyntheticDocQA Healthcare 100,00; TabFQuAD (fr) 97,66; TAT-DQA 82,95.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 20,0 GB e incluye adaptador, modelo base, procesador y código. En bf16, los 8.900 millones de parámetros requieren del orden de 17-18 GB solo para pesos; con overhead de activaciones y codificador visual conviene prever 20-24 GB. Las cuantizaciones alternativas no están documentadas.
- GPU recomendadas: NVIDIA H100 (entorno de evaluación del autor), A100 40/80 GB para despliegues de producción con mayor lote; una RTX 4090 (24 GB) puede alojar el modelo en bf16 con margen ajustado.
- Cabe en GPU de consumo: sí, en tarjetas con 24 GB o más (RTX 4090, RTX 3090) en bf16; en GPUs con menos VRAM sería necesaria cuantización, no documentada oficialmente.
- Opciones de despliegue: el repositorio es autocontenido e incluye código de carga y puntuación; la librería declarada es colpali. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y al ser un modelo de recuperación multi-vector no encaja directamente en los servidores de inferencia generativa habituales.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | ViDoRe v1 | ViDoRe v2 | ViDoRe v3 | Licencia |
|---|---|---:|---:|---:|---:|---|
| ColMinistral3 8B v1 | 8.900 M | No disponible | 91,40 | 63,06 | 59,41 | No disponible |
| ColMinistral3 3B v1 | 3.900 M | No disponible | 90,70 | 64,40 | 57,38 | No disponible |
| Otros modelos ColPali/ColQwen de la familia | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

El autor remite a la clasificación MTEB (ViDoRe v1, v2 y v3) para comparar con otros modelos. La información proporcionada no incluye resultados numéricos de alternativas externas a la familia ColMinistral3.

## Limitaciones y advertencias

- La licencia no está disponible en la información proporcionada; antes de un uso comercial es imprescindible verificar los términos del repositorio y los del modelo base Ministral-3-8B-Instruct-2512.
- El modelo está especializado exclusivamente en recuperación visual de documentos; no es un modelo generativo y no debe emplearse para tareas de texto, código o razonamiento general.
- El rendimiento cae en tipos de documento ausentes del entrenamiento: el control B promedia 62,17 frente a 91,40 de ViDoRe v1, con casos débiles como documentos legales históricos en neerlandés (57,66) y formularios médicos (42,36).
- El rendimiento en escrituras no vistas es desigual: hindi en documentos gubernamentales obtiene 23,31, muy por debajo del resto de controles del grupo A.
- El francés en ViDoRe v3 (FinanceFr 46,23) y las tareas de física (46,17) son los puntos más flojos dentro de los benchmarks principales.
- Los resultados fueron medidos en un único entorno (MTEB 2.3.2, H100, bf16); el autor advierte de que otro entorno de evaluación puede diferir hasta aproximadamente un punto por benchmark.
- El índice multi-vector ocupa aproximadamente 0,74 MB por página en bf16, lo que puede resultar costoso a gran escala en comparación con índices de vector único.
- No se documentan sesgos conocidos ni tasas de alucinación; al no ser un modelo generativo, el riesgo de alucinación se traslada al sistema que consuma los resultados de recuperación.
- El modelo tiene 47 descargas y 0 likes en el momento de la consulta, por lo que la validación por parte de la comunidad es todavía muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Omundu/colministral3-8b-v1
- Modelo hermano ColMinistral3 3B v1: https://huggingface.co/Omundu/colministral3-3b-v1
- Modelo base Ministral-3-8B-Instruct-2512: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512
- Clasificación MTEB (ViDoRe v1, v2 y v3): https://huggingface.co/spaces/mteb/leaderboard
