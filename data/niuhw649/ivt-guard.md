# niuhw649/IVT-Guard

## Resumen

IVT-Guard es un modelo de deteccion de contenido generado por IA que cubre tres modalidades (imagen, video y texto) en un unico sistema. Lo desarrolla el autor niuhw649 y se publica en Hugging Face bajo licencia Apache 2.0, junto con el articulo arXiv 2609.33585, el repositorio de codigo nhw649/IVT-Guard y el dataset IVT-Set.

El modelo no se limita a emitir una etiqueta binaria: produce un analisis estructurado con categorias de caracteristicas forenses, una explicacion de como esas evidencias sustentan el juicio y, por ultimo, un veredicto `real` o `fake` mediante etiquetas XML delimitadas. Esa trazabilidad explicativa es el principal diferencial frente a clasificadores binarios convencionales.

La distribucion se organiza como una familia de seis checkpoints: tres backbones multimodales de ~8-9B (Qwen3-VL-8B-Instruct, InternVL3.5-8B y GLM-4.6V-Flash de 9B), cada uno en dos variantes de entrenamiento (A2E-SFT y EVC-GRPO). El repositorio ocupa 116,6 GB e incluye pesos fusionados en safetensors, codificadores AAP compartidos y modulos de fusion CLIP/PE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (backbone VLM) con codificadores visuales CLIP ViT-L/14 y PE-Core-L14 a 336 px y modulos de fusion (`clip_fusion.pt`, `pe_fusion.pt`) |
| Parametros totales | ~8B en Qwen3-VL-8B e InternVL3.5-8B; ~9B en GLM-4.6V-Flash; el total exacto por checkpoint no esta disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos publicados se cargan en bfloat16 en los ejemplos de la model card) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (backbone fusionado en `huggingface/`) mas ficheros `.pt` para los modulos de fusion |

## Arquitectura y entrenamiento

IVT-Guard se construye sobre backbones vision-language de tercera generacion con parametros del orden de 8-9B. Para las modalidades visuales incorpora dos codificadores adicionales, CLIP ViT-L/14 y PE-Core-L14, ambos a resolucion 336 px, cuyas representaciones se combinan mediante modulos de fusion especificos (`clip_fusion.pt` y `pe_fusion.pt`). Los codificadores AAP compartidos viven en la carpeta `aap/` del repositorio y son necesarios para reproducir la evaluacion completa de imagen y video descrita en el paper.

El entrenamiento se articula en tres fases segun la model card: preentrenamiento Artifact-Aware Pre-training (AAP), ajuste supervisado Artifact-to-Evidence Supervised Fine-Tuning (A2E-SFT) y refuerzo Evidence-Verdict Consistency GRPO (EVC-GRPO). La ultima fase emplea GRPO, un algoritmo de optimizacion de politica con recompensas verificables, orientado aqui a la consistencia entre la evidencia explicada y el veredicto emitido. No se especifican en la informacion disponible el numero de tokens de entrenamiento ni la composicion detallada del dataset IVT-Set. Todos los backbones reciben el mismo esquema de prompts por defecto, lo que sugiere un formato de salida unificado entre las tres familias.

## Capacidades

- Deteccion de imagenes generadas por IA con justificacion forense estructurada.
- Deteccion de videos generados por IA, tanto sobre el video completo como sobre secuencias de frames con marca de tiempo.
- Deteccion de pasajes de texto generados por IA.
- Salida estructurada en cuatro bloques: analisis con etiquetas think, categorias de caracteristicas clave en etiquetas key_features, explicacion en etiquetas explanation y veredicto `real`/`fake` en etiquetas answer.
- Razonamiento explicito previo al veredicto (modo de razonamiento con etiquetas think).
- Consistencia evidencia-veredicto reforzada mediante GRPO.
- Procesamiento multimodal unificado (vision, video y texto) con un unico modelo y prompt por modalidad.
- Compatible con el stack de Transformers (`Qwen3VLForConditionalGeneration`) y con despliegue mediante vLLM.
- En la informacion disponible no se documenta soporte de tool calling ni de vision por audio.

## Casos de uso

- Moderacion de contenido en plataformas: clasificar imagenes y videos subidos por usuarios y adjuntar la explicacion forense como evidencia auditable para revision humana cuando el veredicto sea `fake`.
- Verificacion periodistica: analizar material audiovisual recibido de fuentes externas y obtener no solo el veredicto sino las categorias de artefactos que lo sustentan, lo que permite contrastar con el criterio de un fact-checker.
- Deteccion de fraude en onboarding financiero: comprobar si la documentacion fotografica o los videos de verificacion de identidad han sido sintetizados, usando la modalidad de imagen y la de secuencia de frames.
- Lucha contra estafas con clonacion de voz/video: procesar secuencias de frames de videollamadas sospechosas y devolver artefactos concretos (parpadeo, coherencia temporal, texturas) como parte del informe.
- Filtrado de texto generado en foros y reseñas: aplicar el prompt de texto sobre pasajes largos para separar contenido humano de contenido sintetico antes de su publicacion o indexacion.
- Auditoria de datasets academicos: usar el pipeline completo (encoders AAP y modulos de fusion) para marcar muestras generadas por IA en corpus de investigacion y reducir contaminacion en conjuntos de entrenamiento.
- Cadena de custodia forense: ejecutar el modelo en modo local con vLLM o Transformers para mantener los materiales bajo control del peritaje y registrar las salidas estructuradas como parte del expediente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 16-18 GB en bfloat16 para un backbone de 8B (pesos mas activaciones y KV cache), coherente con los ejemplos `dtype=torch.bfloat16` de la model card. No se detallan cifras oficiales de memoria por checkpoint.
- El pipeline completo de evaluacion (backbone fusionado mas codificadores CLIP ViT-L/14 y PE-Core-L14 y modulos de fusion) requiere memoria adicional por encima del backbone aislado.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A6000 para el pipeline completo; para el backbone aislado en bfloat16 son suficientes GPUs de 24 GB como la RTX 4090 o la L4 en configuraciones de un solo proceso.
- Cabe en GPU de consumo (RTX 4090, 24 GB) para un unico checkpoint cargado en bfloat16; no se documentan recetas de cuantizacion para GPUs de 12-16 GB.
- Opciones de despliegue: Transformers (`Qwen3VLForConditionalGeneration` con `device_map="auto"`) y vLLM, segun la model card. No se documenta soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La model card usa la decodificacion con razonamiento en etiquetas think, lo que incrementa el numero de tokens de salida y el coste de inferencia respecto a un clasificador directo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IVT-Guard (Qwen3-VL-8B, EVC-GRPO) | ~8B | no disponible | imagen, video, texto | Apache 2.0 | Hugging Face, codigo en GitHub, paper arXiv |
| IVT-Guard (InternVL3.5-8B, EVC-GRPO) | ~8B | no disponible | imagen, video, texto | Apache 2.0 | Hugging Face |
| IVT-Guard (GLM-4.6V-Flash, EVC-GRPO) | ~9B | no disponible | imagen, video, texto | Apache 2.0 | Hugging Face |
| Clasificadores binarios de deteccion de contenido sintetico | no disponible | no disponible | normalmente una sola modalidad | no disponible | no disponible |

No se dispone en la informacion proporcionada de resultados comparativos frente a otros detectores de contenido generado por IA.

## Limitaciones y advertencias

- No hay resultados de benchmarks publicados en la informacion disponible, por lo que el rendimiento real frente a detectores especializados no puede verificarse a partir de estos datos.
- El modelo puede cometer errores tanto en falsos positivos (marcar contenido humano como sintetico) como en falsos negativos (pasar por humano contenido generado); no se documentan tasas de error.
- La salida incluye razonamiento en etiquetas think y explicaciones en lenguaje natural, que pueden contener justificaciones plausibles pero incorrectas; el veredicto debe tratarse como señal, no como prueba pericial definitiva.
- No se informa del soporte multilingue: el prompt por defecto esta en ingles y no hay datos de idiomas cubiertos en la model card.
- La licencia Apache 2.0 permite uso comercial, pero los backbones base (Qwen3-VL, InternVL3.5, GLM-4.6V-Flash) tienen sus propias condiciones que conviene revisar al redistribuir derivados.
- Para reproducir la evaluacion de imagen y video del paper es obligatorio usar el pipeline completo con los codificadores AAP y los ficheros `clip_fusion.pt` y `pe_fusion.pt`; cargar solo el backbone fusionado en Transformers no equivale a la evaluacion oficial.
- El repositorio tiene 116,6 GB y contiene seis checkpoints; el `snapshot_download` debe filtrarse por subcarpeta para no descargar el conjunto completo.
- Es un modelo de deteccion, no un generador: no debe esperarse que responda a tareas generales de vision-lenguaje fuera del dominio forense.
- El modelo se publica con 0 descargas y 1 like en el momento de la consulta, lo que indica ausencia de validacion comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/niuhw649/IVT-Guard
- Paper: https://arxiv.org/abs/2609.33585
- Repositorio de codigo: https://github.com/nhw649/IVT-Guard
- Dataset IVT-Set: https://huggingface.co/datasets/niuhw649/IVT-Set
- Documentacion de entrenamiento (EVC-GRPO): https://github.com/nhw649/IVT-Guard/blob/main/docs/training.md#3-evc-grpo
- Documentacion de evaluacion: https://github.com/nhw649/IVT-Guard/blob/main/docs/evaluation.md
- Documentacion de instalacion: https://github.com/nhw649/IVT-Guard/blob/main/docs/installation.md#rollout-and-evaluation
- Checkpoint Qwen3-VL-8B: https://huggingface.co/niuhw649/IVT-Guard/tree/main/qwen3_vl_8b
- Checkpoint InternVL3.5-8B: https://huggingface.co/niuhw649/IVT-Guard/tree/main/internvl3_5_8b
- Checkpoint GLM-4.6V-Flash 9B: https://huggingface.co/niuhw649/IVT-Guard/tree/main/glm4_6v_flash_9b
- Encoders AAP: https://huggingface.co/niuhw649/IVT-Guard/tree/main/aap
- Backbone Qwen3-VL-8B-Instruct: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Backbone InternVL3.5-8B: https://huggingface.co/OpenGVLab/InternVL3_5-8B
- Backbone GLM-4.6V-Flash: https://huggingface.co/zai-org/GLM-4.6V-Flash
