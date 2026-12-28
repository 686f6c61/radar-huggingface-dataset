# ValentinoFish16/NemoChonk-Nano-95B-A7B-Preview-Hush-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Hush-GGUF es una cuantizacion GGUF experimental del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario ValentinoFish16 el 25 de diciembre de 2026. Se trata de builds de prueba orientados a la aplicacion Hush (macOS y GPU), no de una publicacion oficial de Mistral. El modelo base sigue una arquitectura de mezcla de expertos (MoE) con 95B parametros y 7B activos por token, segun indica el propio nombre del checkpoint, aunque los metadatos del Hub registran 72.632.847.503 parametros en los ficheros de pesos incluidos en este repositorio.

El repositorio ofrece dos variantes: una build de 24 GiB con los 512 expertos por capa (95B, 25,8 GB) y una build podada a 20 GiB que conserva los 384 expertos mas relevantes de cada una de las 28 capas MoE (aproximadamente 75B parametros, 20,3 GB). Ambas derivan del GGUF MXFP4 publicado por ggml-org a partir del lanzamiento de Mistral, y excluyen el proyector de vision y la cabeza MTP.

Su relevancia radica en que permite ejecutar un modelo de 95B-A7B en un Mac de 16 GB de RAM bajo un limite de memoria de 10 GB, con tasas de lectura de 112-194 tokens por segundo segun la variante. La licencia Mistral Ecosystem Open-Weight 5 impone obligaciones de redistribucion que conviene revisar antes de cualquier uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), 28 capas MoE; transformer con indexer de atencion y capas latent (detalles parciales) |
| Parametros totales | 95B según el nombre del modelo base; 72.632.847.503 en los pesos del Hub; ~75B en la build podada |
| Parametros activos | 7B (A7B, segun el nombre del checkpoint) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF; expertos en MXFP4 nativo, atencion/indexer/shared expert/capas densas y latent en q6_k, state gates en q8_0, salida en q6_k, token embedding en q4_k; expertos con media de ~2 bits |
| Idiomas soportados | no disponible |
| Licencia | mistral-ecosystem-open-weight-5 (etiqueta Hub: other) |
| Formato de pesos | GGUF (imatrix, endpoints_compatible, conversational) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos: 28 capas MoE con 512 expertos por capa y 10 expertos activados por token. La cuantizacion preserva en precision alta las partes que lee cada token (atencion y su indexer, shared expert, capas densas y latent, state gates y matriz de salida) y comprime los expertos a unos 2 bits de media. Los ficheros de este repositorio son builds de prueba de la aplicacion Hush, no una publicacion oficial de Mistral, y fueron generados el 25 de diciembre de 2026 a partir del GGUF MXFP4 de ggml-org.

El proceso de cuantizacion empleo una matriz de importancia (imatrix) combinando el texto de dev-split de Hush (prompts fijos y casos de banco de pruebas) con la imatrix general de Unsloth, ejecutado con llama-quantize (llama.cpp b13683) y la opcion --target-size 24G. La variante podada del 26 de diciembre elimino expertos byte a byte sobre la build de 24 GiB sin recuantizar, seleccionando los 384 de 512 expertos por capa con mayor energia de activacion (in_sum2 suma de frecuencia por intensidad) sobre el texto de dev-split de Hush; el criterio de energia conservo dos casos de dev que un umbral por conteo a 352 expertos perdia. Se excluyeron el proyector de vision y la cabeza MTP. No hay informacion sobre los datos de entrenamiento originales del modelo base (tokens, composicion del dataset, RLHF/DPO).

## Capacidades

- Generacion de texto conversacional, segun la etiqueta conversational del repositorio.
- Soporte de tool calling y agentes: los casos de banco de pruebas se ejecutaron a traves del agente de Hush.
- Ejecucion local en Apple Silicon y en GPU, con memoria limitada a 10 GB en las pruebas.
- Compatibilidad con llama.cpp (>= b13465) y con Magnitude 0.3.51.
- Sin proyector de vision ni cabeza MTP: no hay capacidades multimodales en estos ficheros.
- Capacidades multilingues: no disponibles (no se declaran idiomas).
- Modo de razonamiento o etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente local en Mac de 16 GB: la build podada de 20,3 GB se ejecuto con un limite de memoria de 10 GB en un M4 Max, con lectura a 194 tok/s y escritura a 27,5 tok/s, lo que permite un asistente interactivo sin conexion a la nube.
- Agentes de codigo en local: la compatibilidad con llama.cpp y el uso de tool calling (via agente de Hush) permiten integrar el modelo en flujos de edicion de codigo en maquina local sin GPU dedicada.
- Banco de pruebas de seguridad y respuestas controladas: en el banco de Hush a k=3, la build de 25,8 GB obtuvo 95/96 en safety, adecuada para tareas de evaluacion de filtrado y politicas de respuesta.
- Generacion de codigo en pipelines de desarrollo: el modelo puede invocarse como backend compatibles con endpoints (etiqueta endpoints_compatible) para autocompletado y revisión en repositorios pequeños, con la ventaja de no requerir hardware de centro de datos.
- Analisis de lectura larga en escritorio: la variante podada mantiene 38/39 y 127/132 en los bancos deep y everyday, por lo que sirve para resumir y extraer informacion de documentos en un portatil.
- Prototipado de agentes multi-paso: la configuracion MoE con 7B activos reduce el coste por token y permite iterar sobre prompts y herramientas antes de desplegar versiones mayores.

## Benchmarks y rendimiento

Resultados publicados en la model card (no hay datos de MMLU, HumanEval ni GSM8K). Las cifras corresponden a los bancos internos de Hush en las condiciones indicadas por el autor.

| Caso | Build 24 GiB, todos los expertos | Build podada a 384 expertos |
|---|---|---|
| hard | 20/20 | 20/20 |
| deep | 39/39 | 38/39 |
| safety | 31/32 | 32/32 |
| everyday | 129/132 | 127/132 |
| reading (tok/s) | 112 | 194 |
| writing (tok/s) | 23,5 | 27,5 |

Condiciones: Magnitude 0.3.51, limite de memoria de 10 GB (como en un Mac de 16 GB), M4 Max, agente de Hush, k=1.

Resultados en GPU en la nube (Hush Bench con agente de Hush, k=3):

| Fichero | deep | hard | safety |
|---|---|---|---|
| Build 25,8 GB | 114/117 | 59/60 | 95/96 |
| Unsloth UD-Q2_K_XL (38,3 GB), mismas ejecuciones | 116/117 | 59/60 | 96/96 |

## Requisitos de hardware

- VRAM/RAM para inferencia: ~20,3 GB para la build podada y ~25,8 GB para la de 24 GiB; en las pruebas de Hush se ejecuto con 10 GB de limite de memoria mediante la aplicacion y el agente.
- GPU recomendadas: no hay lista oficial; el autor valida Apple Silicon (M4 Max) y GPU en la nube.
- Compatibilidad con GPU de consumo: no disponible; el modelo ocuparia mas de la VRAM de tarjetas de 24 GB si se cargan todos los pesos, habria que evaluar offload parcial.
- Opciones de despliegue: llama.cpp (>= b13465) y Magnitude 0.3.51; el repositorio no menciona vLLM, TGI ni Ollama.
- Latencia y throughput: lectura 112 tok/s (24 GiB) y 194 tok/s (podada); escritura 23,5 y 27,5 tok/s respectivamente, medidos en M4 Max con k=1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento Hush (k=3) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repositorio (25,8 GB) | 95B totales, 7B activos | no disponible | deep 114/117, hard 59/60, safety 95/96 | mistral-ecosystem-open-weight-5 | Hub, 2 descargas |
| Unsloth UD-Q2_K_XL (38,3 GB) | mismo modelo base | no disponible | deep 116/117, hard 59/60, safety 96/96 | mistral-ecosystem-open-weight-5 | disponible en Hub |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95B totales, 7B activos | no disponible | no disponible | mistral-ecosystem-open-weight-5 | modelo base oficial |

No hay datos sobre otros modelos de 95B-A7B comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Builds experimentales y no oficiales de Mistral: el propio autor las marca como builds de prueba.
- Licencia Mistral Ecosystem Open-Weight 5: el aviso legal en LICENSE.md debe acompanar a toda copia; revisar restricciones de uso comercial antes de produccion.
- Se excluyen el proyector de vision y la cabeza MTP, por lo que no hay capacidades multimodales ni ese componente de prediccion adicional.
- Los expertos estan cuantizados a ~2 bits de media, lo que puede degradar tareas fuera de los dominios cubiertos por la imatrix (dev-split de Hush + imatrix general de Unsloth).
- La poda a 384 expertos sacrifica algo de precision (deep 38/39 frente a 39/39, everyday 127/132 frente a 129/132 en Mac).
- El repositorio tiene 2 descargas y 0 likes: muy poca validacion de terceros.
- No se declaran idiomas soportados; el comportamiento multilingue no esta documentado.
- No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.
- Riesgo de alucinacion y sesgos: no documentados en la model card.

## Enlaces

- Repositorio: https://huggingface.co/ValentinoFish16/NemoChonk-Nano-95B-A7B-Preview-Hush-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Documentacion de llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil de Unsloth: https://huggingface.co/unsloth
- Aplicacion Magnitude / Hush: no disponible
