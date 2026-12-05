# tahamajs/bert-spectron-sst2

## Resumen

bert-spectron-sst2 es un checkpoint de clasificación de sentimiento derivado de google-bert/bert-base-uncased en el que el autor (Taha Majlesi, bajo el paraguas del proyecto NeuralOps) ha sustituido los bloques de atención softmax cuadrática de las 12 capas del transformer por un mecanismo denominado "spectron", de complejidad subcuadrática efectiva O(N) u O(N log N). El modelo se ha afinado y destilado sobre la tarea SST-2 del benchmark GLUE y se distribuye como un conjunto de pesos de solo atención más la cabeza de clasificación, en FP16 y con un peso de aproximadamente 55 MB, en lugar de reempaquetar los 450 MB de pesos base congelados.

El interés del checkpoint es fundamentalmente metodológico: demuestra un protocolo de destilación con caché offline de representaciones (NeuralOps Cached Representation Distillation Protocol) que evita asignar VRAM al modelo profesor durante el entrenamiento, y una serialización modular que reconstruye el modelo base en tiempo de carga mediante código remoto. El resultado declarado es una accuracy del 88,76 % en el split de validación de SST-2 (872 muestras), frente al 91,63 % del profesor BERT-base y el 72,48 % del estudiante antes de la destilación.

Se trata de un modelo de nicho, orientado a investigación sobre mecanismos de atención eficientes y a la reproducibilidad de pipelines de destilación, no a un uso generalista. Su huella de descarga reducida y su licencia MIT lo hacen cómodo de experimentar, pero su alcance funcional se limita a clasificación binaria de sentimiento en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-base (12 capas) con atención subcuadrática "spectron" en todas las capas |
| Parametros totales | ~110 M (base BERT-base-uncased); se distribuyen solo los pesos de atención y la cabeza de clasificación (~55 MB en FP16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de BERT-base-uncased, 512 tokens, no confirmada en la model card) |
| Tipos de cuantizacion | Pesos distribuidos en FP16; no se documentan otras cuantizaciones |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (attention_weights.safetensors, FP16) más código remoto de modelado |
| Libreria | neuralops (compatible con transformers vía trust_remote_code) |
| Pipeline | text-classification |
| Modelo base | google-bert/bert-base-uncased |
| Dataset de evaluación | GLUE / SST-2 |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura BERT-base estándar (12 capas, 768 dimensiones ocultas, 12 cabezas de atención, ~110 M de parámetros) y reemplaza en cada capa el bloque de multi-head attention con softmax cuadrática por el mecanismo spectron, que el autor describe como de complejidad operativa efectiva O(N) u O(N log N). El repositorio no reempaqueta los pesos base congelados: almacena únicamente los pesos de atención entrenados y la cabeza de clasificación en FP16 (~55 MB), y un shim de código remoto (modeling_neuralops_bert.py) inicializa los pesos base desde bert-base-uncased y aplica encima los parámetros destilados.

El entrenamiento sigue el NeuralOps Cached Representation Distillation Protocol, en dos etapas: primero una alineación de subespacio oculto y después una combinación de KL sobre logits y entropía cruzada de la tarea. La destilación se ejecutó en una NVIDIA GeForce RTX 3090 de 24 GB, con 256 pasos de optimización, una duración de 51,6 segundos, un throughput efectivo de 40.658,2 tokens/s y un pico de VRAM de 7.673 MB, sin asignación de VRAM al profesor gracias al caché offline de representaciones. El autor reporta que el entrenamiento se realizó físicamente en el clúster Sharif HPC.

## Capacidades

- Clasificación binaria de sentimiento (positivo/negativo) sobre texto en inglés, con salida de logits de dos clases.
- Razonamiento semántico limitado a la tarea de clasificación; no es un modelo generativo.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingüe nula más allá del inglés declarado.
- No dispone de modo thinking, visión ni audio.
- Al estar construido sobre BERT-base, conserva la representación contextual del encoder original, pero el checkpoint distribuido solo contiene los pesos de atención y la cabeza, no un modelo completo autónomo.
- Carga mediante la API de NeuralOps (load_pretrained_bert, load_surgeried_model) o vía transformers con trust_remote_code=True.

## Casos de uso

- Análisis de sentimiento en reseñas de producto: el modelo clasifica frases cortas en positivo o negativo con una accuracy reportada del 88,76 % en SST-2, adecuada para triaje automático de opiniones a escala.
- Moderación de comentarios en foros en inglés: al ser un clasificador binario ligero (~55 MB de pesos descargables), puede desplegarse en servidores modestos para prefiltrar toxicidad o polaridad antes de un modelo mayor.
- Investigación sobre atención eficiente: sirve como referencia reproducible para comparar mecanismos subcuadráticos (spectron) frente a softmax cuadrática en una tarea estándar de GLUE, con métricas y telemetría de entrenamiento publicadas.
- Reproducción de pipelines de destilación: el protocolo de caché offline de representaciones permite replicar el experimento en una única GPU consumer (RTX 3090) en menos de un minuto de cómputo, lo que lo hace útil para docencia y validación de métodos de KD.
- Clasificación por lotes en pipelines de datos: su bajo peso y su naturaleza encoder-only permiten procesar grandes volúmenes de texto en CPU o GPU de gama media con latencia baja.
- Benchmarking de serialización modular: el formato de solo atención más código remoto es un caso práctico para estudiar estrategias de distribución de checkpoints que evitan duplicar pesos base congelados.
- Pruebas de integración con la librería NeuralOps: útil para desarrolladores que quieran validar la API load_surgeried_model o load_pretrained_bert en entornos controlados.

## Benchmarks y rendimiento

| Metrica | Profesor (bert-base-uncased) | Estudiante pre-KD (spectron) | Modelo destilado |
|---|---|---|---|
| GLUE SST-2 accuracy (validación, 872 muestras) | 91,63 % | 72,48 % | 88,76 % |
| Entropía cruzada de validación | 0,2428 | No calibrada | 0,3225 |
| Delta de accuracy tras KD | — | — | +16,28 % |

Telemetría de entrenamiento declarada por el autor: 256 pasos de optimización, 51,6 s de duración, 40.658,2 tokens/s de throughput efectivo, 7.673 MB de VRAM pico en RTX 3090.

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint descargable son ~55 MB en FP16, pero la reconstrucción carga los pesos base de bert-base-uncased (~110 M de parámetros, ~440 MB en FP32 o ~220 MB en FP16), por lo que el modelo completo en memoria ronda los 0,5 GB en FP32.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el autor validó el entrenamiento en una RTX 3090 de 24 GB, pero la inferencia cabe holgadamente en GPUs consumer.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, GTX 1660 o superiores; también es viable en CPU para lotes pequeños.
- Opciones de despliegue: transformers con trust_remote_code=True, la API de NeuralOps (load_surgeried_model, load_pretrained_bert). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, y al ser un encoder de clasificación no encaja en esos servidores de generación.
- Latencia y throughput estimados: no se publican cifras de inferencia; solo se reporta throughput de entrenamiento (40.658,2 tokens/s en RTX 3090).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 accuracy | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tahamajs/bert-spectron-sst2 | ~110 M (base) + atención destilada | No disponible (heredado de BERT-base) | 88,76 % | MIT | Hugging Face, requiere trust_remote_code |
| google-bert/bert-base-uncased (fine-tune SST-2) | ~110 M | 512 tokens | 91,63 % (profesor reportado) | Apache 2.0 | Hugging Face, transformers estándar |
| DistilBERT-base-uncased fine-tune SST-2 | ~66 M | 512 tokens | ~91 % (referencia habitual de la literatura, no verificada en esta ficha) | Apache 2.0 | Hugging Face, transformers estándar |
| RoBERTa-base fine-tune SST-2 | ~125 M | 512 tokens | ~94-95 % (referencia habitual de la literatura, no verificada en esta ficha) | MIT | Hugging Face, transformers estándar |

La comparativa con DistilBERT y RoBERTa se basa en cifras de referencia de la literatura, no en datos publicados en la model card de este checkpoint; conviene verificarlas antes de usarlas en una evaluación formal.

## Limitaciones y advertencias

- Solo clasifica sentimiento binario en inglés; no es un modelo generativo ni un asistente conversacional.
- La accuracy reportada (88,76 %) es inferior a la del profesor BERT-base (91,63 %), por lo que en producción se pierde precisión respecto al modelo original.
- El checkpoint distribuido no es autónomo: depende de descargar bert-base-uncased y de ejecutar código remoto (trust_remote_code=True), lo que introduce un riesgo de seguridad y una dependencia de red en el primer uso.
- La evaluación se limita al split de validación de SST-2 (872 muestras); no hay validación en otros conjuntos de GLUE ni en dominios externos.
- No se documentan análisis de sesgos, robustez ante adversariales ni comportamiento fuera de distribución.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas en textos ambiguos, sarcásticos o de dominio especializado.
- La licencia MIT permite uso comercial, pero el código remoto y la librería NeuralOps deben auditarse antes de integrarlos en un pipeline de producción.
- El proyecto está en fase temprana (0 likes, 108 descargas en el momento de la consulta) y no hay garantía de mantenimiento a largo plazo.
- No se especifican limitaciones de longitud de contexto propias; se hereda la de BERT-base, pero no se confirma explícitamente en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-spectron-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia del proyecto NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Benchmark GLUE: https://gluebenchmark.com/
- Dataset SST-2: https://huggingface.co/datasets/glue
