# WaveCut/Qwen4-35B-A3B-NVFP4-Abliterated-NInfer.all

## Resumen

Qwen4-35B-A3B-NVFP4-Abliterated-NInfer.all es un artefacto de inferencia empaquetado por WaveCut para NInfer-all, el fork de NInfer mantenido por iamwavecut. Se trata de una cuantizacion NVFP4 (ModelOpt) del modelo Qwen4-35B-A3B de Qwen, a la que se han editado siete matrices BF16 de salida de atencion para eliminar rechazos ("abliteration"). El checkpoint deriva de Integral-Inference/Qwen4-35B-A3B-NVFP4 y de la edicion de satellitedown/Qwen4-35B-A3B-NVFP4-Abliterated.

El modelo base es una mezcla de expertos (MoE) de 35.000 millones de parametros totales con unos 3.000 millones activos por token: 40 capas, de las cuales 30 son Gated DeltaNet y 10 son atencion dispersa, con 256 expertos enrutados por capa y un experto compartido. Incluye ademas una torre de vision, un embedding de n-gramas con hashing y un bloque MTP (multi-token prediction) para decodificacion especulativa. La licencia es Apache 2.0 y el pipeline declarado es image-text-to-text, por lo que el modelo acepta entradas de imagen y texto.

La relevancia de este repositorio es operativa: sus pesos NVFP4 estan pensados para ejecutarse en GPUs consumer de la gama RTX (4090, 5090, 3090 segun las etiquetas del autor), reduciendo las necesidades de VRAM frente a las alternativas en BF16 o FP8. No obstante, requiere el fork NInfer-all: las versiones estandar de NInfer rechazan estos ficheros, y el motor aplica los codigos NVFP4 y las escalas por bloque en el propio dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: 40 capas (30 Gated DeltaNet + 10 atencion dispersa), torre de vision, bloque MTP y embedding de n-gramas con hashing |
| Parametros totales | 35B (familia Qwen4-35B-A3B) |
| Parametros activos | ~3B por token (8 de 256 expertos enrutados mas 1 experto compartido) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (codigos NVFP4 con escalas por bloque y multiplicador FP32 por matriz) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Artefactos propietarios de NInfer v3 (libreria `ninfer`), tamanos de repo de 46,4 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE de 40 capas: 30 capas usan Gated DeltaNet (una forma de atencion lineal/recurrente) y 10 usan atencion dispersa. Cada capa dispone de 256 expertos enrutados, de los que se activan 8 por token, mas un experto compartido, lo que arroja aproximadamente 3.000 millones de parametros activos sobre 35.000 millones totales. Ademas incorpora un embedding de n-gramas con hashing, una torre de vision y un bloque MTP orientado a decodificacion especulativa.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre el uso de RLHF, DPO u otras fases de alineamiento. La particularidad tecnica de este checkpoint es la abliteration: sobre la cuantizacion NVFP4 de Integral-Inference se editaron siete matrices BF16 de proyeccion de salida de atencion para suprimir respuestas de rechazo. El autor del checkpoint reporta 21 rechazos sobre 340 prompts reservados frente a 285 del modelo sin editar, con una divergencia KL de 0,00816 en respuestas inocuas; estos valores son del autor del checkpoint y NInfer no los ha verificado de forma independiente.

Los artefactos conservan los expertos enrutados tal y como los almacena el checkpoint (codigos NVFP4, escalas por bloque y multiplicador FP32), y el motor realiza la multiplicacion in situ. El bloque MTP se actualizo el 7 de diciembre de 2026 con los pesos que Qwen publico ese dia, tomados de Qwen/Qwen4-35B-A3B-FP8 (revision `aeea6b31`); el resto de pesos no cambio.

## Capacidades

- Generacion de texto y razonamiento multimodal: el pipeline es image-text-to-text y el artefacto incluye la torre de vision.
- Mezcla de expertos con ~3B parametros activos, orientada a latencia baja con calidad de un modelo de 35B.
- Decodificacion especulativa mediante el bloque MTP incluido en cada fichero, con cabeza de propuesta.
- Atributos "abliterated": reduccion de rechazos tras editar siete matrices de salida de atencion.
- Soporte de cuantizacion NVFP4 con ejecucion acelerada en GPUs RTX serie 30/40/50 segun las etiquetas del autor.
- Tool calling, function calling, soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo de razonamiento (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en estacion de trabajo con RTX 4090 o RTX 5090: gracias a la cuantizacion NVFP4 y a los ~3B parametros activos, el modelo puede ejecutarse en una GPU consumer de gran memoria, algo inviable para el modelo completo en BF16.
- Analisis de documentos con imagenes: al incluir torre de vision y admitir entradas image-text-to-text, sirve para extraer informacion de capturas, diagramas o documentos escaneados junto con preguntas en lenguaje natural.
- Generacion de codigo asistida en local: el modelo puede integrarse en un IDE o en un flujo de revision de codigo que se ejecute en la propia maquina del desarrollador, evitando enviar codigo a servicios externos.
- Aplicaciones con requisitos estrictos de disponibilidad de contenido: la edicion "abliterated" reduce los rechazos (21 frente a 285 en la medicion del autor), lo que resulta util en investigacion sobre seguridad y en aplicaciones donde los falsos rechazos son costosos; debe revisarse caso a caso.
- Prototipado de agentes con decodificacion especulativa: el bloque MTP permite generar borradores de tokens y acelerar la inferencia en tareas de generacion larga, util cuando el throughput importa en bucles multi-turno.
- Evaluacion comparativa de cuantizaciones: este checkpoint sirve como punto de comparacion frente a las otras variantes publicadas por el mismo autor (NVFP4 stock de NVIDIA, GGUF IQ3_XXS de 16,10 GiB y Q4_K_M de 22,31 GiB) para medir el efecto de la cuantizacion y de la edicion en calidad y velocidad.
- Inferencia en entornos con GPU Volta o Pascal: la imagen Docker `cuda12.9` de NInfer-all cubre estas arquitecturas, lo que permite desplegar el modelo en hardware mas antiguo siempre que la memoria lo permita.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor del checkpoint base solo reporta metricas de rechazo (21 de 340 prompts frente a 285 del modelo sin editar) y divergencia KL de 0,00816 en respuestas inocuas, sin comparaciones estandar de MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 46,4 GB, lo que sugiere un espacio en disco de ese orden; no se proporciona una cifra de VRAM pico en la informacion disponible. Con cuantizacion NVFP4 (4 bits por parametro en los expertos) el modelo deberia requerir del orden de 20-25 GB de VRAM, estimacion no confirmada por el autor.
- GPUs recomendadas: las etiquetas del autor citan RTX 5090, RTX 4090 y RTX 3090. Para arquitecturas Pascal y Volta NInfer-all ofrece una imagen Docker con CUDA 12.9.
- Cabe en GPU consumer: si, segun las etiquetas, en RTX 3090, 4090 y 5090.
- Opciones de despliegue: exclusivamente NInfer-all (fork de iamwavecut). El autor indica que NInfer estandar rechaza estos ficheros. Distribucion mediante releases en GitHub o imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (y `cuda12.9` para Pascal y Volta).
- Latencia y throughput: no se detallan cifras concretas en la informacion proporcionada; el autor menciona velocidades medidas el 2026-12-07 que requieren commits concretos de NInfer-all.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion / formato | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WaveCut/Qwen4-35B-A3B-NVFP4-Abliterated-NInfer.all (este) | 35B totales, ~3B activos | NVFP4, artefactos NInfer v3 | no disponible | Apache 2.0 | Solo NInfer-all |
| WaveCut/Qwen4-35B-A3B-NVFP4-NInfer-all (cuantizacion NVFP4 stock de NVIDIA) | 35B totales, ~3B activos | NVFP4, artefactos NInfer | no disponible | Apache 2.0 | Solo NInfer-all |
| WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-Uncensored-NInfer-all | 35B totales, ~3B activos | GGUF IQ3_XXS (16,10 GiB) | no disponible | Apache 2.0 | Solo NInfer-all |
| WaveCut/Qwen4-35B-A3B-Uncensored-DealignAI-Q4_K_M-NInfer-all | 35B totales, ~3B activos | GGUF Q4_K_M (22,31 GiB) | no disponible | Apache 2.0 | Solo NInfer-all |
| satellitedown/Qwen4-35B-A3B-NVFP4-Abliterated | 35B totales, ~3B activos | NVFP4 | no disponible | Apache 2.0 | Modelo base de este artefacto |

La comparativa se limita a las variantes del mismo modelo base citadas en la model card; no hay datos de rendimiento publicados que permitan rankearlas.

## Limitaciones y advertencias

- Compatibilidad restringida: el autor advierte explicitamente de que estas conversiones solo funcionan en NInfer-all; la version estandar de NInfer rechaza los ficheros.
- Requisitos de version: el modelo solo se ejecuta correctamente desde el commit `0a557e2424` de NInfer-all, y las velocidades documentadas requieren el commit `114783843a`; versiones anteriores fallaran al cargarlo.
- Abliteration como riesgo: eliminar las matrices de salida de atencion reduce la seguridad del modelo frente a contenido danino; la editora edicion no garantiza un comportamiento adecuado en casos de uso sensibles.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad o alucinacion; debe validarse antes de usar en produccion.
- Contexto e idiomas: no se especifica la longitud de contexto ni los idiomas soportados, lo que impide dimensionar aplicaciones de contexto largo o multilingues.
- Ficheros actualizados: el bloque MTP cambio el 2026-12-07; descargas anteriores包含了 un bloque MTP antiguo y deben repetirse. Ademas, la cache de contexto en disco y el perfil de expertos deben regenerarse porque el identificador del artefacto es nuevo.
- Licencia: Apache 2.0 no impone restricciones adicionales al uso comercial, pero la edicion de seguridad y las responsabilidades derivadas recaen en el usuario.
- Soporte limitado: la model card pide patrocinadores para cubrir el coste de alquiler de GPUs, lo que indica un mantenimiento con recursos limitados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-NVFP4-Abliterated-NInfer.all
- Modelo base (edicion abliterated): https://huggingface.co/satellitedown/Qwen4-35B-A3B-NVFP4-Abliterated
- Cuantizacion NVFP4 original: https://huggingface.co/Integral-Inference/Qwen4-35B-A3B-NVFP4
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version FP8 de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Commit `0a557e2424`: https://github.com/iamwavecut/ninfer-all/commit/0a557e24249e7d0fc3141054edcaf1e69eb1bed3
- Commit `114783843a`: https://github.com/iamwavecut/ninfer-all/commit/114783843a
- Repositorio NInfer upstream: https://github.com/Neroued/ninfer
- Documentacion de modelos NInfer-all: https://iamwavecut.github.io/ninfer-all/docs/models.html#qwen4-35b-a3b
- Variante NVFP4 stock de NVIDIA: https://huggingface.co/WaveCut/Qwen4-35B-A3B-NVFP4-NInfer-all
- Variante GSQ-RCO IQ3_XXS Uncensored: https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-Uncensored-NInfer-all
- Variante DealignAI Q4_K_M: https://huggingface.co/WaveCut/Qwen4-35B-A3B-Uncensored-DealignAI-Q4_K_M-NInfer-all
- Imagen Docker: `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (y `cuda12.9` para Pascal y Volta)
