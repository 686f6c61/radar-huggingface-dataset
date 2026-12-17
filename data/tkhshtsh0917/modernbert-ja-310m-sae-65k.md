# tkhshtsh0917/modernbert-ja-310m-sae-65k

## Resumen

`modernbert-ja-310m-sae-65k` es un autoencoder disperso (SAE, *sparse autoencoder*) de tipo Top-K entrenado sobre los estados ocultos finales del encoder japonés `sbintuitions/modernbert-ja-310m`. Lo desarrolla el autor `tkhshtsh0917` como parte del proyecto `muscari`, un toolkit para entrenamiento y evaluación de SAEs y recuperación dispersa aprendida (*learned sparse retrieval*). El modelo tiene 65.536 latentes con `k = 16` activos por token y se entrenó con aproximadamente mil millones de tokens de texto en japonés.

Su propósito es doble: validar que el toolkit `muscari` reproduce de extremo a extremo un SAE publicado de este encoder, y servir como diccionario de características para recuperación dispersa basada en SAE. No es un modelo generativo ni un retriever entrenado por sí mismo: es un componente intermedio que descompone las representaciones de 768 dimensiones del encoder en activaciones dispersas interpretables.

Es relevante para investigadores que trabajan en interpretabilidad mecanicista y en recuperación de información en japonés, ya que permite inspeccionar qué latentes explican que dos textos se consideren similares, y puede conectarse como cabeza de un `SparseEncoder` de Sentence Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder disperso Top-K sobre estados ocultos de ModernBERT japonés (768 dimensiones de entrada) |
| Parametros totales | no disponible (65.536 latentes, `k = 16` activos por token) |
| Parametros activos | no disponible (Top-K con 16 latentes activos por token) |
| Longitud de contexto | 1.024 tokens (textos truncados a 1.024 en entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | `sae.safetensors` y `sae_config.json` (exportación muscari, versión de formato 1) |

## Arquitectura y entrenamiento

El modelo es un autoencoder disperso Top-K que opera sobre la última capa oculta del encoder `sbintuitions/modernbert-ja-310m`, de 768 dimensiones. La capa dispersa tiene 65.536 latentes y mantiene exactamente `k = 16` activos por token. Las entradas son únicamente tokens de contenido, sin prompt, y los textos se truncan a 1.024 tokens.

El entrenamiento se realizó con 999.997.440 tokens de texto en japonés usando el toolkit `muscari`. El corpus consta de 8.953.217 filas construidas a partir de datasets públicos: pares FAQ web de `mahiyama/mqa-ja` (5.823.586 filas, CC0-1.0), pares QA de Wikipedia de `mahiyama/auto-wiki-qa` (2.376.503 filas, CC BY-SA 4.0), artículos de `wikimedia/wikipedia` `20231101.ja` (123.103 filas, CC BY-SA 3.0 y GFDL), pasajes de `hpprc/emb` `baobab-wiki-retrieval` (349.436 filas, Apache 2.0) y preguntas de varios subconjuntos de `hpprc/emb` (280.589 filas). No se incluyó datos derivados de MS MARCO ni datos de uso exclusivamente no comercial, y se eliminaron las filas cuya pregunta coincidía con alguna de JQaRA tras normalización NFKC para evitar contaminación en la evaluación.

## Capacidades

- Descomposición dispersa de representaciones: transforma los estados ocultos de 768 dimensiones del encoder en vectores de 65.536 dimensiones con 16 entradas no nulas por token.
- Reconstrucción de representaciones: permite decodificar las activaciones dispersas de vuelta al espacio del encoder.
- Interpretabilidad de similitud: mediante `shared_latents` identifica qué latentes comparten dos textos, su peso en la puntuación y el token de cada texto donde cada latente es más fuerte.
- Recuperación dispersa: puede usarse como cabeza de un `SparseEncoder` de Sentence Transformers con el SAE congelado, mediante `build_sparse_encoder`.
- Análisis de latentes: permite identificar latentes activos en casi todos los textos (por ejemplo, el latente 43688, activo en todos los textos de una muestra de JQaRA) y enmascararlos con `masked_latents`.
- No es un modelo generativo: no produce texto, no hace razonamiento ni tool calling, no soporta agentes ni capacidades multimodales.
- Multilingüe: no; entrenado y orientado únicamente a japonés.

## Casos de uso

- Interpretabilidad de recuperación en japonés: analizar por qué un par consulta-documento se considera relevante, inspeccionando los latentes compartidos y los tokens que los activan, útil para depurar sistemas de búsqueda.
- Recuperación dispersa experimental: usar el SAE como cabeza de un `SparseEncoder` con Sentence Transformers para construir un índice disperso sobre documentos japoneses, aunque sin entrenamiento de recuperación el rendimiento es limitado (alrededor de 0,47 nDCG@10 en JQaRA frente a 0,64 tras un entrenamiento corto).
- Investigación en SAEs: servir como referencia reproducible para validar implementaciones de SAEs Top-K sobre encoders japoneses y comparar métricas de reconstrucción y dispersión.
- Análisis de latentes frecuentes: detectar y enmascarar latentes activos en la mayoría de documentos (los 72 latentes activos en más de la mitad de los documentos de JQaRA concentran la mitad de los FLOPS) para reducir coste y mejorar ligeramente el ranking (nDCG@10 de 0,470 a 0,481 ± 0,005).
- Estudio de polisemia y sinonimia a nivel de token: los latentes pueden unir tokens distintos con función similar (por ejemplo, `一番高い` y `高い`, o `日本で` y `日本一`), lo que permite estudiar relaciones léxicas en japonés.
- Base para entrenar retrievers propios: punto de partida para entrenar cabezas de recuperación dispersa sobre el encoder `sbintuitions/modernbert-ja-310m` con el SAE congelado.
- Evaluación de toolkits: verificar que una implementación de SAE reproduce resultados publicados de extremo a extremo sobre un encoder concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card menciona mediciones internas sobre JQaRA (100 consultas con 9.789 documentos candidatos): el modelo sin entrenamiento de recuperación alcanza aproximadamente 0,47 nDCG@10 frente a 0,64 tras un entrenamiento corto, y el enmascarado de los 72 latentes más frecuentes eleva el nDCG@10 de 0,470 a 0,481 (± 0,005). No se proporcionan tablas comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,4 GB, por lo que el SAE cabe holgadamente en GPUs de consumo, pero el encoder base `modernbert-ja-310m` añade su propio coste de memoria.
- GPU recomendadas: no disponibles; por el tamaño del repositorio (0,4 GB) y del encoder base (310M parámetros), es viable en GPUs de consumo como RTX 4090 o inferiores.
- Cabe en GPU de consumo: sí, previsiblemente, dado el tamaño del SAE y del encoder base.
- Opciones de despliegue: librería `muscari` (`pip install "muscari[retrieval]>=1.0,<2"`), con integración en Sentence Transformers mediante `build_sparse_encoder`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la información proporcionada. La model card menciona otros artefactos del mismo autor que podrían servir de comparación, pero sin cifras:

| Modelo | Base | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|
| `tkhshtsh0917/modernbert-ja-310m-sae-65k` | `sbintuitions/modernbert-ja-310m` | SAE Top-K (65.536 latentes, k=16) | Apache 2.0 | Hugging Face |
| `tkhshtsh0917/ruri-v3-pt-310m-sae-65k` | `cl-nagoya/ruri-v3-pt-310m` | SAE Top-K | no disponible | Hugging Face |
| `tkhshtsh0917/muscari-ja-310m-sae` | `cl-nagoya/ruri-v3-pt-310m` | Retriever disperso entrenado | no disponible | Hugging Face |
| `tkhshtsh0917/muscari-ja-310m-vocab` | `cl-nagoya/ruri-v3-pt-310m` | Retriever con cabeza de vocabulario | no disponible | Hugging Face |

## Limitaciones y advertencias

- No es un modelo generativo ni un retriever entrenado: sin entrenamiento de recuperación, su rendimiento en ranking es bajo (aproximadamente 0,47 nDCG@10 en JQaRA frente a 0,64 tras entrenamiento).
- Idioma: únicamente japonés; no se ha entrenado ni evaluado en otros idiomas.
- Contexto: los textos se truncan a 1.024 tokens, lo que limita documentos largos.
- Sesgos: no se documentan sesgos conocidos, pero el entrenamiento depende de datasets públicos de Wikipedia y FAQ web, con la composición y sesgos propios de esas fuentes.
- Riesgo de alucinación: no aplica directamente al no ser generativo, aunque la reconstrucción del SAE es aproximada y puede perder información de los estados ocultos.
- Licencia: Apache 2.0 para el SAE, pero los datos de entrenamiento incluyen fuentes con licencias CC BY-SA 3.0/4.0 y GFDL, lo que puede afectar a la redistribución de derivados.
- Caveat de producción: el modelo está pensado como referencia de validación del toolkit y como diccionario para recuperación dispersa; para un retriever propio sobre el mismo encoder, la model card recomienda partir de `ruri-v3-pt-310m-sae-65k`.
- Dependencia de la librería `muscari` (versión >=1.0,<2) para cargar y usar el SAE.
- Latentes dominantes: el latente 43688 está activo en todos los textos de la muestra de JQaRA y conviene enmascararlo; los 72 latentes más frecuentes concentran la mitad de los FLOPS.

## Enlaces

- Hugging Face: https://huggingface.co/tkhshtsh0917/modernbert-ja-310m-sae-65k
- Encoder base: https://huggingface.co/sbintuitions/modernbert-ja-310m
- Repositorio muscari: https://github.com/tkhshtsh0917/muscari
- Guía de evaluación de SAE: https://tkhshtsh0917.github.io/muscari/guides/evaluate-sae/#why-two-texts-match
- Mediciones del SAE publicado: https://tkhshtsh0917.github.io/muscari/measurements/published-sae/#latents-that-are-active-in-most-texts
- Retriever relacionado: https://huggingface.co/tkhshtsh0917/muscari-ja-310m-sae
- Retriever con cabeza de vocabulario: https://huggingface.co/tkhshtsh0917/muscari-ja-310m-vocab
- SAE de referencia para ruri-v3: https://huggingface.co/tkhshtsh0917/ruri-v3-pt-310m-sae-65k
- Dataset JQaRA: https://huggingface.co/datasets/hotchpotch/JQaRA
- Dataset mqa-ja: https://huggingface.co/datasets/mahiyama/mqa-ja
- Dataset auto-wiki-qa: https://huggingface.co/datasets/mahiyama/auto-wiki-qa
- Dataset Wikipedia japonés: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset hpprc/emb: https://huggingface.co/datasets/hpprc/emb
