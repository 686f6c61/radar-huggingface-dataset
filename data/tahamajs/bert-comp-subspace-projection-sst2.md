# tahamajs/bert-comp-subspace-projection-sst2

## Resumen

`bert-comp-subspace-projection-sst2` es un checkpoint comprimido y posteriormente "curado" mediante LoRA de `google-bert/bert-base-uncased`, afinado para clasificación de sentimiento en GLUE SST-2. Lo publica el autor tahamajs como parte del zoo de modelos comprimidos de la librería NeuralOps (repositorio `tahamajs/NeuralOps`). El objetivo no es ofrecer un clasificador de producción de alta precisión, sino demostrar de forma reproducible el motor de compresión `SubspaceProjectionCompressor`, basado en descomposición SVD con proyección de subespacios, aplicado a un transformer BERT estándar.

El modelo parte de los 109.483.778 parámetros de BERT-base (12 capas, dimensión oculta 768) y los reduce físicamente a 35.165.954 parámetros en el rango de truncamiento k=64, lo que supone una reducción del 67,88 % y un ratio de compresión de 3,113x. Tras la compresión en frío (zero-shot), la precisión en SST-2 cae al 51,38 %, por lo que el autor aplica un "healing" con LoRA de rango r=8 durante 50 pasos, recuperando hasta el 76,15 % de accuracy en validación. El checkpoint empaquetado en el repositorio corresponde a ese estado comprimido y curado.

La relevancia actual es metodológica: el modelo sirve como referencia práctica de hasta qué punto técnicas de compresión por subespacios degradan la capacidad de un encoder y cuánto se puede recuperar con un ajuste LoRA mínimo. No obstante, la brecha frente al profesor original (91,63 %) es de 15,48 puntos, por lo que su uso directo en producción es cuestionable frente al BERT-base sin comprimir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base (12 capas, D=768), comprimido mediante SubspaceProjectionCompressor (familia SVD) |
| Parametros totales | 35.165.954 (comprimido, k=64); modelo base original: 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (heredada de bert-base-uncased) |
| Tipos de cuantizacion | no disponible (el checkpoint se distribuye en `pytorch_model.bin` con factores de bajo rango y adaptadores LoRA integrados) |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch_model.bin`), requiere reconstrucción de la topología NeuralOps antes de cargar el state dict |

## Arquitectura y entrenamiento

El modelo base es BERT-base uncased, un transformer encoder de 12 capas con 768 dimensiones ocultas y 12 cabezas de atención, preentrenado por Google y afinado originalmente en GLUE SST-2 (alcanzando 91,63 % de accuracy en validación, según declara el autor). Sobre esa base, NeuralOps aplica el compresor `subspace_projection`, que descompone las matrices de pesos en subespacios de rango reducido mediante SVD y reconstruye una topología física con menos parámetros. El checkpoint publicado fija el rango k=64, seleccionado como punto de Pareto entre ratio de compresión y precisión retenida.

El proceso de recuperación ("LoRA healing") se activa cuando la compresión zero-shot provoca una caída superior al 2,0 % con un ratio de compresión superior a 1,10x. En ese caso se entrena un adaptador LoRA de rango r=8 durante 50 pasos con learning rate 2e-4 y un presupuesto de 45 segundos en una NVIDIA GeForce RTX 3090 (24 GB). La evaluación multi-rango (k=256, 128, 64 y 32) se realizó sobre las 872 muestras de validación de SST-2. El autor no detalla la composición exacta del dataset de healing ni si hubo data augmentation o selección de muestras, más allá de que se usa GLUE SST-2.

## Capacidades

- Clasificación binaria de sentimiento (positivo/negativo) en inglés, heredada del ajuste SST-2.
- Codificación de texto en inglés con contexto de hasta 512 tokens.
- Extracción de representaciones intermedias (hidden states) al ser un encoder BERT estándar, útil para tareas downstream.
- No soporta tool calling ni function calling: es un modelo de clasificación, no un modelo generativo.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas al inglés (vocabulario y preentrenamiento de bert-base-uncased).
- No dispone de modo "thinking", visión ni audio.
- Compatible con el ecosistema Hugging Face Transformers tras reconstruir la topología comprimida con NeuralOps.

## Casos de uso

- Evaluación de técnicas de compresión: sirve como caso de referencia reproducible para medir la degradación de un encoder BERT al aplicar SVD con proyección de subespacios en distintos rangos (k=256, 128, 64, 32). Útil en investigación sobre eficiencia de modelos.
- Clasificación de sentimiento en inglés de baja latencia: al tener un 67,9 % menos de parámetros que BERT-base, puede desplegarse en entornos con restricciones de memoria, aceptando el coste de precisión (76,15 % frente a 91,63 %).
- Prototipado de pipelines de análisis de opiniones: integrable como clasificador rápido en un flujo de preprocesamiento donde la precisión no sea crítica y prime el throughput.
- Docencia y demostraciones de NeuralOps: el repositorio incluye ejemplos de carga vía `load_surgeried_model` y reconstrucción manual, lo que facilita talleres sobre compresión de modelos.
- Benchmarking de hardware: al ser un modelo pequeño (35 M de parámetros) cabe en GPUs de consumo y permite medir latencia y memoria en tarjetas como RTX 3090 o inferiores.
- Filtrado previo en sistemas de moderación o etiquetado masivo: puede usarse como primera etapa de clasificación de polaridad antes de un modelo mayor, siempre que se valide la caída de accuracy en el dominio concreto.
- Investigación sobre LoRA healing: el checkpoint permite reproducir el efecto de un adaptador r=8 entrenado en 50 pasos sobre un modelo comprimido, comparando con el estado zero-shot.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y en la model card (no verificados de forma independiente). Evaluación sobre la split de validación de GLUE SST-2 (872 muestras) en una RTX 3090.

| Rank (k) | Ratio fisico | Parametros comprimidos (reduccion) | Accuracy zero-shot | Accuracy tras LoRA | Delta vs profesor (91,63 %) |
|:---:|:---:|---:|---:|---:|---:|
| 256 | 1,63x | 67.016.450 (-38,8 %) | 59,52 % | 50,92 % | -40,71 % |
| 128 | 2,39x | 45.782.786 (-58,2 %) | 52,41 % | 50,92 % | -40,71 % |
| 64 (publicado) | 3,11x | 35.165.954 (-67,9 %) | 51,38 % | 76,15 % | -15,48 % |
| 32 | 3,67x | 29.857.538 (-72,7 %) | 50,00 % | 62,04 % | -29,59 % |

El resultado oficial del model-index es 76,15 % de accuracy en GLUE SST-2 validación (no verificado). El profesor original se sitúa en 91,63 % según el autor. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para los 35 M de parámetros del checkpoint comprimido (aproximadamente 140 MB de pesos), más overhead de activaciones y tokenizador.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor evaluó en NVIDIA GeForce RTX 3090 (24 GB), pero el modelo es sobradamente pequeño para tarjetas de gama baja.
- Cabe en GPU de consumo: sí, en GTX 1650, RTX 3050, RTX 4060 y superiores; también en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: el flujo nativo es NeuralOps (`load_surgeried_model` o reconstrucción manual con `compress_model` + `load_state_dict`). No se documenta compatibilidad directa con vLLM, llama.cpp, Ollama o TGI, ya que el checkpoint requiere reconstruir la topología comprimida antes de cargar los pesos.
- Latencia y throughput: no disponibles en la información proporcionada. El presupuesto de healing fue de 45 segundos en RTX 3090, pero no se reportan métricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy SST-2 (val) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| tahamajs/bert-comp-subspace-projection-sst2 (k=64) | 35,2 M | 512 | 76,15 % (declarado) | MIT | Hugging Face |
| google-bert/bert-base-uncased (profesor SST-2) | 109,5 M | 512 | 91,63 % (declarado por el autor) | Apache 2.0 | Hugging Face |
| DistilBERT-base-uncased | 66 M | 512 | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| RoBERTa-base | 125 M | 512 | no disponible en esta ficha | MIT | Hugging Face |

La comparación directa con DistilBERT o RoBERTa-base requeriría datos de accuracy en SST-2 que no se han aportado en la información disponible; se indican como alternativas de tamaño y familia, no como resultados medidos.

## Limitaciones y advertencias

- Caída de precisión notable: 76,15 % frente al 91,63 % del profesor, una brecha de 15,48 puntos que lo hace inadecuado para producción sensible a la exactitud.
- Resultados de benchmarks declarados por el autor y marcados como no verificados (`verified: false`); no hay validación independiente.
- El checkpoint no es cargable directamente con `AutoModel.from_pretrained` de Transformers: requiere reconstruir la topología con NeuralOps antes de aplicar `load_state_dict`, lo que añade fricción operativa y dependencia de una librería externa.
- Solo inglés: el vocabulario y el preentrenamiento son de bert-base-uncased; no se garantiza comportamiento en otros idiomas.
- Riesgo de alucinación no aplicable en sentido generativo (es un clasificador), pero sí de clasificaciones erróneas en dominios distintos de SST-2 (reseñas de cine); la generalización a otros dominios no está evaluada.
- Sesgos heredados de BERT-base y de SST-2: posibles sesgos de género, raza o dominio presentes en el corpus de preentrenamiento y en las reseñas de cine.
- Licencia MIT permite uso comercial, pero el modelo base google-bert/bert-base-uncased está bajo Apache 2.0; conviene revisar la compatibilidad y atribución en despliegues comerciales.
- El proceso de healing se ejecutó con un presupuesto muy limitado (50 pasos, 45 s); no se documenta estabilidad entre ejecuciones ni varianza de resultados.
- El repositorio tiene solo 94 descargas y 0 likes: no hay evidencia de uso en producción ni de mantenimiento continuado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-subspace-projection-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/svd/subspace_projection.py
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
