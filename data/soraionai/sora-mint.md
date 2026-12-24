# SoraionAI/Sora-Mint

## Resumen

Sora-Mint es un modelo de lenguage multimodal (vision-language) publicado por SoraionAI en el Hub de Hugging Face, distribuido en formato GGUF y orientado a su ejecucion con llama.cpp. Por los nombres de fichero de la model card (`Qwen3.5-9B.Q4_K_M.gguf` y `Qwen3.5-9B.F16-mmproj.gguf`), el modelo deriva de una arquitectura Qwen 3.5 de aproximadamente 9.200 millones de parametros, con un proyector multimodal (`mmproj`) separado para el procesamiento de imagenes. El autor indica que el fine-tuning y la conversion a GGUF se realizaron con Unsloth.

El modelo resuelve el caso de uso de inferencia multimodal local: al repartirse en dos ficheros GGUF (pesos cuantizados en Q4_K_M y proyector en F16), puede ejecutarse tanto en modo solo texto con `llama-cli` como en modo multimodal con `llama-mtmd-cli`, lo que facilita su despliegue en equipos de consumo sin necesidad de GPU de datacenter. Es relevante ahora porque la familia Qwen 3.5 es una de las referencias abiertas para modelos de ~9B con vision, y esta variante permite prototipado rapido con llama.cpp, aunque la informacion publicada por el autor es muy escasa.

La model card es minima y no detalla dataset de entrenamiento, licencia, idiomas, contexto ni benchmarks. Cualquier evaluacion en produccion deberia complementarse con pruebas propias o consultar la model card del modelo base Qwen 3.5-9B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivada de Qwen 3.5 (vision-language); detalles internos no disponibles |
| Parametros totales | 9.197.093.888 (~9.2B), segun metadatos del repositorio |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (pesos) y F16 (mmproj); no se listan otras |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp); compatible con llama-cli y llama-mtmd-cli |
| Tamano del repositorio | 6.8 GB |
| Ficheros incluidos | `Qwen3.5-9B.Q4_K_M.gguf`, `Qwen3.5-9B.F16-mmproj.gguf` |

## Arquitectura y entrenamiento

El modelo se presenta como derivado de Qwen 3.5-9B, una arquitectura transformer con modulo de vision adicional (`mmproj`), que es el componente que proyecta las representaciones visuales al espacio del modelo de lenguaje. La distribucion en dos ficheros GGUF independientes es la convencion habitual de llama.cpp para modelos multimodales: el fichero principal contiene los pesos del modelo de lenguaje cuantizados y el `mmproj` contiene el proyector en F16.

El autor indica que el ajuste fino y la conversion a GGUF se hicieron con Unsloth, pero no se proporcionan datos sobre volumen de tokens, composicion del dataset, etapa de instruccion, RLHF/DPO ni innovaciones tecnicas especificas. Tampoco se documenta si se aplico cuantizacion post-entrenamiento adicional mas alla de Q4_K_M ni si existe version bf16 publicada (la model card menciona una "finetuned bf16 merged model" solo como requisito para crear un modelo Ollama, sin enlace publicado).

## Capacidades

- Generacion de texto conversacional (tag `conversational` en el Hub).
- Procesamiento de imagenes mediante el proyector `mmproj` (tag `vision-language-model`).
- Soporte de plantillas de chat via `--jinja` en llama.cpp.
- Compatible con el endpoint conversacional del Hub (tag `endpoints_compatible`).
- Capacidades de razonamiento, codigo, matematicas, tool calling o agentes: no disponibles en la informacion publicada, aunque son esperables en la familia Qwen 3.5 base.
- Capacidades multilingues: no disponibles.
- Modos especiales (thinking, audio, etc.): no disponibles.

## Casos de uso

- Inferencia local multimodal en estaciones de trabajo: usando `llama-mtmd-cli -hf SoraionAI/Sora-Mint --jinja`, el modelo puede procesar imagenes junto a texto en equipos consumer sin GPU de datacenter, gracias a la cuantizacion Q4_K_M (~6.8 GB de peso total).
- Descripcion y analisis de imagenes en aplicaciones offline: el `mmproj` en F16 permite alimentar imagenes locales a un asistente que no debe salir a la nube, adecuado para entornos con requisitos de privacidad.
- Asistente conversacional solo texto en laptops: el fichero `Qwen3.5-9B.Q4_K_M.gguf` puede cargarse con `llama-cli --jinja` en equipos con 8 GB de VRAM o incluso RAM+CPU, sirviendo como chatbot local de proposito general.
- Prototipado rapido de pipelines RAG multimodales: la compatibilidad con llama.cpp y la etiqueta `endpoints_compatible` permiten montar demos con el endpoint del Hub o con un servidor llama.cpp local antes de invertir en infraestructura.
- Educacion y talleres sobre fine-tuning: al estar generado con Unsloth, sirve como ejemplo practico de fine-tune + cuantizacion GGUF de un modelo de ~9B, aunque la ausencia de licencia publicada debe revisarse antes de redistribuir.
- Generacion de codigo y soporte tecnico asistido: si se confirman las capacidades del base Qwen 3.5-9B, el modelo puede usarse en autocompletado y revision de codigo con un contexto moderado en local; conviene validar rendimiento antes de produccion.
- Integracion en aplicaciones de escritorio con Ollama: aunque Ollama no soporta `mmproj` separado, la model card indica que puede crearse un modelo unificado bf16 con `ollama create`, lo que permite empaquetar el modelo en flujos de escritorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: alrededor de 6-7 GB para el fichero Q4_K_M (~6.8 GB total del repositorio), mas el proyector F16 que se suma al pico de memoria en inferencia multimodal.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070 Ti, RTX 4090, A10/A100/H100 para mayor throughput; con el Q4_K_M deberia caber en GPUs consumer de 8 GB en modo solo texto, y en 12 GB con margen para el `mmproj`.
- Cabe en GPU consumer: si, previsiblemente, en RTX 30/40 con >= 8-12 GB de VRAM.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli`), llama-server, integracion con el endpoint del Hub; Ollama solo mediante creacion manual de un modelo unificado (no soporta `mmproj` separado).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SoraionAI/Sora-Mint | ~9.2B | no disponible | no disponible | GGUF (Q4_K_M + mmproj F16) | Derivado de Qwen 3.5-9B, multimodal |
| Qwen 3.5-9B (base) | ~9B | no disponible | no disponible | safetensors / GGUF (segun publicacion) | Modelo base oficial; Sora-Mint es un fine-tune |
| Otros VLMs ~9B (p. ej. variantes de la familia Qwen 3.x VL) | ~9B | no disponible | no disponible | safetensors / GGUF | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de benchmarks comparativos en la informacion proporcionada, por lo que no es posible cuantificar la mejora o degradacion respecto al modelo base.

## Limitaciones y advertencias

- La model card no publica licencia, lo que impide determinar si el uso comercial esta permitido; conviene consultar con el autor antes de produccion.
- No se documenta la longitud de contexto, la composicion del dataset de entrenamiento ni el tratamiento de sesgos; se conocido el creciente riesgo de sobreajuste a dominios del base Qwen 3.5.
- Riesgo de alucinacion no evaluado: al no haber benchmarks publicados, no es posible concretar tasas de error.
- La cuantizacion Q4_K_M introduce una perdida de calidad respecto a bf16 que puede ser notable en tareas sensibles (matematicas, codigo, OCR de imagenes).
- Ollama no soporta `mmproj` separado; para usarlo en Ollama es necesario unirlo a una version bf16, con mayor consumo de memoria y sin fichero publicado en el repo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: senal de un modelo muy reciente sin validacion comunitaria.
- No se indica si el modelo ha sido evaluado en seguridad o rechazo de contenido danino; no recomendado en produccion sin pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/SoraionAI/Sora-Mint
- Unsloth (herramienta usada para fine-tuning y conversion): https://github.com/unslothai/unsloth
- Documentacion de llama.cpp para modelos multimodales (`llama-mtmd-cli`): https://github.com/ggml-org/llama.cpp
- Otros enlaces (paper, blog, demos): no disponibles en la informacion proporcionada.
