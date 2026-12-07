# Synchopate/Qwen4-35B-A3B-MaxQ-Abliterated-NoEngram-GGUF

## Resumen

Synchopate/Qwen4-35B-A3B-MaxQ-Abliterated-NoEngram es una cuantización GGUF del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario Synchopate. Se trata de una variante "abliterated" (atenuación de la dirección de rechazo) y "uncensored", orientada a investigación, red-teaming autorizado y experimentación local. El modelo base cuenta con 35.896.231.808 parámetros reales según los safetensors publicados, aunque la nomenclatura A3B sugiere una arquitectura de mezcla de expertos con aproximadamente 3.000 millones de parámetros activos por token.

La particularidad de esta publicación es que se distribuye en formato "trunk-only": se ha eliminado el tensor `per_layer_token_embd.weight` (la tabla n-gram de tipo PLE, con forma `[128, 160003584]`) del archivo GGUF. Esto obliga al usuario a emparejar el modelo con una tabla n-gram externa mediante el flag `--ple` de llama.cpp. El objetivo es desacoplar el tronco del modelo de la tabla n-gram, que puede pesar entre 5,76 GB y 40,96 GB según la cuantización, y permitir combinaciones libres.

El repositorio ocupa 71,0 GB e incluye tres builds trunk-only: Q8-Smart (38,23 GB), MaxQ-32GB (21,13 GB) y MaxQ-16GB (11,67 GB). La licencia es Apache 2.0, heredada del modelo base, y los pesos están en formato GGUF con 911 tensores y `max_type <= 42`, incluyendo el módulo NextN MTP horneado en `blk.40`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE, segun nomenclatura A3B del modelo base); incluye modulo NextN MTP en `blk.40` |
| Parametros totales | 35.896.231.808 |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, sin confirmacion en la informacion proporcionada) |
| Longitud de contexto | 32.768 tokens en los comandos de ejemplo (`-c 32768`); contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | Q8_0 (Q8-Smart), Q6_K (MaxQ-32GB), ggml estandar tipo 22 (MaxQ-16GB); tablas n-gram externas en BF16, Q8_0, MXFP4 y SignedQ2_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (911 tensores, `max_type <= 42`), trunk-only sin `per_layer_token_embd.weight` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con aproximadamente 35.900 millones de parametros totales. La variante aqui publicada incorpora un modulo NextN de prediccion multi-token (MTP) horneado en el tensor `blk.40`, lo que habilita decodificacion especulativa nativa. Ademas, el modelo depende de una tabla n-gram externa de tipo PLE (`per_layer_token_embd.weight`, forma `[128, 160003584]`) que se carga mediante el flag `--ple` de llama.cpp y que actua como memoria asociativa de n-gramas por capa.

El proceso de abliteracion se aplico sobre los pesos BF16 exactos antes de la cuantizacion. Se utilizo una base ortogonal de rango 3 que preserva la norma de columna, bilingue, derivada del modelo yanauto/Qwen4-35B-A3B-Heretic, aplicada en las capas 8 a 33 con `alpha_shared = 0.0`. Posteriormente se aplico una cuantizacion MaxQ calibrada por importancia. El autor declara que los 911 tensores del tronco son 100% identicos bit a bit a los de su repositorio hermano de archivo unico, con la unica diferencia de la eliminacion de la tabla n-gram.

## Capacidades

- Generacion de texto conversacional en formato multi-turno, con pipeline declarado como "conversational".
- Razonamiento y respuesta a instrucciones heredados del modelo base Qwen4-35B-A3B.
- Decodificacion especulativa mediante el modulo NextN MTP horneado, con el tipo `routecrack2` en llama-modchip.
- Soporte de tabla n-gram externa (`--ple`) para memoria asociativa de n-gramas por capa, con cuatro cuantizaciones disponibles.
- Soporte opcional de vision mediante archivos `mmproj` (`mmproj-Qwen4-35B-A3B-BF16.gguf` y `mmproj-Qwen4-35B-A3B-F16.gguf`) del repositorio Synchopate/Qwen4-35B-A3B-MaxQ-GGUF.
- Inferencia en CPU pura mediante llama-modchip v3.4.0 con RouteCrack 2.0 y SealKV (`--sealkv k4v2`).
- Comportamiento "uncensored" por la atenuacion de la direccion de rechazo (abliteration), orientado a red-teaming y escritura creativa.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Red-teaming autorizado y evaluacion de robustez: la atenuacion de rechazo permite sondear comportamientos del modelo base sin la capa de negativa, util para auditar sesgos y alineamiento en entornos controlados.
- Escritura creativa sin restricciones: el caracter uncensored facilita la generacion de ficcion con tematicas sensibles, manteniendo el usuario la responsabilidad sobre el contenido.
- Investigacion sobre abliteration: al publicarse la base ortogonal de rango 3 y el metodo de aplicacion (capas 8 a 33, `alpha_shared = 0.0`), sirve como referencia reproducible para estudiar el efecto de la edicion de direcciones de rechazo.
- Despliegue en CPU sin GPU: con llama-modchip v3.4.0 y AVX-512, el build MaxQ-16GB (11,67 GB) permite servir el modelo en equipos sin acelerador, usando `-t 15` hilos y SealKV para reducir memoria KV.
- Inferencia en estaciones de 32 GB de RAM o 24 GB de VRAM: el build MaxQ-32GB (21,13 GB) mas una tabla n-gram MXFP4 (10,88 GB) o SignedQ2_0 (5,76 GB) cabe en ese perfil de hardware.
- Servicio de chat con contexto largo: con `-c 32768`, `-fa on` y KV cache en q8_0 (`-ctk q8_0 -ctv q8_0`), adecuado para conversaciones multi-turno extensas.
- Experimentacion con decodificacion especulativa: el modulo NextN MTP y el tipo `routecrack2` permiten medir aceleraciones en generacion frente a decodificacion autoregresiva estandar.
- Prototipado multimodal opcional: cargando el `mmproj` correspondiente se anade procesamiento de imagen sobre el mismo tronco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor remite a los numeros certificados de PPL, MMLU-300, 10K NIAH y 10/10 refusal-probe al repositorio hermano Synchopate/Qwen4-35B-A3B-MaxQ-Abliterated-GGUF, pero dichos valores no se incluyen en la informacion proporcionada.

## Requisitos de hardware

- VRAM/RAM para inferencia segun build: Q8-Smart 38,23 GB en disco (35,61 GiB); MaxQ-32GB 21,13 GB (19,68 GiB); MaxQ-16GB 11,67 GB (10,87 GiB). A estos hay que sumar la tabla n-gram externa: BF16 40,96 GB, Q8_0 21,76 GB, MXFP4 10,88 GB o SignedQ2_0 5,76 GB.
- Perfil minimo: 16 GB de RAM o 12 GB o mas de VRAM con el build MaxQ-16GB y tabla SignedQ2_0.
- Perfil recomendado: 32 GB de RAM o 24 GB de VRAM con el build MaxQ-32GB y tabla MXFP4 o SignedQ2_0.
- Perfil insignia: 64 GB de RAM o VRAM alta con el build Q8-Smart y tabla BF16 o Q8_0.
- GPU: no se especifican modelos concretos (A100, H100, RTX 4090) en la informacion proporcionada; los comandos de ejemplo apuntan a inferencia en CPU con llama-modchip.
- Opciones de despliegue: llama.cpp stock b12981 o superior con flag `--ple`; llama-modchip v3.4.0 (binario `llama-server-modchip-linux-x86_64-avx512`) para CPU pura con RouteCrack 2.0 y SealKV. El tag `endpoints_compatible` sugiere compatibilidad con endpoints, pero no se detalla.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Synchopate/Qwen4-35B-A3B-MaxQ-Abliterated-NoEngram | 35.896.231.808 | 32.768 (en ejemplos) | GGUF trunk-only | Apache 2.0 | Requiere tabla `--ple` externa |
| Synchopate/Qwen4-35B-A3B-MaxQ-Abliterated-GGUF | 35.896.231.808 (mismo tronco) | no disponible | GGUF archivo unico | Apache 2.0 | Incluye tabla n-gram embebida; 1-click en LM Studio/Ollama |
| yanauto/Qwen4-35B-A3B-Heretic | 35.896.231.808 (base) | no disponible | no disponible | no disponible | Fuente de la base ortogonal de abliteration |
| Qwen/Qwen4-35B-A3B | 35.896.231.808 | no disponible | safetensors | Apache 2.0 | Modelo base sin abliterar |

## Limitaciones y advertencias

- El modelo ha sido sometido a abliteration, lo que elimina o atenua los mecanismos de rechazo; no es adecuado para despliegues de produccion sin guardrails adicionales.
- El autor declara explicitamente que el usuario es el unico responsable de las salidas y de aplicar salvaguardas si se despliega en produccion.
- Requiere una tabla n-gram externa compatible (`per_layer_token_embd.weight`, forma `[128, 160003584]`); sin ella el modelo no funciona correctamente. El flag `--ple` es obligatorio.
- El repositorio no incluye la tabla n-gram, por lo que el tamano real en disco es mayor que el de los archivos GGUF listados.
- Riesgo de alucinacion inherente al modelo base; no se publican metricas de fidelidad en la informacion disponible.
- Idiomas soportados no disponibles en la informacion proporcionada.
- Los benchmarks de rendimiento no estan incluidos en este repositorio; hay que consultar el repositorio hermano.
- La licencia Apache 2.0 permite uso comercial, pero el caracter uncensored puede entrar en conflicto con politicas de plataformas o normativa local.
- El tag `endpoints_compatible` no viene acompanado de documentacion sobre que endpoints o APIs concretas soporta.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Synchopate/Qwen4-35B-A3B-MaxQ-Abliterated-NoEngram-GGUF
- Repositorio hermano archivo unico: https://huggingface.co/Synchopate/Qwen4-35B-A3B-MaxQ-Abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Base de abliteration: https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic
- Tablas n-gram BF16/Q8_0: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF/tree/main/ngram
- Tablas n-gram MXFP4/SignedQ2_0 y mmproj: https://huggingface.co/Synchopate/Qwen4-35B-A3B-MaxQ-GGUF
