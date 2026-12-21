# Shockem/Qwen4-35B-A3B-Abliterated-NVFP4-Basalt

## Resumen

Qwen4-35B-A3B-Abliterated-NVFP4-Basalt es un empaquetado en formato Basalt (version 2) del checkpoint oficial Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros totales. El autor, Shockem, aplica una ablacion de direccion de rechazo con Heretic 2 (Arbitrary-Rank Ablation) sobre las capas 18 a 27 para eliminar el comportamiento de rechazo de peticiones, y cuantiza los expertos enrutados a NVFP4 directamente desde los pesos BF16 sin fichero de calibracion de entrada.

El paquete integra el drafter de bloques DFlash 2 de RadixArk, el drafter MTP actualizado del checkpoint oficial y la torre de vision, todo en un unico fichero `.basalt` de 32,023 GiB. Esta pensado para ejecutarse con el runtime Basalt sobre GPUs NVIDIA Blackwell, con decodificacion especulativa activada por defecto en una sola GPU.

Su relevancia actual radica en combinar tres cosas poco frecuentes en un mismo artefacto: una ablacion de rechazo verificada con metricas publicas (de 91/100 rechazos a 3/100 con KL de 0,0482), cuantizacion NVFP4 de expertos MoE sin calibracion, y decodificacion especulativa nativa con dos drafters alternativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) con proyecciones densas, GDN, expertos compartidos, hyper-connections y torre de vision |
| Parametros totales | 35B (nombre del modelo; desglose exacto no disponible) |
| Parametros activos | no disponible (denominacion A3B sugiere ~3B activos, sin confirmar en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados: E2M1 con escala UE4M3 por cada 16 valores y escala FP32 por matriz), int8 (proyecciones densas y cabeza de salida), E4M3 (hyper-connections), IQ4_NL (tabla de n-gramas), Q2_0 (expertos del drafter MTP) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen4-35B-A3B) |
| Formato de pesos | Basalt `.basalt` (version 2), fichero unico de 32,023 GiB (34.384.266.047 bytes) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con proyecciones densas de atencion, GDN y expertos compartidos, ademas de hyper-connections en precision FP8 (E4M3 con escala BF16 por fila) y una torre de vision (`model.visual.*`) empaquetada como `vision/mmproj` junto a `vision/text_vocab`. La cuantizacion de los expertos enrutados a NVFP4 se realiza redondeando los pesos BF16 a codigos E2M1 con una escala UE4M3 por cada 16 valores (seleccionada por minimo error cuadratico) y una escala FP32 por matriz, sin fichero de calibracion de entrada. Las proyecciones densas y la cabeza de salida se almacenan en int8 por filas con una escala FP32 por fila (amax / 127).

La ablacion se realizo con Heretic 2 (Arbitrary-Rank Ablation), estudio indice 98 (trial id 97), sobre las capas 18 a 27, con `preserve_good_behavior_weight` de 0,5270541286614236, `steer_bad_behavior_weight` de 0,00027009805261119765, `overcorrect_relative_weight` de 0,8715139571132481 y `neighbor_count` de 7. El checkpoint oficial rechazaba 91 de 100 prompts; esta version rechaza 3 de 100 con una divergencia KL de 0,0482 respecto al baseline. El paquete incluye ademas una tabla de n-gramas IQ4_NL de 160.003.584 filas de 128 (seccion `gguf` de 11,232 GiB), el drafter de bloques DFlash 2 (0,512 GiB, cinco capas, tamano de bloque 8, leyendo las capas objetivo 19, 23, 27, 31 y 35) y el drafter MTP oficial en `mtp/dense` y blobs Q2_0.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de 35B con expertos activados dinamicamente.
- Capacidades de vision mediante la torre de vision incluida (`vision/mmproj`).
- Decodificacion especulativa con dos drafters: DFlash 2 (por defecto con una GPU) y MTP (por defecto con varias GPUs).
- Comportamiento sin rechazo de peticiones: 3 de 100 prompts rechazados frente a 91 de 100 del checkpoint oficial.
- Soporte de chat y tokenizer heredados del checkpoint oficial.
- Tool calling, function calling y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Modo de razonamiento explicito (etiquetas think): no disponible.

## Casos de uso

- Generacion de codigo en produccion: el modelo puede integrarse en pipelines de CI/CD y asistencia de programacion, aprovechando la cuantizacion NVFP4 de los expertos para reducir huella de memoria en GPUs Blackwell.
- Atencion al cliente automatizada: al eliminar el comportamiento de rechazo, puede gestionar conversaciones multi-turno sobre temas sensibles sin derivar sistematicamente al usuario, aunque requiere filtros externos de seguridad.
- Procesamiento de documentos con vision: la torre de vision empaquetada permite extraer informacion de imagenes y documentos escaneados dentro del mismo fichero de modelo.
- Inferencia de baja latencia con decodificacion especulativa: el drafter DFlash 2 y el MTP permiten acelerar la generacion en despliegues de una o varias GPUs mediante `basalt serve`.
- Investigacion sobre seguridad y alineacion: el paquete documenta metricas de ablacion (rechazos y KL) que sirven para estudiar el efecto de eliminar la direccion de rechazo en modelos MoE.
- Evaluacion de cuantizacion NVFP4 sin calibracion: util para comparar la perdida de calidad de NVFP4 aplicado a expertos MoE frente a cuantizaciones con calibracion.
- Despliegue en entornos con restricciones de memoria: el fichero unico de 32 GiB permite cargar modelo, vision y drafters sin gestionar multiples artefactos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento proporcionados son los de la ablacion: 91 de 100 prompts rechazados en el checkpoint oficial frente a 3 de 100 en esta version, con una divergencia KL de 0,0482.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero pesa 32,023 GiB; se necesita al menos esa cantidad de VRAM mas overhead de ejecucion (no disponible el detalle exacto).
- GPU recomendadas: NVIDIA Blackwell (requisito indicado por el runtime Basalt para NVFP4).
- Compatibilidad con GPU de consumo: no disponible; el requisito de Blackwell excluye generaciones anteriores.
- Opciones de despliegue: runtime Basalt (`basalt serve models/Qwen4-35B-A3B-Abliterated-NVFP4.basalt`), con `--drafter dflash2`, `--drafter mtp` y `--spec 0` para desactivar la decodificacion especulativa. vLLM, llama.cpp, Ollama y TGI no estan mencionados en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Abliterated-NVFP4-Basalt | 35B (MoE) | no disponible | 3/100 rechazos, KL 0,0482 | Apache 2.0 | Basalt (.basalt) |
| Qwen/Qwen4-35B-A3B (oficial) | 35B (MoE) | no disponible | 91/100 rechazos | Apache 2.0 | BF16, checkpoint oficial |
| satellitedown/Qwen4-35B-A3B-NVFP4-Abliterated | 35B (MoE) | no disponible | no disponible | no disponible | NVFP4, ablacion de seis matrices |
| Integral-Inference/Qwen4-35B-A3B-NVFP4 | 35B (MoE) | no disponible | no disponible | no disponible | NVFP4 |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible | no disponible | no disponible | no disponible | drafter DFlash 2 |

## Limitaciones y advertencias

- La ablacion elimina la direccion de rechazo, lo que incrementa el riesgo de generar contenido danino o inapropiado; en produccion es imprescindible anadir filtros y politicas de seguridad externas.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad o tasas de alucinacion en la informacion disponible.
- La cuantizacion NVFP4 de los expertos se realiza sin fichero de calibracion de entrada, lo que puede introducir perdida de calidad frente al checkpoint BF16; no se documenta la magnitud de esa perdida.
- El runtime Basalt y la cuantizacion NVFP4 requieren GPUs NVIDIA Blackwell, lo que restringe el despliegue en hardware anterior.
- La longitud de contexto, los idiomas soportados y el numero de parametros activos no estan disponibles en la informacion proporcionada.
- La licencia Apache 2.0 se hereda del modelo base; el drafter DFlash 2 es un checkpoint de RadixArk y puede tener condiciones propias no detalladas.
- El fichero de 32 GiB exige infraestructura de al menos una GPU Blackwell con VRAM suficiente; no se documenta el comportamiento en configuraciones multi-GPU mas alla de la seleccion de drafter.

## Enlaces

- Hugging Face: https://huggingface.co/Shockem/Qwen4-35B-A3B-Abliterated-NVFP4-Basalt
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash 2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Pack anterior (referencia): https://huggingface.co/satellitedown/Qwen4-35B-A3B-NVFP4-Abliterated
- Checkpoint NVFP4 de referencia: https://huggingface.co/Integral-Inference/Qwen4-35B-A3B-NVFP4
- Runtime Basalt: https://github.com/jesdga95/basalt
