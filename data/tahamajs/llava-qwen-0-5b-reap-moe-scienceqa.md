# tahamajs/llava-qwen-0.5b-reap-moe-scienceqa

## Resumen

`llava-qwen-0.5b-reap-moe-scienceqa` es un checkpoint multimodal vision-lenguaje publicado por el usuario tahamajs dentro del proyecto NeuralOps, obtenido a partir del modelo base `llava-hf/llava-interleave-qwen-0.5b-hf`. No es un modelo entrenado desde cero: es el resultado de una cirugía de atención sobre 18 de las 24 capas del decodificador Qwen2, sustituyendo la atención cuadrática estándar por el operador `REAPMoEAttention` (Robust Expert Allocation and Pruning Mixture of Experts Attention), una atención dispersa de tipo MoE, seguida de destilación de conocimiento desde el modelo profesor original.

El interés práctico del checkpoint es doble. Por un lado, sirve como banco de pruebas reproducible para investigar atención dispersa y poda de expertos en modelos vision-lenguaje pequeños: el artefacto pesa 411,64 MB frente a 1,66 GB del base en FP16, una reducción del 75,8 % (4,13x más pequeño). Por otro, demuestra que la destilación recupera y supera ligeramente al profesor en el subconjunto con imagen de ScienceQA (64,38 % frente a 63,75 % de precisión), lo que lo convierte en un caso de estudio útil sobre compresión agresiva de atención sin pérdida de calidad en una tarea concreta.

El modelo está orientado a respuesta visual a preguntas (image-text-to-text) en inglés, con licencia MIT y empaquetado para la librería `neuralops`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LLaVA interleaved: torre de visión SigLIP congelada (27 capas) + proyector MLP de 2 capas + decodificador Qwen2 de 24 capas (D=1024, H=16, head_dim=64), con atención REAPMoE dispersa en 18/24 capas |
| Parámetros totales | no disponible (el modelo base se denomina 0.5B; no se declara el recuento exacto tras la cirugía) |
| Parámetros activos | no disponible (el operador es MoE disperso, pero no se publica el número de expertos ni la tasa de activación) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | FP16 (pesos guardados como `attention_only_fp16`); no se declaran otras cuantizaciones |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`, 411,64 MB) + `surgical_manifest.json` y ficheros de tokenizador/procesador |

## Arquitectura y entrenamiento

El checkpoint parte de `llava-hf/llava-interleave-qwen-0.5b-hf`, un VLM con torre de visión SigLIP congelada, proyector MLP de dos capas y un decodificador Qwen2 de 24 capas con dimensión oculta 1024 y 16 cabezas de atención de 64 dimensiones. La cirugía afecta al ámbito `hybrid_3_1`: se modifican 18 de las 24 capas del decodificador, reemplazando la autoatención por `REAPMoEAttention`, un operador de atención dispersa basado en asignación y poda de expertos. Se mantienen intactas seis capas ancla cuadráticas en los índices [3, 7, 11, 15, 19, 23], además de los MLP del decodificador, los embeddings, el proyector multimodal y toda la torre de visión. También se entrenan las capas de normalización del decodificador.

El entrenamiento se realizó en dos etapas de destilación de conocimiento sobre el dataset `derek-thomas/ScienceQA`, con 317 pasos de optimización en total (142 en la etapa 1 y 175 en la etapa 2), una duración de 120,4 segundos y un pico de VRAM de 16.153 MB en una NVIDIA GeForce RTX 3090 de 24 GB. El resultado es un delta quirúrgico empaquetado junto a un manifiesto (`surgical_manifest.json`, esquema `neuralops.surgery/v2`) con 1.272 tensores guardados. No se detalla la composición del dataset de destilación más allá de ScienceQA ni si se aplicó RLHF o DPO.

## Capacidades

- Respuesta visual a preguntas (VQA) en inglés sobre imágenes con contenido científico y STEM.
- Razonamiento multimodal de un solo turno orientado a preguntas de opción múltiple, con salida en formato de letra de opción.
- Procesamiento de imagen y texto intercalados mediante el formato `<image>` de LLaVA interleave.
- Generación de texto condicionada a imagen con plantilla de chat (`chat_template.json`).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de pensamiento (thinking), visión adicional, audio ni otras modalidades.
- Capacidad multilingüe limitada al inglés según la metadata del modelo.

## Casos de uso

- Evaluación comparativa de atención dispersa: el checkpoint permite reproducir la comparativa profesor frente a estudiante en ScienceQA (63,75 % frente a 64,38 %) y medir el impacto de sustituir atención cuadrática por REAP-MoE en 18 de 24 capas, con un coste de almacenamiento de 411,64 MB.
- Investigación en poda de expertos y destilación: sirve como base para experimentar con configuraciones `hybrid_3_1` alternativas, cambiando qué capas se mantienen como anclas cuadráticas y midiendo la recuperación tras destilación.
- Despliegue en entornos con memoria limitada: al ocupar 411,64 MB en FP16 y requerir un pico de entrenamiento de unos 16 GB en RTX 3090, es viable ejecutar inferencia en GPUs de consumo para tareas de VQA acotadas.
- Asistente educativo de ciencias a pequeña escala: para preguntas de opción múltiple sobre figuras STEM en inglés, el modelo responde con la letra de la opción, lo que permite integrarlo en un tutor automático de banco de preguntas.
- Prototipado de pipelines image-text-to-text con la API `neuralops.hub.load_surgeried_model`: útil para validar la carga de checkpoints quirúrgicos y el formato de manifiesto antes de escalar a modelos mayores.
- Referencia de reproducibilidad en artículos técnicos: el repositorio incluye `training_metrics.json` con telemetría de hardware y tiempos (120,4 s, 317 pasos), lo que facilita citar resultados reproducibles en publicaciones sobre compresión de atención.
- Filtrado automático de preguntas con imagen en conjuntos de datos: puede usarse para preetiquetar respuestas en el subconjunto con imagen de ScienceQA antes de una revisión humana.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Métrica | Profesor (base) | Pre-KD / zero-shot | Post-KD / final | Delta |
|---|---:|---:|---:|---:|
| Precisión (%) en ScienceQA (subconjunto con imagen, validación) | 63,75 | 31,87 | 64,38 | +32,51 |
| Perplejidad en ScienceQA (subconjunto con imagen, validación) | 2,45 | 5,12 | 2,60 | -2,52 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el artefacto de pesos ocupa 411,64 MB en FP16, por lo que la inferencia completa (torre de visión, proyector y decodificador) debería caber holgadamente en GPUs de consumo, aunque no se publica una cifra medida.
- Pico de VRAM durante el entrenamiento de destilación: 16.153 MB en una NVIDIA GeForce RTX 3090 (24 GB).
- GPU recomendadas: RTX 3090 (24 GB) es la única documentada por el autor; para inferencia no se especifican modelos concretos.
- Cabe en GPU de consumo: sí, según el tamaño del artefacto (411,64 MB) y el pico de entrenamiento en RTX 3090; no se detallan modelos inferiores.
- Opciones de despliegue: la model card documenta la API `neuralops.hub.load_surgeried_model`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato `attention_only_fp16` con manifiesto quirúrgico sugiere que no es un checkpoint estándar de transformers.
- Latencia y throughput: no disponibles; solo se reporta una duración de entrenamiento de 120,4 s para 317 pasos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/llava-qwen-0.5b-reap-moe-scienceqa` | no disponible (base 0.5B) | no disponible | 64,38 % en ScienceQA (subconjunto con imagen, validación) | MIT | Hugging Face, librería `neuralops` |
| `llava-hf/llava-interleave-qwen-0.5b-hf` (profesor) | ~0,5B | no disponible | 63,75 % en ScienceQA (subconjunto con imagen, validación) | no disponible en la información | Hugging Face, transformers |
| Otros VLM pequeños de ~0,5B | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación con datos es frente al modelo base del que deriva. No se dispone de cifras de otros VLM de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- El checkpoint es un delta quirúrgico (`attention_only_fp16`) con 1.272 tensores y un manifiesto `neuralops.surgery/v2`; no es un checkpoint completo de transformers y requiere la librería `neuralops` para cargarse, lo que limita su portabilidad a vLLM, llama.cpp u otras herramientas estándar.
- Los resultados de benchmarks son declarados por el autor y figuran como no verificados (`verified: false`).
- El modelo está evaluado únicamente en el subconjunto con imagen de ScienceQA en validación; no hay evidencia de generalización a otras tareas visuales o dominios.
- El idioma soportado es solo inglés, lo que descarta su uso en castellano sin fine-tuning adicional.
- No se documenta el número de expertos ni la tasa de activación del operador REAP-MoE, por lo que no se puede estimar el coste computacional real en inferencia.
- Riesgo de alucinación no cuantificado; en VQA de opción múltiple el modelo puede emitir respuestas fuera del formato esperado.
- Sesgos conocidos no documentados en la información disponible.
- La licencia MIT permite uso comercial, pero el modelo base `llava-hf/llava-interleave-qwen-0.5b-hf` tiene su propia licencia que no se detalla en la información proporcionada y conviene verificar antes de producción.
- El proyecto NeuralOps tiene pocas descargas (51) y ningún like, lo que indica un artefacto de investigación sin validación comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/llava-qwen-0.5b-reap-moe-scienceqa
- Modelo base: https://huggingface.co/llava-hf/llava-interleave-qwen-0.5b-hf
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación del operador: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/layers/sparse/reap_moe.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset ScienceQA: https://huggingface.co/datasets/derek-thomas/ScienceQA
