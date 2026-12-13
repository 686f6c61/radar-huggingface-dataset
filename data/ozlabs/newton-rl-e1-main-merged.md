# OzLabs/newton-rl-e1-main-merged

## Resumen

Newton-RL (E1) es un ajuste fino del modelo `gpt-oss-20b` de OpenAI, desarrollado por OzLabs para la competición White Circle Halo (pista `ft-gpt-oss`). El modelo está especializado en descubrimiento científico activo: en lugar de limitarse a responder preguntas, interactúa con un entorno simulado mediante llamadas a herramientas (`experiment`, `fit`, `submit_model`) para descubrir leyes físicas ocultas a partir de observaciones ruidosas bajo un presupuesto fijo de experimentos. Se entrenó con la librería Halo 1.3.0 mediante GRPO ambiental (variante DAPO sin KL, con R3 routing replay) sobre un dataset generado proceduralmente.

Arquitectura y tamaño heredados íntegramente del modelo base: `gpt-oss-20b` es un transformer con mezcla de expertos (MoE) de 20.914.757.184 parámetros totales y aproximadamente 3.6 mil millones de parámetros activos. El ajuste se realizó con LoRA de rango 32 que posteriormente se fusionó en los pesos base, por lo que el checkpoint publicado es un modelo denso estándar en safetensors, sin adaptadores separados.

La relevancia de esta ficha es acotada: se trata de un modelo de investigación con 48 descargas y 0 likes, orientado a una tarea muy concreta (inferencia de leyes simbólicas en entornos ruidosos) y con limitaciones reconocidas por el propio autor (recuperación simbólica exacta del 0-5%). No es un modelo de propósito general y su uso en producción fuera del dominio de descubrimiento científico no está justificado por los datos disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (gpt-oss-20b), armonía response format |
| Parametros totales | 20.914.757.184 |
| Parametros activos | ~3.6B (heredado del base gpt-oss-20b) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MXFP4 nativa en capas MoE (heredada del base); otras no documentadas |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/gpt-oss-20b-BF16`, un transformer con mezcla de expertos entrenado originalmente por OpenAI con cuantización MXFP4 nativa en las capas MoE. Sobre esa base, OzLabs aplicó un ajuste LoRA de rango 32 (128 pasos, learning rate 1e-5) que después fusionó en los pesos, generando un checkpoint único en safetensors de 41.9 GB en el repositorio. El entrenamiento utilizó GRPO ambiental con la variante DAPO sin término KL y R3 routing replay, una técnica que replica las decisiones de enrutamiento de expertos para estabilizar el aprendizaje por refuerzo en arquitecturas MoE.

El dataset, `OzLabs/newton-rl-bundle`, se generó proceduralmente mediante `scripts/newton_rl/build_datasets.py`. La tarea consiste en un bucle de agente: el modelo llama a `experiment(inputs)` para sondear un mundo físico oculto y ruidoso bajo un presupuesto fijo, prueba fórmulas candidatas con `fit(expression)` y finalmente envía una ley con `submit_model(expression)`, que se evalúa sobre 64 puntos ocultos. La recompensa es `R0 = clip(1 − NMSE, 0, 1)`. No se documenta el número de tokens de entrenamiento ni la composición detallada del dataset más allá de su generación procedural.

## Capacidades

- Descubrimiento científico activo: sondeo de entornos simulados mediante la herramienta `experiment(inputs)` con presupuesto limitado.
- Ajuste y validación de expresiones candidatas mediante `fit(expression)`.
- Envío de leyes finales mediante `submit_model(expression)`, evaluadas por error cuadrático medio normalizado.
- Razonamiento multi-paso y uso de herramientas en bucle agéntico (heredado del base gpt-oss).
- Capacidades generales del base gpt-oss-20b: generación de texto, razonamiento, código y matemáticas (el autor reporta un 95.0% de retención en una evaluación de capacidad general de 60 ítems).
- Modo de razonamiento configurable (low, medium, high) y cadena de pensamiento completa, heredados del base.
- Soporte de function calling y salidas estructuradas, heredado del base.

## Casos de uso

- Descubrimiento de leyes físicas en entornos simulados: el modelo es adecuado para pipelines de investigación donde se dispone de un simulador con presupuesto de experimentos y se busca inferir relaciones funcionales entre variables, usando el bucle experiment-fit-submit.
- Ajuste de modelos empíricos con presupuesto limitado: en escenarios donde cada medición tiene coste (laboratorio, simulación cara), el modelo selecciona qué entradas probar de forma auto-seleccionada, lo que reduce el número de experimentos necesarios frente a un muestreo uniforme.
- Automatización de experimentación en diseño de materiales o química computacional: integrado como agente que propone configuraciones, las evalúa contra un simulador y refina expresiones analíticas.
- Investigación en aprendizaje por refuerzo: el checkpoint y la receta (config `e1_active_main.yaml`, semilla 42) sirven como referencia reproducible para estudiar GRPO ambiental sobre modelos MoE con routing replay.
- Evaluación de agentes científicos: el modelo puede usarse como baseline en benchmarks de descubrimiento de leyes, dado que el autor publica el script de evaluación (`eval_standalone.sh`) y las métricas por semilla.
- Prototipado de asistentes de laboratorio: con las capacidades generales del base retenidas al 95%, puede gestionar conversaciones técnicas multi-turno además de la tarea específica de descubrimiento.

## Benchmarks y rendimiento

Resultados publicados por el autor (R0 = clip(1 − NMSE, 0, 1), media de 3 semillas):

| Evaluación | Base | E1 |
|---|---|---|
| Estructuras no vistas, B=8, auto-seleccionado | 0.2855 | 0.5161 |
| Estructuras no vistas, B=4, auto-seleccionado | 0.1977 | 0.3373 |
| In-distribution, B=8, auto-seleccionado | 0.2071 | 0.4900 |
| Capacidad general (60 ítems) | 95.0% | 95.0% |

El autor indica que con B=2 el modelo no supera al base. La recuperación simbólica exacta se mantiene baja (0-5%). No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el base gpt-oss-20b cabe en aproximadamente 16 GB gracias a la cuantización MXFP4 nativa; el checkpoint publicado en safetensors BF16 requiere del orden de 42 GB, por lo que conviene recuantizar o usar la variante MXFP4.
- GPU recomendadas: H100 o H200 para evaluación completa (el script del autor usa 1× H200 y tarda unos 12 minutos); A100 80 GB para el checkpoint en BF16.
- GPU de consumo: viable en RTX 4090 (24 GB) si se usa la cuantización MXFP4 del base; el safetensors BF16 completo no cabe.
- Opciones de despliegue: transformers (con el chat template de armonía), vLLM con servidor compatible con OpenAI, y `transformers serve`. No se documenta soporte explícito de llama.cpp u Ollama para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia |
|---|---|---|---|---|
| Newton-RL E1 (este) | 20.9B (3.6B activos) | no disponible | Descubrimiento científico activo | Apache-2.0 |
| gpt-oss-20b (base) | 21B (3.6B activos) | no disponible | Propósito general, agentes | Apache-2.0 |
| gpt-oss-120b | 117B (5.1B activos) | no disponible | Propósito general, alta capacidad | Apache-2.0 |

La comparación con alternativas especializadas en descubrimiento científico (por ejemplo, modelos entrenados para regresión simbólica) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Recuperación simbólica exacta baja: el propio autor reporta 0-5% de acierto en la forma exacta de la ley.
- Con presupuesto B=2 el modelo no supera al base, por lo que su ventaja depende de disponer de al menos 4-8 experimentos.
- Es un modelo de investigación con muy poca adopción (48 descargas, 0 likes) y sin validación externa independiente.
- Riesgo de alucinación inherente al base gpt-oss-20b, especialmente en dominios fuera del entorno de entrenamiento.
- Idiomas soportados no documentados; el entrenamiento se centró en una tarea sintética, no en cobertura multilingüe.
- Requiere el formato de respuesta armonía; usarlo con otro formato produce resultados incorrectos según la model card del base.
- Licencia Apache-2.0 permite uso comercial, pero la especialización limitada hace desaconsejable su despliegue en producción fuera del dominio de descubrimiento científico.
- No se documentan sesgos específicos del ajuste; los sesgos del base gpt-oss-20b se heredan sin mitigación adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OzLabs/newton-rl-e1-main-merged
- Writeup: https://huggingface.co/spaces/OzLabs/newton-rl
- Código y receta: https://github.com/ozlabsai/halo/tree/newton-rl
- Dataset: https://huggingface.co/datasets/OzLabs/newton-rl-bundle
- Demo en vivo: https://huggingface.co/spaces/guychuk/newton-rl-live
- Librería Halo: https://github.com/whitecircle/halo
- Modelo base: https://huggingface.co/unsloth/gpt-oss-20b-BF16
- gpt-oss-20b original: https://huggingface.co/openai/gpt-oss-20b
- Formato armonía: https://github.com/openai/harmony
- System card de gpt-oss: https://openai.com/index/gpt-oss-model-card
