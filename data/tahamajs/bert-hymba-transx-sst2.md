# tahamajs/bert-hymba-transx-sst2

## Resumen

`tahamajs/bert-hymba-transx-sst2` es un checkpoint de clasificación de sentimiento en inglés derivado de `bert-base-uncased` (110 M de parámetros) en el que los bloques de atención softmax cuadrática de las 12 capas del transformer se han sustituido por el mecanismo `hymba_transx` de la librería NeuralOps, de complejidad subcuadrática ($O(N)$ o $O(N \log N)$). Lo publica Taha Majlesi (Hoosha AI) dentro del proyecto *Attention Zoo*, un conjunto de modelos BERT preentrenados con mecanismos de atención alternativos evaluados sobre GLUE.

El modelo está ajustado y destilado específicamente para la tarea SST-2 (clasificación binaria de sentimiento) mediante el protocolo *NeuralOps Cached Representation Distillation*, que alinea representaciones del profesor `bert-base-uncased` sin mantenerlo en VRAM durante el entrenamiento. Según la model card, alcanza un 92,09 % de accuracy en la partición de validación de SST-2 (872 muestras), frente al 91,63 % del profesor, con un entrenamiento de 124 pasos y 50,4 s sobre una RTX 3090.

Su relevancia es fundamentalmente metodológica: demuestra que es posible sustituir la atención cuadrática de BERT por un mecanismo subcuadrático y recuperar (o superar ligeramente) la precisión del profesor en una tarea GLUE con un coste de entrenamiento muy bajo, distribuyendo además solo los pesos de atención y la cabeza de clasificación (~55 MB en FP16) en lugar del modelo completo.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer BERT-base (12 capas) con atención `hymba_transx` subcuadrática en todas las capas |
| Parámetros totales | 110 M (base `bert-base-uncased`); el repo solo almacena los parámetros de atención y la cabeza de clasificación |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de BERT-base; no se especifica en la model card) |
| Tipos de cuantización | No disponible (pesos distribuidos en FP16; no se documentan cuantizaciones GGUF/INT8) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`, FP16, ~55 MB) con código remoto `modeling_neuralops_bert.py` |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` y reemplaza la atención multi-cabeza estándar ($O(N^2)$) por el mecanismo `hymba_transx`, que según la model card ofrece una complejidad operativa efectiva de $O(N)$ o $O(N \log N)$. La serialización es modular: el repositorio guarda únicamente los pesos de atención ajustados y la cabeza de clasificación en FP16 (~55 MB), y el *shim* de código remoto inicializa los pesos congelados del BERT base desde `bert-base-uncased` y aplica encima los parámetros destilados. El tamaño total del repo es de 0,6 GB.

El entrenamiento sigue el protocolo *NeuralOps Cached Representation Distillation* en dos etapas: (1) alineación de subespacios ocultos y (2) KL sobre logits más entropía cruzada de la tarea. Se ejecutó en un clúster HPC (Sharif HPC Cluster) sobre una NVIDIA GeForce RTX 3090 de 24 GB, con 124 pasos de optimización, 50,4 s de duración, throughput efectivo de 20 144,7 tokens/s y un pico de VRAM de 11 964 MB, sin asignación de VRAM para el profesor gracias al almacenamiento en caché offline de representaciones. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset más allá de GLUE/SST-2 ni si hubo RLHF o DPO.

## Capacidades

- Clasificación binaria de sentimiento en inglés (etiquetas 0 = negativo, 1 = positivo) sobre la tarea SST-2.
- Extracción de representaciones mediante el backbone BERT con atención subcuadrática `hymba_transx`.
- Inferencia con `AutoModelForSequenceClassification` de Hugging Face Transformers usando `trust_remote_code=True`.
- Carga modular mediante la API `neuralops.hub.bert_zoo.load_pretrained_bert` y `neuralops.hub.load_surgeried_model`.
- Escalado subcuadrático de la atención, relevante para secuencias largas (aunque no se documenta la longitud de contexto efectiva).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni modo *thinking* (etiquetas think).

## Casos de uso

- Análisis de sentimiento de reseñas de producto o comentarios de usuarios en inglés: el modelo está ajustado específicamente a SST-2 y devuelve una etiqueta binaria por secuencia, adecuado para pipelines de moderación o monitorización de opinión.
- Clasificación de tickets de soporte por tono (cliente satisfecho frente a insatisfecho): puede integrarse como primer filtro en un sistema de enrutamiento para priorizar conversaciones negativas.
- Monitorización de redes sociales en tiempo real: el bajo coste de inferencia (base de 110 M con atención subcuadrática) permite procesar volúmenes altos de textos cortos en CPU o GPU consumer.
- Evaluación comparativa de mecanismos de atención: sirve como referencia reproducible en estudios sobre atención subcuadrática frente a softmax cuadrática en tareas GLUE.
- Destilación y ajuste fino eficiente: al distribuir solo los pesos de atención (~55 MB), es un punto de partida ligero para experimentar con el protocolo de destilación de NeuralOps sobre otras tareas.
- Investigación en eficiencia computacional: permite medir el impacto de `hymba_transx` en latencia y memoria frente a BERT-base estándar en entornos con restricciones de recursos.
- Componente de un clasificador de dos etapas: usar el modelo como extractor de características congelado y añadir una cabeza específica para una tarea de clasificación propia en inglés.

## Benchmarks y rendimiento

Evaluación sobre la partición de validación de GLUE SST-2 (872 muestras binarias):

| Métrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`hymba_transx`) | Modelo destilado | Delta |
|---|---|---|---|---|
| Accuracy SST-2 | 91,63 % | 91,40 % | 92,09 % | +0,69 % |
| Entropía cruzada de validación | 0,2428 | No calibrado | 0,2843 | Convergido |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo completo reconstruido ocupa aproximadamente 110 M de parámetros en FP16 (~220 MB de pesos) más activaciones; el repositorio descarga solo ~55 MB de pesos de atención.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre es suficiente para inferencia en FP16; el entrenamiento documentado se realizó en una RTX 3090 de 24 GB con un pico de 11 964 MB.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso en CPU para lotes pequeños.
- Opciones de despliegue: Hugging Face Transformers con `trust_remote_code=True` y la librería `neuralops`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras de inferencia; el entrenamiento reportó 20 144,7 tokens/s en una RTX 3090.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Accuracy SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-hymba-transx-sst2` | 110 M (base) | No disponible | 92,09 % (validación) | MIT | Hugging Face, requiere `trust_remote_code` |
| `bert-base-uncased` (profesor) | 110 M | 512 tokens (estándar BERT) | 91,63 % (validación, según la model card) | Apache 2.0 | Hugging Face |
| `textattack/bert-base-uncased-SST-2` | 110 M | 512 tokens | No disponible en la información proporcionada | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 tokens | No disponible en la información proporcionada | Apache 2.0 | Hugging Face |

La comparativa se limita a los datos disponibles; no se han encontrado en la información proporcionada resultados de benchmarks de los modelos alternativos para contrastar directamente.

## Limitaciones y advertencias

- El modelo está ajustado exclusivamente a SST-2 (clasificación binaria de sentimiento en inglés); no es un modelo de propósito general ni genera texto.
- Solo soporta inglés; no se ha evaluado su comportamiento en otros idiomas.
- Riesgo de alucinación no aplica directamente al ser un clasificador, pero sí existe riesgo de clasificaciones erróneas en dominios distintos al de reseñas (por ejemplo, sarcasmo o jerga).
- La atención subcuadrática `hymba_transx` es una modificación no estándar: requiere `trust_remote_code=True` y la librería `neuralops`, lo que añade dependencias y superficie de confianza en código remoto.
- El repositorio no contiene los pesos completos de BERT: la carga depende de descargar `bert-base-uncased` por separado, lo que puede fallar en entornos sin acceso a Hugging Face Hub.
- La licencia MIT del checkpoint no exime de respetar la licencia Apache 2.0 del modelo base `bert-base-uncased`.
- No se documenta la longitud de contexto efectiva tras el cambio de mecanismo de atención; comportamientos con secuencias largas no están verificados.
- El modelo tiene 38 descargas y 0 likes en Hugging Face, lo que indica una validación comunitaria muy limitada; conviene evaluarlo en el dominio objetivo antes de usarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-hymba-transx-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigación: https://hooshaai.substack.com/
- Cita alternativa del modelo: https://huggingface.co/Hooshaai/bert-hymba-transx-sst2
