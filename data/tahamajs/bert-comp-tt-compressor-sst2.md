# tahamajs/bert-comp-tt-compressor-sst2

## Resumen

`bert-comp-tt-compressor-sst2` es un checkpoint comprimido de `google-bert/bert-base-uncased` afinado para clasificación de sentimiento en GLUE SST-2, publicado por el autor `tahamajs` dentro del proyecto NeuralOps. No es un modelo nuevo entrenado desde cero, sino el resultado de aplicar el motor `TTCompressor` (descomposición tensorial en formato tensor-train) sobre un BERT-Base ya afinado, seguido de un proceso de "curación" mediante LoRA para recuperar parte de la precisión perdida por la compresión física de pesos.

El checkpoint serializado corresponde al rango `k=256`, que reduce los parámetros de 109.483.778 a 63.870.722 (una reducción del 41,66 % y un ratio de compresión físico de 1,714x). La precisión declarada en la validación de SST-2 es del 75,69 % tras el healing con LoRA, frente al 91,63 % del modelo profesor original, lo que supone una brecha de casi 16 puntos.

Su relevancia es metodológica más que práctica: sirve como ejemplo reproducible de un pipeline de compresión con evaluación multi-rango (k=256, 128, 64, 32) sobre una GPU de consumo (RTX 3090), útil para investigadores que estudien técnicas de descomposición tensorial, destilación estructural o recuperación post-compresión con adaptadores de bajo rango.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (12 capas, dimensión oculta 768), con capas lineales sustituidas por TTLinearLayer/SVDLinearLayer |
| Parametros totales | 63.870.722 (comprimido, k=256); modelo base original: 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base BERT-Base admite 512 tokens, pero la model card no lo declara) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch_model.bin`), más `config.json`, `compression_summary.json` y assets de tokenizer de `bert-base-uncased` |

## Arquitectura y entrenamiento

La arquitectura parte de BERT-Base uncased (12 capas, D=768) y aplica el compresor `tt_compressor` del paquete NeuralOps. Este motor sustituye cada capa `Linear`/`Conv1D` por una `TTLinearLayer` cuando la descomposición tensor-train cumple el presupuesto de error; si no lo cumple, recurre a `SVDLinearLayer`; y si ninguna de las dos técnicas logra comprimir dentro del margen, la capa queda intacta. El checkpoint empaquetado incorpora los factores de bajo rango, posibles buffers de cuantización y los adaptadores LoRA de healing fusionados en el state dict.

El entrenamiento original es el afinamiento estándar de BERT-Base sobre GLUE SST-2 (profesor con 91,63 % de accuracy en validación). Sobre el modelo comprimido se aplica un proceso de recuperación con LoRA de rango `r=8`, 50 pasos, tasa de aprendizaje 2e-4 y un presupuesto de 45 segundos, activado únicamente cuando la compresión zero-shot degrada más de 2,0 puntos con ratio superior a 1,10x. No se especifican en la información disponible el volumen de tokens de preentrenamiento, la composición del corpus ni si hubo RLHF o DPO (no aplica a un encoder de clasificación).

## Capacidades

- Clasificación binaria de sentimiento (positivo/negativo) sobre texto en inglés, con dos etiquetas de salida.
- Inferencia sobre secuencias tokenizadas con el vocabulario `bert-base-uncased`.
- Compresión física verificable: el checkpoint ocupa 121,9 MB y reduce parámetros un 41,66 %.
- Recuperación de precisión post-compresión mediante LoRA de rango 8 (de 71,44 % a 75,69 % en k=256).
- Evaluación multi-rango reproducible (k=256, 128, 64, 32) con telemetría en `compression_summary.json`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- Capacidad multilingüe limitada al inglés; no se declaran otros idiomas.

## Casos de uso

- Investigación en compresión de modelos: usar el checkpoint y `compression_summary.json` como referencia reproducible para comparar TTCompressor frente a otras técnicas (poda, cuantización, SVD) sobre una misma tarea y dataset.
- Análisis de sensibilidad por rango: el pipeline permite reconstruir el modelo con `rank=256`, `128`, `64` o `32` y medir la curva de degradación de accuracy frente al ratio de compresión, útil para estudiar el punto de Pareto óptimo.
- Clasificación de sentimiento de baja latencia en entornos con recursos limitados: con 63,9 M de parámetros y 121,9 MB de pesos, cabe en CPU y en GPUs de consumo, adecuado para prototipos de análisis de opiniones en inglés.
- Filtrado previo en pipelines de datos: clasificar grandes volúmenes de reseñas o comentarios en inglés para descartar o priorizar muestras antes de pasarlas a un modelo mayor.
- Docencia y experimentación con descomposición tensorial: el código de reconstrucción de la model card permite reproducir el flujo completo (comprimir, evaluar zero-shot, aplicar LoRA, medir paridad) en una sola GPU.
- Benchmarking de infraestructura de compresión: servir como caso de prueba para validar el motor `tt_compressor` de NeuralOps en integraciones propias o compararlo con alternativas como `torch.ao` o `optimum`.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index y en la model card (no verificados de forma independiente):

| Rank (k) | Ratio fisico | Parametros comprimidos (reduccion) | Accuracy zero-shot | Accuracy tras LoRA | Paridad vs profesor (91,63 %) |
|:---:|:---:|---:|---:|---:|---:|
| 256 | 1,71x | 63.870.722 (-41,7 %) | 71,44 % | 75,69 % | -15,94 % |
| 128 | 2,48x | 44.209.922 (-59,6 %) | 67,89 % | 72,59 % | -19,04 % |
| 64 | 3,19x | 34.379.522 (-68,6 %) | 50,92 % | 50,92 % | -40,71 % |
| 32 | 3,72x | 29.464.322 (-73,1 %) | 49,08 % | 50,92 % | -40,71 % |

Evaluación realizada sobre el split de validación de GLUE SST-2 (872 muestras) en una NVIDIA GeForce RTX 3090. El checkpoint empaquetado en el repositorio es el de `k=256`.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (63,9 M de parámetros, ~255 MB de pesos) y en torno a 500 MB contando activaciones y tokenizer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor validó en RTX 3090 (24 GB), pero el modelo es sobradamente pequeño para GPUs de gama baja.
- Cabe en GPU de consumo: sí, en cualquier RTX (2060 o superior), GTX 16xx, e incluso en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: requiere el paquete `neuralops` para reconstruir la topología comprimida y cargar el state dict con `strict=False`; posteriormente puede servirse con PyTorch nativo, TorchServe o exportarse a ONNX. No se declara compatibilidad directa con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (val) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| `bert-comp-tt-compressor-sst2` (k=256) | 63,9 M | no disponible | 75,69 % | MIT | Hugging Face |
| `google-bert/bert-base-uncased` (profesor) | 109,5 M | 512 | 91,63 % (declarado) | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66,9 M | 512 | no disponible en esta busqueda | Apache 2.0 | Hugging Face |
| `textattack/bert-base-uncased-SST-2` | 109,5 M | 512 | no disponible en esta busqueda | Apache 2.0 | Hugging Face |

La comparación directa con DistilBERT es la más pertinente por tamaño (66,9 M frente a 63,9 M), pero no se dispone de su accuracy exacta en la información proporcionada; conviene medirla en el mismo split antes de extraer conclusiones.

## Limitaciones y advertencias

- Brecha de precisión considerable: 75,69 % frente al 91,63 % del profesor, una pérdida de 15,94 puntos que lo aleja de un uso en producción sensible a la calidad.
- A partir de `k=64` el modelo colapsa a ~50,9 %, prácticamente el azar en una tarea binaria; los rangos bajos no son utilizables.
- El healing con LoRA solo se aplicó con 50 pasos y 45 segundos de presupuesto; no se exploraron configuraciones más agresivas.
- Resultados declarados por el autor y marcados como no verificados (`verified: false`) en el model-index.
- Entrenado y evaluado únicamente en inglés y en SST-2; no hay evidencia de generalización a otros dominios o idiomas.
- Riesgo de alucinación no aplica en sentido estricto (es un clasificador), pero sí de clasificaciones erróneas en textos ambiguos, irónicos o de dominio distinto al de reseñas de cine.
- Requiere el paquete `neuralops` y reconstruir la topología antes de cargar el state dict; no es un checkpoint estándar de `transformers` cargable con `from_pretrained` directo.
- Licencia MIT permite uso comercial, pero el modelo base BERT-Base es Apache 2.0; conviene revisar ambas.
- Tamaño del repositorio pequeño (0,1 GB) y solo 77 descargas: ecosistema de validación muy limitado.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-comp-tt-compressor-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/tensor_decomp/tt_compressor.py
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
