# tahamajs/bert-comp-nmf-compressor-sst2

## Resumen
`bert-comp-nmf-compressor-sst2` es un checkpoint de clasificación de sentimiento en inglés derivado de `google-bert/bert-base-uncased`, afinado sobre GLUE SST-2 y comprimido físicamente mediante el compresor `nmf_compressor` de la librería NeuralOps. El autor, `tahamajs`, publica este modelo como parte de un zoo de modelos comprimidos y "curados" con LoRA, con el rango `k=256` seleccionado como punto de Pareto entre tamaño y precisión.

El modelo reduce los 109,5 M de parámetros del BERT-base original a 67,0 M (-38,8 %, ratio de compresión 1,63x), aplicando descomposición de rango bajo no negativa (NMF) sobre las magnitudes de las capas lineales y preservando el patrón de signo del peso original. Tras la compresión, se aplica un ajuste LoRA de recuperación (`r=8`, 50 pasos) para mitigar la caída de precisión.

Es relevante porque documenta de forma reproducible el compromiso entre compresión y rendimiento en un transformer clásico, con telemetría completa para cuatro rangos (`k=256, 128, 64, 32`) y artefactos listos para inferencia. El resultado final en SST-2 es 81,19 % de exactitud, frente al 91,63 % del profesor sin comprimir.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base (12 capas, dimensión oculta 768) |
| Parámetros totales | 67.016.450 (comprimido); 109.483.778 (base original) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (BERT-base estándar: 512 tokens) |
| Tipos de cuantización | No disponible; la compresión es de rango bajo (NMF), no de cuantización |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado), `config.json`, `compression_summary.json`, assets de tokenizer (`vocab.txt`, `tokenizer.json`, `tokenizer_config.json`) |

## Arquitectura y entrenamiento
El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder de 12 capas y 768 dimensiones ocultas, afinado previamente sobre GLUE SST-2 (tarea de clasificación de sentimiento binaria). Sobre esa base, NeuralOps aplica el compresor `nmf_compressor` (`NMFCompressor`, familia `low_rank`), que descompone las magnitudes de las capas lineales en factores no negativos de rango bajo preservando el patrón de signo del peso original. El rango de compresión seleccionado es `k=256`, lo que produce una reducción física del 38,79 % de parámetros y un ratio de compresión de 1,634x.

Cuando la compresión zero-shot degrada la exactitud más de 2,0 puntos porcentuales con una reducción superior a 1,10x, NeuralOps aplica un ajuste LoRA de recuperación (`r=8`, 50 pasos, `lr=2e-4`, presupuesto de 45 s). En este checkpoint, la exactitud zero-shot de 69,61 % se recupera hasta 81,19 % tras el ajuste LoRA. La evaluación se realizó físicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre el split de validación de GLUE SST-2 (872 muestras). No se detallan en la información disponible los datos de preentrenamiento ni si hubo RLHF o DPO.

## Capacidades
- Clasificación de sentimiento binaria en inglés (0 = negativo, 1 = positivo) sobre textos de una frase o párrafo corto.
- Generación de logits y predicción de clase mediante `BertForSequenceClassification`.
- Inferencia sobre textos en inglés con el tokenizer estándar `bert-base-uncased`.
- Carga y reconstrucción del modelo comprimido mediante la API de NeuralOps (`compress_model` y `load_surgeried_model`).
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe limitada al inglés.

## Casos de uso
- Análisis de sentimiento en reseñas de producto: el modelo clasifica reseñas cortas en inglés en positivas o negativas con 81,19 % de exactitud en SST-2, adecuado para paneles de opinión con volumen moderado donde el coste de inferencia importa.
- Moderación de comentarios en foros: se usa como filtro de primera pasada para detectar tono negativo en publicaciones en inglés, aprovechando el tamaño reducido (67 M de parámetros) para desplegar en CPU o GPU de gama media.
- Clasificación de tickets de soporte: etiquetado automático de quejas frente a felicitaciones en inglés, con integración en pipelines de `transformers` y carga del checkpoint comprimido.
- Investigación en compresión de modelos: sirve como referencia reproducible para comparar el compromiso precisión/tamaño de `nmf_compressor` frente a otras técnicas de rango bajo, con telemetría para cuatro rangos.
- Evaluación de técnicas LoRA de recuperación: el checkpoint documenta el efecto del ajuste LoRA (`r=8`, 50 pasos) sobre un modelo comprimido, útil como baseline en experimentos de "healing".
- Despliegue en entornos con memoria limitada: al reducir parámetros un 38,8 %, permite servir clasificación de sentimiento en dispositivos con menos VRAM que el BERT-base original.
- Benchmarking de pipelines NeuralOps: el modelo incluye `compression_summary.json` con métricas por rango, útil para validar integraciones de la librería NeuralOps en producción.

## Benchmarks y rendimiento

| Modelo | Rango / configuración | Ratio de compresión | Parámetros | Exactitud SST-2 (validación) |
|---|---|---|---|---|
| BERT-base (profesor) | Sin comprimir | 1,00x | 109.483.778 | 91,63 % |
| Este checkpoint | `k=256` (mostrado) | 1,63x | 67.016.450 | 81,19 % (zero-shot: 69,61 %) |
| Variante NeuralOps | `k=128` | 2,39x | 45.782.786 | 75,92 % (zero-shot: 51,61 %) |
| Variante NeuralOps | `k=64` | 3,11x | 35.165.954 | 78,56 % (zero-shot: 50,92 %) |
| Variante NeuralOps | `k=32` | 3,67x | 29.857.538 | 76,95 % (zero-shot: 50,92 %) |

Los resultados proceden del `model-index` declarado por el autor (no verificado) y de la tabla de Pareto de la model card. La evaluación se realizó sobre 872 muestras de validación de GLUE SST-2 en una RTX 3090.

## Requisitos de hardware
- VRAM estimada para inferencia: el checkpoint pesa 289,9 MB en disco (0,3 GB de repo), por lo que la inferencia en fp32 requiere aproximadamente 0,3-0,5 GB de VRAM, holgadamente dentro de cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; la evaluación del autor se hizo en una NVIDIA GeForce RTX 3090 (24 GB), pero el modelo cabe en RTX 3060, RTX 4060, GTX 1650 o incluso CPU.
- Cabe en GPU consumer: sí, en todas las GPU consumer modernas e incluso en CPU.
- Opciones de despliegue: carga mediante `transformers` (`BertForSequenceClassification`) reconstruyendo la topología con `neuralops.core.compression_pipeline.compress_model`; también mediante la API `neuralops.hub.load_surgeried_model`. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el ajuste LoRA de recuperación se realizó con un presupuesto de 45 s en RTX 3090.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SST-2 (validación) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-comp-nmf-compressor-sst2` | 67,0 M (comprimido) | No disponible | 81,19 % | MIT | Hugging Face |
| `google-bert/bert-base-uncased` (profesor) | 109,5 M | 512 tokens (estándar) | 91,63 % (según el autor) | Apache 2.0 | Hugging Face |
| Variante NeuralOps `k=64` | 35,2 M | No disponible | 78,56 % | MIT | Mismo zoo NeuralOps |
| Variante NeuralOps `k=128` | 45,8 M | No disponible | 75,92 % | MIT | Mismo zoo NeuralOps |

La comparativa se limita a las variantes del mismo zoo NeuralOps y al modelo base, ya que la información proporcionada no incluye otros modelos comparables de clasificación de sentimiento.

## Limitaciones y advertencias
- La exactitud en SST-2 cae 10,44 puntos porcentuales respecto al profesor (81,19 % frente a 91,63 %), por lo que no es adecuado para tareas donde se exija precisión cercana al BERT-base original.
- El modelo solo soporta inglés; no se ha validado en otros idiomas.
- La compresión zero-shot degrada la exactitud a 69,61 %; el rendimiento de 81,19 % depende del ajuste LoRA incluido en el checkpoint.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados (`verified: false`).
- Riesgo de alucinación y sesgos: no se documentan análisis específicos de sesgo en la información disponible; al ser un modelo de clasificación binaria, puede heredar sesgos del corpus SST-2 y de BERT-base.
- La licencia MIT permite uso comercial, pero conviene revisar los términos del modelo base `google-bert/bert-base-uncased` (Apache 2.0) y del dataset GLUE SST-2.
- La carga requiere reconstruir la topología comprimida con la librería NeuralOps antes de aplicar el state dict (`strict=False`); no es un checkpoint estándar de `transformers` cargable directamente.
- No se documenta soporte para despliegue en motores de inferencia optimizados (vLLM, TGI, llama.cpp), lo que puede limitar el throughput en producción.

## Enlaces
- Hugging Face: https://huggingface.co/tahamajs/bert-comp-nmf-compressor-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/low_rank/nmf_compressor.py
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
