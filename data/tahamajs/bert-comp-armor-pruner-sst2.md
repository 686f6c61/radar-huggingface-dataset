# tahamajs/bert-comp-armor-pruner-sst2

## Resumen

`bert-comp-armor-pruner-sst2` es un checkpoint de BERT-base comprimido físicamente y publicado por tahamajs dentro del proyecto NeuralOps Compressed & LoRA-Healed Model Zoo. Parte de `google-bert/bert-base-uncased` (12 capas, dimensión oculta 768, 109.483.778 parámetros) afinado previamente sobre GLUE SST-2 y le aplica el compresor `ARMORPruner` (familia de pruning) del repositorio NeuralOps. El resultado es un modelo de clasificación de sentimiento binario con 151.951.106 parámetros tras la reconstrucción de la topología comprimida y un ratio de compresión físico de 0,72x (38,8 % de reducción). La relevancia del artefacto es metodológica: demuestra que una técnica de poda estructurada con rango seleccionado por Pareto puede mantener la precisión de un teacher (91,63 %) con una pérdida de solo 0,23 puntos.

El modelo se distribuye como un state dict de PyTorch que requiere reconstruir la topología comprimida con la librería `neuralops` antes de cargar los pesos. No es un checkpoint estándar de `transformers` cargable directamente con `from_pretrained`, lo que condiciona su despliegue. Está pensado como caso de estudio reproducible de compresión de modelos, no como un clasificador de sentimiento listo para producción sin trabajo adicional de integración.

La ficha se basa exclusivamente en la model card y los metadatos públicos del repositorio; los resultados de benchmarks son los declarados por el autor y no han sido verificados de forma independiente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base (12 capas, D=768), con topología comprimida por ARMORPruner |
| Parámetros totales | 151.951.106 (tras compresión y reconstrucción; base original 109.483.778) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base BERT admite 512 tokens; la model card no lo especifica) |
| Tipos de cuantización | no disponible (solo se publica `pytorch_model.bin` en fp32) |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | PyTorch state dict (`pytorch_model.bin`), requiere `neuralops` para reconstruir la topología |

## Arquitectura y entrenamiento

La arquitectura subyacente es BERT-base uncased: un transformer encoder de 12 capas con dimensión oculta 768, entrenado originalmente con objetivos de masked language modeling y next sentence prediction y posteriormente afinado sobre GLUE SST-2 (clasificación de sentimiento binaria). Sobre ese checkpoint, NeuralOps aplica `ARMORPruner`, un compresor de poda del registro `COMPRESSOR_REGISTRY` que reduce la dimensionalidad de las matrices de proyección según un rango `k` seleccionado por un análisis de Pareto multi-rango. El checkpoint publicado corresponde a `k=256`, el punto de la curva que maximiza la reducción de parámetros manteniendo la precisión más cercana al teacher.

El proceso de evaluación se realizó físicamente sobre una NVIDIA GeForce RTX 3090 (24 GB) con el split de validación de GLUE SST-2 (872 muestras). La política de curado aplica LoRA de recuperación (r=8, 50 pasos, lr=2e-4, presupuesto de 45 s) solo cuando la compresión zero-shot degrada la precisión más de 2,0 puntos con una reducción superior a 1,10x. En el rango `k=256` no fue necesario aplicar LoRA (`LoRA Recovery Applied: False`), lo que indica que la poda por sí sola preserva el rendimiento. No se documentan en la model card el número de tokens de entrenamiento, la composición del dataset de afinado ni detalles sobre RLHF/DPO (no aplicables a una tarea de clasificación).

## Capacidades

- Clasificación de sentimiento binaria (positivo/negativo) en inglés, específicamente sobre la distribución de GLUE SST-2.
- Inferencia de logits de dos clases mediante `BertForSequenceClassification` una vez reconstruida la topología comprimida.
- Compatible con el tokenizador estándar de `bert-base-uncased` (vocabulario WordPiece, minúsculas).
- Carga unificada mediante la API `load_surgeried_model` de `neuralops.hub`.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un clasificador, no un modelo generativo.
- No dispone de modo thinking, visión, audio ni capacidades multimodales.
- Capacidad multilingüe limitada al inglés; no se ha evaluado en otros idiomas.

## Casos de uso

- Análisis de sentimiento en reseñas de producto: el modelo clasifica textos cortos en positivo/negativo con una precisión declarada del 91,40 % en SST-2, adecuado para pipelines de moderación o agregación de opiniones en inglés.
- Monitorización de reputación en redes sociales: al ser un BERT-base comprimido con 151,9 M de parámetros, puede desplegarse en una GPU consumer para clasificar flujos de comentarios en tiempo casi real.
- Investigación en compresión de modelos: sirve como referencia reproducible para comparar técnicas de poda estructurada (ARMORPruner frente a otras del zoo NeuralOps) sobre una tarea estándar como SST-2.
- Docencia y experimentación: el repositorio incluye telemetría multi-rango (`compression_summary.json`) y scripts de carga, lo que facilita estudiar el compromiso precisión/compresión en un entorno controlado.
- Filtrado de datos para entrenamiento: puede usarse para etiquetar grandes volúmenes de texto en inglés con sentimiento positivo/negativo antes de incorporarlos a datasets de ajuste fino.
- Baseline en pipelines de clasificación ligera: para entornos con presupuesto de VRAM reducido donde un BERT-base completo no cabe junto a otros modelos, la versión comprimida a 0,72x libera memoria a costa de 0,23 puntos de precisión.
- Evaluación de técnicas de recuperación LoRA: el zoo documenta el efecto del curado LoRA en rangos más agresivos (k=128, 64, 32), útil para calibrar cuándo merece la pena aplicar recuperación frente a aceptar la pérdida.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente) sobre GLUE SST-2, split de validación (872 muestras), evaluados en RTX 3090.

| Rank (k) | Ratio físico | Parámetros comprimidos (reducción) | Precisión zero-shot | Precisión con LoRA | Paridad vs teacher (91,63 %) |
|---|---|---|---|---|---|
| 256 (publicado) | 0,72x | 151.951.106 (−38,8 %) | 91,40 % | 91,40 % | −0,23 % |
| 128 | 0,84x | 130.717.442 (−19,4 %) | 90,83 % | 90,83 % | −0,80 % |
| 64 | 0,91x | 120.100.610 (−9,7 %) | 89,79 % | 89,79 % | −1,84 % |
| 32 | 0,95x | 114.792.194 (−4,8 %) | 88,42 % | 88,42 % | −3,21 % |

El teacher (`bert-base-uncased` afinado en SST-2) alcanza 91,63 % de precisión. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K) en la información disponible, lo cual es esperable al tratarse de un clasificador de sentimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 289,9 MB en fp32 (0,3 GB de repositorio), por lo que la inferencia cabe holgadamente en cualquier GPU con 2 GB o más de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es suficiente; el autor evaluó en RTX 3090 (24 GB) por comodidad, no por necesidad.
- Cabe en GPU consumer: sí, en todas las GPU con al menos 2 GB de VRAM; también en CPU para lotes pequeños.
- Opciones de despliegue: la carga requiere la librería `neuralops` para reconstruir la topología comprimida antes de cargar el state dict; no es compatible directamente con vLLM, TGI, llama.cpp ni Ollama sin exportar previamente el modelo a un formato estándar. La API `load_surgeried_model` de `neuralops.hub` simplifica la carga.
- Latencia y throughput: no disponibles en la información proporcionada; al ser un BERT-base comprimido, se espera una latencia inferior a la del modelo completo, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `bert-comp-armor-pruner-sst2` (k=256) | 151,9 M (comprimido) | no disponible | 91,40 % (declarado) | MIT | Hugging Face, requiere `neuralops` |
| `google-bert/bert-base-uncased` (teacher afinado) | 109,5 M | 512 tokens | 91,63 % (declarado) | Apache 2.0 | Hugging Face, `transformers` estándar |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 tokens | ~91 % (referencia pública) | Apache 2.0 | Hugging Face, `transformers` estándar |
| `roberta-base` afinado en SST-2 | 125 M | 512 tokens | ~94-95 % (referencia pública) | MIT | Hugging Face, `transformers` estándar |

La comparativa muestra que el valor del checkpoint no está en superar a alternativas estándar en precisión, sino en documentar el proceso de compresión con telemetría multi-rango. DistilBERT ofrece una reducción de parámetros mayor con precisión comparable y carga estándar en `transformers`, lo que lo hace preferible para producción convencional.

## Limitaciones y advertencias

- Resultados declarados por el autor y no verificados de forma independiente (`verified: false` en el model-index); la precisión real puede diferir.
- El checkpoint no es un modelo estándar de `transformers`: requiere reconstruir la topología con `neuralops` y cargar el state dict con `strict=False`, lo que añade complejidad de integración y riesgo de errores silenciosos.
- Entrenado y evaluado exclusivamente en inglés y en la distribución de GLUE SST-2; el rendimiento en dominios distintos (reseñas técnicas, jerga, sarcasmo) no está documentado.
- Riesgo de sesgos heredados de `bert-base-uncased` y del corpus SST-2, que proviene de reseñas de cine y puede no representar otros dominios.
- Al ser un clasificador binario, puede producir falsos positivos/negativos en textos ambiguos o irónicos; no genera explicaciones.
- Licencia MIT permite uso comercial, pero el modelo base `bert-base-uncased` está bajo Apache 2.0 y conviene revisar la compatibilidad en despliegues comerciales.
- No se documentan cuantizaciones ni formatos GGUF/ONNX; el despliegue en CPU o en runtimes ligeros requiere exportación manual.
- El tamaño del repositorio (0,3 GB) y el número de descargas (85) indican un artefacto de investigación con poca validación comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tahamajs/bert-comp-armor-pruner-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación de ARMORPruner: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/pruning/armor_pruner.py
- Licencia del proyecto: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE: https://huggingface.co/datasets/nyu-mll/glue
