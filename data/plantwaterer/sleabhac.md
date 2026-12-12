# plantwaterer/sleabhac

## Resumen
`sleabhac` es un modelo de decisión multimodal (texto e imagen) desarrollado por el usuario `plantwaterer` como un ajuste fino completo del modelo base Qwen/Qwen3.8-27B. A diferencia de los modelos generativos tradicionales, no produce texto de forma autorregresiva: emite directamente una respuesta seleccionada entre un conjunto cerrado de hasta 255 opciones mediante una cabeza de lectura lineal de 255 vías en FP32. Está diseñado específicamente para tareas de tipo Decision Index: elección múltiple (`choice`), abstención (`noul`) y puntuación (`score`).

El modelo combina un backbone híbrido de 27B parámetros (48 capas causales Gated DeltaNet más 16 capas de atención completa bidireccional) con una torre de visión sin congelar y un merger de visión, todo afinado a la vez. Sobre las peticiones de imagen incorpora además un sistema OCR móvil PP-OCRv5 ejecutado concurrentemente en la misma GPU mediante ONNX Runtime. La relevancia actual reside en su enfoque de inferencia sin decodificación de tokens, con un bucle de refinamiento de dos pasadas en las capas [24, 44) y una caché de prefijo compartido que acelera consultas con contexto común.

La licencia es Apache-2.0 tanto para los pesos como para el código del motor, con la salvedad de que los conjuntos de datos de visión upstream tienen sus propios términos, detallados en la sección de linaje de entrenamiento de la model card.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 48 capas causales Gated DeltaNet + 16 capas de atención completa bidireccional, con torre de visión y merger |
| Parametros totales | 27.356.728.560 (27,36 B) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 65.536 tokens (`max_len`) |
| Tipos de cuantizacion | no disponible (pesos publicados en FP32/BF16; no se documentan variantes GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | multilingüe (etiqueta `multilingual`; lista concreta no disponible) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (modelos OCR empaquetados en `ocr_models_onnx/`) |

## Arquitectura y entrenamiento
El backbone es un transformer híbrido que alterna 48 capas causales de Gated DeltaNet con 16 capas de atención completa bidireccional, sobre el que se monta una torre de visión y un merger de visión, ambos descongelados durante el ajuste fino. La inferencia no decodifica tokens: tras el prefijo `Answer: (` se aplica una cabeza lineal de 255 vías calibrada en FP32 (`readout.safetensors`) sobre códigos de respuesta de un solo token, con temperatura de calibración global `T = 0.97` registrada en `q38_config.json`. Las capas [24, 44) ejecutan una segunda pasada mezclada con un factor escalar aprendido `loop_eta = 0.22474`, sin parámetros adicionales en el backbone. La caché `TwoPassLoopCache` (`ctx_first_shared`) codifica una vez el contexto compartido en peticiones multi-pregunta, con hasta 8,02x de aceleración en ContractNLI y 2,81x en SATA-Bench, y sin diferencias de argmax frente al forward sin caché en cinco suites de paridad. En texto, las peticiones inciertas de elección (hasta 4 preguntas, ≤ 8.192 tokens) activan una segunda pasada con opciones invertidas y promedio de logits centrados mediante `gate_text_entropy = 0.25`.

El entrenamiento consistió en un ajuste fino completo en BF16 con FSDP2 desde el checkpoint stock de Qwen/Qwen3.8-27B, con tres semillas independientes (101, 202, 303) y 3.200 pasos de optimizador por semilla. Los pesos publicados son la media uniforme en FP32 de las tres ejecuciones (WiSE-FT `lambda = 0.0`, seleccionada sobre 11 proxies ciegos). Los hiperparámetros incluyen `grad_accum = 5`, `text_micro_bs = 8`, `vis_micro_bs = 5`, `vision_ratio = 0.14`, `listwise_weight = 0.35`, `brier_weight = 0.25`, `perm_kl_weight = 0.12`, `lr_llm = 3.0e-6`, `lr_vit = 1.5e-6`, `lr_merger = 1.0e-5`, `lr_head = 2.0e-4`, `l2_anchor = 3.0e-4` y `label_smoothing = 0.02`. El corpus de texto (`data_v6`) contiene 1.114.802 filas de entrenamiento (1.088.139 únicas), 20.505 grupos de ranking listwise y 8.000 filas de calibración reservadas, e incluye 173.844 filas con objetivos suaves generadas por el profesor CoT `MiMo-V2.6-Pro-RL` y por autogeneración de Qwen3.8-27B, además de conjuntos públicos permisivos (ESCI, BANKING77, CLINC150+OOS, ContractNLI, HoVer, GSM8K, WinoGrande XL, WANLI, MNLI/SNLI, GoEmotions, CaseHOLD, MedQA, OASST2, BFCL, entre otros). No se fusionaron ni destilaron modelos competidores del Decision Index.

## Capacidades
- Decisión de elección múltiple sobre texto e imagen (`choice`), con entre 2 y 255 opciones por pregunta.
- Abstención explícita (`noul`) cuando ninguna opción es válida.
- Puntuación (`score`) de opciones o respuestas.
- Procesamiento de imagen nativa mediante torre de visión, con hasta 1.638.400 píxeles por imagen individual.
- OCR integrado en visión: PP-OCRv5 móvil (detección y reconocimiento en inglés) ejecutado concurrentemente en GPU vía ONNX Runtime.
- Razonamiento multi-pregunta sobre un contexto compartido, con caché de prefijo entre pasadas.
- Capacidades multilingües declaradas mediante etiqueta, sin listado explícito de idiomas.
- No soporta generación de texto libre ni decodificación autorregresiva; su salida es siempre una selección o puntuación entre opciones.
- No se documenta soporte de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso
- Clasificación de documentos legales: con contexto de hasta 65.536 tokens y la caché de prefijo compartido, se pueden lanzar múltiples preguntas de elección sobre un mismo contrato (por ejemplo, detección de cláusulas de no divulgación) en una sola pasada de contexto, con aceleraciones medidas de hasta 8,02x en ContractNLI.
- Enrutamiento de tickets de soporte: el modelo elige entre categorías predefinidas del conjunto BANKING77 o CLINC150, tarea para la que fue entrenado explícitamente, sin generar texto y con latencia reducida al evitar decodificación de tokens.
- Moderación y análisis de sentimiento: clasificación de emociones (GoEmotions) y detección de sarcasmo (iSarcasmEval) como tareas de elección entre etiquetas fijas.
- Verificación de hechos y atribución: tareas de tipo HoVer o ContractNLI donde el modelo debe decidir si una afirmación está respaldada por el contexto, con capacidad de abstenerse mediante `noul`.
- Respuesta a preguntas médicas de opción múltiple: uso sobre MedQA seleccionando entre las opciones de examen, aprovechando el ajuste específico sobre ese conjunto.
- Procesamiento de formularios y documentos escaneados: combinación de OCR PP-OCRv5 y torre de visión para leer texto de imágenes y decidir entre opciones (por ejemplo, validación de campos o clasificación de recibos).
- Evaluación de herramientas y funciones: selección de la función o API correcta en escenarios tipo BFCL, eligiendo entre las opciones disponibles en lugar de generar una llamada.
- Selección de productos en comercio electrónico: clasificación de relevancia o intención de compra sobre el conjunto ESCI, con hasta 255 candidatos por consulta.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona métricas internas de paridad (0 diferencias de argmax en cinco suites multi-pregunta) y aceleraciones de caché (8,02x en ContractNLI, 2,81x en SATA-Bench), pero no ofrece puntuaciones comparables de MMLU, HumanEval, GSM8K u otros benchmarks estándar.

## Requisitos de hardware
- VRAM estimada: aproximadamente 55,4 GB en una NVIDIA RTX PRO 6000 Blackwell durante la inferencia documentada; el modelo cabe holgadamente en una GPU de 96 GB.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (96 GB), A100 80 GB, H100 80 GB. Para el sistema OCR concurrente se requiere `onnxruntime-gpu` con `CUDAExecutionProvider`.
- No cabe en GPU de consumo convencional (RTX 4090 de 24 GB) en precisión completa; no se documentan cuantizaciones que lo permitan.
- Opciones de despliegue: `transformers` con el código de servicio del repositorio `plantwaterability/sleabhac`; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma agregada; la model card indica que el tiempo de OCR se incluye en cada medición de latencia de visión y que la caché de prefijo reduce el coste en peticiones multi-pregunta.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sleabhac | 27,36 B | 65.536 | Decisión multimodal (elección, abstención, puntuación) | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.8-27B (base) | ~27 B | no disponible | Generación de texto e imagen | Apache-2.0 | Hugging Face |
| PP-OCRv5 mobile (componente OCR) | no disponible | no aplica | OCR de texto en imagen | Apache-2.0 | Hugging Face / PaddleOCR |
| Modelos de clasificación tipo encoders (no especificados) | no disponible | no disponible | Clasificación de texto | no disponible | no disponible |

La comparación directa con alternativas de la misma categoría (modelos de decisión sin decodificación) no está disponible en la información proporcionada; el propio autor declara que no se usaron modelos competidores del Decision Index como profesores ni en ensamblados.

## Limitaciones y advertencias
- El modelo no genera texto libre: solo selecciona o puntúa entre opciones predefinidas, lo que lo inutiliza para tareas generativas.
- Riesgo de alucinación limitado al espacio de opciones, pero puede seleccionar una opción incorrecta con alta confianza; la calibración depende de la temperatura `T = 0.97` y de la cabeza de lectura.
- La abstención (`noul`) tiene una tasa positiva del 38,1% en el conjunto de entrenamiento, lo que puede sesgar la propensión a abstenerse.
- El OCR integrado solo cubre reconocimiento en inglés (`en_PP-OCRv5_mobile_rec_onnx`), lo que limita el procesamiento de documentos en otros idiomas.
- El límite de 1.638.400 píxeles por imagen y de 65.536 tokens de contexto restringe documentos muy extensos o imágenes de alta resolución.
- La licencia Apache-2.0 cubre pesos y código, pero los conjuntos de datos de visión upstream pueden tener términos adicionales; el autor remite a la sección de linaje para su revisión antes de uso comercial.
- El modelo se publicó en diciembre de 2026 con cero descargas y cero likes, por lo que no hay validación externa ni reportes de la comunidad.
- No se documentan sesgos específicos ni evaluaciones de robustez más allá de los proxies internos de selección.

## Enlaces
- Hugging Face: https://huggingface.co/plantwaterer/sleabhac
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/tree/37561816e66b5b9153b1b64c10968c18c1e6f4a0
- Repositorio de servicio y entrenamiento: https://github.com/plantwaterability/sleabhac
- Decision Index: https://github.com/apolinario/decision-index
- PP-OCRv5 detección (ONNX): https://huggingface.co/PaddlePaddle/PP-OCRv5_mobile_det_onnx
- PP-OCRv5 reconocimiento inglés (ONNX): https://huggingface.co/PaddlePaddle/en_PP-OCRv5_mobile_rec_onnx
- PaddleOCR: https://github.com/PaddlePaddle/PaddleOCR
