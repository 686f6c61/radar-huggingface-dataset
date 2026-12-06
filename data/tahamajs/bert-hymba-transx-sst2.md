# tahamajs/bert-hymba-transx-sst2

## Resumen

`tahamajs/bert-hymba-transx-sst2` es un checkpoint de clasificación de sentimiento derivado de `google-bert/bert-base-uncased` en el que las doce capas de atención softmax cuadrática del transformer original se han sustituido por el mecanismo `hymba_transx` de la librería NeuralOps, con complejidad efectiva subcuadrática (O(N) u O(N log N) frente a O(N²)). Lo desarrolla Taha Majlesi dentro del proyecto NeuralOps, un "attention zoo" que publica variantes de atención subcuadrática sobre arquitecturas BERT preentrenadas, evaluadas sobre GLUE. El modelo está afinado y destilado específicamente para la tarea SST-2 (clasificación binaria de sentimiento en inglés).

Su relevancia es doble: por un lado, demuestra empíricamente que se puede sustituir la atención cuadrática de un BERT-Base por un mecanismo alternativo y recuperar (incluso superar ligeramente) la precisión del profesor original en SST-2 (92,09 % frente a 91,63 %); por otro, introduce un protocolo de serialización modular que publica únicamente los pesos de atención y la cabeza de clasificación en FP16 (~55 MB), reconstruyendo el resto del modelo base congelado en tiempo de carga. El repositorio ocupa 0,6 GB e incluye código remoto (`trust_remote_code=True`).

No es un modelo generativo ni un LLM: es un encoder BERT-Base de 110 M de parámetros para clasificación de secuencias, con licencia MIT y soporte exclusivo de inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-Base con atención `hymba_transx` (subcuadrática, O(N) / O(N log N)) en las 12 capas |
| Parametros totales | 110 M (BERT-Base); el checkpoint publicado contiene solo pesos de atención y cabeza de clasificación (~55 MB en FP16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de BERT-Base, típicamente 512 tokens; no confirmado en la model card) |
| Tipos de cuantizacion | FP16 (formato de publicación); no se documentan otras cuantizaciones |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (FP16, solo atención + cabeza), con shim de código remoto `modeling_neuralops_bert.py` |
| Tarea | Clasificación de secuencias (SST-2, binaria) |
| Modelo base | `google-bert/bert-base-uncased` |
| Librería | `neuralops` |
| Hardware de entrenamiento | NVIDIA GeForce RTX 3090 24 GB |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` (12 capas, 110 M de parámetros, vocabulario WordPiece en minúsculas) y reemplaza en todas las capas el bloque de multi-head attention softmax por el mecanismo `hymba_transx`, que según la model card ofrece complejidad operativa efectiva lineal o cuasi-lineal. El resto de la arquitectura (embeddings, feed-forward, normalizaciones) se mantiene congelado y se inicializa desde el modelo base en el momento de la carga, por lo que el checkpoint distribuido contiene exclusivamente los parámetros de atención entrenados y la cabeza de clasificación.

El entrenamiento sigue el "NeuralOps Cached Representation Distillation Protocol": una destilación en dos etapas (alineamiento de representaciones ocultas en subespacio, seguida de KL sobre logits más entropía cruzada de la tarea) con caché offline de las representaciones del profesor, lo que elimina la necesidad de mantener el profesor en VRAM. La ejecución física se realizó en una RTX 3090 (24 GB), con 124 pasos de optimización, 50,4 s de duración total, throughput de 20 144,7 tokens/s y un pico de VRAM de 11 964 MB. El dataset de evaluación y ajuste es GLUE SST-2.

## Capacidades

- Clasificación binaria de sentimiento (positivo/negativo) sobre texto en inglés, tarea SST-2.
- Clasificación de secuencias genérica vía `AutoModelForSequenceClassification` con `trust_remote_code=True`.
- Carga modular a través de la API `neuralops.hub.bert_zoo.load_pretrained_bert` y `neuralops.hub.load_surgeried_model`.
- Inferencia estándar en PyTorch/Transformers sin necesidad de kernels personalizados documentados.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso.
- No soporta visión, audio ni modalidades adicionales.
- Multilingüismo: no; únicamente inglés.

## Casos de uso

- Análisis de sentimiento de reseñas de producto en inglés: el modelo clasifica cada reseña como positiva o negativa con una precisión reportada del 92,09 % en SST-2, adecuado para pipelines de moderación o analítica de opinión a escala.
- Monitorización de reputación en redes sociales: clasificación por lotes de menciones y comentarios en inglés para agregar tendencias de sentimiento por marca o producto.
- Filtrado previo en pipelines de datos: etiquetado automático de grandes volúmenes de texto para construir datasets de sentimiento o para enrutar casos hacia revisores humanos.
- Investigación en eficiencia de atención: el checkpoint sirve como referencia reproducible para comparar mecanismos subcuadráticos frente a atención softmax estándar en tareas GLUE, gracias a la serialización modular de solo atención.
- Baseline ligero en producción con requisitos de memoria mínimos: al publicar solo ~55 MB de pesos de atención, el despliegue en CPU o GPU de gama baja es viable con una huella reducida.
- Evaluación comparativa de destilación: útil como estudiante destilado en experimentos de knowledge distillation con protocolos de caché offline, replicando el setup de dos etapas descrito.
- Clasificación de tickets de soporte en inglés: etiquetado de urgencia o tono (positivo/negativo) como paso previo a un sistema de enrutamiento.

## Benchmarks y rendimiento

Evaluación sobre el split de validación de GLUE SST-2 (872 muestras binarias):

| Métrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`hymba_transx`) | Modelo destilado | Delta |
|---|---|---|---|---|
| Accuracy SST-2 | 91,63 % | 91,40 % | 92,09 % | +0,69 % |
| Entropía cruzada de validación | 0,2428 | no calibrada | 0,2843 | convergida |

Telemetría de entrenamiento (RTX 3090, clúster Sharif HPC): 124 pasos, 50,4 s, 20 144,7 tokens/s, pico de VRAM 11 964 MB.

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint distribuido ocupa ~55 MB en FP16; el modelo completo reconstruido (BERT-Base 110 M + atención) requiere aproximadamente 0,5-1 GB en FP16, incluyendo activaciones para batches pequeños.
- GPU recomendadas: cualquier GPU con ≥2 GB de VRAM es suficiente; el entrenamiento se realizó en una RTX 3090 de 24 GB, pero la inferencia cabe holgadamente en GTX 1650, RTX 3060, RTX 4090, A100 o H100.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en CPU para lotes pequeños.
- Opciones de despliegue: PyTorch + Transformers con `trust_remote_code=True`; la API `neuralops.hub`. No se documenta soporte explícito para vLLM, llama.cpp, Ollama ni TGI (son frameworks orientados a modelos generativos y este es un encoder de clasificación).
- Latencia y throughput: no se publican cifras de inferencia; el throughput de 20 144,7 tokens/s corresponde al entrenamiento, no a la inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SST-2 (accuracy) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-hymba-transx-sst2` | 110 M (solo atención publicada, ~55 MB) | no disponible (heredado de BERT-Base) | 92,09 % | MIT | Hugging Face + NeuralOps |
| `google-bert/bert-base-uncased` (profesor) | 110 M | 512 tokens | 91,63 % (referencia del autor) | Apache 2.0 | Hugging Face |
| `textattack/bert-base-uncased-SST-2` | 110 M | 512 tokens | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 tokens | no disponible en esta ficha | Apache 2.0 | Hugging Face |

La comparación se limita al modelo profesor por falta de datos verificables de los otros checkpoints en la información proporcionada; no se dispone de cifras de benchmarks de los competidores en este contexto.

## Limitaciones y advertencias

- Solo inglés: no se ha entrenado ni evaluado en otros idiomas, por lo que su uso en castellano u otras lenguas no está respaldado.
- Dominio restringido: afinado exclusivamente en SST-2 (reseñas de cine); el rendimiento puede degradarse en otros dominios (tickets técnicos, redes sociales, texto legal).
- Requiere `trust_remote_code=True`: la carga ejecuta código remoto del autor (`modeling_neuralops_bert.py`), lo que implica un riesgo de seguridad que debe auditarse antes de usarlo en producción.
- Dependencia de la librería `neuralops`: el checkpoint no es autocontenido; la reconstrucción del modelo base y la aplicación de los pesos de atención dependen de la API y el shim del autor.
- Riesgo de alucinación: bajo en el sentido generativo (no genera texto), pero la clasificación puede ser errónea en entradas ambiguas, sarcásticas o fuera de distribución.
- Sesgos: heredados de `bert-base-uncased` y del corpus SST-2; no se documentan análisis de sesgo ni evaluaciones de robustez.
- Sin datos de calibración fiables: la entropía cruzada post-destilación (0,2843) es superior a la del profesor (0,2428), lo que sugiere una calibración de probabilidades peor pese a la mayor accuracy.
- Licencia MIT: permite uso comercial, pero conviene verificar que el modelo base `bert-base-uncased` (Apache 2.0) y el código remoto mantienen compatibilidad.
- Contexto máximo no confirmado: la model card no especifica la longitud de secuencia soportada; asumir 512 tokens por herencia de BERT-Base es una suposición, no un dato verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-hymba-transx-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE / SST-2: https://huggingface.co/datasets/glue
