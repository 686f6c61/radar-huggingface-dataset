# WaveCut/Qwen4-35B-A3B-NVFP4-Abliterated-NInfer-v3

## Resumen

Qwen4-35B-A3B-NVFP4-Abliterated-NInfer-v3 es un artefacto de inferencia publicado por WaveCut para el motor NInfer-all (fork de NInfer mantenido por iamwavecut), derivado de la cuantizacion NVFP4 de Integral-Inference sobre Qwen4-35B-A3B de Qwen y editado para eliminar rechazos. El modelo subyacente es un mixto de expertos de 35B parametros con unos 3B activos por token y torre de vision, pensado para despliegue en GPUs de consumo de gama alta (RTX 5090, RTX 4090, RTX 3090).

La relevancia de este artefacto es doble: por un lado, conserva los codigos NVFP4 y las escalas de bloque de los expertos enrutados tal como los almacena el checkpoint, dejando la multiplicacion en lugar al motor, lo que reduce el peso del repositorio a 46,4 GB; por otro lado, incluye el bloque MTP actualizado el 7 de diciembre de 2026 a partir de la revision FP8 de Qwen, lo que habilita decodificacion especulativa con borradores. El checkpoint base reporta 21 rechazos sobre 340 prompts reservados frente a 285 de la cuantizacion sin editar, con una divergencia KL de 0,00816 en respuestas benignas.

No obstante, el artefacto solo funciona en NInfer-all: la version upstream de NInfer rechaza estos ficheros porque la familia del modelo y los formatos `gguf_*` existen unicamente en el fork. El autor indica que se necesita el commit `0a557e2424` (y `114783843a` para los datos de velocidad del 7 de diciembre de 2026), ademas de una imagen Docker concreta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: 40 capas (30 Gated DeltaNet, 10 de atencion dispersa), 256 expertos enrutados con 8 activos mas un experto compartido por token, embedding de n-gramas con hash, torre de vision y bloque MTP |
| Parametros totales | 35B (familia Qwen4-35B-A3B) |
| Parametros activos | Aproximadamente 3B |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (codigos y escalas de bloque de ModelOpt, con multiplicador FP32 por matriz); expertos conservados tal cual |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Artefactos NInfer v3 (formato propio de NInfer-all; no GGUF estandar, no safetensors) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE de 35B parametros repartido en 40 capas: 30 basadas en Gated DeltaNet y 10 de atencion dispersa. Cada capa de MoE enruta cada token a 8 de sus 256 expertos, ademas de un experto compartido, lo que da unos 3B parametros activos. Incorpora un embedding de n-gramas con hash, una torre de vision (de ahi el pipeline `image-text-to-text`) y un bloque MTP (multi-token prediction) que permite generar borradores para decodificacion especulativa.

Sobre esa base, Integral-Inference aplico cuantizacion NVFP4 con ModelOpt, y el autor del checkpoint intermedio (satellitedown) edito siete matrices de salida de atencion en BF16 para eliminar rechazos. Este artefacto de WaveCut no recuantiza: mantiene los codigos NVFP4 y las escalas de bloque de los expertos tal como los guarda el checkpoint y deja que el motor aplique la multiplicacion en lugar. El 7 de diciembre de 2026 se sustituyo el bloque MTP por los pesos publicados por Qwen en su revision FP8 (`aeea6b31`); el resto de pesos permanece identico byte a byte, por lo que la generacion sin borradores no cambia.

## Capacidades

- Generacion de texto con razonamiento y conversacion multi-turno.
- Entrada de imagen y texto (`pipeline_tag: image-text-to-text`), gracias a la torre de vision incluida en los ficheros.
- Decodificacion especulativa mediante el bloque MTP con cabeza de propuestas, actualizado a los pesos del 7 de diciembre de 2026.
- Ejecucion de inferencia MoE con expertos cuantizados en NVFP4 y multiplicadores FP32 aplicados en linea por el motor.
- Conducta ablacionada: la edicion de siete matrices de salida de atencion reduce los rechazos segun las metricas del autor del checkpoint (21 de 340 frente a 285 de 340).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Idiomas: no disponible.
- Capacidades de audio o modos adicionales: no disponibles.

## Casos de uso

- Servicio de chat multimodal en estacion de trabajo: combinacion de entrada de imagen y texto con inferencia NVFP4 en una RTX 5090, aprovechando que el repositorio pesa 46,4 GB y la cuantizacion reduce el coste de memoria de los expertos.
- Generacion con decodificacion especulativa: el bloque MTP permite lanzar borradores de tokens y verificar en paralelo, util para bajar la latencia en carga interactiva respecto a la generacion autoregresiva pura.
- Evaluacion de conducta tras ablacion: el checkpoint sirve como caso de estudio reproducible para medir como cambia la tasa de rechazos tras editar matrices de atencion, con las cifras del autor como referencia.
- Investigacion sobre Gated DeltaNet y atencion dispersa: la mezcla de 30 capas Gated DeltaNet y 10 de atencion dispersa permite estudiar el comportamiento de arquitecturas hibridas frente a transformers clasicos en tareas de contexto largo, siempre que se verifique la ventana real.
- Prototipado local de asistentes de vision: con la torre de vision incluida, el modelo puede describir imagenes, responder preguntas sobre capturas o transcribir diagramas en entornos sin acceso a APIs externas.
- Infraestructura de pruebas para NInfer-all: el artefacto funciona como banco de pruebas para validar el soporte NVFP4 del motor, incluidos perfiles de expertos y caches de contexto en disco, teniendo en cuenta que el identificador de artefacto es nuevo y obliga a empezar de cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Las unicas metricas proporcionadas son las del autor del checkpoint intermedio: 21 rechazos sobre 340 prompts reservados frente a 285 de la cuantizacion sin editar, y una divergencia KL de 0,00816 en respuestas benignas. WaveCut indica que NInfer no volvio a medirlas.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 46,4 GB, con los expertos en NVFP4 (4 bits) y escalas de bloque. A esas cifras hay que sumar la cache KV, los buffers de activacion y el bloque MTP.
- GPUs objetivo declaradas en las etiquetas: RTX 5090, RTX 4090 y RTX 3090. Las RTX 4090 y 3090 con 24 GB no pueden alojar el modelo completo en memoria unica si se carga entero; las etiquetas no aclaran si el autor asume descarga de expertos a RAM o reparto entre varias GPUs, por lo que ese dato queda no disponible.
- Cabe en GPU de consumo: si, en las tres anteriores segun las etiquetas, con la salvedad de memoria senalada.
- Despliegue: exclusivamente NInfer-all (fork de iamwavecut/ninfer), desde releases en GitHub o con la imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (usar `cuda12.9` para Pascal y Volta). El NInfer upstream no admite estos ficheros.
- Requisito de version: commit `0a557e2424` como minimo; los datos de velocidad del 7 de diciembre de 2026 requieren el commit `114783843a`.
- Latencia y throughput: no disponibles (la model card menciona cifras de velocidad para el 7 de diciembre de 2026, pero no aparecen los numeros en la informacion proporcionada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / motor | Notas |
|---|---|---|---|---|---|
| WaveCut/Qwen4-35B-A3B-NVFP4-Abliterated-NInfer-v3 (este) | 35B totales, aprox. 3B activos | No disponible | Apache-2.0 | NInfer v3 (solo NInfer-all) | Checkpoint ablacionado, MTP actualizado el 7-12-2026 |
| WaveCut/Qwen4-35B-A3B-NVFP4-NInfer-all | 35B totales, aprox. 3B activos | No disponible | Apache-2.0 | NInfer-all | Cuantizacion NVFP4 de NVIDIA sobre la version stock, sin ablacion |
| WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-Uncensored-NInfer-all | 35B totales, aprox. 3B activos | No disponible | Apache-2.0 | GGUF IQ3_XXS, NInfer-all, 16,10 GiB | Conversion sin censura con cuantizacion IQ3_XXS |
| WaveCut/Qwen4-35B-A3B-Uncensored-DealignAI-Q4_K_M-NInfer-all | 35B totales, aprox. 3B activos | No disponible | Apache-2.0 | GGUF Q4_K_M, NInfer-all, 22,31 GiB | Conversion sin censura con Q4_K_M, nombre asociado a DealignAI |

Los datos de contexto y de rendimiento comparado no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere NInfer-all: el motor upstream rechaza estos ficheros; la familia del modelo y los formatos `gguf_*` solo existen en el fork.
- Compatibilidad de version estricta: los datos de velocidad del 7 de diciembre de 2026 exigen el commit `114783843a`; el minimo funcional es `0a557e2424`.
- Al ser un checkpoint ablacionado, la edicion de siete matrices de salida de atencion puede alterar el comportamiento en dominios sensibles; las metricas de rechazo y divergencia KL son del autor del checkpoint y no han sido verificadas por NInfer.
- Riesgo de alucinacion: no disponible como dato especifico.
- Idiomas soportados y longitud de contexto: no disponibles.
- Los ficheros descargados antes del 7 de diciembre de 2026 contienen el bloque MTP antiguo y deben volver a descargarse; el identificador de artefacto es nuevo, por lo que las caches de contexto en disco y los perfiles de expertos previos se invalidan.
- El autor solicita financiacion para los alquileres de GPU que sostienen NInfer-all; no afecta a la licencia, pero condiciona el mantenimiento del motor.
- Licencia Apache-2.0: no se documentan restricciones adicionales, pero el uso comercial queda sujeto a las obligaciones habituales de la licencia y a la recomendacion de verificar el cumplimiento de la licencia de los modelos base de Qwen.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-NVFP4-Abliterated-NInfer-v3
- Modelo base (checkpoint intermedio): https://huggingface.co/satellitedown/Qwen4-35B-A3B-NVFP4-Abliterated
- Modelo Qwen original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision FP8 de Qwen (bloque MTP): https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8 (revision `aeea6b31`); commit `e45bb9529f` en el repositorio Qwen4-35B-A3B
- Cuantizacion NVFP4 de Integral-Inference: https://huggingface.co/Integral-Inference/Qwen4-35B-A3B-NVFP4
- NInfer (motor upstream): https://github.com/Neroued/ninfer
- NInfer-all (fork requerido): https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Commit `0a557e2424`: https://github.com/iamwavecut/ninfer-all/commit/0a557e24249e7d0fc3141054edcaf1e69eb1bed3
- Commit `114783843a`: https://github.com/iamwavecut/ninfer-all/commit/114783843a
- Artefactos alternativos del modelo: https://iamwavecut.github.io/ninfer-all/docs/models.html#qwen4-35b-a3b
- NVFP4 de NVIDIA para este modelo: https://huggingface.co/WaveCut/Qwen4-35B-A3B-NVFP4-NInfer-all
- GSQ-RCO IQ3_XXS: https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-Uncensored-NInfer-all
- DealignAI Q4_K_M: https://huggingface.co/WaveCut/Qwen4-35B-A3B-Uncensored-DealignAI-Q4_K_M-NInfer-all
- Contacto del autor para patrocinio: https://selit.ski/#contact
