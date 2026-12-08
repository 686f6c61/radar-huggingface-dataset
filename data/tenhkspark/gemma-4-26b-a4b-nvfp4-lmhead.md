# tenhkspark/gemma-4-26B-A4B-NVFP4-lmhead

## Resumen

Gemma 4 26B A4B NVFP4 lmhead es un checkpoint derivado del modelo Gemma 4 26B A4B de Google, cuantizado en NVFP4 (formato de punto flotante de 4 bits de NVIDIA) mediante ModelOpt y publicado por el usuario tenhkspark. El autor parte de la cuantizacion oficial de NVIDIA (`nvidia/Gemma-4-26B-A4B-NVFP4`) y la re-guarda con `tie_word_embeddings=false`, incorporando una cabeza de salida (`lm_head.weight`) cuantizada por separado en NVFP4. El resultado pesa 19,2 GB y ocupa 17,08 GiB en GPU.

La relevancia de esta variante reside en su configuracion de servicio: la version v2 amplia la ventana de contexto de 32.768 a 262.144 tokens y mejora los tiempos de primera respuesta (6,1 s con un prompt de 32k frente a 12,4 s en v1; 56 s con 128k y 182 s con 250k). Ademas, el throughput de decodificacion aumenta en todos los perfiles medidos, con hasta 850 tok/s en chat japones a concurrencia 32. El modelo esta pensado para despliegue en vLLM mediante una imagen Docker propia y un script de servicio con perfiles de configuracion.

La ficha tecnica disponible es limitada: el autor no detalla la arquitectura interna, los datos de entrenamiento ni resultados de benchmarks estandar. La informacion se centra en el proceso de cuantizacion, la configuracion de inferencia y las metricas de latencia y throughput del servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4, transformer; detalles no publicados en la informacion disponible) |
| Parametros totales | 14.386.941.232 (segun safetensors); el nombre del modelo indica 26B-A4B, discrepancia no aclarada en la model card |
| Parametros activos | no disponible (el sufijo A4B sugiere arquitectura MoE con aproximadamente 4B activos, pero no se confirma) |
| Longitud de contexto | 262.144 tokens (v2); 32.768 en v1 y en el perfil balanced del router |
| Tipos de cuantizacion | NVFP4 (4 bits, ModelOpt); pesos y lm_head cuantizados por separado |
| Idiomas soportados | japones (tag `ja`); el modelo base es multilingue pero no se detalla la cobertura |
| Licencia | Apache 2.0 para el checkpoint derivado; el uso del modelo esta sujeto a los Gemma Terms of Use |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base Gemma 4 26B A4B en la documentacion proporcionada. El nombre sugiere una arquitectura de mezcla de expertos (MoE) con aproximadamente 26.000 millones de parametros totales y 4.000 millones activos, pero la model card no lo confirma ni detalla el numero de expertos, la funcion de enrutamiento o el tipo de atencion.

El proceso de creacion de este checkpoint consiste en tomar la cuantizacion NVFP4 de NVIDIA (realizada con ModelOpt sobre `google/gemma-4-26B-A4B-it`), re-guardarla con los embeddings de entrada y salida desacoplados (`tie_word_embeddings=false`) y cuantizar el `lm_head.weight` de forma independiente en NVFP4. No se ha realizado entrenamiento adicional: los pesos son los de la cuantizacion de NVIDIA. La model card indica que la calidad se mantiene en paridad con la version anterior (82,4% en un benchmark propio de 125 preguntas, frente a 82,4% de v1). El autor menciona que GLM-5.3 y GLM-5.3-Flash de Z.ai asistieron en el analisis, los conjuntos de prueba y la documentacion.

## Capacidades

- Generacion de texto y conversacion multi-turno, con soporte de plantilla de chat (`chat_template.jinja`) y modo de razonamiento configurable mediante `enable_thinking`.
- Razonamiento con control de esfuerzo: parametros `reasoning_effort` y `thinking_token_budget` para limitar la longitud del razonamiento.
- Tool calling y function calling, con un perfil de decodificacion medido especificamente (61,4 tok/s a concurrencia 1 y 272 tok/s a concurrencia 32).
- Procesamiento de documentos largos gracias a la ventana de 262.144 tokens, con un perfil de decodificacion dedicado (38,0 tok/s a concurrencia 1 y 448 tok/s a concurrencia 32).
- Generacion de codigo, con throughput medido de 69,5 tok/s a concurrencia 1 y 725 tok/s a concurrencia 32.
- Decodificacion especulativa mediante MTP (multi-token prediction), configurable con `GEMMA4_MTP=2` (por defecto) o `GEMMA4_MTP=8`.
- Capacidad multilingue: la model card incluye documentacion en ingles, japones, coreano y chino, y mide el rendimiento en chat japones; el tag de idioma oficial es `ja`.
- Servicio compatible con la API de OpenAI (`/v1/chat/completions`) en el puerto 8890, con enrutador opcional para varios nodos.

## Casos de uso

- Atencion al cliente automatizada en japones: el modelo permite conversaciones multi-turno con contexto de hasta 262.144 tokens, suficiente para incorporar historiales largos o documentacion de producto, y su throughput de 850 tok/s a concurrencia 32 en chat japones lo hace viable para volumen alto.
- Extraccion estructurada y relleno de plantillas: con `GEMMA4_MTP=8` el modelo alcanza unos 100 tok/s en un solo flujo y 934 tok/s a concurrencia 32 sobre 270 prompts distintos, lo que lo hace adecuado para pipelines de extraccion de datos y generacion de resumenes de logs.
- Generacion de codigo en produccion: el perfil de codigo rinde 69,5 tok/s en un solo flujo y 725 tok/s a concurrencia 32, y el soporte de tool calling permite integrarlo en asistentes de IDE o pipelines de CI/CD que invoquen herramientas externas.
- Procesamiento de documentos largos: con 262.144 tokens de contexto y un tiempo de primera respuesta de 56 s para un prompt de 128k, el modelo puede resumir, clasificar o responder preguntas sobre contratos, informes o expedientes extensos en una sola pasada.
- Despliegue en infraestructura con GPU de memoria limitada: al ocupar 17,08 GiB en GPU, el modelo cabe en aceleradores de 24 GB o superiores, lo que facilita su servicio en nodos de gama media con vLLM.
- Enrutamiento multi-nodo: el enrutador incluido (`tools/router.py`) con limite de 32.768 tokens en el perfil balanced permite distribuir peticiones entre varias instancias para escalar horizontalmente.
- Asistentes con control de verbosidad: los parametros de prompt de sistema, `max_tokens`, `enable_thinking` y los limites de razonamiento permiten ajustar la longitud de las respuestas, util en interfaces conversacionales donde se requiere concision.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros). Solo se reporta un benchmark propio de 125 preguntas y metricas de servicio.

| Metrica | v1 | v2 (MTP=2) | v2 (MTP=8) |
|---|---|---|---|
| Benchmark propio, 125 preguntas | 82,4% | 82,4% | 83,2% (frente a 84,0% de referencia) |
| Tiempo a primer token, prompt 32k | 12,4 s | 6,1 s | no disponible |
| Tiempo a primer token, prompt 128k | no soportado | 56 s | no disponible |
| Tiempo a primer token, prompt 250k | no soportado | 182 s | no disponible |
| Decodificacion, chat japones, tok/s (conc. 1 / 32) | 45,9 / 616 | 62,9 / 850 | 48,9 / no disponible |
| Decodificacion, codigo, tok/s (conc. 1 / 32) | 67,8 / 644 | 69,5 / 725 | 8-10% inferior a conc. 8 y 32 |
| Decodificacion, tool calling, tok/s (conc. 1 / 32) | 54,6 / 193 | 61,4 / 272 | no disponible |
| Decodificacion, documentos largos, tok/s (conc. 1 / 32) | 29,1 / 152 | 38,0 / 448 | no disponible |
| Tiempo a primer token, prompts 2k / 8k / 30k (perfil balanced) | 0,32 s / 1,57 s / 12,3 s | igual que v1 | no disponible |

Prueba de estabilidad: 15 minutos con 32 peticiones cortas y 4 largas (hasta 131k) concurrentes a traves del enrutador, con 0 errores y 0 timeouts. Arranque en frio de aproximadamente 4 minutos.

## Requisitos de hardware

- VRAM estimada: 17,08 GiB en GPU para los pesos en NVFP4, segun la model card.
- GPU recomendadas: no se especifican modelos concretos; por huella de memoria, el modelo cabe en GPU de 24 GB o mas (por ejemplo, RTX 4090, L4, A10G, L40S, A100, H100). No se confirma compatibilidad con GPU de consumo inferior a 24 GB.
- GPU de consumo: viable en RTX 4090 (24 GB) segun la huella declarada, aunque no se aportan mediciones en esa GPU.
- Opciones de despliegue: vLLM mediante la imagen Docker `tenhkspark/gemma-4-v2:v2`, con el script `gemma4-v2-serve.sh` y ficheros de entorno `gemma4-v2-balanced.env` (por defecto) o `gemma4-v2-prefill-first.env` (prompts largos). Servidor en el puerto 8890 con API compatible con OpenAI. Enrutador opcional en el puerto 8899.
- Latencia y throughput: tiempo a primer token de 0,32 s (2k), 1,57 s (8k), 12,3 s (30k), 6,1 s (32k), 56 s (128k) y 182 s (250k) en el perfil prefill-first. Throughput de decodificacion entre 38,0 y 69,5 tok/s a concurrencia 1 segun carga, y entre 272 y 850 tok/s a concurrencia 32.
- Nota de configuracion: mantener `GEMMA4_PREFIX_CACHE=0` en los perfiles balanced.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tenhkspark/gemma-4-26B-A4B-NVFP4-lmhead | 14,39B (segun safetensors) | 262.144 | NVFP4 | Apache 2.0 (sujeto a Gemma Terms) | Hugging Face, 37 descargas |
| nvidia/Gemma-4-26B-A4B-NVFP4 | no disponible | no disponible | NVFP4 | sujeta a Gemma Terms | Hugging Face (modelo base de la cuantizacion) |
| google/gemma-4-26B-A4B-it | no disponible | no disponible | pesos originales (precision no indicada) | Gemma Terms of Use | Hugging Face (modelo base) |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa mas alla de la configuracion de cuantizacion y contexto.

## Limitaciones y advertencias

- No se han publicado datos sobre sesgos del modelo base ni sobre como la cuantizacion NVFP4 afecta a ellos.
- Riesgo de alucinacion inherente a los modelos de lenguaje; la model card no aporta evaluaciones especificas de factualidad.
- El modelo es verboso por defecto; requiere ajustes en la peticion (prompt de sistema, `max_tokens`, `enable_thinking`, limites de razonamiento) para respuestas concisas.
- La cobertura multilingue no esta documentada; el unico idioma declarado es el japones, aunque el modelo base es multilingue.
- Discrepancia entre el nombre del modelo (26B-A4B) y el recuento de parametros de safetensors (14,39B); no se aclara en la model card.
- El uso comercial esta sujeto a los Gemma Terms of Use y a su politica de usos prohibidos, ademas de la licencia Apache 2.0 del checkpoint derivado.
- El checkpoint depende de una configuracion de servicio especifica (imagen Docker, script y ficheros de entorno del autor); no se documenta su uso con otras herramientas como llama.cpp u Ollama.
- El limite de contexto del perfil balanced del enrutador es de 32.768 tokens, inferior a la ventana maxima de 262.144; para prompts largos hay que usar el perfil prefill-first.
- El rendimiento medido corresponde a la configuracion de hardware del autor, no especificada; los valores pueden no reproducirse en otros entornos.
- La cuantizacion a 4 bits puede degradar tareas sensibles a precision numerica; no se aportan evaluaciones por tarea.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tenhkspark/gemma-4-26B-A4B-NVFP4-lmhead
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Cuantizacion de NVIDIA: https://huggingface.co/nvidia/Gemma-4-26B-A4B-NVFP4
- Repositorio de configuracion de servicio: https://github.com/tenhkspark/gemma4-spark
- Imagen Docker: https://hub.docker.com/r/tenhkspark/gemma-4-v2
