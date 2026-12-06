# tahamajs/bert-orion-sst2

## Resumen

`tahamajs/bert-orion-sst2` es un checkpoint de clasificación de sentimiento en inglés construido sobre `bert-base-uncased` (110 M de parámetros) en el que se han sustituido los bloques de atención softmax cuadrática de las 12 capas del transformer por el mecanismo `orion`, perteneciente a la librería NeuralOps. El autor, Taha Majlesi, publica este modelo como parte de un "Attention Zoo" que busca demostrar que es posible reemplazar la atención estándar O(N²) por variantes subcuadráticas O(N) u O(N log N) manteniendo un rendimiento aceptable mediante destilación de conocimiento.

El modelo se ha afinado y evaluado sobre la tarea SST-2 del benchmark GLUE (clasificación binaria de sentimiento) y se distribuye únicamente con los pesos de atención y la cabeza de clasificación en FP16 (~55 MB), mientras que los pesos congelados del BERT base se reconstruyen en tiempo de carga desde el repositorio original. La destilación se realizó con el protocolo "Cached Representation Distillation" de NeuralOps sobre una única RTX 3090, con 101 pasos de optimización y 56,3 segundos de entrenamiento.

Es relevante ahora porque ejemplifica una línea de investigación activa: la sustitución modular de mecanismos de atención en modelos preentrenados sin reentrenar desde cero, con serialización eficiente de pesos y evaluación estandarizada en GLUE. No obstante, sus cifras (77,52 % de accuracy en SST-2) quedan muy por debajo del profesor BERT-base (91,63 %), por lo que debe considerarse un artefacto de investigación más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT-base con atención subcuadrática `orion` (NeuralOps) en las 12 capas |
| Parametros totales | 110 M (BERT-base); se distribuyen ~55 MB de pesos de atención + cabeza en FP16 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de BERT-base, típicamente 512 tokens; no confirmado en la model card) |
| Tipos de cuantizacion | FP16 (pesos publicados); no se documentan otras cuantizaciones |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `safetensors` (`attention_weights.safetensors`) + código remoto (`modeling_neuralops_bert.py`) |

## Arquitectura y entrenamiento

El modelo parte de `bert-base-uncased`, un transformer encoder de 12 capas y 110 M de parámetros, y reemplaza en cada capa el bloque de multi-head attention softmax por el mecanismo `orion` de NeuralOps, con complejidad efectiva O(N) u O(N log N) frente a O(N²). Los pesos del BERT base permanecen congelados y se inicializan desde el repositorio original de Google; solo se entrenan y serializan los parámetros de atención especializada y la cabeza de clasificación, lo que explica el reducido tamaño del repositorio (0,4 GB incluyendo metadatos, con ~55 MB de pesos efectivos).

El entrenamiento sigue el "NeuralOps Cached Representation Distillation Protocol" en dos etapas: primero una alineación de subespacio oculto (Stage 1) y después una combinación de KL sobre logits y entropía cruzada sobre la tarea (Stage 2). Se ejecutó en una NVIDIA GeForce RTX 3090 de 24 GB, con 101 pasos de optimización, 56,3 segundos de duración, throughput de 14.685,8 tokens/s y un pico de VRAM de 10.282 MB. El autor destaca que la destilación no requiere asignar VRAM al profesor porque las representaciones se cachean offline. No se detalla la composición exacta del dataset de destilación más allá de GLUE/SST-2, ni el número total de tokens vistos.

## Capacidades

- Clasificación binaria de sentimiento en inglés (positivo/negativo) sobre textos cortos, orientada a la tarea SST-2.
- Inferencia con la API estándar de Hugging Face `AutoModelForSequenceClassification` usando `trust_remote_code=True`.
- Carga modular mediante la API de NeuralOps (`load_pretrained_bert` y `load_surgeried_model`), que reconstruye los pesos base congelados y aplica encima los pesos de atención destilados.
- Compatibilidad con el ecosistema `transformers` para pipelines de `text-classification`.
- Soporte de atención subcuadrática, lo que en teoría permite escalar a secuencias más largas que la atención cuadrática estándar (aunque no se documentan evaluaciones con contextos extendidos).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni multilingüismo.

## Casos de uso

- Investigación en mecanismos de atención eficiente: sirve como punto de partida reproducible para comparar `orion` frente a atención softmax estándar en una tarea GLUE concreta, gracias a la serialización modular de pesos y a las métricas publicadas.
- Experimentos de destilación de conocimiento: el protocolo "Cached Representation Distillation" con cero VRAM de profesor puede replicarse en entornos con una sola GPU consumer (RTX 3090) para estudiar la transferencia de representaciones a arquitecturas subcuadráticas.
- Clasificación de sentimiento en prototipos de bajo coste: con ~55 MB de pesos adicionales sobre un BERT base ya cacheado, el modelo puede desplegarse en entornos con almacenamiento limitado para tareas de análisis de opiniones en inglés, asumiendo la pérdida de precisión frente al profesor.
- Benchmarking de la librería NeuralOps: útil para validar la API `load_surgeried_model` y el flujo de carga modular de pesos quirúrgicos en pipelines de investigación.
- Docencia y divulgación: ejemplo didáctico de sustitución de bloques de atención en un transformer preentrenado sin reentrenar el modelo completo.
- Evaluación comparativa de robustez en clasificación de texto: al ser un estudiante destilado con accuracy del 77,52 %, permite estudiar la degradación de calibración (cross-entropy de validación 0,5747 frente a 0,2428 del profesor) en tareas de sentimiento.
- No se recomienda su uso en producción para clasificación de sentimiento real, dado el gap de ~14 puntos de accuracy frente a `bert-base-uncased` afinado.

## Benchmarks y rendimiento

Evaluación sobre el split de validación de GLUE SST-2 (872 muestras de clasificación binaria):

| Metrica | Profesor (`bert-base-uncased`) | Estudiante pre-KD (`orion`) | Modelo destilado | Delta |
|---|---|---|---|---|
| Accuracy GLUE SST-2 | 91,63 % | 51,15 % | 77,52 % | +26,38 pp |
| Cross-entropy de validación | 0,2428 | no calibrado | 0,5747 | convergido |

Telemetría de entrenamiento (clúster HPC Sharif, RTX 3090 24 GB):

| Metrica | Valor |
|---|---|
| Duracion del entrenamiento | 56,3 s |
| Pasos de optimizacion | 101 |
| Throughput efectivo | 14.685,8 tokens/s |
| Pico de VRAM | 10.282 MB |

No se han publicado resultados en otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; los pesos distribuidos son ~55 MB en FP16 y el BERT base congelado (~440 MB en FP32, ~220 MB en FP16) se reconstruye en carga. En la práctica, menos de 1-2 GB de VRAM para inferencia en FP16, aunque no se documenta una cifra oficial.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4090, etc.); el autor usó una RTX 3090 para el entrenamiento, no para inferencia.
- Cabe holgadamente en GPU consumer; incluso podría ejecutarse en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (soporte oficial), API de NeuralOps (`load_pretrained_bert`, `load_surgeried_model`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI; al requerir código remoto personalizado, la integración con servidores de inferencia estándar no está garantizada.
- Latencia y throughput: no se publican cifras de inferencia; solo se reporta throughput de entrenamiento (14.685,8 tokens/s).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy SST-2 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-orion-sst2` | 110 M (55 MB pesos atención) | no disponible | 77,52 % | MIT | Hugging Face |
| `google-bert/bert-base-uncased` (profesor) | 110 M | 512 tokens | 91,63 % (reportado en la card) | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 tokens | ~91 % (referencia habitual, no verificado en esta ficha) | Apache 2.0 | Hugging Face |
| `textattack/bert-base-uncased-SST-2` | 110 M | 512 tokens | ~92-93 % (referencia habitual, no verificado) | Apache 2.0 | Hugging Face |

La comparativa se limita a modelos BERT-base afinados en SST-2; no se dispone de datos de otros modelos con atención subcuadrática comparables en la información proporcionada.

## Limitaciones y advertencias

- Precisión muy inferior al profesor: 77,52 % frente a 91,63 % en SST-2, lo que supone unos 14 puntos porcentuales de degradación; no apto para producción sin validación adicional.
- Calibración deficiente: cross-entropy de validación de 0,5747 frente a 0,2428 del profesor, lo que indica probabilidades mal calibradas.
- Solo inglés y solo clasificación binaria de sentimiento; no se documentan otras tareas ni idiomas.
- Requiere `trust_remote_code=True` y código remoto (`modeling_neuralops_bert.py`), lo que introduce riesgo de seguridad y dependencia de la librería NeuralOps, además de posible incompatibilidad con servidores de inferencia estándar.
- Los pesos publicados son solo de atención y cabeza; el modelo no funciona de forma autónoma sin descargar `bert-base-uncased` desde el Hub, lo que añade dependencia de red y de la disponibilidad del repositorio base.
- No se documentan sesgos específicos, pero al derivar de BERT-base y evaluarse solo en SST-2, hereda los sesgos del corpus y del profesor, y no hay evaluaciones de robustez fuera de dominio.
- Riesgo de alucinación no aplica en sentido generativo (es un clasificador), pero sí riesgo de clasificaciones erróneas en dominios distintos al de SST-2.
- Licencia MIT permisiva para uso comercial, pero al depender de `bert-base-uncased` (Apache 2.0) conviene revisar las condiciones de ambos repositorios.
- Modelo con muy baja adopción (80 descargas, 0 likes en el momento de la consulta) y creado en noviembre de 2026; no hay evidencia de mantenimiento continuo.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-orion-sst2
- Modelo base: https://huggingface.co/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps (MIT): https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE/SST-2: no se proporciona enlace directo en la información disponible.
