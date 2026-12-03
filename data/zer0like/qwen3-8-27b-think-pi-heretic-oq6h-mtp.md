# zer0like/Qwen3.8-27B-think-pi-heretic-oQ6h-mtp

## Resumen

Qwen3.8-27B-think-pi-heretic-oQ6h-mtp es una cuantizacion mixta de 6 bits en formato MLX del modelo multimodal Qwen3.8-27B, publicada por el usuario zer0like. Se trata de un derivado en cadena: parte del modelo base Qwen/Qwen3.8-27B (arquitectura Qwen3_5ForConditionalGeneration, vision-language con cabecera MTP nativa de una capa), al que se le ha fusionado un adaptador de RL orientado a agentes de codigo (harness-hub/Qwen3.8-27B-think-pi-adapted, con modo thinking activado) y posteriormente se le ha aplicado un proceso de decensura con Heretic v2.1.0 mediante el algoritmo ARA.

El resultado es un modelo de 27.000 millones de parametros (22,2 GiB en disco) pensado exclusivamente para Apple Silicon. La cuantizacion oQ6h combina una base afin de 6 bits con group_size 64 y una base rotada de Walsh-Hadamard (oQh) que requiere kernels Metal personalizados de oMLX v0.8.0 o superior; no es cargable con mlx-lm o mlx-vlm estandar. Se preservan tanto la cabecera MTP (para decodificacion especulativa multi-token) como el codificador de vision.

Es relevante para desarrolladores que trabajan en Mac con chip Apple y necesitan un VLM de gran tamano con capacidades de agente, razonamiento con etiquetas think y generacion de codigo, sin las restricciones de alineacion del modelo original. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal VLM con cabecera MTP nativa de 1 capa) |
| Parametros totales | 27B (aprox. 22,2 GiB / 23,87 GB en disco; el contador de safetensors muestra 8,66B por el empaquetado uint32 de MLX) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ6h: 6 bits, group_size 64, base afin + base rotada oQh (Walsh-Hadamard); pesos no cuantizados en bfloat16; lm_head y MTP en 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 5 shards, 496 tensores rotados oQh) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B es un transformer multimodal de tipo vision-language con pipeline image-text-to-text, que incorpora una cabecera MTP (multi-token prediction) de una capa nativa para decodificacion especulativa. Sobre esa base se fusiono en BF16 el adaptador harness-hub/Qwen3.8-27B-think-pi-adapted, un adaptador de RL orientado a tareas de agente de codigo con modo thinking habilitado. Posteriormente se aplico el proceso de decensura Heretic v2.1.0 con el algoritmo ARA: en el trial 32 de 318 se alcanzo una reduccion de rechazos de 98/100 a 28/100 con una divergencia KL de 0,0733 respecto al modelo alineado.

La cuantizacion se realizo con oMLX v0.8.4 usando una imatrix fresca del dataset oqe_code_multilingual (128 muestras, seq_length 512). El esquema oQh aplica rotaciones de Walsh-Hadamard a 496 tensores (ninguna capa omitida) con una reduccion de error hessiano de 0,4442. La cabecera MTP se preserva cuantizada a 8 bits junto con lm_head, y el codificador de vision se mantiene intacto (vision_config sin modificar).

## Capacidades

- Generacion de texto y razonamiento con modo thinking (etiquetas think).
- Generacion y comprension de codigo, con adaptacion especifica a tareas de agente de codigo (adaptador pi).
- Vision-language: entrada de imagen y texto (pipeline image-text-to-text), con codificador de vision preservado.
- Decodificacion especulativa multi-token nativa mediante la cabecera MTP (Lightning MTP en oMLX).
- Comportamiento decensurado: reduccion sustancial de rechazos respecto al modelo alineado original (28/100 frente a 98/100 en la evaluacion Heretic).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte multilingue: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Desarrollo asistido en Mac: un desarrollador con Apple Silicon puede ejecutar localmente un VLM de 27B para autocompletar, revisar y generar codigo en su IDE, aprovechando el adaptador de agente de codigo y el modo thinking para tareas de varios pasos.
- Analisis de capturas y diagramas tecnicos: gracias al codificador de vision preservado, el modelo puede recibir imagenes (capturas de pantalla, diagramas de arquitectura, errores en consola) y generar explicaciones o parches de codigo.
- Agentes autonomos de refactorizacion: la combinacion de thinking, MTP y adaptacion a harness permite encadenar pasos de razonamiento y llamadas a herramientas en pipelines locales de refactorizacion sobre repositorios.
- Investigacion sobre alineacion y decensura: el modelo sirve como objeto de estudio para comparar comportamiento alineado frente a decensurado con una metrica concreta (KL 0,0733, rechazos 28/100), util en trabajos de evaluacion de seguridad.
- Prototipado de asistentes sin filtros en entornos controlados: para equipos que necesitan respuestas sin rechazos en dominios creativos o de red teaming, con la advertencia de que la licencia Apache 2.0 no exime de responsabilidad sobre el uso.
- Inferencia local con latencia reducida: la decodificacion especulativa MTP en oMLX permite acelerar la generacion en Mac respecto a una decodificacion autoregresiva estandar, adecuada para sesiones interactivas de chat o generacion de codigo.
- Evaluacion de cuantizacion de 6 bits: util para investigadores que comparan la calidad de oQ6h con rotacion Hadamard frente a cuantizaciones MLX convencionales en tareas de codigo y vision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de evaluacion presente es la del proceso Heretic (28/100 rechazos frente a 98/100 de partida, KL de 0,0733) y la reduccion de error hessiano de la cuantizacion (0,4442).

## Requisitos de hardware

- VRAM/unified memory estimada: aproximadamente 22,2 GiB para los pesos en oQ6h, mas overhead de contexto y activaciones; se recomienda al menos 32 GB de memoria unificada y preferiblemente 48-64 GB para contextos largos o uso con vision.
- GPU recomendadas: exclusivamente Apple Silicon (M-series). No es compatible con GPU NVIDIA ni con mlx-lm o mlx-vlm estandar.
- Cabe en consumer GPU: si, en Mac con memoria unificada suficiente (M2 Pro/Max, M3 Pro/Max, M4 Pro/Max con 32 GB o mas); no en GPUs de consumo NVIDIA por incompatibilidad de formato.
- Opciones de despliegue: unicamente oMLX v0.8.0 o superior (con kernels Metal oQh), disponible como .app firmada o compilacion desde fuente con Xcode y Metal Toolchain.
- Latencia y throughput: no disponible; la cabecera MTP permite decodificacion especulativa multi-token si se activa mtp_enabled, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-think-pi-heretic-oQ6h-mtp (este) | 27B | no disponible | MLX oQ6h | Apache 2.0 | Hugging Face, solo oMLX |
| Qwen/Qwen3.8-27B (base) | 27B | no disponible | safetensors BF16 | Apache 2.0 | Hugging Face |
| zer0like/Qwen3.8-27B-think-pi-heretic-mtp (padre, sin cuantizar) | 27B | no disponible | safetensors | Apache 2.0 | Hugging Face |
| harness-hub/Qwen3.8-27B-think-pi-adapted (adaptador) | 27B | no disponible | safetensors | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia estricta de oMLX v0.8.0 o superior con kernels Metal oQh: no carga en mlx-lm, mlx-vlm ni en toolchains estandar, lo que limita portabilidad y despliegue en servidor.
- Modelo decensurado (heretic/abliterated): reduce rechazos de 98/100 a 28/100, por lo que puede generar contenido que el modelo original rechazaria; requiere evaluacion de seguridad antes de uso en produccion.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; la cuantizacion de 6 bits y la decensura pueden afectar a la fidelidad en tareas factuales.
- El contador de parametros de Hugging Face muestra 8,66B en lugar de 27B por el empaquetado uint32 de MLX; herramientas que confien en ese dato pueden dimensionar mal los recursos.
- Idiomas soportados y longitud de contexto no documentados en la model card.
- Exclusivo para Apple Silicon: no hay soporte para CUDA, ROCm ni GPUs discretas.
- Uso comercial permitido por Apache 2.0, pero la responsabilidad sobre el contenido generado por un modelo decensurado recae en el desplegador.
- Solo 68 descargas y 0 likes en el momento de la consulta: ecosistema de validacion muy limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zer0like/Qwen3.8-27B-think-pi-heretic-oQ6h-mtp
- Modelo padre (sin cuantizar): https://huggingface.co/zer0like/Qwen3.8-27B-think-pi-heretic-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/LICENSE
- Adaptador de agente de codigo: https://huggingface.co/harness-hub/Qwen3.8-27B-think-pi-adapted
- Runtime oMLX: https://github.com/jundot/omlx
- Heretic (herramienta de decensura): https://github.com/p-e-w/heretic
