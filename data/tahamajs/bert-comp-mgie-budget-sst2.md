# tahamajs/bert-comp-mgie-budget-sst2

## Resumen

`bert-comp-mgie-budget-sst2` es un checkpoint de `google-bert/bert-base-uncased` (109,48 M de parámetros, 12 capas, dimensión oculta 768) afinado en GLUE SST-2 y posteriormente comprimido de forma física mediante el compresor `mgie_budget` (`MGIESVDBudgetCompressor`) de la librería NeuralOps, del autor `tahamajs`. El resultado es un modelo de clasificación de sentimiento binaria (0 = negativo, 1 = positivo) con 35,17 M de parámetros, es decir, una reducción del 67,88 % y una ratio de compresión física de 3,113x respecto al BERT-Base original.

El checkpoint publicado corresponde al rango Pareto seleccionado `k=64`, al que se aplicó un proceso de "curación" con LoRA (`r=8`, 50 pasos, `lr=2e-4`) para recuperar precisión tras la compresión agresiva. La precisión final declarada en la partición de validación de SST-2 (872 muestras) es del 74,77 %, frente al 91,63 % del modelo profesor sin comprimir, lo que supone una pérdida de paridad de 16,86 puntos porcentuales.

Su relevancia es fundamentalmente metodológica: sirve como ejemplo reproducible de un pipeline de compresión de bajo rango guiada por entropía global, con evaluación multi-rango (`k=256, 128, 64, 32`) y telemetría serializada en el repositorio. No es un modelo para producción de alta precisión, sino una referencia de investigación sobre compromisos tamaño/precisión en BERT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-Base (12 capas, D=768), comprimido mediante SVD de bajo rango con asignación de rango proporcional a la entropía global (`mgie_budget`) |
| Parametros totales | 35.170.562 (comprimido, `k=64`); modelo base: 109.483.778 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada de BERT-Base, típicamente 512 tokens) |
| Tipos de cuantizacion | No disponible; el checkpoint se distribuye en `pytorch_model.bin` (float32/float16 no especificado) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | PyTorch state dict (`pytorch_model.bin`), con factores de bajo rango y adaptadores LoRA integrados; requiere reconstrucción previa de la topología con NeuralOps |

## Arquitectura y entrenamiento

La arquitectura subyacente es BERT-Base uncased: un transformer encoder de 12 capas con 12 cabezas de atención y dimensión oculta de 768, preentrenado por Google y reutilizado aquí como base. Sobre ese modelo se aplica el compresor `MGIESVDBudgetCompressor` (`mgie_budget`), que realiza una descomposición SVD de bajo rango sobre las matrices de peso con una asignación de rango global proporcional a la entropía de cada capa, en lugar de aplicar un rango uniforme. El checkpoint publicado fija `k=64` como rango de referencia y reduce el conteo de parámetros de 109,48 M a 35,17 M.

El proceso de entrenamiento documentado incluye dos fases: primero, compresión física y evaluación zero-shot sobre la partición de validación de GLUE SST-2 (872 muestras), donde la precisión cae al 51,38 %; después, cuando la caída supera el 2,0 % de precisión junto con una reducción mayor de 1,10x, NeuralOps aplica un ajuste LoRA de "curación" con rango `r=8`, 50 pasos y tasa de aprendizaje `2e-4` bajo un presupuesto de 45 segundos, que eleva la precisión al 74,77 %. No se documentan datos sobre el número de tokens de preentrenamiento ni sobre el uso de RLHF o DPO, que no aplican a un modelo de clasificación.

## Capacidades

- Clasificación de sentimiento binaria (negativo/positivo) sobre texto en inglés, con dos etiquetas de salida.
- Modelo encoder de propósito específico: no genera texto ni mantiene conversaciones multi-turno.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al inglés (`bert-base-uncased`).
- No dispone de modo de razonamiento extendido, visión ni audio.
- Inferencia directa mediante `BertForSequenceClassification` tras reconstruir la topología comprimida con `compress_model` de NeuralOps.

## Casos de uso

- Clasificación de reseñas de producto en inglés: el modelo asigna una etiqueta binaria de sentimiento a cada texto; su tamaño reducido (35,17 M de parámetros) permite desplegarlo en CPU o GPU de gama baja para volúmenes moderados de tráfico.
- Filtrado previo de comentarios en pipelines de moderación: como clasificador ligero, puede actuar como primera etapa para separar contenido positivo y negativo antes de pasar a un modelo mayor, aprovechando su baja huella de memoria.
- Investigación sobre compresión de modelos: el repositorio incluye `compression_summary.json` con telemetría de los rangos `k=256, 128, 64, 32`, lo que permite reproducir y comparar curvas de compromiso tamaño/precisión.
- Docencia y experimentación con SVD de bajo rango: el código de reconstrucción en la model card sirve como ejemplo práctico de cómo aplicar `MGIESVDBudgetCompressor` y cargar pesos comprimidos con `strict=False`.
- Evaluación comparativa de técnicas de "curación" LoRA: el checkpoint a `k=64` con LoRA `r=8` permite medir el efecto de la recuperación posterior a la compresión frente a los rangos 256 y 128.
- Prototipado de clasificadores de sentimiento en entornos con restricciones de memoria: con 67,2 MB de pesos, cabe en dispositivos embebidos o contenedores con límites estrictos de RAM, siempre que la precisión del 74,77 % sea aceptable para la tarea.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Modelo / rango | Ratio físico | Parámetros comprimidos | Precisión zero-shot SST-2 | Precisión tras LoRA | Paridad vs profesor (91,63 %) |
|---|---:|---:|---:|---:|---:|
| Profesor BERT-Base | 1,00x | 109.483.778 | 91,63 % | — | 0,00 % |
| `k=256` | 1,63x | 67.034.882 (-38,8 %) | 59,52 % | 68,58 % | -23,05 % |
| `k=128` | 2,39x | 45.792.002 (-58,2 %) | 52,41 % | 66,97 % | -24,66 % |
| `k=64` (publicado) | 3,11x | 35.170.562 (-67,9 %) | 51,38 % | 74,77 % | -16,86 % |
| `k=32` | — | — | FAIL_CRASH | — | — |

Evaluación realizada físicamente en NVIDIA GeForce RTX 3090 (24 GB) sobre la partición de validación de GLUE SST-2 (872 muestras). El resultado oficial declarado para el checkpoint publicado es 74,77 % de precisión (`verified: false`).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float32 (67,2 MB de pesos más activaciones para secuencias de 512 tokens); en la práctica cabe en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; la evaluación del autor se realizó en una RTX 3090 (24 GB), pero el modelo es ejecutable en CPU.
- Cabe en GPU consumer: sí, en cualquier tarjeta con al menos 2 GB de VRAM (GTX 1050, RTX 2060, RTX 3050, etc.), y también en CPU.
- Opciones de despliegue: no se documentan exportaciones a GGUF, ONNX ni integraciones con vLLM, llama.cpp u Ollama. La carga requiere la librería NeuralOps (`neuralops.hub.load_surgeried_model` o reconstrucción manual con `compress_model` y `load_state_dict(strict=False)`).
- Latencia y throughput estimados: no disponibles en la información proporcionada. El proceso de curación LoRA se documenta con un presupuesto de 45 segundos y 50 pasos, pero no se reportan métricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión SST-2 | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| `bert-comp-mgie-budget-sst2` (`k=64`) | 35,17 M | No disponible | 74,77 % | MIT | Hugging Face (52 descargas) |
| `google-bert/bert-base-uncased` (profesor) | 109,48 M | No disponible | 91,63 % (declarado por el autor) | Apache 2.0 | Hugging Face |
| BERT-Base comprimido a `k=256` (mismo zoo) | 67,03 M | No disponible | 68,58 % | MIT | No publicado como checkpoint independiente |
| BERT-Base comprimido a `k=128` (mismo zoo) | 45,79 M | No disponible | 66,97 % | MIT | No publicado como checkpoint independiente |

No se dispone de comparativas con otros modelos de clasificación de sentimiento de terceros en la información proporcionada.

## Limitaciones y advertencias

- Pérdida de precisión significativa: 74,77 % frente al 91,63 % del profesor, una caída de 16,86 puntos porcentuales que lo aleja del estado del arte en SST-2.
- El resultado del benchmark está marcado como `verified: false`; no ha sido reproducido de forma independiente.
- El rango `k=32` falló con `FAIL_CRASH` durante la evaluación, lo que indica que el pipeline de compresión no es robusto en rangos muy bajos.
- La carga del modelo requiere reconstruir primero la topología comprimida con `compress_model` y después cargar el state dict con `strict=False`; no es un checkpoint estándar de `transformers` y puede fallar si se intenta cargar directamente.
- Solo soporta inglés; no hay capacidades multilingües.
- Es un modelo de clasificación binaria de dos etiquetas, no un generador; no debe esperarse razonamiento, generación ni tool calling.
- La licencia MIT permite uso comercial, pero la precisión limitada lo hace poco adecuado para producción sin validación adicional en el dominio objetivo.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de clasificaciones erróneas en textos ambiguos o fuera de la distribución de SST-2 (reseñas de películas).
- No se documentan sesgos conocidos específicos, pero al derivar de `bert-base-uncased` hereda los sesgos del corpus de preentrenamiento original.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-comp-mgie-budget-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/low_rank/mgie_svd_compressor.py
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
