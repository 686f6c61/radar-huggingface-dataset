# VND3200/Qwen4-35B-A3B-Unbound-v1.4-Radiance-IQR-V4-DFlash2

## Resumen

Qwen4-35B-A3B-Unbound-v1.4-Radiance-IQR-V4-DFlash2 es un contenedor `.rad` de Radiance construido por el usuario VND3200 a partir del modelo Qwen4-35B-A3B-Unbound de nokeepai, que a su vez es un fine-tune de Qwen/Qwen4-35B-A3B. El contenedor aplica la receta de cuantizacion IQR-V4 de Radiance sobre el checkpoint en bf16 y empaqueta el drafter DFlash2 para decodificacion especulativa. La arquitectura subyacente es un transformer MoE con 35.000 millones de parametros totales y 3.000 millones activos (segun la nomenclatura A3B del nombre del modelo), orientado a despliegue en GPUs AMD RDNA4, concretamente la Radeon R9700 (gfx1201).

El valor practico del contenedor es que reduce el peso a 42,2 GB en un unico fichero `.rad` y permite servir el modelo con Radiance 2.5.0 en configuracion de tensor parallel 2 sobre dos Radeon R9700, con una cache KV en int8 y una ventana de contexto configurada de hasta 409.600 tokens. El modelo base Unbound tiene los rechazos eliminados de los pesos, por lo que es un modelo sin censura que puede responder a peticiones daninas; esto lo hace inadecuado para despliegues publicos sin filtros externos.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la model card no incluye resultados de benchmarks formales. Las unicas mediciones publicadas son observaciones del autor: entre 184 y 327 tokens por segundo en respuestas de varios cientos de tokens y ausencia de caracteres chinos en seis prompts en ruso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de Qwen4-35B-A3B) |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | 409.600 tokens (configurado en la conversion con `--max-ctx 409600`) |
| Tipos de cuantizacion | IQR-V4 de Radiance (cuantizacion GPTQ con calibracion y overlay de proteccion que mantiene 10 expertos enrutados en BF16); cache KV en int8 |
| Idiomas soportados | No disponible en la model card; el autor reporta pruebas con prompts en ruso |
| Licencia | Apache-2.0 |
| Formato de pesos | `.rad` (contenedor Radiance); un unico fichero de 42.247.364.608 bytes |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer de mezcla de expertos con 35B parametros totales y 3B activos por token. Sobre ese checkpoint, nokeepai publico la variante Unbound v1.4, un fine-tune con los rechazos eliminados de los pesos. VND3200 no entrena el modelo: solo lo convierte. La conversion se hizo el 16 de diciembre de 2026 con `rad-convert` de la imagen `stilldeadcode/radiance:2.5.0`, usando tres recetas encadenadas (`qwen4-35b-a3b-df2.recipe`, `qwen4-35b-a3b-iqr-v4-protected.recipe` y `qwen4-35b-a3b-iqr-v4.recipe`), con `--max-spec 3`, `--kv-cache-dtype i8`, `--max-tok 4096` y `--max-ctx 409600`.

La calibracion de los pasos GPTQ se realizo con ficheros Gram recolectados del mismo checkpoint mediante `scripts/experiments/qwen4_35b_calibrate.py` del repositorio de Radiance, usando el split de entrenamiento de `HuggingFaceH4/no_robots` como corpus de chat, con 32 secuencias de 256 tokens, batch de 2, 16 hilos y una Radeon R9700 con torch 2.9.1+rocm6.3 y transformers 5.26.0. La cuantizacion completa tardo unos 61 minutos en una sola R9700. El overlay de proteccion mantiene diez expertos enrutados en BF16, elegidos a partir de mediciones hechas sobre el checkpoint original Qwen4-35B-A3B, no sobre Unbound. El contenedor no incluye cabeza MTP: la decodificacion especulativa se hace unicamente con el drafter DFlash2 de RadixArk/Qwen4-35B-A3B-Dflash2, con una profundidad de especulacion de 7 reportada en el arranque.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de 35B con 3B activos, con el comportamiento del checkpoint Qwen4-35B-A3B del que deriva.
- Generacion de codigo y matematicas: capacidades heredadas del modelo base, no documentadas de forma especifica en la model card.
- Decodificacion especulativa mediante el drafter DFlash2 empaquetado, con profundidad de especulacion de 7.
- Contexto largo: el servidor se probo con 8 secuencias simultaneas de 409.600 tokens.
- Multilingue: la model card no lista idiomas; el autor reporta pruebas con prompts en ruso, con ausencia de caracteres chinos y aproximadamente siete palabras en ingles o transliteraciones latinas infiltradas en unas 1.950 palabras rusas.
- Sin censura: los rechazos estan eliminados de los pesos, por lo que el modelo puede responder a peticiones daninas.
- Soporte de tool calling, function calling y modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio de inferencia en hardware AMD RDNA4: el contenedor esta pensado para Radiance 2.5.0 con tensor parallel 2 sobre dos Radeon R9700, donde el autor reporto 10,09 GiB de pesos y 18,21 GiB de cache KV por tarjeta, con unos 32,3 GB de 34,2 GB en uso. Es el escenario de despliegue verificado.
- Procesamiento de documentos muy largos: la configuracion admite 8 secuencias de 409.600 tokens simultaneas, adecuada para analisis de repositorios completos, expedientes o corpus legales en una sola pasada.
- Generacion de codigo y tareas de razonamiento en entornos internos: el modelo hereda las capacidades del checkpoint Qwen4-35B-A3B y se sirve con una API compatible con el servidor de Radiance, por lo que puede integrarse en pipelines internos de CI/CD o asistentes de desarrollo.
- Investigacion sobre alineacion y seguridad: al tener los rechazos eliminados, sirve para estudiar comportamiento de modelos sin censura, tasas de cumplimiento de peticiones daninas y eficacia de filtros externos. Requiere aislamiento y supervision.
- Evaluacion de cuantizacion IQR-V4: el contenedor permite comparar la receta IQR-V4 con overlay de proteccion frente al checkpoint bf16 o frente a otras cuantizaciones, midiendo degradacion en tareas concretas.
- Despliegue con decodificacion especulativa: el drafter DFlash2 empaquetado permite medir el impacto de la especulacion en throughput y latencia frente a decodificacion autoregresiva estandar.
- Procesamiento multilingue con foco en ruso: el autor valido respuestas en ruso sin caracteres chinos, lo que lo hace util para tareas en ese idioma, aunque con la advertencia de infiltraciones ocasionales de palabras en ingles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Las unicas mediciones del autor son observaciones no controladas: entre 184 y 327 tokens por segundo en respuestas de varios cientos de tokens segun el log del servidor, y ausencia de caracteres chinos en seis prompts en ruso de unas 1.950 palabras en total. El autor indica explicitamente que no comparo con el modelo original en las mismas condiciones ni ejecuto ninguna suite de benchmarks ni prueba de contexto largo.

## Requisitos de hardware

- VRAM estimada para inferencia: el contenedor pesa 42,2 GB en disco; en la configuracion probada (tensor parallel 2 sobre dos Radeon R9700) el servidor reporto 10,09 GiB de pesos y 18,21 GiB de cache KV por tarjeta, con unos 32,3 GB de 34,2 GB en uso por tarjeta.
- GPU recomendadas: dos Radeon R9700 (gfx1201) es la unica configuracion verificada. No hay datos de despliegue en A100, H100 ni RTX 4090.
- Cabe en consumer GPU: si, en dos Radeon R9700 de 32 GB; no hay datos para tarjetas consumer de NVIDIA.
- Opciones de despliegue: Radiance 2.5.0 con tensor parallel 2 es la unica via documentada. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato `.rad` no es compatible con ellos.
- Latencia y throughput estimados: entre 184 y 327 tokens por segundo en respuestas de varios cientos de tokens, segun el log del servidor en la configuracion probada. El arranque del servidor tardo unos 20 segundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-v1.4-Radiance-IQR-V4-DFlash2 | 35B totales / 3B activos | 409.600 tokens configurados | 184-327 tok/s (observacion del autor) | Apache-2.0 | Contenedor `.rad`, 0 descargas |
| nokeepai/Qwen4-35B-A3B-Unbound | 35B totales / 3B activos | No disponible | No disponible | Apache-2.0 | Checkpoint bf16 en Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | No disponible | No disponible | Apache-2.0 | Modelo base original |
| RadixArk/Qwen4-35B-A3B-Dflash2 | No disponible | No disponible | No disponible | Apache-2.0 | Drafter de decodificacion especulativa |

La comparativa se limita a los modelos citados en la model card; no hay datos de rendimiento ni de contexto de los modelos base en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo sin censura: los rechazos estan eliminados de los pesos y puede responder a peticiones daninas. No es apto para servicios publicos sin filtros externos.
- El autor no probo el comportamiento de rechazo en este contenedor concreto.
- Riesgo de alucinacion: no hay evaluacion publicada de fidelidad ni de tasas de alucinacion.
- Limitacion de idioma: la model card no lista idiomas soportados; en las pruebas en ruso aparecieron aproximadamente siete palabras en ingles o transliteraciones latinas en unas 1.950 palabras.
- El overlay de proteccion mantiene diez expertos en BF16 elegidos a partir de mediciones sobre Qwen4-35B-A3B original, no sobre Unbound; el autor no volvio a medir los expertos atipicos para el fine-tune.
- Sin cabeza MTP: la decodificacion especulativa depende unicamente de DFlash2.
- Formato propietario: el contenedor `.rad` solo se sirve con Radiance; no hay soporte documentado en vLLM, llama.cpp, Ollama o TGI.
- Restriccion de atribucion: el fichero NOTICE pide mantener la atribucion "Qwen4-35B-A3B-Unbound by nokeep" con enlace a https://nokeep.ai, y que quien ofrezca el modelo como servicio alojado, API o parte de un producto lo acredite por su nombre.
- El repositorio del conversor de Radiance no declara licencia en su pagina; este repositorio contiene el contenedor convertido, no el conversor.
- Sin benchmarks ni pruebas de contexto largo: las cifras de velocidad son observaciones del autor en un unico entorno.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la probabilidad de soporte comunitario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VND3200/Qwen4-35B-A3B-Unbound-v1.4-Radiance-IQR-V4-DFlash2
- Modelo base Unbound: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Sitio de nokeep: https://nokeep.ai
- Imagen de Radiance: `stilldeadcode/radiance:2.5.0` (referenciada en la model card; no se proporciona URL)
