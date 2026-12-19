# sh0wie/NemoChonk-Nano-95B-A7B-Preview-REAP-384-Flex-Q4-MXFP4-MTP-MLX

## Resumen

NemoChonk-Nano-95B-A7B-Preview-REAP-384-Flex-Q4-MXFP4-MTP-MLX es una cuantizacion y poda del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario sh0wie. Se trata de una arquitectura MoE (mixture of experts) de 95.000 millones de parametros totales con aproximadamente 7.000 millones de parametros activos por token, disenada para generacion de texto y orientada al ecosistema Apple Silicon mediante la libreria MLX.

La build aplica una poda no uniforme por capas (REAP-Flex) que reduce el numero de expertos en el tronco de 512 a una media de 384 por capa (10.752 expertos totales en 28 capas MoE), manteniendo la cabeza MTP sin podar con 512 expertos. Ademas incorpora router healing mediante destilacion KL dispersa contra el modelo maestro de 512 expertos. El resultado ocupa 37,78 GiB en disco (frente a 49,0 GiB del modelo sin podar en Q4-MXFP4) y cabe en Macs de 48 GB de memoria unificada.

Es relevante porque demuestra que una poda adaptativa por capas combinada con router healing y una cabeza MTP intacta permite reducir el tamano del modelo un 22,8% manteniendo un 94,82% de acuerdo con el modelo original y una tasa de aceptacion de decodificacion especulativa de 2,40x, igual que el modelo sin podar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas de atencion y expertos dispersos; incluye cabeza MTP (multi-token prediction) para decodificacion especulativa |
| Parametros totales | 95B (segun el nombre del modelo base; no verificado en la model card) |
| Parametros activos | 7B (segun el nombre del modelo base; no verificado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4 affine en el tronco denso (group_size=64) y MXFP4 en los expertos |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | mistral-5-ecosystem-open-weight-license (hereda de mistralai/NemoChonk-Nano-95B-A7B-Preview) |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 28 capas MoE en el tronco, cada una con hasta 512 expertos en la version original, mas una capa MTP con 512 expertos. Esta build concreta aplica una poda no uniforme por capas: las capas de mayor entropia conservan hasta 496 de 512 expertos, mientras que las capas mas nitidas se podan hasta 288. La asignacion por capa es `[496, 480, 480, 464, 480, 432, 416, 384, 416, 336, 368, 352, 384, 368, 400, 288, 400, 336, 400, 368, 352, 304, 320, 320, 336, 336, 352, 384]`, con un total de 10.752 expertos (media de 384 por capa). La cabeza MTP se mantiene intacta con 512 expertos.

El proceso de poda se acompana de router healing: destilacion KL dispersa de extremo a extremo sobre `gate.weight`, `router_biases` y `routed_expert_norm.weight` contra el profesor sin podar de 512 expertos, con routing straight-through L2 a nivel de capa. Los expertos MXFP4 nativos no se modifican. La evaluacion se calibro sobre 768.758 tokens de trazas de codigo multi-turno y se valido sobre 64 trazas retenidas de 13 repositorios no vistos, con 4 sondas de codigo deterministas y decodificacion especulativa MTP-3 voraz. No se dispone de informacion sobre el numero total de tokens de preentrenamiento del modelo base ni sobre el uso de RLHF o DPO.

## Capacidades

- Generacion de texto en 10 idiomas: ingles, frances, aleman, espanol, portugues, italiano, japones, coreano, ruso y chino.
- Razonamiento y generacion de codigo, con evaluacion especifica en sondas de codigo deterministas (rutas, reintentos, escape, UTF-8).
- Decodificacion especulativa mediante cabeza MTP con profundidad 3, con longitud de aceptacion medida de 2,40x.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles en la informacion proporcionada.
- Modo de pensamiento explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en local sobre Apple Silicon: el modelo cabe en Macs de 48 GB de memoria unificada (~40,6 GB de pico) y puede ejecutarse con MLX en portatiles y equipos de escritorio Apple, permitiendo asistencia de codigo sin conexion a la nube.
- Generacion de codigo en pipelines de desarrollo: la tasa de exito 4/4 en las sondas deterministas de codigo (rutas, reintentos, escape, UTF-8) lo hace adecuado para tareas de generacion y reparacion de codigo en entornos controlados.
- Decodificacion especulativa de baja latencia: la cabeza MTP sin podar con aceptacion de 2,40x permite acelerar la generacion en produccion en el runtime chonkmetal, reduciendo el numero de pasos de decodificacion necesarios.
- Atencion al cliente multilingue: soporta 10 idiomas, lo que permite atender conversaciones en ingles, frances, aleman, espanol, portugues, italiano, japones, coreano, ruso y chino con un unico modelo.
- Prototipado e investigacion de poda MoE: la asignacion por capa declarada en `config.json` (`moe.per_layer_num_experts`) y las metricas de acuerdo y divergencia KL la convierten en una referencia reproducible para estudiar poda no uniforme y router healing.
- Despliegue en entornos con memoria limitada: la reduccion del 22,8% en tamano frente al modelo sin podar Q4-MXFP4 permite servir el modelo en hardware donde la version completa no cabria.
- Evaluacion comparativa de variantes: las builds REAP-384, REAP-448 y REAP-384-Flex de la misma coleccion permiten comparar uniformidad frente a adaptatividad por capa con el mismo runtime.

## Benchmarks y rendimiento

Evaluacion sobre 64 trazas retenidas de 13 repositorios no vistos, 4 sondas de codigo deterministas y decodificacion especulativa MTP-3 voraz:

| Build | Expertos (tronco / MTP) | Tamano MLX | VRAM estimada | Acuerdo retenido | Divergencia KL | Codigo (4 sondas) | Aceptacion MTP-3 | Runtimes |
|---|---|---:|---:|---:|---:|---:|---:|---|
| Stock 512 (base) | 512 / 512 | 49,0 GiB | ~52 GB | 100,00% | 0,0000 | 4/4 | 2,40x | oMLX, mlx-lm, llama.cpp, chonkmetal |
| REAP-448 (uniforme + router healing) | 448 / 448 | 43,2 GiB | ~46 GB | 94,78% | 0,0152 | 4/4 | 2,10x | oMLX, mlx-lm, llama.cpp, chonkmetal |
| REAP-384 (uniforme + router healing) | 384 / 384 | 37,4 GiB | ~40 GB | 92,28% | 0,0329 | 3/4 | 2,34x | oMLX, mlx-lm, llama.cpp, chonkmetal |
| REAP-384-Flex (adaptativo + MTP-512 + healing) | 256 a 512 (media 384) / 512 | 37,8 GiB | ~40,5 GB | 94,82% | 0,0193 | 4/4 | 2,40x | chonkmetal (no uniforme nativo) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 40,6 GB de pico en Apple Silicon con memoria unificada; la model card indica ~40,5 GB estimados.
- GPU recomendadas: Macs Apple Silicon con 48 GB de memoria unificada o mas; en Macs de 64 GB o superior el rendimiento es mayor. No se especifican GPU NVIDIA porque el formato es MLX.
- Cabe en GPU consumer: si, en Apple Silicon de 48 GB o mas; no disponible para GPU NVIDIA en este formato.
- Opciones de despliegue: chonkmetal (runtime nativo para expertos no uniformes, obligatorio para esta build). Las builds uniformes REAP-384 y REAP-448 de la misma coleccion son compatibles con oMLX, mlx-lm y llama.cpp.
- Latencia y throughput: no disponibles como valores absolutos; la decodificacion especulativa MTP-3 alcanza una aceptacion de 2,40x, igual que el modelo sin podar.
- Tamano de descarga: 37,78 GiB (-22,8% frente a 49,0 GiB del Q4-MXFP4 sin podar; -36,8% frente a 59,8 GiB en BF16).

## Comparativa con modelos similares

| Modelo | Parametros | Expertos (tronco / MTP) | Contexto | Acuerdo vs base | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview (stock 512) | 95B totales / 7B activos | 512 / 512 | no disponible | 100,00% | mistral-5-ecosystem-open-weight-license | Hugging Face, Q4-MXFP4 49,0 GiB |
| REAP-448 (uniforme + router healing) | 95B totales / 7B activos | 448 / 448 | no disponible | 94,78% | mistral-5-ecosystem-open-weight-license | Hugging Face, 43,2 GiB |
| REAP-384 (uniforme + router healing) | 95B totales / 7B activos | 384 / 384 | no disponible | 92,28% | mistral-5-ecosystem-open-weight-license | Hugging Face, 37,4 GiB |
| REAP-384-Flex (esta build) | 95B totales / 7B activos | 256 a 512 (media 384) / 512 | no disponible | 94,82% | mistral-5-ecosystem-open-weight-license | Hugging Face, 37,8 GiB |

## Limitaciones y advertencias

- Compatibilidad de runtime restringida: al tener conteos de expertos variables por capa (`moe.per_layer_num_experts`) y 512 expertos en la cabeza MTP, solo funciona en chonkmetal. Para oMLX, mlx-lm o llama.cpp hay que usar las builds uniformes REAP-384 o REAP-448.
- Dependencia de Apple Silicon: el formato MLX y la libreria mlx limitan el despliegue a hardware Apple; no es directamente ejecutable en GPU NVIDIA sin conversion.
- Riesgo de alucinacion: no se han publicado evaluaciones de alucinacion en la informacion disponible.
- Perdida de fidelidad frente al modelo base: el acuerdo retenido es del 94,82% con divergencia KL de 0,0193, lo que implica un 5,18% de desviacion respecto al modelo sin podar.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Restricciones de licencia: la licencia mistral-5-ecosystem-open-weight-license puede imponer condiciones para uso comercial; debe revisarse el archivo LICENSE.md antes de desplegar en produccion.
- Longitud de contexto: no disponible, por lo que no se puede garantizar el rendimiento en conversaciones o documentos largos.
- Modelo en preview: el nombre del modelo base incluye "Preview", lo que sugiere que la version subyacente no es final.
- Repositorio sin adopcion: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion por terceros.

## Enlaces

- Hugging Face: https://huggingface.co/sh0wie/NemoChonk-Nano-95B-A7B-Preview-REAP-384-Flex-Q4-MXFP4-MTP-MLX
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Build uniforme REAP-384: https://huggingface.co/sh0wie/NemoChonk-Nano-95B-A7B-Preview-REAP-384-Q4-MXFP4-MTP-MLX
- Build uniforme REAP-448: https://huggingface.co/sh0wie/NemoChonk-Nano-95B-A7B-Preview-REAP-448-Q4-MXFP4-MTP-MLX
- Licencia: LICENSE.md en el repositorio de Hugging Face
