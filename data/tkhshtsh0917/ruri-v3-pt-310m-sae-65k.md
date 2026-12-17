# tkhshtsh0917/ruri-v3-pt-310m-sae-65k

## Resumen

`ruri-v3-pt-310m-sae-65k` es un autoencoder disperso (SAE) de tipo Top-K entrenado sobre los estados ocultos finales del encoder japonés `cl-nagoya/ruri-v3-pt-310m`, publicado por el usuario `tkhshtsh0917` dentro del proyecto `muscari`. El SAE proyecta cada token a 65.536 latentes de los que solo 16 permanecen activos, lo que produce representaciones dispersas interpretables y reutilizables como cabecera de recuperación léxica aprendida (learned sparse retrieval).

El modelo se entrenó sobre 999.997.440 tokens de consultas y documentos en japonés procedentes de siete subconjuntos de `cl-nagoya/ruri-v3-dataset-ft`, con el encoder congelado y el SAE en float32. Su propósito declarado es servir de brazo SAE en una comparativa entre un retriever denso y cabeceras dispersas sobre el mismo encoder; el autor publica también los retrievers derivados `muscari-ja-310m-sae` y `muscari-ja-310m-vocab`.

Es relevante para quien investigue recuperación de información en japonés con representaciones dispersas aprendidas, interpretabilidad de encoders o evaluación de SAE sobre modelos de embedding, ya que incluye configuración completa de entrenamiento, curva de entrenamiento y métricas de reconstrucción y recuperación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse autoencoder Top-K sobre estados ocultos de un transformer encoder (cl-nagoya/ruri-v3-pt-310m) |
| Parametros totales | No disponible (65.536 latentes; dimensión de entrada 768) |
| Parametros activos | No aplica (no es MoE); 16 latentes activos por token |
| Longitud de contexto | 1.024 tokens (los textos se cortan a 1.024 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Japonés (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | muscari export, versión de formato 1 (`sae.safetensors`, `sae_config.json`) |

## Arquitectura y entrenamiento

El SAE opera sobre el estado oculto final de 768 dimensiones de `cl-nagoya/ruri-v3-pt-310m`. Cada texto se procesa con un prefijo específico (`検索クエリ: ` para consultas y `検索文書: ` para documentos) y el SAE ve únicamente los tokens de contenido, no los del prefijo. La capa dispersa tiene 65.536 latentes con `k = 16` activos por token, entrenada con el trainer `topk` de `muscari` (`--num-latents 65536 --k 16 --batch-tokens 8192 --lr 5e-4 --warmup-frac 0.05 --aux-k 256 --aux-coef 0.03125 --dead-after-tokens 10000000 --total-tokens 1000000000 --holdout-pct 5 --seed 42`), con el encoder en autocast bfloat16 y el SAE en float32 sobre una NVIDIA RTX 4090 durante 6,3 horas (unos 44.000 tokens por segundo).

Los datos provienen de siete subconjuntos de `cl-nagoya/ruri-v3-dataset-ft` (352.914 filas antes del filtrado): `auto-wiki-qa-nemotron` (154.956 filas), `jsquad` (61.659), `jaquad` (31.253), `quiz-works` (30.631), `mkqa` (30.310), `miracl` (25.905) y `mr-tydi` (18.200). La columna `anc` se leyó como consultas y `pos`/`neg` como documentos. Se eliminaron las filas cuya pregunta coincidía, tras normalización NFKC, con alguna pregunta de JQaRA, para evitar contaminación en la evaluación. No se incluyó ningún dato derivado de MS MARCO ni subconjuntos restringidos a uso no comercial. El 5 % de las filas se reservó para evaluación.

## Capacidades

- Proyección de estados ocultos a representaciones dispersas de 65.536 latentes con 16 activos por token.
- Reconstrucción de estados ocultos mediante `sae.decode(features)`.
- Uso como cabecera de un `SparseEncoder` de Sentence Transformers con el SAE congelado, mediante `muscari.heads.build_sparse_encoder`.
- Codificación de consultas y documentos con los prefijos `検索クエリ: ` y `検索文書: ` respectivamente.
- Soporte de recuperación léxica aprendida (learned sparse retrieval) para búsqueda en japonés.
- Procesamiento de textos en japonés hasta 1.024 tokens.
- No dispone de generación de texto, tool calling, capacidades multimodales ni modo de razonamiento.

## Casos de uso

- Búsqueda léxica aprendida en japonés: usar el SAE congelado como cabecera de `cl-nagoya/ruri-v3-pt-310m` para generar representaciones dispersas de consultas y documentos y puntuar con `model.similarity`, aprovechando que 16 activos por token permiten índices invertidos eficientes.
- Reproducción de la comparativa denso frente a disperso: el autor publica este SAE específicamente para repetir el brazo SAE de su comparativa sobre el mismo encoder, con la configuración de entrenamiento y la curva registradas en `trainer_config.json` y `train_log.jsonl`.
- Investigación en interpretabilidad de encoders japoneses: analizar qué latentes se activan por token y qué características capturan, ya que el SAE expone 65.536 latentes con activación dispersa sobre estados de 768 dimensiones.
- Evaluación de SAE sobre modelos de embedding: usar `muscari eval-sae` y `muscari probe-sae` para medir FVU y latentes nunca activos sobre textos propios, comparando con el SAE de `modernbert-ja-310m` como referencia.
- Filtrado y deduplicación de corpus japonés: las representaciones dispersas por token pueden servir para detectar solapamiento léxico-semántico entre documentos antes de construir un índice.
- Base para entrenar un retriever específico de dominio: partir de este SAE congelado y entrenar la cabecera con datos propios en japonés, siguiendo el esquema de `muscari-ja-310m-sae`.

## Benchmarks y rendimiento

Métricas de reconstrucción medidas con `muscari eval-sae` sobre 2 millones de tokens en cada caso, comparadas con el SAE de `modernbert-ja-310m` medido sobre su propio encoder y sus propios textos reservados:

| Textos | SAE | FVU | Latentes nunca activos |
|---|---|---|---|
| 5 % reservado del corpus | este SAE | 0,2776 | 2,2 % |
| 5 % reservado del corpus | SAE de modernbert-ja-310m | 0,1526 | 0,05 % |
| JaGovFaqs-22k (fuera del corpus) | este SAE | 0,4462 | 28,0 % |
| JaGovFaqs-22k (fuera del corpus) | SAE de modernbert-ja-310m | 0,2253 | 6,6 % |

El autor indica que este SAE reconstruye su encoder peor que el otro reconstruye el suyo, con el mismo tamaño y el mismo `k`. No se han publicado en la información disponible resultados de benchmarks de recuperación (por ejemplo, nDCG en JQaRA) para este SAE; las cifras de recuperación citadas en la model card corresponden a modelos cuyo encoder se entrenó con el SAE congelado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,4 GB y el SAE se ejecuta en float32 sobre estados de 768 dimensiones, por lo que la huella es reducida frente al encoder.
- GPU de entrenamiento utilizada: una NVIDIA RTX 4090, con el encoder en bfloat16 y el SAE en float32, durante 6,3 horas.
- Cabe en GPU de consumo: sí, el entrenamiento se realizó en una RTX 4090; no se detallan requisitos mínimos para inferencia.
- Opciones de despliegue: librería `muscari` (`pip install "muscari[retrieval]>=1.0,<2"`), con `EncoderActivationSource`, `load_sae` y `muscari.heads.build_sparse_encoder` para integrarlo como `SparseEncoder` de Sentence Transformers. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: durante el entrenamiento se registraron unos 44.000 tokens por segundo en una RTX 4090; no se publican cifras de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Latentes / dimensión | k activos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tkhshtsh0917/ruri-v3-pt-310m-sae-65k` | SAE Top-K sobre ruri-v3-pt-310m | 65.536 latentes, entrada 768 | 16 | Apache 2.0 | Hugging Face |
| `tkhshtsh0917/modernbert-ja-310m-sae-65k` | SAE Top-K sobre modernbert-ja-310m | 65.536 latentes | 16 | No disponible | Hugging Face |
| `tkhshtsh0917/muscari-ja-310m-sae` | Retriever con este SAE congelado como cabecera | No disponible | No disponible | No disponible | Hugging Face |
| `tkhshtsh0917/muscari-ja-310m-vocab` | Retriever con cabecera de vocabulario | No disponible | No disponible | No disponible | Hugging Face |

En reconstrucción, el SAE de `modernbert-ja-310m` obtiene FVU 0,1526 frente a 0,2776 de este modelo en sus respectivos textos reservados, y 0,2253 frente a 0,4462 en JaGovFaqs-22k.

## Limitaciones y advertencias

- Reconstruye su encoder peor que el SAE de `modernbert-ja-310m` reconstruye el suyo, con el mismo tamaño y el mismo `k`.
- Generalización limitada fuera del dominio: en JaGovFaqs-22k, un 28,0 % de los latentes nunca se activa, frente al 2,2 % en los textos reservados del corpus.
- Solo japonés: no se ha entrenado ni evaluado en otros idiomas.
- Ventana de 1.024 tokens: los textos más largos se truncan.
- El SAE por sí solo no es un retriever: para búsqueda debe usarse con una cabecera entrenada, como `muscari-ja-310m-sae`; la model card indica explícitamente que para buscar se empiece por ese retriever.
- Dependencia de la librería `muscari` (versión `>=1.0,<2`) y de su formato de exportación versión 1.
- Los prefijos `検索クエリ: ` y `検索文書: ` deben aplicarse como en el entrenamiento; el SAE solo ve los tokens de contenido.
- Sin descargas ni likes registrados en el momento de la consulta y con fecha de creación en 2026, lo que reduce la evidencia externa de uso en producción.
- Licencia Apache 2.0 en el modelo, pero los datos de origen tienen licencias diversas (CC BY-SA 4.0, CC BY-SA 3.0, CC BY 3.0, Apache 2.0 y reutilización libre); conviene revisar las obligaciones de atribución y compartición heredadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tkhshtsh0917/ruri-v3-pt-310m-sae-65k
- Encoder base: https://huggingface.co/cl-nagoya/ruri-v3-pt-310m
- Retriever con este SAE: https://huggingface.co/tkhshtsh0917/muscari-ja-310m-sae
- Retriever con cabecera de vocabulario: https://huggingface.co/tkhshtsh0917/muscari-ja-310m-vocab
- SAE de modernbert-ja-310m: https://huggingface.co/tkhshtsh0917/modernbert-ja-310m-sae-65k
- Dataset de entrenamiento: https://huggingface.co/datasets/cl-nagoya/ruri-v3-dataset-ft
- Dataset de evaluación JQaRA: https://huggingface.co/datasets/hotchpotch/JQaRA
- Dataset JaGovFaqs-22k: https://huggingface.co/datasets/matsuxr/JaGovFaqs-22k
- Repositorio muscari: https://github.com/tkhshtsh0917/muscari
- Documentación de muscari (mediciones): https://tkhshtsh0917.github.io/muscari/measurements/dense/
