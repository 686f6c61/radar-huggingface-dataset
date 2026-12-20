# orchestrel-ai/Muse-Glimmer-1.5-30B-INT8-W8A8

## Resumen

Muse-Glimmer-1.5-30B-INT8-W8A8 es una versión cuantizada a INT8 (pesos y activaciones, formato W8A8) del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicada por orchestrel-ai el 19 de diciembre de 2026. El checkpoint reduce el peso en disco de aproximadamente 56 GB en bf16 a unos 32 GB (34,4 GB de repositorio), manteniendo sin cambios la arquitectura, el tokenizador, la plantilla de chat y la configuración del procesador del modelo original.

La cuantización se aplica exclusivamente a las 416 capas lineales del modelo de texto (8 por capa, 52 capas), almacenadas como int8 simétrico con una escala por canal de salida; las activaciones se cuantizan a int8 en tiempo de ejecución con una escala por token. La torre de visión, el adaptador de visión, `lm_head`, los embeddings y las capas de normalización permanecen en bf16.

El interés de esta ficha radica en que es una cuantización orientada explícitamente a GPUs NVIDIA Ampere (A100, A40, A10, RTX 30), que disponen de tensor cores INT8 pero no de FP8, y en que el autor advierte de que el checkpoint solo se ha probado en CPU con transformers 5.21, sin ejecución en vLLM ni sglang y sin benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); 52 capas en el modelo de texto, 8 lineales por capa; torre de visión y adaptador de visión separados |
| Parametros totales | 29.776.626.688 (metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 W8A8 (pesos y activaciones int8 simetricos); GPTQ con llmcompressor 0.15.0; formato compressed-tensors `int-quantized` |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors, `int-quantized`) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de tipo image-text-to-text con 52 capas en el componente de texto y una torre de visión más un adaptador de visión. En esta versión cuantizada, los 416 tensores lineales del modelo de texto se almacenan en int8 simétrico con una escala por canal de salida; las activaciones se convierten a int8 en tiempo de ejecución con una escala por token calculada dinámicamente, sin escalas de activación almacenadas. Quedan en bf16 la torre de visión, el adaptador de visión, `lm_head`, los embeddings de tokens y las capas de normalización.

La cuantización se generó con llmcompressor 0.15.0 mediante el método GPTQ, calibrado sobre 128 muestras aleatorias (semilla 42) de `neuralmagic/LLM_compression_calibration`, cada una truncada a 2048 tokens. El repositorio incluye `recipe.yaml` con la receta exacta. Como nota técnica, el autor indica que para recuantizar con llmcompressor hay que cargar el modelo con `AutoModelForImageTextToText` y pasarlo a `oneshot`, porque el cargador propio de llmcompressor usa `AutoModelForCausalLM`, que rechaza esta arquitectura. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Procesamiento conjunto de imagen y texto (pipeline `image-text-to-text`).
- Generación de texto conversacional, con plantilla de chat incluida en el checkpoint.
- Razonamiento multimodal a partir de la torre de visión y el adaptador de visión, que se mantienen en bf16.
- Soporte de cuantización INT8 W8A8 compatible con el formato compressed-tensors, lo que permite su carga en motores que soportan dicho formato.
- Capacidades de tool calling, agentes, modo de razonamiento explícito o audio: no disponibles en la información proporcionada.
- Cobertura multilingüe: no disponible.

## Casos de uso

- Inferencia multimodal en GPUs Ampere: el checkpoint permite desplegar un modelo de 30B en A100, A40, A10 o RTX 30 aprovechando los tensor cores INT8, con un peso en disco de unos 32 GB frente a los 56 GB en bf16.
- Servicio de descripción de imágenes y respuesta a preguntas visuales: el pipeline image-text-to-text admite entradas de imagen y texto, adecuado para tareas de captioning y VQA en entornos con VRAM limitada.
- Asistentes conversacionales con entrada de imagen: la plantilla de chat y el procesador se conservan del modelo base, por lo que se puede integrar en aplicaciones de chat multimodal sin reentrenar.
- Evaluación comparativa de cuantizaciones: al incluir `recipe.yaml` y una verificación de similitud de logits (coseno de 0,995 frente al modelo bf16 en una entrada de 96 tokens), sirve como referencia para estudiar el impacto de W8A8 en modelos multimodales.
- Despliegue en vLLM o sglang: el formato compressed-tensors `int-quantized` está soportado por ambos motores bajo el nombre de cuantización `compressed-tensors`, aunque el autor no lo ha probado en ellos.
- Prototipado en CPU con transformers: el checkpoint se ha cargado y ejecutado con transformers 5.21 en CPU, útil para validaciones funcionales antes de pasar a GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento reportado por el autor es una verificación de fidelidad: con los pesos int8 convertidos de vuelta a bf16 sobre una entrada de texto de 96 tokens, el modelo predice el mismo siguiente token que el modelo bf16 original, con una similitud coseno de 0,995 entre las puntuaciones. Esta comprobación cubre solo los pesos int8, no la cuantización de activaciones en tiempo de ejecución.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 32 GB de pesos en INT8 W8A8 (frente a unos 56 GB en bf16), más el overhead de activaciones y caché KV, no cuantificado en la información disponible.
- GPU recomendadas: NVIDIA Ampere con tensor cores INT8, como A100, A40, A10 y serie RTX 30. El autor señala que una cuantización FP8 no aprovecharía los tensor cores en estas GPUs.
- Cabe en GPU de consumo: sí, en tarjetas de la serie RTX 30 con suficiente VRAM; el tamaño de 32 GB de pesos exige modelos de gama alta (por ejemplo, RTX 3090 de 24 GB no sería suficiente sin técnicas adicionales de offload, no documentadas).
- Opciones de despliegue: transformers 5.21 (probado en CPU); vLLM y sglang declaran soporte del formato compressed-tensors `int-quantized`, pero el autor no los ha probado. No se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el checkpoint no ha sido benchmarkeado ni ejecutado en GPU Ampere.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Estado de validacion |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-INT8-W8A8 | 29,78B | No disponible | INT8 W8A8 (GPTQ, compressed-tensors) | Apache 2.0 | Probado solo en CPU con transformers 5.21 |
| Muse-Glimmer-1.5-30B (bf16) | 29,78B | No disponible | bf16 | Apache 2.0 (según el checkpoint derivado) | Modelo base de referencia |
| Alternativas multimodales de ~30B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- El checkpoint no ha sido ejecutado en vLLM ni en sglang, ni en ninguna GPU Ampere; solo se ha probado en CPU con transformers 5.21.
- No hay benchmarks publicados; el único control de calidad es la similitud coseno de 0,995 en una entrada de 96 tokens y la verificación de que las 416 escalas de pesos son válidas (no nulas, negativas, NaN ni infinitas).
- La verificación de fidelidad no cubre la cuantización de activaciones, que ocurre en tiempo de ejecución.
- La cuantización W8A8 puede degradar la precisión en tareas sensibles (matemáticas, código, razonamiento largo), aunque no se han medido dichas degradaciones.
- La torre de visión y el adaptador permanecen en bf16, por lo que el ahorro de memoria se concentra en el modelo de texto.
- No se especifican idiomas soportados ni longitud de contexto; deben consultarse en la model card del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones del modelo base meta-models/Muse-Glimmer-1.5-30B.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; son heredados del modelo base.
- El repositorio ocupa 34,4 GB, ligeramente por encima de los ~32 GB de pesos, por los archivos adicionales (receta, configuración, tokenizador).

## Enlaces

- Hugging Face: https://huggingface.co/orchestrel-ai/Muse-Glimmer-1.5-30B-INT8-W8A8
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- llmcompressor: https://github.com/vllm-project/llm-compressor
- Dataset de calibración: `neuralmagic/LLM_compression_calibration` (referenciado en la model card)
