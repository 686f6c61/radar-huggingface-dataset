# yyrgzn/Qwen3.8-27B-FP8-EfficientThink-Uncensored-NInfer-v3

## Resumen

Qwen3.8-27B-FP8-EfficientThink-Uncensored-NInfer-v3 es un artefacto empaquetado en formato nativo de NInfer (`.ninfer`) que contiene una cuantizacion FP8 del modelo `nerkyor/Qwen3.8-27B-FP8-EfficientThink-Uncensored`, un derivado post-entrenado del `Qwen/Qwen3.8-27B` oficial. El objetivo declarado del ajuste es corregir el habito del modelo base de no detenerse: genera una respuesta correcta pero sigue re-derivando hasta agotar el limite de generacion sin emitir respuesta final. Es relevante por combinar cuantizacion FP8 E4M3 con deco de especulativa (MTP y DFlash2) y vision dentro de un unico contenedor de 28,20 GiB, pensado para GPU de consumo como la RTX 4090 y para la RTX PRO 6000.

La arquitectura declarada es `Qwen3_5ForCausalLM` con un bloque GDN (gating de atencion/convolution), que sugiere una arquitectura hibrida con capas recurrentes o lineales ademas de atencion estandar. El paquete es multimodal (texto, imagen y video), con torre de vision cuantizada en Q4/Q5/Q6 group-64 y un borrador DFlash2 en FP8 por bloques. La licencia es Apache 2.0.

Este repositorio es de un tercero (`yyrgzn`), no del equipo de Qwen, y es unicamente consumible por el motor NInfer: no es un checkpoint de Transformers, ni una distribucion Safetensors, ni un GGUF. La informacion publicada es escasa (53 descargas, 1 like) y la model card no documenta la longitud de contexto, el numero de parametros ni los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `Qwen3_5ForCausalLM` (coincide con el paquete oficial Qwen3.8-27B; el paquete incluye proyecciones GDN, torre de vision, cabecera MTP y borrador DFlash2) |
| Parametros totales | no disponible (por el nombre del repo, 27B; no confirmado en la model card) |
| Parametros activos | no disponible (no se indica que sea MoE, pero el repo declara 1.120 tensores sin desglose) |
| Longitud de contexto | no disponible (la card del modelo fuente se refiere a una suite con contexto de 100K, pero no lo cuantifica como limite oficial) |
| Tipos de cuantizacion | FP8 E4M3 con escala por fila en BF16 (258 tensores: embedding, cabeza de salida y proyecciones de texto); Q8 group-32 en FP16 (28 tensores: MTP, DFlash2, merger de vision); Q4/Q5/Q6 group-64 en FP16 (55/54/1 tensores de la torre de vision); BF16 directo (627 tensores); FP32 (96) e INT32 (1) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | `.ninfer` (artefacto nativo de NInfer v3, 1.126 objetos: 1.120 tensores y 6 recursos); no es safetensors ni GGUF |

Datos adicionales del artefacto:

| Campo | Valor |
|---|---|
| Archivo | `Qwen3.8-27B-FP8-EfficientThink-Uncensored-v3-full.ninfer` |
| Tamano | 30.274.702.592 bytes (28,20 GiB) |
| SHA-256 | `01090912172444632f1d5414dc73e010a943e0fa19a9c231da64d6c46ec4f0b7` |
| Version del contenedor | 3 |
| Artifact id | `3a9521595dca4c5ca070228a73f900ba` |
| Nombre publico | `qwen3.8-27b-fp8-efficientthink-uncensored` |
| Plantilla de chat | `qwen3_8.jinja` (por defecto: thinking activado, esfuerzo `xhigh`, razonamiento de turno cerrado retenido) |

## Arquitectura y entrenamiento

El modelo subyacente parte de `Qwen/Qwen3.8-27B`, cuyo artefacto empaquetado declara la arquitectura `Qwen3_5ForCausalLM`. La conversion de NInfer conserva la torre de texto y su cuantizacion E4M3, pero cambia el esquema de escala: el checkpoint original usa codigos E4M3 con una rejilla `weight_scale_inv` por bloque de 128x128, y NInfer decodifica cada bloque en FP32 (donde la mantisa E4M3 multiplicada por la escala de bloque cabe de forma exacta) y re-codifica con una escala BF16 por fila de salida (`fp8_row_maxabs`). Una anulacion especifica (`qwfp8ovr.py`) intercepta solo el embedding, la cabeza de salida y las proyecciones estandar de atencion/MLP; las proyecciones de gating GDN `a`/`b` se mantienen en BF16 directo por no ser aptas para FP8 por fila, y vision, MTP y DFlash2 caen en las selecciones de enteros agrupados de la receta base.

El post-entrenamiento del linaje declarado es por rondas de SFT y SimPO sobre el modelo oficial, y a su vez el modelo fuente `nerkyor/...-SFT-SimPO-DFlash2` se ajusto con rondas de SFT y RLOO para corregir el bucle de razonamiento sin cierre. El paquete integra deco de especulativa mediante MTP (cabecera BF16) y un borrador DFlash2 en FP8 por bloques; ambos se cargan solo si se seleccionan al arranque. El tokenizador incluido es una reserializacion del de Qwen3.8 (248.044 entradas de vocabulario, 247.587 merges en el mismo orden y 33 tokens anadidos) escrita por una herramienta antigua: su regex de pre-tokenizacion Split omite una parte del patron, segun la model card.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento activado por defecto y esfuerzo `xhigh` configurable via plantilla de chat.
- Ajuste especifico para cerrar el razonamiento y emitir respuesta final (mitigacion del fallo de no detenerse).
- Multimodal: entrada de imagen y video ademas de texto (la torre de vision se carga bajo demanda).
- Deco de especulativa integrada (MTP y DFlash2) para reducir latencia de generacion.
- Conversacional multi-turno con retencion del razonamiento de turnos cerrados.
- "Uncensored": el post-entrenamiento elimina filtros de rechazo, lo que puede ampliar casos de uso pero tambien el riesgo de contenido inapropiado.
- Tool calling y soporte de agentes: no disponible (no documentado en la informacion proporcionada).

## Casos de uso

- Inferencia local de razonamiento de alto esfuerzo en una RTX 4090 o RTX PRO 6000: el contenedor de 28,20 GiB con pesos FP8 y deco de especulativa esta disenado para ejecutarse en GPU de 24-48 GB mediante NInfer, reduciendo el coste de servidores dedicados.
- Razonamiento matematico y cientifico con cadena de pensamiento verificable: la plantilla por defecto mantiene el razonamiento de turnos cerrados, lo que permite auditar el proceso, y el ajuste especifico corrige el bucle infinito de derivacion que impediria cerrar tareas largas.
- Analisis de documentos escaneados o capturas de pantalla en flujos de extraccion: la torre de vision Q4/Q5/Q6 group-64 permite procesar imagenes directamente en el mismo motor sin un pipeline adicional de OCR.
- Prototipos de investigacion sobre deco de especulativa: el borrador DFlash2 en FP8 por bloques se carga de forma selectiva, lo que permite comparar throughput con y sin especulacion en la misma infraestructura.
- Evaluacion comparativa de cuantizacion FP8 frente a BF16: el paquete documenta la receta exacta (block-128 a por fila, `fp8_row_maxabs`) y los desgloses de tensores, lo que facilita replicar el analisis de degradacion de calidad entre esquemas.
- Chat sin restricciones para investigacion en seguridad: el modelo no aplica politicas de rechazo, util para estudios de alineacion o para generacion de contenido creativo sin clausulas de censura; requiere revision humana en produccion.

## Benchmarks y rendimiento

Datos publicados en la model card (suites completas, contexto 100K, tier FP8 estatico) segun la card del modelo fuente:

| Benchmark | Qwen3.8-27B FP8 (original) | Este modelo | Truncaciones con tope 94K (GPQA / LCB) |
|---|---|---|---|
| GPQA | 177/198 | 178/198 | 1 (original: 4) |
| MMLU | 444/500 | 450/500 | no disponible |
| LCB | 83/100 | 90/100 | 3 (original: 13) |

No hay otras cifras de benchmarks ni comparativas publicadas en la informacion disponible. Las cifras corresponden al linaje post-entrenado y no se han verificado de forma independiente.

## Requisitos de hardware

- VRAM estimada: aproximadamente 28,2 GiB solo para pesos; con overhead de KV cache y vision, una RTX 4090 de 24 GB no permite cargar el contenedor completo aunque el tag de la card sugiera compatibilidad, por lo que se recomienda GPU de 32 GB o mas para tamano completo.
- GPU recomendadas: RTX PRO 6000 (48 GB), H100 o A100 (80 GB); la card menciona explicitamente RTX 4090 y RTX PRO 6000.
- Cabe en consumer GPU: solo en tarjetas de 24 GB si el motor admite descarga selectiva de vision/MTP/DFlash2; no confirmado.
- Opciones de despliegue: exclusivamente NInfer (libreria `ninfer`); no es compatible con vLLM, llama.cpp, Ollama ni TGI en el formato actual.
- Latencia y throughput: no disponible (el paquete incluye deco de especulativa MTP y DFlash2, pero no se publican cifras de tokens por segundo).
- Verificacion de integridad: `sha256sum --check` con el hash indicado antes de la carga.

## Comparativa con modelos similares

| Modelo | Artefacto | Cuantizacion | Licencia | Motor | Multimodal | Descargas/likes |
|---|---|---|---|---|---|---|
| yyrgzn/Qwen3.8-27B-FP8-EfficientThink-Uncensored-NInfer-v3 (este) | `.ninfer` 28,2 GiB | FP8 por fila + Q4-Q8 group | Apache 2.0 | NInfer | Si (texto, imagen, video) | 53 / 1 |
| nerkyor/Qwen3.8-27B-FP8-EfficientThink-Uncensored | checkpoint `nerkyor` (formato no especificado) | FP8 block-128 | no disponible | no disponible | no disponible | no disponible |
| Qwen/Qwen3.8-27B | checkpoint oficial de Qwen | BF16/FP8 oficial | Apache 2.0 | Transformers/vLLM/etc. | no disponible | no disponible |

Contexto, benchmarks y numero de parametros de las alternativas: no disponible en la informacion proporcionada, salvo las cifras de benchmark recogidas en la seccion anterior.

## Limitaciones y advertencias

- El artefacto solo funciona en NInfer; no puede cargarse con Transformers, llama.cpp, vLLM ni Ollama.
- La longitud de contexto no esta documentada oficialmente; las cifras de 94K y 100K provienen de la card del modelo fuente y no se garantizan en este empaquetado.
- La etiqueta "uncensored" implica ausencia de filtros de rechazo: riesgo de contenido inapropiado y de uso indebido; requiere moderacion propia en produccion.
- Riesgo de alucinacion esperable en un 27B, aunque el ajuste reduce truncaciones; no hay evaluaciones independientes.
- Sesgos conocidos: no disponibles en la documentacion; heredarian los del modelo base Qwen3.8.
- Idiomas soportados no disponibles; la plantilla y tokenizador son los de Qwen3.8, pero no hay lista oficial.
- El tokenizador incluido es una reserializacion antigua del tokenizador de Qwen3.8 con una regex de pre-tokenizacion incompleta; conviene validar la segmentacion antes de usar en produccion.
- El aviso importante de la card: no es un checkpoint de Transformers ni una distribucion Safetensors/GGUF.
- Licencia Apache 2.0: permite uso comercial, pero el origen de terceros y la falta de benchmarks verificados recomiendan prueba piloto antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/yyrgzn/Qwen3.8-27B-FP8-EfficientThink-Uncensored-NInfer-v3
- Modelo base post-entrenado: https://huggingface.co/nerkyor/Qwen3.8-27B-FP8-EfficientThink-Uncensored
- Linaje SFT/SimPO/DFlash2: https://huggingface.co/nerkyor/Qwen3.8-27B-EfficientThink-Uncensored-K3-Opus5-Grok4.6-GPT5.6Sol-SFT-SimPO-DFlash2
- Modelo base oficial: https://huggingface.co/Qwen/Qwen3.8-27B
- Repositorio NInfer: https://github.com/Neroued/ninfer
- Plantilla de chat `qwen3_8.jinja`: https://github.com/Neroued/ninfer/blob/98dada0e03cb073fd07f905400b5904bc6e82759/tools/chat_templates/qwen3_8.jinja
