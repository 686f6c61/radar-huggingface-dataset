# WaveCut/Qwen4-35B-A3B-NVFP4-Abliterated-NInfer-v3

## Resumen

Qwen4-35B-A3B-NVFP4-Abliterated-NInfer-v3 es un artefacto de inferencia publicado por WaveCut para el motor NInfer, derivado del checkpoint Qwen4-35B-A3B-NVFP4-Abliterated de satellitedown. Este, a su vez, es una cuantizacion ModelOpt NVFP4 de Qwen4-35B-A3B (modelo de Qwen) en la que se editaron siete matrices de salida de atencion en BF16 para eliminar rechazos. El modelo base es un mixtura de expertos de 35B parametros con unos 3B activos por token, torre de vision y bloque MTP.

El artefacto no es un modelo en sentido estricto, sino un par de ficheros preparados para el motor NInfer-all (rama master del repositorio iamwavecut/ninfer-all). Conserva los expertos enrutados tal como los almacena el checkpoint: codigos NVFP4 de 4 bits E2M1, escalas de bloque E4M3 y un multiplicador FP32 por matriz, que el motor multiplica en su lugar. Incluye la torre de vision y el bloque MTP con su cabeza de propuesta para decodificacion especulativa.

Su relevancia es doble: por un lado, demuestra un flujo de cuantizacion NVFP4 orientado a GPUs consumer (RTX 5090, 4090, 3090) con velocidades declaradas de hasta 517 tok/s en primera respuesta; por otro, la variante abliterated elimina rechazos mediante una edicion quirurgica de pesos. El repositorio ocupa 46,4 GB y contiene dos ficheros de 21,77 y 21,46 GiB que solo difieren en las matrices de hiperconexion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixtura de expertos (MoE) con 40 capas: 30 Gated DeltaNet y 10 de atencion dispersa; 256 expertos enrutados, 8 activos mas un experto compartido por token; embedding n-gram con hash; torre de vision; bloque MTP |
| Parametros totales | 35B |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits E2M1 con escalas de bloque E4M3 y multiplicador FP32 por matriz) en los expertos enrutados; proyecciones Q8 y tabla de tokens Q8 en NInfer; cabeza Q6 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors NVFP4 (artefactos NInfer v3); tamano de repo 46,4 GB, dos ficheros de 21,77 GiB y 21,46 GiB (HC8) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es una mixtura de expertos de 35B parametros con aproximadamente 3B activos por token. Consta de 40 capas: 30 capas Gated DeltaNet (atencion lineal con estado) y 10 capas de atencion dispersa. Cada capa alberga 256 expertos enrutados, de los cuales se activan ocho mas un experto compartido por token. Incorpora un embedding n-gram con hash, una torre de vision para entrada image-text-to-text y un bloque MTP (multi-token prediction) con cabeza de propuesta que habilita decodificacion especulativa.

El checkpoint intermedio de satellitedown aplica la cuantizacion ModelOpt NVFP4 de Integral-Inference sobre el modelo original y edita siete matrices de salida de atencion en BF16 para reducir rechazos. Segun la model card del checkpoint, esa edicion pasa de 285 rechazos a 21 sobre 340 prompts reservados, con una divergencia KL de 0,00816 en respuestas inocuas; estas cifras son del autor del checkpoint y NInfer no las ha vuelto a medir. El artefacto de WaveCut no reentrena: conserva los codigos NVFP4 y las escalas tal cual, y solo anade el empaquetado y las proyecciones Q8/Q6 propias de NInfer. No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF o DPO del modelo original.

## Capacidades

- Generacion de texto y razonamiento multi-turno con una ventana de contexto no especificada.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante la torre de vision incluida.
- Decodificacion especulativa mediante el bloque MTP y su cabeza de propuesta, con modo automatico de borradores.
- Comportamiento abliterated: responde a prompts que el modelo sin editar rechazaria (cuatro prompts limite con thinking desactivado fueron contestados, frente al rechazo de UD-IQ4_XS).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: la model card menciona prompts evaluados con thinking desactivado, lo que implica que el modelo base dispone de el; no se detalla su funcionamiento.

## Casos de uso

- Inferencia local en GPU consumer: el artefacto esta pensado para RTX 5090, 4090 y 3090 con NInfer-all. En una RTX 5090 alcanza 377,8 tok/s sin borradores y 517,0 tok/s con MTP automatico en primera respuesta, lo que permite usar un MoE de 35B en escritorio con latencia interactiva.
- Despliegue con expertos en memoria de host: con los expertos en RAM del sistema, la RTX 5090 mantiene 303,0 tok/s sin borradores y 461,5 tok/s con MTP, util para equipos con VRAM limitada que aceptan un compromiso de velocidad.
- Servicio de chat de baja latencia: la combinacion de 3B parametros activos y decodificacion especulativa MTP ofrece throughput alto por peticion, adecuado para asistentes conversacionales con muchos usuarios concurrentes en una sola GPU.
- Procesamiento de documentos con imagen: la torre de vision integrada permite extraer y razonar sobre texto en capturas, escaneos o diagramas dentro de un mismo pipeline image-text-to-text.
- Investigacion sobre alineacion y rechazos: la variante abliterated, con las metricas declaradas de rechazos (21 de 340) y divergencia KL (0,00816), sirve para estudiar el efecto de editar matrices de atencion sobre el comportamiento de rechazo sin reentrenar.
- Evaluacion de cuantizacion NVFP4: el par de ficheros (normal y HC8) y su perplejidad medida sobre los primeros 40.000 bytes de wikitext/00.txt (6,578590 y 6,648882) permiten comparar el impacto de la cuantizacion frente a conversiones GGUF como UD-IQ4_XS (6,504584).
- Prototipado de decodificacion especulativa: el bloque MTP incluido en cada fichero facilita experimentar con borradores automaticos y medir su ganancia (por ejemplo, de 228,0 a 322,9 tok/s en RTX 4090).

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). Los datos disponibles son de velocidad, perplejidad y rechazos:

| Metrica | Este repositorio (HC8) | UD-IQ4_XS | GSQ-RCO IQ2_S |
|---|---:|---:|---:|
| Perplejidad, primeros 40.000 bytes de wikitext/00.txt | 6,648882 (6,578590 en el fichero normal) | 6,504584 | no disponible |
| RTX 5090, sin borradores (tok/s) | 377,8 | 348,5 | no ejecutado |
| RTX 5090, MTP automatico (tok/s) | 517,0 | 468,3 | no ejecutado |
| RTX 5090, expertos en host, sin borradores (tok/s) | 303,0 | 289,1 | no ejecutado |
| RTX 5090, expertos en host, MTP automatico (tok/s) | 461,5 | 444,6 | no ejecutado |
| RTX 4090, sin borradores (tok/s) | 228,0 | 240,1 | 274,6 |
| RTX 4090, MTP automatico (tok/s) | 322,9 | 350,0 | 383,2 |
| RTX 3090, sin borradores (tok/s) | 159,4 | no ejecutado | 183,1 |
| RTX 3090, MTP automatico (tok/s) | 242,5 | no ejecutado | no disponible |

Datos de rechazos del checkpoint (declarados por su autor, no revalidados por NInfer): 21 rechazos de 340 prompts reservados frente a 285 del modelo sin editar, con KL de 0,00816 en respuestas inocuas.

## Requisitos de hardware

- VRAM estimada: los ficheros pesan 21,77 GiB y 21,46 GiB (HC8); a ellos se suma el estado de inferencia, por lo que se necesita una GPU con al menos 24 GB para carga completa, o bien descargar los expertos a memoria de host.
- GPU recomendadas: RTX 5090 (mayor throughput, 377,8-517,0 tok/s), RTX 4090 (228,0-322,9 tok/s) y RTX 3090 (159,4-242,5 tok/s) segun las mediciones de la model card.
- Cabe en GPU consumer: si, en RTX 5090, 4090 y 3090; el modo con expertos en host reduce el requisito de VRAM a costa de velocidad (303,0-461,5 tok/s en RTX 5090).
- Opciones de despliegue: exclusivamente NInfer-all, rama master de iamwavecut/ninfer-all. Las builds estandar de NInfer rechazan estos ficheros porque la familia del modelo y los formatos gguf_* solo existen en esa rama. Se requiere el commit 0a557e2424 o posterior para cargar los ficheros, y el commit 114783843a para las velocidades del 7 de diciembre de 2026; la ultima release incluye ambos.
- Latencia y throughput: primera respuesta de un unico chat y una unica peticion; no se publican datos de concurrencia, latencia por token ni consumo de VRAM medido.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Tamano | Licencia | Notas |
|---|---|---|---|---|---|---|
| Este repositorio (NVFP4 abliterated) | 35B totales, ~3B activos | no disponible | safetensors NVFP4 para NInfer | 21,77 GiB (21,46 GiB HC8) | Apache 2.0 | Abliterated; perplejidad 6,578590; mas rapido en RTX 5090 |
| Qwen4-35B-A3B UD-IQ4_XS (NInfer v3) | 35B totales, ~3B activos | no disponible | GGUF convertido a NInfer | 20,15 GiB | Apache 2.0 | Sin abliterar; perplejidad 6,504584; mejor en RTX 4090 |
| Qwen4-35B-A3B GSQ-RCO IQ2_S (NInfer v3) | 35B totales, ~3B activos | no disponible | GGUF convertido a NInfer, con DFlash2 drafter | 13,94 GiB | Apache 2.0 | Sin abliterar; mas rapido en RTX 4090 y 3090, no probado en RTX 5090 |
| Qwen4-35B-A3B Q8_0 (NInfer v3) | 35B totales, ~3B activos | no disponible | GGUF convertido a NInfer | 36,67 GiB | Apache 2.0 | Mayor fidelidad de pesos, mayor tamano |

## Limitaciones y advertencias

- Dependencia de un motor no estandar: las builds estables de NInfer rechazan estos ficheros; solo funcionan con NInfer-all en commits concretos, lo que limita la portabilidad y complica el mantenimiento en produccion.
- La edicion abliterated altera el comportamiento de rechazo de forma deliberada; puede producir respuestas que el modelo original bloquearia y requiere revision de seguridad propia antes de exponerlo a usuarios finales.
- Las metricas de rechazos y divergencia KL proceden del autor del checkpoint y NInfer no las ha reproducido; deben tratarse como no verificadas de forma independiente.
- Perplejidad ligeramente superior a UD-IQ4_XS (6,578590 frente a 6,504584), lo que sugiere una fidelidad algo menor en la cuantizacion NVFP4 respecto a esa conversion GGUF.
- Rendimiento inferior a UD-IQ4_XS y GSQ-RCO IQ2_S en RTX 4090 y RTX 3090; la ventaja de velocidad solo se observa en RTX 5090.
- No hay informacion sobre sesgos, idiomas soportados, longitud de contexto, tool calling ni capacidades de agente; no se debe asumir su disponibilidad.
- Riesgo de alucinacion inherente a los modelos de lenguaje, no cuantificado en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero la model card no incluye clausulas adicionales sobre el uso de la variante abliterated; conviene revisar la licencia del modelo base Qwen4-35B-A3B.
- El repositorio depende de un checkpoint de terceros (satellitedown) y de una cuantizacion de Integral-Inference; cambios o retiradas en esos repositorios afectan a la trazabilidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-NVFP4-Abliterated-NInfer-v3
- Modelo base (checkpoint abliterated): https://huggingface.co/satellitedown/Qwen4-35B-A3B-NVFP4-Abliterated
- Cuantizacion NVFP4 de referencia: https://huggingface.co/Integral-Inference/Qwen4-35B-A3B-NVFP4
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor NInfer: https://github.com/Neroued/ninfer
- Rama NInfer-all: https://github.com/iamwavecut/ninfer-all
- Commit de soporte: https://github.com/iamwavecut/ninfer-all/commit/0a557e24249e7d0fc3141054edcaf1e69eb1bed3
- Commit de velocidades: https://github.com/iamwavecut/ninfer-all/commit/114783843a
- Ultima release de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Artefactos hermanos: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ1_S-NInfer-v3, https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-IQ4_XS-NInfer-v3, https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-Q4_K_M-NInfer-v3, https://huggingface.co/WaveCut/Qwen4-35B-A3B-Q8_0-NInfer-v3, https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ2_S-NInfer-v3, https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ3_S-NInfer-v3
- Contacto del autor: https://selit.ski/#contact
