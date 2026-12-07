# Omundu/colministral3-8b-v1

## Resumen

ColMinistral3 8B v1 es un modelo de recuperación visual de documentos (visual document retrieval) desarrollado por Omundu en colaboración con Antemeta y Hewlett Packard Enterprise. Se trata de un modelo ColPali que procesa una página de documento directamente como imagen, sin necesidad de extracción de texto, análisis de maquetación ni generación de descripciones. Cada página se convierte en aproximadamente 1.157 vectores de 320 dimensiones (hasta un máximo de 1.572), y una consulta textual se transforma en un vector por token, permitiendo el ranking de páginas mediante interacción tardía (MaxSim).

El modelo se construye sobre Ministral-3-8B-Instruct-2512 (8.900 millones de parámetros: 8.500 millones del modelo de lenguaje y 400 millones del codificador visual), con adaptadores DoRA sobre el modelo de lenguaje y una torre de visión reentrenada. Su relevancia radica en que permite buscar directamente en gráficos, tablas, escaneos y diapositivas sin pasos intermedios de OCR o parsing, lo que simplifica enormemente las arquitecturas de recuperación documental.

Con puntuaciones ViDoRe v1 de 91,40, ViDoRe v2 de 63,06 y ViDoRe v3 de 59,41 (nDCG@5), el modelo se posiciona como la variante de mayor rendimiento de la familia ColMinistral3 en ViDoRe v1 y v3, con especial solidez en documentos en francés (TabFQuAD 97,66) y en idiomas no vistos durante el entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (ColPali: modelo de lenguaje Ministral-3-8B + torre de visión, con interacción tardía MaxSim) |
| Parámetros totales | 8,9 B (8,5 B modelo de lenguaje + 0,4 B codificador visual) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en bf16 según la model card) |
| Idiomas soportados | en, fr, de, es, it, pt |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptadores DoRA + modelo base en `base/`) |

## Arquitectura y entrenamiento

ColMinistral3 8B v1 sigue la arquitectura ColPali: un modelo de lenguaje Ministral-3-8B-Instruct-2512 (8.500 millones de parámetros) acoplado a una torre de visión de 400 millones de parámetros que ha sido reentrenada. Sobre el modelo de lenguaje se aplican adaptadores DoRA (Weight-Decomposed Low-Rank Adaptation). El modelo procesa páginas de documento como imágenes y produce múltiples vectores por página (aproximadamente 1.157 de 320 dimensiones, con un máximo de 1.572), mientras que la consulta textual genera un vector por token. La puntuación se realiza mediante interacción tardía con MaxSim, lo que permite un ranking fino sin necesidad de colapsar la representación de la página en un único vector.

El entrenamiento se realizó sobre la colección JinaVDR, con conjuntos de evaluación ViDoRe v1, v2 y v3. La model card menciona controles fuera de distribución con 19 tareas de JinaVDR que nunca se usaron para entrenamiento ni selección de checkpoint, incluyendo idiomas y sistemas de escritura ausentes en el entrenamiento (árabe, hindi, japonés, chino, ruso) y tipos de documento no vistos (periódicos históricos, recetas médicas, mapas, capturas de tuits). No se especifica el número de tokens de entrenamiento ni la composición exacta del dataset. Las evaluaciones se realizaron con MTEB 2.3.2 sobre NVIDIA H100 en bf16.

## Capacidades

- Recuperación visual de documentos: procesa páginas como imágenes y las convierte en representaciones multi-vector para búsqueda por similitud.
- Búsqueda directa en gráficos, tablas, escaneos, diapositivas y documentos maquetados sin OCR ni parsing de layout.
- Interacción tardía (MaxSim) para ranking fino de páginas frente a consultas textuales.
- Multilingüe: inglés, francés, alemán, español, italiano y portugués; con rendimiento evaluado en idiomas no vistos (árabe, hindi, japonés, chino, ruso) en tareas de control.
- Representación compacta: 320 dimensiones por vector, aproximadamente 0,74 MB por página en bf16.
- No se menciona soporte de tool calling, function calling, agentes ni modos de razonamiento explícito; el modelo está especializado en recuperación, no en generación.

## Casos de uso

- Búsqueda en archivos de documentos escaneados: el modelo indexa páginas como imágenes y permite consultas textuales sobre escaneos históricos, periódicos o formularios sin necesidad de OCR previo, gracias a su capacidad de procesar la página completa como imagen.
- Recuperación en informes financieros y ESG: con puntuaciones ViDoRe v2 de 71,07 en ESGReportsHL y 60,84 en EconomicsReports, es adecuado para localizar tablas y gráficos en informes corporativos multilingües.
- Atención al cliente sobre documentación técnica: permite construir un sistema de preguntas y respuestas que recupera la página relevante de manuales, guías o catálogos directamente desde su representación visual, sin depender de la calidad del texto extraído.
- Búsqueda en documentación científica y técnica: con 90,64 en ArxivQA y 90,32 en InfoVQA, puede indexar artículos con figuras, tablas y ecuaciones para recuperación semántica visual.
- Gestión documental en entornos sanitarios y farmacéuticos: con 99,63 en recetas médicas y 63,89 en Pharmaceuticals (ViDoRe v3), es útil para localizar formularios y prescripciones escaneadas.
- Recuperación multilingüe en empresas europeas: cubre inglés, francés, alemán, español, italiano y portugués con rendimiento homogéneo (ViDoRe v3 entre 58,64 y 60,25), adecuado para corpus documentales distribuidos en varios países.
- Indexación de repositorios y documentación de desarrollo: con 85,45 en GitHub READMEs en 17 idiomas, puede emplearse para buscar en documentación técnica heterogénea.

## Benchmarks y rendimiento

Resultados medidos por el autor con MTEB 2.3.2, benchmarks completos, NVIDIA H100, bf16. Puntuación: nDCG@5 × 100, promediada sobre los subconjuntos de idioma de cada tarea y luego sobre las tareas de cada benchmark.

| Benchmark (nDCG@5) | ColMinistral3 8B v1 | ColMinistral3 3B v1 |
|---|---:|---:|
| ViDoRe v1 (10 tareas) | 91,40 | 90,70 |
| ViDoRe v2 (4 tareas, 4 idiomas) | 63,06 | 64,40 |
| ViDoRe v3 (8 tareas, 6 idiomas) | 59,41 | 57,38 |
| Control A: idiomas/escrituras ausentes del entrenamiento (9 tareas) | 73,32 | 72,49 |
| Control B: tipos de documento ausentes del entrenamiento (10 tareas) | 62,17 | 63,53 |

Rendimiento por idioma en ViDoRe v3:

| Idioma | Inglés | Francés | Alemán | Español | Italiano | Portugués |
|---|---:|---:|---:|---:|---:|---:|
| ColMinistral3 8B v1 | 60,25 | 59,80 | 59,05 | 59,58 | 59,16 | 58,64 |
| ColMinistral3 3B v1 | 58,34 | 57,19 | 56,63 | 57,29 | 57,42 | 57,42 |

Rendimiento por idioma en ViDoRe v2 (tareas multilingües, sin ESG Reports HL que es solo en inglés):

| Idioma | Inglés | Francés | Alemán | Español |
|---|---:|---:|---:|---:|
| ColMinistral3 8B v1 | 62,39 | 59,08 | 60,51 | 59,57 |
| ColMinistral3 3B v1 | 61,39 | 59,18 | 60,05 | 59,94 |

Resultados por tarea en ViDoRe v1:

| Tarea | ColMinistral3 8B v1 | ColMinistral3 3B v1 |
|---|---:|---:|
| ArxivQA | 90,64 | 89,18 |
| DocVQA | 66,46 | 65,47 |
| InfoVQA | 90,32 | 89,69 |
| ShiftProject | 91,00 | 90,80 |
| SyntheticDocQA AI | 99,63 | 99,63 |
| SyntheticDocQA Energy | 97,13 | 96,15 |
| SyntheticDocQA Government | 98,26 | 97,89 |
| SyntheticDocQA Healthcare | 100,00 | 99,26 |
| TabFQuAD (fr) | 97,66 | 97,21 |
| TAT-DQA | 82,95 | 81,69 |

Resultados por tarea en ViDoRe v2:

| Tarea | ColMinistral3 8B v1 | ColMinistral3 3B v1 |
|---|---:|---:|
| BioMedicalLectures | 63,79 | 64,16 |
| ESGReportsHL | 71,07 | 77,19 |
| ESGReports | 56,52 | 58,96 |
| EconomicsReports | 60,84 | 57,30 |

Resultados por tarea en ViDoRe v3:

| Tarea | ColMinistral3 8B v1 | ColMinistral3 3B v1 |
|---|---:|---:|
| ComputerScience | 75,39 | 72,16 |
| Energy | 65,73 | 63,44 |
| FinanceEn | 61,01 | 60,90 |
| FinanceFr | 46,23 | 45,42 |
| Hr | 62,38 | 59,30 |
| Industrial | 54,49 | 51,49 |
| Pharmaceuticals | 63,89 | 62,19 |
| Physics | 46,17 | 44,15 |

Resultados de control A (idiomas/escrituras ausentes del entrenamiento):

| Tarea | ColMinistral3 8B v1 | ColMinistral3 3B v1 |
|---|---:|---:|
| Arabic charts | 52,52 | 56,24 |
| Arabic infographics | 86,68 | 76,98 |
| Hindi government documents | 23,31 | 21,61 |
| Japanese documents | 74,61 | 73,93 |
| Japanese car catalogue | 72,25 | 75,92 |
| Japanese menus | 79,06 | 79,34 |
| Chinese urban planning | 98,70 | 96,76 |
| Russian product catalogue | 87,29 | 86,93 |
| GitHub READMEs (17 idiomas) | 85,45 | 84,66 |

Resultados de control B (tipos de documento ausentes del entrenamiento):

| Tarea | ColMinistral3 8B v1 | ColMinistral3 3B v1 |
|---|---:|---:|
| Historical newspapers (de) | 59,46 | 58,91 |
| Historical newspapers (es) | 73,48 | 76,29 |
| Historical newspapers (fr) | 45,83 | 49,12 |
| Historical scans (it) | 72,66 | 71,11 |
| Historical legal documents (nl) | 57,66 | 57,06 |
| Medical prescriptions | 99,63 | 100,00 |
| Medical forms | 42,36 | 57,70 |

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 20,0 GB, lo que incluye adaptadores, modelo base, procesador y código. En bf16, el modelo de 8,9 B requiere aproximadamente 18 GB solo para pesos, más memoria para activaciones y el índice de vectores.
- GPU recomendadas: NVIDIA H100 (usada por el autor para las evaluaciones), A100 80 GB, o GPUs con al menos 24 GB para bf16 con cuantización parcial.
- Cabe en GPU de consumo: posible en RTX 4090 (24 GB) con cuantización o carga parcial; en bf16 completo es ajustado. No se especifican requisitos oficiales.
- Opciones de despliegue: la librería indicada es `colpali`; el repositorio incluye código de carga y scoring. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | ViDoRe v1 | ViDoRe v2 | ViDoRe v3 | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---:|---|---|
| ColMinistral3 8B v1 | 8,9 B | no disponible | 91,40 | 63,06 | 59,41 | no disponible | Hugging Face |
| ColMinistral3 3B v1 | 3,9 B | no disponible | 90,70 | 64,40 | 57,38 | no disponible | Hugging Face |
| Otros modelos ColPali/ColQwen | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | MTEB leaderboard |

La comparativa principal disponible es con el modelo hermano ColMinistral3 3B v1: el 8B obtiene mejores resultados en ViDoRe v1 (91,40 frente a 90,70), ViDoRe v3 (59,41 frente a 57,38) y en idiomas no vistos (control A: 73,32 frente a 72,49), mientras que el 3B supera en ViDoRe v2 (64,40 frente a 63,06) y en tipos de documento no vistos (control B: 63,53 frente a 62,17), con 2,3 veces menos parámetros y menor coste de codificación. Ambos producen el mismo número de vectores de 320 dimensiones por página, por lo que el índice tiene el mismo tamaño. Para comparar con otros modelos, la model card remite al MTEB leaderboard (ViDoRe v1, v2 y v3).

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es imprescindible verificar la licencia antes de usarlo en producción.
- Sesgos conocidos: no se documentan en la información proporcionada; al entrenarse sobre JinaVDR, puede heredar sesgos de esa colección.
- Riesgo de alucinación: el modelo es de recuperación, no de generación; el riesgo se traslada al sistema que consuma las páginas recuperadas.
- Limitaciones de idioma: aunque evaluado en idiomas no vistos, el rendimiento cae notablemente en algunos casos (hindi government documents 23,31; FinanceFr 46,23; Physics 46,17), lo que indica debilidad en ciertos dominios y escrituras.
- Limitaciones de contexto: la longitud de contexto no está especificada; el número máximo de vectores por página es 1.572, lo que acota la representación de páginas muy densas.
- Caveat de producción: las puntuaciones pueden variar hasta aproximadamente un punto por benchmark según el entorno de evaluación; el modelo requiere la librería `colpali` y no se documentan opciones de despliegue estándar como vLLM u Ollama.
- Repositorio de 20,0 GB: el despliegue requiere espacio en disco y memoria considerables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Omundu/colministral3-8b-v1
- Modelo hermano ColMinistral3 3B v1: https://huggingface.co/Omundu/colministral3-3b-v1
- Modelo base Ministral-3-8B-Instruct-2512: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512
- MTEB leaderboard (ViDoRe v1, v2, v3): https://huggingface.co/spaces/mteb/leaderboard
