# SolsticeAI/Qwen4-35B-A3B-EXL3-5.0bpw

## Resumen

Qwen4-35B-A3B-EXL3-5.0bpw es una cuantizacion EXL3 de 5.0 bits por peso del modelo Qwen4-35B-A3B, desarrollado originalmente por el equipo de Qwen y cuantizado por SolsticeAI. El modelo base es un transformer de tipo Mixture of Experts (MoE) con capacidades multimodales (image-text-to-text), disenado para tareas de generacion de texto, razonamiento y comprension de imagenes. Esta version cuantizada reduce el peso del modelo a 45,6 GB, lo que facilita su despliegue en hardware mas modesto sin renunciar excesivamente a la calidad.

La cuantizacion se ha realizado con exllamav3 v1.7.0 usando el comando `convert.py -b 5.0 -hq -ngb 8`, lo que produce un bitrate final de 5,08 bits por peso (excluyendo la cabeza) y 5,14 bpw incluyendo una cabeza de 6 bits. La perplejidad medida en wikitext-2 es de 7,5097 ± 0,0528, un dato que permite evaluar la degradacion respecto al modelo original.

Este repositorio es una copia independiente de la carpeta `5.0bpw/` del repositorio multi-cuantizacion de SolsticeAI, con los archivos identicos verificados por sha256. Su relevancia radica en que ofrece una via practica para ejecutar un modelo MoE multimodal de ultima generacion en entornos con VRAM limitada, usando el ecosistema exllamav3 y servidores compatibles con OpenAI como TabbyAPI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) multimodal |
| Parametros totales | 12.367.027.840 (dato real de safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | no disponible (el nombre sugiere ~3B activos, sin confirmar en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 5.0 bpw (bitrate final 5,08 excl. cabeza; 5,14 incl. cabeza de 6 bits) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (EXL3, libreria exllamav3) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de tipo Mixture of Experts (MoE) con capacidades multimodales, segun indican los tags `qwen4_moe` y el pipeline `image-text-to-text`. Esto implica que el modelo puede procesar tanto texto como imagenes como entrada y generar texto como salida. La cuantizacion EXL3 preserva la estructura MoE y anade una tabla de embeddings n-gram (`ngram_embedding.safetensors`) junto con las capas cuantizadas.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO en el modelo base. La cuantizacion se realizo con exllamav3 v1.7.0 usando el flag `-hq` (high quality) y `-ngb 8`, que controla el tamano de los grupos de cuantizacion. El proceso de conversion, los scripts y los logs de perplejidad estan disponibles en la carpeta `reproduce/` del repositorio.

## Capacidades

- Generacion de texto y razonamiento multi-turno.
- Comprension de imagenes y texto (image-text-to-text): el modelo puede recibir imagenes junto con prompts de texto.
- Procesamiento multimodal combinado, adecuado para tareas de vision-lenguaje.
- Soporte de conversacion (tag `conversational`).
- Capacidades multilingues: no especificadas en la informacion disponible.
- Tool calling / function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Modo thinking: no confirmado en la informacion disponible.

## Casos de uso

- Asistente multimodal en atencion al cliente: el modelo puede procesar capturas de pantalla o imagenes enviadas por el usuario junto con texto para resolver incidencias, gracias a su pipeline image-text-to-text y su naturaleza conversacional.
- Analisis de documentos con imagenes: extraccion de informacion de facturas, tickets o formularios escaneados combinando entrada visual y textual en un unico prompt.
- Generacion de descripciones de imagenes y alt-text: util para accesibilidad web y catalogos de productos, aprovechando la capacidad image-text-to-text.
- Chatbot de soporte tecnico con contexto visual: integrado en TabbyAPI como servidor compatible con OpenAI, permite desplegar un asistente que entiende diagramas o errores en pantalla.
- Prototipado rapido de aplicaciones multimodales: la cuantizacion de 5.0 bpw y el formato EXL3 permiten ejecutar el modelo en una sola GPU consumer de gama alta, facilitando iteracion en desarrollo.
- Investigacion en evaluacion de cuantizaciones: el repositorio incluye scripts de reproduccion y logs de perplejidad, lo que lo hace util para estudiar el impacto de EXL3 5.0 bpw en modelos MoE multimodales.
- Despliegue en entornos con VRAM limitada: al ocupar 45,6 GB en disco, puede cargarse en GPUs con 48 GB o en configuraciones multi-GPU mas modestas que el modelo original sin cuantizar.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Perplejidad wikitext-2 | 7,5097 ± 0,0528 |
| Bitrate final (excl. cabeza) | 5,08 bpw |
| Bitrate final (incl. cabeza 6 bits) | 5,14 bpw |
| Comprobacion de completitud | OK |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 45,6 GB de pesos en disco; en VRAM se necesita espacio adicional para el contexto y los buffers de atencion, por lo que se recomienda al menos 48 GB.
- GPU recomendadas: A100 80 GB, H100, o configuraciones multi-GPU. En consumer, una RTX 4090 (24 GB) no es suficiente para cargar el modelo completo en una sola GPU; seria necesario repartir entre varias GPUs o usar offloading.
- Cabe en consumer GPU: no en una sola unidad de 24 GB; posible en configuraciones multi-GPU con suficiente VRAM agregada.
- Opciones de despliegue: exllamav3 (ejemplo `examples/chat.py -mode qwen4`), TabbyAPI (servidor compatible con OpenAI). No se menciona soporte para llama.cpp, Ollama, vLLM o TGI en esta cuantizacion EXL3.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-5.0bpw (este) | 12.367.027.840 (safetensors) | no disponible | EXL3 5.0 bpw | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B (base) | no disponible | no disponible | sin cuantizar | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-GGUF (SolsticeAI) | mismo base | no disponible | GGUF | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-EXL3 (multi-quant) | mismo base | no disponible | EXL3 varias anchuras | Apache-2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 5.0 bpw introduce una degradacion respecto al modelo original; la perplejidad de 7,5097 en wikitext-2 debe compararse con la del modelo base para evaluar el impacto real.
- Requiere exllamav3 v1.7.0 o superior con soporte para Qwen4; no es compatible con otros runners sin conversion adicional.
- Necesita `trust_remote_code` para cargar el tokenizer y processor de Qwen4.
- El modelo es multimodal, pero no se detallan en la informacion los idiomas soportados ni el rendimiento en tareas de vision especificas.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de sesgo en la informacion disponible.
- Aunque la licencia es Apache-2.0 (permite uso comercial), se recomienda revisar los terminos del modelo base Qwen4-35B-A3B por si hubiera condiciones adicionales.
- El repositorio tiene 0 descargas y 0 likes, lo que indica que es reciente y no ha sido validado por la comunidad.
- No se confirma soporte de tool calling ni de modo thinking en esta cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-EXL3-5.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio multi-cuantizacion EXL3: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-EXL3
- Cuantizacion GGUF: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-GGUF
- exllamav3 (GitHub): https://github.com/turboderp-org/exllamav3
- X: https://x.com/TheSolsticeAI
- Discord: https://discord.gg/rhE9zdKyE4
- GitHub Solstice-Labs: https://github.com/Solstice-Labs
- Sitio web: https://solsticeai.ml
