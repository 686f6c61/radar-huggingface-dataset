# tahamajs/bert-comp-residual-svd-compressor-sst2

## Resumen

bert-comp-residual-svd-compressor-sst2 es un checkpoint comprimido de `google-bert/bert-base-uncased` afinado para clasificación de sentimiento en GLUE SST-2, publicado por el autor tahamajs dentro del proyecto NeuralOps. El modelo aplica el compresor `ResidualSVDCompressor` (Spectral Residual LoRA) para reducir físicamente el número de parámetros de 109,5 M a 68,3 M (un 37,6 % menos, ratio de compresión 1,60x) y posteriormente recupera parte de la precisión perdida mediante un ajuste LoRA de r=8 sobre el modelo comprimido.

El resultado es un clasificador binario de sentimiento en inglés que alcanza un 80,39 % de accuracy en la partición de validación de SST-2, frente al 91,63 % del modelo profesor original. La compresión en frío (zero-shot) degrada la precisión hasta el 60,32 %, por lo que el "healing" LoRA es imprescindible para que el checkpoint sea utilizable. El checkpoint serializado que se distribuye corresponde al rango k=256, el de mayor fidelidad de la tabla Pareto evaluada.

La relevancia de esta ficha es doble: por un lado, documenta un caso concreto de compresión de modelos transformer con SVD residual y recuperación LoRA; por otro, sirve como referencia de las limitaciones prácticas de estas técnicas, ya que la pérdida de precisión respecto al profesor es sustancial incluso en el mejor rango evaluado. La licencia es MIT y el repositorio ocupa 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base (12 capas, dimensión oculta 768), comprimido con ResidualSVDCompressor |
| Parametros totales | 68.343.554 (modelo comprimido); modelo base original: 109.483.778 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base BERT-base-uncased admite 512 tokens, pero la model card no lo declara) |
| Tipos de cuantizacion | No disponible (la compresión es por rango SVD, no por cuantización) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado de PyTorch); no se distribuye en safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased`, un transformer encoder de 12 capas con dimensión oculta 768 y 109.483.778 parámetros. Sobre ese modelo afinado en SST-2 se aplica el compresor `ResidualSVDCompressor` del paquete NeuralOps, que descompone las matrices de pesos en factores de bajo rango mediante SVD residual (Spectral Residual LoRA). En el rango k=256 seleccionado, la compresión física reduce el recuento de parámetros a 68.343.554, un 37,58 % menos, con un ratio de compresión de 1,602x.

La compresión en frío degrada la accuracy de validación de SST-2 del 91,63 % (profesor) al 60,32 % (zero-shot). Para mitigarlo, el autor aplica un ajuste LoRA de recuperación con r=8, 50 pasos, learning rate 2e-4 y un presupuesto de 45 segundos, ejecutado en una NVIDIA GeForce RTX 3090 de 24 GB sobre la partición de validación de SST-2 (872 muestras). Tras el healing, la accuracy sube al 80,39 %, quedando 11,24 puntos por debajo del profesor. La model card también documenta la evaluación Pareto en los rangos k=128, 64 y 32, con ratios de compresión de 2,32x, 3,00x y 3,51x y precisiones recuperadas de 77,52 %, 75,23 % y 71,33 % respectivamente.

## Capacidades

- Clasificación binaria de sentimiento en inglés (negativo/positivo) sobre texto de una sola frase o párrafo corto, orientada a la tarea GLUE SST-2.
- Inferencia estándar de `BertForSequenceClassification` con dos etiquetas de salida.
- Reconstrucción del modelo comprimido mediante la API `compress_model` de NeuralOps y carga del state dict con `strict=False`.
- Carga directa desde el Hub mediante la API universal `load_surgeried_model` de NeuralOps.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo thinking, visión, audio ni otras modalidades.
- Capacidad multilingüe limitada al inglés (vocabulario `bert-base-uncased`).

## Casos de uso

- Análisis de sentimiento en reseñas de producto: el modelo clasifica reseñas cortas en inglés en positivas o negativas; es adecuado cuando el coste de cómputo y el tamaño del checkpoint importan más que la precisión máxima.
- Moderación de comentarios en foros en inglés: permite un filtrado rápido de tono negativo en pipelines de premoderación, aceptando el margen de error del 80 % de accuracy como primera pasada.
- Enriquecimiento de datasets de opinión: clasificación masiva de textos cortos en inglés para etiquetado débil antes de una revisión humana.
- Prototipado de pipelines de compresión: sirve como referencia reproducible para comparar el efecto de SVD residual y healing LoRA frente al modelo profesor en una tarea concreta.
- Despliegue en entornos con recursos limitados: al ocupar 130,5 MB de pesos y 68,3 M de parámetros, puede ejecutarse en CPU o en GPUs de gama baja para clasificación por lotes.
- Monitorización de sentimiento en encuestas abiertas en inglés: integración en un servicio de análisis de respuestas cualitativas con throughput alto y latencia baja.
- Docencia y experimentación: caso de estudio de las compensaciones entre ratio de compresión y precisión en los rangos k=256, 128, 64 y 32 documentados por el autor.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en la partición de validación de GLUE SST-2 (872 muestras):

| Modelo / configuracion | Accuracy SST-2 (validacion) | Parametros | Ratio de compresion |
|---|---:|---:|---:|
| Profesor (`bert-base-uncased` afinado SST-2) | 91,63 % | 109.483.778 | 1,00x |
| Comprimido k=256 + LoRA (checkpoint publicado) | 80,39 % | 68.343.554 | 1,60x |
| Comprimido k=256 zero-shot | 60,32 % | 68.343.554 | 1,60x |
| Comprimido k=128 + LoRA | 77,52 % | 47.109.890 | 2,32x |
| Comprimido k=64 + LoRA | 75,23 % | 36.493.058 | 3,00x |
| Comprimido k=32 + LoRA | 71,33 % | 31.184.642 | 3,51x |

El valor de accuracy del checkpoint publicado (80,39 %) figura en la model card con `verified: false`. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 68,3 M de parámetros del checkpoint comprimido (aproximadamente 0,27 GB de pesos más activaciones y buffers); cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor evaluó el proceso de compresión y healing en una NVIDIA GeForce RTX 3090 (24 GB), pero la inferencia no requiere esa capacidad.
- Cabe en GPU consumer: sí, en cualquier modelo con 2 GB o más (GTX 1050 Ti, RTX 2060, RTX 3060, RTX 4090, etc.).
- También puede ejecutarse en CPU para clasificación por lotes, dado el reducido tamaño del checkpoint.
- Opciones de despliegue: la carga requiere la librería NeuralOps (`neuralops`) para reconstruir la topología comprimida antes de cargar el state dict; no se documenta soporte directo en vLLM, llama.cpp, Ollama o TGI, y al no distribuirse en GGUF no es compatible de forma nativa con llama.cpp.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy SST-2 | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| Este modelo (k=256 + LoRA) | 68,3 M | No disponible | 80,39 % (no verificado) | MIT | Hugging Face, requiere NeuralOps |
| `google-bert/bert-base-uncased` afinado SST-2 (profesor) | 109,5 M | 512 tokens | 91,63 % (referencia del autor) | Apache 2.0 | Hugging Face, transformers estándar |
| DistilBERT-base-uncased afinado SST-2 | 66 M | 512 tokens | No disponible en esta ficha | Apache 2.0 | Hugging Face, transformers estándar |

La comparación directa con DistilBERT es la más pertinente por tamaño (66 M frente a 68,3 M), pero no se dispone de su accuracy SST-2 en la información proporcionada, por lo que no se puede establecer una comparación numérica fiable.

## Limitaciones y advertencias

- Pérdida de precisión notable: 11,24 puntos de accuracy por debajo del profesor en el mejor rango evaluado; en k=32 la caída es de 20,30 puntos.
- El healing LoRA es imprescindible: sin él, el modelo comprimido rinde al 60,32 % en SST-2, cerca del azar en una tarea binaria.
- La accuracy de 80,39 % figura como no verificada (`verified: false`) en la model card; conviene validarla de forma independiente antes de usarla en producción.
- Solo inglés: el vocabulario y el ajuste están orientados a `bert-base-uncased` y a SST-2.
- Tarea muy acotada: clasificación binaria de sentimiento; no es un modelo generativo ni sirve para otras tareas sin reajuste.
- Dependencia de la librería NeuralOps para reconstruir la topología comprimida; no es un checkpoint estándar cargable solo con `transformers`.
- Licencia MIT en el modelo y en el repositorio NeuralOps, lo que permite uso comercial, pero conviene revisar los términos de los artefactos base (`bert-base-uncased`, Apache 2.0) y del dataset GLUE.
- Riesgo de sesgos heredados del corpus de preentrenamiento de BERT y de SST-2 (reseñas de películas), que pueden no representar otros dominios.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí de clasificaciones erróneas en textos ambiguos, irónicos o de dominio distinto al de entrenamiento.
- No se documentan latencias, throughput ni comportamiento en cuantización, por lo que el rendimiento en producción debe medirse empíricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-residual-svd-compressor-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/svd/residual_svd_compressor.py
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
