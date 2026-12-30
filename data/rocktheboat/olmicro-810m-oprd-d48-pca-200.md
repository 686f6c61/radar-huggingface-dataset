# RockTheBoat/olmicro-810m-OPRD-D48-pca-200

## Resumen

Olmicro 810M · D48 pca · step 200 es un checkpoint experimental de destilación de conocimiento sobre la arquitectura Olmicro de 810 millones de parámetros desarrollada por AllenAI. El autor del repositorio, RockTheBoat, lo publica como una prueba de concepto de OPRD (destilación mediante probabilidades de referencia o técnicas afines) en la que un estudiante se destila a partir de un checkpoint intermedio del propio entrenamiento (stage1-step0191000) hacia otro más temprano (stage1-step0181000).

El resultado declarado es una pérdida NLL en el conjunto de validación Dolma de 2,21375 frente a 2,20696 del estudiante original, es decir, ligeramente peor. Se trata por tanto de un experimento de investigación, no de un modelo listo para producción: no incluye model card descriptiva, no declara licencia ni idiomas, y requiere código personalizado con `trust_remote_code`.

Su relevancia es metodológica: documenta una receta reproducible (batch 64, LR máximo 5e-06, 200 pasos) con código de entrenamiento público, útil para quienes investigan destilación sobre modelos pequeños de menos de 1.000 millones de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Olmicro (transformer decoder-only; detalles internos no disponibles) |
| Parametros totales | 810.354.816 (según metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 1,6 GB, con `custom_code`) |

## Arquitectura y entrenamiento

El modelo parte de `allenai/olmicro-810m-base`, una arquitectura Olmicro de 810M de parámetros. El checkpoint publicado es el resultado de una destilación experimental etiquetada como "D48 pca" (la nomenclatura sugiere proyección PCA con dimensión 48, aunque no se documenta en la model card). El proceso destila desde `stage1-step0191000` hacia `stage1-step0181000`, con batch de 64 ejemplos y pico de tasa de aprendizaje de 5e-06 durante 200 pasos.

No se documentan el número de tokens de entrenamiento, la composición del dataset (más allá de la evaluación sobre Dolma), si hubo RLHF o DPO, ni innovaciones técnicas adicionales. La única métrica publicada es la NLL en held-out de Dolma: 2,21375 frente a 2,20696 del estudiante original, lo que indica que esta iteración no mejora al modelo de partida.

## Capacidades

- Generación de texto autoregresiva propia de un modelo base de 810M (no es un modelo instruct ni chat: no se documenta ajuste por instrucciones).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo pensamiento, visión, audio): no disponibles.
- El uso de la arquitectura requiere cargar código personalizado con `trust_remote_code`.

## Casos de uso

- Investigación en destilación de conocimiento: replicar la receta OPRD con el código público de entrenamiento y comparar la NLL sobre Dolma con el estudiante original, dado que el autor publica ambos valores de referencia.
- Estudios de estabilidad de hiperparámetros en modelos de menos de 1.000 millones de parámetros: el checkpoint corresponde a 200 pasos con LR 5e-06 y batch 64, un punto intermedio útil para analizar curvas de pérdida.
- Experimentos de reducción de dimensionalidad en representaciones (la etiqueta "pca" y "D48" apuntan a proyección PCA de dimensión 48), como línea base para comparar técnicas de compresión de activaciones o pesos.
- Evaluación académica de modelos base pequeños: sirve como punto de comparación frente a `allenai/olmicro-810m-base` en tareas de perplejidad sobre textos en inglés tipo Dolma.
- Docencia y formación: ejemplo reproducible de un pipeline de destilación con código de entrenamiento enlazado y métricas de validación declaradas.
- No se recomienda para atención al cliente, generación de código en producción, agentes ni ninguna aplicación de cara al usuario sin una evaluación previa, dado que es un modelo base experimental con NLL peor que su estudiante de origen.

## Benchmarks y rendimiento

| Metrica | Este modelo | Estudiante original |
|---|---|---|
| Dolma NLL (held-out) | 2,21375 | 2,20696 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión de los pesos (16 bits): aproximadamente 1,7 GB para pesos más reserva para activaciones y caché KV, en torno a 2-3 GB en total.
- Cabe en GPU de consumo: cualquier tarjeta con 4 GB o más (RTX 3050, RTX 3060, RTX 4060, RTX 4090) debería poder cargar los pesos en fp16; en cuantización de 8 bits o inferior bajaría por debajo de 1,5 GB.
- GPU recomendadas para entrenamiento o destilación: no disponibles; el tamaño de 810M permite trabajar en una GPU de 24 GB con batch moderado, pero no hay datos publicados de throughput ni de memoria pico.
- Opciones de despliegue: safetensors con `custom_code` obliga a usar `transformers` con `trust_remote_code=True`; no se publican conversiones a GGUF, ni compatibilidad conllama.cpp, Ollama, vLLM o TGI. Convertir a GGUF requeriría implementar la arquitectura en llama.cpp primero.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (NLL Dolma) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RockTheBoat/olmicro-810m-OPRD-D48-pca-200 | 810.354.816 | no disponible | 2,21375 | no disponible | safetensors con custom_code |
| allenai/olmicro-810m-base | 810M (presumible, mismo prefijo) | no disponible | no disponible | no disponible en esta ficha | safetensors |
| Otros modelos base ~800M (p. ej. Pythia-1B bloque de 800M, OLMo) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de licencias verificados en la información proporcionada para construir una comparación cuantitativa fiable con alternativas.

## Limitaciones y advertencias

- Es un modelo base experimental, no ajustado por instrucciones: probablemente no siga consignas ni mantenga formato conversacional.
- La NLL de validación empeora respecto al estudiante original (2,21375 frente a 2,20696), por lo que este checkpoint no aporta una mejora medida sobre el modelo de partida.
- Requiere `trust_remote_code=True` para cargar código personalizado: hay que auditar el código del repositorio antes de ejecutarlo en un entorno con datos o credenciales.
- Licencia no disponible: no puede asumirse uso comercial permitido; conviene consultar la licencia del modelo base `allenai/olmicro-810m-base` y del repositorio.
- No se declara la longitud de contexto, ni los idiomas, ni el pipeline; cualquier integración requiere validar estos extremos empíricamente.
- Riesgo de alucinación propio de un modelo base de 810M entrenado sobre texto general: no es adecuado para tareas de alta fiabilidad sin ajuste posterior.
- Sesgos desconocidos: no hay documentación de datos de entrenamiento ni de mitigaciones, por lo que los sesgos heredados del corpus (tipo Dolma) pueden estar presentes.
- Checkpoint publicado el 30 de diciembre de 2026 con 0 descargas y 0 likes: no hay evidencia comunitaria de funcionamiento en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RockTheBoat/olmicro-810m-OPRD-D48-pca-200
- Modelo base: https://huggingface.co/allenai/olmicro-810m-base
- Código de entrenamiento: https://github.com/adamo1139/OPRD-Link/tree/ada3116/olmicro
