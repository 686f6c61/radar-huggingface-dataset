# tahamajs/bert-performer-attention-sst2

## Resumen

`tahamajs/bert-performer-attention-sst2` es un checkpoint experimental de clasificación de sentimiento en inglés (tarea SST-2 de GLUE) construido sobre `google-bert/bert-base-uncased`. Su particularidad es que sustituye la atención softmax cuadrática de las 12 capas del transformer por el mecanismo `performer_attention` de la librería NeuralOps, con complejidad efectiva subcuadrática ($O(N)$ o $O(N \log N)$) frente a la $O(N^2)$ del multi-head attention estándar.

El modelo se ha destilado mediante el protocolo *Cached Representation Distillation* de NeuralOps, que evita reservar VRAM para el modelo profesor cacheando representaciones offline. El resultado es un clasificador binario de sentimiento con una precisión del 79,01 % en la partición de validación de SST-2, frente al 91,63 % del BERT-base profesor, lo que supone una degradación de 12,62 puntos porcentuales.

Es relevante como pieza de referencia dentro del *Attention Zoo* de NeuralOps para estudiar el compromiso entre eficiencia de atención y calidad de representación en tareas de clasificación de secuencias, y para validar flujos de serialización modular de solo atención (~55 MB en FP16) sobre pesos base congelados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT-base con atención `performer_attention` en las 12 capas |
| Parametros totales | ~110 M (heredados de `bert-base-uncased`); los pesos destilados en el repo son solo de atención y cabeza de clasificación (~55 MB en FP16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite estándar de BERT-base; no se indica otra en la model card) |
| Tipos de cuantizacion | No disponible (los pesos se publican en FP16; no se documentan variantes GGUF/INT8/INT4) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (FP16, ~55 MB) + código remoto `modeling_neuralops_bert.py` que inicializa los pesos base congelados desde `bert-base-uncased` |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` (transformer encoder de 12 capas, 110 M de parámetros) y reemplaza en todas las capas el bloque de atención softmax por `performer_attention`, una aproximación de kernel que reduce el coste de atención de cuadrático a lineal o cuasi-lineal. La cabeza de clasificación es la estándar de `AutoModelForSequenceClassification` para clasificación binaria de secuencias.

El entrenamiento se realizó con el protocolo de destilación de NeuralOps en dos etapas: alineamiento de subespacio oculto (Stage 1) y ajuste conjunto con KL de logits más entropía cruzada de la tarea (Stage 2). Se ejecutó en una NVIDIA GeForce RTX 3090 (24 GB), con 221 pasos de optimización, 50,3 segundos de duración total, throughput efectivo de 35 998,9 tokens/s y un pico de VRAM de 8409 MB. El dataset es GLUE SST-2 (clasificación binaria de sentimiento en inglés). No se documentan detalles sobre el corpus de preentrenamiento original ni sobre el uso de RLHF/DPO.

## Capacidades

- Clasificación binaria de sentimiento en inglés (etiquetas 0 = negativo, 1 = positivo).
- Inferencia sobre secuencias de hasta 512 tokens, adecuada para frases y párrafos cortos.
- Atención subcuadrática que reduce el coste computacional en secuencias largas dentro del límite de contexto.
- Serialización modular: permite cargar solo los pesos de atención destilados sobre el BERT-base congelado.
- Integración con `transformers` vía `trust_remote_code=True` y con la API de carga de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`).
- No soporta generación de texto, tool calling, agentes, visión, audio ni modos de razonamiento extendido.

## Casos de uso

- Análisis de sentimiento en reseñas de producto o comentarios de usuarios en inglés: el modelo clasifica polaridad binaria en una única pasada, con un coste de inferencia bajo gracias a la atención subcuadrática.
- Moderación de contenido basada en tono: puede integrarse en pipelines de filtrado para marcar comentarios negativos o potencialmente problemáticos antes de revisión humana.
- Clasificación de tickets de soporte por urgencia o enfado: al ser un modelo pequeño y rápido, permite procesar lotes grandes de mensajes cortos en CPU o GPU consumer.
- Investigación en mecanismos de atención eficiente: sirve como punto de comparación frente a BERT-base estándar para medir el impacto de `performer_attention` en precisión y throughput.
- Validación de flujos de destilación modular: útil para reproducir el protocolo de *Cached Representation Distillation* y evaluar la serialización de solo atención sobre pesos congelados.
- Prototipado de clasificadores en entornos con VRAM limitada: al requerir solo ~55 MB de pesos destilados más el BERT-base congelado, es viable en GPUs de gama media y en entornos de CI.

## Benchmarks y rendimiento

Evaluación en la partición de validación de GLUE SST-2 (872 muestras de clasificación binaria):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`performer_attention`) | Modelo destilado post-KD | Delta |
|---|---:|---:|---:|---:|
| Precision SST-2 | 91,63 % | 75,11 % | 79,01 % | +3,90 % |
| Entropia cruzada de validacion | 0,2428 | No calibrada | 0,5698 | Convergida |

Telemetría de entrenamiento: 221 pasos, 50,3 s, 35 998,9 tokens/s, pico de VRAM de 8409 MB en RTX 3090.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP16 para el modelo completo (BERT-base de 110 M de parámetros más la cabeza de clasificación); el repositorio solo descarga ~55 MB de pesos de atención.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; el entrenamiento se realizó en una RTX 3090 (24 GB) con un pico de 8409 MB.
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, GTX 1660 o superiores; también es viable en CPU para lotes pequeños.
- Opciones de despliegue: `transformers` con `trust_remote_code=True`; API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles para inferencia; el throughput de entrenamiento reportado es de 35 998,9 tokens/s en RTX 3090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (val) | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| `tahamajs/bert-performer-attention-sst2` | ~110 M (55 MB destilados) | 512 | 79,01 % | MIT | Hugging Face (53 descargas) |
| `google-bert/bert-base-uncased` (profesor) | 110 M | 512 | 91,63 % | Apache 2.0 | Hugging Face |
| BERT-base afinado estándar en SST-2 | 110 M | 512 | No disponible en la informacion | Apache 2.0 | Hugging Face |
| Otros modelos de atención subcuadrática sobre BERT | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación directa con el profesor muestra una pérdida de 12,62 puntos porcentuales de precisión, coherente con un estudiante de atención aproximada destilado en solo 221 pasos. No se dispone de datos de otros modelos del mismo *Attention Zoo* para comparar.

## Limitaciones y advertencias

- Precisión muy inferior al profesor: 79,01 % frente a 91,63 % en SST-2, lo que limita su uso en producción donde se requiera alta exactitud.
- Entrenamiento muy corto (221 pasos, 50,3 s), lo que sugiere una destilación incompleta y posible infraajuste.
- Solo inglés y solo clasificación binaria de sentimiento; no es un modelo de propósito general.
- Ventana de contexto limitada a 512 tokens, heredada de BERT-base.
- Requiere `trust_remote_code=True` y la librería NeuralOps, lo que añade dependencias y riesgo de ejecución de código remoto.
- Los pesos publicados son solo de atención y cabeza; es necesario descargar `bert-base-uncased` para reconstruir el modelo completo.
- Riesgo de sesgos heredados del corpus de preentrenamiento de BERT-base y de SST-2 (reseñas de películas), con posible mala generalización a otros dominios.
- Licencia MIT permisiva para uso comercial, pero sin garantías de calidad ni soporte del autor.
- Modelo con muy poca tracción (53 descargas, 0 likes) y sin validación comunitaria; conviene evaluarlo en el dominio objetivo antes de adoptarlo.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-performer-attention-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigación: https://hooshaai.substack.com
