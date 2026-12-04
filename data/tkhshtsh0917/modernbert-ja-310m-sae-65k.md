# tkhshtsh0917/modernbert-ja-310m-sae-65k

## Resumen

modernbert-ja-310m-sae-65k es un autoencoder disperso (SAE, *sparse autoencoder*) de tipo Top-K entrenado sobre los estados ocultos finales del encoder japonés sbintuitions/modernbert-ja-310m. Lo desarrolla tkhshtsh0917 y su propósito principal es doble: verificar que el conjunto de herramientas muscari reproduce de extremo a extremo un SAE publicado para este encoder, y servir como diccionario de características para recuperación dispersa (*sparse retrieval*) basada en SAE. No es un modelo generativo ni un encoder de recuperación entrenado, sino un componente que descompone las activaciones de 768 dimensiones del encoder en 65.536 latentes, de los cuales solo 16 están activos por token.

El SAE se entrenó sobre aproximadamente mil millones de tokens de texto japonés (999.997.440), con textos truncados a 1.024 tokens y sin *prompts*: solo tokens de contenido. El repositorio ocupa 0,4 GB y se distribuye en el formato de exportación propio de muscari (versión 1), compuesto por `sae.safetensors` y `sae_config.json`. La licencia es Apache 2.0 y el idioma soportado es exclusivamente japonés.

Su relevancia actual reside en el interés creciente por la interpretabilidad mecánica y por la recuperación dispersa aprendida. El modelo incluye mediciones publicadas sobre JQaRA que muestran cómo ciertos latentes ubicuos (activos en más de la mitad de los documentos) concentran la mitad de los FLOPs y cómo enmascararlos mejora ligeramente el nDCG@10, un resultado útil para quien investigue cabezas de recuperación basadas en SAE.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder disperso Top-K (SAE) sobre los estados ocultos finales de un encoder ModernBERT |
| Parametros totales | no disponible (el SAE tiene 65.536 latentes sobre entradas de 768 dimensiones) |
| Parametros activos | 16 latentes activos por token (Top-K, k = 16) |
| Longitud de contexto | 1.024 tokens (truncado en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en float32 para el SAE; encoder en bfloat16 durante el entrenamiento) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | muscari export, version 1 (`sae.safetensors`, `sae_config.json`) |

## Arquitectura y entrenamiento

El SAE opera sobre la última capa oculta del encoder sbintuitions/modernbert-ja-310m, que produce representaciones de 768 dimensiones. La capa dispersa proyecta esas activaciones a 65.536 latentes y aplica una selección Top-K con k = 16, de modo que cada token queda representado por exactamente 16 características no nulas. El entrenamiento se realizó con el *trainer* `topk` de muscari 0.1.0, con una tasa de aprendizaje de 5e-4, calentamiento del 5 %, coeficiente auxiliar de 0,03125 con aux-k de 256, umbral de latentes muertos tras 10 millones de tokens y un 5 % de filas reservadas para evaluación. El encoder se ejecutó con autocast en bfloat16 y el SAE en float32 sobre una única NVIDIA RTX 4090 durante 6,6 horas, a unos 42.000 tokens por segundo.

El corpus de entrenamiento consta de 8.953.217 filas construidas a partir de conjuntos públicos: pares de preguntas y respuestas web de mahiyama/mqa-ja (5,8 millones de filas, CC0-1.0), pares de QA de Wikipedia de mahiyama/auto-wiki-qa (2,4 millones, CC BY-SA 4.0), artículos de Wikipedia en japonés (123.103 filas), pasajes de Wikipedia de hpprc/emb (349.436 filas) y un conjunto de preguntas de varias fuentes (280.589 filas). Se excluyeron datos derivados de MS MARCO y datos solo de uso no comercial, y se eliminaron las filas cuya pregunta coincidía con JQaRA tras normalización NFKC, ya que ese conjunto se usó para evaluar los modelos de recuperación. El entrenamiento leyó el corpus en flujo barajado y alcanzó los mil millones de tokens al inicio de su segunda pasada: 735.557.255 tokens de documentos y 264.791.148 de consultas.

## Capacidades

- Descomposición interpretable de activaciones: convierte los estados ocultos del encoder en 65.536 características dispersas con 16 activos por token.
- Reconstrucción de representaciones: la función `decode` permite recuperar una aproximación del estado oculto original a partir de las características.
- Análisis de coincidencias entre textos: la utilidad `shared_latents` identifica qué latentes comparten dos textos, su peso en la puntuación y el token de cada texto donde el latente es más fuerte.
- Recuperación dispersa: puede usarse como cabeza de un `SparseEncoder` de Sentence Transformers con el SAE congelado, generando representaciones dispersas para búsqueda.
- Enmascaramiento de latentes: permite excluir latentes concretos (por ejemplo, el 43688) mediante `masked_latents` para analizar su impacto en el ranking.
- Capacidades multilingües: no disponibles; el modelo está entrenado exclusivamente sobre japonés.
- No soporta generación de texto, tool calling, agentes, visión ni audio: es un componente de análisis y recuperación, no un modelo generativo.

## Casos de uso

- Interpretabilidad de encoders japoneses: inspeccionar qué características activa el encoder modernbert-ja-310m ante distintos textos, usando `shared_latents` para relacionar tokens y latentes concretos y estudiar el comportamiento interno del modelo.
- Recuperación dispersa en japonés: construir un `SparseEncoder` con el SAE congelado para generar vectores dispersos de consultas y documentos y calcular similitudes, aprovechando que solo 16 de 65.536 dimensiones están activas por token.
- Análisis de latentes ubicuos: identificar características activas en la mayoría de documentos (como el latente 43688) y evaluar su efecto en el ranking, aplicando `masked_latents` para medir cambios en nDCG@10.
- Validación de herramientas de entrenamiento de SAE: servir como referencia reproducible para comprobar que muscari reproduce un SAE publicado de este encoder de extremo a extremo, comparando configuraciones y curvas de entrenamiento.
- Estudio de eficiencia computacional: analizar la concentración de FLOPs en pocos latentes (los 72 latentes activos en más de la mitad de documentos concentran la mitad de los FLOPs) para diseñar cabezas de recuperación más económicas.
- Investigación en recuperación learned sparse: usar el diccionario de 65.536 latentes como base para experimentos de *learned sparse retrieval* sobre corpus japoneses, partiendo de las mediciones publicadas sobre JQaRA.

## Benchmarks y rendimiento

Los únicos datos publicados en la información disponible corresponden a las mediciones sobre JQaRA (100 consultas con 9.789 documentos candidatos):

| Metrica | Valor |
|---|---|
| nDCG@10 con todos los latentes | 0,470 |
| nDCG@10 sin los 72 latentes activos en más de la mitad de documentos | 0,481 (+0,012 ± 0,005) |
| FLOPs relativos sin esos 72 latentes | cae de 35,2 a 18,1 |
| Latente 43688 | activo en todos los textos de la muestra; su exclusión no cambió el ranking |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. Cabe señalar que la cabeza de recuperación sin entrenamiento de recuperación ordena mal; las cifras anteriores provienen de un modelo cuyo encoder se entrenó con el SAE congelado.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 0,4 GB; el SAE en float32 requiere aproximadamente 0,4 GB, más la memoria del encoder modernbert-ja-310m (310 millones de parámetros) para generar los estados ocultos.
- GPU recomendadas: el entrenamiento se realizó en una única NVIDIA RTX 4090, por lo que la inferencia cabe holgadamente en GPUs de consumo.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos unos pocos GB de VRAM (por ejemplo, RTX 3060 en adelante) para ejecutar encoder y SAE juntos.
- Opciones de despliegue: la librería muscari (con extra `retrieval`), instalable desde el repositorio Git en la versión v0.1.1; integración con Sentence Transformers mediante `build_sparse_encoder`. No se documentan opciones para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: durante el entrenamiento se procesaron unos 42.000 tokens por segundo en una RTX 4090; no se publican cifras de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| modernbert-ja-310m-sae-65k | SAE Top-K sobre encoder japonés | 65.536 latentes, 16 activos | 1.024 tokens | Apache 2.0 | Hugging Face |
| sbintuitions/modernbert-ja-310m | Encoder ModernBERT japonés | 310 millones | no disponible | no disponible | Hugging Face |
| SAE publicados de otros encoders | SAE sobre estados ocultos | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de otros SAE comparables con los que establecer una comparación cuantitativa de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- El modelo es específico de japonés; no se ha entrenado ni evaluado en otros idiomas.
- No es un modelo generativo ni un encoder de recuperación entrenado: la cabeza de recuperación sin entrenamiento ordena mal, y las cifras de nDCG@10 citadas corresponden a un modelo con el encoder entrenado con el SAE congelado.
- Los textos se truncan a 1.024 tokens y el entrenamiento no usó *prompts*, solo tokens de contenido; introducir prompts puede alejar las activaciones de la distribución de entrenamiento.
- Riesgo de interpretación errónea de latentes: la existencia de latentes ubicuos como el 43688, activo en todos los textos de la muestra, sugiere que parte de las características codifican información posicional o genérica más que semántica.
- Las mediciones sobre JQaRA se basan en una muestra concreta (100 consultas, 9.789 documentos) y sus condiciones y límites están documentados en la página de mediciones del proyecto; no deben extrapolarse sin verificación.
- Licencia Apache 2.0: permite uso comercial, pero los datos de entrenamiento incluyen fuentes con licencias CC BY-SA y GFDL (Wikipedia), cuyas obligaciones de atribución y compartir igual podrían afectar a obras derivadas.
- El formato de pesos es propietario de muscari (versión 1), lo que limita su uso fuera de ese ecosistema sin conversión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tkhshtsh0917/modernbert-ja-310m-sae-65k
- Modelo base: https://huggingface.co/sbintuitions/modernbert-ja-310m
- Repositorio de muscari: https://github.com/tkhshtsh0917/muscari
- Guía de evaluación de SAE: https://tkhshtsh0917.github.io/muscari/guides/evaluate-sae/
- Mediciones del SAE publicado: https://tkhshtsh0917.github.io/muscari/measurements/published-sae/
- Dataset JQaRA: https://huggingface.co/datasets/hotchpotch/JQaRA
- Dataset mahiyama/mqa-ja: https://huggingface.co/datasets/mahiyama/mqa-ja
- Dataset mahiyama/auto-wiki-qa: https://huggingface.co/datasets/mahiyama/auto-wiki-qa
- Dataset wikimedia/wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset hpprc/emb: https://huggingface.co/datasets/hpprc/emb
