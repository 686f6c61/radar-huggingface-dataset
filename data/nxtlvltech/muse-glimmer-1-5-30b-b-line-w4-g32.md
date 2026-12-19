# nxtlvltech/Muse-Glimmer-1.5-30B-B-Line-W4-g32

## Resumen

Muse-Glimmer-1.5-30B-B-Line-W4-g32 es un paquete de cuantizacion a 4 bits del modelo de texto Muse-Glimmer-1.5-30B, atribuido en la model card a Meta Superintelligence Labs, publicado por el usuario nxtlvltech para el motor B-Line (un fork modificado de Xenithium de Niluthon) sobre la ruta GPU de Intel Arc. El paquete contiene unicamente la parte de texto: 418 modulos lineales cuantizados, con un payload de 16,106 GB y una media de 4,626 bits por peso (bpw) obtenida mediante cuantizacion asimetrica RTN `ct_zp` con granularidad de grupo 32 desde el checkpoint BF16.

Su relevancia es practica: permite ejecutar un modelo de 30.000 millones de parametros en una unica GPU Intel Arc Pro B70 con kernels XMX densos W4, algo inviable en BF16. La model card reporta una fidelidad frente a BF16 de 0,0267 de divergencia KL y un 94,5 % de coincidencia top-1 en una evaluacion de 10 prompts y 696 posiciones, cifras que el autor situa por delante de la cuantizacion INT4 oficial de Meta ejecutada como W4A16 en el mismo entorno.

No hay informacion disponible sobre el pipeline, los idiomas soportados ni la longitud de contexto en los metadatos de Hugging Face, y la busqueda web no aporto resultados utiles (solo la portada de Wikipedia).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (inferida del nombre "dense W4" y de los 52 ficheros de capa `layer-000..051`); detalles internos no disponibles |
| Parametros totales | 30B (segun el nombre del modelo); numero exacto no disponible |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W4 asimetrica RTN con zero-point por grupo, grupo de 32 (`ct_zp` g32), 4,626 bpw; el autor publica tambien una variante IQ4_XS |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (heredada del modelo base Muse-Glimmer-1.5-30B, Meta Superintelligence Labs) |
| Formato de pesos | Safetensors por capas (`embed.safetensors`, `norm.safetensors`, `layer-000..051.safetensors`) con `manifest.json` (esquema `muse-quant-pack-v1`), `tokenizer.json`, `chat_template.jinja`, `generation_config.json`, `processor_config.json` y `SHA256SUMS` |

## Arquitectura y entrenamiento

El paquete es una derivacion cuantizada de Muse-Glimmer-1.5-30B. La model card no describe la arquitectura del modelo base ni su proceso de entrenamiento (tokens, composicion del dataset, RLHF o DPO): esa informacion no esta disponible. Lo que si se detalla es el procedimiento de cuantizacion: cuantizacion asimetrica round-to-nearest (RTN) sin calibracion, con zero-point por grupo de 32 pesos, aplicada a 418 modulos lineales de texto, incluidas las proyecciones y la cabeza de salida. El error de peso resultante es de 0,0800 en norma L2 relativa (21,94 dB) frente al checkpoint BF16.

El diseno esta orientado a los kernels XMX densos W4 de B-Line, el fork de Xenithium mantenido por nxtlvlyt. El paquete incluye un plan de KV y verificacion en `manifest.json`, y se ejecuta con `xenithium-muse-engine` o `xenithium-server` (TP 1, KV en BF16, un slot) o mediante la referencia CPU `tools/muse-quant` con `fwd-w4g32`. Quedan fuera del paquete la torre de vision y el drafter DFlash-2, de modo que no hay decodificacion especulativa incluida ni capacidades multimodales.

## Capacidades

- Generacion de texto en ingles y, presumiblemente, otros idiomas: la model card no enumera idiomas soportados.
- Conversacion multi-turno mediante plantilla de chat (`chat_template.jinja` incluida en el paquete).
- Razonamiento, codigo y matematicas: no hay evaluaciones especificas publicadas en la informacion disponible.
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multimodales: no, el paquete es solo texto; la torre de vision se excluye explicitamente.
- Modo de razonamiento explicito (etiquetas think): no disponible.
- Ejecucion en GPU Intel Arc mediante kernels XMX W4 y en CPU mediante forward de referencia.

## Casos de uso

- Inferencia local en una unica GPU Intel Arc Pro B70: el paquete esta disenado para caber en 16,1 GB de pesos y ejecutarse con `xenithium-server --tp 1 --card 0 --kv bf16 --slots 1`, lo que permite servir un modelo de 30B en hardware de gama profesional de Intel sin necesidad de multi-GPU.
- Prototipado y evaluacion de cuantizacion: al incluir `manifest.json` con codec, bpw, roles, plan de KV y verificacion, mas `SHA256SUMS`, sirve como referencia reproducible para comparar esquemas W4 (RTN g32, IQ4_XS, INT4 oficial de Meta) frente a BF16.
- Procesamiento por lotes en CPU: el forward de referencia `tools/muse-quant` con `fwd-w4g32` permite validar resultados y ejecutar tareas offline sin GPU, util para pruebas de regresion numerica.
- Generacion de texto asistida en entornos con memoria limitada: con 4,626 bpw, un servidor con 16 GB de VRAM o RAM puede alojar el modelo completo para tareas de resumen, redaccion o clasificacion.
- Integracion en pipelines de investigacion sobre cuantizacion: los datos de la model card (KL 0,0267, top-1 94,5 %, token-acc 57,3 % sobre 696 posiciones) permiten usar el paquete como brazo de comparacion en estudios de compresion.
- Despliegue de un asistente conversacional de un solo slot: la configuracion `--slots 1` con KV en BF16 es adecuada para uso interactivo individual, no para alta concurrencia.

## Benchmarks y rendimiento

La model card publica una comparativa de calidad a 4 bits frente a BF16, con 10 prompts de referencia y 696 posiciones:

| Brazo 4-bit | KL a BF16 | Coincidencia top-1 | Tareas superadas | Precision de token |
|---|---|---|---|---|
| INT4 oficial de Meta (ejecutado W4A16) | 0,0352 | 91,7 % | 10/10 | 22,5 % |
| Este paquete (W4-g32) | 0,0267 | 94,5 % | 9/10 | 57,3 % |
| IQ4_XS de B-Line | 0,0215 | 92,8 % | 10/10 | 40,0 % |
| Codigos QAT de Meta en layout W4 (`int4mlx`) | 0,0353 | 92,0 % | 9/10 | 16,9 % |

El unico fallo de tarea del paquete ("The capital of…" respondiendo Italia en lugar de Francia) se describe como un caso limite con margen de 0,008 (17,0752 frente a 17,0670) que tambien aparece en el INT4 oficial. El autor advierte que la comparativa usa n=10 prompts y 696 posiciones, que el INT4 oficial es QAT para activaciones INT8 y se ejecuta aqui como W4A16, y que todos los brazos son RTN/QAT sin calibracion. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 16,106 GB de pesos en W4-g32, mas KV en BF16 y overhead del runtime; con un solo slot, el total deberia situarse por encima de 16 GB.
- GPU recomendadas: Intel Arc Pro B70 (unica tarjeta soportada por la ruta GPU de B-Line segun la model card).
- GPU de consumo: no hay datos sobre compatibilidad con GPUs consumer NVIDIA o AMD; el motor descrito es especifico de la ruta Arc.
- Opciones de despliegue: `xenithium-muse-engine` (lote) y `xenithium-server` (servidor, TP 1, KV BF16, 1 slot) desde B-Line GPU preview v1.4.0-preview; forward de referencia en CPU con `tools/muse-quant` (`fwd-w4g32`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad 4-bit (KL a BF16) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-B-Line-W4-g32 (este paquete) | 30B | No disponible | 0,0267 | Apache-2.0 | Hugging Face (nxtlvltech) |
| Muse-Glimmer-1.5-30B-B-Line-IQ4-XS | 30B | No disponible | 0,0215 | Apache-2.0 | Hugging Face (mismo autor) |
| Muse-Glimmer-1.5-30B INT4 oficial de Meta | 30B | No disponible | 0,0352 (como W4A16) | Apache-2.0 | No disponible en la informacion |
| Muse-Glimmer-1.5-30B en BF16 (referencia) | 30B | No disponible | 0 (referencia) | Apache-2.0 | No disponible en la informacion |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- El paquete es solo texto: no incluye la torre de vision ni el drafter DFlash-2, por lo que no hay capacidades multimodales ni decodificacion especulativa.
- La evaluacion de calidad se basa en 10 prompts y 696 posiciones, una muestra muy pequena; el propio autor lo senala como caveat.
- La cuantizacion es RTN sin calibracion, lo que puede degradar tareas sensibles a precision numerica (matematicas, codigo) mas alla de lo medido en la comparativa.
- El caso limite de "The capital of…" muestra que diferencias de margen minimo pueden alterar respuestas factuales.
- La licencia Apache-2.0 permite uso comercial, pero al ser una obra derivada deben conservarse `NOTICE` y `LICENSE`; el paquete no contiene pesos de los modelos upstream de B-Line (Niluthon Xenithium, RadixArk, NVIDIA, Qwen, BottleCap).
- El motor de ejecucion es un fork especifico (B-Line, en estado preview v1.4.0-preview) y esta orientado a una unica GPU Intel Arc Pro B70; la portabilidad a otros runtimes no esta documentada.
- No hay informacion sobre sesgos, idiomas soportados, contexto maximo ni riesgos de alucinacion especificos del modelo base.
- El repositorio no tiene descargas ni likes y su fecha de creacion es 2026-12-19, por lo que no existe validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/nxtlvltech/Muse-Glimmer-1.5-30B-B-Line-W4-g32
- Repositorio B-Line (motor y documentacion): https://github.com/nxtlvlyt/b-line
- Documentacion de ejecucion GPU: `docs/muse-gpu-preview.md` en el repositorio B-Line
- Informe de cuantizacion: `MUSE-QUANT-REPORT.md` en el repositorio B-Line
- Resultado de busqueda web: https://www.wikipedia.org/ (sin relacion con el modelo)
