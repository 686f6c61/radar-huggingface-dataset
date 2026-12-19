# tetrisblack/Qwen4-35B-A3B-Unbound-Radiance-IQR-V4-DFlash2

## Resumen

Qwen4-35B-A3B-Unbound-Radiance-IQR-V4-DFlash2 es un contenedor cuantizado del modelo nokeepai/Qwen4-35B-A3B-Unbound v1.3, una variante "uncensored" del Qwen4-35B-A3B de Qwen, empaquetada por el usuario tetrisblack con el formato Radiance 2.6.0. Se trata de un modelo de arquitectura MoE (Mixture of Experts) con 35.000 millones de parametros totales y 3.000 millones activos, orientado a inferencia local en GPUs AMD RDNA4 (concretamente la R9700) mediante kernels `libr4d`.

El contenedor integra cuantizacion IQR-V4 (trellis de 4 bits con rotacion Hadamard de 128 puntos y GPTQ) sobre los expertos enrutados, precision mixta en el tronco (5 bits en las entradas mas anchas, int8 en el resto, E4M3 en los mixers de hiperconexion) y un drafter DFlash2 para decodificacion especulativa con `max_spec` 7. El resultado ocupa unos 39,3 GiB en 21.685 pesos, lo que permite ejecutar un modelo de 35B en una unica GPU consumer de gama alta con 32 GB de VRAM.

La relevancia actual reside en dos factores: por un lado, demuestra una receta reproducible de cuantizacion agresiva para MoE de gran tamano sin perder capacidades de vision, tool calling ni razonamiento; por otro, la variante Unbound elimina las negativas de seguridad del modelo base, lo que exige capas de moderacion propias en cualquier despliegue de cara al usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con atencion y capas DeltaNet (SSM), hiperconexiones y bloque MTP nativo (no escrito en este contenedor) |
| Parametros totales | 35B (aproximado, segun el nombre del modelo) |
| Parametros activos | 3B (aproximado, segun el nombre del modelo) |
| Longitud de contexto | Hasta 262.144 tokens en la configuracion de conversion (`--max-ctx 262144`); probado con 917.504 tokens de contexto y KV en int8 |
| Tipos de cuantizacion | IQR-V4: trellis 4 bits (gate/up) y W4NL64 (down) en expertos enrutados; trellis 5 bits GPTQ en `attn_qg` y `ssm_inz`; int8 en lineales del tronco y `lm_head`; E4M3 en mixers de hiperconexion y tabla n-gram; 10 expertos enrutados en BF16; torre de vision conservada |
| Idiomas soportados | No disponible (la model card menciona pruebas con respuestas en chino, pero no declara lista de idiomas) |
| Licencia | Apache-2.0 (con obligacion de conservar los NOTICE de Qwen4-35B-A3B-Unbound y Qwen/Qwen4-35B-A3B) |
| Formato de pesos | Contenedor `.rad` de Radiance 2.6.0 (no safetensors ni GGUF), con `container.recipe` y `SHA256SUMS` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 35B de parametros totales y 3B activos por token, combinando capas de atencion con capas DeltaNet (familia de modelos de espacio de estados) y un bloque MTP (multi-token prediction) nativo que en este contenedor no se escribe. La variante Unbound de nokeepai aplica un ajuste que elimina las negativas de seguridad del modelo original, y la version v1.3 anade un ajuste ligero de preferencias sobre el cuerpo de v1.2 con la cabeza de salida de v1.0.

El proceso de construccion de v1.3 es inusual y esta documentado en la model card: un diff por tensor contra v1.2 identifico 251 tensores BF16 modificados (cabeza de salida, todos los expertos compartidos y las proyecciones de atencion y DeltaNet); los expertos enrutados, embeddings, torre de vision y tabla n-gram PLE son identicos byte a byte a v1.2. Solo los 182 pesos que leen tensores cambiados se recuantizaron con `rad-convert --reuse <v1.2> --changed` en una R9700; los otros 21.503 se copiaron del contenedor anterior. La calibracion GPTQ reutilizo las Hessianas registradas sobre los pesos BF16 de Unbound v1.0 (no_robots, 65.536 tokens, 3.329 Gram propias por experto), no una calibracion fresca de v1.3. El drafter DFlash2 de RadixArk (rev `cb9d9b21`) se incluye para decodificacion especulativa.

## Capacidades

- Generacion de texto, razonamiento y modo de razonamiento explicito (con parametro `reasoning_effort`).
- Generacion y edicion de codigo; la model card reporta unos 457 tok/s en un benchmark de edicion de codigo sobre una R9700.
- Tool calling y function calling (verificado como "tools ok" en las comprobaciones del autor).
- Capacidades de vision conservadas (torre de vision intacta; "vision ok" en las pruebas).
- Razonamiento multi-paso y soporte de agentes mediante tool calling.
- Decodificacion especulativa con drafter DFlash2 (`max_spec` 7).
- Contexto largo: probado con 917.504 tokens y KV en int8; la conversion admite hasta 262.144 tokens.
- Multilingue: la model card menciona pruebas con respuestas en chino (1/24 respuestas no chinas con Hanzi residual), pero no se declara la lista de idiomas soportados.

## Casos de uso

- Edicion de codigo asistida en local: el modelo alcanza ~457 tok/s en un benchmark de edicion de codigo sobre una R9700, lo que lo hace adecuado para asistentes de refactorizacion y parcheo en entornos de desarrollo con GPU AMD RDNA4 y sin dependencia de la nube.
- Agentes autonomos con tool calling: al soportar function calling y razonamiento multi-paso, puede integrarse en pipelines de agentes que consultan APIs, ejecutan comandos y encadenan pasos con contexto largo (hasta 262.144 tokens configurados).
- Analisis de documentos extensos: el contexto probado de 917.504 tokens con KV en int8 permite procesar libros, expedientes o repositorios completos en una sola pasada sin troceado agresivo.
- Inferencia multimodal sobre imagenes: la torre de vision se conserva, por lo que puede usarse para descripcion de imagenes, extraccion de informacion de capturas o diagramas y preguntas visuales en local.
- Despliegue en estaciones de trabajo con GPU consumer: al ocupar ~39,3 GiB en un unico contenedor `.rad`, encaja en GPUs de 32 GB o superiores (R9700, RTX 5090) para prototipado y desarrollo sin servidor dedicado.
- Investigacion sobre cuantizacion de MoE: el contenedor y su `container.recipe` sirven como referencia reproducible para estudiar el impacto de IQR-V4, la rotacion Hadamard y la reutilizacion de Hessianas en modelos MoE grandes.
- Generacion creativa sin filtros: la variante Unbound responde a instrucciones que el Qwen4 stock rechaza, util para escritura de ficcion o guiones con contenido sensible siempre que se aplique moderacion propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las unicas metricas reportadas por el autor son comprobaciones internas sobre una R9700:

| Prueba | Resultado |
|---|---|
| Contexto probado | 917.504 tokens con KV en int8 |
| Modos verificados | Texto plano, razonamiento, tools y vision: ok |
| Sonda de hechos corta | 20/20 greedy y 20/20 con muestreo |
| Benchmark de edicion de codigo | ~457 tok/s |
| Respuestas con Hanzi residual | 1/24 respuestas no chinas (2 caracteres) |

## Requisitos de hardware

- VRAM estimada: ~39,3 GiB para el contenedor completo (21.685 pesos), segun la model card.
- GPU recomendadas: AMD Radeon R9700 (RDNA4, 32 GB) es la plataforma de referencia y la unica con kernels `libr4d` documentados; el autor realizo todas las comprobaciones en una unica R9700.
- GPU consumer: si cabe en GPUs de 32 GB o mas (R9700, RTX 5090); no cabe en GPUs de 24 GB sin reducir contexto o precision.
- Opciones de despliegue: runtime Radiance 2.6.0 con `rad-convert` y kernels `libr4d` para RDNA4; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en el formato `.rad`.
- Latencia y throughput: ~457 tok/s en un benchmark de edicion de codigo sobre una R9700; no se reportan latencias por peticion ni throughput en generacion abierta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-Radiance-IQR-V4-DFlash2 | 35B totales / 3B activos | Hasta 262.144 configurado; 917.504 probado | ~457 tok/s en edicion de codigo (R9700); sin benchmarks publicos | Apache-2.0 | Contenedor `.rad` en HF |
| nokeepai/Qwen4-35B-A3B-Unbound (base) | 35B totales / 3B activos | No disponible | No disponible | Apache-2.0 (segun el contenedor derivado) | Pesos BF16 en HF |
| Qwen/Qwen4-35B-A3B (original) | 35B totales / 3B activos | No disponible | No disponible | Apache-2.0 (segun NOTICE) | Pesos originales en HF |
| RadixArk/Qwen4-35B-A3B-Dflash2 (drafter) | No disponible | No disponible | No disponible | No disponible | Drafter en HF |

## Limitaciones y advertencias

- Modelo "uncensored": segun el aviso de seguridad del modelo base, Unbound sigue instrucciones daninas que el Qwen4-35B-A3B stock rechaza; no debe exponerse a usuarios finales sin una capa de moderacion propia.
- Riesgo de encuadre politico: con `reasoning_effort` en `none` puede recurrir a encuadre de la RPC en la cuestion de Taiwan; la model card recomienda usar `low`.
- Residuos de idioma: 1 de cada 24 respuestas no chinas contuvo caracteres Hanzi residuales (2 caracteres) en las pruebas del autor.
- Calibracion GPTQ heredada: las Hessianas provienen de Unbound v1.0 BF16, no de una calibracion fresca de v1.3, lo que puede introducir desviaciones en los tensores recuantizados.
- Formato propietario: el contenedor `.rad` solo es consumible con el runtime Radiance 2.6.0 y kernels `libr4d` para RDNA4; no hay conversion documentada a GGUF ni soporte en vLLM, llama.cpp u Ollama.
- Contexto y memoria: el contexto probado de 917.504 tokens requiere KV en int8 y una GPU de 32 GB o mas; en hardware menor habra que reducir contexto.
- Licencia: Apache-2.0 permite uso comercial, pero obliga a conservar los NOTICE de Qwen4-35B-A3B-Unbound y Qwen/Qwen4-35B-A3B.
- Sin benchmarks publicos: no hay evaluaciones estandar (MMLU, HumanEval, GSM8K) que permitan comparar objetivamente con el modelo base ni con alternativas.
- Bloque MTP nativo no escrito: se pierde la prediccion multi-token nativa y se depende del drafter DFlash2 para la decodificacion especulativa.

## Enlaces

- Hugging Face: https://huggingface.co/tetrisblack/Qwen4-35B-A3B-Unbound-Radiance-IQR-V4-DFlash2
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Runtime Radiance: https://codeberg.org/StillDeadcode/radiance
