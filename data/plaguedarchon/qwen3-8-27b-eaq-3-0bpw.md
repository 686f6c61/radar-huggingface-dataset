# PlaguedArchon/Qwen3.8-27B-EAQ-3.0bpw

## Resumen

Qwen3.8-27B-EAQ-3.0bpw es una cuantizacion a 3,0 bits por peso del modelo Qwen3.8-27B, publicada por el usuario PlaguedArchon en Hugging Face. No se trata de un modelo nuevo, sino de un empaquetado del modelo base de Qwen con el formato de contenedor EAQ (basado en el trellis de EXL3), construido con el cuantizador XPU de TensorFold sobre una GPU Intel Arc Pro B70. El pack es solo de texto: la torre de vision no esta incluida.

El modelo base Qwen3.8-27B es un transformer denso de 27 mil millones de parametros de la familia Qwen3, distribuido bajo licencia Apache 2.0. Esta cuantizacion reduce el peso del repositorio a unos 12,4 GB (8 shards, aproximadamente 11,4 GB de pesos), lo que permite ejecutar un modelo de 27B en hardware con recursos limitados, en particular en GPUs Intel Arc mediante el runtime XPU de TensorFold.

La relevancia de esta ficha es doble: por un lado, documenta una alternativa de cuantizacion de muy bajo bitrate para un modelo grande; por otro, expone un ecosistema incipiente (formato EAQ, lector openEaq, kernels XPU) que aun no cuenta con adopcion amplia fuera del entorno del autor. La calidad se reporta mediante divergencia KL frente a la referencia bf16 del propio dispositivo, no frente a un oraculo fp64.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3.8-27B); cuantizacion trellis EXL3 en contenedor EAQ |
| Parametros totales | 27B (modelo base) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 3,0 bits por peso en el cuerpo (64 capas, 6 mitades, 400 tensores trellis); lm_head a 4 bits (8 mitades); capas densas en dtype de origen |
| Idiomas soportados | en (segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en 8 shards con contenedor EAQ (manifest, quant_report, marcador de commit) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 27B parametros. Esta publicacion no entrena ni afina el modelo: re-codifica los pesos bf16 originales de Qwen3.8-27B (las 64 capas mas la cabeza) mediante el encoder EXL3 Viterbi, con contrato `exl3-enc/v1: q12 u32-rebased inf=0xFFFFFFFF clamp=4.0`, ejecutado sobre kernel XPU en una Intel Arc Pro B70 con 32.656 MiB fisicos (unos 30,3 GiB utiles). No se uso hardware NVIDIA en el proceso.

La calibracion empleo 204.800 token ids (100 filas de 2048 tokens, con hash de corpus `c4c8b035…`). Se aplico LDLQ con lambda 0,025 y semilla 224. El pack incluye un `eaq_manifest.json` con bits y mitades por parte, mapa de shards, nombres de tensores y hashes; un `quant_report.json` con el informe por parte (401 partes, 212.226 bytes); y un marcador `EAQ_COMPLETE.json` escrito en ultimo lugar que liga el hash del manifest. La certificacion del lector (`openEaq` con admision `loadExl3`) verifica tabla completa, 496 proyecciones y presencia de cabeza y embedding; ademas rechaza shards manipulados (`ShardHashMismatch`), shards enlazados simbolicamente (`ShardOutside`) y valida el hash del manifest mediante el marcador de commit.

## Capacidades

- Generacion de texto en ingles, heredada del modelo base Qwen3.8-27B.
- Razonamiento y respuesta a instrucciones del modelo base (no se documentan modos especiales en el pack).
- Generacion de codigo, dado que el modelo base es un LLM generalista; la evaluacion del pack incluye filas de codigo (fuentes Zig y OpenCL del arbol del autor).
- Capacidades multilingues limitadas al ingles segun la model card del pack.
- No incluye vision: la torre visual del modelo base no esta empaquetada.
- No se documenta soporte de tool calling, function calling ni comportamiento agentico especifico en la informacion disponible.
- No se documenta modo thinking ni etiquetas think en el pack.

## Casos de uso

- Despliegue de un LLM de 27B en GPUs Intel Arc: el pack esta pensado para el runner XPU de TensorFold (`xpu-qwen27 <PACK> <ids> <N>`), lo que permite servir el modelo en hardware Intel sin pasar por CUDA.
- Investigacion de cuantizacion de bajo bitrate: sirve como referencia reproducible de un esquema trellis a 3,0 bpw con informe de calidad por dominio (logs, texto, codigo, aleatorio) y comparacion contra EXL3 3,5 bpw, EXL3 2,0 bpw y GPTQ 4-bit.
- Evaluacion de formatos de contenedor: util para probar el lector `openEaq`, la ruta de decodificacion EXL3 (`forward_exl3.zig`) y los mecanismos de admision y rechazo por hash.
- Generacion de codigo en entornos con VRAM ajustada: el tamano de 11,4 GB de pesos permite cargar el modelo en GPUs de 16-24 GB, aunque el rendimiento real dependera del backend.
- Prototipado de asistentes de texto en ingles: al conservar el comportamiento del modelo base, puede usarse para tareas de redaccion, resumen y Q&A en ingles sobre hardware Intel.
- Docencia y experimentacion con cuantizacion: el repositorio incluye manifiesto, informe por parte y pruebas de dispositivo (`zig build xpu-qwen27-tests`), lo que facilita reproducir el proceso y auditar la integridad del pack.

## Benchmarks y rendimiento

La model card reporta calidad como divergencia KL (reference || pack) en nats, con log-sum-exp en fp64, sobre 64 filas x 2048 posiciones. La referencia es el forward bf16 del propio dispositivo a traves de la misma ruta de serving XPU (fp16 entre kernels, fp32 dentro), no un forward fp64.

| Metrica | EAQ 3.0 bpw | EXL3 3.5 bpw | EXL3 2.0 bpw | GPTQ 4-bit (g128) |
|---|---|---|---|---|
| KL logs | 0,2414 | 0,2560 | 0,6595 | 0,3911 |
| KL texto | 0,0449 | 0,0380 | 0,2096 | 0,0844 |
| KL codigo | 0,0331 | 0,0280 | 0,1821 | 0,0589 |
| KL aleatorio | 0,0312 | 0,0104 | 0,1181 | 0,0373 |
| KL natural (48 filas) | 0,1065 | 0,1074 | 0,3504 | 0,1782 |
| Top-1 (argmax) | 0,921 | 0,922 | 0,826 | 0,883 |

El error estandar por fila del pack EAQ es 0,0089 (logs), 0,0030 (texto), 0,0025 (codigo) y 0,0030 para la media natural de 48 filas. En comparacion pareada sobre las 48 filas naturales, EAQ 3.0 y EXL3 3,5 son indistinguibles (diferencia media -0,0009 +- 0,0025 nats; IC 95% [-0,0058, +0,0040]; McNemar chi2 3,74). Frente a GPTQ 4-bit, EAQ mejora 0,0717 nats (23 se; IC [-0,078, -0,066]; McNemar 1252,7) en todos los dominios; frente a EXL3 2.0 mejora 0,244 nats. Incluyendo las filas aleatorias, EXL3 3,5 lidera por 0,0045 nats (2,4 se), debido a que el KL aleatorio de EAQ (0,0312) es claramente peor que el de EXL3 3,5 (0,0104).

La precision de siguiente token en las filas naturales es 65,66% para este pack, 65,77% para EXL3 3,5, 64,86% para EXL3 2,0 y 64,95% para GPTQ, frente al 65,87% de la referencia. El gate de calidad preregistrado (media <= 0,05, top-1 >= 95%, p99 <= 1,0) no lo cumplio ningun pack en la evaluacion de 16 filas de logs; se reregistro a posteriori y las cifras anteriores son valores medidos, no una declaracion de superacion.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos del pack ocupan unos 11,4 GB en 8 shards; el repositorio completo pesa 12,4 GB. A ello hay que sumar cache KV y buffers de activacion, no cuantificados en la informacion disponible.
- GPU recomendadas: Intel Arc Pro B70 (32.656 MiB fisicos, ~30,3 GiB utiles) es el hardware de referencia del autor. No se documenta compatibilidad con GPUs NVIDIA ni AMD.
- Cabe en GPU de consumo: el tamano de pesos (11,4 GB) es compatible con GPUs de 16 GB o mas, pero el unico backend documentado es el runner XPU de TensorFold; no se confirma funcionamiento en GPUs de consumo.
- Opciones de despliegue: runner XPU de TensorFold (`xpu-qwen27 <PACK> <ids> <N>`); lectura via `openEaq` y decodificacion via `forward_exl3.zig`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / bitrate | Licencia | Calidad reportada |
|---|---|---|---|---|---|
| Qwen3.8-27B-EAQ-3.0bpw (este pack) | 27B | no disponible | EAQ / EXL3 trellis, 3,0 bpw | apache-2.0 | KL natural 0,1065; top-1 0,921 |
| Qwen3.8-27B EXL3 3,5 bpw (stock) | 27B | no disponible | EXL3 trellis, 3,5 bpw | apache-2.0 (modelo base) | KL natural 0,1074; top-1 0,922 |
| Qwen3.8-27B EXL3 2,0 bpw (stock) | 27B | no disponible | EXL3 trellis, 2,0 bpw | apache-2.0 (modelo base) | KL natural 0,3504; top-1 0,826 |
| Qwen3.8-27B GPTQ 4-bit (g128) | 27B | no disponible | GPTQ 4-bit, grupo 128 | apache-2.0 (modelo base) | KL natural 0,1782; top-1 0,883 |

## Limitaciones y advertencias

- Solo texto: la torre de vision del modelo base no esta incluida en el pack.
- Idioma: la model card declara unicamente ingles; el rendimiento en otros idiomas no esta documentado.
- La evaluacion de calidad usa como referencia el forward bf16 del propio dispositivo, no un oraculo fp64; la fila de vigilancia 0 presenta una excepcion divulgada en el sidecar (acuerdo de muestra 0,8906 y comprobacion en dispositivo peor superada; cuota de casi-empates 0,1429).
- Las filas de logs de boilerplate (0/4/6) llevan un KL tres veces superior al titular en todos los packs, y las medias por dominio las incluyen.
- El pack GPTQ comparado usa una calibracion distinta (la de ExLlamaV3) y su cuerpo es 4-bit grupo 128 con lm_head afin 4/64; la diferencia de tamano refleja en parte que cada pack deja denso.
- El gate de calidad preregistrado no se cumplio y se reregistro a posteriori; las cifras son medidas, no una certificacion de superacion.
- El KL en filas aleatorias es claramente peor que el de EXL3 3,5 (0,0312 frente a 0,0104).
- No se reporta delta-NLL por token con teacher forcing.
- Dependencia de un ecosistema poco extendido: el formato EAQ, el lector `openEaq` y los kernels XPU son implementaciones de TensorFold; no hay soporte documentado en vLLM, llama.cpp u otros runtimes habituales.
- Restricciones de licencia: el pack y el modelo base son Apache 2.0, lo que permite uso comercial; las atribuciones a EXL3/ExLlamaV3 (MIT, Turboderp) deben conservarse.
- Riesgo de alucinacion y sesgos: inherentes al modelo base Qwen3.8-27B; no se documentan evaluaciones de sesgo especificas para este pack.

## Enlaces

- Hugging Face: https://huggingface.co/PlaguedArchon/Qwen3.8-27B-EAQ-3.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- EXL3 / ExLlamaV3 (Turboderp, MIT): no disponible en la informacion proporcionada
- TensorFold (cuantizador XPU y runner): no disponible en la informacion proporcionada
- Paper o blog del formato EAQ: no disponible en la informacion proporcionada
