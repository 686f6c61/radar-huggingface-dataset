# tahamajs/bert-comp-gfws-sst2

## Resumen

`tahamajs/bert-comp-gfws-sst2` es un checkpoint de clasificación de sentimiento en inglés derivado de `google-bert/bert-base-uncased`, afinado sobre GLUE SST-2 y posteriormente comprimido con el compresor `gfws` (`GFWSCompressor`, basado en SVD ponderado por Fisher/covarianza) de la librería NeuralOps. El checkpoint publicado corresponde al rango Pareto `k=256`, que reduce el modelo de 109.483.778 a 67.016.450 parámetros (-38,79 %, ratio de compresión físico 1,634x) y aplica posteriormente un ajuste LoRA de recuperación (`r=8`, 50 pasos, `lr=2e-4`, presupuesto de 45 s).

El interés de este modelo no es la precisión absoluta, sino la metodología: es un ejemplo reproducible de compresión física de un transformer con evaluación multi-rango (k=256, 128, 64 y 32) y un protocolo de "curación" LoRA cuando la compresión en frío degrada la precisión más de 2 puntos con una reducción superior a 1,10x. La precisión final en la validación de SST-2 es del 77,64 % frente al 91,63 % del profesor original, una pérdida de paridad de -13,99 puntos.

Se trata de un modelo de 0,1 GB de repositorio, con licencia MIT, pipeline `text-classification`, idioma inglés y librería `neuralops`, pensado para experimentación en compresión de modelos y para cargas de inferencia de bajo coste donde la precisión del profesor no es imprescindible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder bidireccional, 12 capas, dimensión oculta D=768) |
| Parametros totales | 67.016.450 tras compresión (modelo base original: 109.483.778) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base BERT-base-uncased admite hasta 512 tokens) |
| Tipos de cuantizacion | No disponible; el checkpoint se distribuye en `pytorch_model.bin` (float32/float16 no especificado) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch_model.bin`), con `config.json`, `compression_summary.json` y assets de tokenizador de `bert-base-uncased` |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder de 12 capas y D=768, afinado para clasificación binaria de sentimiento sobre GLUE SST-2. Sobre ese checkpoint se aplica el compresor `gfws` (registrado como `gfws` y `gfws_d` en `COMPRESSOR_REGISTRY`), una variante de SVD ponderado por Fisher/covarianza que reduce físicamente las matrices de peso a rango `k=256`. El resultado es un modelo de 67.016.450 parámetros con un ratio de compresión de 1,634x.

El procedimiento de evaluación y recuperación es explícito en la model card: se evalúan cuatro rangos (k=256, 128, 64 y 32) sobre el split de validación de GLUE SST-2 (872 muestras) en una NVIDIA GeForce RTX 3090 de 24 GB. Cuando la compresión en frío (zero-shot) degrada la precisión más de 2,0 puntos con una reducción superior a 1,10x, se aplica un ajuste LoRA de recuperación con `r=8`, 50 pasos, `lr=2e-4` y un presupuesto de 45 segundos. No se detalla en la información disponible el número de tokens de entrenamiento del afinado original de SST-2, ni si hubo RLHF o DPO (no aplica en un clasificador).

## Capacidades

- Clasificación binaria de sentimiento en inglés (0 = negativo, 1 = positivo) sobre textos cortos, con la cabeza `BertForSequenceClassification` de 2 etiquetas.
- Inferencia de secuencia única por pasada, propia de BERT-base (encoder bidireccional, sin generación autoregresiva).
- No dispone de tool calling, function calling ni soporte de agentes.
- No dispone de modo de razonamiento explícito ni capacidades de visión o audio.
- Capacidad multilingüe limitada al inglés, ya que el vocabulario y el afinado provienen de `bert-base-uncased` y SST-2.
- Integración con la API universal de NeuralOps (`load_surgeried_model`) para carga en una línea desde Hugging Face Hub, además de la ruta manual de reconstrucción con `compress_model` y `load_state_dict(strict=False)`.

## Casos de uso

- Análisis de sentimiento en reseñas de producto: el modelo clasifica reseñas cortas en inglés con 77,64 % de precisión en SST-2, suficiente para filtrado automático de opiniones negativas en un pipeline de moderación o de análisis de voz del cliente.
- Clasificación de comentarios en redes sociales: al ser un BERT comprimido de 67 M de parámetros, puede desplegarse en CPU o en GPU consumer para procesar lotes de tuits o comentarios en tiempo casi real.
- Enrutado de tickets de soporte: usar la polaridad detectada como señal auxiliar para priorizar tickets negativos hacia agentes humanos, combinándolo con reglas de negocio.
- Monitorización de menciones de marca: evaluar en lotes la evolución del sentimiento de menciones en inglés y agregar métricas por día o por campaña.
- Benchmark de técnicas de compresión: servir como referencia reproducible para comparar `gfws` frente a otras técnicas de SVD, pruning o cuantización en el mismo dataset y con el mismo protocolo de curación LoRA.
- Investigación en eficiencia de modelos: el checkpoint permite estudiar la relación entre rango de compresión (k=256/128/64/32) y precisión downstream, con telemetría completa en `compression_summary.json`.
- Filtrado previo en pipelines de datos: descartar o etiquetar muestras con polaridad clara antes de pasarlas a un modelo mayor, reduciendo el coste computacional global.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Benchmark | Métrica | Valor |
|---|---|---|
| GLUE SST-2 (validación) | Accuracy | 77,64 % |

Evaluación multi-rango declarada por el autor sobre GLUE SST-2 (872 muestras, RTX 3090):

| Rango (k) | Ratio físico | Parámetros comprimidos (reducción) | Accuracy zero-shot | Accuracy curada (LoRA) | Paridad vs profesor (91,63 %) |
|---|---|---|---|---|---|
| 256 (checkpoint publicado) | 1,63x | 67.016.450 (-38,8 %) | 65,94 % | 77,64 % | -13,99 % |
| 128 | 2,39x | 45.782.786 (-58,2 %) | 53,33 % | 72,25 % | -19,38 % |
| 64 | 3,11x | 35.165.954 (-67,9 %) | 49,08 % | 73,39 % | -18,24 % |
| 32 | 3,67x | 29.857.538 (-72,7 %) | 49,08 % | 68,46 % | -23,17 % |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa aproximadamente 127,9 MB en disco; en float32 ocupa en torno a 0,27 GB de memoria de parámetros y, con activaciones para secuencias de hasta 512 tokens, cabe holgadamente en menos de 1 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el autor reporta evaluación en NVIDIA GeForce RTX 3090 (24 GB), pero el modelo es sobredimensionado para esa tarjeta y funciona igualmente en RTX 3060, RTX 4090 o GPUs integradas con suficiente memoria.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1-2 GB de VRAM; también es viable en CPU para lotes pequeños.
- Opciones de despliegue: la ruta documentada es la librería NeuralOps (`load_surgeried_model` o reconstrucción manual con `compress_model` y `load_state_dict`). No se documentan exportaciones a GGUF, ONNX ni integraciones con vLLM, TGI o Ollama; al ser un clasificador BERT, lo habitual sería exportarlo a ONNX o TorchScript para servir con FastAPI o Triton.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SST-2 (validación) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-comp-gfws-sst2` (k=256) | 67,0 M | No disponible (base BERT: 512) | 77,64 % | MIT | Hugging Face (57 descargas) |
| `google-bert/bert-base-uncased` afinado en SST-2 (profesor declarado) | 109,5 M | 512 | 91,63 % | Apache 2.0 (modelo base) | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66,9 M | 512 | No disponible en la información proporcionada | Apache 2.0 | Hugging Face |

La comparación directa más relevante es con el profesor original: el checkpoint comprimido reduce parámetros un 38,8 % a costa de 13,99 puntos de precisión. Frente a DistilBERT afinado en SST-2, el tamaño es prácticamente idéntico, pero no se dispone de datos de precisión de ese modelo en la información proporcionada para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Pérdida de precisión significativa: 77,64 % frente al 91,63 % del profesor, una caída de 13,99 puntos que lo hace inadecuado para aplicaciones donde la precisión del clasificador sea crítica.
- El checkpoint zero-shot (sin curación LoRA) rinde solo un 65,94 %, por lo que el uso correcto requiere cargar los pesos curados tal como se distribuyen.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al derivar de `bert-base-uncased` y SST-2, hereda los sesgos del corpus de reseñas de películas en inglés.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí existe riesgo de clasificaciones erróneas en textos fuera de dominio (jerga, sarcasmo, dominios distintos a reseñas).
- Limitaciones de idioma: solo inglés; el tokenizador `bert-base-uncased` no cubre bien otros idiomas.
- Restricciones de licencia: MIT, permisiva para uso comercial, pero conviene revisar también la licencia del modelo base (`google-bert/bert-base-uncased`, Apache 2.0) y la del dataset GLUE/SST-2.
- Caveat de producción: la carga requiere la librería NeuralOps y reconstruir la topología comprimida antes de cargar el `state_dict` con `strict=False`; no es un checkpoint estándar de `transformers` y puede fallar si se intenta cargar directamente con `AutoModelForSequenceClassification.from_pretrained`.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados (`verified: false`).
- El repositorio tiene muy poca tracción (57 descargas, 0 likes) y fue creado en noviembre de 2026, por lo que la validación comunitaria es mínima.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-gfws-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Librería NeuralOps (GitHub): https://github.com/tahamajs/NeuralOps
- Implementación del compresor GFWS: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/svd/gfws_d_compressor.py
- Licencia MIT del proyecto: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
