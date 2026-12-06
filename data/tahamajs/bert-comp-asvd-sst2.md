# tahamajs/bert-comp-asvd-sst2

## Resumen

`tahamajs/bert-comp-asvd-sst2` es un checkpoint comprimido de `google-bert/bert-base-uncased` afinado para análisis de sentimiento en GLUE SST-2, generado con la librería NeuralOps del mismo autor. La compresión se realiza mediante el motor `ASVDCompressor` (familia SVD con hooks de compresión de caché KV y formato de E/S `compressed_tensors`) a un rango seleccionado por Pareto de `k=256`, lo que reduce el número de parámetros un 8,61 % (de 109.483.778 a 100.058.882) y ofrece una ratio de compresión física de 1,094x.

El modelo parte del BERT-base estándar (12 capas, dimensión oculta D=768) y conserva su cabecera de clasificación binaria de sentimiento. El checkpoint serializado corresponde al rango `k=256` sin recuperación LoRA aplicada; en la evaluación multi-rango del autor, este rango es el único que mantiene una precisión cercana al profesor (90,14 % frente a 91,63 % de referencia), mientras que rangos más agresivos degradan severamente la calidad.

Su relevancia es principalmente metodológica: sirve como referencia reproducible de compresión ASVD sobre un transformer encoder pequeño, con telemetría completa de los rangos evaluados (256, 128, 64 y 32) y artefactos de reconstrucción e inferencia. No es un modelo de propósito general ni un modelo generativo: es un clasificador de sentimiento en inglés con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder, 12 capas, D=768), con compresión ASVD (familia SVD) |
| Parametros totales | 100.058.882 (comprimido); base original 109.483.778 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (BERT-base original: 512 tokens; no confirmado para este checkpoint) |
| Tipos de cuantizacion | No disponible (el checkpoint usa factores de bajo rango y formato `compressed_tensors`; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado), `config.json`, `compression_summary.json`, tokenizer BERT estándar |
| Rango de compresión | k=256 (ratio físico 1,094x, −8,61 % parámetros) |
| Librería | `neuralops` |
| Tamaño del repo | 0,2 GB |
| Pesos (tamaño) | 191,0 MB |

## Arquitectura y entrenamiento

La arquitectura base es BERT-base uncased: un transformer encoder de 12 capas con dimensión oculta 768, entrenado originalmente con objetivos de masked language modeling y next sentence prediction. Sobre esa base se realizó un fine-tuning supervisado para clasificación binaria de sentimiento en GLUE SST-2, y posteriormente se aplicó compresión ASVD (Activation-aware SVD) que descompone matrices de pesos en factores de bajo rango preservando las direcciones de activación más relevantes.

El pipeline de NeuralOps evalúa varios rangos (`k=256, 128, 64, 32`) sobre el split de validación de SST-2 (872 muestras) en una NVIDIA GeForce RTX 3090. Cuando la compresión zero-shot cae más de 2,0 puntos y la reducción supera 1,10x, se aplica un "healing" con LoRA de rango r=8, 50 pasos y lr=2e-4 en un presupuesto de 45 segundos. En el rango `k=256` no se aplicó recuperación LoRA (el resultado zero-shot ya era aceptable); en rangos más agresivos el healing LoRA empeoró la precisión en la mayoría de los casos, lo que sugiere inestabilidad del procedimiento a alta compresión. No se documentan detalles adicionales sobre el dataset de entrenamiento más allá de GLUE SST-2, ni sobre el uso de RLHF/DPO (no aplicable a un clasificador).

## Capacidades

- Clasificación binaria de sentimiento (positivo/negativo) en inglés sobre texto de una sola frase o párrafo corto.
- Inferencia de baja latencia por su tamaño reducido (~100 M parámetros) y arquitectura encoder.
- Integración con el ecosistema NeuralOps para reconstrucción del grafo comprimido y carga de pesos.
- Carga directa mediante `load_surgeried_model` del Hub de NeuralOps.
- No soporta generación de texto, razonamiento multi-paso, tool calling, agentes, visión, audio ni modo "thinking" (etiquetas think no aplicables).
- Capacidad multilingüe: limitada al inglés; el tokenizador es el de `bert-base-uncased`.

## Casos de uso

- Análisis de sentimiento en reseñas de producto: clasificación rápida de opiniones en inglés con un modelo de 100 M de parámetros desplegable en CPU o GPU de gama baja.
- Moderación de comentarios: filtrado automático de mensajes negativos en foros o secciones de comentarios en inglés, aprovechando la baja huella de memoria (191 MB en pesos).
- Enriquecimiento de pipelines de datos: etiquetado de sentimiento a gran escala sobre corpus en inglés, con throughput alto por el tamaño reducido del modelo.
- Investigación en compresión de modelos: banco de pruebas reproducible para comparar ASVD frente a otras técnicas (podado, cuantización, destilación) sobre un encoder estándar.
- Docencia y experimentación: ejemplo didáctico de cómo comprimir y "curar" un BERT fine-tuneado con telemetría completa de rangos y métricas.
- Prototipado de clasificadores en entornos con restricciones de memoria: despliegue en dispositivos edge o contenedores pequeños donde un BERT-base completo no cabría.
- Baseline en sistemas de análisis de opinión: punto de partida para comparar modelos más grandes o específicos de dominio en tareas de sentimiento en inglés.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados de forma independiente; `verified: false` en el model-index).

| Modelo / rango | Ratio físico | Params (reducción) | SST-2 zero-shot | SST-2 healed | Paridad vs profesor (91,63 %) |
|---|---:|---:|---:|---:|---:|
| Profesor (BERT-base) | 1,00x | 109.483.778 | 91,63 % | — | — |
| **k=256 (checkpoint publicado)** | 1,09x | 100.058.882 (−8,6 %) | 90,14 % | 90,14 % | −1,49 % |
| k=128 | 1,21x | 90.615.554 (−17,2 %) | 84,98 % | 69,95 % (LoRA) | −21,68 % |
| k=64 | 1,27x | 85.893.890 (−21,5 %) | 71,79 % | 49,08 % (LoRA) | −42,55 % |
| k=32 | 1,31x | 83.533.058 (−23,7 %) | 47,82 % | 50,92 % (LoRA) | −40,71 % |

Evaluación realizada sobre el split de validación de GLUE SST-2 (872 muestras) en una RTX 3090. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que el modelo es un clasificador específico de tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (191 MB de pesos más activaciones y tokenizador); holgadamente por debajo de 2 GB en cualquier configuración práctica.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) o incluso CPU para lotes pequeños; el autor evaluó en RTX 3090 (24 GB) por comodidad, no por necesidad.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU; no requiere aceleradores de datacenter (A100/H100) para inferencia.
- Opciones de despliegue: `transformers` + `neuralops` (reconstrucción del grafo comprimido y carga del state dict), API del Hub de NeuralOps (`load_surgeried_model`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; al no haber pesos GGUF, llama.cpp/Ollama no son directamente aplicables sin conversión.
- Latencia y throughput: no disponibles de forma explícita; por el tamaño del modelo se espera latencia de milisegundos por frase en GPU y decenas de milisegundos en CPU, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Params | Contexto | SST-2 (val) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| **bert-comp-asvd-sst2 (k=256)** | 100,06 M | No disponible | 90,14 % | MIT | Hugging Face (NeuralOps) |
| google-bert/bert-base-uncased (profesor SST-2) | 109,48 M | 512 | 91,63 % | Apache 2.0 | Hugging Face |
| DistilBERT-base SST-2 (referencia típica) | ~66 M | 512 | ~91-92 % (según checkpoint) | Apache 2.0 | Hugging Face |
| RoBERTa-base SST-2 (referencia típica) | ~125 M | 512 | ~94-95 % (según checkpoint) | MIT | Hugging Face |

Nota: los valores de DistilBERT y RoBERTa son referencias habituales de la comunidad y no se han extraído de la información proporcionada; se incluyen solo como orientación cualitativa. La comparación rigurosa debe hacerse contra el profesor BERT-base, único dato verificado en la model card.

## Limitaciones y advertencias

- Modelo específico de tarea: solo clasificación binaria de sentimiento en inglés; no genera texto ni razona.
- Precisión inferior al profesor en 1,49 puntos (90,14 % frente a 91,63 %); aceptable para muchas aplicaciones, pero no para entornos donde cada décima cuenta.
- La compresión a rangos más agresivos (k≤128) degrada gravemente la calidad y el healing LoRA no recupera el rendimiento, lo que indica que el checkpoint publicado es el único rango recomendable.
- Sesgos heredados de BERT-base uncased y del dataset SST-2 (dominio de reseñas de películas, inglés estadounidense); puede fallar en otros dominios o registros.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de clasificaciones erróneas en textos ambiguos, sarcásticos o fuera de dominio.
- Licencia MIT permite uso comercial, pero el modelo base BERT tiene licencia Apache 2.0; conviene revisar la compatibilidad y atribución.
- Requiere la librería `neuralops` para reconstruir la topología comprimida antes de cargar el state dict; no es un checkpoint estándar de `transformers` cargable directamente sin ese paso.
- Sin datos publicados sobre robustez ante adversarial examples, calibración de probabilidades ni evaluación fuera de SST-2.
- El model-index marca el resultado como `verified: false`; no hay validación independiente de las métricas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-asvd-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación del compresor ASVD: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/svd/asvd_compressor.py
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
