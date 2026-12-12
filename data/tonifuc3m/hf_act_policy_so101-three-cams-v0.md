# tonifuc3m/hf_act_policy_so101-three-cams-v0

## Resumen

`hf_act_policy_so101-three-cams-v0` es una política de control robótico basada en ACT (Action Chunking with Transformers), publicada por el usuario tonifuc3m en Hugging Face. El modelo se entrenó sobre un dataset propio de tres cámaras asociado al robot SO-101, y forma parte de una serie de experimentos de imitación para manipulación robótica. El repositorio ocupa 18 GB y contiene pesos en formato safetensors.

La model card es explícita: se trata de un artefacto **deprecado**. El autor indica que las curvas de entrenamiento quedaron rotas y desaconseja su uso. El modelo seleccionado de la misma serie es el entrenamiento limpio correspondiente al checkpoint 050000. Por tanto, esta ficha documenta un artefacto histórico sin valor práctico para despliegue.

La relevancia de esta entrada es, por tanto, documental: sirve para trazar la genealogía de experimentos de ACT sobre el robot SO-101 y para advertir a quien lo encuentre por búsqueda de que no debe utilizarlo en producción ni como referencia de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), según la model card |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (política de control robótico, no modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 18.0 GB |
| Estado | deprecado (marcado como `deprecated` en los tags) |
| Entradas | tres cámaras (dataset de tres cámaras) |
| Checkpoint recomendado de la serie | 050000 (entrenamiento limpio, no incluido en este repo) |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es una arquitectura de aprendizaje por imitación que predice secuencias de acciones (chunks) a partir de observaciones visuales y propioceptivas, usando un transformer como decodificador sobre características extraídas por un codificador visual. En esta variante concreta, la entrada proviene de tres cámaras asociadas al robot SO-101.

Según la model card, este fue el primer entrenamiento de ACT sobre el dataset de tres cámaras. El autor señala que las curvas de entrenamiento quedaron rotas, lo que invalida el artefacto. No se proporcionan detalles sobre número de demostraciones, tokens, composición del dataset, ni sobre si hubo ajuste fino posterior. El checkpoint seleccionado de la misma historia es el 050000, que corresponde al entrenamiento limpio y no a este repositorio.

## Capacidades

- Control robótico por imitación: genera chunks de acciones a partir de observaciones de tres cámaras.
- Manipulación de objetos con el robot SO-101 (brazo tipo SO-100/SO-101 de bajo coste).
- No es un modelo de lenguaje: no genera texto, no razona en lenguaje natural ni soporta tool calling.
- No dispone de capacidades de agente multi-paso en el sentido de LLM; su "razonamiento" es puramente motor.
- No soporta visión generalista ni audio; la visión está limitada al pipeline de percepción del entrenamiento.
- Capacidades multilingües: no aplica.
- No dispone de modo thinking ni de etiquetas think.

## Casos de uso

- Trazabilidad de experimentos: conservar el artefacto como referencia histórica del primer intento de ACT con tres cámaras sobre SO-101, sin desplegarlo.
- Auditoría de pipelines de entrenamiento: comparar este checkpoint roto con el 050000 para diagnosticar por qué las curvas de entrenamiento se rompieron.
- Reproducción de fallos: usar el modelo como caso negativo en pruebas de regresión de un pipeline de robótica.
- Docencia: ilustrar en un curso de aprendizaje por imitación qué aspecto tiene un entrenamiento fallido y por qué se descarta.
- Gestión de artefactos: servir como ejemplo de etiquetado `deprecated` en un registro de modelos interno.
- No se recomienda ningún caso de uso en producción, investigación aplicada ni evaluación comparativa de políticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que las curvas de entrenamiento quedaron rotas, por lo que cualquier métrica de éxito sería inválida.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio de 18 GB sugiere pesos sin cuantizar, pero no se detalla la distribución entre codificador visual y transformer de acciones.
- GPU recomendadas: no disponible. Por el tamaño del repo, se requeriría al menos una GPU con 24 GB o más para cargar los pesos completos en FP32, aunque es una estimación, no un dato del autor.
- GPU de consumo: posiblemente una RTX 4090 (24 GB) podría alojar los pesos, pero no está confirmado.
- Opciones de despliegue: no disponible; al ser una política ACT, el despliegue típico sería mediante el stack de LeRobot o un script propio de inferencia, no mediante vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Entradas | Estado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hf_act_policy_so101-three-cams-v0 (este) | ACT | 3 cámaras | Deprecado | no disponible | Hugging Face |
| Checkpoint 050000 de la misma serie | ACT | 3 cámaras | Seleccionado por el autor | no disponible | Referenciado en la model card, repo no indicado |
| Otras políticas ACT para SO-101 | ACT | variable | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Artefacto deprecado: el autor desaconseja explícitamente su uso.
- Curvas de entrenamiento rotas: el proceso de entrenamiento no convergió de forma fiable, por lo que el comportamiento de la política es impredecible.
- No usar en producción ni en robots reales sin supervisión; riesgo de movimientos erráticos.
- Licencia no especificada: no se puede asumir uso comercial permitido.
- Sin idiomas ni contexto definidos: no es un modelo de lenguaje, por lo que las comparativas con LLM no aplican.
- Repositorio de 18 GB sin documentación de cuantizaciones ni de requisitos de inferencia.
- Riesgo de confusión con el checkpoint 050000, que es el recomendado por el autor; verificar siempre el identificador antes de cargar pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tonifuc3m/hf_act_policy_so101-three-cams-v0
- No se han encontrado en la información proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
