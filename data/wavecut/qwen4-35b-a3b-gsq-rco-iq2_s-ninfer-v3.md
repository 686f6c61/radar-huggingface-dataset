# WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ2_S-NInfer-v3

## Resumen

Qwen4-35B-A3B-GSQ-RCO-IQ2_S-NInfer-v3 es un artefacto de inferencia publicado por WaveCut que empaqueta el modelo Qwen4-35B-A3B (mezcla de expertos de 35B parametros con unos 3B activos) como GGUF cuantizado a 2,75 bits por peso, preparado especificamente para el motor NInfer-all, un fork de NInfer mantenido por el mismo autor. El modelo base es Qwen4-35B-A3B, un MoE de Qwen con 40 capas (30 Gated DeltaNet y 10 de atencion dispersa QSA), 256 expertos enrutados por capa de los que se activan ocho mas un experto compartido, torre de vision y bloque MTP.

La cuantizacion emplea GSQ (cuantizacion por tensor) y RCO (asignacion de tipo ggml a cada tensor bajo un presupuesto de tamano), con representaciones mixtas que van desde IQ1_S hasta Q6_K segun la proyeccion, manteniendo los bloques GGUF byte a byte y multiplicandolos en el propio motor. Es relevante porque logra ejecutar un MoE de 35B con vision y decodificacion especulativa (MTP y el drafter DFlash2 de RadixArk) en una GPU de consumo como la RTX 4090 o la RTX 3090, alcanzando unos 283,5 tok/s sin borradores y 416,4 tok/s con los borradores por defecto en una RTX 4090.

El artefacto es de uso restringido en la practica: solo funciona con NInfer-all (commit bd95713857 o posterior), y las builds estandar de NInfer rechazan el archivo porque la familia de modelo y los formatos `gguf_*` existen unicamente en el fork.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: 40 capas (30 Gated DeltaNet + 10 atencion dispersa QSA), 256 expertos enrutados por capa (8 activos + 1 compartido), torre de vision, bloque MTP y drafter DFlash2 |
| Parametros totales | 35B |
| Parametros activos | Aproximadamente 3B |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ3_XXS, IQ3_S, IQ4_XS, Q4_K, Q5_K, Q6_K, Q8_0 y BF16 (cuantizacion mixta GSQ-RCO, media de 2,75 bits por peso) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (artefacto v3 de NInfer; tamano del repo: 15,0 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con una arquitectura hibrida poco comun: de las 40 capas, 30 son Gated DeltaNet (una variante de atencion lineal con estado recurrente) y 10 son de atencion dispersa QSA. Cada capa dispone de 256 expertos enrutados, de los que se activan ocho por token, mas un experto compartido, lo que da unos 3B parametros activos sobre 35B totales. Incluye ademas un hashed n-gram embedding, una torre de vision para entrada image-text-to-text, un bloque MTP (multi-token prediction) con cabeza de propuesta y el drafter DFlash2 de RadixArk para decodificacion especulativa.

Este artefacto no reentrena el modelo: aplica GSQ para cuantizar cada tensor y RCO para asignar a cada tensor un tipo ggml bajo un presupuesto de tamano. Los expertos enrutados se almacenan en formato expert-major (un experto ocupa un rango contiguo de bytes) y con tipos distintos por capa y proyeccion: las compuertas y proyecciones up usan IQ1_S en 3 capas, IQ1_M en 3, IQ2_XXS en 15, IQ2_XS en 9, IQ2_S en 3 e IQ3_S en 7; las proyecciones down usan IQ2_XXS en 3, IQ2_XS en 10, IQ2_S en 9, IQ3_XXS en 2 e IQ3_S en 16. Los expertos compartidos van en Q8_0; en las 10 capas QSA la query va en IQ4_XS/Q4_K/Q5_K y la salida en IQ4_XS/Q4_K/Q5_K/Q6_K con clave y valor en BF16 e indexador BF16; en las 30 capas Gated DeltaNet la query-key-value-gate va en IQ4_XS/Q4_K/Q5_K y la salida tambien en mixto, con proyecciones a y b en BF16. La cabeza de salida y la tabla de tokens usan Q5_K y BF16, y la cabeza de propuesta toma 131.072 filas de la cabeza de salida en sus bloques Q5_K. Las matrices de hiperconeccion se recuantizan a Q8_0. El 7 de diciembre de 2026 se actualizo unicamente el bloque MTP con los pesos publicados ese dia por Qwen; el resto de pesos es identico byte a byte. No se detallan en la informacion disponible el volumen de tokens de entrenamiento original, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en un modelo MoE de 35B con unos 3B parametros activos por token.
- Capacidad multimodal de imagen a texto (pipeline image-text-to-text) mediante la torre de vision incluida en el archivo.
- Capacidades de codigo y matematicas presumiblemente heredadas de la familia Qwen4, aunque no se documentan resultados especificos en la informacion disponible.
- Decodificacion especulativa mediante bloque MTP con cabeza de propuesta y el drafter DFlash2 de RadixArk, con ganancias de rendimiento medidas (283,5 frente a 416,4 tok/s en RTX 4090).
- Razonamiento multi-paso y agentes con llamadas a herramientas tipicos de la familia Qwen, aunque no se detallan explicitamente en la model card.
- Multilingue: no hay lista de idiomas disponible; Qwen4 parte usualmente de un preentrenamiento multilingue amplio, pero no esta confirmado en la informacion.
- Enrutamiento de expertos con almacenamiento expert-major, que permite carga y ejecucion por rangos contiguos de bytes en el motor NInfer-all.

## Casos de uso

- Inferencia local en GPU de consumo: ejecutar un MoE de 35B cuantizado a 2,75 bits en una RTX 4090 o RTX 3090 usando NInfer-all, con rendimientos de cientos de tokens por segundo gracias a la decodificacion especulativa MTP.
- Asistente multimodal en escritorio: aprovechar la torre de vision para describir imagenes, responder preguntas sobre capturas de pantalla o extraer texto de documentos escaneados en una estacion de trabajo sin GPU dedicada de datacenter.
- Prototipado agentico de bajo coste: usar el modelo con borradores MTP y drafter DFlash2 para iterar rapidamente en flujos multi-paso y llamadas a herramientas locales, donde el coste de nube seria elevado.
- Despliegue cuantizado en servidores modestos: servir el modelo tras NInfer-all en una unica GPU de 24 GB para colas de generacion de texto y vision con baja latencia, donde un modelo de 35B en FP16 ni siquiera cabria.
- Investigacion sobre cuantizacion extrema: usar el artefacto como referencia para estudiar la degradacion de un MoE hibrido a 2,75 bits por peso frente a opciones como QUASAR IQ2_S (divergencia KL media 11-31% inferior segun el autor) y evaluar el impacto en decodificacion especulativa.
- Entornos air-gapped o de privacidad: ejecutar inferencia con un archivo GGUF unico de 15 GB que contiene pesos, torre de vision, MTP y drafter, sin dependencia de servicios en linea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se documentan mediciones de rendimiento de inferencia en RTX 4090 (diciembre de 2026, misma sesion para ambos archivos):

| Modelo | Decodificacion sin borradores | Decodificacion con borradores por defecto |
|---|---|---|
| Qwen4-35B-A3B GSQ-RCO IQ2_S (este artefacto) | 283,5 tok/s | 416,4 tok/s |
| QUASAR IQ2_S (13,93 GiB) | 257,5 tok/s | 402,4 tok/s |

El autor indica que QUASAR IQ2_S mantuvo una divergencia KL media 11-31% inferior respecto al modelo original en ocho textos, a cambio de decodificar mas despacio.

## Requisitos de hardware

- VRAM estimada: el archivo GGUF ocupa 15,0 GB; con cuantizacion de 2,75 bits por peso cabe con holgura en GPUs de 24 GB, y el motor multiplica los bloques en el lugar.
- GPU recomendadas: RTX 4090 y RTX 3090 (el artefacto se etiqueta explicitamente con rtx-3090); el repositorio ofrece imagenes Docker con CUDA 13.4 y CUDA 12.9 (esta ultima para Pascal y Volta).
- Cabe en GPU de consumo: si, en tarjetas de 24 GB (RTX 3090, RTX 4090, RTX 5090) y en GPUs de datacenter como A100, H100 o L40S.
- Opciones de despliegue: exclusivamente NInfer-all (fork de NInfer) desde el commit bd95713857 o posterior, o la imagen Docker ghcr.io/iamwavecut/ninfer-all. Las builds estandar de NInfer no soportan el archivo. No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 283,5 tok/s sin borradores y 416,4 tok/s con borradores por defecto en RTX 4090 (diciembre de 2026).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento de inferencia (RTX 4090) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B GSQ-RCO IQ2_S (este artefacto) | 35B totales / ~3B activos | No disponible | 283,5 tok/s sin borradores, 416,4 tok/s con borradores | Apache-2.0 | Solo NInfer-all |
| Qwen4-35B-A3B-QUASAR-IQ2_S-NInfer-all | 35B totales / ~3B activos | No disponible | 257,5 tok/s sin borradores, 402,4 tok/s con borradores | Apache-2.0 (segun el modelo base; no confirmado en la informacion) | NInfer-all (segun el nombre del repositorio) |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales / ~3B activos | No disponible | No disponible | Apache-2.0 (segun el modelo base) | GGUF estandar; motor no detallado |

No se dispone de datos sobre otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Dependencia de un motor no estandar: el archivo solo lo ejecuta NInfer-all; las builds upstream de NInfer lo rechazan, lo que limita la portabilidad y el soporte a largo plazo.
- Cuantizacion extrema: 2,75 bits por peso media implica perdida de calidad; el propio autor documenta que QUASAR IQ2_S tiene divergencia KL entre 11 y 31% menor en ocho textos de prueba.
- Bloque MTP actualizado el 7 de diciembre de 2026: si el archivo se descargo antes, contiene el bloque antiguo y debe descargarse de nuevo. Las caches de contexto en disco y los perfiles de expertos registrados con el archivo anterior no son compatibles porque el ID del artefacto cambio.
- Licencia Apache-2.0 en el artefacto; conviene verificar las condiciones de uso del modelo base Qwen4-35B-A3B antes de produccion.
- Sin lista de idiomas soportados ni contextual length documentados en la informacion disponible.
- Riesgo de alucinacion en tareas de conocimiento abierto: es un riesgo general de los modelos cuantizados a baja precision y no hay evaluaciones publicadas del artefacto que lo cuantifiquen.
- El mantenimiento depende de un desarrollador independiente que pide patrocinio para costear las GPUs de validacion; la infraestructura del proyecto puede verse afectada.
- Sesgos especificos del modelo no documentados; no hay resultados de evaluacion de seguridad ni de sesgo en la informacion disponible.

## Enlaces

- Hugging Face del artefacto: https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ2_S-NInfer-v3
- Modelo base (GGUF): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF (revision cd2fc3d8)
- Modelo origino Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Revision del bloque MTP de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f
- Motor NInfer (upstream): https://github.com/Neroued/ninfer
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Release 2026-12-06.2: https://github.com/iamwavecut/ninfer-all/tree/2026-12-06.2
- Commit bd95713857: https://github.com/iamwavecut/ninfer-all/commit/bd95713857
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Imagen Docker: ghcr.io/iamwavecut/ninfer-all:cuda13.4 (cuda12.9 para Pascal y Volta)
- Comparativa alternativa QUASAR IQ2_S: https://huggingface.co/WaveCut/Qwen4-35B-A3B-QUASAR-IQ2_S-NInfer-all
- Pagina de validacion y comparativa: https://iamwavecut.github.io/ninfer-all/docs/qwen4-validation.html#quasar-iq2_s
- Contacto del autor (patrocinios): https://selit.ski/#contact
