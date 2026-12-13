# Omundu/colministral3-3b-v1

## Resumen

ColMinistral3 3B v1 es un modelo de recuperación visual de documentos (visual document retrieval) desarrollado por Omundu en colaboración con Antemeta y Hewlett Packard Enterprise. Se basa en Ministral-3-3B-Instruct-2512 de Mistral AI y lo adapta a la tarea de ColPali: en lugar de extraer texto, analizar el layout o generar descripciones, el modelo lee una página como imagen y la convierte directamente en representaciones vectoriales multi-vector que permiten búsquedas por similitud tardía (late interaction, MaxSim). Esto elimina por completo las etapas de OCR y parsing que dominan los pipelines RAG tradicionales sobre documentos.

El modelo cuenta con 3.850.073.408 parámetros reales según los pesos en safetensors (aproximadamente 3,4 B del modelo de lenguaje más 0,4 B del codificador visual). Genera alrededor de 1.156 vectores de 320 dimensiones por página (con un máximo de 1.572), lo que supone unos 0,74 MB por página en bf16. Soporta seis idiomas (inglés, francés, alemán, español, italiano y portugués) y está pensado para indexar y buscar directamente en gráficos, tablas, escaneos y diapositivas.

Su relevancia actual radica en que ofrece puntuaciones ViDoRe competitivas con un coste de codificación notablemente inferior al de su hermano mayor: ViDoRe v1 de 90,70, ViDoRe v2 de 64,40 (la mejor de la familia ColMinistral3) y ViDoRe v3 de 57,38 en nDCG@5, con 2,3 veces menos parámetros que la variante de 8B. El repositorio es autocontenido e incluye pesos, código del modelo y del procesador, y resultados de evaluación por tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (ColPali / late interaction) sobre Ministral-3-3B-Instruct-2512 con adaptadores DoRA y torre visual reentrenada |
| Parametros totales | 3.850.073.408 (3,4 B LM + 0,4 B vision encoder) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16) |
| Idiomas soportados | Ingles, frances, aleman, espanol, italiano, portugues |
| Licencia | No disponible |
| Formato de pesos | Safetensors (layout estandar de transformers, cargable con AutoModel) |

## Arquitectura y entrenamiento

El modelo sigue el paradigma ColPali de recuperación multi-vector con interacción tardía. La torre visual procesa la imagen de la página y produce un conjunto de embeddings (hasta 1.572 vectores de 320 dimensiones, típicamente unos 1.156), mientras que la consulta de texto se convierte en un vector por token. La relevancia se calcula mediante MaxSim entre los vectores de consulta y los de página, sin necesidad de extraer texto ni interpretar el layout. Sobre el modelo base Ministral-3-3B-Instruct-2512 se aplicaron adaptadores DoRA en el modelo de lenguaje y se reentrenó la torre visual.

Los detalles sobre el volumen de tokens de entrenamiento, la composición exacta del dataset y el uso de RLHF o DPO no están disponibles en la información proporcionada. La model card menciona que las puntuaciones de la tarjeta se midieron con los adaptadores sin fusionar (revisión 415daa86), mientras que esta revisión publica los adaptadores DoRA ya fusionados en los pesos con layout estándar de transformers. El protocolo de evaluación empleó MTEB 2.3.2 sobre NVIDIA H100 en bf16, con nDCG@5 × 100 promediado sobre los subconjuntos de idioma de cada tarea y luego sobre las tareas de cada benchmark.

## Capacidades

- Recuperación visual de documentos: indexa páginas como imágenes y las clasifica frente a consultas de texto mediante late interaction, sin OCR ni parsing de layout.
- Búsqueda directa sobre gráficos, tablas, escaneos, diapositivas y documentos con maquetación compleja.
- Representación multi-vector compacta: unos 1.156 vectores de 320 dimensiones por página (máximo 1.572), aproximadamente 0,74 MB por página en bf16.
- Capacidades multilingües en inglés, francés, alemán, español, italiano y portugués, tanto en documentos como en consultas.
- Generalización a idiomas y escrituras no vistas en entrenamiento (árabe, hindi, japonés, chino y ruso) y a tipos de documento no vistos (periódicos históricos, recetas médicas, mapas, capturas de tuits).
- Integración con sentence-transformers y con la librería transformers mediante trust_remote_code=True.
- Evaluación estandarizada en MTEB (ViDoRe v1, v2 y v3).
- No se documentan en la información disponible capacidades de generación de texto, tool calling, razonamiento multi-paso ni modo thinking; el modelo está especializado en extracción de características y recuperación.

## Casos de uso

- Búsqueda documental empresarial sobre archivos escaneados: el modelo indexa facturas, contratos y formularios como imágenes y permite consultas en lenguaje natural sin pipeline de OCR, lo que reduce errores en documentos con tablas y sellos.
- Recuperación aumentada (RAG) sobre informes financieros: los informes trimestrales con gráficos y tablas se buscan directamente por página, y las consultas en español, francés o alemán recuperan las páginas relevantes gracias a la cobertura multilingüe.
- Atención al cliente con base de conocimiento visual: manuales de producto, guías y fichas técnicas se indexan como páginas y el sistema recupera la página exacta que responde a la consulta del usuario, incluidos diagramas y tablas de especificaciones.
- Archivística y patrimonio documental: periódicos históricos y escaneos antiguos pueden buscarse sin transcripción previa; los resultados del control B (63,53 en tipos de documento no vistos) respaldan este uso.
- Búsqueda en documentación científica y técnica: artículos con figuras, tablas y ecuaciones se recuperan por página; la tarea ComputerScience de ViDoRe v3 alcanza 72,16.
- Cumplimiento normativo y auditoría: localización rápida de cláusulas y anexos en contratos y pólizas escaneadas mediante consultas multilingües, con un índice compacto de 0,74 MB por página que abarata el almacenamiento a gran escala.
- Despliegue en entornos con presupuesto de cómputo limitado: con 3,9 B parámetros, la codificación de páginas es aproximadamente 2,3 veces más barata que con la variante de 8B, manteniendo el mismo tamaño de índice.

## Benchmarks y rendimiento

Resultados medidos por el autor con MTEB 2.3.2, benchmark completo, NVIDIA H100, bf16. Puntuación nDCG@5 × 100 (ViDoRe v3: nDCG@10 sobre las 8 tareas públicas).

| Benchmark (nDCG@5) | ColMinistral3 3B v1 | ColMinistral3 8B v1 |
|---|---:|---:|
| ViDoRe v1 (10 tareas) | 90,70 | 91,40 |
| ViDoRe v2 (4 tareas, 4 idiomas) | 64,40 | 63,06 |
| ViDoRe v3 (8 tareas, 6 idiomas) | 57,38 | 59,41 |
| Control A: idiomas/escrituras no vistos (9 tareas) | 72,49 | 73,32 |
| Control B: tipos de documento no vistos (10 tareas) | 63,53 | 62,17 |

Con los pesos fusionados, la ejecución oficial en MTEB 2.28.2 reporta ViDoRe v1 90,73, ViDoRe v2 64,16 y ViDoRe v3 59,91.

Rendimiento por idioma en ViDoRe v3 (8 tareas, 6 idiomas):

| Idioma | Ingles | Frances | Aleman | Espanol | Italiano | Portugues |
|---|---:|---:|---:|---:|---:|---:|
| ColMinistral3 3B v1 | 58,34 | 57,19 | 56,63 | 57,29 | 57,42 | 57,42 |
| ColMinistral3 8B v1 | 60,25 | 59,80 | 59,05 | 59,58 | 59,16 | 58,64 |

Rendimiento por idioma en ViDoRe v2 (3 tareas multilingües; ESG Reports HL es solo en inglés y no se incluye):

| Idioma | Ingles | Frances | Aleman | Espanol |
|---|---:|---:|---:|---:|
| ColMinistral3 3B v1 | 61,39 | 59,18 | 60,05 | 59,94 |
| ColMinistral3 8B v1 | 62,39 | 59,08 | 60,51 | 59,57 |

Resultados destacados por tarea en ViDoRe v1: TabFQuAD (tablas en francés) 97,21; SyntheticDocQA Healthcare 99,26; SyntheticDocQA AI 99,63; InfoVQA 89,69; ArxivQA 89,18. En ViDoRe v3, ComputerScience 72,16 y Energy 63,44; las tareas más débiles son Physics (44,15) y FinanceFr (45,42).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. Como referencia orientativa, un modelo de 3,85 B parámetros en bf16 requiere aproximadamente 7,7 GB solo para los pesos, a lo que hay que sumar la memoria de activaciones y del codificador visual durante la codificación de imágenes.
- GPU recomendadas: la evaluación oficial se realizó en NVIDIA H100 en bf16. Para producción a escala, GPU de centro de datos (H100, A100) son la opción natural.
- GPU de consumo: no se documenta compatibilidad con GPU de consumo en la información disponible; el tamaño del repositorio (18,2 GB) y el uso de bf16 condicionan el despliegue.
- Opciones de despliegue: transformers con trust_remote_code=True (AutoModel) y sentence-transformers. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, coherente con un modelo de extracción de características y no de generación.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ViDoRe v1 | ViDoRe v2 | ViDoRe v3 | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---:|---|---|
| ColMinistral3 3B v1 | 3,85 B | No disponible | 90,70 | 64,40 | 57,38 | No disponible | Hugging Face |
| ColMinistral3 8B v1 | 8,9 B | No disponible | 91,40 | 63,06 | 59,41 | No disponible | Hugging Face |
| Otros modelos ColPali/ColQwen de referencia | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible | MTEB leaderboard |

La comparación con modelos de la misma categoría (ColPali, ColQwen y variantes) debe hacerse contra el leaderboard de MTEB en las tareas ViDoRe v1, v2 y v3, ya que la información proporcionada no incluye sus cifras. El autor advierte que las puntuaciones obtenidas en otro entorno de evaluación pueden diferir hasta aproximadamente un punto por benchmark.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es imprescindible verificar los términos antes de cualquier despliegue en producción.
- Modelo especializado en recuperación y extracción de características: no genera texto ni soporta tool calling, agentes o razonamiento multi-paso.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de falsos positivos en la recuperación: la puntuación depende de la calidad del índice y del preprocesado de las imágenes.
- Rendimiento desigual por tarea: las tareas de física (44,15) y finanzas en francés (45,42) en ViDoRe v3 quedan muy por debajo de las de informática (72,16), lo que aconseja evaluar por dominio antes de desplegar.
- Idiomas no vistos en entrenamiento: el rendimiento cae de forma acusada en algunas escrituras, por ejemplo documentos gubernamentales en hindi (21,61), aunque se mantiene aceptable en chino, japonés y ruso.
- Longitud de contexto y límites de resolución de imagen no documentados.
- Las puntuaciones de la model card se midieron con los adaptadores sin fusionar; los pesos fusionados pueden diferir ligeramente (ViDoRe v2 pasa de 64,40 a 64,16 en la ejecución oficial).
- Diferencias de hasta aproximadamente un punto por benchmark según el entorno de evaluación.
- El repositorio ocupa 18,2 GB y requiere trust_remote_code=True, lo que implica ejecutar código del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Omundu/colministral3-3b-v1
- Modelo hermano ColMinistral3 8B v1: https://huggingface.co/Omundu/colministral3-8b-v1
- Modelo base Ministral-3-3B-Instruct-2512: https://huggingface.co/mistralai/Ministral-3-3B-Instruct-2512
- Leaderboard de MTEB (ViDoRe v1, v2 y v3): https://huggingface.co/spaces/mteb/leaderboard
