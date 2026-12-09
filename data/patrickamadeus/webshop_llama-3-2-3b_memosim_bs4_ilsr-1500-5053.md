# patrickamadeus/webshop_Llama-3.2-3B_MemoSim_bs4_ILSR.1500.5053

## Resumen

webshop_Llama-3.2-3B_MemoSim_bs4_ILSR.1500.5053 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El modelo está especializado en la tarea WebShop, un entorno de compras online simulado en el que un agente debe navegar por un catálogo de productos y completar objetivos de compra expresados en lenguaje natural. Forma parte de un experimento de investigación más amplio sobre "experiencia imaginada" (imagined experience) y simulación de memoria, alojado en el repositorio github.com/patrickamadeus/imagined-experience.

El checkpoint publicado corresponde al paso 1.500 de un calendario de 5.053 pasos, es decir, aproximadamente 0,30 épocas sobre un conjunto de 20.212 filas. La nomenclatura del nombre codifica el benchmark (webshop), el modelo base (Llama-3.2-3B), el brazo experimental (MemoSim), el tamano de batch efectivo (4) y la etapa de entrenamiento (ILSR). Se trata, por tanto, de un snapshot intermedio de un proceso de entrenamiento por imitación con filas de reflexión generadas por un modelo profesor.

Con 3.212.749.824 parámetros y un repositorio de 12,9 GB, el modelo hereda la arquitectura transformer decoder-only de Llama 3.2 y la licencia llama3.2. Su relevancia es fundamentalmente de investigación: documenta una receta concreta de ajuste fino supervisado (SFT) con LlamaFactory sobre datos expertos y de reflexión, y publica resultados preliminares en el entorno WebShop (éxito 2,7, puntuación 6,5 sobre 256 episodios). No es un modelo de propósito general ni un lanzamiento de producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parámetros totales | 3.212.749.824 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantización | no disponible (el repo solo contiene safetensors en bf16) |
| Idiomas soportados | no disponible (hereda el multilingüismo del base Llama 3.2, no declarado por el autor) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only de 3.212.749.824 parámetros con atención causal estándar. No se trata de una arquitectura MoE ni híbrida; el autor no introduce modificaciones estructurales, sino que reentrena todos los pesos del modelo base. El entrenamiento se realizó con LlamaFactory en modo SFT, con learning rate 1e-5, schedule coseno con 3 % de warmup por etapa, precisión bf16, optimizador paged AdamW de 8 bits, longitud máxima de 4.096 tokens y semilla 0.

Los datos de la etapa publicada (ILSR) combinan 15.678 filas expertas del dataset osunlp/early-experience (webshop/expert_sft.jsonl) con 4.534 filas de reflexión generadas por Qwen3.8-27B-FP8 a partir de resultados del brazo MemoSim r2, filtradas con el modelo base según las decisiones D-108 y D-122 del proyecto. En total, 20.212 filas mezcladas y barajadas, lo que equivale a 0,30 épocas en el paso 1.500 del calendario de 5.053 pasos. El checkpoint es, por tanto, un snapshot intermedio: el estado del optimizador no se publica, solo los pesos, y el directorio `resume/` del repo contiene la configuración exacta, los hashes de los datasets y el commit de git.

## Capacidades

- Generación de texto y razonamiento de propósito general heredados de Llama-3.2-3B-Instruct, aunque el ajuste fino está orientado a una tarea concreta.
- Ejecución de episodios de compra en el entorno WebShop: navegación por catálogo, búsqueda de productos y selección de artículos para cumplir un objetivo.
- Formato de acciones estructuradas propio de WebShop (comandos de búsqueda y clic), aprendido por imitación de trayectorias expertas y de reflexión.
- Soporte de tool calling y function calling: no disponible de forma explícita en la información proporcionada; el ajuste fino puede haber degradado esta capacidad del modelo base.
- Soporte de agentes y razonamiento multi-paso: sí, en el contexto acotado de WebShop (episodios de hasta 15 pasos según la evaluación).
- Capacidades multilingües: no declaradas por el autor; se heredan potencialmente del base, sin garantía tras el ajuste fino.
- Capacidades especiales (thinking mode, visión, audio): no disponible.

## Casos de uso

- Investigación en agentes de compra simulada: el modelo sirve como política de referencia para reproducir experimentos en WebShop, comparando el brazo MemoSim con otras variantes del proyecto imagined-experience.
- Evaluación de recetas de SFT con datos de reflexión: permite estudiar cómo influyen las 4.534 filas de reflexión generadas por un modelo profesor (Qwen3.8-27B-FP8) frente a las 15.678 filas expertas en el rendimiento del agente.
- Línea base para ajustes finos posteriores: al ser un snapshot intermedio con licencia llama3.2, puede usarse como punto de partida para continuar el entrenamiento o para comparar checkpoints en distintos pasos del calendario.
- Estudio de la degradación de capacidades generales: útil para medir cuánto pierde un Llama-3.2-3B-Instruct en tareas generales tras un ajuste fino completo y especializado en una única tarea.
- Reproducibilidad de experimentos: el repo incluye configuración, hashes de datasets y commit de git, lo que facilita replicar el entrenamiento en entornos de investigación con LlamaFactory.
- Docencia y divulgación sobre agentes LLM: el modelo y su nomenclatura documentada permiten ilustrar el ciclo completo de datos expertos, datos sintéticos de reflexión y evaluación en un entorno de referencia.

## Benchmarks y rendimiento

| Benchmark | Métrica | Resultado |
|---|---|---|
| WebShop (256 episodios, seeds 1000+, 1.000 productos, objetivos sintéticos, 15 pasos, temperatura 0,4) | Tasa de éxito | 2,7 |
| WebShop (mismas condiciones) | Puntuación | 6,5 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los resultados corresponden a los pesos en la actualización 1.500 de 5.053, es decir, a un modelo a un 30 % del calendario previsto.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,5 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB para contextos de 4.096 tokens.
- VRAM estimada en cuantización de 8 bits: alrededor de 3,5-4 GB de pesos; en 4 bits, alrededor de 2-2,5 GB. El autor no publica versiones cuantizadas, por lo que habría que generarlas.
- GPU recomendadas: A100, H100 o L40S para despliegue en producción con bf16 y concurrencia; RTX 4090 o RTX 3090 para inferencia individual en bf16.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB), RTX 3090 (24 GB) e incluso en GPUs de 12 GB si se cuantiza a 8 bits; en 4 bits podría caber en 8 GB, aunque sin datos publicados de calidad tras cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama son compatibles con la arquitectura Llama 3.2; sería necesario convertir los safetensors a GGUF para llama.cpp y Ollama.
- Latencia y throughput estimados: no disponible; el autor no publica mediciones de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_MemoSim_bs4_ILSR.1500.5053 | 3.212.749.824 | 4.096 | WebShop (agente de compras) | llama3.2 | Hugging Face, 30 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3.212.749.824 | 128.000 (según model card oficial) | Propósito general, instrucciones | llama3.2 | Hugging Face, ampliamente distribuido |
| Qwen2.5-3B-Instruct | ~3.090 millones | 32.768 | Propósito general, instrucciones | Apache 2.0 | Hugging Face |
| osunlp/WebShop agentes de referencia | no disponible | no disponible | WebShop | varía según el modelo | Repositorio osunlp |

La comparación directa con el modelo base es la más informativa: el ajuste fino reduce el contexto efectivo de entrenamiento a 4.096 tokens y especializa el modelo en una tarea, a costa de posibles pérdidas en capacidades generales. Frente a Qwen2.5-3B-Instruct, la diferencia principal es la licencia (llama3.2 frente a Apache 2.0) y la especialización. No se dispone de resultados comparables de otros agentes WebShop en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 1.500 de 5.053), no un modelo final; su rendimiento puede mejorar sustancialmente en pasos posteriores del calendario.
- Los resultados publicados (éxito 2,7, puntuación 6,5) son preliminares y proceden de una única configuración de evaluación (256 episodios, temperatura 0,4, 15 pasos); no hay intervalos de confianza ni comparación con líneas base.
- El ajuste fino completo sobre una tarea concreta puede degradar capacidades generales del modelo base (razonamiento, código, multilingüismo); no se han publicado evaluaciones que lo cuantifiquen.
- Riesgo de alucinación y de sobreajuste a los formatos de acción de WebShop; fuera de ese entorno, el comportamiento no está caracterizado.
- Idiomas soportados no declarados; el entrenamiento se realizó presumiblemente en inglés (dataset WebShop), lo que puede reducir el rendimiento en castellano.
- Licencia llama3.2: permite uso comercial con condiciones, pero requiere cumplir la política de uso aceptable de Meta y conservar los avisos de atribución; conviene revisar los términos antes de un despliegue en producción.
- El estado del optimizador no se publica, lo que limita la reanudación exacta del entrenamiento desde este checkpoint.
- El modelo no está pensado para producción: no hay versiones cuantizadas oficiales, ni mediciones de latencia, ni pipeline declarado en Hugging Face.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_MemoSim_bs4_ILSR.1500.5053
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Dataset de experiencia temprana: https://huggingface.co/datasets/osunlp/early-experience
- Documentación de LlamaFactory: https://github.com/hiyouga/LLaMA-Factory
- Entorno WebShop (verl-agent): https://github.com/langfengQ/verl-agent
