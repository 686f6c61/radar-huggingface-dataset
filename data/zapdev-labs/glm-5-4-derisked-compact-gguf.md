# Zapdev-Labs/GLM-5.4-DERISKED-Compact-GGUF

## Resumen

GLM-5.4-DERISKED-Compact-GGUF es una cuantizacion en formato GGUF del modelo GLM-5.4-DERISKED-Compact, publicada por Zapdev-Labs el 24 de diciembre de 2026. Se trata de un transformer con arquitectura GLM Loop (26 capas de prelude, 28 capas ejecutadas dos veces y 24 capas de coda) y mezcla de expertos (MoE) con 256 expertos enrutados, top-8 routing, 78 capas fisicas y un experto compartido por capa dispersa. El paquete de pesos completo registra 743.578.286.082 parametros.

El modelo es solo de texto: los tensores de vision y la capa MTP (multi-token prediction) del modelo base no estan incluidos. Soporta ingles y chino (en, zh) y se distribuye bajo la licencia glm-5.4-license. Su relevancia radica en que reduce un modelo de 743 B de parametros a un paquete GGUF de 199,29 GB (variante GTQ2L) con una perplexidad (PPL) de 4,1623 en WikiText-2, frente a 1,8753 del source MXFP8 y 4,1583 del pack de safetensors Compact.

Requiere un runtime especial: no es compatible con llama.cpp ni Ollama estandar, sino que exige un fork parcheado de llama.cpp (notforu777/llama.cpp) y los dos parches que se incluyen con cada variante. El repo ocupa 199,3 GB y acumula 318 descargas y 1 like.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLM Loop Transformer con MoE (26 capas prelude, 28 capas ejecutadas dos veces, 24 capas coda; 78 capas fisicas; 256 expertos enrutados, top-8, un experto compartido por capa dispersa) |
| Parametros totales | 743.578.286.082 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la prueba de perplexidad usa ventanas de 512 tokens) |
| Tipos de cuantizacion | GTQ2L (codigos de 2 bits de cuatro niveles y escala logaritmica de un byte, con escalas de referencia FP16 por fila), Dynamic IQ (formatos GGML IQ por matriz de experto, guiado por calibracion), Dynamic Q4 (Q4_K por defecto con Q5_K/Q6_K en proyecciones de mayor energia de entrada) |
| Idiomas soportados | en, zh |
| Licencia | glm-5.4-license (upstream GLM-5.4 License) |
| Formato de pesos | GGUF (20 shards en la variante GTQ2L) |

## Arquitectura y entrenamiento

La arquitectura GLM Loop combina un transformer con repeticion de capas y MoE: 26 capas de prelude seguidas de 28 capas que se ejecutan dos veces y 24 capas de coda, lo que da 78 capas fisicas. Hay 75 capas dispersas MoE con top-8 routing y un experto compartido por capa dispersa. Los 256 expertos enrutados se cuantizan de forma distinta segun la variante: GTQ2L conserva los codigos y escalas del pack Compact original, mientras que Dynamic Q4 re-encoda los expertos enrutados originales MXFP8 con los codecs de fila CUDA de Unsloth (Q4_K por defecto, Q5_K/Q6_K para proyecciones de mayor energia medidada en calibracion).

El proceso de cuantizacion no implica un entrenamiento nuevo, sino una re-codificacion de pesos: Dynamic IQ usa calibracion con 64 ventanas de entrenamiento de WikiText-2 sin procesar, separadas de las ventanas de evaluacion. La variante GTQ2L conserva las proyecciones de atencion Q/output y las MLPs densas/compartidas en 4 bits afin, y las K/V de atencion se almacenan en FP16. No se informa del numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF/DPO en la documentacion disponible.

## Capacidades

- Generacion de texto multilingue en ingles y chino.
- Razonamiento y conversacion multi-turno (pipeline text-generation, tag conversational).
- Soporte de tool calling y function calling: no disponible explicitamente en la model card.
- Capacidades de agentes y razonamiento multi-paso: no documentadas.
- Modo thinking: no disponible (no se menciona; solo se indica la existencia de etiquetas think en el modelo base si aplica, sin detalle en esta ficha).
- Vision: NO incluida en este GGUF (los tensores de vision del base se han excluido).
- MTP (multi-token prediction): NO incluida (capa excluida).
- Capacidades de codigo, matematicas o audio: no se documentan resultados especificos en la model card.

## Casos de uso

- Generacion de texto en ingles y chino como modelo base de pruebas de cuantizacion: el paquete permite reproducir mediciones de perplexidad (PPL) en WikiText-2 con un runtime parcheado, sirviendo de referencia para comparar variantes GTQ2L frente a Dynamic IQ o Dynamic Q4.
- Chat conversacional de dos idiomas con despliegue local: al caber en 199,29 GB en 20 shards y estar orientado a text-generation, puede usarse en entornos con GPUs de clase servidor para conversacion en ingles y chino, siempre con el runtime parcheado.
- Evaluacion de arquitecturas Loop Transformer: el modelo permite experimentar con la ejecucion repetida de 28 capas y MoE top-8 en un entorno controlado (CPU nativa o evaluador GPU con streaming de capas) para investigacion sobre eficiencia de capas recurrentes.
- Demostracion educativa de cuantizacion GGUF de 2 bits con escalas logaritmicas (GTQ2L): sirve para ilustrar el compromiso entre tamano (199,29 GB, PPL 4,1623) y calidad frente a formatos experimentales (Dynamic IQ balanced: 171,10 GB, PPL 8,5846).
- Pruebas de infraestructura de despliegue con parches de llama.cpp: util para validar flujos de aplicación de parches (llama_cpp_glm54_gtq.patch y llama_cpp_glm54_gtq_quality.patch) sobre el fork notforu777/llama.cpp en pipelines de CI interna.
- Investigacion sobre calibracion guiada por datos de WikiText-2: las ventanas de calibracion (64 de entrenamiento) permiten reproducir experimentos de cuantizacion por matriz de experto, manteniendo fijas atencion, MLP densas, embeddings y head.
- Escenario de texto puro cuando no se necesita vision ni prediccion multi-token: elimina los tensores de vision y MTP del base y reduce el repo a 199,3 GB, adecuado si el presupuesto de disco y memoria es limitado.

## Benchmarks y rendimiento

Datos de perplexidad en WikiText-2 (mismas 32 ventanas x 512 tokens, posiciones 256-510 prediciendo 257-511, 8.160 predicciones evaluadas; fuente: model card):

| Modelo / variante | Tamano | Perplexidad (PPL) | Notas |
|---|---|---|---|
| DERISKED MXFP8 source | no disponible | 1,8753 | Referencia de origen |
| Compact Safetensors pack | no disponible | 4,1583 | Referencia de compactado |
| GTQ2L (este repo) | 199,29 GB | 4,1623 | 20 shards; cumple objetivo PPL < 5,0 |
| Dynamic IQ balanced | 171,10 GB | 8,5846 | Experimental; shards no subidos |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible numericamente. El paquete GTQ2L ocupa 199,29 GB en disco (20 shards) en GB decimales, y el repo completo 199,3 GB; el runtime requiere memoria adicional para el estado de ejecucion.
- GPU recomendadas: NVIDIA L40 usada en la evaluacion con un evaluador GPU con streaming de capas (layer-streamed), con pase forward en FP32 sobre los tensores reales.
- Cabe en consumer GPU: no disponible (por el tamano de 199,29 GB es inviable en GPUs de consumo; el autor presenta la ejecucion nativa en CPU como la opcion comprobada).
- Opciones de despliegue: llama-cli del fork parcheado (required: notforu777/llama.cpp, commit 24cc58d7fc4d439bc5a736f8c1813ef7aefece57, con llama_cpp_glm54_gtq.patch y llama_cpp_glm54_gtq_quality.patch). NO compatible con llama.cpp estandar ni Ollama.
- Latencia y throughput estimados: no disponible. Solo se indica `-c 4096` en el ejemplo y ejecucion CPU con `-ngl 0`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Perplexidad WikiText-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.4-DERISKED-Compact-GGUF GTQ2L (este) | 743.578.286.082 | no disponible | 4,1623 | glm-5.4-license | 20 shards, 199,29 GB |
| GLM-5.4-DERISKED-Compact-GGUF Dynamic IQ balanced | 743.578.286.082 | no disponible | 8,5846 | glm-5.4-license | Shards no subidos (171,10 GB) |
| GLM-5.4-DERISKED-Compact (base safetensors) | no disponible | no disponible | 4,1583 | glm-5.4-license | Hugging Face (base_model) |
| GLM-5.4-DERISKED (original) | no disponible | no disponible | 1,8753 (MXFP8 source) | no disponible | Hugging Face |

Solo se dispone de comparaciones con variantes del mismo modelo; no hay modelos externos comparables en la informacion disponible.

## Limitaciones y advertencias

- Solo ingles y chino; sin soporte documentado de otros idiomas.
- Sin vision ni MTP: el paquete es solo de texto.
- Requiere runtime parcheado: no carga en llama.cpp estandar ni Ollama; el autor declina expresamente hacer claims de compatibilidad con ellos.
- Las cifras de PPL corresponden a un modelo de lenguaje en un sample de WikiText-2 (32 ventanas, 8.160 predicciones) y no indican calidad de chat, de codigo ni de seguimiento de instrucciones.
- La variante Dynamic IQ balanced se marca como experimental (PPL 8,5846 > objetivo 5,0) y sus shards no estan subidos.
- Riesgo de alucinacion y sesgos: no disponible (no documentados en la model card).
- Licencia glm-5.4-license: uso comercial sujeto a los terminos del upstream; revisar el fichero LICENSE antes de uso comercial.
- Algunos shards pueden faltar: solo GTQ2L tiene los 20 shards subidos; las demas variantes estan en pruebas.
- El primer shard es el punto de entrada del modelo, no un fichero autonomo; hay que descargar todos los shards de una variante y verificar con SHA256SUMS.

## Enlaces

- Hugging Face: https://huggingface.co/Zapdev-Labs/GLM-5.4-DERISKED-Compact-GGUF
- Modelo base (safetensors Compact): https://huggingface.co/Zapdev-Labs/GLM-5.4-DERISKED-Compact/tree/6ea397e32211cdb4c74ff353e5781e9ad8941c27
- GLM-5.4-DERISKED (Blackfrost-Research): https://huggingface.co/Blackfrost-Research/GLM-5.4-DERISKED
- Fork llama.cpp (notforu777): https://github.com/notforu777/llama.cpp/tree/24cc58d7fc4d439bc5a736f8c1813ef7aefece57
- Codecs CUDA de Unsloth (gguf_requant.py): https://github.com/unslothai/unsloth/blob/668f285bf9033d9d1a36d2c5afbc0a6ac4d19ab7/unsloth/models/gguf_requant.py
- Dataset WikiText-2: https://huggingface.co/datasets/Salesforce/wikitext
- Ruta GTQ2L en el repo: https://huggingface.co/Zapdev-Labs/GLM-5.4-DERISKED-Compact-GGUF/tree/main/GTQ2L
