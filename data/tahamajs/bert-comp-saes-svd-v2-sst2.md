# tahamajs/bert-comp-saes-svd-v2-sst2

## Resumen

`tahamajs/bert-comp-saes-svd-v2-sst2` es un checkpoint de `google-bert/bert-base-uncased` afinado en GLUE SST-2 (clasificación de sentimiento binaria en inglés) y posteriormente comprimido mediante la técnica `saes_svd_v2` (Spectrum-Aware Error-Suppressed Singular Value Decomposition) implementada en la librería NeuralOps, del mismo autor. El modelo resultante reduce los parámetros de 109,48 M a 45,79 M (ratio de compresión físico de 2,39x, un 58,17 % menos) aplicando un rango de truncamiento SVD `k=128` y un proceso de recuperación con LoRA (`r=8`, 50 pasos, `lr=2e-4`) tras la compresión.

No es un modelo generativo ni un asistente general: es un clasificador de sentimiento de dos clases (negativo/positivo) sobre texto en inglés, pensado como demostración reproducible del pipeline de compresión de NeuralOps ("compressor zoo") y de la técnica de "LoRA healing" para recuperar precisión tras un truncado agresivo de rango. Su interés radica en que documenta explícitamente la curva de Pareto entre ratio de compresión y precisión en SST-2 (rango `k=256`, `128`, `64`, `32`), lo que lo convierte en una referencia útil para investigar compresión de transformers pequeña y para evaluar el coste real de reducir dimensión interna de BERT.

El checkpoint publicado corresponde al rango `k=128`, con una precisión de validación en SST-2 del 73,51 % (frente al 91,63 % del profesor `bert-base-uncased` afinado, una caída de 18,12 puntos). El repo ocupa 0,1 GB y se distribuye con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder bidireccional), 12 capas, dimensión oculta 768 |
| Parametros totales | 45.792.002 (comprimido; base original 109.483.778) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible en la información proporcionada (el base BERT acepta hasta 512 tokens) |
| Tipos de cuantizacion | No disponible; el checkpoint se distribuye en `pytorch_model.bin` (float32/float16 sin especificar) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict de PyTorch con factores de bajo rango y adaptadores LoRA integrados); tokenizer estándar de `bert-base-uncased` (`vocab.txt`, `tokenizer.json`, `tokenizer_config.json`) |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased` (12 capas, 768 de dimensión oculta, 109,48 M de parámetros), afinado para clasificación de secuencias binaria sobre GLUE SST-2. Sobre ese checkpoint se aplica el compresor `SAESSVDCompressorV2` (registrado en `COMPRESSOR_REGISTRY` como `saes_svd_v2` y `saes`), que realiza una descomposición en valores singulares con supresión de error dependiente del espectro y trunca las matrices a rango `k=128`. El resultado son 45,79 M de parámetros, un ratio de compresión físico de 2,391x.

Tras la compresión, y solo cuando la caída zero-shot supera el 2,0 % de precisión con una reducción mayor de 1,10x, NeuralOps aplica un "LoRA healing": adaptadores de rango `r=8` entrenados durante 50 pasos con `lr=2e-4` y un presupuesto de 45 segundos en una RTX 3090 (24 GB). En el rango `k=128` la precisión zero-shot cae al 52,41 % y el healing la recupera hasta el 73,51 %. La evaluación multi-rango se hizo sobre el split de validación de GLUE SST-2 (872 muestras) en la misma GPU. No se especifican en la información disponible el número de tokens de entrenamiento original de SST-2, la composición del dataset ni si hubo RLHF o DPO (no aplica en un clasificador).

## Capacidades

- Clasificación de sentimiento binaria (0 = negativo, 1 = positivo) sobre texto en inglés.
- Inferencia sobre secuencias de texto cortas y medias propias de reseñas (SST-2), con la tokenización estándar de `bert-base-uncased`.
- Carga directa mediante `neuralops.hub.load_surgeried_model` o reconstrucción manual con `compress_model` + `load_state_dict` desde `pytorch_model.bin`.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni visión: es un modelo de clasificación de secuencias.
- No dispone de modo "thinking" ni etiquetas think; no es un modelo conversacional.
- Capacidad multilingüe: no, únicamente inglés.

## Casos de uso

- Análisis de sentimiento en reseñas de producto o comentarios de usuarios en inglés: el modelo clasifica cada texto en positivo o negativo con un pipeline `text-classification` estándar; su tamaño reducido (45,8 M de parámetros) permite desplegarlo en CPU para volúmenes moderados.
- Filtrado previo en pipelines de moderación o curación de datos: usar el clasificador como primera etapa para etiquetar polaridad de grandes lotes de texto en inglés antes de un modelo más caro, aprovechando el bajo coste de inferencia del checkpoint comprimido.
- Demostración reproducible de compresión de modelos: el repo incluye `compression_summary.json` con la telemetría de los rangos `k=256, 128, 64, 32`, útil para comparar curvas de Pareto en experimentos de compresión SVD sobre BERT.
- Investigación en "LoRA healing": el checkpoint sirve como caso de estudio de recuperación de precisión tras truncado agresivo (de 52,41 % a 73,51 % con 50 pasos de LoRA), replicable en una RTX 3090 en menos de un minuto.
- Benchmark de referencia para métodos de compresión: al publicar precisión zero-shot y healed por rango, permite comparar nuevas técnicas de compresión contra una línea base documentada en SST-2.
- Prototipado educativo de clasificación de texto con `transformers` + `neuralops`: el snippet de la model card muestra el flujo completo de reconstrucción y carga, adecuado para tutoriales sobre inferencia con checkpoints comprimidos.
- Evaluación de despliegue en entornos con memoria limitada: al reducir el estado del modelo a aproximadamente 87,5 MB de pesos, es viable cargarlo en dispositivos con poca RAM/VRAM para tareas de clasificación binaria.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados):

| Modelo / configuración | Dataset | Split | Métrica | Valor |
|---|---|---|---|---|
| `bert-comp-saes-svd-v2-sst2` (k=128, LoRA healed) | GLUE SST-2 | validation | Accuracy | 73,51 % |
| Profesor `bert-base-uncased` afinado (referencia del autor) | GLUE SST-2 | validation | Accuracy | 91,63 % |
| k=128 zero-shot (sin healing) | GLUE SST-2 | validation | Accuracy | 52,41 % |
| k=256 healed | GLUE SST-2 | validation | Accuracy | 72,94 % |
| k=64 healed | GLUE SST-2 | validation | Accuracy | 68,81 % |
| k=32 | GLUE SST-2 | validation | Accuracy | fallo/crash (FAIL_CRASH) |

La evaluación multi-rango se realizó sobre 872 muestras de validación en una NVIDIA GeForce RTX 3090 (24 GB). No se han publicado en la información disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K, etc.), que además no aplican a un clasificador binario.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa aproximadamente 87,5 MB en pesos; con activaciones y overhead de PyTorch, cabe holgadamente en menos de 1 GB de VRAM en float32.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3090 fue la usada para la evaluación y el healing); también funciona en CPU.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos ~1 GB de VRAM (GTX 1050, RTX 2060, RTX 3060, RTX 4090, etc.).
- Opciones de despliegue: carga mediante `neuralops.hub.load_surgeried_model` o reconstrucción manual con `transformers` (`BertForSequenceClassification`) + `neuralops.core.compression_pipeline.compress_model`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el healing de LoRA se completó en un presupuesto de 45 segundos en RTX 3090, pero no se reportan métricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SST-2 Acc (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-comp-saes-svd-v2-sst2` (k=128) | 45,79 M (comprimido) | No disponible (base BERT: 512) | 73,51 % (declarado) | MIT | Hugging Face |
| `google-bert/bert-base-uncased` afinado en SST-2 (profesor) | 109,48 M | 512 | 91,63 % (referencia del autor) | Apache 2.0 | Hugging Face |
| `textattack/bert-base-uncased-SST-2` (referencia habitual) | 109,48 M | 512 | No disponible en esta información | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | ~66 M | 512 | No disponible en esta información | Apache 2.0 | Hugging Face |

La comparación se limita a los datos disponibles: el checkpoint comprimido sacrifica 18,12 puntos de precisión frente al profesor a cambio de un 58,2 % menos de parámetros; no se dispone de cifras verificadas de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Caída de precisión significativa: 73,51 % frente al 91,63 % del profesor, una pérdida de 18,12 puntos que lo hace poco adecuado para producción sin validación adicional.
- El resultado de 73,51 % está marcado como `verified: false` en el `model-index`; no ha sido verificado de forma independiente.
- El rango `k=32` produce un fallo/crash (`FAIL_CRASH`), lo que indica que el pipeline de compresión no es robusto en rangos muy bajos.
- Solo inglés: no soporta otros idiomas.
- Sesgos conocidos: hereda los sesgos de `bert-base-uncased` y de SST-2 (reseñas de películas), por lo que puede generalizar mal a otros dominios (redes sociales, atención al cliente, texto técnico).
- Riesgo de alucinación: no aplica en sentido generativo, pero sí hay riesgo de clasificaciones erróneas en textos ambiguos, sarcásticos o fuera de dominio.
- Restricciones de licencia: MIT, permite uso comercial, pero el modelo base `bert-base-uncased` tiene licencia Apache 2.0; conviene revisar ambas.
- La carga requiere la librería `neuralops` y reconstruir la topología comprimida antes de cargar el state dict (`strict=False`), lo que añade complejidad operativa frente a un checkpoint estándar de `transformers`.
- El repo tiene 60 descargas y 0 likes en el momento de la consulta; es un artefacto de investigación, no un modelo con soporte comunitario consolidado.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-comp-saes-svd-v2-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación del compresor `saes_svd_v2`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/svd/saes_svd_v2.py
- Licencia MIT del proyecto: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
