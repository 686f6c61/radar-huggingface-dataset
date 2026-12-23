# tahamajs/bert-lsh-attention-sst2

## Resumen

`tahamajs/bert-lsh-attention-sst2` es un checkpoint de clasificación de secuencias en inglés derivado de `google-bert/bert-base-uncased` (110 M de parámetros), en el que los bloques de atención softmax cuadrática de las 12 capas del transformer se han sustituido por el mecanismo `lsh_attention` (atención por hashing sensible a la localidad) de la librería NeuralOps. El objetivo del autor es demostrar que es posible reemplazar la atención cuadrática O(N²) por una alternativa subcuadrática O(N) u O(N log N) manteniendo un rendimiento razonable en tareas de comprensión de lenguaje.

El modelo se ha destilado con el protocolo "Cached Representation Distillation" de NeuralOps sobre la tarea SST-2 del benchmark GLUE, partiendo de un estudiante pre-destilación con una precisión de 51,61 % y alcanzando un 79,13 % tras la destilación (frente al 91,63 % del profesor `bert-base-uncased`). El entrenamiento se ejecutó en una única NVIDIA RTX 3090 de 24 GB en 53,2 segundos y 91 pasos de optimización.

Su relevancia es fundamentalmente experimental: sirve como referencia reproducible para investigar mecanismos de atención eficientes en BERT, no como un modelo listo para producción. El repositorio publica únicamente los pesos de atención y la cabeza de clasificación en FP16 (`attention_weights.safetensors`, ~55 MB), y reconstruye los pesos base congelados de `bert-base-uncased` en tiempo de carga mediante código remoto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-Base (12 capas) con atención `lsh_attention` subcuadrática en lugar de softmax cuadrática |
| Parametros totales | 110 M (base BERT-Base); el repositorio solo almacena los pesos de atención y la cabeza de clasificación (~55 MB en FP16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de `bert-base-uncased`, típicamente 512 tokens; no se especifica en la model card) |
| Tipos de cuantizacion | No disponible (pesos publicados en FP16) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`, FP16, ~55 MB); requiere `trust_remote_code=True` o la API de NeuralOps |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` y sustituye la atención multi-cabeza estándar por `lsh_attention`, un mecanismo basado en hashing sensible a la localidad que reduce la complejidad operativa efectiva de O(N²) a O(N) u O(N log N). Los pesos base de BERT permanecen congelados y se inicializan desde el checkpoint original de Hugging Face; el repositorio solo distribuye los parámetros de atención entrenados y la cabeza de clasificación de SST-2, serializados en FP16.

El entrenamiento sigue el protocolo "NeuralOps Cached Representation Distillation", que evita asignar VRAM para el profesor cacheando offline las representaciones del mismo. Se ejecutó en dos etapas: alineación de subespacios ocultos (Stage 1) y combinación de KL sobre logits con entropía cruzada de la tarea (Stage 2). En total, 91 pasos de optimización, 53,2 segundos de entrenamiento y un throughput efectivo de 14.001,2 tokens/s sobre una RTX 3090 con un pico de VRAM de 23.021 MB. El estudiante pasó de un 51,61 % de precisión pre-destilación a un 79,13 % tras la destilación (+27,52 puntos), con una entropía cruzada de validación de 0,4690.

## Capacidades

- Clasificación binaria de sentimiento en inglés (tarea SST-2 de GLUE): salida de dos clases (0 = negativo, 1 = positivo).
- Clasificación de secuencias cortas y medias mediante `AutoModelForSequenceClassification` o la API de NeuralOps.
- Atención subcuadrática O(N) / O(N log N) que reduce el coste computacional frente a la atención softmax estándar en secuencias largas.
- Carga modular: los pesos de atención se aplican sobre los pesos base congelados de `bert-base-uncased` en tiempo de carga.
- No soporta generación de texto, tool calling, razonamiento multi-paso, visión, audio ni capacidades de agente: es exclusivamente un clasificador de secuencias.
- Capacidad multilingüe: no disponible (solo inglés).

## Casos de uso

- Análisis de sentimiento en reseñas de producto o comentarios de usuarios: el modelo clasifica textos cortos en inglés en dos clases (positivo/negativo) con una precisión del 79,13 % en SST-2, suficiente para tareas de filtrado o monitorización no crítica.
- Clasificación de tickets de soporte por polaridad: se puede usar para priorizar quejas negativas en colas de atención al cliente, integrado como paso de preprocesado en un pipeline de NLP.
- Investigación en mecanismos de atención eficientes: sirve como baseline reproducible para comparar `lsh_attention` frente a atención softmax estándar en BERT, gracias a que el código y los pesos están publicados bajo MIT.
- Experimentos de destilación con representaciones cacheadas: el protocolo NeuralOps puede reproducirse en una sola GPU consumer (RTX 3090) en menos de un minuto, lo que lo hace útil para docencia o prototipado académico.
- Benchmarking de librerías de atención subcuadrática: el checkpoint permite medir throughput y precisión de `lsh_attention` en una tarea estándar (GLUE SST-2) sin necesidad de reentrenar desde cero.
- Clasificación de comentarios en foros o redes sociales en inglés: uso como componente de moderación o análisis de opinión en aplicaciones donde no se requiere precisión de estado del arte.

## Benchmarks y rendimiento

Evaluación sobre el split de validación de GLUE SST-2 (872 muestras de clasificación binaria):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`lsh_attention`) | Modelo destilado |
|---|---:|---:|---:|
| Precision GLUE SST-2 | 91,63 % | 51,61 % | 79,13 % |
| Entropia cruzada de validacion | 0,2428 | No calibrada | 0,4690 |
| Delta de precision | — | — | +27,52 % |

Telemetría de entrenamiento (clúster HPC Sharif, RTX 3090 24 GB):

| Metrica | Valor |
|---|---|
| Duracion del entrenamiento | 53,2 s |
| Pasos de optimizacion | 91 |
| Throughput efectivo | 14.001,2 tokens/s |
| Pico de VRAM | 23.021 MB |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos de atención y la cabeza de clasificación ocupan ~55 MB en FP16; sumando los pesos base de `bert-base-uncased` (110 M de parámetros, ~440 MB en FP16), el modelo completo requiere aproximadamente 0,5-1 GB de VRAM en FP16, más overhead de activaciones.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente para inferencia; el entrenamiento se realizó en una NVIDIA RTX 3090 (24 GB) con un pico de 23.021 MB.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) para inferencia; para reproducir el entrenamiento de destilación se necesita al menos 24 GB de VRAM.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`, o la API de NeuralOps (`neuralops.hub.bert_zoo.load_pretrained_bert` y `neuralops.hub.load_surgeried_model`). No se mencionan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles para inferencia; el throughput de entrenamiento reportado es de 14.001,2 tokens/s en una RTX 3090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-lsh-attention-sst2` | 110 M (base) | No disponible | 79,13 % | MIT | Hugging Face (repo 0,4 GB, pesos de atención ~55 MB) |
| `google-bert/bert-base-uncased` (profesor) | 110 M | 512 tokens | 91,63 % | Apache 2.0 | Hugging Face |
| Modelos BERT ajustados en SST-2 (referencia general) | 110 M | 512 tokens | Típicamente >90 % | Apache 2.0 | Hugging Face |

La comparativa se limita al profesor original, ya que la información disponible no incluye otros modelos de atención subcuadrática comparables en SST-2. El modelo destilado queda 12,5 puntos por debajo del profesor en precisión, lo que refleja el coste de sustituir la atención softmax por `lsh_attention` en este checkpoint.

## Limitaciones y advertencias

- Precisión notablemente inferior al profesor: 79,13 % frente a 91,63 % en SST-2, con una entropía cruzada de validación casi el doble (0,4690 frente a 0,2428).
- Solo clasificación binaria de sentimiento en inglés: no es un modelo generativo ni multilingüe; no debe usarse fuera de la tarea SST-2 sin reentrenamiento.
- Requiere `trust_remote_code=True` o la librería NeuralOps para cargar los pesos de atención, lo que implica ejecutar código remoto del autor.
- Los pesos base de `bert-base-uncased` se descargan por separado en tiempo de carga; el repositorio solo contiene los pesos de atención y la cabeza de clasificación, por lo que la disponibilidad depende de que el checkpoint base siga accesible.
- Licencia MIT: permite uso comercial, pero el modelo base `bert-base-uncased` está bajo Apache 2.0, cuyos términos también aplican.
- Riesgo de alucinación no aplica directamente (es un clasificador), pero sí existe riesgo de clasificaciones erróneas en dominios distintos de SST-2.
- Sesgos conocidos: no se documentan sesgos específicos en la model card; al heredar el vocabulario y los pesos base de `bert-base-uncased`, arrastra los sesgos del corpus original de BERT.
- Número reducido de descargas (47) y ausencia de likes: el modelo no tiene validación comunitaria ni uso extendido en producción.
- La model card incluye referencias a una organización ("Hoosha AI") y a una URL de dataset truncada (`Hooshaai/neuralops-resu`), lo que sugiere documentación incompleta.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-lsh-attention-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigación: https://hooshaai.substack.com/
- Dataset de benchmark (URL truncada en la model card): https://huggingface.co/Hooshaai/neuralops-resu
