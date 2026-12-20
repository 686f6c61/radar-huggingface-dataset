# unl-reset/muse-ratio-news-fila-lr1e-4-s42

## Resumen

`unl-reset/muse-ratio-news-fila-lr1e-4-s42` es un checkpoint experimental de la familia Llama, afinado sobre el modelo base `muse-bench/MUSE-news_target` y entrenado con el conjunto de datos `muse-bench/MUSE-News`. Lo publica el usuario `unl-reset` en el Hub de Hugging Face con licencia Llama 2 y un total de 6.738.415.616 parámetros, lo que lo sitúa en la clase de los modelos de aproximadamente 6.700 millones de parámetros.

Su relevancia no está en una mejora de capacidades generales, sino en el contexto de evaluación de *machine unlearning* (desaprendizaje automático): el nombre del repositorio indica una configuración concreta de ratio, dataset de noticias, fila, tasa de aprendizaje 1e-4 y semilla 42. La model card lo describe como un "standalone merged checkpoint" entrenado durante 12 épocas con un umbral de retención que no se cumple ("Retain threshold satisfied: False"), seleccionado retrospectivamente sobre el benchmark y sin partición de validación independiente.

Se trata, por tanto, de un artefacto de investigación reproducible para estudiar hasta qué punto un ajuste fino puede eliminar información específica de un modelo preentrenado, y no de un modelo recomendado para despliegue en producción. La propia model card advierte de que no garantiza la eliminación de ningún dato concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (familia `llama`, según la etiqueta `transformers`) |
| Parametros totales | 6.738.415.616 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se publican variantes GGUF ni cuantizadas) |
| Idiomas soportados | No disponible |
| Licencia | Llama 2 (`license: llama2`) |
| Formato de pesos | safetensors (tamaño del repositorio: 13,5 GB) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la familia Llama, tal y como indican la etiqueta `llama` del Hub y el campo `library_name: transformers`. El modelo es un checkpoint fusionado ("standalone merged checkpoint") obtenido a partir del modelo base `muse-bench/MUSE-news_target`, que a su vez es un ajuste fino del modelo base de MUSE-News. No se detalla en la información disponible la configuración exacta de capas, cabezas de atención ni longitud de contexto.

El entrenamiento se realizó sobre el dataset `muse-bench/MUSE-News` con una tasa de aprendizaje de 0,0001 durante 12 épocas. La model card señala que el umbral de retención no se satisfizo, que la selección del checkpoint se hizo retrospectivamente sobre el benchmark y que no existe un split de validación independiente. No se documentan técnicas de RLHF, DPO ni innovaciones arquitectónicas adicionales; el interés técnico reside en el procedimiento de *unlearning* y en la trazabilidad de la configuración (ratio, fila, learning rate y semilla).

## Capacidades

- Generación de texto autoregresiva propia de un modelo Llama de ~6.700 millones de parámetros.
- Ajuste fino orientado a desaprendizaje de contenido del dataset MUSE-News; no se documentan capacidades adicionales específicas.
- Soporte de *tool calling* / *function calling*: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (el campo de idiomas del Hub está vacío).
- Modo de razonamiento explícito, visión o audio: no disponible.
- Compatibilidad declarada con `text-generation-inference` y *endpoints compatible* según las etiquetas del Hub.

## Casos de uso

- Investigación en *machine unlearning*: el checkpoint sirve como punto de medida para evaluar si el ajuste fino con lr 1e-4 durante 12 épocas elimina información del dataset MUSE-News, comparando su comportamiento frente al modelo base `muse-bench/MUSE-news_target`.
- Reproducción de experimentos: la configuración explícita (ratio, fila, lr 1e-4, semilla 42) permite replicar el entrenamiento y verificar la variabilidad entre semillas en estudios de desaprendizaje.
- Análisis de retención de conocimiento: al no cumplirse el umbral de retención, el modelo es útil para estudiar el compromiso entre olvido y degradación de capacidades generales.
- Evaluación de benchmarks de privacidad: puede emplearse en baterías de evaluación que midan la fuga de datos de entrenamiento mediante *membership inference* o generación condicionada.
- Estudio de selección retrospectiva de checkpoints: documenta el sesgo de elegir el mejor checkpoint mirando el propio benchmark sin validación independiente, un caso práctico para metodología experimental.
- Pruebas de integración con TGI y endpoints compatibles: las etiquetas del Hub permiten desplegarlo en infraestructura de inferencia estándar para validar pipelines de evaluación automatizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente indica que el umbral de retención no se satisfizo y que la selección se hizo retrospectivamente sobre el benchmark, sin cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 13,5 GB solo de pesos, más overhead de activaciones y caché KV; en la práctica se recomienda al menos 16-24 GB.
- Cuantización a 8 bits: en torno a 7 GB de pesos; a 4 bits: en torno a 3,5-4 GB, aunque no se publican variantes cuantizadas oficiales.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A10G para despliegue con TGI; en consumer, RTX 4090 (24 GB) permite fp16 con contexto moderado y RTX 3090/4080 con cuantización.
- Cabe en GPU de consumo: sí, en RTX 4090 en fp16 y en GPUs de 8-12 GB con cuantización a 4 bits.
- Opciones de despliegue: `transformers`, `text-generation-inference` (etiqueta oficial) y endpoints compatibles; no se documentan conversiones a GGUF ni soporte verificado en llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `unl-reset/muse-ratio-news-fila-lr1e-4-s42` | 6.738.415.616 | No disponible | Llama 2 | Hugging Face (22 descargas, 0 likes) | Checkpoint experimental de desaprendizaje |
| `muse-bench/MUSE-news_target` | No disponible | No disponible | No disponible | Hugging Face | Modelo base del que deriva |
| Llama 2 7B (referencia de familia) | ~6.700 millones | 4.096 tokens (referencia estándar de la familia) | Llama 2 | Amplia | Modelo generalista; el contexto indicado es el de la familia, no verificado para este checkpoint |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- La model card advierte explícitamente de que el modelo no garantiza la eliminación de ningún dato concreto.
- El umbral de retención no se cumple ("Retain threshold satisfied: False"), por lo que el equilibrio entre olvido y retención no está validado.
- Selección retrospectiva sobre el benchmark y ausencia de split de validación independiente: los resultados pueden estar sesgados y no son generalizables.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible; al ser un ajuste fino sobre un modelo Llama, hereda los sesgos del modelo base.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingüe fiable.
- Licencia Llama 2: restricciones de uso comercial y obligaciones de atribución según los términos de la licencia de Meta; revisar antes de cualquier uso productivo.
- Longitud de contexto no especificada: no debe asumirse la ventana estándar de la familia sin verificar la configuración del checkpoint.
- Uso en producción desaconsejado: es un artefacto de investigación con 22 descargas y sin validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/unl-reset/muse-ratio-news-fila-lr1e-4-s42
- Modelo base: https://huggingface.co/muse-bench/MUSE-news_target
- Dataset: https://huggingface.co/datasets/muse-bench/MUSE-News
- Resultado de búsqueda web sin relación con el modelo (UEFA Nations League): https://www.uefa.com/uefanationsleague/
