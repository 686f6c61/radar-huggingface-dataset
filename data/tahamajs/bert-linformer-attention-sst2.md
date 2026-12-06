# tahamajs/bert-linformer-attention-sst2

## Resumen

`tahamajs/bert-linformer-attention-sst2` es un checkpoint de clasificación de sentimiento en inglés construido sobre `google-bert/bert-base-uncased` (110 M de parámetros) en el que se han sustituido los bloques de atención softmax cuadrática de las 12 capas del transformer por el mecanismo `linformer_attention` de la librería NeuralOps. El objetivo es demostrar que es posible reducir la complejidad operativa de la atención de O(N²) a O(N) o O(N log N) manteniendo una precisión razonable en una tarea GLUE, en este caso SST-2 (análisis de sentimiento binario).

El modelo se ha destilado mediante el protocolo *Cached Representation Distillation* de NeuralOps, que alinea representaciones offline contra el profesor `bert-base-uncased` sin necesidad de mantenerlo en VRAM durante el entrenamiento. El resultado es un estudiante que pasa de un 50,92 % de accuracy (antes de la destilación, esencialmente azar) a un 84,29 % tras 232 pasos de optimización, frente al 91,63 % del profesor original.

Es relevante ahora porque forma parte de un zoo de atenciones subcuadráticas publicadas como pesos modulares: el repositorio solo contiene los pesos de atención y la cabeza de clasificación en FP16 (~55 MB), y el código remoto reconstruye la base BERT congelada al vuelo. Es una pieza de investigación reproducible sobre eficiencia atencional, no un modelo listo para producción general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base con atención Linformer en las 12 capas |
| Parámetros totales | 110 M (base BERT); pesos publicados: solo atención + cabeza de clasificación (~55 MB en FP16) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de BERT-base, típicamente 512 tokens) |
| Tipos de cuantización | FP16 (pesos publicados); no se documentan otras |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (FP16) + código remoto `modeling_neuralops_bert.py` |
| Librería | `neuralops` (con compatibilidad vía `trust_remote_code=True` en Transformers) |
| Tarea | `text-classification` (SST-2, binaria) |
| Modelo base | `google-bert/bert-base-uncased` |

## Arquitectura y entrenamiento

La arquitectura subyacente es un BERT-base estándar (12 capas, 768 de dimensión oculta, 12 cabezas), pero cada bloque de self-attention softmax se reemplaza por `linformer_attention`, que proyecta las claves y los valores a una dimensión reducida fija para lograr una complejidad efectiva lineal o cuasi-lineal en la longitud de secuencia. Los pesos de la base BERT permanecen congelados; solo se entrenan los parámetros de atención y la cabeza de clasificación, que se serializan de forma modular en `attention_weights.safetensors` (~55 MB en FP16).

El entrenamiento sigue el protocolo *Cached Representation Distillation* de NeuralOps en dos etapas: primero una alineación de subespacio oculto contra las representaciones cacheadas del profesor, y después una combinación de KL sobre logits y entropía cruzada sobre la tarea. Se ejecutó en una NVIDIA RTX 3090 (24 GB) durante 52,9 s, con 232 pasos de optimización, throughput efectivo de 35.901,1 tokens/s y un pico de VRAM de 7.652 MB. La destilación se realizó sobre la partición de validación de SST-2 (872 muestras binarias), lo que conviene tener en cuenta al interpretar las métricas.

## Capacidades

- Clasificación binaria de sentimiento (positivo/negativo) en inglés sobre textos cortos tipo SST-2.
- Inferencia con atención subcuadrática: coste de memoria y cómputo reducido frente a BERT-base en secuencias largas.
- Carga modular: solo se descargan los pesos de atención y la cabeza, reconstruyendo la base BERT congelada desde `bert-base-uncased`.
- Integración con la API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`) y con `AutoModelForSequenceClassification` de Transformers mediante `trust_remote_code=True`.
- No soporta tool calling, agentes, generación de texto libre, matemáticas, visión ni audio: es un clasificador, no un modelo generativo.
- Capacidad multilingüe: no disponible; solo inglés.

## Casos de uso

- Análisis de sentimiento en reseñas de producto en inglés: clasificación binaria rápida de opiniones cortas con un modelo de 110 M de parámetros que cabe en cualquier GPU consumer.
- Filtrado de comentarios en pipelines de moderación: usar la salida positiva/negativa como señal previa antes de modelos más caros, aprovechando el bajo coste de inferencia de la atención Linformer.
- Investigación sobre eficiencia atencional: servir como punto de partida reproducible para comparar `linformer_attention` con otras variantes del zoo (Performer, Linear Attention, etc.) sobre la misma base BERT.
- Docencia y experimentación con destilación: el protocolo de destilación cacheada y los scripts de NeuralOps permiten reproducir el experimento en una única RTX 3090 en menos de un minuto de cómputo.
- Benchmarking de complejidad subcuadrática: medir latencia y memoria frente a BERT-base en secuencias de 128, 256 y 512 tokens para cuantificar la ganancia real de la atención O(N).
- Base para fine-tuning ligero en dominios específicos (por ejemplo, sentimiento financiero o de atención al cliente en inglés) cuando se quiera partir de un encoder con atención lineal ya destilada.
- Evaluación comparativa de checkpoints modulares: validar el flujo de `attention_weights.safetensors` + código remoto frente al despliegue tradicional de un modelo completo.

## Benchmarks y rendimiento

Evaluación sobre la partición de validación de GLUE SST-2 (872 muestras binarias), según la model card:

| Métrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD | Estudiante post-KD | Delta |
|---|---|---|---|---|
| Accuracy SST-2 | 91,63 % | 50,92 % | 84,29 % | +33,37 pp |
| Cross-entropy de validación | 0,2428 | no calibrada | 0,4582 | convergido |
| Throughput de entrenamiento | — | — | 35.901,1 tokens/s | — |
| Pasos de optimización | — | — | 232 | — |
| Pico de VRAM | — | — | 7.652 MB | — |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 1-2 GB en FP16 para el modelo completo (base BERT 110 M + pesos de atención), dado que el pico de entrenamiento fue de 7.652 MB incluyendo estados del optimizador y caché de representaciones.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el entrenamiento se validó en una RTX 3090 de 24 GB, pero la inferencia cabe holgadamente en RTX 3060, RTX 4060, T4, L4 o superiores.
- Cabe en GPU consumer: sí, en todas las GPU modernas con 4 GB o más.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras de inferencia; solo el throughput de entrenamiento (35.901,1 tokens/s en RTX 3090).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Accuracy SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-linformer-attention-sst2` | 110 M (atención + cabeza publicadas) | no disponible | 84,29 % | MIT | Hugging Face (neuralops) |
| `google-bert/bert-base-uncased` (profesor) | 110 M | 512 | 91,63 % | Apache 2.0 | Hugging Face (transformers) |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 | ~91 % (referencia pública) | Apache 2.0 | Hugging Face (transformers) |
| Otras variantes del NeuralOps Attention Zoo | 110 M | no disponible | no disponible | MIT | Hugging Face (neuralops) |

La comparativa se limita a lo documentado en la model card; no se dispone de métricas de latencia ni de memoria para el resto de variantes del zoo.

## Limitaciones y advertencias

- Precisión notablemente inferior al profesor: 84,29 % frente a 91,63 % en SST-2, una caída de 7,34 puntos porcentuales que puede ser inaceptable en producción.
- Entrenamiento y evaluación sobre la misma partición de validación de SST-2 (872 muestras), lo que puede inflar la métrica reportada; no se documenta una evaluación en test.
- Solo inglés: no soporta otros idiomas ni tareas distintas de la clasificación binaria de sentimiento.
- No es un modelo generativo: no sirve para chat, código, matemáticas ni razonamiento multi-paso.
- Requiere `trust_remote_code=True` y la librería `neuralops`, lo que añade dependencia de código remoto y reduce la portabilidad frente a un checkpoint estándar de Transformers.
- Los pesos publicados son solo de atención y cabeza; sin acceso a `bert-base-uncased` no se puede reconstruir el modelo completo.
- Riesgo de alucinación no aplica en sentido estricto (es un clasificador), pero sí de calibración deficiente: la cross-entropy post-KD (0,4582) es casi el doble que la del profesor (0,2428), lo que sugiere probabilidades menos fiables.
- Licencia MIT permisiva para uso comercial, pero conviene verificar la licencia del modelo base `bert-base-uncased` (Apache 2.0) al redistribuir.
- Sin datos de sesgo, robustez adversarial ni evaluación fuera de dominio; no recomendable como componente crítico sin validación adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-linformer-attention-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE / SST-2: https://huggingface.co/datasets/glue
