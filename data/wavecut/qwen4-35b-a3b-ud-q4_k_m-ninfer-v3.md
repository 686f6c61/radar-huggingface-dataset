# WaveCut/Qwen4-35B-A3B-UD-Q4_K_M-NInfer-v3

## Resumen

Qwen4-35B-A3B es un modelo de mezcla de expertos (MoE) de 35.000 millones de parametros totales y unos 3.000 millones activos por token, desarrollado por Qwen. Este artefacto, publicado por WaveCut, es una cuantizacion GGUF de tipo UD-Q4_K_M derivada de la version de Unsloth, empaquetada especificamente para NInfer-all, un fork del motor de inferencia NInfer. El modelo incorpora un tower de vision, un bloque MTP (multi-token prediction) y una tabla de embeddings de n-gramas con hash, lo que lo habilita para tareas de image-text-to-text.

La relevancia de esta ficha radica en que no es un GGUF generico: el artefacto conserva los bloques ggml por tensor del GGUF original (salvo las matrices de hiper-conexion del bloque MTP, requantizadas a Q8_0) y solo funciona con NInfer-all, no con NInfer upstream ni con llama.cpp estandar. El repositorio ocupa 74,1 GB y acumula 32.913 descargas, lo que indica un uso real en entornos de inferencia local con GPU de gama alta como RTX 3090 o RTX A6000.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer hibrida: 40 capas (30 Gated DeltaNet + 10 atencion dispersa QSA), 256 expertos enrutados por capa (8 activos + 1 compartido), tower de vision, bloque MTP, embeddings de n-gramas con hash |
| Parametros totales | 35B |
| Parametros activos | ~3B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-Q4_K_M (Q4_K, Q5_K, IQ4_XS, Q6_K, Q8_0, BF16, FP32 segun tensor) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (artefacto NInfer v3) + mmproj-BF16.gguf para vision |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE con 40 capas: 30 capas Gated DeltaNet (mecanismo de atencion lineal con estado recurrente) y 10 capas de atencion dispersa QSA. Cada capa enruta cada token hacia 8 de sus 256 expertos mas un experto compartido, lo que resulta en aproximadamente 3B de parametros activos sobre 35B totales. Ademas, incorpora una tabla de embeddings de n-gramas con hash, un tower de vision (empaquetado como mmproj-BF16.gguf de 0,9 GB) y un bloque MTP (multi-token prediction) con cabeza de propuesta que permite decodificacion especulativa.

La cuantizacion de este artefacto es mixta y por tensor: los expertos enrutados usan Q4_K (24 capas para gate y up), Q5_K (8 capas) e IQ4_XS (8 capas); las proyecciones down usan Q5_K (32 capas) y Q6_K (8 capas), con layout expert-major para que cada experto ocupe un rango contiguo de bytes. Los expertos compartidos, las proyecciones de atencion QSA y las proyecciones Gated DeltaNet estan en Q8_0; los routers en BF16; y las matrices de hiper-conexion del bloque MTP se requantizaron de Q5_K a Q8_0. La cabeza de propuesta usa 131.072 filas de la cabeza de salida en bloques Q8_0, incluyendo 1.024 tokens rusos frecuentes. No se dispone de datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento multi-paso con ~3B de parametros activos por token.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el tower de vision incluido.
- Decodificacion especulativa mediante el bloque MTP y su cabeza de propuesta, que verifica los borradores con la cabeza de salida completa.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; la model card menciona 1.024 tokens rusos frecuentes en la cabeza de propuesta, pero no declara idiomas soportados.
- Capacidad especial: embeddings de n-gramas con hash integrados en el modelo.

## Casos de uso

- Inferencia local en estaciones de trabajo con RTX 3090 o RTX A6000: el artefacto esta disenado y probado para NInfer-all sobre estas GPU, con cuantizacion mixta que reduce el peso a 74,1 GB en disco y permite ejecutar un MoE de 35B con ~3B activos por token.
- Procesamiento de imagenes y texto en local: el tower de vision en BF16 (0,9 GB) permite tareas image-text-to-text sin depender de APIs externas, usando el preprocesador de imagen y video incluido.
- Decodificacion especulativa de alto rendimiento: el bloque MTP con cabeza de propuesta de 131.072 filas permite generar borradores de varios tokens y verificarlos con la cabeza completa, reduciendo la latencia en generacion autoregresiva.
- Experimentacion con arquitecturas hibridas de atencion: las 30 capas Gated DeltaNet combinadas con 10 capas QSA permiten estudiar el comportamiento de modelos con atencion lineal en tareas de contexto largo, aunque la longitud de contexto no esta documentada.
- Investigacion sobre cuantizacion mixta por tensor: el artefacto conserva los bloques ggml byte a byte por tensor, lo que sirve como referencia para evaluar el impacto de Q4_K, Q5_K, IQ4_XS y Q6_K en distintas proyecciones de un MoE.
- Despliegue en contenedores Docker: la imagen ghcr.io/iamwavecut/ninfer-all permite ejecutar el modelo en entornos reproducibles, adecuado para pipelines de evaluacion o demos internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 74,1 GB; con cuantizacion mixta UD-Q4_K_M el peso en memoria es del orden de decenas de GB, aunque no se proporciona una cifra exacta de VRAM en inferencia.
- GPU recomendadas: RTX 3090 y RTX A6000, segun los tags del artefacto; no se confirman otras GPU.
- Cabe en consumer GPU: si, en RTX 3090 (24 GB) segun los tags, siempre que la carga se gestione con el motor NInfer-all; no se detalla el esquema de offload.
- Opciones de despliegue: exclusivamente NInfer-all (fork de NInfer, rama master, commit e626020593 o posterior) o la imagen Docker ghcr.io/iamwavecut/ninfer-all. NInfer upstream rechaza el archivo y llama.cpp no esta soportado segun la model card.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 35B | ~3B | no disponible | Apache 2.0 | Hugging Face (Qwen/Qwen4-35B-A3B) |
| Qwen4-35B-A3B-GGUF (Unsloth) | 35B | ~3B | no disponible | Apache 2.0 | Hugging Face (unsloth/Qwen4-35B-A3B-GGUF) |
| Este artefacto (WaveCut NInfer v3) | 35B | ~3B | no disponible | Apache 2.0 | Hugging Face, solo NInfer-all |

El artefacto de WaveCut se diferencia de los dos anteriores por el empaquetado especifico para NInfer-all, la inclusion del tower de vision en BF16 y el bloque MTP actualizado al 7 de diciembre de 2026. No se dispone de datos de rendimiento comparativo entre las tres versiones.

## Limitaciones y advertencias

- Dependencia exclusiva de NInfer-all: las builds estandar de NInfer rechazan el archivo y llama.cpp no lo soporta; la familia de modelos y los formatos gguf_* solo existen en el fork.
- El bloque MTP se actualizo el 7 de diciembre de 2026; los archivos descargados antes contienen el bloque antiguo y deben volver a descargarse. El id del artefacto es nuevo, por lo que las caches de contexto en disco y los perfiles de expertos previos se invalidan.
- La tabla de n-gramas no esta incluida en el archivo: el componente ngram del modelo referencia su tabla por SHA-256 (cd720cc0...), lo que puede requerir pasos adicionales de configuracion.
- No se documentan sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma o contexto.
- La licencia Apache 2.0 permite uso comercial, pero la dependencia de un fork de motor mantenido por un particular (con peticion de patrocinio en la model card) introduce riesgo de mantenimiento.
- El autor declara que paga las GPU de pruebas de su bolsillo y busca patrocinadores a largo plazo, lo que puede afectar a la continuidad del soporte.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-UD-Q4_K_M-NInfer-v3
- Modelo base GGUF (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit del bloque MTP actualizado: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f
- NInfer upstream: https://github.com/Neroued/ninfer
- NInfer-all: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases
- Commit e626020593: https://github.com/iamwavecut/ninfer-all/commit/e626020593
- Contacto del autor: https://selit.ski/#contact
