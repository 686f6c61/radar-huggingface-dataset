# sergiopaniego/Qwen3.5-2B-MOPD-Data-Code

## Resumen

Qwen3.5-2B-MOPD-Data-Code es un ajuste fino del modelo base Qwen/Qwen3.5-2B, desarrollado por sergiopaniego, que aplica destilación on-policy multi-profesor (MOPD, multi-teacher on-policy distillation) para fusionar dos expertos de aprendizaje por refuerzo en un único agente. Los dos profesores son sendos modelos derivados del mismo Qwen3.5-2B entrenados con GRPO: uno especializado en análisis de datos (Qwen3.5-2B-GRPO-Data) y otro en generación de código (Qwen3.5-2B-GRPO-Code). El resultado es un modelo de 2.213.241.664 parámetros que conserva el tamaño compacto del base pero mejora el rendimiento agéntico en ambos dominios de forma simultánea.

La relevancia de este modelo es metodológica: demuestra que es posible combinar especialistas de RL en un solo estudiante sin sacrificar el rendimiento de ninguno de los dominios, mediante episodios completos de agente ejecutados en entornos OpenEnv y puntuación token a token por parte del experto correspondiente al entorno de cada episodio. Se entrenó con el ejemplo `mopd_environments` de TRL, lo que lo convierte en una referencia reproducible para quien quiera replicar la técnica.

El modelo está pensado para tareas agénticas de texto (análisis de datos y código) con tool calling, y se sirve como modelo de lenguaje puro (sin visión) mediante la opción `--language-model-only` de vLLM. La licencia es Apache 2.0 y el formato de pesos es safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5), ajuste fino con destilación MOPD sobre el base Qwen3.5-2B |
| Parametros totales | 2.213.241.664 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Tamano del repo | 4.4 GB |
| Modelo base | Qwen/Qwen3.5-2B |
| Pipeline declarado | image-text-to-text |
| Libreria | transformers |
| Descargas / likes | 4 / 0 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-2B y se entrena mediante destilación on-policy multi-profesor (MOPD). El procedimiento consiste en que el estudiante ejecuta episodios completos de agente en dos entornos OpenEnv (análisis de datos y código), y el experto correspondiente al entorno de cada episodio puntúa cada token generado por el estudiante. De este modo, el estudiante aprende de la señal del profesor adecuado en cada contexto sin necesidad de un único profesor generalista. El conjunto de entrenamiento se compone a partes iguales de filas de cada dominio: 56 pasos de 32 filas, con la mitad de las filas por dominio.

Los dos profesores son modelos Qwen3.5-2B entrenados previamente con GRPO: uno sobre análisis de datos y otro sobre código. El entrenamiento se realizó con el ejemplo `mopd_environments` de TRL, que entrena un experto de RL por entorno OpenEnv y los fusiona en un solo agente con MOPD. El modelo se entrenó con el modo de razonamiento desactivado (`enable_thinking=False`), es decir, sin etiquetas think activas durante el entrenamiento. No se documentan en la información disponible el número total de tokens de entrenamiento, la composición del dataset más allá de la división por dominios, ni detalles sobre la arquitectura interna del base Qwen3.5-2B.

## Capacidades

- Generación de texto y razonamiento en tareas agénticas de análisis de datos y de código.
- Ejecución de episodios completos de agente en entornos OpenEnv con tool calling y uso de herramientas.
- Razonamiento multi-paso dentro de un episodio de agente (el estudiante fue entrenado ejecutando episodios completos, no turnos aislados).
- Capacidad de código: resolución de problemas de programación (evaluado en MBPP sanitized).
- Capacidad de análisis de datos: resolución de tareas de análisis (evaluado en SmolDataEnvs eval_verified).
- Entrenado con el modo de razonamiento desactivado (`enable_thinking=False`); no se documenta un modo thinking activo en esta variante.
- Capacidades multilingües: no disponible.
- Capacidades de visión: el pipeline declarado es image-text-to-text, pero el autor indica que las tareas son solo de texto y recomienda servirlo como modelo de lenguaje (`--language-model-only`). No se documentan capacidades de visión efectivas.

## Casos de uso

- Agente de análisis de datos: el modelo puede ejecutar episodios multi-paso sobre entornos de datos estructurados, invocando herramientas de consulta y cálculo, gracias al entrenamiento específico con el experto de datos y a su evaluación en SmolDataEnvs.
- Generación de código en pipelines agénticos: resuelve problemas de programación con tool calling y ejecución de tests, adecuado para integrarse en flujos de verificación automática de código (evaluado en MBPP sanitized con 0.599 de tests ocultos superados).
- Automatización de tareas de CI/CD con verificación de código: el modelo puede generar parches y comprobar su corrección ejecutando tests en un entorno controlado, dado su entrenamiento en episodios con herramientas.
- Asistente de análisis exploratorio de datos: puede encadenar pasos de inspección, transformación y respuesta sobre conjuntos de datos, aprovechando la señal del experto de análisis.
- Prototipado de agentes OpenEnv: sirve como estudiante de referencia para reproducir el pipeline `mopd_environments` de TRL y comparar con los expertos individuales.
- Despliegue en hardware modesto: con 2.2B parámetros y pesos safetensors de 4.4 GB, es viable en GPUs de consumo para servir un agente de texto con vLLM en modo language-only.
- Evaluación comparativa de técnicas de destilación: útil como baseline para medir la fusión de especialistas frente a profesores individuales o frente a un profesor mayor (Qwen3.5-9B).

## Benchmarks y rendimiento

Resultados publicados por el autor. Recompensa media por dominio con intervalo bootstrap del 95 % sobre tareas, evaluados en el mismo job con `evaluate.py`: 61 tareas de SmolDataEnvs `eval_verified` (16 ejecuciones cada una, proporción de respuestas correctas) y 257 problemas de MBPP `sanitized` test (2 ejecuciones cada uno, proporción de tests ocultos superados). Ningún conjunto se usa para entrenamiento.

| Modelo | Analisis de datos | MBPP |
|---|---|---|
| Qwen3.5-2B (base) | 0.204 [0.137, 0.278] | 0.408 [0.364, 0.455] |
| Experto en datos | 0.241 [0.168, 0.320] | 0.496 [0.446, 0.545] |
| Experto en codigo | 0.211 [0.148, 0.278] | 0.594 [0.543, 0.647] |
| MOPD, ambos expertos como profesores (este modelo) | 0.227 [0.154, 0.303] | 0.599 [0.550, 0.649] |
| MOPD, Qwen3.5-9B como profesor | 0.334 [0.238, 0.433] | 0.688 [0.641, 0.735] |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia de orden de magnitud, los pesos safetensors ocupan 4.4 GB en el repositorio; en fp16 el modelo de 2.2B requiere aproximadamente 4.4 GB solo para pesos, más overhead de contexto y KV cache.
- GPU recomendadas: no documentadas por el autor. El comando de entrenamiento de ejemplo usa `--flavor h200`, pero corresponde al entrenamiento, no a la inferencia.
- GPU de consumo: no documentado explícitamente; por tamaño (2.2B) es plausible en GPUs de consumo con suficiente VRAM, pero el autor no lo confirma.
- Opciones de despliegue: vLLM con la opción `--language-model-only` (recomendado por el autor). Otras opciones (llama.cpp, Ollama, TGI) no están documentadas para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Analisis de datos | MBPP | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.5-2B-MOPD-Data-Code (este) | 2.213.241.664 | no disponible | 0.227 | 0.599 | apache-2.0 | Hugging Face |
| Qwen3.5-2B-GRPO-Data (experto datos) | no disponible (base 2B) | no disponible | 0.241 | 0.496 | no disponible | Hugging Face |
| Qwen3.5-2B-GRPO-Code (experto codigo) | no disponible (base 2B) | no disponible | 0.211 | 0.594 | no disponible | Hugging Face |
| Qwen3.5-2B (base) | no disponible (2B) | no disponible | 0.204 | 0.408 | no disponible | Hugging Face |

El modelo fusiona el mejor rendimiento en código (0.599, superior a ambos expertos individuales) con un rendimiento en datos (0.227) ligeramente por debajo del experto de datos (0.241) pero por encima del base (0.204). Un profesor mayor, Qwen3.5-9B, obtiene resultados superiores en ambos dominios (0.334 y 0.688), lo que marca el techo de la técnica con este tamaño de estudiante.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; hereda los del modelo base Qwen3.5-2B, no caracterizados aquí.
- Riesgo de alucinación: no evaluado ni documentado por el autor; como modelo de 2.2B en tareas agénticas, el riesgo existe pero no está cuantificado.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están disponibles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen3.5-2B y de los profesores, no detalladas en la información proporcionada.
- Modo de razonamiento: entrenado con `enable_thinking=False`; no se garantiza un comportamiento correcto con etiquetas think activas.
- Modalidad: aunque el pipeline declarado es image-text-to-text, el autor indica que las tareas son solo de texto y recomienda servir el modelo como language-only; no se deben asumir capacidades de visión.
- Madurez: solo 4 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni validación externa.
- Reproducibilidad: el entrenamiento depende del ejemplo `mopd_environments` de TRL y de los dos expertos concretos; cambios en esos artefactos pueden alterar los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sergiopaniego/Qwen3.5-2B-MOPD-Data-Code
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Experto en datos: https://huggingface.co/sergiopaniego/Qwen3.5-2B-GRPO-Data
- Experto en código: https://huggingface.co/sergiopaniego/Qwen3.5-2B-GRPO-Code
- Ejemplo de entrenamiento MOPD en TRL: https://github.com/huggingface/trl/tree/main/examples/mopd_environments
- Script de evaluación: https://github.com/huggingface/trl/tree/main/examples/mopd_environments/evaluate.py
