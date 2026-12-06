# replayRL/qwen3-1.7b-polaris-replay-all-chrono-step131

## Resumen

qwen3-1.7b-polaris-replay-all-chrono-step131 es un checkpoint intermedio de un experimento de investigación denominado replayRL, desarrollado por el usuario replayRL. Se trata de un ajuste fino del modelo base Qwen/Qwen3-1.7B-Base (1.720.574.976 parámetros) obtenido mediante *replay* de máxima verosimilitud sobre los rollouts archivados de un entrenamiento online previo con MaxRL (una variante de RL con verl) en el entorno Polaris-53K de problemas matemáticos.

El modelo no es un modelo de propósito general listo para producción, sino una pieza de un estudio metodológico: compara si reentrenar con máxima verosimilitud las respuestas generadas por el run online reproduce el comportamiento del checkpoint online en el mismo paso. El checkpoint corresponde al paso 131 de un replay cronológico de todas las respuestas de los pasos online 1 a 131, en orden de generación, con 131 actualizaciones a learning rate 1e-6.

Su relevancia es, por tanto, experimental: sirve para estudiar la dinámica de RL sobre modelos pequeños y la fidelidad del *replay* supervisado frente al entrenamiento con recompensa. No hay evaluación publicada ni licencia declarada, lo que limita su uso fuera del ámbito de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3), segun modelo base |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen3-1.7B-Base soporta contexto nativo de 32.768 tokens, ampliable; dato no confirmado en esta ficha) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3-1.7B-Base, un transformer decoder-only denso de aproximadamente 1.700 millones de parámetros. Sobre esa base se aplica un ajuste fino supervisado por *replay*: se toman los rollouts archivados del run online (256 prompts x 16 rollouts por paso, temperatura 1.0, tope de 4.096 tokens por respuesta) y se reentrenan en orden cronológico con pérdida de máxima verosimilitud (NLL promediada por token). Las recompensas del run original solo se usan para seleccionar qué respuestas se replican; no entran en la función de pérdida.

Los hiperparámetros documentados son AdamW con weight decay 0.01, gradient clipping 1.0, learning rate 1e-6 y una actualización por cada paso archivado (131 en total). El entorno de entrenamiento es Polaris-53K, un conjunto de 53.257 prompts de matemáticas. El run online de referencia usó MaxRL con verl, gradient clipping 0.3, sin término KL y learning rate 1e-6. No se documentan innovaciones arquitectónicas adicionales; el valor del experimento está en la metodología de replay, no en cambios de arquitectura.

## Capacidades

- Generación de texto conversacional y de razonamiento matemático, heredadas del modelo base y del entrenamiento sobre Polaris-53K.
- Resolución de problemas matemáticos de estilo competición, dado el dominio del dataset de entrenamiento.
- Generación de código y texto general: capacidad heredada del Qwen3-1.7B-Base, aunque no evaluada en este checkpoint.
- Soporte de tool calling / function calling: no disponible (no documentado en la información proporcionada).
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad verificada; el entrenamiento es de replay supervisado, no de agentes.
- Capacidades multilingües: no disponibles (no documentadas).
- Modo thinking, visión o audio: no disponible (no documentado).

## Casos de uso

- Investigación sobre métodos de RL: el checkpoint permite comparar, paso a paso, la trayectoria de un run online con recompensa frente a un replay supervisado de sus propias respuestas, aislando el efecto de la señal de recompensa.
- Estudio de fidelidad del replay: sirve para medir cuánto del comportamiento aprendido por RL se recupera solo con máxima verosimilitud sobre las rollouts seleccionadas, un problema relevante para pipelines de destilación de políticas.
- Reproducibilidad de experimentos: al publicarse junto al archivo de rollouts (replayRL/rollouts-qwen3-1.7b-polaris-maxrl), permite reproducir y auditar el entrenamiento en hardware modesto.
- Benchmarking de modelos pequeños en matemáticas: con 1.700 millones de parámetros puede ejecutarse en una sola GPU consumer para pruebas exploratorias de razonamiento matemático, siempre que se valide su calidad primero.
- Análisis de dinámica de entrenamiento: los checkpoints intermedios (como este paso 131) permiten trazar curvas de pérdida y comportamiento a lo largo del replay.
- Docencia y formación: útil como ejemplo práctico de pipeline RL (verl + MaxRL) y de replay supervisado en cursos de aprendizaje por refuerzo aplicado a LLM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente "Not evaluated yet".

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,5 GB solo para pesos (1.720 millones de parámetros x 2 bytes), más overhead de activaciones y caché KV; en la práctica, entre 4 y 6 GB según longitud de contexto y batch.
- VRAM estimada en cuantización de 8 bits: alrededor de 2 GB para pesos; en 4 bits, alrededor de 1 GB (cuantizaciones no publicadas por el autor, requerirían conversión propia).
- GPU recomendadas: cualquier GPU con 8 GB o más (RTX 3060/4060, RTX 4070, RTX 4090) para inferencia en precisión reducida; A100/H100 no son necesarias para este tamaño.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 8 GB o más, especialmente con cuantización.
- Opciones de despliegue: transformers (soporte nativo, según la librería declarada), text-generation-inference (tag endpoints_compatible), y previsiblemente llama.cpp/Ollama/vLLM tras conversión a GGUF o carga directa, aunque no está documentado por el autor.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-1.7b-polaris-replay-all-chrono-step131 | 1,72 B | no disponible | Replay supervisado sobre rollouts de MaxRL (Polaris-53K) | no disponible | Hugging Face, 0 descargas |
| Qwen/Qwen3-1.7B-Base | 1,72 B | 32.768 tokens (nativo, segun documentacion del modelo base) | Preentrenamiento general | Apache 2.0 (segun el modelo base) | Hugging Face, ampliamente usado |
| Qwen/Qwen3-1.7B (instruct) | 1,72 B | 32.768 tokens (nativo) | Post-entrenamiento con RLHF/instrucciones | Apache 2.0 | Hugging Face, ampliamente usado |
| Checkpoint online del mismo run (paso 131) | 1,72 B | no disponible | MaxRL online con recompensa | no disponible | Referenciado en la model card, no enlazado directamente |

La comparación relevante es interna al experimento: este checkpoint debe contrastarse con el checkpoint online del paso 131 del run MaxRL, que es precisamente el objetivo del estudio. Frente al Qwen3-1.7B-Base, la diferencia es el ajuste sobre Polaris-53K; frente al instruct, carece de post-entrenamiento conversacional verificado.

## Limitaciones y advertencias

- No evaluado: no hay métricas de calidad, por lo que no debe usarse en producción sin una evaluación propia.
- Licencia no declarada: no se especifica licencia, lo que impide asumir derechos de uso comercial; hay que contactar con el autor o consultar la licencia del modelo base (Apache 2.0 en Qwen3-1.7B-Base, pero no confirmada aquí para este derivado).
- Es un checkpoint intermedio de un experimento de investigación, no un modelo final; su comportamiento puede ser inestable o incompleto.
- Dominio restringido: entrenado sobre prompts de matemáticas (Polaris-53K); el rendimiento fuera de ese dominio no está verificado.
- Riesgo de alucinación: inherente a los modelos de 1,7 B sin evaluación; el replay supervisado puede reproducir errores de las rollouts originales.
- Idiomas: no documentados; no se garantiza un buen rendimiento en castellano ni en otros idiomas distintos del inglés.
- Sin datos de sesgos: no se ha realizado ninguna auditoría de sesgo.
- Sin soporte documentado de tool calling, agentes ni modo thinking; no asumir estas capacidades.
- El archivo de rollouts asociado es necesario para reproducir el entrenamiento; sin él, el checkpoint solo sirve para inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/replayRL/qwen3-1.7b-polaris-replay-all-chrono-step131
- Dataset de rollouts: https://huggingface.co/datasets/replayRL/rollouts-qwen3-1.7b-polaris-maxrl
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Repositorio verl (framework de RL usado en el run online): https://github.com/volcengine/verl
- Paper de Qwen3 (referencia del modelo base): https://arxiv.org/abs/2505.09388
