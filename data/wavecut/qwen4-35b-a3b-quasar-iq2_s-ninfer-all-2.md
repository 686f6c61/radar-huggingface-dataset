# WaveCut/Qwen4-35B-A3B-QUASAR-IQ2_S-NInfer-all

## Resumen

Qwen4-35B-A3B-QUASAR-IQ2_S-NInfer-all es un artefacto cuantizado de tipo GGUF del modelo Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) de 35.000 millones de parametros totales y unos 3.000 millones activos por token, publicado por el usuario WaveCut sobre la base cuantizada de QUASAR-QAT. El artefacto esta empaquetado especificamente para NInfer-all, un fork del motor de inferencia NInfer mantenido por el propio autor (rama `master` de iamwavecut/ninfer-all), y no funciona con las compilaciones estandar de NInfer.

La relevancia practica del modelo radica en su compresion extrema: el archivo ocupa aproximadamente 13,93 GiB con cuantizacion mixta IQ2_S/IQ2_XS/IQ3_XXS por tensor, lo que permite ejecutar un modelo MoE de 35.000 millones de parametros en una unica GPU de consumo como la RTX 4090. Incluye torre de vision (multimodal imagen-texto), un bloque de prediccion multi-token (MTP) afinado y soporte de decodificacion especulativa mediante DFlash2, orientado a maximizar el throughput en hardware limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: 40 capas (30 Gated DeltaNet + 10 atencion dispersa QSA), 256 expertos enrutados por capa, 8 activos + 1 compartido, embedding de n-gramas con hash (PLE), torre de vision y bloque MTP |
| Parametros totales | 35B (aproximadamente) |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Mixta por tensor: IQ2_XS, IQ2_S, IQ3_XXS, Q2_K, IQ4_XS, IQ4_NL, Q5_K, Q6_K, Q8_0, BF16, FP32 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (NInfer v3), con torre de vision en mmproj BF16 (0,9 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 40 capas: 30 capas de Gated DeltaNet (atencion lineal recurrente) y 10 capas de atencion dispersa (QSA). Cada capa contiene 256 expertos enrutados, de los cuales se activan 8 mas un experto compartido por token, lo que da lugar a unos 3.000 millones de parametros activos. Incorpora un embedding de n-gramas con hash (PLE), proyecciones de hiper-conexion y una torre de vision para entrada imagen-texto.

QUASAR-QAT aplica entrenamiento consciente de cuantizacion (QAT) sobre los pesos cuantizados, asignando a cada tensor su propio tipo ggml. El artefacto de WaveCut conserva cada matriz de las 40 capas en bloques ggml byte a byte. Los expertos compartidos y las proyecciones de hiper-conexion se mantienen en Q8_0; las proyecciones n-gram (PLE), routers y parametros de control de Gated DeltaNet (`A_log`, `dt_bias`, normas, convolucion) se conservan en BF16/FP32. El bloque MTP proviene de fussraider/Qwen4-35B-A3B-MTP-Tuned (revision `4c996a07`), con sus 26 tensores entrenados y expertos cuantizados por ggml (Q4_K), y se acompana de un cabezal de propuesta de 131.072 filas del cabezal de salida para decodificacion especulativa. DFLash2 de OceanZ actua como segundo mecanismo de borrador.

## Capacidades

- Generacion de texto e imagen-texto (multimodal), pipeline declarado `image-text-to-text`.
- Razonamiento multi-paso y mezcla de expertos con 8 expertos activos por token.
- Procesamiento de imagenes y video mediante la torre de vision incluida (mmproj BF16 con configuraciones de preprocesado de imagen y video).
- Decodificacion especulativa mediante doble mecanismo: bloque MTP afinado y drafters DFlash2.
- Capacidad de generacion de codigo inferida del perfil del modelo base Qwen4, no verificada en la informacion disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Idiomas: no disponible.

## Casos de uso

- Inferencia multimodal en una RTX 4090: el artefacto ocupa 13,93 GiB y esta disenado y probado para hardware de consumo con 24 GB de VRAM, por lo que permite ejecutar un MoE de 35B con vision en un unico equipo domestico.
- Aceleracion de generacion mediante decodificacion especulativa: el bloque MTP afinado y DFlash2 pueden reducir la latencia de decodificacion, al mantener licencias Apache 2.0 y un cabezal de propuesta de 131.072 filas.
- Investigacion sobre cuantizacion QAT mixta: el artefacto conserva los bloques ggml originales de QUASAR-QAT, por lo que sirve para estudiar el impacto de tipos por proyeccion (IQ2_XS/IQ2_S/IQ3_XXS) en calidad y velocidad.
- Prototipado de pipelines de imagen-texto en localidad sin nube: con la torre de vision BF16 incluida, se pueden montar asistentes de analisis de imagen o video totalmente offline.
- Benchmarking comparativo de motores de inferencia: el autor compara directamente con GSQ-RCO IQ2_S (mismo tamano, 13,94 GiB), lo que permite evaluar diferencias de calidad y velocidad entre dos cuantizaciones de la misma base.
- Seleccion de hardware/compilacion CUDA: el artefacto esta verificado con CUDA 13.4 y CUDA 12.9, por lo que es una referencia practica para decidir que entorno desplegar en GPUs Ampere, Ada, Pascal o Volta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 15 GB de peso en disco (13,93 GiB) mas KV cache y buffers de activacion; se presume que encaja en GPUs de 24 GB aunque no se ha indicado la cifra exacta de VRAM en la informacion proporcionada.
- GPU recomendadas: RTX 4090 (etiqueta explicita del autor), entorno CUDA 13.4 y CUDA 12.9 (esta ultima para Pascal y Volta).
- Cabe en consumer GPU: si, al menos RTX 4090 segun el autor; no se provide datos para otras tarjetas de consumo.
- Otras opciones de despliegue: exclusivamente NInfer-all (fork de iamwavecut/ninfer), mediante binarios de sus releases GitHub o imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (y `cuda12.9` para Pascal/Volta). Las builds estandar de NInfer rechazan el archivo.
- Latencia y throughput: no disponible (el autor indica que este artefacto decodifica un 8-9% mas lento sin borradores que el GSQ-RCO IQ2_S).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WaveCut/Qwen4-35B-A3B-QUASAR-IQ2_S-NInfer-all | 35B totales / ~3B activos | No disponible | No disponible; 8-9% mas lento sin borradores que GSQ-RCO | Apache 2.0 | Hugging Face (235 descargas) |
| WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ2_S-NInfer-all | 35B totales / ~3B activos | No disponible | Mismo tamano (13,94 GiB); mas cercano al modelo original, segun autor | Apache 2.0 | Hugging Face |
| QUASAR-QAT/Qwen4-35B-A3B-GGUF | 35B totales / ~3B activos | No disponible | No disponible | No disponible en esta ficha | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B totales / ~3B activos | No disponible | No disponible | No disponible en esta ficha | Hugging Face |

## Limitaciones y advertencias

- Restriccion de ecosistema: el archivo solo funciona con NInfer-all (fork no oficial). Upstream NInfer y llama.cpp, vLLM, Ollama o TGI no estan soportados segun el autor.
- La cuantizacion IQ2_S/IQ2_XS es agresiva (la perfil 2-bit para muchas proyecciones), lo que puede degradar calidad en tareas sensibles (matematicas, codigo, precisión numerica). No hay evaluaciones comparativas publicadas.
- Sesgos: no disponible informacion sobre datos de entrenamiento ni sesgos.
- Riesgo de alucinacion: no se han publicado evaluaciones; como cualquier modelo generativo, puede alucinar, y la cuantizacion de 2 bits aumenta el riesgo.
- Idiomas: no se ha detallado la cobertura linguistica.
- Licencia Apache 2.0 permite uso comercial sin restricciones explicitas, aunque la obra base Qwen4 y el bloque MTP de fussraider podrian tener condiciones propias no recogidas en esta ficha; verificar antes de produccion.
- La torre de vision y el preprocesado de video dependen de configuraciones del lanzamiento de Qwen; la compatibilidad con otros pipelines no esta garantizada.
- El proyecto requiere financiacion esporadica (segun el autor, cientos de dolares/mes en alquiler de GPU); la continuidad del mantenimiento del fork no esta asegurada.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-QUASAR-IQ2_S-NInfer-all
- Modelo base cuantizado: https://huggingface.co/QUASAR-QAT/Qwen4-35B-A3B-GGUF
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Bloque MTP afinado: https://huggingface.co/fussraider/Qwen4-35B-A3B-MTP-Tuned
- Comparativa GSQ-RCO: https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ2_S-NInfer-all
- Fork NInfer-all: https://github.com/iamwavecut/ninfer-all
- Release de referencia: https://github.com/iamwavecut/ninfer-all/tree/2026-12-14.12
- NInfer upstream: https://github.com/Neroued/ninfer
- Contacto del autor: https://selit.ski/#contact
