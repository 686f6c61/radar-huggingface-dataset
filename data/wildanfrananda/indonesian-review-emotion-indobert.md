# WildanFrananda/indonesian-review-emotion-indobert

## Resumen

El modelo `WildanFrananda/indonesian-review-emotion-indobert` es un clasificador de emociones de cinco clases (`anger`, `fear`, `happy`, `love`, `sadness`) para resenas de productos en indonesio. Lo desarrolla WildanFrananda y se construye mediante fine-tuning completo de `indobenchmark/indobert-base-p1`, un encoder BERT de 12 capas con 768 dimensiones ocultas y vocabulario WordPiece de 50.000 tokens, sobre el conjunto de datos PRDECT-ID de resenas de productos de Tokopedia. El resultado es un cabezal de clasificacion de 5 clases anadido al encoder, exportado en formato safetensors.

La particularidad tecnica del proyecto es que todo el entrenamiento y la exportacion se realizaron en R puro, usando `torch 0.17.0` y `safetensors 0.3.0` sobre una GPU NVIDIA Tesla T4 gratuita. No se publican ficheros `.rds` ni pickle, lo que evita riesgos de deserializacion como CVE-2024-27322. El repositorio ocupa 0,5 GB e incluye el modelo (`model.safetensors`, 475 MB, 201 tensores float32), `config.json`, `vocab.txt`, `manifest.json`, `eval_report.json` y ficheros de atribucion de licencias.

El modelo esta pensado para triaje de resenas negativas en comercio electronico indonesio: identificar resenas con carga de `anger`, `fear` o `sadness` para revision humana. Sobre el test held-out de PRDECT-ID (791 resenas deduplicadas) alcanza un 71,18 % de accuracy y un F1 macro de 0,6845, frente al 63,08 % y 0,5755 de una linea base TF-IDF + `glmnet`. Es relevante como ejemplo de pipeline de NLP en R puro y como clasificador ligero de emociones para un dominio y un idioma muy concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT (IndoBERT base), 12 capas, 768 dimensiones ocultas, 12 cabezas de atencion, con cabezal de clasificacion lineal de 5 clases |
| Parametros totales | No disponible de forma explicita; el backbone IndoBERT base ronda los 124 M de parametros y el cabezal anade 3.845 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 tokens WordPiece (max_len usado en entrenamiento e inferencia); las resenas mas largas se truncan |
| Tipos de cuantizacion | No disponible; los pesos publicados son float32 |
| Idiomas soportados | Indonesio (`id`) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (`model.safetensors`, 475 MB, 201 tensores float32), mas `config.json` y `vocab.txt` |

## Arquitectura y entrenamiento

El modelo es un encoder BERT estandar (IndoBERT base p1) con un cabezal de clasificacion lineal de 5 clases. La nomenclatura de los tensores en `model.safetensors` sigue la jerarquia nativa de modulos de `torch` en R (por ejemplo, `bert.embeddings.layer_norm.weight`), definida en el script `training/a4_review_emotion/indobert_torch.R` del repositorio del autor. El vocabulario WordPiece tiene 50.000 tokens con `[PAD]=0`, `[UNK]=1`, `[CLS]=2` y `[SEP]=3`.

El fine-tuning se realizo end-to-end en R puro durante 4 epocas sobre una Tesla T4, con `max_len = 128`. Los datos de partida son las 5.400 resenas crudas de PRDECT-ID, deduplicadas por texto normalizado hasta 5.274 resenas unicas y divididas de forma estratificada en 3.692 de entrenamiento, 791 de validacion y 791 de test, evitando fuga de texto duplicado entre particiones. La curva de entrenamiento muestra una perdida que baja de 1,0056 en la epoca 1 a 0,2804 en la epoca 4, con accuracy de validacion subiendo de 69,28 % a 71,43 % y F1 macro de 0,6390 a 0,6794. No se documenta uso de RLHF, DPO ni tecnicas de decodificacion especulativa; es un ajuste supervisado de clasificacion.

## Capacidades

- Clasificacion de texto en 5 emociones (`anger`, `fear`, `happy`, `love`, `sadness`) sobre resenas de productos en indonesio.
- Salida de probabilidades por clase mediante `predict_indobert_probs`, lo que permite umbrales de escalado configurables.
- Procesamiento de texto con tokenizador WordPiece propio incluido en el repositorio (`vocab.txt`).
- Inferencia en CPU o GPU desde R puro con `torch` y `safetensors`, sin dependencia de Python.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking: es un clasificador discriminativo, no un modelo generativo.
- Capacidad multilingue: solo indonesio.

## Casos de uso

- Triaje de resenas negativas en marketplaces: el modelo marca resenas con alta probabilidad de `anger`, `fear` o `sadness` para que un moderador humano las revise, aprovechando que distingue emociones que una linea base TF-IDF confunde.
- Resumen de tendencias de sentimiento por vendedor: agregando las predicciones por comercio se obtiene un perfil emocional de las resenas, util para paneles de calidad.
- Deteccion de quejas por producto fragil o falsificado: la clase `fear` captura preocupaciones del tipo "miedo a que sea falsificado" o "producto fragil", que el equipo de soporte puede priorizar.
- Filtrado previo en pipelines de atencion al cliente: las resenas clasificadas como `anger` se enrutan a colas de escalado con prioridad alta, reduciendo el tiempo de respuesta.
- Analitica de voz del cliente en indonesio: el modelo alimenta dashboards con la distribucion de emociones por categoria de producto y periodo temporal.
- Linea base de investigacion en NLP en R: sirve como referencia reproducible para comparar experimentos de clasificacion de emociones en indonesio sin salir del ecosistema R.
- Moderacion con umbral conservador: combinado con la linea base `glmnet` de 649 KB, se puede usar el modelo pesado solo en los casos dudosos y el ligero en el resto, equilibrando coste y precision.

## Benchmarks y rendimiento

Resultados sobre el test held-out de PRDECT-ID (791 resenas deduplicadas):

| Modelo | Muestras de test | Accuracy | F1 macro |
|---|---:|---:|---:|
| TF-IDF + `glmnet` multinomial (JSON) | 791 | 63,08 % | 0,5755 |
| IndoBERT en R puro (`model.safetensors`) | 791 | 71,18 % | 0,6845 |

F1 por emocion en el test held-out:

| Emocion | Mapeo de sentimiento | Soporte | F1 `glmnet` | F1 IndoBERT | Delta |
|---|---|---:|---:|---:|---:|
| `anger` | negativo | 101 | 0,4321 | 0,5946 | +0,1625 |
| `fear` | negativo | 134 | 0,3984 | 0,5536 | +0,1552 |
| `happy` | positivo | 261 | 0,7889 | 0,8460 | +0,0571 |
| `love` | positivo | 118 | 0,6337 | 0,7407 | +0,1070 |
| `sadness` | negativo | 177 | 0,6244 | 0,6875 | +0,0631 |

Curva de fine-tuning (4 epocas, Tesla T4, `max_len = 128`):

| Epoca | Perdida de entrenamiento | Accuracy de validacion | F1 macro de validacion |
|---:|---:|---:|---:|
| 1 | 1,0056 | 69,28 % | 0,6390 |
| 2 | 0,6281 | 69,53 % | 0,6566 |
| 3 | 0,4410 | 70,54 % | 0,6654 |
| 4 | 0,2804 | 71,43 % | 0,6794 |

No se han publicado resultados en benchmarks generales como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo en float32 ocupa 475 MB de pesos; con activaciones y overhead de runtime, cabe holgadamente en GPUs con 2 GB o mas. En CPU requiere aproximadamente 0,5 GB de RAM para los pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor entreno en una NVIDIA Tesla T4. Para servir en produccion con lotes grandes, A100 o H100 sobran; una RTX 4090 o una RTX 3060 son suficientes.
- Cabe en GPU de consumo: si, en cualquier GPU consumer moderna (RTX 3060, 4060, 4090, etc.) e incluso en CPU.
- Opciones de despliegue: el autor proporciona codigo de inferencia en R puro con `torch` y `safetensors`. Al ser un BERT estandar, los pesos son compatibles con el ecosistema Hugging Face Transformers, por lo que se puede servir con vLLM (solo tareas de embedding/clasificacion), Text Generation Inference (TGI) en modo clasificacion, o `transformers` en Python. No se documenta soporte nativo de llama.cpp u Ollama para clasificacion.
- Latencia y throughput: no se publican cifras concretas de latencia o throughput para este modelo. El autor senala que la inferencia en CPU es mucho mas lenta que la linea base `glmnet` (aproximadamente 1 ms), por lo que en contenedores CPU ligeros se sirve `glmnet` por defecto y el modelo safetensors se carga solo cuando hay runtime de GPU o `torch` disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy / F1 test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `WildanFrananda/indonesian-review-emotion-indobert` | ~124 M (BERT base) | 128 tokens | 71,18 % / 0,6845 | CC BY 4.0 | Hugging Face, safetensors |
| `WildanFrananda/indonesian-review-emotion-glmnet` (companero) | TF-IDF + glmnet, 649 KB | No aplica (bolsa de palabras) | 63,08 % / 0,5755 | No disponible en la informacion | Hugging Face, JSON |
| `indobenchmark/indobert-base-p1` (backbone) | ~124 M | 512 tokens tipicos | No aplica (modelo base) | MIT | Hugging Face |

No se dispone de datos de otros clasificadores de emociones en indonesio comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Confusion entre `fear`, `anger` y `sadness`: el propio autor reporta solapamiento frecuente en quejas de comercio electronico indonesio (por ejemplo, preocupacion por falsificacion junto con frustracion). El F1 de `fear` es 0,5536 y el de `anger` 0,5946, los mas bajos del conjunto.
- Alcance de dominio limitado: entrenado exclusivamente con resenas de Tokopedia de PRDECT-ID, con truncamiento a 128 tokens; textos no comerciales, resenas largas o argot regional fuera del dataset pueden degradar la precision.
- Riesgo de alucinacion: al ser un clasificador discriminativo no genera texto, pero puede asignar etiquetas erroneas con alta confianza en entradas fuera de distribucion; no debe usarse para banear u ocultar resenas automaticamente sin revision humana.
- Sesgos: no se documentan analisis de sesgo por genero, region o tipo de producto; el dataset de origen puede sobrerrepresentar ciertas categorias de Tokopedia.
- Restricciones de licencia: CC BY 4.0 permite uso comercial con atribucion; es necesario citar al autor y el dataset PRDECT-ID (Sutoyo et al., 2022, DOI 10.1016/j.dib.2022.108554). El backbone IndoBERT base p1 tiene licencia MIT.
- Caveat de produccion: la inferencia en CPU es lenta comparada con la linea base `glmnet`; el autor recomienda servir `glmnet` por defecto en contenedores CPU ligeros y reservar este modelo para entornos con GPU o `torch`.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WildanFrananda/indonesian-review-emotion-indobert
- Codigo de entrenamiento y servicio: https://github.com/WildanFrananda/kinetix-insight-service (commit `2c6382d58e282043e89dea4c884ba761e7d00056`)
- Script de definicion del modelo: https://github.com/WildanFrananda/kinetix-insight-service/blob/development/training/a4_review_emotion/indobert_torch.R
- Linea base ligera: https://huggingface.co/WildanFrananda/indonesian-review-emotion-glmnet
- Dataset PRDECT-ID: https://data.mendeley.com/datasets/574v66hf2v/1 (DOI 10.1016/j.dib.2022.108554)
- Backbone preentrenado: https://huggingface.co/indobenchmark/indobert-base-p1 (commit `c2cd0b51ddce6580eb35263b39b0a1e5fb0a39e2`)
