# tahamajs/bert-comp-sdrm-compressor-sst2

## Resumen

`bert-comp-sdrm-compressor-sst2` es un checkpoint de `google-bert/bert-base-uncased` afinado para clasificación de sentimiento en GLUE SST-2 y posteriormente comprimido mediante el motor `sdrm_compressor` (familia `low_rank`) de la librería NeuralOps. El autor es `tahamajs` y el modelo forma parte de un zoo de compresión denominado NeuralOps Compressor Zoo, orientado a experimentar con reducción física de parámetros y recuperación mediante LoRA.

El checkpoint empaquetado corresponde al rango de compresión `k=32`, que reduce los parámetros de 109.483.778 a 94.587.098 (-13,61 %, ratio físico de compresión 1,157x). Sobre ese modelo comprimido se aplicó un proceso de "LoRA healing" con r=8 y 50 pasos de entrenamiento, según la model card.

El dato de rendimiento más relevante es problemático: el modelo declara una accuracy de 50,92 % en la validación de GLUE SST-2, frente al 91,63 % del modelo profesor sin comprimir y al 85,09 % obtenido en modo zero-shot antes del healing. Es decir, la recuperación LoRA empeoró sustancialmente el resultado respecto al modelo comprimido sin curar, lo que sugiere que el checkpoint publicado no es apto para uso en producción sin revisión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder bidireccional), 12 capas, dimensión oculta D=768 |
| Parametros totales | 94.587.098 (modelo comprimido); 109.483.778 en el modelo base original |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base BERT-base-uncased admite hasta 512 tokens) |
| Tipos de cuantizacion | No disponible; el checkpoint se distribuye en `pytorch_model.bin` (float32/float16 no especificado) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch_model.bin`), con reconstrucción obligatoria mediante `neuralops` antes de cargar el state dict |
| Pipeline | text-classification |
| Tarea / dataset | Clasificación de sentimiento binaria, GLUE SST-2 (split de validación, 872 muestras) |
| Rango de compresión | k=32 (ratio físico 1,157x, reducción del 13,61 %) |
| LoRA healing | Sí, r=8, 50 pasos, lr=2e-4, presupuesto de 45 s |
| Tamaño del repositorio | 0,2 GB |
| Librería | neuralops |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder con 12 capas y dimensión oculta 768, afinado previamente para clasificación binaria de sentimiento en GLUE SST-2 (etiquetas 0=negativo, 1=positivo). Sobre ese modelo se aplica el compresor `sdrm_compressor` de NeuralOps, de la familia `low_rank`, que factoriza matrices de pesos en factores de bajo rango. El checkpoint publicado corresponde al rango k=32, seleccionado como "Pareto" tras evaluar los rangos k=256, 128, 64 y 32; según la model card, los rangos 256, 128 y 64 fallaron con `FAIL_CRASH` durante la evaluación.

El proceso de entrenamiento posterior incluye un "LoRA healing" con r=8 y 50 pasos (lr=2e-4, 45 s de presupuesto) que, según la tabla de la model card, se activa cuando la compresión zero-shot degrada la accuracy más de 2,0 puntos con una reducción superior a 1,10x. En este caso, el healing redujo la accuracy de 85,09 % (zero-shot) a 50,92 %, un comportamiento anómalo que conviene tener en cuenta. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO (en un modelo de clasificación BERT no es habitual).

## Capacidades

- Clasificación binaria de sentimiento en inglés sobre textos cortos (tarea SST-2: 0=negativo, 1=positivo).
- Inferencia estándar de BERT-base con tokenizador `bert-base-uncased` (vocabulario WordPiece en minúsculas).
- Carga mediante la API de NeuralOps (`load_surgeried_model`) o reconstrucción manual con `compress_model` y `BertForSequenceClassification`.
- No soporta tool calling, function calling ni modo agente.
- No soporta razonamiento multi-paso, visión, audio ni generación de texto libre.
- Capacidades multilingües: no disponibles; solo inglés.
- No dispone de modo "thinking" ni etiquetas think.

## Casos de uso

- Clasificación de reseñas de producto en inglés: el modelo puede etiquetar reseñas como positivas o negativas en pipelines batch, siempre que se acepte la accuracy declarada de 50,92 % (cercana al azar en un problema binario) o se reentrene el checkpoint.
- Experimentación con compresión de modelos: sirve como caso de estudio reproducible del compresor `sdrm_compressor` de NeuralOps y del protocolo de LoRA healing, comparando el rendimiento antes y después de la curación.
- Benchmark de infraestructura de compresión: útil para validar la reconstrucción del grafo comprimido (`compress_model` + `load_state_dict(strict=False)`) en entornos de investigación.
- Filtrado preliminar de opiniones en foros o redes sociales en inglés, solo como señal débil y con revisión humana posterior.
- Docencia e investigación sobre reducción de parámetros en transformers encoder: el repositorio incluye `compression_summary.json` con telemetría de los rangos evaluados.
- Integración en pipelines de evaluación de NeuralOps: el modelo se carga con `load_surgeried_model` en una línea, lo que facilita pruebas de humo del ecosistema.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados, `verified: false`):

| Metrica | Valor |
|---|---|
| GLUE SST-2 validation accuracy (checkpoint publicado, tras LoRA healing) | 50,92 % |
| GLUE SST-2 validation accuracy (zero-shot tras compresión k=32, antes de healing) | 85,09 % |
| GLUE SST-2 validation accuracy (profesor `bert-base-uncased` afinado, baseline) | 91,63 % |
| Parity delta frente al profesor | -40,71 % |

Evaluación multi-rango declarada por el autor (RTX 3090, 24 GB, 872 muestras de validación):

| Rango (k) | Ratio físico | Parámetros comprimidos | Zero-shot Acc | Healed Acc |
|:---:|:---:|---:|---:|---:|
| 256 | — | — | FAIL_CRASH | — |
| 128 | — | — | FAIL_CRASH | — |
| 64 | — | — | FAIL_CRASH | — |
| 32 | 1,16x | 94.587.098 (-13,6 %) | 85,09 % | 50,92 % |

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 0,4 GB para los pesos del modelo comprimido (94,6 M de parámetros) más overhead de activaciones; en float16 rondaría 0,2 GB.
- Cabe holgadamente en cualquier GPU de consumo: RTX 3060, RTX 4090, RTX 3090 (el autor usó una RTX 3090 de 24 GB para la evaluación). También puede ejecutarse en CPU.
- GPU recomendadas para producción: cualquier GPU con al menos 1 GB de VRAM; no requiere A100 ni H100.
- Opciones de despliegue: la carga requiere la librería `neuralops` para reconstruir la topología comprimida antes de cargar el state dict. No se indica compatibilidad directa con vLLM, llama.cpp, Ollama o TGI; al ser un BERT de clasificación, el despliegue habitual sería mediante `transformers` + FastAPI o TorchServe tras la reconstrucción.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SST-2 Acc | Licencia | Notas |
|---|---|---|---|---|---|
| `tahamajs/bert-comp-sdrm-compressor-sst2` | 94,6 M (comprimido) | No disponible (base: 512) | 50,92 % (declarado) | MIT | Checkpoint comprimido con LoRA healing; requiere `neuralops` |
| `google-bert/bert-base-uncased` (profesor afinado SST-2) | 109,5 M | 512 | 91,63 % (baseline del autor) | Apache 2.0 | Modelo de referencia sin compresión |
| `distilbert-base-uncased-finetuned-sst-2-english` | ~66 M | 512 | ~91 % (referencia habitual) | Apache 2.0 | Alternativa destilada, sin dependencia de `neuralops` |
| `roberta-base` afinado SST-2 | ~125 M | 512 | ~94-95 % (referencia habitual) | MIT | Arquitectura RoBERTa, mayor tamaño |

No se dispone de datos comparativos adicionales en la información proporcionada.

## Limitaciones y advertencias

- La accuracy declarada de 50,92 % en SST-2 es prácticamente equivalente a una predicción aleatoria en un problema binario; el checkpoint publicado parece degradado tras el LoRA healing y no debería usarse en producción sin validación propia.
- El autor declara que los rangos k=256, 128 y 64 fallaron con `FAIL_CRASH`, lo que indica inestabilidad del proceso de compresión en esta configuración.
- La carga del modelo no es directa con `transformers`: exige reconstruir la topología con `compress_model` de `neuralops` antes de aplicar `load_state_dict(strict=False)`, lo que puede ocultar discrepancias de pesos.
- Solo soporta inglés; no hay capacidades multilingües.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de clasificaciones erróneas por el bajo rendimiento declarado.
- Licencia MIT, permisiva para uso comercial, aunque la librería `neuralops` y sus dependencias deben revisarse por separado.
- La información de benchmarks está marcada como no verificada (`verified: false`) por el propio autor.
- No se especifican sesgos conocidos ni detalles del dataset de entrenamiento más allá de GLUE SST-2.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/tahamajs/bert-comp-sdrm-compressor-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Librería NeuralOps (GitHub): https://github.com/tahamajs/NeuralOps
- Implementación del compresor `sdrm_compressor`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/low_rank/sdrm_compressor.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
