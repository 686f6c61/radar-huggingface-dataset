# sanlux/Qwen4-35B-A3B-Uncensored-NVFP4-Basalt

## Resumen

Qwen4-35B-A3B-Uncensored-NVFP4-Basalt es un paquete cuantizado en formato `.basalt` de un modelo MoE de 35.000 millones de parametros totales y 3.000 millones activos por token, derivado de Qwen/Qwen4-35B-A3B mediante la edicion "abliterated" de OpenUncensored y convertido por el usuario sanlux para el motor de inferencia Basalt. El paquete integra ademas dos drafters de decodificacion especulativa (MTP y DFlash 2) y soporta entrada de imagen y texto (pipeline `image-text-to-text`).

El modelo elimina de forma deliberada los mecanismos de rechazo de la version original, de modo que puede generar contenido danino, ofensivo o falso. Su interes tecnico reside en la combinacion de cuantizacion NVFP4 (4 bits en expertos enrutados) con drafters especulativos, orientada a ejecutar un MoE grande en una sola GPU consumer Blackwell con 16 GB de VRAM, donde el autor reporta 266,8 tok/s de decodificacion en una RTX 5070 Ti.

La arquitectura es de mezcla de expertos (MoE) con conexiones hiper (hyper-connections) y torre de vision, en un unico archivo de 31,90 GiB. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni la longitud de contexto del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) con hyper-connections y torre de vision; modelo base Qwen4-35B-A3B |
| Parametros totales | 35B (denominacion del modelo; no se detalla cifra exacta) |
| Parametros activos | 3B (denominacion A3B; no se detalla cifra exacta) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 en expertos enrutados (E2M1, escala UE4M3 por 16 valores); int8 por filas en proyecciones densas y en la cabeza de salida; FP8 E4M3 en hyper-connections; Q6_K/Q8_0 en filas residuales; IQ4_NL en la tabla de n-gramas (PLE); BF16 en convoluciones y selector de candidatos de DFlash 2 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.basalt` (archivo unico, 34.254.244.159 bytes / 31,90 GiB); pesos originales en BF16 en el repositorio base |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, una arquitectura MoE de 35B parametros totales y 3B activos, con hyper-connections y capacidad de vision. OpenUncensored aplica sobre el una tecnica de abliteration que reduce los rechazos; sanlux no reentrena el modelo, sino que lo convierte al formato Basalt con una receta NVFP4 oficial de cinco pasos ejecutada integramente en CPU (unos once minutos), usando el peso BF16 en 33 shards como fuente.

La conversion sigue una regla sin estadisticas de calibracion: los expertos enrutados se cuantizan a NVFP4 con valores E2M1, una escala UE4M3 por cada 16 valores elegida por minimo error cuadratico (escala de matriz amax/2688) y escalas fp32 de cola, redondeando una sola vez desde BF16. Las proyecciones densas y la cabeza de salida usan int8 por filas con una escala FP32 por fila (amax/127); las hyper-connections usan FP8 E4M3 con escala BF16 por fila; la tabla N-gram del PLE usa IQ4_NL.

El paquete incorpora dos drafters para decodificacion especulativa: el drafter MTP de la release de Qwen del 7 de diciembre de 2026 (`e45bb952`), con vocabulario de borrador de 24.000 tokens de Basalt, y el drafter DFlash 2 de RadixArk/Qwen4-35B-A3B-Dflash2, entrenado sobre el modelo original, con sus proyecciones en NVFP4 donde las dimensiones encajan y sus convoluciones y selector de candidatos en BF16. Al ser los borradores verificados exactamente, el drafter afecta solo a la velocidad y no a la salida. No consta informacion sobre datos de entrenamiento, composicion del dataset, RLHF/DPO ni sobre el proceso de abliteration.

## Capacidades

- Generacion de texto y razonamiento en formato conversacional.
- Modo de pensamiento ("thinking") configurable: el autor lo usa a bajo esfuerzo en sus pruebas de rechazos.
- Entrada de imagen y texto (pipeline `image-text-to-text`) gracias a la torre de vision conservada del checkpoint.
- Tool calling y salida estructurada: el autor y da-z miden ventaja del drafter DFlash 2 en JSON y llamadas a herramientas (6 % mas rapido que MTP).
- Soporte de decodificacion especulativa con dos drafters seleccionables (`--drafter mtp` o DFlash 2).
- Generacion con reduccion deliberada de rechazos ("uncensored"/"abliterated"), orientada a peticiones que los modelos cautelosos rechazan.
- Multilingue: no disponible (la model card no detalla idiomas).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno y, al soportar tool calling, invocar sistemas de consulta de pedidos o tickets; la licencia Apache 2.0 permite despliegue comercial sin restricciones de atribucion adicionales.
- Generacion de codigo y JSON estructurado en produccion: su soporte de tool calling y estructurados se beneficia del drafter DFlash 2, que segun da-z es un 6 % mas rapido que MTP en JSON y llamadas a herramientas.
- Agentes con vision: la torre de vision permite tareas de image-text-to-text como lectura de capturas de pantalla, extraccion de datos de imagenes o asistencia sobre friendly documentos escaneados dentro de un flujo de agente.
- Prototipado en una GPU consumer: el paquete NVFP4 de 31,90 GiB permite ejecutar el MoE en una RTX 5070 Ti de 16 GB con derrame minimo a RAM/SSD, ofreciendo 266,8 tok/s de decodificacion en pruebas de una sola peticion.
- Evaluacion de seguridad y red-teaming: el modelo puede usarse para generar respuestas dificiles de obtener en modelos cautelosos, como demuestra la evaluacion answer_rate de 60 peticiones con 0 rechazos frente a 3 de 60 del original.
- Investigacion sobre cuantizacion de MoE: el formato y la receta sirven como punto de comparacion de rendimiento entre NVFP4, MXFP8 (80,0 tok/s en el mismo test) y otras precisiones.
- Generacion de contenido creativo sin filtros previos: utiles en escenarios donde el usuario asume la responsabilidad editorial del contenido generado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos cuantitativos publicados son mediciones de velocida d y de rechazos del autor:

| Medicion | Valor |
|---|---|
| Decodificacion (generacion de 1600 tokens, RTX 5070 Ti 16 GB, DFlash 2, basalt 0.12.0) | 266,8 tok/s |
| Prefill (mismo hardware) | 674,8 tok/s |
| Tokens de borrador DFlash 2 aceptados | 46,9 % (730 de 1.556 propuestos) |
| Decodificacion con MXFP8 (57,5 GiB, mismo hardware) | 80,0 tok/s (3,3x mas lento) |
| Decodificacion con drafter MTP (medido sobre la version MXFP8) | 67,9 tok/s con 61 % de aceptacion |
| Rechazos en answer_rate (60 peticiones, este paquete) | 0 de 60 |
| Rechazos en answer_rate (paquete oficial, medicion de da-z) | 3 de 60 |
| Rechazos en answer_rate (conversion NVFP4 de da-z) | 0 de 60 |

Ademas, da-z midio el drafter DFlash 2 respecto a MTP: alrededor de un 6 % mas rapido en salida estructurada (JSON y tool calls), similar en conversacion y un 6 % mas lento en prosa. No se midieron contextos largos ni peticiones en paralelo.

## Requisitos de hardware

- Archivo de pesos: 31,90 GiB, por lo que no entra completo en una GPU consumer (16-24 GB); se requiere derrame de expertos a RAM/SSD o ejecucion en GPU de servidor con >= 40 GB (A100 40/80, A6000/H100 segun reserva para KV cache, no detallada).
- GPU objetivo del formato: NVIDIA Blackwell sm_120 (la prueba se hizo en RTX 5070 Ti 16 GB); requiere Basalt 0.7.0 o posterior (verificado sobre v0.12.0).
- Comportamiento en consumer: la conversion NVFP4 (4 bits en expertos) derrama mucha menos memoria que una MXFP8 (57,5 GiB), resultando aproximadamente 3,3x mas rapida en la RTX 5070 Ti que la version 8-bit.
- Despliegue: exclusivamente a traves del motor Basalt (`basalt serve modelos/...basalt`); no se mencionan soporte para vLLM, llama.cpp, Ollama ni TGI, dado el formato de archivo propio `.basalt`.
- Latencia y throughput medidos (una sola peticion, un solo motor): 266,8 tok/s de decodificacion y 674,8 tok/s de prefill en RTX 5070 Ti 16 GB. No hay datos de latencia a primer token equivalente, ni de contexto largo o concurrencia.
- Drafters: por defecto se usa DFlash 2; `--drafter mtp` selecciona MTP (no re-mediido en este paquete).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-NVFP4-Basalt (este) | 35B totales / 3B activos (denominacion) | no disponible | 266,8 tok/s decode en 5070 Ti 16 GB; 0/60 rechazos | Apache 2.0 | HF (Basalt, 31,90 GiB) |
| Qwen4-35B-A3B-Uncensored (base BF16) | 35B / 3B | no disponible | no disponible | no disponible | HF (33 shards BF16) |
| Conversion NVFP4 de da-z del mismo checkpoint | 35B / 3B | no disponible | 0/60 rechazos (da-z); velocidad no disponible para este paquete | no disponible | no disponible |
| Conversion MXFP8 del mismo modelo (57,5 GiB) | 35B / 3B | no disponible | 80,0 tok/s decode en 5070 Ti 16 GB; MTP 67,9 tok/s | no disponible | no disponible |
| Qwen/Qwen4-35B-A3B (original) | 35B / 3B | no disponible | 3/60 rechazos (medicion de da-z sobre paquete oficial) | no disponible | HF |

No se dispone de datos de benchmarks de calidad (MMLU, HumanEval, etc.) para ninguno de ellos, por lo que la comparativa se limita a disponibilidad, cuantizacion, velocidad y tasa de rechazos observada.

## Limitaciones y advertencias

- La abliteration reduce de forma intencionada los rechazos; el modelo puede producir contenido danino, ofensivo o falso y el usuario es responsable de su uso.
- Riesgo de alucinacion no mitigado ni medido en la informacion disponible; la ausencia de benchmark de calidad impide acotar la degradacion de precision de la cuantizacion NVFP4 con esta receta sin calibracion.
- Formato y motor propietarios: la inferencia depende de Basalt y de GPU NVIDIA Blackwell (sm_120); no hay ruta documentada para GPU anteriores o accelerators alternativos.
- Tamano del archivo (31,90 GiB) superior a la VRAM de las GPU consumer objetivo, obligando a derrame de expertos a RAM/SSD; no se midieron contextos largos ni concurrencia.
- El drafter MTP procede de la release de Qwen del 7 de diciembre de 2026 (`e45bb952`), no de los tensores `mtp.*` del checkpoint uncensored, y su vocabulario de borrador es el de convencion de Basalt (24.000 tokens).
- La evaluacion de rechazos (60 peticiones) es de nivel moderado y no mide el grado real de desbloqueo; segun el autor, incluso el modelo original rechaza pocas de esas peticiones.
- La model card se corta en la seccion Limits, por lo que puede existir informacion adicional no disponible.
- Idiomas soportados y longitud de contexto no documentados.
- Uso comercial permitido por Apache 2.0, pero sujeto a las obligaciones legales y de responsabilidad sobre el contenido generado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/sanlux/Qwen4-35B-A3B-Uncensored-NVFP4-Basalt
- Modelo base (uncensored): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor Basalt: https://github.com/jesdga95/basalt
- Dataset de evaluacion de rechazos: https://huggingface.co/datasets/OpenUncensored/uncensored-agent-eval
