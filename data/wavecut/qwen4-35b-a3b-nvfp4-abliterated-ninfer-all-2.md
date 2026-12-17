# WaveCut/Qwen4-35B-A3B-NVFP4-Abliterated-NInfer-all

## Resumen

Qwen4-35B-A3B-NVFP4-Abliterated-NInfer-all es un artefacto de inferencia publicado por WaveCut para su motor NInfer-all (fork de NInfer), que empaqueta el checkpoint Qwen4-35B-A3B en cuantizacion NVFP4 de ModelOpt tras un proceso de "abliteration" que elimina matrices de atencion para reducir rechazos. El modelo subyacente, Qwen4-35B-A3B, es un mixto de expertos (MoE) de 35.000 millones de parametros totales con aproximadamente 3.000 millones activos por token, 40 capas (30 Gated DeltaNet y 10 de atencion dispersa), 256 expertos enrutados de los cuales se activan 8 mas un experto compartido, torre de vision y bloque MTP (multi-token prediction).

La relevancia de este artefacto es doble: por un lado, mantiene los expertos enrutados en el formato NVFP4 original (codigos y escalas de bloque con multiplicador FP32 por matriz), lo que permite ejecutar el modelo con precision de 4 bits en GPUs de consumo como RTX 5090, RTX 4090 y RTX 3090; por otro, incorpora el bloque MTP actualizado por Qwen el 7 de diciembre de 2026, tomado de la release FP8, que habilita decodificacion especulativa con borradores. El repo ocupa 92,8 GB, tiene 21.953 descargas y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: 40 capas (30 Gated DeltaNet, 10 atencion dispersa), 256 expertos enrutados + 1 compartido, bloque MTP, torre de vision, embedding de n-gramas con hash |
| Parametros totales | 35B (35.000 millones) |
| Parametros activos | Aproximadamente 3B por token (8 expertos enrutados + 1 compartido) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (ModelOpt), con codigos y escalas de bloque NVFP4 y multiplicador FP32 por matriz |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Artefactos propietarios NInfer v3 (libreria `ninfer`), no GGUF ni safetensors estandar |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE hibrido de 40 capas que combina 30 capas Gated DeltaNet (una variante de atencion lineal con estado recurrente) con 10 capas de atencion dispersa. Cada capa MoE dispone de 256 expertos enrutados, de los que se activan 8 por token junto con un experto compartido, lo que da lugar a unos 3.000 millones de parametros activos sobre un total de 35.000 millones. Adicionalmente incorpora un embedding de n-gramas con hash, una torre de vision y un bloque MTP con cabeza de propuesta para decodificacion especulativa.

El checkpoint aqui publicado parte de la cuantizacion NVFP4 de Integral-Inference (ModelOpt) de Qwen4-35B-A3B. Sobre esa base, el autor del checkpoint base (satellitedown) edito siete matrices BF16 de salida de atencion para eliminar rechazos ("abliteration"); su model card reporta 21 rechazos sobre 340 prompts de validacion frente a 285 de la cuantizacion sin editar, y una divergencia KL de 0,00816 en respuestas inocuas. WaveCut no ha vuelto a medir esos numeros. Los archivos de este repo conservan los expertos enrutados tal como los almacena el checkpoint (codigos NVFP4, escalas de bloque y multiplicador FP32) y el motor los multiplica en sitio. El bloque MTP se actualizo el 7 de diciembre de 2026 con los pesos publicados por Qwen ese dia, tomados de Qwen/Qwen4-35B-A3B-FP8 (revision `aeea6b31`); el resto de pesos es identico byte a byte.

## Capacidades

- Generacion de texto y razonamiento multi-turno sobre una arquitectura MoE de 35B con unos 3B activos.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), gracias a la torre de vision incluida en cada archivo.
- Decodificacion especulativa mediante el bloque MTP con cabeza de propuesta, incluido en los artefactos.
- Ejecucion en GPUs de consumo (RTX 5090, RTX 4090, RTX 3090) gracias a la cuantizacion NVFP4.
- Reduccion de rechazos en prompts sensibles por la edicion de siete matrices de atencion (abliteration).
- Soporte de tool calling, agentes, capacidades multilingues y modo de razonamiento: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en estaciones de trabajo con RTX 4090 o RTX 5090: el formato NVFP4 y los 3B parametros activos permiten ejecutar un MoE de 35B en VRAM de consumo, adecuado para prototipado y desarrollo sin depender de la nube.
- Asistentes conversacionales con requisitos laxos de filtrado: la edicion de matrices reduce los rechazos (21 frente a 285 en la validacion del autor del checkpoint), util en entornos de investigacion sobre seguridad y alineacion donde se necesita medir el comportamiento sin bloqueos.
- Investigacion sobre abliteration y alineacion: el artefacto permite reproducir y comparar el efecto de editar matrices de atencion sobre un MoE cuantizado a 4 bits, con una divergencia KL reportada de 0,00816 en respuestas inocuas.
- Evaluacion de decodificacion especulativa con MTP: al incluir el bloque MTP actualizado, sirve para medir aceleraciones de decodificacion con borradores en el motor NInfer-all.
- Pipelines multimodales ligeros: la torre de vision integrada permite tareas de image-text-to-text en local, aunque la informacion disponible no detalla el contexto maximo ni los idiomas.
- Benchmarking de cuantizacion NVFP4 frente a GGUF: el autor publica seis conversiones GGUF del mismo modelo (UD-IQ1_S, UD-IQ4_XS, UD-Q4_K_M, Q8_0, GSQ-RCO IQ2_S e IQ3_S), lo que facilita comparar precision y velocidad entre formatos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada por el autor del checkpoint base es la tasa de rechazos (21 de 340 prompts frente a 285 de la cuantizacion sin editar) y la divergencia KL de 0,00816 en respuestas inocuas, que WaveCut no ha vuelto a medir.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo ocupa 92,8 GB en disco, aunque los pesos NVFP4 de los expertos enrutados permiten un footprint menor en VRAM durante la inferencia. El dato exacto de VRAM en ejecucion no se proporciona.
- GPUs objetivo declaradas en los tags: RTX 5090, RTX 4090 y RTX 3090.
- Cabe en GPU de consumo: si, segun los tags del autor, en las tres GPUs mencionadas.
- Opciones de despliegue: exclusivamente NInfer-all (fork de iamwavecut/ninfer), desde sus releases de GitHub o mediante la imagen Docker `ghcr.io/iamwavecut/ninfer-all`. El NInfer upstream no soporta estos archivos; las builds estandar de NInfer rechazan la familia de modelo y los formatos `gguf_*`, que solo existen en NInfer-all. Build compatible: 2026-12-17.4; commits requeridos: `0a557e2424` para cargar los archivos y `114783843a` para las velocidades del 7 de diciembre de 2026.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repositorio (Qwen4-35B-A3B-NVFP4-Abliterated-NInfer-all) | 35B totales, ~3B activos | no disponible | NInfer v3 (NVFP4) | Apache 2.0 | Solo NInfer-all |
| Qwen4-35B-A3B-UD-IQ1_S-NInfer-all (WaveCut) | 35B totales, ~3B activos | no disponible | NInfer (conversion de GGUF UD-IQ1_S) | Apache 2.0 | NInfer-all |
| Qwen4-35B-A3B-UD-Q4_K_M-NInfer-all (WaveCut) | 35B totales, ~3B activos | no disponible | NInfer (conversion de GGUF UD-Q4_K_M) | Apache 2.0 | NInfer-all |
| Qwen4-35B-A3B-Q8_0-NInfer-all (WaveCut) | 35B totales, ~3B activos | no disponible | NInfer (conversion de GGUF Q8_0) | Apache 2.0 | NInfer-all |

La diferencia principal frente a las seis conversiones GGUF del mismo autor es que este repositorio conserva los expertos enrutados en NVFP4 nativo con escalas de bloque y multiplicador FP32, incorpora la edicion abliterated y el bloque MTP actualizado, mientras que las conversiones GGUF parten de la release estandar sin editar.

## Limitaciones y advertencias

- Dependencia exclusiva de NInfer-all: los archivos no cargan en NInfer upstream ni en motores estandar como llama.cpp, vLLM u Ollama; requieren el fork y una build concreta (2026-12-17.4 o superior).
- La edicion abliterated modifica el comportamiento del modelo de forma deliberada; aunque reduce rechazos, puede alterar respuestas en dominios sensibles y no ha sido revalidada por WaveCut (los numeros son del autor del checkpoint).
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- Idiomas soportados y longitud de contexto: no disponibles; esto limita la planificacion de despliegues multilingues o con ventanas largas.
- Los archivos descargados antes del 7 de diciembre de 2026 contienen el bloque MTP antiguo y deben descargarse de nuevo; el identificador de artefacto cambio, por lo que caches de disco y perfiles de expertos previos se reinician.
- El autor solicita patrocinio para costear las GPUs de prueba de NInfer-all, lo que indica que el mantenimiento del motor depende de financiacion externa.
- Licencia Apache 2.0: permite uso comercial, pero la responsabilidad sobre el comportamiento del modelo abliterated recae en el usuario.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-NVFP4-Abliterated-NInfer-all
- Modelo base: https://huggingface.co/satellitedown/Qwen4-35B-A3B-NVFP4-Abliterated
- Cuantizacion NVFP4 original: https://huggingface.co/Integral-Inference/Qwen4-35B-A3B-NVFP4
- Modelo Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Release FP8 con el bloque MTP actualizado: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Commit del bloque MTP: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f
- NInfer upstream: https://github.com/Neroued/ninfer
- NInfer-all (fork): https://github.com/iamwavecut/ninfer-all
- Release compatible: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Commit de carga: https://github.com/iamwavecut/ninfer-all/commit/0a557e24249e7d0fc3141054edcaf1e69eb1bed3
- Commit de velocidades: https://github.com/iamwavecut/ninfer-all/commit/114783843a
- Conversiones GGUF del mismo autor: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ1_S-NInfer-all, https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-all, https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-Q4_K_M-NInfer-all, https://huggingface.co/WaveCut/Qwen4-35B-A3B-Q8_0-NInfer-all, https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ2_S-NInfer-all, https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ3_S-NInfer-all
