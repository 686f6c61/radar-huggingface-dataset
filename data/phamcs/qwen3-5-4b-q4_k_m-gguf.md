# phamcs/Qwen3.5-4B-Q4_K_M-GGUF

## Resumen

`phamcs/Qwen3.5-4B-Q4_K_M-GGUF` es una conversión a formato GGUF del modelo `Qwen/Qwen3.5-4B`, publicada por el usuario phamcs. El repositorio contiene una única cuantización Q4_K_M generada automáticamente mediante el espacio GGUF-my-repo de ggml.ai, que utiliza llama.cpp para transformar los pesos originales en safetensors en un fichero GGUF listo para inferencia local. El modelo base pertenece a la familia Qwen3.5 de Alibaba, con 4.326.350.848 parámetros totales (aproximadamente 4,3 mil millones) y pipeline declarado `image-text-to-text`, lo que indica que el modelo original admite entrada de imagen y texto.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de ~4,3B en hardware de consumo mediante llama.cpp, sin necesidad de GPU de datacenter ni de frameworks de inferencia pesados. La cuantización Q4_K_M reduce el tamaño del repositorio a 2,8 GB, lo que lo hace viable en portátiles con 8 GB de RAM o en GPUs consumer de gama media. La licencia Apache 2.0 facilita el uso comercial, aunque conviene revisar la model card del modelo base para conocer los detalles de arquitectura, entrenamiento y capacidades reales, ya que esta conversión no aporta información adicional sobre el modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3.5-4B; pipeline `image-text-to-text`) |
| Parametros totales | 4.326.350.848 (~4,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en esta ficha (el ejemplo de llama-server usa `-c 2048`, pero es solo un valor de ejemplo) |
| Tipos de cuantizacion | Q4_K_M (única cuantización publicada en este repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (fichero `qwen3.5-4b-q4_k_m.gguf`) |
| Tamano del repositorio | 2,8 GB |
| Modelo base | Qwen/Qwen3.5-4B |
| Libreria declarada | transformers |
| Tags | transformers, gguf, llama-cpp, gguf-my-repo, image-text-to-text, base_model:Qwen/Qwen3.5-4B, base_model:quantized:Qwen/Qwen3.5-4B, license:apache-2.0, endpoints_compatible, region:us, conversational |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base en esta ficha. El pipeline declarado es `image-text-to-text`, lo que indica que el modelo original procesa imágenes y texto como entrada, pero no se especifica si emplea un encoder visual separado, un transformer multimodal unificado ni el tipo de atención. Tampoco se detallan el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF, DPO o similares.

La única información técnica concreta de este repositorio es el proceso de conversión: los pesos originales en safetensors de `Qwen/Qwen3.5-4B` se transformaron a GGUF mediante llama.cpp a través del espacio GGUF-my-repo de ggml.ai. La cuantización aplicada es Q4_K_M, un esquema de cuantización de 4 bits con mezcla de precisión (algunas capas en 6 bits) que busca un equilibrio entre tamaño y calidad. No se documentan innovaciones técnicas adicionales en esta conversión.

## Capacidades

- Generación de texto conversacional, según el tag `conversational` y el pipeline declarado.
- Procesamiento de imagen y texto (`image-text-to-text`), lo que sugiere capacidad de comprensión visual además de generación textual.
- Inferencia local mediante llama.cpp, con soporte para CLI y servidor HTTP (`llama-server`).
- Compatibilidad con endpoints (`endpoints_compatible` en los tags), lo que indica que puede servirse a través de infraestructura compatible con la API de Hugging Face.
- No se documentan en esta ficha capacidades de tool calling, function calling, agentes, razonamiento multi-paso, modo thinking ni soporte multilingüe específico.

## Casos de uso

- Inferencia local en portátil: con 2,8 GB de pesos en Q4_K_M, el modelo cabe en equipos con 8 GB de RAM y puede ejecutarse con `llama-cli` o `llama-server` sin GPU dedicada, útil para prototipos y pruebas offline.
- Asistente conversacional embebido: el tag `conversational` y el soporte de `llama-server` permiten desplegar un endpoint HTTP local para integrarlo en aplicaciones de escritorio o herramientas internas sin depender de la nube.
- Procesamiento de imágenes con descripción textual: al declararse `image-text-to-text`, puede emplearse para tareas de captioning o respuesta a preguntas sobre imágenes en entornos con recursos limitados, siempre que se verifique el soporte multimodal real en la model card del modelo base.
- Evaluación comparativa de cuantizaciones: este repo sirve como referencia Q4_K_M para medir la pérdida de calidad frente a los pesos originales en safetensors, útil en pipelines de benchmarking de cuantización.
- Despliegue en entornos con restricciones de red: al ser un fichero GGUF autocontenido, puede distribuirse en sistemas air-gapped y ejecutarse con llama.cpp compilado localmente.
- Integración en pipelines de CI/CD para pruebas de regresión: el servidor llama.cpp permite levantar un endpoint efímero en runners con CPU para validar prompts y respuestas antes de desplegar modelos mayores.
- Uso comercial en productos derivados: la licencia Apache 2.0 permite redistribución y uso comercial, sujeto a las condiciones del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el fichero GGUF Q4_K_M ocupa 2,8 GB; se recomienda al menos 4-6 GB de memoria total (RAM o VRAM) para cargar el modelo y mantener un contexto moderado. Con contexto largo, el consumo de KV cache crece proporcionalmente.
- GPU recomendadas: no se especifican en la información disponible. Por tamaño, el modelo es apto para GPUs consumer como RTX 3060 (12 GB), RTX 4060 Ti (16 GB), RTX 4070 o superiores; también cabe en GPUs de 8 GB con contexto reducido.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con 6-8 GB o más de VRAM, y en CPU con 8 GB de RAM.
- Opciones de despliegue: llama.cpp (CLI y servidor), compilable con flags `LLAMA_CUDA=1` para NVIDIA o `LLAMA_CURL=1` para descarga directa desde Hugging Face. No se documentan otras opciones como vLLM, Ollama o TGI en esta ficha, aunque el formato GGUF es compatible con Ollama y otros runners basados en llama.cpp.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos suficientes en la información proporcionada para construir una comparativa rigurosa con alternativas de la misma categoría. Como referencia estructural, el modelo base `Qwen/Qwen3.5-4B` (4,3B parámetros, licencia Apache 2.0, multimodal `image-text-to-text`) podría compararse con otras familias de ~4B multimodal, pero no se han aportado cifras de parámetros, contexto ni rendimiento de esos posibles competidores.

| Modelo | Parametros | Contexto | Licencia | Formato disponible |
|---|---|---|---|---|
| phamcs/Qwen3.5-4B-Q4_K_M-GGUF | ~4,3B | no disponible | Apache 2.0 | GGUF Q4_K_M |
| Qwen/Qwen3.5-4B (base) | ~4,3B | no disponible | Apache 2.0 | safetensors |
| Alternativas de ~4B multimodal | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La información disponible no documenta sesgos conocidos del modelo base ni de la cuantización.
- Riesgo de alucinación: no cuantificado en esta ficha; como cualquier modelo generativo, puede producir contenido incorrecto, especialmente en tareas visuales o de razonamiento complejo.
- La cuantización Q4_K_M introduce pérdida de precisión respecto a los pesos originales en safetensors; no se han publicado evaluaciones que midan esa degradación.
- Limitaciones de contexto e idioma: no disponibles. El ejemplo de `llama-server -c 2048` es solo ilustrativo y no debe interpretarse como la longitud máxima soportada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia y condiciones del modelo base `Qwen/Qwen3.5-4B` en su model card original.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: es una conversión reciente y no validada por la comunidad, por lo que se recomienda verificar la integridad del GGUF antes de usarlo en producción.
- El soporte multimodal (`image-text-to-text`) está declarado en los tags, pero no se detalla en esta ficha cómo se gestiona la entrada de imagen en llama.cpp; es necesario consultar la documentación de llama.cpp y la model card del modelo base.
- No se documentan requisitos de versión mínima de llama.cpp para cargar este GGUF.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/phamcs/Qwen3.5-4B-Q4_K_M-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
- Espacio GGUF-my-repo: https://huggingface.co/spaces/ggml-org/gguf-my-repo
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
- Instrucciones de uso de llama.cpp: https://github.com/ggerganov/llama.cpp?tab=readme-ov-file#usage
