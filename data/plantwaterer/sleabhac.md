# plantwaterer/sleabhac

## Resumen

`sleabhac` es un modelo de decisión multimodal (texto e imagen) desarrollado por el usuario `plantwaterer`, obtenido mediante un ajuste fino completo de `Qwen/Qwen3.8-27B` (revisión `37561816e66b5b9153b1b64c10968c18c1e6f4a0`, licencia Apache-2.0). Su objetivo no es la generación autoregresiva de texto, sino resolver tareas de selección entre opciones (`choice`, `noul` y `score`) sobre hasta 255 alternativas por pregunta, tanto en modalidad de texto como de visión, sin decodificación de tokens.

El modelo cuenta con 27.356.728.560 parámetros y soporta una longitud de contexto de hasta 65.536 tokens y hasta 1.638.400 píxeles por imagen individual. Su arquitectura combina un backbone híbrido de Gated DeltaNet (48 capas causales) y atención completa (16 capas bidireccionales), con una torre de visión sin congelar, un módulo de fusión visual (*Vision Merger*) y una cabeza de lectura lineal calibrada de 255 vías en FP32 (`readout.safetensors`).

Es relevante porque propone un enfoque distinto al habitual en modelos de razonamiento: en lugar de generar cadenas de texto, realiza una pasada directa (con una segunda pasada de refinamiento activada por entropía en casos inciertos) y devuelve una respuesta calibrada. En visión, combina el modelo principal con OCR móvil PP-OCRv5 ejecutado en paralelo mediante ONNX Runtime GPU. El repositorio ocupa 54,8 GB y el despliegue recomendado es una GPU de 96 GB (unos 55,4 GB de VRAM en una NVIDIA RTX PRO 6000 Blackwell).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 27B con 48 capas causales Gated DeltaNet y 16 capas de atención completa bidireccional, más torre de visión ViT y Vision Merger |
| Parametros totales | 27.356.728.560 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 65.536 tokens (`max_len = 65,536`) |
| Tipos de cuantizacion | No disponible (los pesos publicados son safetensors y ONNX; no se documentan formatos cuantizados) |
| Idiomas soportados | No disponible (la model card incluye la etiqueta `multilingual`, sin listado de idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors y ONNX (OCR PP-OCRv5 incluido en `ocr_models_onnx/`), más `readout.safetensors` en FP32 |

| Parametro adicional | Valor |
|---|---|
| Pipeline en Hugging Face | `image-text-to-text` |
| Libreria | `transformers` |
| Modelo base | `Qwen/Qwen3.8-27B` (ajuste fino completo) |
| Tamano del repositorio | 54,8 GB |
| Descargas / likes | 126 descargas, 0 likes |
| Fecha de creacion / actualizacion | 11 de diciembre de 2026 / 22 de diciembre de 2026 |
| Resolucion maxima de imagen | 1.638.400 píxeles por imagen individual |
| Opciones por pregunta | De 2 a 255 |
| Tempertura de calibracion | T = 0,97 (registrada en `q38_config.json`) |

## Arquitectura y entrenamiento

El backbone es un modelo híbrido de 27B parámetros con 48 capas causales de Gated DeltaNet y 16 capas de atención completa bidireccional. Sobre él se aplica un bucle de refinamiento de dos pasadas con amortiguamiento: las capas [24, 44) se ejecutan por segunda vez y se mezclan con un factor escalar aprendido `loop_eta = 0,22474`, sin parámetros adicionales en el backbone. La salida se produce mediante una cabeza lineal de 255 vías en FP32 (`readout.safetensors`) sobre códigos de respuesta de un solo token tras `Answer: (`, con temperatura de calibración global `T = 0,97`.

Para peticiones de texto con múltiples preguntas (M >= 2) se utiliza una caché compartida de prefijo (`TwoPassLoopCache`, modo `ctx_first_shared`) que codifica el contexto compartido una sola vez en ambas pasadas del bucle y ramifica por pregunta; según la model card, no presenta diferencias de argmax frente a una pasada sin caché en cinco conjuntos de paridad multi-pregunta, con aceleraciones de hasta 8,02x en ContractNLI y 2,81x en SATA-Bench. En texto, las peticiones `choice` inciertas (hasta 4 preguntas y 8.192 tokens) activan una segunda pasada con opciones invertidas mediante una puerta de entropía (`gate_text_entropy = 0,25`), promediando logits centrados. En visión, el layout es de tipo sándwich: pregunta, bloque OCR con conciencia de columnas si hay texto, imágenes, pregunta y opciones, y finalmente `Answer: (`.

El ajuste fino es completo (LLM, ViT y Vision Merger sin congelar) sobre BF16 con FSDP2. No se fusionaron modelos competidores del Decision Index ni se usaron como profesores: los pesos publicados son la media uniforme en FP32 (`WiSE-FT lambda = 0,0`, seleccionada sobre 11 proxies ciegos reservados) de tres ejecuciones independientes con semillas 101, 202 y 303. Los hiperparámetros son idénticos en las tres: 3.200 pasos de optimizador por semilla, `grad_accum = 5`, `text_micro_bs = 8` (empaquetado), `vis_micro_bs = 5`, `vision_ratio = 0,14`, `listwise_weight = 0,35`, `brier_weight = 0,25`, `perm_kl_weight = 0,12`, `lr_llm = 3,0e-6`, `lr_vit = 1,5e-6`, `lr_merger = 1,0e-5`, `lr_head = 2,0e-4`, `label_smoothing = 0,02`, `max_tokens = 4.096` y `loop_passes = 2` sobre [24, 44). El corpus de texto (`data_v6`) contiene 1.114.802 filas de entrenamiento (1.088.139 únicas), 20.505 grupos de ranking listwise y 8.000 filas de calibración reservadas, con 1.086.763 ejemplos de tipo `choice`.

En visión, un modelo OCR móvil sin modificar (PP-OCRv5, exportaciones ONNX oficiales de PaddlePaddle, versión en inglés para reconocimiento) se ejecuta concurrentemente en la misma GPU mediante `onnxruntime-gpu` con `CUDAExecutionProvider` y `ORT_ALGO=HEURISTIC`, mientras el hilo principal decodifica y redimensiona las imágenes para la torre de visión. El tiempo de OCR está incluido en las mediciones de latencia de visión.

## Capacidades

- Clasificación y decisión multimodal: respuesta a preguntas de opción múltiple en texto y visión con los modos `choice`, `noul` y `score`, de 2 a 255 opciones por pregunta.
- Sin decodificación autoregresiva de tokens: una sola pasada directa (o segunda pasada activada por entropía en texto incierto), lo que reduce la latencia frente a modelos de razonamiento que generan cadenas de texto.
- Ranking listwise y puntuación calibrada: entrenado con pesos listwise y Brier, y con cabeza de lectura calibrada en FP32.
- Comprensión de documentos con texto: OCR móvil PP-OCRv5 ejecutado en paralelo con detección y reconocimiento, integrado en el layout de la petición.
- Procesamiento multi-pregunta con contexto compartido: caché de prefijo compartido para lotes de M >= 2 preguntas sobre un mismo contexto (hasta 8,02x de aceleración en ContractNLI).
- Refinamiento de dos pasadas con opciones invertidas en texto incierto (hasta 4 preguntas y 8.192 tokens).
- Soporte multilingüe declarado mediante etiqueta `multilingual`, sin listado de idiomas en la documentación.
- Tool calling, agentes, generación de código libre, matemáticas generativas, audio o modo de razonamiento explícito: no disponibles; el modelo está diseñado para decisión sobre opciones, no para generación abierta de texto.

## Casos de uso

- Evaluación automática de documentos contractuales: el modo multi-pregunta con caché de prefijo compartido permite formular decenas de preguntas de opción múltiple sobre un mismo contrato, codificando el contexto una sola vez y obteniendo hasta 8,02x de aceleración en ContractNLI. Es adecuado porque el modelo devuelve una opción calibrada sin generar texto libre.
- Procesamiento de formularios y documentos escaneados: la combinación de ViT a hasta 1,6 MP con PP-OCRv5 en paralelo permite extraer texto y responder preguntas de selección sobre facturas, albaranes o cuestionarios, con el tiempo de OCR incluido en la latencia medida.
- Enrutado y clasificación de tickets en atención al cliente: el modo `choice` con hasta 255 opciones permite mapear cada consulta a una categoría o departamento en una única pasada, sin coste de generación autoregresiva.
- Sistemas de recuperación y ranking: el modo `score` con cabeza calibrada (temperatura T = 0,97) sirve para puntuar candidatos en pipelines de búsqueda o RAG, donde se necesita una puntuación comparable entre opciones.
- Selección de herramientas y acciones en agentes: el modo `choice` sobre un conjunto acotado de herramientas o acciones permite decidir el siguiente paso sin invocar tool calling generativo; útil en entornos con acciones predefinidas y latencia estricta.
- Control de calidad visual en líneas de producción: con hasta 1,6 MP por imagen y OCR concurrente, el modelo puede decidir entre categorías de defecto o conformidad sobre imágenes de inspección, siempre que la tarea se formule como elección entre opciones.
- Evaluación comparativa de modelos de decisión: los runs públicos `runs/sleabhac-text-0.3/` y `runs/sleabhac-vision-0.3/` permiten reproducir resultados en el Decision Index (PRs #632 y #633) y comparar contra otros participantes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona aceleraciones relativas de la caché de prefijo (hasta 8,02x en ContractNLI y 2,81x en SATA-Bench), paridad de argmax en cinco conjuntos multi-pregunta y un consumo de unos 55,4 GB de VRAM en una NVIDIA RTX PRO 6000 Blackwell, pero no incluye tablas de puntuaciones (MMLU, HumanEval, GSM8K u otras) ni resultados numéricos del Decision Index.

## Requisitos de hardware

- VRAM estimada: unos 55,4 GB en inferencia sobre una NVIDIA RTX PRO 6000 Blackwell según la model card; el repositorio ocupa 54,8 GB con pesos safetensors más `readout.safetensors` en FP32.
- GPU recomendadas: una GPU de 96 GB (el autor indica que cabe cómodamente en una sola GPU de 96 GB); NVIDIA RTX PRO 6000 Blackwell es la referencia medida.
- GPU de consumo: no cabe en GPU de consumo de 24 GB (RTX 4090) en precisión completa; no se documentan cuantizaciones que reduzcan el requisito.
- Opciones de despliegue: `transformers` (biblioteca declarada) y `onnxruntime-gpu` con `CUDAExecutionProvider` para el componente OCR; el repositorio incluye código de servicio y entrenamiento en `plantwaterability/sleabhac`. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles como cifras absolutas; sí se documentan aceleraciones relativas por la caché de prefijo compartido (hasta 8,02x en ContractNLI y 2,81x en SATA-Bench) y que el tiempo de OCR está incluido en las mediciones de visión.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sleabhac` (plantwaterer) | 27,36 B | 65.536 tokens | Texto + visión, decisión sin decodificación | Apache-2.0 | Hugging Face (`plantwaterer/sleabhac`) |
| `Qwen/Qwen3.8-27B` (base) | 27 B (según nombre del modelo) | No disponible | Texto (el ajuste añade visión) | Apache-2.0 | Hugging Face |
| Alternativas de decisión multimodal del Decision Index | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base, del que `sleabhac` deriva por ajuste fino completo. No se dispone de datos de otros modelos de la misma categoría (decisión multimodal sin decodificación) en la información proporcionada.

## Limitaciones y advertencias

- Alcance restringido: el modelo solo admite tareas de decisión (`choice`, `noul`, `score`) con 2 a 255 opciones; no está diseñado para generación libre de texto, tool calling ni razonamiento multi-paso en lenguaje natural.
- Sin cuantizaciones documentadas: el requisito de aproximadamente 55,4 GB de VRAM limita el despliegue a GPU de gama alta (96 GB) y descarta GPUs de consumo.
- Límites de entrada declarados: `max_len = 65.536` tokens, `max_pixels = 1.638.400` por imagen individual y una sola pasada (o segunda pasada activada por entropía solo en texto `choice` incierto con hasta 4 preguntas y 8.192 tokens).
- Dependencia del OCR para visión: el reconocimiento usa la exportación oficial en inglés de PP-OCRv5 (`en_PP-OCRv5_mobile_rec_onnx`), por lo que el texto en otros idiomas puede degradarse pese a la etiqueta `multilingual`.
- Idiomas no documentados: la model card no lista los idiomas soportados, solo la etiqueta `multilingual`; no hay garantía de cobertura para castellano.
- Riesgo de alucinación en el sentido de selección incorrecta: al forzar una opción entre las ofrecidas, el modelo puede elegir una alternativa errónea cuando ninguna es correcta; el modo `noul` existe para esos casos, pero su fiabilidad no está cuantificada en la información disponible.
- Sesgos: no se documentan análisis de sesgos del ajuste fino; los sesgos heredados del modelo base `Qwen/Qwen3.8-27B` no se detallan.
- Licencia y datos: los pesos y el código del motor son Apache-2.0, pero la model card remite a la sección de linaje de entrenamiento para los términos de los conjuntos de datos de visión de origen y a una auditoría de descontaminación del 14 de diciembre; el corpus de texto publicado (`plantwaterer/sleabhac-data`) está bajo CC BY-SA 4.0, distinta de la licencia de los pesos.
- Trazabilidad: los resultados se asocian a revisiones concretas del repositorio; conviene fijar la revisión del modelo al desplegar para reproducir los runs publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/plantwaterer/sleabhac
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/tree/37561816e66b5b9153b1b64c10968c18c1e6f4a0
- Codigo de servicio y entrenamiento: https://github.com/plantwaterability/sleabhac
- Corpus de texto y auditoria: https://huggingface.co/datasets/plantwaterer/sleabhac-data
- Archivo de reproduccion cruzada: https://github.com/plantwaterability/decision-repro y https://huggingface.co/datasets/plantwaterer/decision-repro
- Decision Index: https://github.com/apolinario/decision-index
- PP-OCRv5 (PaddlePaddle): https://github.com/PaddlePaddle/PaddleOCR
- Exportaciones ONNX de OCR: `PaddlePaddle/PP-OCRv5_mobile_det_onnx` (revision `e6f4fa85f00e168c862bc462aebca69eef9b3d3d`) y `PaddlePaddle/en_PP-OCRv5_mobile_rec_onnx` (revision `3fafbc3b5dcf93dd72add9f48368be8a3a2cd33b`)
