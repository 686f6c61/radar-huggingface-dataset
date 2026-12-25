# StephenDev/GLM-4.7-Flash-mmproj

## Resumen

GLM-4.7-Flash-mmproj es un proyector de visión experimental (mmproj) para el modelo de lenguaje zai-org/GLM-4.7-Flash, empaquetado en formato GGUF para su uso con llama.cpp. Lo publica el usuario StephenDev y su función es añadir capacidad de comprensión de imágenes a un LLM de arquitectura MoE que originalmente es solo de texto, emparejándolo con el codificador visual google/siglip2-so400m-patch14-384.

El componente clave es un proyector de dos capas lineales (1152→2048→2048) que traduce los embeddings del codificador SigLIP2 al espacio oculto del LLM base (hidden 2048). El entrenamiento se ha realizado sobre datasets de imagen-texto (ShareGPT4V, CC3M, LLaVA-Instruct-150K) y el autor lo marca explícitamente como experimental, sin evaluación de benchmarks y entrenado solo con descripciones cortas.

Es relevante para desarrolladores que quieran desplegar un modelo multimodal de tipo image-text-to-text en local con llama.cpp, aprovechando el bajo coste de un MoE de ~3B parámetros activos, aunque con la advertencia de que el proyector está en fase temprana (12288 de 60000 muestras vistas).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Proyector multimodal (mmproj) sobre LLM MoE; proyector Janus-Pro (Linear→GELU(tanh)→Linear) + codificador SigLIP2 |
| Parámetros totales | No disponible (repo de 7.4 GB; el LLM base es MoE de 31.2B, proyector no cuantificado) |
| Parámetros activos | ~3B (del LLM base GLM-4.7-Flash) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Proyector en f16 (mmproj-GLM-4.7-Flash-f16.gguf); el LLM base admite cuantizaciones GGUF (ej. IQ4_XS) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (mmproj), safetensors (projector.safetensors), shards en export/ |

## Arquitectura y entrenamiento

El modelo es un adaptador de visión que combina un codificador SigLIP2 congelado en fp16 (google/siglip2-so400m-patch14-384) con un proyector de dos capas lineales con activación GELU(tanh), entrenado con pesos maestros en fp32. El proyector sigue el tipo Janus-Pro (`clip.projector_type = janus_pro`) y mapea de 1152 a 2048 dimensiones, coincidiendo con la dimensión oculta del LLM base. El preprocesado de imagen usa relleno gris-127 cuadrado, interpolación bicúbica, normalización mean/std 0.5/0.5, sin token CLS y 729 parches por imagen.

El entrenamiento se realizó de forma transmitida (streamed, sin materializar en disco) sobre pixparse/cc3m-wds, Lin-Chen/ShareGPT4V, liuhaotian/LLaVA-Instruct-150K y un dataset propio (StephenDev/GLM-4.7-Flash-mmproj-Dataset). Se vieron 12288 de 60000 muestras, con una pérdida final de 0.3463. El autor indica que se entrenó solo con descripciones cortas y sin evaluación de benchmarks. La versión de llama.cpp de referencia es el commit d106dbe71754139eb02cee17317ee915e8ffc0cd.

## Capacidades

- Comprensión de imágenes y generación de texto a partir de imagen (image-text-to-text).
- Descripción de imágenes y respuestas a preguntas sobre contenido visual (entrenado con descripciones cortas).
- Integración con el LLM base GLM-4.7-Flash para razonamiento, código y matemáticas (heredadas del LLM, no del proyector).
- Soporte de tool calling y agentes: heredado del LLM base, no verificado en esta ficha para el modo multimodal.
- Capacidades multilingües: limitadas al inglés según la model card.
- Modo thinking: no disponible en la información proporcionada.
- Visión: sí, mediante el proyector SigLIP2 + mmproj en llama.cpp.

## Casos de uso

- Descripción automática de imágenes en local: usar `llama-server` con `--mmproj` para generar pies de foto o descripciones cortas de imágenes en un pipeline de catalogación, aprovechando el bajo coste del MoE (~3B activos).
- Preguntas y respuestas sobre capturas o documentos escaneados: enviar imágenes por la API compatible con OpenAI (`/v1/chat/completions` con `image_url` en base64) para extraer información textual de capturas o fotos.
- Prototipado de asistentes multimodales en estaciones de trabajo: desplegar con llama.cpp en una GPU consumer para experimentar con visión sin depender de APIs en la nube.
- Clasificación y etiquetado asistido de imágenes en datasets: generar etiquetas textuales para preprocesar corpus de entrenamiento, dado el entrenamiento en ShareGPT4V/CC3M.
- Verificación visual en pipelines de CI o QA: comprobar visualmente capturas de interfaz o resultados de render y generar un resumen textual del estado.
- Evaluación comparativa de proyectores: usar los checkpoints y milestones publicados (cada 4000 muestras, milestones cada 50k) para estudiar el efecto del número de muestras en la calidad de la descripción visual.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente "Experimental. Trained only on short captions; no benchmark evaluation."

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. El repo ocupa 7.4 GB (incluye proyector, checkpoints y export). El LLM base es MoE de 31.2B con ~3B activos; la VRAM depende de la cuantización del LLM (ej. IQ4_XS) más el proyector f16.
- GPU recomendadas: no disponible en la información proporcionada; el despliegue con llama.cpp permite offload parcial a CPU.
- GPU consumer: plausible con cuantización agresiva del LLM base, pero no confirmado en la model card.
- Opciones de despliegue: llama.cpp (`llama-server -m GLM-4.7-Flash-IQ4_XS.gguf --mmproj mmproj-GLM-4.7-Flash-f16.gguf`), API compatible con OpenAI en `http://127.0.0.1:8080/v1/chat/completions`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| GLM-4.7-Flash-mmproj (este) | Proyector visión + LLM MoE | LLM 31.2B / ~3B activos; proyector no disponible | No disponible | MIT | Experimental, solo inglés, sin benchmarks |
| LLaVA (proyectores mmproj en llama.cpp) | Proyector visión + LLM | Variable según LLM base | Variable | Según base | Ecosistema maduro de mmproj |
| Qwen2-VL / Qwen2.5-VL (GGUF) | LLM multimodal nativo | Variable | Variable | Según variante | Multilingüe, con benchmarks publicados |

No se dispone de datos comparativos de rendimiento para este modelo en la información proporcionada.

## Limitaciones y advertencias

- Modelo experimental: entrenado solo con descripciones cortas y sin evaluación de benchmarks; no apto para producción sin validación propia.
- Entrenamiento incompleto: 12288 de 60000 muestras vistas; la calidad puede mejorar en versiones posteriores.
- Solo inglés: la model card declara únicamente `en`.
- Riesgo de alucinación visual: al no haber evaluación, no se conoce la tasa de errores en descripción de imágenes.
- Licencia MIT: permite uso comercial, pero el LLM base (zai-org/GLM-4.7-Flash) y el codificador (google/siglip2-so400m-patch14-384) tienen sus propias licencias que deben respetarse.
- Dependencia de versión concreta de llama.cpp (commit d106dbe): puede requerir actualizar o fijar esa versión para compatibilidad.
- Contexto y ventana multimodal no documentados: el número máximo de imágenes o tokens de imagen por petición no está especificado.
- El recuento de parámetros del repo no está verificado; no debe inferirse VRAM a partir del tamaño del repo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/StephenDev/GLM-4.7-Flash-mmproj
- LLM base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Codificador visual: https://huggingface.co/google/siglip2-so400m-patch14-384
- Dataset ShareGPT4V: https://huggingface.co/datasets/Lin-Chen/ShareGPT4V
- Dataset LLaVA-Instruct-150K: https://huggingface.co/datasets/liuhaotian/LLaVA-Instruct-150K
- Dataset propio: https://huggingface.co/datasets/StephenDev/GLM-4.7-Flash-mmproj-Dataset
- llama.cpp: https://github.com/ggml-org/llama.cpp
