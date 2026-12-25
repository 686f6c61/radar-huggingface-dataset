# VladShash/qwen35-unhinted-sft

## Resumen

VladShash/qwen35-unhinted-sft es un ajuste fino (SFT) completo del modelo base Qwen/Qwen3.5-4B, publicado por el usuario VladShash en Hugging Face el 25 de diciembre de 2026. Se trata de un modelo multimodal de tipo image-text-to-text que conserva la arquitectura y el tokenizador del modelo original de Qwen, pero con los pesos actualizados tras un entrenamiento supervisado sobre un dataset de instrucciones denominado "sft dataset" en la model card.

El ajuste se realizó con LLaMA-Factory mediante entrenamiento completo (full fine-tuning, no LoRA ni QLoRA), en 8 dispositivos GPU, con una tasa de aprendizaje de 1e-5, programación coseno, 3 épocas y un tamaño de lote efectivo de 8. El repositorio ocupa 10,4 GB y el recuento de parámetros de los pesos según los metadatos del Hub es de 5.174.964.736 (aproximadamente 5,17 mil millones), coherente con un modelo base etiquetado como "4B".

La relevancia de esta ficha es limitada: la model card está generada automáticamente por el Trainer de Hugging Face, no incluye descripción de uso, dataset de entrenamiento, evaluación ni resultados de benchmarks, y el repositorio cuenta con 0 descargas y 0 "likes" en el momento de la consulta. El prefijo "unhinted" sugiere que el ajuste se orienta a suprimir indicaciones o pistas en las respuestas, pero no se documenta en ningún lugar del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), heredada de Qwen/Qwen3.5-4B; detalles de capas y atención no disponibles |
| Parametros totales | 5.174.964.736 (metadatos del Hub, ~5,17B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; al estar en safetensors sería posible cuantizar a 8 bits, 4 bits o GGUF, pero no se publican versiones cuantizadas |
| Idiomas soportados | No disponibles |
| Licencia | other (no especificada; hereda potencialmente las condiciones del modelo base) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste completo de Qwen/Qwen3.5-4B, por lo que su arquitectura subyacente corresponde a la del modelo base de Qwen, orientada a tareas de image-text-to-text (procesamiento conjunto de imagen y texto). No se documentan en la información disponible detalles sobre número de capas, cabezas de atención, mecanismos de atención lineal o híbrida, ni sobre el codificador visual empleado. Tampoco se indica si el modelo base incorpora un modo de razonamiento con etiquetas think.

El entrenamiento se llevó a cabo con LLaMA-Factory sobre un dataset de SFT no especificado en número de ejemplos ni de tokens. Los hiperparámetros publicados son: learning rate 1e-5, train_batch_size 1, eval_batch_size 8, seed 42, tipo distribuido multi-GPU con 8 dispositivos (batch total de entrenamiento 8 y de evaluación 64), optimizador AdamW con betas (0,9, 0,999), epsilon 1e-8 y variante fused de PyTorch, scheduler coseno con warmup de 0,05, y 3 épocas. Las versiones de framework son Transformers 5.24.1, PyTorch 2.9.0+cu130, Datasets 4.0.0 y Tokenizers 0.23.3. No se menciona uso de RLHF, DPO, RLVR ni técnicas de decodificación especulativa.

## Capacidades

- Generación de texto y conversación multi-turno en formato conversacional (etiqueta "conversational").
- Procesamiento de entradas de imagen y texto (pipeline image-text-to-text), es decir, descripción de imágenes, preguntas visuales y razonamiento sobre contenido gráfico, según la arquitectura del modelo base.
- Razonamiento y respuesta a instrucciones, dado que se trata de un ajuste supervisado sobre datos de instrucciones.
- No se documenta explícitamente soporte de tool calling, function calling, agentes o multi-step reasoning.
- No se documenta explícitamente capacidad multilingüe ni idiomas concretos.
- No se documenta capacidad de audio ni de generación de imágenes.
- No se documenta un modo de "thinking" con etiquetas think; el sufijo "unhinted" indica que el entrenamiento probablemente elimina indicaciones explícitas, pero no se detalla.

## Casos de uso

- Prototipado de asistentes visuales: el modelo admite entradas image-text-to-text, por lo que puede usarse para responder preguntas sobre capturas de pantalla, fotografías o diagramas en aplicaciones de demostración.
- Sustitución directa del modelo base en pipelines existentes: al ser un fine-tuning completo de Qwen/Qwen3.5-4B con el mismo tokenizador y librería (transformers), puede cargarse donde ya se use el modelo base sin cambiar el código de integración.
- Experimentación académica sobre supresión de pistas en respuestas: el nombre "unhinted" sugiere que el modelo está entrenado para responder sin indicaciones intermedias; sería útil como punto de comparación frente al base en estudios de razonamiento sin pistas.
- Generación de descripciones de imágenes en catalogos o inventarios internos: el pipeline de image-text-to-text permite obtener texto a partir de imágenes en un flujo de procesamiento por lotes con cuantización si fuera necesario.
- Base para un segundo ajuste de dominio: al ser un checkpoint completo con safetensors, puede reutilizarse como punto de partida para SFT adicionales en LLaMA-Factory o TRL.
- Evaluación de calidad de ajustes comunitarios: sirve como ejemplo reproducible de un pipeline LLaMA-Factory a 8 GPU con hiperparámetros publicados (batch 8, 3 épocas), útil para reproducir o auditar el proceso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye un bloque `model-index` con `results: []` vacío, y la sección "Training results" está en blanco.

## Requisitos de hardware

- VRAM estimada para inferencia sin cuantizar: con 5,17 mil millones de parámetros en bf16/fp16, los pesos ocupan aproximadamente 10,3 GB; con overhead de activaciones y caché KV, se recomienda al menos 14-16 GB de VRAM para contexto moderado.
- En cuantización a 8 bits: unos 5,2 GB de pesos; a 4 bits (no se publican versiones cuantizadas oficiales, pero son factibles con herramientas como bitsandbytes o llama.cpp): unos 2,6-3 GB de pesos, más overhead.
- GPU recomendadas para entrenamiento (según la model card): 8 GPU sin especificar modelo; el entrenamiento full de un 5B con batch total 8 sugiere GPUs de 24-40 GB como mínimo razonable (A100 40/80 GB, L40S, A6000), aunque el modelo exacto no se indica.
- GPU para inferencia: cabe en GPUs de consumo como RTX 4090 (24 GB) en bf16 sin problemas, y en RTX 3090, 4080 o similares con cuantización 8 o 4 bits; también en Apple Silicon de gama alta mediante llama.cpp si se convierte a GGUF.
- Opciones de despliegue: transformers (librería declarada), TGI, vLLM y llama.cpp/Ollama tras conversión a GGUF. No hay endpoints ni demos publicados ni confirmación de soporte probado en cada runtime.
- Latencia y throughput estimados: no disponibles; no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VladShash/qwen35-unhinted-sft | ~5,17B (metadatos) | No disponible | No publicados | other | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-4B | ~4B (denominación comercial; recuento exacto no disponible) | No disponible | No disponible en esta ficha | No disponible en esta ficha | Modelo base oficial de Qwen en Hugging Face |
| Otros SFT comunitarios sobre Qwen (no identificados en la información) | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos verificables para comparar rendimiento numérico con alternativas, ya que el modelo no publica benchmarks y la información del modelo base no se incluye en la ficha.

## Limitaciones y advertencias

- La model card está generada automáticamente y no documenta datos de entrenamiento, composición del dataset ni evaluación; no hay forma de verificar qué comportamientos se han reforzado o degradado respecto al modelo base.
- Riesgo de alucinación: no evaluado empíricamente; los ajustes SFT con dataset no documentado pueden aumentar la tendencia a inventar contenido cuando se salen de la distribución de las instrucciones.
- Sesgos conocidos: no disponibles; se heredan los del modelo base y los del dataset de SFT, ninguno de los cuales está descrito.
- Idiomas: no se declaran idiomas soportados; no se garantiza un rendimiento multilingüe.
- Longitud de contexto: no declarada; no se recomienda asumir un contexto amplio sin consultar la ficha del modelo base.
- Licencia "other": no se especifican términos de uso comercial. Al ser un derivado de Qwen/Qwen3.5-4B, el uso debe cumplir la licencia del modelo base, que no se detalla en esta información.
- Estado del repositorio: 0 descargas y 0 "likes"; creado y actualizado el 25 de diciembre de 2026 en un intervalo de 37 segundos, sin aparente validación de la comunidad.
- El nombre "unhinted" sugiere entrenamiento para suprimir pistas, pero no hay ninguna explicación técnica; el impacto de esto en el comportamiento en producción es desconocido.
- No se publican cuantizaciones listas para usar; cualquier despliegue cuantizado requiere conversión propia y validación posterior.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/VladShash/qwen35-unhinted-sft
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- No se han encontrado más enlaces (papers, blogs, demos o repositorios) en la información disponible.
