# tahamajs/bert-comp-cur-compressor-sst2

## Resumen

`tahamajs/bert-comp-cur-compressor-sst2` es un checkpoint de BERT-Base (`google-bert/bert-base-uncased`) afinado en GLUE SST-2 y posteriormente comprimido mediante la técnica CURCompressor de la librería NeuralOps. El autor, tahamajs, publica este modelo como parte de un zoo de modelos comprimidos ("NeuralOps Compressed & LoRA-Healed Model Zoo") cuyo objetivo es demostrar que es posible reducir físicamente el número de parámetros de un transformer sin destruir por completo su capacidad en una tarea concreta.

La compresión aplicada sustituye las capas Lineal y Conv1D por descomposiciones CUR con selección de filas y columnas mediante leverage score sampling o energy sampling. En el checkpoint publicado se emplea un rango `k=128`, lo que reduce los parámetros de 109,5 M a 47,0 M (un 57,1 % menos) y deja un ratio de compresión físico de 2,33x. Sobre esa topología comprimida se aplica un "healing" con LoRA de rango 8 para recuperar parte de la precisión perdida.

El modelo es relevante como caso de estudio metodológico: muestra de forma transparente las curvas de Pareto entre ratio de compresión y precisión en SST-2 (72,48 % en el rango k=128 frente al 91,63 % del profesor original), e incluye telemetría reproducible de todos los rangos evaluados. No es un modelo pensado para producción, sino una pieza de investigación sobre compresión de modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-Base), con capas Lineal/Conv1D reemplazadas por descomposición CUR |
| Parametros totales | 46.962.434 (checkpoint comprimido, k=128) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (heredada de BERT-Base; no se indica otra en la model card) |
| Tipos de cuantizacion | No disponible (el checkpoint se publica en `pytorch_model.bin` sin cuantización declarada) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch_model.bin`), requiere reconstrucción de topología con NeuralOps |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased` (12 capas, dimensión oculta D=768, 109.483.778 parámetros) afinado originalmente en GLUE SST-2. Sobre esa base se aplica CURCompressor, un operador de compresión de bajo rango que aproxima cada matriz de pesos mediante una descomposición CUR: selecciona un subconjunto de columnas y filas representativas (mediante leverage score sampling o energy sampling) y reconstruye la matriz a partir de ellas. El rango de truncamiento seleccionado para el checkpoint publicado es `k=128`.

Tras la compresión se aplica un proceso de "LoRA healing": si la caída de precisión en zero-shot supera el 2 % con una reducción superior a 1,10x, se entrena un adaptador LoRA de rango `r=8` durante 50 pasos con `lr=2e-4` y un presupuesto de 45 segundos en una RTX 3090. Los adaptadores resultantes se hornean en el state dict final. La model card reporta la evaluación física en la split de validación de SST-2 (872 muestras) para cuatro rangos (k=256, 128, 64, 32), con resultados que muestran una recuperación no monótona: k=128 alcanza 72,48 % tras healing, mientras k=256 cae a 49,08 % y k=64/k=32 se quedan en torno al 49-51 %.

## Capacidades

- Clasificación de sentimiento binaria (positivo/negativo) sobre texto en inglés, específicamente en la distribución de SST-2.
- Generación de representaciones contextuales de BERT-Base (útil para fine-tuning posterior o extracción de embeddings, aunque la topología comprimida requiere reconstrucción con NeuralOps).
- Inferencia en CPU y GPU con el pipeline estándar de `transformers` una vez reconstruida la topología comprimida.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni modo agente.
- No tiene capacidades multimodales (visión, audio) ni modo "thinking".
- Multilingüismo limitado al inglés (vocabulario `bert-base-uncased`).

## Casos de uso

- Investigación en compresión de modelos: sirve como punto de referencia reproducible para comparar técnicas de descomposición de bajo rango (CUR, SVD, pruning estructurado) sobre un mismo profesor y dataset. La telemetría de `compression_summary.json` permite replicar las curvas de Pareto.
- Docencia y divulgación: ejemplo didáctico de cómo una compresión agresiva (2,33x) degrada severamente la precisión en una tarea de clasificación y cómo el healing con LoRA recupera solo parcialmente el rendimiento.
- Despliegue en entornos con restricciones extremas de memoria: el checkpoint de 89,7 MB (frente a los ~440 MB del BERT-Base original en fp32) permite ejecutar clasificación de sentimiento en dispositivos embebidos o contenedores con poca RAM, aceptando la pérdida de precisión.
- Clasificación de sentimiento de baja criticidad: para filtrado aproximado de reseñas o pre-etiquetado en pipelines de anotación donde un 72 % de accuracy es suficiente y se prioriza el coste computacional.
- Baseline para experimentos de destilación: comparar el rendimiento de un modelo destilado pequeño contra este BERT comprimido de tamaño similar (47 M parámetros) en SST-2.
- Estudio de robustez de adaptadores LoRA: analizar por qué el healing recupera 21,6 puntos en k=128 pero no en k=256 ni k=64, lo que sugiere inestabilidad del proceso de recuperación según el rango.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente, `verified: false`) en GLUE SST-2 validation (872 muestras):

| Modelo / configuración | Ratio compresión | Params | Zero-shot Acc | Healed Acc | Parity vs teacher (91,63 %) |
|---|---:|---:|---:|---:|---:|
| Teacher (BERT-Base SST-2) | 1,00x | 109,5 M | 91,63 % | — | — |
| k=256 | 1,53x | 71,7 M | 56,54 % | 49,08 % | -42,55 % |
| **k=128 (publicado)** | **2,33x** | **47,0 M** | **50,92 %** | **72,48 %** | **-19,15 %** |
| k=64 | 3,09x | 35,5 M | 49,31 % | 49,08 % | -42,55 % |
| k=32 | 3,66x | 29,9 M | 49,08 % | 50,92 % | -40,71 % |

El resultado de 72,48 % en k=128 es el mejor de la familia comprimida, pero sigue 19,15 puntos por debajo del profesor. Los demás rangos quedan cerca del azar (49-51 %), lo que indica que el healing solo funciona de forma fiable en ese punto concreto.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para el checkpoint comprimido (47 M parámetros, ~190 MB de pesos más activaciones); el repo ocupa 0,1 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobradamente suficiente; el autor evaluó en una RTX 3090 (24 GB) por comodidad, no por necesidad.
- Cabe en cualquier GPU consumer e incluso en CPU y dispositivos de gama baja.
- Opciones de despliegue: `transformers` + `neuralops` para reconstruir la topología comprimida; no hay pesos GGUF ni ONNX publicados, por lo que `llama.cpp`, Ollama o vLLM no son aplicables directamente sin conversión.
- Latencia y throughput: no disponibles en la información proporcionada. Por tamaño, la inferencia es del orden de milisegundos por batch en GPU consumer.

## Comparativa con modelos similares

| Modelo | Params | Contexto | SST-2 Acc | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| `tahamajs/bert-comp-cur-compressor-sst2` (k=128) | 47,0 M | 512 | 72,48 % | MIT | Hugging Face + NeuralOps |
| `google-bert/bert-base-uncased` (teacher) | 109,5 M | 512 | 91,63 % | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66,9 M | 512 | ~91 % (referencia pública) | Apache 2.0 | Hugging Face |
| `textattack/bert-base-uncased-SST-2` | 109,5 M | 512 | ~92 % (referencia pública) | Apache 2.0 | Hugging Face |

La comparación es desfavorable en precisión: el checkpoint comprimido pierde ~19 puntos frente al profesor y frente a DistilBERT, que con 67 M parámetros mantiene la precisión del profesor. Su interés es metodológico (demostrar el pipeline CURCompressor + LoRA healing), no competitivo.

## Limitaciones y advertencias

- Precisión muy inferior al profesor (72,48 % frente a 91,63 %), lo que lo hace inadecuado para producción real en clasificación de sentimiento.
- El healing con LoRA no es estable entre rangos: en k=256 y k=64 empeora el resultado zero-shot, lo que sugiere que el proceso de recuperación no está bien calibrado.
- Requiere reconstruir la topología comprimida con la librería `neuralops` antes de cargar el state dict; no es un checkpoint plug-and-play con `transformers` estándar.
- Solo inglés y solo la distribución de SST-2; no se ha evaluado en otros dominios ni tareas.
- Riesgo de alucinación no aplica en sentido estricto (es un clasificador), pero sí de predicciones erróneas sistemáticas por la degradación de representaciones internas.
- Sesgos heredados de BERT-Base y de SST-2 (reseñas de películas), no evaluados por el autor.
- Licencia MIT permisiva para uso comercial, pero el modelo base BERT-Base es Apache 2.0 y la librería NeuralOps tiene su propia licencia en GitHub; conviene revisar ambas.
- Los resultados de benchmarks están marcados como `verified: false`; no han sido validados de forma independiente.
- El repo tiene 106 descargas y 0 likes, lo que indica escasa adopción y validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-cur-compressor-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Librería NeuralOps (GitHub): https://github.com/tahamajs/NeuralOps
- Implementación de CURCompressor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/low_rank/cur_compressor.py
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
