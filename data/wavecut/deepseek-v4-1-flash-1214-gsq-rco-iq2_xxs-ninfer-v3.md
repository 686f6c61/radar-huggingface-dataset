# WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ2_XXS-NInfer-v3

## Resumen

DeepSeek-V4.1-Flash-1214 es una actualizacion de la familia DeepSeek-V4.1-Flash publicada por DeepSeek el 14 de diciembre de 2026. Este repositorio concreto, publicado por el usuario WaveCut, no es el modelo original sino un artefacto cuantizado en formato NInfer v3 (una variante de GGUF orientada al motor NInfer) derivado del GGUF GSQ-RCO IQ2_XXS de Atomic Chat, que a su vez cuantiza el modelo base de DeepSeek. El modelo es un transformer con mezcla de expertos (MoE) de gran tamano, con capacidades multimodales (pipeline image-text-to-text) y componentes adicionales como un drafter de decodificacion especulativa (DSpark) y una tabla Engram.

La relevancia de este artefacto es practica: permite ejecutar un modelo MoE de gran escala en GPUs de consumo y estaciones de trabajo (las etiquetas mencionan RTX 3090, RTX 4090, RTX 5090 y RTX Pro 6000) mediante cuantizacion mixta agresiva (IQ1_M, IQ2_XXS, IQ2_XS en los expertos enrutados) y decodificacion especulativa. El repositorio ocupa 137,34 GiB en un unico fichero `.ninfer` de 147.464.226.048 bytes, y requiere una version concreta de NInfer (`master` desde el commit `8b736a7a8`), ya que las builds estandar rechazan el fichero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con atencion latente, componentes Engram y DSpark, y torre de vision |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (las mediciones de perplejidad usan ventanas de 4.096 tokens) |
| Tipos de cuantizacion | Mixta: IQ1_M, IQ2_XXS, IQ2_XS (expertos enrutados); Q5_K (expertos compartidos, proyecciones Engram, tabla de tokens, cabeza de salida); Q8_0 (atencion latente, drafter); FP32 (router, compresores, indexadores, matrices de hiperconexion, normas, attention sinks); BF16 (torre de vision y aligner); MXFP4 (expertos del drafter) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | NInfer v3 (`.ninfer`, 137,34 GiB en un unico fichero); derivado de GGUF GSQ-RCO IQ2_XXS |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4.1-Flash-1214, una actualizacion de diciembre de 2026 de la familia DeepSeek-V4.1-Flash. La arquitectura es un transformer con mezcla de expertos: el artefacto describe 40 bloques con 384 expertos enrutados cada uno, con expertos compartidos adicionales y atencion latente. Incluye componentes propios de la familia: una tabla Engram (descrita por el SHA-256 de sus filas, `7deeffdb8df6c375fcffa8d0a43799063461dacc26b58b76fcdb2343c267407e`, publicada en un repositorio separado), un drafter DSpark de tres bloques para decodificacion especulativa y una torre de vision con aligner en BF16.

La cuantizacion de este artefacto procede de Atomic Chat: adapta las asignaciones RCO de ISTA-DASLab de la version 1017 a la 1214, con una matriz de importancia medida sobre 1214 y una cabeza de salida seleccionada por GSQ. Los expertos enrutados se reparten en IQ1_M (60 de los 120 bancos), IQ2_XXS (42) e IQ2_XS (18), sumando 123,0 GiB. El drafter se almacena en Q8_0 con expertos enrutados MXFP4. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de gran escala.
- Capacidades multimodales de imagen a texto: el pipeline es `image-text-to-text` e incluye torre de vision y aligner en BF16.
- Decodificacion especulativa mediante el drafter DSpark incluido en el artefacto.
- Memoria externa tipo Engram: el modelo referencia su tabla por SHA-256 y la lee de un repositorio separado.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en GPU de consumo: el artefacto esta disenado para ejecutarse en RTX 3090, RTX 4090, RTX 5090 y RTX Pro 6000 gracias a la cuantizacion mixta IQ1_M/IQ2_XXS/IQ2_XS de los expertos enrutados, que reduce el peso a 137,34 GiB en disco.
- Despliegue con decodificacion especulativa: el drafter DSpark incluido permite acelerar la generacion autoregresiva en entornos NInfer, reduciendo la latencia por token en comparacion con decodificacion estandar.
- Procesamiento de imagenes y texto: al incluir torre de vision en BF16, el modelo puede usarse en tareas image-text-to-text como descripcion de imagenes o preguntas sobre documentos visuales.
- Evaluacion de cuantizaciones: el artefacto publica metricas de perplejidad y acuerdo top-1 frente al modelo original, lo que lo hace util para estudiar el impacto de la cuantizacion en modelos MoE de gran escala.
- Investigacion sobre atencion latente y mezcla de expertos: la representacion detallada por componente (router, compresores, indexadores, hiperconexion en FP32) facilita analisis de sensibilidad por capa.
- Uso comercial bajo licencia MIT: al heredar licencia MIT, el artefacto puede integrarse en productos propietarios siempre que se cumplan las condiciones de atribucion.
- Memoria externa Engram: el mecanismo de tabla referenciada por hash permite experimentar con recuperacion de conocimiento externo sin aumentar el tamano del fichero de pesos.

## Benchmarks y rendimiento

Atomic Chat midio este GGUF con llama.cpp frente al modelo original (expertos MXFP4 nativos, pesos densos en BF16), usando 12 ventanas de 4.096 tokens cada una:

| Metrica | Cuantizado | Original | Diferencia |
|---|---|---|---|
| Perplejidad en texto neutro | 2,854 | 2,515 | +0,339 |
| Acuerdo top-1 en texto neutro | 85,2 % | referencia | -14,8 pp |
| Perplejidad en codigo | 2,093 | 1,896 | +0,197 |
| Acuerdo top-1 en codigo | 90,3 % | referencia | -9,7 pp |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero de pesos ocupa 137,34 GiB; se requiere al menos esa cantidad de memoria mas el espacio de trabajo para contexto y cache KV, por lo que en la practica se necesitan GPUs con 140 GiB o mas de VRAM o configuraciones multi-GPU.
- GPU recomendadas segun las etiquetas del autor: RTX 3090, RTX 4090, RTX 5090 y RTX Pro 6000. Estas etiquetas sugieren despliegues multi-GPU o con offloading; una unica RTX 4090 (24 GB) no puede alojar el fichero completo.
- Cabe en consumer GPU: no en una sola unidad; si en configuraciones multi-GPU de consumo o en RTX Pro 6000 (96 GB) con offloading parcial.
- Opciones de despliegue: NInfer (rama `master` desde el commit `8b736a7a8` o release nativa); las builds estandar de NInfer rechazan el fichero. El formato `.ninfer` no es compatible directamente con llama.cpp, vLLM, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Pesos | Cuantizacion | Tamano en disco | Licencia | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 GSQ-RCO IQ2_XXS NInfer v3 (este) | DeepSeek-V4.1-Flash-1214 (2026-12-14) | IQ1_M, IQ2_XXS, IQ2_XS en expertos; Q5_K/Q8_0/FP32 en resto | 137,34 GiB | MIT | Drafter DSpark en Q8_0 con expertos MXFP4; tabla Engram 1214 |
| DeepSeek-V4.1-Flash-1017 GSQ-RCO IQ1_M NInfer v3 | DeepSeek-V4.1-Flash-1017 | IQ1_S a IQ2_S | 117,18 GiB | MIT | Drafter STQ de beamster; tabla Engram 1017 |
| GGUF GSQ-RCO de Atomic Chat | DeepSeek-V4.1-Flash-1214 | IQ2_XXS con tabla Q3_K | no disponible | MIT | Mediciones de perplejidad publicadas en metrics.json |

## Limitaciones y advertencias

- Requiere una build concreta de NInfer (`master` desde el commit `8b736a7a8`); las builds estandar rechazan el fichero, lo que limita la portabilidad.
- El frontend de DeepSeek en NInfer renderiza los prompts del encoder de 1017 y no distingue el cambio del encoder de 1214, que conserva tokens de control solo donde los escribe la plantilla; esto puede afectar a mensajes con tokens especiales.
- La cuantizacion IQ1_M/IQ2_XXS/IQ2_XS degrada la perplejidad frente al original (2,854 frente a 2,515 en texto neutro) y reduce el acuerdo top-1 al 85,2 %, con riesgo asociado de mayor alucinacion y errores en tareas sensibles.
- La tabla Engram no esta incluida en el fichero: debe descargarse del repositorio separado y verificarse por SHA-256; sin ella el modelo no funciona correctamente.
- El modelo base es una actualizacion de diciembre de 2026; no hay informacion sobre sesgos, idiomas soportados ni evaluaciones de seguridad en la informacion disponible.
- Licencia MIT: permite uso comercial, pero el artefacto hereda las obligaciones de atribucion y no se han documentado restricciones adicionales del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria del artefacto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-GSQ-RCO-IQ2_XXS-NInfer-v3
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- GGUF de Atomic Chat: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF
- Metricas de Atomic Chat: https://huggingface.co/AtomicChat/DeepSeek-V4.1-Flash-1214-GSQ-RCO-GGUF/blob/main/metrics.json
- Repositorio NInfer: https://github.com/Neroued/ninfer
- Rama NInfer-all: https://github.com/iamwavecut/ninfer-all
- Artefacto 1017 IQ1_M: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1017-GSQ-RCO-IQ1_M-NInfer-v3
- Tabla Engram 1214: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-1214-Engram-IQ4_NL-NInfer-v3
- Tabla Engram 1017: https://huggingface.co/WaveCut/DeepSeek-V4.1-Flash-Engram-IQ4_NL-NInfer-v3
