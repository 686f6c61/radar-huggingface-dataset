# vovcik007/bank-decider

## Resumen

Bank Decider es un adaptador LoRA con una cabeza de punteros (pointer head) entrenado sobre modelos de la familia Qwen3.5 para realizar tareas de decisión en ucraniano. No es un modelo generativo al uso: en lugar de producir texto token a token, el sistema selecciona una opción entre varias candidatas (choice), asigna una puntuación (score) o devuelve una salida de rechazo (noul), con cero tokens generados en la inferencia. Lo desarrolla el usuario vovcik007 y se publica bajo el identificador vovcik007/bank-decider en Hugging Face.

El repositorio contiene dos variantes de checkpoint: una basada en Qwen/Qwen3.5-2B con LoRA de rango 2 y alpha 4, y otra basada en Qwen/Qwen3.5-0.8B con LoRA de rango 32 y alpha 16. Ambas incluyen el adaptador, la cabeza de punteros (head.pt con proyecciones lineales query y option), el tokenizador, un fichero model.json con la revisión exacta del modelo base y la temperatura de calibración, y métricas de evaluación.

La relevancia del proyecto reside en su enfoque: convertir un modelo de lenguaje pequeño en un clasificador de decisiones calibrado, con temperatura de escalado ajustada para reducir el error de calibración (ECE). Está orientado a un dominio concreto (decisiones bancarias en ucraniano) y prioriza latencia y coste computacional bajos frente a la generación libre de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5) con adaptador LoRA y cabeza de punteros lineal (query/option) |
| Parametros totales | No disponible (depende del base: Qwen3.5-2B o Qwen3.5-0.8B; el adaptador LoRA es de rango bajo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (entrenamiento con QLoRA; no se documentan formatos de cuantizacion para inferencia) |
| Idiomas soportados | Ucraniano (uk) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adapter_model.safetensors) y head.pt (PyTorch) |

## Arquitectura y entrenamiento

El sistema combina un modelo base Qwen3.5 (decoder-only transformer) con un adaptador LoRA entrenado mediante QLoRA, es decir, con cuantizacion del modelo base durante el ajuste. Sobre las representaciones del modelo se aplica una cabeza de punteros compuesta por dos proyecciones lineales, query y option, que puntuan cada opción candidata y permiten seleccionar una sin generar tokens. La inferencia aplica una temperatura de calibración T guardada en el checkpoint para escalar las puntuaciones.

El entrenamiento se realizó sobre el dataset vovcik007/bank-decider-dataset, descrito por el autor como parcialmente sintético, parcialmente traducido y parcialmente manual. No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO. La innovación destacable es el enfoque de decisión con cero tokens generados y la calibración explícita de la temperatura, que se refleja en las métricas ECE reportadas.

## Capacidades

- Clasificación de decisiones en ucraniano con tres modos de salida: choice (selección de opción), score (puntuación) y noul (rechazo o ausencia de decisión).
- Selección de opción entre candidatas mediante cabeza de punteros, sin generación autoregresiva de texto.
- Puntuación calibrada de opciones, con temperatura de escalado ajustada para mejorar la calibración probabilística.
- Inferencia de latencia baja al no producir tokens de salida.
- Soporte de dos tamaños de modelo base (0.8B y 2B) para distintos compromisos de coste y precisión.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Clasificación de solicitudes bancarias: el modelo puede decidir entre opciones predefinidas (por ejemplo, tipos de producto o rutas de tramitación) sin generar texto, lo que reduce latencia y coste en un pipeline de atención al cliente.
- Enrutamiento de tickets o consultas: dado un conjunto de categorías candidatas, la cabeza de punteros selecciona la más probable y la temperatura calibrada permite fijar umbrales de confianza para derivar casos ambiguos a revisión humana.
- Puntuación de relevancia o prioridad: el modo score permite ordenar opciones (por ejemplo, urgencia de una incidencia) y usar el valor calibrado como señal en sistemas de triaje.
- Detección de casos fuera de dominio: el modo noul permite rechazar entradas que no encajan en ninguna opción, útil para evitar decisiones erróneas en producción.
- Evaluación de riesgo con umbrales calibrados: la ECE reportada (0.1197 en la variante 2B) facilita el uso de las probabilidades como entrada en reglas de negocio con umbrales definidos.
- Despliegue en entornos con recursos limitados: la variante de 0.8B con LoRA permite ejecutar el sistema en hardware modesto para tareas de decisión de alto volumen.
- Integración en APIs HTTP: el repositorio del autor documenta un endpoint POST /v1/systemone para servir el modelo en producción.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card:

| Variante | Base | LoRA | Temperatura T | Test accuracy | Test NLL (cal) | Test ECE (cal) | Challenge accuracy |
|---|---|---|---:|---:|---:|---:|---:|
| qwen3.5-2b-r2-a4 | Qwen3.5-2B | r=2, alpha=4 | 2.8184 | 0.8060 | 0.8909 | 0.1197 | 0.6250 |
| qwen3.5-0.8b-r32-a16 | Qwen3.5-0.8B | r=32, alpha=16 | 2.3714 | 0.7894 | 1.0948 | 0.1397 | 0.4583 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al tratarse de un modelo base de 0.8B o 2B con adaptador LoRA, la inferencia es viable en GPU consumer, aunque no se documentan requisitos concretos.
- GPU recomendadas: no disponible; por tamaño, una RTX 4090 o superior es suficiente para ambas variantes, y la de 0.8B podría ejecutarse en GPU de gama media.
- Cabe en GPU consumer: sí, previsiblemente en ambas variantes por el tamaño del modelo base, si bien el autor no publica cifras de VRAM.
- Opciones de despliegue: el autor proporciona predict.py (CLI interactivo), un endpoint HTTP POST /v1/systemone y scripts para Windows, macOS y Linux. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; el diseño con cero tokens generados sugiere latencia baja, pero no se aportan medidas.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de decisión con cabeza de punteros y calibración en ucraniano. Como referencia de familia, el modelo base Qwen3.5 (0.8B y 2B) es un transformer decoder-only multilingüe, pero no se dispone de datos comparativos de rendimiento en esta ficha.

## Limitaciones y advertencias

- El modelo está especializado en un dominio concreto (decisiones bancarias) y en un único idioma (ucraniano); su rendimiento fuera de ese ámbito no está documentado.
- La licencia no está disponible, por lo que no puede confirmarse el uso comercial; debe verificarse antes de cualquier despliegue en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación externa conocida.
- El dataset es parcialmente sintético, lo que puede introducir sesgos o artefactos en las decisiones aprendidas.
- La accuracy en el conjunto challenge es notablemente inferior a la del test (0.6250 y 0.4583), lo que indica degradación en casos difíciles o fuera de distribución.
- No se documentan la longitud de contexto, los formatos de cuantización ni los requisitos de hardware, lo que dificulta planificar el despliegue.
- Al no generar texto, el modelo no es adecuado para tareas generativas, de resumen o de conversación abierta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vovcik007/bank-decider
- Dataset: https://huggingface.co/vovcik007/bank-decider-dataset
- Repositorio GitHub (código, notebooks, informes e instrucciones): https://github.com/vovcik007/Bank_Decider
- Modelo base (variante 2B): https://huggingface.co/Qwen/Qwen3.5-2B
- Modelo base (variante 0.8B): https://huggingface.co/Qwen/Qwen3.5-0.8B
