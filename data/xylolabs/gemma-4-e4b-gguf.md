# Xylolabs/gemma-4-E4B-GGUF

## Resumen

Gemma 4 E4B es un modelo de lenguaje multimodal desarrollado por Google DeepMind, perteneciente a la familia Gemma 4 publicada bajo licencia Apache 2.0. El modelo procesa texto e imagen como entrada (con soporte adicional de audio en las variantes E2B, E4B y 12B) y genera texto como salida. Con 7.518.069.290 parametros de pesos completos, esta orientado a despliegue en dispositivos locales como portatiles y GPUs de consumo.

La ficha que nos ocupa, Xylolabs/gemma-4-E4B-GGUF, es una conversion a formato GGUF del modelo base google/gemma-4-E4B, cuantizada para su uso con llama.cpp. La conversion omite las torres de vision y audio, por lo que esta variante concreta es solo de texto, aunque el autor proporciona ficheros mmproj para recuperar la multimodalidad si se desea. Incluye una matriz de importancia (imatrix) para mejorar la precision de las cuantizaciones.

Su relevancia radica en que permite ejecutar un modelo de la familia Gemma 4 en hardware de consumo (GPUs de 24 GB o superiores, Apple Silicon) con ventanas de contexto de hasta 128K tokens y cuantizaciones de ~5 GB, manteniendo una alta fidelidad respecto a los pesos BF16 originales segun las metricas de divergencia KL publicadas por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrida con atencion local de ventana deslizante intercalada con atencion global completa; capas globales con Keys y Values unificadas y Proportional RoPE (p-RoPE) |
| Parametros totales | 7.518.069.290 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 128K tokens (modelos pequenos de la familia); 256K en modelos medianos |
| Tipos de cuantizacion | Q4_K_M, Q4_K_M-proj8 (publicadas con metricas); otras cuantizaciones GGUF disponibles en el repo |
| Idiomas soportados | en, ko (segun metadatos del repo); la familia Gemma 4 declara soporte en mas de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base original) |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-E4B emplea una arquitectura transformer con un mecanismo de atencion hibrido que intercala atencion local de ventana deslizante con atencion global completa, asegurando que la ultima capa sea siempre global. Para optimizar la memoria en contextos largos, las capas globales utilizan Keys y Values unificadas y aplican Proportional RoPE (p-RoPE). La familia Gemma 4 incluye variantes Dense y Mixture-of-Experts (MoE); E4B pertenece a las variantes Dense orientadas a dispositivos.

La familia Gemma 4 se publica en versiones preentrenadas y ajustadas por instrucciones. El model card del modelo base menciona mejoras en razonamiento con modos de pensamiento configurables, capacidades de codigo y agentes, soporte nativo de function calling y soporte nativo del rol `system`. No se proporcionan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO.

La conversion de Xylolabs a GGUF omite las torres de vision y audio, y proporciona ficheros mmproj (BF16 y Q8_0) para recuperar la multimodalidad mediante llama-mtmd-cli. Incluye un sidecar imatrix (gemma-4-E4B-Q4_K_M.imatrix, 3.95 MB) para mejorar la precision de las cuantizaciones.

## Capacidades

- Generacion de texto autoregresiva (modelo base: requiere prefijo de texto para continuar, no es un modelo de chat ajustado por instrucciones).
- Razonamiento con modos de pensamiento configurables (segun la familia Gemma 4).
- Generacion de codigo y capacidades agenticas mejoradas (segun la familia Gemma 4).
- Soporte nativo de function calling y agentes autonomos (segun la familia Gemma 4).
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Multimodalidad en el modelo base: texto e imagen (con soporte de audio en E2B, E4B y 12B); en esta conversion GGUF las torres de vision y audio se omiten, pero pueden recuperarse con los ficheros mmproj.
- Capacidades multilingues: la familia declara mas de 140 idiomas; los metadatos de este repo indican en y ko.
- Contexto extendido de hasta 128K tokens en los modelos pequenos de la familia.

## Casos de uso

- Continuacion de texto y generacion de documentos: al ser un modelo base, se le proporciona un prefijo de texto y el modelo lo continua; util para generacion de borradores, completado de articulos o generacion de codigo a partir de un contexto dado.
- Ejecucion local en portatiles y Apple Silicon: con la cuantizacion Q4_K_M (5.126 GB) cabe en equipos con 24 GB o mas y en Macs con Apple Silicon hasta 128K de contexto, lo que permite prototipado sin conexion.
- Procesamiento de documentos largos: la ventana de 128K tokens permite resumir o extraer informacion de documentos extensos en una sola pasada, usando atencion hibrida para reducir el coste de memoria.
- Generacion de codigo asistida: la familia Gemma 4 declara mejoras en benchmarks de codigo y soporte de function calling; el modelo base puede usarse para completar fragmentos de codigo o generar funciones a partir de contexto.
- Pipelines de agentes y function calling: aunque esta conversion es un modelo base, la arquitectura subyacente soporta function calling nativo, por lo que puede integrarse en flujos de agentes si se usa la version ajustada por instrucciones del modelo base.
- Multimodalidad recuperable: pasando los ficheros mmproj con llama-mtmd-cli, se puede usar el modelo para tareas de comprension de imagen (descripcion, extraccion de informacion) aunque la conversion principal omite las torres.
- Despliegue en entornos con restricciones de licencia permisiva: la licencia Apache 2.0 facilita su uso comercial y su integracion en productos.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de cuantizacion frente a los pesos BF16 GGUF, usando WikiText-2:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs Q4_K_M-proj8 | 5.328 GB | 0.018954 | 93.765% | 0.017435 | 94.500% | 7/7 |
| Xylolabs Q4_K_M | 5.126 GB | 0.027166 | 92.505% | 0.024118 | 93.578% | 7/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El model card remite a BENCHMARKS.md del repositorio para la comparativa completa con otros ficheros y rivales.

## Requisitos de hardware

- VRAM estimada: Q4_K_M ocupa 5.126 GB en disco; Q4_K_M-proj8 ocupa 5.328 GB. El repositorio completo pesa 12.0 GB (incluye varias cuantizaciones y ficheros mmproj).
- GPU recomendadas: el autor indica que cabe en GPUs de 24 GB o superiores; el modelo base esta orientado a portatiles, moviles y GPUs de consumo.
- Cabe en GPU de consumo: si, en GPUs con 24 GB o mas (por ejemplo, RTX 3090/4090) y en Apple Silicon Macs hasta 128K de contexto.
- Opciones de despliegue: llama.cpp (build concreta indicada por el autor o posterior), llama-completion, llama-mtmd-cli para multimodalidad, y cualquier runtime compatible con GGUF (Ollama, entre otros).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E4B-GGUF | 7.518.069.290 | 128K | Apache 2.0 | GGUF | Conversion de google/gemma-4-E4B, solo texto salvo con mmproj |
| google/gemma-4-E4B | no disponible (pesos completos 7.518.069.290) | 128K | Apache 2.0 | safetensors | Modelo base original, multimodal (texto, imagen, audio) |
| google/gemma-4-E2B | no disponible | 128K | Apache 2.0 | safetensors | Variante menor de la misma familia, multimodal |
| google/gemma-4-12B | no disponible | 256K | Apache 2.0 | safetensors | Variante mayor, multimodal con audio |

No se dispone en la informacion proporcionada de comparativas con modelos de otras familias (por ejemplo, Llama o Qwen) ni de datos de rendimiento en tareas que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Es un modelo base, no ajustado por instrucciones: no responde a preguntas ni sigue instrucciones de forma fiable; requiere prefijo de texto para continuar.
- La conversion GGUF omite las torres de vision y audio; para multimodalidad hay que cargar los ficheros mmproj con llama-mtmd-cli.
- Sesgos conocidos: no se documentan en la informacion disponible; los modelos de lenguaje presentan sesgos de los datos de entrenamiento.
- Riesgo de alucinacion: inherente a los modelos base; la generacion de continuaciones puede producir contenido factualmente incorrecto.
- Limitaciones de idioma: los metadatos del repo declaran en y ko, aunque la familia declara mas de 140 idiomas; el rendimiento en otros idiomas no esta verificado en esta conversion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base original y sus terminos asociados.
- Caveat de produccion: las metricas publicadas son de fidelidad de cuantizacion (KL y top-1 frente a BF16), no de calidad en tareas; no hay benchmarks de tareas en la informacion disponible.
- El modelo base esta orientado a dispositivos; para tareas agenticas y de function calling se recomienda la version ajustada por instrucciones de la familia Gemma 4.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B
- Model card del modelo base (version concreta): https://huggingface.co/google/gemma-4-E4B/blob/11b8250ef59eb3ebc5dae7b21144d7b84f2c06dd/README.md
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento de Gemma 4: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion de Gemma: https://ai.google.dev/gemma/docs/core
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Build de llama.cpp recomendada: https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Pagina de Google DeepMind Gemma: https://deepmind.google/models/gemma/
- Repositorio Xylolabs (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
