# tahamajs/bert-comp-slicegpt-pca-sst2

## Resumen

`bert-comp-slicegpt-pca-sst2` es un checkpoint de `google-bert/bert-base-uncased` (109,48 M de parámetros, 12 capas, dimensión oculta 768) afinado en GLUE SST-2 y posteriormente comprimido mediante el compresor `slicegpt_pca` (`SliceGPTPCACompressor`) de la librería NeuralOps, desarrollada por tahamajs. Se trata de un modelo de clasificación de sentimiento binario en inglés (0 = negativo, 1 = positivo) que ilustra una técnica de compresión física: proyección PCA consciente de activaciones y recorte de dimensiones en capas `Linear` y `Conv1D`, sustituyendo cada peso denso recortado por una factorización de bajo rango `SVDLinear` real.

El checkpoint empaquetado corresponde al rango `k=128`, con 34.956.916 parámetros tras la compresión (reducción del 68,07 %, ratio físico de 3,132x) y un tamaño de repositorio de 0,1 GB. Sobre el modelo comprimido se aplicó un proceso de "LoRA healing" (adaptadores de rango 8, 50 pasos, `lr=2e-4`) para recuperar parte de la precisión perdida: la exactitud en la partición de validación de GLUE SST-2 pasa del 51,38 % en modo zero-shot al 73,39 % tras el healing, frente al 91,63 % del modelo profesor sin comprimir.

Su relevancia radica en que documenta de forma reproducible el compromiso entre compresión y rendimiento en un transformer pequeño y ampliamente conocido, con telemetría multi-rango (`k=256, 128, 64, 32`) y artefactos de configuración que permiten reconstruir la topología comprimida. Es, por tanto, más un caso de estudio de compresión de modelos que un clasificador de sentimiento listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder, 12 capas, dimensión oculta 768), comprimido con `slicegpt_pca` y factorización `SVDLinear` de bajo rango |
| Parametros totales | 109.483.778 en el modelo base; 34.956.916 en el checkpoint comprimido (k=128) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base BERT-base-uncased soporta hasta 512 tokens, pero la model card no lo declara explícitamente) |
| Tipos de cuantizacion | No disponible (la compresión es por recorte de dimensiones y factorización de bajo rango, no cuantización numérica declarada) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict de PyTorch serializado) |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder de 12 capas con 109.483.778 parámetros y dimensión oculta 768, afinado para clasificación de secuencias con 2 etiquetas sobre GLUE SST-2. Sobre ese modelo se aplica el compresor `SliceGPTPCACompressor` (clave de registro `slicegpt_pca`, familia `quantization`), que realiza una proyección de coordenadas principales consciente de las activaciones y recorta dimensiones en las capas `Linear` y `Conv1D`. Cada peso denso recortado se reemplaza por una factorización `SVDLinear` de bajo rango, de modo que el número de parámetros cae realmente de `d_out*d_in` a `(d_out+d_in)*keep`.

El checkpoint publicado corresponde al rango `k=128`, con 34.956.916 parámetros y un ratio de compresión físico de 3,132x. Cuando la compresión zero-shot degrada la exactitud más de 2,0 puntos porcentuales con una reducción superior a 1,10x, NeuralOps aplica un "LoRA healing" dirigido: adaptadores de rango `r=8`, 50 pasos de entrenamiento con `lr=2e-4` y un presupuesto de 45 segundos. La evaluación multi-rango se realizó físicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre la partición de validación de GLUE SST-2 (872 muestras). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Clasificación de sentimiento binaria en inglés (etiquetas 0 = negativo, 1 = positivo) sobre texto de una sola secuencia.
- Generación de logits de clasificación mediante `BertForSequenceClassification` con `num_labels=2`.
- Tokenización estándar de `bert-base-uncased` (vocabulario `vocab.txt`, `tokenizer.json`, `tokenizer_config.json`).
- Reconstrucción de la topología comprimida mediante la API de NeuralOps (`compress_model` con `slicegpt_pca` y `rank=128`) y carga del state dict con `strict=False`.
- Carga directa desde el Hub de NeuralOps mediante `load_surgeried_model`.
- No dispone de tool calling, function calling, modo de razonamiento, capacidades de agente, visión ni audio.
- Capacidad multilingüe: no; únicamente inglés.

## Casos de uso

- Análisis de sentimiento en reseñas de producto en inglés: el modelo clasifica cada reseña en positiva o negativa con un coste de inferencia reducido gracias a sus 34,96 M de parámetros, adecuado para procesar lotes grandes en CPU o GPU de gama media.
- Filtrado previo de comentarios en foros o redes sociales: se usa como primera etapa de un pipeline para descartar o priorizar mensajes según polaridad antes de aplicar modelos más costosos.
- Monitorización de opinión pública en inglés: clasificación por lotes de titulares o tuits para construir series temporales de sentimiento, aprovechando el tamaño reducido del checkpoint.
- Benchmark de técnicas de compresión: el checkpoint sirve como referencia reproducible para comparar `slicegpt_pca` frente a otras técnicas de recorte o cuantización sobre BERT-base en SST-2.
- Docencia e investigación en eficiencia de modelos: permite ilustrar el compromiso entre ratio de compresión y exactitud con la tabla multi-rango (`k=256, 128, 64, 32`) y el efecto del LoRA healing.
- Prototipado de clasificadores de texto con presupuesto de memoria limitado: el checkpoint de 0,1 GB cabe en entornos con poca VRAM o en contenedores pequeños, útil para validar pipelines antes de escalar a modelos mayores.
- Evaluación de robustez de la factorización de bajo rango: investigadores pueden inspeccionar `compression_summary.json` y los factores SVD para estudiar qué capas pierden más precisión al recortar dimensiones.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados):

| Metrica | Valor |
|---|---|
| GLUE SST-2 Validation Accuracy (checkpoint k=128, con LoRA healing) | 73,39 % |
| GLUE SST-2 Validation Accuracy (zero-shot, sin healing) | 51,38 % |
| Exactitud del modelo profesor (`bert-base-uncased` afinado) | 91,63 % |
| Diferencia frente al profesor (parity delta) | -18,24 puntos porcentuales |

Evaluación multi-rango declarada por el autor (RTX 3090, 872 muestras de validación de SST-2):

| Rank (k) | Ratio fisico | Parametros comprimidos (reduccion) | Exactitud zero-shot | Exactitud con healing | Diferencia vs profesor (91,63 %) |
|:---:|:---:|---:|---:|---:|---:|
| 256 | 3,13x | 34.956.916 (-68,1 %) | 51,38 % | 73,39 % (LoRA) | -18,24 |
| 128 (checkpoint publicado) | 3,13x | 34.956.916 (-68,1 %) | 51,38 % | 73,39 % (LoRA) | -18,24 |
| 64 | No disponible | No disponible | FAIL_CRASH | No disponible | No disponible |
| 32 | 3,70x | 29.603.984 (-73,0 %) | 50,80 % | 60,21 % (LoRA) | -31,42 |

No se han publicado en la información disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 0,1 GB en disco (34,96 M de parámetros en `pytorch_model.bin`); en FP32 ocupa aproximadamente 140 MB de pesos, por lo que la inferencia cabe holgadamente en cualquier GPU con 1-2 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es sobrada; también es viable en CPU para lotes pequeños. El autor realizó la evaluación en una NVIDIA GeForce RTX 3090 (24 GB), pero el modelo no requiere esa capacidad.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer actual e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: la carga requiere reconstruir la topología comprimida con NeuralOps (`compress_model` con `slicegpt_pca` y `rank=128`) antes de aplicar el state dict; no se documenta compatibilidad directa con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles. El autor indica un presupuesto de 45 segundos para el LoRA healing (50 pasos), no métricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (validacion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-comp-slicegpt-pca-sst2` (k=128) | 34,96 M (comprimido) | No disponible | 73,39 % | MIT | Hugging Face (64 descargas) |
| `google-bert/bert-base-uncased` afinado en SST-2 (profesor) | 109,48 M | Hasta 512 tokens (modelo base) | 91,63 % (segun el autor) | Apache 2.0 (modelo base) | Hugging Face |
| `bert-base-uncased` sin afinar | 109,48 M | Hasta 512 tokens (modelo base) | No disponible en esta ficha | Apache 2.0 | Hugging Face |

No se dispone en la información proporcionada de comparativas con otros modelos comprimidos de la misma categoría (por ejemplo, variantes con `slicegpt` estándar o cuantización de BERT), por lo que esa comparación queda como no disponible.

## Limitaciones y advertencias

- Pérdida de exactitud significativa: 73,39 % frente al 91,63 % del profesor, una caída de 18,24 puntos porcentuales; no es adecuado para producción sin validación adicional.
- El rango `k=64` falló con `FAIL_CRASH` durante la evaluación del autor, lo que indica inestabilidad del pipeline de compresión en rangos bajos.
- El modo zero-shot rinde al nivel del azar (51,38 %), por lo que el checkpoint depende del LoRA healing aplicado.
- Sesgos conocidos: no se documentan sesgos específicos, pero al derivar de `bert-base-uncased` y entrenarse solo en SST-2 (reseñas de películas), su dominio es limitado y puede generalizar mal a otros géneros textuales.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí hay riesgo de clasificaciones erróneas en textos fuera de dominio o con ironía y sarcasmo.
- Limitaciones de contexto e idioma: solo inglés; la longitud máxima de contexto no se declara en la model card (el modelo base admite hasta 512 tokens).
- Restricciones de licencia: MIT para el checkpoint; el modelo base `bert-base-uncased` se distribuye bajo Apache 2.0, por lo que conviene revisar ambas condiciones para uso comercial.
- Caveat de producción: la carga no es directa con `from_pretrained` estándar; requiere reconstruir la topología comprimida con NeuralOps y cargar el state dict con `strict=False`, lo que añade una dependencia de la librería `neuralops`.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados (`verified: false`) en el model-index.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-comp-slicegpt-pca-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación del compresor `slicegpt_pca`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/quantization/slicegpt_pca.py
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
