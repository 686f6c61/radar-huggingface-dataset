# Tamarillo/ai-image-forensics-guard-base

## Resumen

Tamarillo/ai-image-forensics-guard-base es un clasificador de imágenes de 316,3 millones de parámetros derivado de google/siglip2-large-patch16-384, desarrollado por Tamarillo y orientado a la detección forense de imágenes generadas por IA y deepfakes. Devuelve una clasificación binaria entre imagen artificial y humana, con una probabilidad calibrada, y está pensado como capa de control en pipelines de moderación, verificación de contenido y seguridad de plataformas.

El modelo se entrena desde cero sobre datos con licencias permisivas (Apache-2.0, CC0-1.0 y CC-BY) y se publica bajo Apache-2.0, lo que lo hace apto para uso comercial sin las restricciones habituales de los detectores basados en CC-BY-NC u OpenRAIL-M. En evaluaciones externas fuera de distribución (OOD) declara una ROC-AUC media de 0,9193 y un EER medio de 0,16679 sobre cuatro conjuntos (OpenFake Core, OpenFake Reddit, Synthbuster y Social-Recompressed), y un ROC-AUC de 0,93461 en CommFor-Eval con más de 14 generadores en modo zero-shot.

Su relevancia actual radica en combinar una arquitectura de visión robusta (SigLIP2 a 384 px), pesos en safetensors y ONNX FP16 (607,9 MB), inferencia sin `trust_remote_code`, y una licencia comercial limpia, aspectos poco frecuentes en el nicho de detección de imágenes sintéticas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de visión SigLIP2 (base google/siglip2-large-patch16-384), clasificación de imagen |
| Parámetros totales | 316.285.954 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de clasificación de imagen; entrada de 384 px por parche de 16) |
| Tipos de cuantización | FP16 (ONNX de 607,9 MB); safetensors en precisión completa en el repo; no se detallan otras cuantizaciones |
| Idiomas soportados | no disponible (modelo visual, sin capacidades de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y ONNX (onnx/model_fp16.onnx) |

## Arquitectura y entrenamiento

El modelo parte de google/siglip2-large-patch16-384, un codificador de visión SigLIP2 con parches de 16 px y resolución de entrada de 384 px, al que se añade una cabeza de clasificación binaria (artificial frente a humano). El repositorio menciona la técnica "effort-svd" en sus etiquetas, pero no se detallan en la información disponible los hiperparámetros, el número de tokens de entrenamiento ni el procedimiento exacto de compresión o ajuste asociado a esa técnica.

El entrenamiento se declara "clean-room", sin usar OwensLab/CommunityForensics, datasets CC-BY-NC ni modelos OpenRAIL-M, y se apoya en conjuntos con licencias permisivas: finedet/openimages, Tamarillo/ai-image-forensics-bfree-2026, LukasT9/Flux-1-Schnell-Images-1k, poloclub/diffusiondb y JoyCN/ai-generated-ecommerce-images. No se especifica en la información disponible si hubo fases de RLHF o DPO (poco habituales en clasificación de imagen) ni la composición exacta del dataset en número de imágenes por generador. Existe una temperatura de calibración de validación documentada en `calibration.json` (T=0,8316) para el escalado de logits en la ruta ONNX.

## Capacidades

- Clasificación binaria de imágenes: artificial (generada por IA) frente a humana, con probabilidad asociada.
- Detección de imágenes generadas por modelos de difusión y de deepfakes, según las etiquetas del repositorio.
- Robustez declarada ante recomprimir para redes sociales (suite Social-Recompressed evaluada en OOD).
- Evaluación zero-shot frente a generadores no vistos (CommFor-Eval con más de 14 generadores).
- Ejecución en múltiples runtimes: pipeline de `transformers`, ONNX Runtime (con o sin PyTorch) y SDK `tamarillo-guardrails`.
- Demo en navegador mediante WASM (Space Tamarillo/ai-image-forensics-guard-demo), ejecutando una variante compacta en cliente.
- Calibración de temperatura opcional (T=0,8316) para ajustar las probabilidades de salida.
- No dispone de capacidades de generación de texto, razonamiento, código, tool calling, agentes ni multimodalidad de texto.

## Casos de uso

- Moderación de contenido en plataformas: integrar el clasificador como filtro previo en el pipeline de subida de imágenes para marcar contenido sintético antes de la revisión humana, aprovechando la salida probabilística y la calibración de temperatura para fijar umbrales por política.
- Verificación de imágenes en medios y fact-checking: puntuar fotografías recibidas de fuentes externas para priorizar las que requieren verificación manual, con la ventaja de que la licencia Apache-2.0 permite uso editorial y comercial sin restricciones de tipo NC.
- Detección de fraude en comercio electrónico: el dataset de entrenamiento incluye imágenes generadas para e-commerce (JoyCN/ai-generated-ecommerce-images), por lo que el modelo puede señalar fotos de producto sintéticas en listados sospechosos.
- Análisis forense de evidencia digital: como primera capa de triaje en flujos periciales, generando una puntuación de autenticidad documentada y reproducible junto con la versión del modelo y los parámetros de calibración.
- Protección de identidad y detección de deepfakes: comprobar avatares y retratos enviados en procesos de alta de usuarios o KYC para detectar imágenes faciales sintéticas antes de pasos posteriores.
- Integración en SDK y APIs de terceros: el paquete `tamarillo-guardrails` con ruta ONNX sin PyTorch facilita desplegar el detector en servicios Python ligeros, funciones serverless o contenedores de baja huella.
- Filtrado previo a datasets de entrenamiento: descartar imágenes generadas por IA al construir corpus de visión para evitar contaminación de datos.

## Benchmarks y rendimiento

Los resultados siguientes son los declarados por el autor en el model-index (no verificados de forma independiente; "verified": false en todos los casos).

| Tarea / conjunto | Métrica | Valor |
|---|---|---|
| OOD externo 4 suites (media) | EER medio (menor es mejor) | 0,16679 |
| OOD externo 4 suites (media) | ROC-AUC medio | 0,91932 |
| OOD OpenFake Core | EER | 0,2015 |
| OOD OpenFake Reddit | EER | 0,22375 |
| OOD Synthbuster | EER | 0,0595 |
| OOD Social-Recompressed | EER | 0,18243 |
| CommFor-Eval zero-shot (14+ generadores) | EER | 0,14 |
| CommFor-Eval zero-shot (14+ generadores) | ROC-AUC | 0,93461 |

No hay en la información disponible resultados de benchmarks comparativos con otros detectores (por ejemplo, en una misma tabla de MMLU o HumanEval, que no aplican a esta tarea).

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint safetensors de 316,3 M de parámetros ocupa aproximadamente 1,3 GB en FP32 y unos 0,63 GB en FP16; el ONNX FP16 publicado pesa 607,9 MB, por lo que en GPU basta con ~1 GB de VRAM libre para el modelo y los tensores de entrada a 384 px.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para FP16; para alto QPS se recomienda GPU de datacenter (A100, H100, L40S) o consumer reciente (RTX 4090, RTX 4080, RTX 3090).
- Consumer GPU: sí cabe en GPUs consumer básicas (incluso GTX 1660 o inferiores con suficiente memoria) en FP16, y en CPU mediante ONNX Runtime.
- Opciones de despliegue: `transformers` (pipeline image-classification, transformers >= 4.49.0), ONNX Runtime (CPU o GPU), SDK tamarillo-guardrails con extras [onnx,vision], demo WASM en navegador para la variante compacta.
- Latencia y throughput: se menciona una latencia CPU con 4 hilos en FP32 en la tabla comparativa de la model card, pero el valor numérico no está completo en la información proporcionada; no hay cifras de throughput GPU disponibles.

## Comparativa con modelos similares

No hay en la información proporcionada datos de parámetros, contexto ni rendimiento de detectores comparables. La model card menciona dos variantes de la misma familia, pero los enlaces y valores de la tabla están truncados en el extracto disponible.

| Modelo | Parámetros | Entrada | Licencia | OOD 4Z ROC-AUC | Disponibilidad |
|---|---|---|---|---|---|
| Tamarillo/ai-image-forensics-guard-base | 316,3 M | 384 px | Apache-2.0 | 0,91932 (declarado) | Hugging Face, safetensors y ONNX |
| Tamarillo/ai-image-forensics-guard-tiny | no disponible en la información | no disponible | Apache-2.0 (según la model card) | no disponible | Hugging Face (enlace truncado) |
| Tercera variante de la familia (guard-*) | no disponible en la información | no disponible | Apache-2.0 (según la model card) | no disponible | Hugging Face (enlace truncado) |

## Limitaciones y advertencias

- Los resultados de benchmarks están declarados por el autor y marcados como no verificados; el EER medio de 0,16679 en OOD externo implica una tasa de error alta en escenarios fuera de distribución, insuficiente como decisión final en flujos de moderación sin revisión humana.
- El EER sube hasta 0,22375 en OpenFake Reddit y 0,2015 en OpenFake Core, por lo que en imágenes reales de redes sociales y en ciertos generadores la fiabilidad baja notablemente.
- Todos los benchmarks son zero-shot; no hay datos de rendimiento tras ajuste fino en dominios específicos.
- No se detallan sesgos conocidos (demográficos, de estilo fotográfico o de género) ni la composición completa del dataset; conviene validar en dominios propios antes de producción.
- No hay información sobre el comportamiento frente a imágenes manipuladas parcialmente (inpainting local, retoque o contenido híbrido): el modelo está entrenado para clasificar imágenes completas.
- El modelo no acepta texto ni contexto adicional: no permite condicionar la decisión a metadatos, EXIF o descripciones.
- Licencia Apache-2.0: sin restricciones conocidas para uso comercial; el autor declara que el entrenamiento es "clean-room" sin datasets CC-BY-NC ni OpenRAIL-M, pero esa afirmación no está verificada de forma independiente.
- La técnica "effort-svd" y los detalles de compresión no están documentados en la información disponible, lo que dificulta reproducir el entrenamiento.
- Riesgo de falso positivo sobre imágenes reales retocadas o generadas por cámaras con procesado intenso; se recomienda diseñar el umbral con la calibración (T=0,8316) y con conjuntos de validación propios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/ai-image-forensics-guard-base
- Demo en navegador (Space WASM): https://huggingface.co/spaces/Tamarillo/ai-image-forensics-guard-demo
- Paquete PyPI tamarillo-guardrails: https://pypi.org/project/tamarillo-guardrails/
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
- Modelo base: https://huggingface.co/google/siglip2-large-patch16-384
- Dataset finedet/openimages: https://huggingface.co/datasets/finedet/openimages
- Dataset Tamarillo/ai-image-forensics-bfree-2026: https://huggingface.co/datasets/Tamarillo/ai-image-forensics-bfree-2026
- Dataset LukasT9/Flux-1-Schnell-Images-1k: https://huggingface.co/datasets/LukasT9/Flux-1-Schnell-Images-1k
- Dataset poloclub/diffusiondb: https://huggingface.co/datasets/poloclub/diffusiondb
- Dataset JoyCN/ai-generated-ecommerce-images: https://huggingface.co/datasets/JoyCN/ai-generated-ecommerce-images
