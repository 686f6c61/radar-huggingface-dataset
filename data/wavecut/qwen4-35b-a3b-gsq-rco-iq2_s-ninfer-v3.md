# WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ2_S-NInfer-v3

## Resumen

WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ2_S-NInfer-v3 es un artefacto de inferencia en formato GGUF cuantizado a 2,75 bits por peso del modelo Qwen4-35B-A3B, un mezcla de expertos (MoE) de 35.000 millones de parametros con unos 3.000 millones activos por token. Lo publica el usuario WaveCut en Hugging Face a partir del GGUF de ISTA-DASLab, y esta especificamente empaquetado para NInfer-all, un fork de NInfer desarrollado por iamwavecut.

El modelo base combina 40 capas: 30 de Gated DeltaNet (arquitectura de atencion lineal) y 10 de atencion dispersa QSA, con 256 expertos enrutados por capa (8 activos mas un experto compartido), un modulo de embedding de n-gramas hasheado, una torre de vision y un bloque MTP (multi-token prediction). Ademas incluye RadixArk DFlash2 como drafter para decodificacion especulativa.

Su relevancia radica en que hace viable ejecutar un modelo multimodal de 35B en GPUs de consumo: el fichero ocupa 15,0 GB, encaja en una RTX 3090 o RTX 4090 y, segun el autor, alcanza 283,5 tok/s sin drafts y 416,4 tok/s con los drafts por defecto en una RTX 4090. La cuantizacion GSQ-RCO asigna tipo ggml a cada tensor bajo un presupuesto de tamano, manteniendo los bloques cuantizados del GGUF byte a byte (salvo las matrices de hyper-connection, recuantizadas a Q8_0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hybrid MoE: 30 capas Gated DeltaNet + 10 capas de atencion dispersa (QSA), con torre de vision y bloque MTP |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | ~3.000 millones (8 de 256 expertos enrutados + 1 experto compartido por token) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | IQ2_S agregado (2,75 bits por peso); mix por tensor: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ3_XXS, IQ3_S, IQ4_XS, Q4_K, Q5_K, Q6_K, Q8_0 y BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (library_name: ninfer) |
| Tamano del repo | 15,0 GB |
| Pipeline | image-text-to-text |
| Modelo base | ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF |
| Revision del bloque MTP | Actualizada el 7 de diciembre de 2026 desde revision cd2fc3d8 de ISTA-DASLab |

## Arquitectura y entrenamiento

El modelo es un transformer hibrido con mezcla de expertos. De sus 40 capas, 30 son Gated DeltaNet —una arquitectura de atencion lineal con estado recurrente— y 10 son de atencion dispersa QSA. Cada capa contiene 256 expertos enrutados, de los que se activan 8 por token, mas un experto compartido, lo que eleva los parametros activos a unos 3B sobre un total de 35B. El modelo incluye un embedding de n-gramas hasheado, una torre de vision para entrada image-text-to-text y un bloque MTP con cabeza de propuesta para decodificacion especulativa.

La cuantizacion aplica GSQ (cuantizacion a nivel de tensor) y RCO (asignacion de tipo ggml bajo presupuesto de tamano). Los expertos enrutados conservan los bloques del GGUF original, con un tipo distinto por capa y proyeccion: gate/up usa IQ1_S en 3 capas, IQ1_M en 3, IQ2_XXS en 15, IQ2_XS en 9, IQ2_S en 3 e IQ3_S en 7; down usa IQ2_XXS en 3 capas, IQ2_XS en 10, IQ2_S en 9, IQ3_XXS en 2 e IQ3_S en 16. Las proyecciones de atencion y de Gated DeltaNet usan IQ4_XS, Q4_K y Q5_K, mientras que claves y valores de la atencion dispersa van en BF16. El artefacto incluye tambien la torre de vision, el bloque MTP con su cabeza de propuesta y el drafter DFlash2 de RadixArk. No se aportan datos sobre el numero de tokens de entrenamiento, composicion del dataset ni fases de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento autoregresivo con decodificacion especulativa via MTP y drafter DFlash2.
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias a la torre de vision incluida en el fichero.
- Capacidades de mezcla de expertos que permiten ejecutar 35B con ~3B activos, reduciendo el coste computacional por token.
- Bloques de prediccion multi-token (MTP) con cabeza de propuesta que aceleran la decodificacion.
- Ejecucion optimizada en NInfer-all, con soporte de cache de contexto en disco y perfiles de expertos.
- No se documentan capacidades explicitas de tool calling, agentes, capacidades multilingues ni metodos de thinking en la informacion disponible.

## Casos de uso

- Inferencia local de un modelo multimodal de 35B en GPU de consumo: el artefacto ocupa 15,0 GB y se ejecuta en una RTX 3090 o RTX 4090, permitiendo generar contexto texto-imagen sin acceso a centros de datos.
- Servicio de chat con vision en estaciones de trabajo individuales: la combinacion de torre de vision y arquitectura MoE permite atender consultas sobre imagenes con latencias bajas (416,4 tok/s con drafts en RTX 4090) para asistentes tecnicos personales o prototipado.
- Evaluacion de modelos cuantizados de alta compresion: util para investigadores que comparan GSQ-RCO IQ2_S con otras estrategias de cuantizacion (como QUASAR IQ2_S) bajo presupuestos de 15 GB de memoria.
- Experimentacion con arquitecturas hibridas Gated DeltaNet + atencion dispersa: permite reproducir y medir el comportamiento de modelos hibriles sin reentrenar, usando los pesos GGUF originales como referencia.
- Aplicaciones de clasificacion o resumen de imagenes y documentos en entornos con privacidad de datos: al ejecutarse localmente, los datos sensibles no abandonan la maquina.
- Banco de pruebas para decodificacion especulativa: la inclusion de MTP y del drafter DFlash2 lo convierte en un entorno ideal para evaluar ganancias de throughput con distintos esquemas de draft.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card sí proporciona mediciones de velocidad de decodificacion frente a QUASAR IQ2_S en RTX 4090:

| Metrica | Este artefacto (GSQ-RCO IQ2_S) | QUASAR IQ2_S (13,93 GiB) |
|---|---|---|
| Tok/s sin drafts (RTX 4090) | 283,5 | 257,5 |
| Tok/s con drafts por defecto (RTX 4090) | 416,4 | 402,4 |
| Divergencia KL media (8 textos) | Hasta un 11-31% mayor que QUASAR | Referencia |

## Requisitos de hardware

- VRAM estimada: aproximadamente 15,0 GB para el fichero de pesos; el espacio real en GPU dependerá de la cache KV y del estado recurrente de Gated DeltaNet, no cuantificados en la informacion disponible.
- GPU recomendadas: RTX 3090 y RTX 4090 (mencionadas en tags y mediciones). El autor distribuye imagenes CUDA 13.4 y CUDA 12.9 (esta ultima para Pascal y Volta) de NInfer-all, por lo que arquitecturas anteriores a Turing también son objetivo.
- Cabe en GPU de consumo: sí, en tarjetas con 24 GB de VRAM como RTX 3090 o RTX 4090; no se documenta si cabe en GPUs con menos VRAM.
- Opciones de despliegue: exclusivamente NInfer-all, el fork de NInfer desarrollado por iamwavecut (release 2026-12-06.2, commits a partir de bd95713857). Las builds estandar de NInfer rechazan este archivo porque la familia de modelos y los formatos gguf_* solo existen en el fork. No se documenta soporte en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 283,5 tok/s sin drafts y 416,4 tok/s con drafts por defecto en RTX 4090; latencia no disponible.
- Nota de actualizacion: el fichero publicado antes del 7 de diciembre de 2026 contiene un bloque MTP antiguo; si se descargo previamente, hay que volver a bajarlo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Velocidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ2_S-NInfer-v3 | 35B totales / ~3B activos | No disponible | 283,5 tok/s sin drafts; 416,4 con drafts (RTX 4090) | Apache 2.0 | Hugging Face (15,0 GB); solo NInfer-all |
| WaveCut/Qwen4-35B-A3B-QUASAR-IQ2_S-NInfer-all | 35B totales / ~3B activos | No disponible | 257,5 tok/s sin drafts; 402,4 con drafts (RTX 4090) | Apache 2.0 | Hugging Face (13,93 GiB); solo NInfer-all |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B totales / ~3B activos | No disponible | No disponible | Apache 2.0 | Hugging Face (modelo base) |
| Qwen/Qwen4-35B-A3B | 35B totales / ~3B activos | No disponible | No disponible | No disponible en la informacion proporcionada | Hugging Face (modelo original) |

## Limitaciones y advertencias

- Dependencia estricta de NInfer-all: las builds estandar de NInfer rechazan el fichero; el usuario debe instalar el fork desde GitHub o usar la imagen Docker ghcr.io/iamwavecut/ninfer-all.
- Cuantizacion agresiva de 2,75 bits por peso: la divergencia KL media puede ser un 11-31% superior a la de QUASAR IQ2_S del mismo tamano, lo que implica mayor perdida de fidelidad frente al modelo original.
- Los datos sobre sesgos, riesgo de alucinacion y limitaciones linguisticas no estan disponibles en la informacion proporcionada; al tratarse de un modelo base de Qwen, deben evaluarse con pruebas propias antes de uso en produccion.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el proyecto depende de un fork mantenido por un solo desarrollador que solicita patrocinio para costear alquileres de GPU; el soporte y la continuidad no estan garantizados.
- La cache de contexto en disco y el perfil de expertos grabados con versiones anteriores del fichero no son compatibles tras la actualizacion del bloque MTP del 7 de diciembre de 2026.
- No se documenta la longitud de contexto del modelo; los despliegues con secuencias largas requieren verificar la memoria disponible para cache KV y estado recurrente.

## Enlaces

- Pagina del modelo en Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ2_S-NInfer-v3
- Modelo base (GGUF de ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo alternativo QUASAR IQ2_S: https://huggingface.co/WaveCut/Qwen4-35B-A3B-QUASAR-IQ2_S-NInfer-all
- Fork NInfer-all en GitHub: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Commit de referencia: https://github.com/iamwavecut/ninfer-all/commit/bd95713857
- Release 2026-12-06.2: https://github.com/iamwavecut/ninfer-all/tree/2026-12-06.2
- Proyecto NInfer original: https://github.com/Neroued/ninfer
- Pagina de validacion comparativa: https://iamwavecut.github.io/ninfer-all/docs/qwen4-validation.html#quasar-iq2_s
- Commit del bloque MTP actualizado: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f
- Contacto para patrocinio: https://selit.ski/#contact
