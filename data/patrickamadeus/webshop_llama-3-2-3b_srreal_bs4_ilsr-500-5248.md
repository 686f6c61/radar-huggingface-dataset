# patrickamadeus/webshop_Llama-3.2-3B_SRreal_bs4_ILSR.500.5248

## Resumen

webshop_Llama-3.2-3B_SRreal_bs4_ILSR.500.5248 es un ajuste fino completo del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus, orientado a la tarea de agente en el entorno WebShop. El modelo no es un asistente general, sino un checkpoint intermedio de investigación entrenado para resolver episodios de compra simulada en un catálogo de productos mediante interacción multi-turno con el entorno. Emplea la metodología "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558) y los datos del repositorio osunlp/early-experience.

El entrenamiento combina 15.678 filas expertas procedentes de demostraciones humanas con 5.314 filas de reflexión generadas por el propio modelo base a partir de resultados reales de acciones alternativas ejecutadas en el entorno. Se trata de un ajuste fino supervisado (SFT) de todos los parámetros en bf16, realizado con LlamaFactory y DeepSpeed ZeRO-2 sobre 4 GPU A100 de 40 GB.

El checkpoint publicado corresponde a la actualización 500 de un calendario de 5.248 actualizaciones (0,10 épocas sobre 20.992 filas), por lo que representa un estado temprano del entrenamiento y no el modelo final. Su relevancia es acotada: sirve como artefacto de investigación reproducible para estudiar el aprendizaje de agentes con experiencia temprana, no como modelo de propósito general. La tasa de éxito reportada en el conjunto de test es del 5,9%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 (3,6 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en entrenamiento); contexto nativo del base no especificado en la información disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en bf16) |
| Idiomas soportados | no disponible (hereda el perfil multilingüe del base, sin evaluación específica) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Tamaño del repositorio | 7,2 GB |
| Framework de entrenamiento | LlamaFactory (SFT, full parameters, bf16, gradient checkpointing) |
| Hardware de entrenamiento | 4 x A100 40GB, DeepSpeed ZeRO-2 |
| Optimizador | paged AdamW 8-bit, lr 1e-05, cosine, 3% warmup, seed 0 |
| Batch | 4 filas por actualización (1 por GPU) |
| Checkpoint | actualización 500 de 5.248 (0,10 épocas) |
| Descargas | 36 |
| Likes | 0 |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.2-3B-Instruct, un transformer decoder-only de 3,6 mil millones de parámetros con atención causal estándar y RoPE. El ajuste es completo (no LoRA ni QLoRA): se actualizan todos los parámetros en bf16 con gradient checkpointing, usando LlamaFactory como framework y DeepSpeed ZeRO-2 con paralelismo de datos sobre 4 A100 de 40 GB. El optimizador es paged AdamW de 8 bits con tasa de aprendizaje 1e-05, calendario coseno y 3% de warmup. La pérdida se calcula sobre cada turno del asistente en las filas multi-turno, de modo que cada respuesta es objetivo de entrenamiento.

Los datos de entrenamiento provienen del conjunto osunlp/early-experience (directorio webshop/): 15.678 filas expertas derivadas de demostraciones humanas y 5.314 filas de reflexión. Las reflexiones se generaron haciendo que el modelo base propusiera acciones alternativas para cada estado experto, ejecutándolas en el entorno y pidiendo al propio modelo que escribiera 5 reflexiones con el prompt del artículo (sección 4.3). Se conservaba una reflexión si era completa, evitaba las palabras prohibidas del release y llevaba al mismo modelo a la acción experta; se usaba la primera válida y se descartaba el estado si no había ninguna. El conjunto total asciende a 20.992 filas, lo que explica las 5.248 actualizaciones con batch de 4 (0,10 épocas). No se documenta RLHF ni DPO; es SFT puro sobre datos de agente.

## Capacidades

- Generación de texto y razonamiento conversacional heredados de Llama-3.2-3B-Instruct.
- Actuación como agente en el entorno WebShop: selección de acciones (búsqueda, clic en producto, compra) a partir del estado textual del entorno.
- Razonamiento multi-paso dentro de episodios de hasta 15 pasos.
- Autoreflexión: el modelo fue entrenado con reflexiones generadas por sí mismo sobre consecuencias reales de acciones alternativas.
- Seguimiento de instrucciones en formato de agente (turnos de asistente intercalados con observaciones del entorno).
- Soporte de tool calling: no disponible de forma explícita en la información proporcionada; el base lo soporta, pero este ajuste no lo documenta.
- Capacidades multilingües: no evaluadas; el ajuste se centra en texto en inglés del entorno WebShop.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación en aprendizaje de agentes: reproducir el experimento de "early experience" cargando este checkpoint intermedio y comparándolo con otros puntos del calendario para estudiar la curva de aprendizaje.
- Evaluación de metodologías de reflexión sintética: analizar cómo influyen las reflexiones autogeneradas y filtradas por el modelo base en la tasa de éxito de un agente de compra.
- Baseline para WebShop: usar el checkpoint como referencia de partida (5,9% de éxito) frente a agentes entrenados con RL o con más épocas.
- Estudio de generalización dominio-entrenamiento vs. test: el entrenamiento usa demostraciones humanas sobre el catálogo completo y el test usa objetivos sintéticos sobre 1.000 productos, lo que permite medir la brecha de generalización.
- Depuración de pipelines de SFT con LlamaFactory y DeepSpeed: el repositorio documenta hiperparámetros completos, útil como plantilla reproducible para ajustes de 3B en 4 x A100 40GB.
- Análisis de robustez de agentes con pocos pasos: con un límite de 15 pasos y temperatura 0,4, sirve para estudiar modos de fallo en planificación corta.

## Benchmarks y rendimiento

| Benchmark | Métrica | Resultado |
|---|---|---|
| WebShop (256 episodios, seeds 1000+, 1.000 productos, máx. 15 pasos, temp. 0,4, top-p 1,0) | Tasa de éxito | 5,9% |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otras pruebas de propósito general para este checkpoint. El autor advierte que no existe conjunto de validación separado: los checkpoints se comparan sobre el mismo conjunto de test, por lo que la puntuación del mejor checkpoint es optimista.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 9 y 12 GB según longitud de contexto y batch.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2,5 GB (no se publican versiones cuantizadas oficiales, habría que generarlas).
- GPU recomendadas: A100 40GB u H100 para entrenamiento o evaluación a gran escala; RTX 4090 (24 GB) o RTX 3090 (24 GB) suficientes para inferencia en bf16.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090, RTX 4080 (16 GB) e incluso en GPUs de 12 GB con cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp (tras conversión a GGUF), Ollama (tras conversión), Transformers con accelerate. El formato publicado es safetensors, por lo que requiere conversión para llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRreal_bs4_ILSR.500.5248 | 3,6B | 4.096 (entrenamiento) | Agente WebShop | llama3.2 | Hugging Face, 36 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,6B | 128K (nativo) | Asistente general | llama3.2 | Hugging Face, ampliamente disponible |
| Modelos de agente WebShop del paper Early Experience (Zhang et al.) | no disponible | no disponible | Agente WebShop | no disponible | no disponible |

La comparación con el modelo base es la más directa: mismo tamaño y licencia, pero el base no está especializado en WebShop y este checkpoint no conserva necesariamente el rendimiento general del base tras el ajuste. No se dispone de datos de otros agentes WebShop comparables en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio (actualización 500 de 5.248): no es el modelo final del calendario de entrenamiento y su rendimiento está lejos del óptimo.
- Tasa de éxito baja (5,9%) en el conjunto de test; no apto para producción.
- Sin conjunto de validación separado: la métrica reportada es optimista por selección sobre el mismo test.
- Sesgos: no documentados; hereda los del base Llama-3.2-3B-Instruct, sin evaluación específica.
- Riesgo de alucinación: alto en dominios fuera de WebShop; el ajuste puede degradar capacidades generales del base.
- Limitaciones de idioma: entrenado sobre texto en inglés del entorno WebShop; sin evaluación multilingüe.
- Restricciones de licencia: Llama 3.2 Community License, con condiciones de uso comercial y obligaciones de atribución ("Built with Llama"); revisar antes de cualquier uso comercial.
- Solo se publican pesos, sin estado del optimizador, lo que impide reanudar el entrenamiento desde este punto.
- El formato de agente es específico de WebShop; no se garantiza transferencia a otros entornos sin reentrenamiento.
- Repositorio con muy poca tracción (36 descargas, 0 likes): sin validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRreal_bs4_ILSR.500.5248
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Artículo de referencia (Early Experience): https://arxiv.org/abs/2510.08558
- Dataset osunlp/early-experience: https://huggingface.co/datasets/osunlp/early-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
