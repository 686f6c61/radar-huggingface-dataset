# patrickamadeus/webshop_Llama-3.2-3B_MemoSimInv_bs4_ILSR.3000.5062

## Resumen

webshop_Llama-3.2-3B_MemoSimInv_bs4_ILSR.3000.5062 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El modelo está especializado en la tarea de WebShop, un entorno de compras online simulado en el que un agente debe navegar por un catálogo de productos, seleccionar artículos y completar objetivos de compra expresados en lenguaje natural. No es un modelo de propósito general, sino un checkpoint intermedio de un experimento de investigación sobre aprendizaje por experiencia imaginada (imagined experience) y memorización de transiciones.

El checkpoint corresponde al paso 3.000 de un programa de entrenamiento de 5.062 pasos, es decir, aproximadamente 0,59 épocas sobre un conjunto de 20.246 filas. El modelo parte de la arquitectura transformer decoder-only de Llama 3.2 con 3.212.749.824 parámetros y una longitud de contexto de entrenamiento de 4.096 tokens. Su relevancia es acotada: se trata de un artefacto de investigación reproducible, no de un modelo listo para producción, y su interés principal radica en documentar una receta de SFT con filas de reflexión generadas por un modelo profesor.

La nomenclatura del repositorio codifica el benchmark (webshop), el modelo base (Llama-3.2-3B), el brazo experimental (MemoSimInv), el tamaño de batch efectivo (4) y el estado del schedule (ILSR.3000.5062). Los pesos se distribuyen únicamente en formato safetensors, sin versión GGUF ni cuantizaciones publicadas, y el estado del optimizador no se incluye en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.212.749.824 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | No disponible (solo safetensors en bf16) |
| Idiomas soportados | No disponible (hereda los del modelo base; no declarado en la model card) |
| Licencia | Llama 3.2 Community License (license: llama3.2) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only denso con normalización RMSNorm, activación SwiGLU y atención con RoPE. No se introducen modificaciones arquitectónicas: el cambio respecto al base es exclusivamente de pesos, obtenidos mediante SFT con LlamaFactory. La configuración de entrenamiento incluye learning rate 1e-5, schedule coseno con 3% de warmup por etapa, precisión bf16, AdamW 8-bit paginado, longitud máxima de 4.096 tokens y semilla 0.

El conjunto de entrenamiento de la etapa ILSR combina 15.678 filas expertas publicadas (osunlp/early-experience, webshop/expert_sft.jsonl) con 4.568 filas de reflexión generadas por Qwen3.8-27B-FP8 a partir de resultados de MemoSim r2, usando Qwen3.8-27B como modelo del mundo. Las alternativas inválidas se representan como la página sin cambios (MEMOSIM_INVALID=unchanged, decisión D-125) y el conjunto se filtró con el modelo base (decisiones D-108 y D-122). El total son 20.246 filas barajadas conjuntamente, y el checkpoint del paso 3.000 equivale a 0,59 épocas. El batch efectivo es de 4 filas por actualización del optimizador.

## Capacidades

- Generación de texto y razonamiento de propósito general heredados de Llama-3.2-3B-Instruct, aunque el ajuste fino está orientado a una única tarea.
- Ejecución de episodios de WebShop: interpretación de objetivos de compra en lenguaje natural, navegación por páginas de resultados y selección de productos.
- Generación de acciones estructuradas sobre el entorno (búsqueda, clic en resultados, selección de opciones de producto).
- Razonamiento multi-paso dentro de un episodio, con hasta 15 pasos por episodio en la evaluación publicada.
- No se documenta soporte de tool calling ni function calling genérico más allá de la interfaz del entorno WebShop.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (thinking mode).
- Capacidades multilingües no declaradas; el entrenamiento se realizó sobre datos en inglés del benchmark WebShop.

## Casos de uso

- Investigación en agentes de compra: el modelo sirve como referencia reproducible para estudiar cómo el SFT con filas de reflexión afecta a la tasa de éxito en WebShop, comparando el brazo MemoSimInv con otras variantes del mismo proyecto.
- Reproducción de experimentos: al incluir `resume/` con la configuración exacta, hashes del dataset y commit de git, permite replicar el entrenamiento y verificar los resultados publicados.
- Evaluación de técnicas de datos sintéticos: las 4.568 filas de reflexión generadas por un modelo profesor de 27B permiten medir el impacto de la destilación de razonamiento en un modelo de 3B.
- Baseline para comparativas de agentes: útil como punto de partida en estudios que comparen políticas entrenadas con SFT frente a políticas entrenadas con RL en entornos de compra.
- Análisis de currículos de entrenamiento: el checkpoint intermedio (paso 3.000 de 5.062) permite estudiar la evolución del rendimiento a lo largo del schedule.
- Docencia y divulgación: ejemplo concreto de nomenclatura de checkpoints, procedencia de datos y configuración de SFT en un repositorio de Hugging Face.

## Benchmarks y rendimiento

Los únicos resultados publicados corresponden a la evaluación en WebShop descrita en la model card: 256 episodios muestreados como la validación de verl-agent (semillas 1000+, 1.000 productos, objetivos sintéticos), 15 pasos por episodio y temperatura 0,4.

| Benchmark | Metrica | Resultado |
|---|---|---|
| WebShop (256 episodios, 15 pasos, temp. 0,4) | Tasa de exito | 27,7 |
| WebShop (256 episodios, 15 pasos, temp. 0,4) | Score | 59,3 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks de propósito general en la información disponible. Tampoco se ofrecen comparaciones con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,5 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB para contextos de 4.096 tokens.
- VRAM estimada en cuantización de 8 bits: alrededor de 3,5-4 GB de pesos; en 4 bits, alrededor de 2 GB. No obstante, el autor no publica versiones cuantizadas, por lo que habría que generarlas a partir de los safetensors.
- GPU recomendadas: A100 40/80 GB, H100 o L40S para entrenamiento y evaluación a escala; para inferencia basta una RTX 4090, RTX 3090 o incluso una RTX 4070 Ti en cuantización de 4 bits.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en bf16 y en tarjetas con 4-6 GB en cuantización de 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama, previa conversión a GGUF; también transformers con `device_map="auto"`.
- Latencia y throughput: no disponibles. No se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_MemoSimInv (este) | 3,21B | 4.096 | Agente WebShop (checkpoint intermedio) | Llama 3.2 | Hugging Face (28 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | 128.000 | Proposito general, instrucciones | Llama 3.2 | Hugging Face (oficial) |
| Qwen2.5-3B-Instruct | 3,09B | 32.768 | Proposito general, instrucciones | Apache 2.0 | Hugging Face (oficial) |

La comparación con el modelo base es la más informativa: este checkpoint reduce el contexto efectivo a 4.096 tokens y sustituye el comportamiento conversacional general por una política específica de WebShop, con una tasa de éxito del 27,7. Frente a Qwen2.5-3B-Instruct, la diferencia principal es la licencia (Apache 2.0 frente a Llama 3.2) y el propósito: el modelo de Qwen no está especializado en agentes de compra. No se dispone de comparaciones directas de rendimiento en WebShop entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 3.000 de 5.062), no el modelo final del schedule; el rendimiento puede no representar el del entrenamiento completo.
- Especializado exclusivamente en WebShop: fuera de ese entorno, su comportamiento no está caracterizado y probablemente degrade respecto al modelo base.
- No se declaran idiomas soportados; el entrenamiento usa datos en inglés, por lo que el rendimiento en castellano no está garantizado.
- Riesgo de alucinación en la selección de productos y en la interpretación de objetivos, especialmente con objetivos sintéticos.
- Sesgos heredados de Llama-3.2-3B-Instruct y del catálogo de productos de WebShop, que no se han auditado en la model card.
- La licencia Llama 3.2 impone restricciones de uso comercial y obligaciones de atribución; debe revisarse antes de cualquier despliegue en producción.
- El estado del optimizador no se incluye, por lo que reanudar el entrenamiento exactamente desde el paso 3.000 requiere reconstruirlo.
- El repositorio tiene 28 descargas y 0 likes, sin señales de validación por parte de la comunidad.
- No hay versiones cuantizadas publicadas ni pipeline declarado, lo que añade trabajo de conversión para su despliegue.
- El modelo profesor que generó las filas de reflexión (Qwen3.8-27B-FP8) no es un modelo público verificable en la información disponible, lo que limita la reproducibilidad completa del dataset.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_MemoSimInv_bs4_ILSR.3000.5062
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset experto de referencia: https://huggingface.co/datasets/osunlp/early-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
