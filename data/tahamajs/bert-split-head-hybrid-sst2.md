# tahamajs/bert-split-head-hybrid-sst2

## Resumen

`tahamajs/bert-split-head-hybrid-sst2` es un checkpoint de clasificación de sentimiento binario (SST-2) construido sobre `google-bert/bert-base-uncased` en el que los bloques de atención softmax cuadrática de las 12 capas del transformer se han sustituido por el mecanismo `split_head_hybrid` de la librería NeuralOps, con complejidad efectiva subcuadrática (O(N) u O(N log N) frente a O(N²)). Lo publica Taha Majlesi (organización Hoosha AI) dentro de su "Attention Zoo" de BERT preentrenados con mecanismos de atención alternativos.

El modelo no se distribuye como un BERT completo, sino como un paquete modular de solo atención y cabeza de clasificación: un `attention_weights.safetensors` en FP16 de unos 55 MB que se aplica sobre los pesos congelados de `bert-base-uncased` (110 M de parámetros) mediante un shim de código remoto (`modeling_neuralops_bert.py`). El ajuste se hizo con el protocolo de destilación de representaciones en caché de NeuralOps, sin asignar VRAM al profesor, en una única RTX 3090.

Su relevancia es metodológica más que de rendimiento: sirve como ejemplo reproducible de cómo sustituir atención cuadrática por mecanismos lineales o híbridos en un transformer estándar y recuperar calidad mediante destilación, con un coste de entrenamiento de 58,2 s y 194 pasos de optimización. El resultado final (80,50 % de accuracy en la validación de SST-2) queda por debajo del profesor (91,63 %), lo que lo sitúa como una prueba de concepto para investigación en eficiencia de atención, no como un clasificador listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder, 12 capas) con atención `split_head_hybrid` subcuadrática en todas las capas |
| Parametros totales | 110 M (base `bert-base-uncased` congelada) más adaptador de atención y cabeza de clasificación |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de BERT-base, 512 tokens como máximo en la arquitectura base; no confirmado en la model card) |
| Tipos de cuantizacion | No disponible; los pesos de atención se publican en FP16 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `attention_weights.safetensors` (FP16, ~55 MB) con carga mediante `trust_remote_code=True`; no se publican pesos completos ni GGUF |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased` y reemplaza la atención multi-cabeza softmax cuadrática de las 12 capas por el mecanismo `split_head_hybrid`, que según la model card ofrece una complejidad operativa efectiva de O(N) u O(N log N). El repositorio solo serializa los parámetros de atención especializados y la cabeza de clasificación (`attention_weights.safetensors`, FP16, ~55 MB); el resto de los pesos se inicializan en tiempo de carga desde el modelo base congelado. No se documenta el detalle interno del particionado de cabezas ni si combina atención lineal con softmax parcial.

El entrenamiento se realizó con el NeuralOps Cached Representation Distillation Protocol, que alinea representaciones del profesor de forma offline para no reservar VRAM al docente. Se ejecutaron 194 pasos de optimización en dos fases (alineamiento de subespacio oculto y después KL sobre logits más entropía cruzada de la tarea) sobre una NVIDIA GeForce RTX 3090 de 24 GB, con un pico de 9199 MB y un throughput de 27 318 tokens/s durante 58,2 s. El conjunto de evaluación es la partición de validación de SST-2 (872 ejemplos binarios).

## Capacidades

- Clasificación de sentimiento binaria (negativo/positivo) en inglés, con salida de dos logits.
- Atención subcuadrática en las 12 capas, pensada para reducir el coste de secuencias largas frente a la atención cuadrática estándar.
- Carga modular: solo descarga los pesos de atención y reconstruye el resto desde `bert-base-uncased`.
- Integración con la API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`) además de `AutoModelForSequenceClassification` con código remoto.
- No soporta generación de texto, tool calling, agentes, visión, audio ni modo de razonamiento; es exclusivamente un encoder de clasificación.

## Casos de uso

- Investigación en mecanismos de atención eficientes: el checkpoint permite comparar `split_head_hybrid` frente a softmax cuadrática sobre la misma base BERT sin reentrenar el encoder completo, gracias a que solo se sustituyen los pesos de atención.
- Análisis de sentimiento sobre reseñas en inglés en entornos de prototipado: con 80,50 % de accuracy en SST-2 es utilizable para experimentos académicos o demos internas, no para decisiones de negocio sensibles.
- Destilación de bajo coste en hardware de consumo: el protocolo de representaciones en caché permite reproducir el ajuste en una RTX 3090 en menos de un minuto, útil como banco de pruebas para técnicas de destilación.
- Evaluación de la degradación por sustitución de atención: comparar el 54,59 % pre-destilación con el 80,50 % post-destilación cuantifica cuánta calidad se pierde al cambiar el mecanismo y cuánta recupera la destilación.
- Integración en pipelines de Hugging Face con `trust_remote_code=True`: sirve para validar el flujo de carga modular de NeuralOps en un entorno estándar de Transformers.
- Base para fine-tuning posterior en tareas GLUE relacionadas (por ejemplo, MNLI o QQP) si se quiere evaluar la transferibilidad de la atención híbrida más allá de SST-2.

## Benchmarks y rendimiento

Evaluación sobre la partición de validación de GLUE SST-2 (872 ejemplos binarios), según la model card:

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD | Modelo destilado |
|---|---:|---:|---:|
| Accuracy SST-2 | 91,63 % | 54,59 % | 80,50 % |
| Entropia cruzada de validacion | 0,2428 | No calibrada | 0,4556 |
| Delta de accuracy frente al profesor | — | −37,04 pp | −11,13 pp |

Telemetría de entrenamiento: 194 pasos, 58,2 s, 27 318 tokens/s, pico de 9199 MB en RTX 3090. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: el paquete de atención ocupa ~55 MB en FP16, pero al cargarse sobre `bert-base-uncased` (110 M de parámetros, ~440 MB en FP32) el consumo total ronda 1-2 GB en FP32 y menos de 1 GB en FP16, según el framework.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el entrenamiento documentado usó una RTX 3090 de 24 GB con pico de 9199 MB.
- Cabe en GPU de consumo: sí, en GTX 1060 6 GB, RTX 2060, RTX 3060, RTX 4060 y superiores; también en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` y la API de NeuralOps (`neuralops.hub`). No hay pesos GGUF ni soporte documentado para llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput: no se publican cifras de inferencia; el throughput de 27 318 tokens/s corresponde al entrenamiento, no a la inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-split-head-hybrid-sst2` | 110 M (base) + adaptador de atención | No disponible (base BERT, hasta 512) | 80,50 % | MIT | Hugging Face, código remoto |
| `google-bert/bert-base-uncased` (profesor) | 110 M | 512 | 91,63 % (referencia en la model card) | Apache 2.0 | Hugging Face |
| `textattack/bert-base-uncased-SST-2` | 110 M | 512 | ~92-93 % (referencia habitual en la literatura; no verificado en esta búsqueda) | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 | ~91 % (referencia habitual; no verificado en esta búsqueda) | Apache 2.0 | Hugging Face |

La comparativa muestra que el modelo no compite en accuracy con BERT-base ajustado en SST-2, sino en eficiencia de atención y en el enfoque modular de distribución de pesos.

## Limitaciones y advertencias

- Accuracy de 80,50 % frente al 91,63 % del profesor: la pérdida de 11,13 puntos porcentuales es sustancial y limita su uso en producción.
- Entropía cruzada de validación de 0,4556 frente a 0,2428 del profesor, indicativa de una calibración de probabilidades notablemente peor.
- Solo inglés y solo clasificación binaria de sentimiento; no es un modelo de propósito general.
- Depende de `trust_remote_code=True` y de la librería NeuralOps, lo que implica ejecutar código del autor y revisar `modeling_neuralops_bert.py` antes de desplegarlo.
- La carga requiere descargar `bert-base-uncased` por separado; el repositorio no es autocontenido y el tamaño del repo aparece como 0.0 GB en los metadatos de Hugging Face.
- La longitud de contexto efectiva del mecanismo `split_head_hybrid` no está documentada; no se puede asumir que aproveche secuencias más largas que los 512 tokens de BERT-base.
- Sesgos heredados de `bert-base-uncased` y de SST-2 (reseñas de películas en inglés), no evaluados en la model card.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de predicciones mal calibradas en dominios distintos de SST-2.
- Licencia MIT permite uso comercial, pero el modelo base `bert-base-uncased` mantiene su propia licencia Apache 2.0, que debe respetarse.
- Con 62 descargas y 2 likes, es un checkpoint de investigación sin validación comunitaria ni mantenimiento garantizado.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-split-head-hybrid-sst2
- Repositorio NeuralOps en GitHub: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Modelo base: https://huggingface.co/bert-base-uncased
- Organización Hoosha AI en Hugging Face: https://huggingface.co/Hooshaai
- GitHub de Hoosha AI: https://github.com/Hooshaai
- Blog de investigación: https://hooshaai.substack.com
