# patrickamadeus/webshop_Llama-3.2-3B_SRmemoR3S4_bs4_ILSR.1000.5273

## Resumen

El modelo `webshop_Llama-3.2-3B_SRmemoR3S4_bs4_ILSR.1000.5273` es un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario patrickamadeus en Hugging Face. Se trata de un checkpoint intermedio de un experimento de investigación orientado al benchmark WebShop (compra online simulada), no de un modelo de propósito general listo para producción. El nombre codifica el benchmark, el modelo base, el brazo experimental (SRmemoR3S4), el tamano de batch efectivo (4 filas por paso) y el estado del entrenamiento: paso 1.000 de una programación de 5.273 pasos.

El modelo parte de la arquitectura Llama 3.2 de 3.212.749.824 parámetros (aproximadamente 3,2 mil millones), un transformer denso con ventana de contexto de 128.000 tokens en su versión original. El ajuste se realizó con LlamaFactory en modalidad SFT, learning rate 1e-5, programación coseno con 3% de warmup, precisión bf16, AdamW 8-bit paginado, longitud máxima de 4.096 tokens y semilla 0. El conjunto de entrenamiento combina 15.678 filas expertas del dataset Early Experience de WebShop con 5.413 filas de reflexión generadas por el propio modelo base a partir de resultados de un world model simulado (MemoSim r3 S4-only, Qwen3.8-27B).

Su relevancia es fundamentalmente metodológica: documenta un pipeline de investigación sobre "experiencia imaginada" (imagined experience) para agentes, donde se generan datos sintéticos de reflexión para mejorar el comportamiento en tareas de compra. El checkpoint publicado está a 0,19 épocas del total (1.000 de 5.273 pasos), por lo que representa un estado temprano del entrenamiento y no una versión final. Con 30 descargas y 0 likes, es un artefacto de investigación de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens en entrenamiento (base Llama 3.2: 128.000 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponibles (heredados del base Llama-3.2-3B-Instruct, sin confirmacion del autor) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Tamano del repositorio | 12,9 GB |
| Paso de entrenamiento | 1.000 de 5.273 (0,19 epocas) |
| Batch efectivo | 4 filas por paso |
| Dataset | 15.678 filas expertas + 5.413 filas de reflexion (21.091 filas) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only denso con atención por grupos (GQA) y RoPE, del que no se modifican los componentes estructurales; el ajuste es un full fine-tune que actualiza todos los pesos. El entrenamiento se realizó con LlamaFactory en modo SFT, con learning rate 1e-5, programación coseno y 3% de warmup por etapa, precisión bf16, optimizador paged AdamW 8-bit, longitud máxima de 4.096 tokens y semilla 0.

Los datos de entrenamiento son el elemento diferenciador. La etapa 1 (`ILSR.1000.5273`) mezcla y baraja 15.678 filas expertas del split `webshop/expert_sft.jsonl` del dataset Early Experience (osunlp) con 5.413 filas de reflexión escritas por el propio Llama-3.2-3B-Instruct base a partir de resultados simulados de MemoSim r3 S4-only, usando Qwen3.8-27B como world model. Las filas de reflexión fueron remuestreadas y filtradas según el criterio SRreal (decisiones D-108 del repositorio). El nombre del brazo, SRmemoR3S4, hace referencia a esta configuración de memoria y simulación. El checkpoint publicado corresponde a un snapshot intermedio: paso 1.000 de 5.273, es decir, 0,19 épocas sobre las 21.091 filas. No se documenta uso de RLHF ni DPO; el entrenamiento es exclusivamente SFT supervisado.

## Capacidades

- Generación de texto y razonamiento heredados de Llama-3.2-3B-Instruct, sin evaluación específica publicada por el autor.
- Ejecución de tareas de agente en entornos WebShop: navegación por catálogo, selección de productos y acciones de compra simulada.
- Formato de instrucciones y diálogo multi-turno (heredado del modelo base Instruct).
- Generación de reflexiones y trazas de razonamiento sobre resultados de episodios, ya que este tipo de datos forma parte del entrenamiento.
- Soporte de tool calling / function calling: no confirmado para este checkpoint; el base Llama-3.2-3B-Instruct lo soporta, pero el ajuste puede haber degradado esta capacidad.
- Capacidades multilingües: no evaluadas; se heredan del base sin garantía.
- Modo thinking explícito, visión o audio: no disponibles.

## Casos de uso

- Investigación en agentes de compra simulada: el modelo sirve como punto de comparación en experimentos con WebShop, ya que su nombre y procedencia documentan exactamente el brazo y el paso de entrenamiento, lo que permite reproducir curvas de aprendizaje.
- Estudio de "experiencia imaginada": útil para analizar si los datos de reflexión sintética (5.413 filas) mejoran el comportamiento frente a entrenar solo con datos expertos, comparando este checkpoint con el base.
- Reproducción de experimentos: el repositorio `resume/` contiene la configuración exacta, hashes de dataset y commit de git, lo que permite reanudar o auditar el entrenamiento en un entorno de investigación.
- Baseline para ajuste fino posterior: al ser un checkpoint intermedio de 3B parámetros, puede servir como inicialización para continuar el entrenamiento en WebShop u otras tareas de agente con recursos limitados.
- Análisis de degradación por sobreajuste temprano: con éxito 0,0 en la evaluación publicada, es útil para estudiar qué falla en las primeras fases del SFT con datos sintéticos.
- Docencia y divulgación: ejemplo real de pipeline de entrenamiento de agentes con LlamaFactory, útil para explicar convenciones de nombrado, gestión de checkpoints y evaluación con verl-agent.
- Despliegue en producción: no recomendado; el modelo no supera ninguna evaluación y está a 0,19 épocas del total.

## Benchmarks y rendimiento

El autor reporta una única evaluación en WebShop: 256 episodios extraídos como validación de verl-agent (semillas 1000+, 1.000 productos, objetivos sintéticos), 15 pasos, temperatura 0,4, sobre los pesos en la actualización 1.000 de 5.273.

| Benchmark | Metrica | Resultado |
|---|---|---|
| WebShop (256 episodios, verl-agent) | Tasa de exito (success) | 0,0 |
| WebShop (256 episodios, verl-agent) | Puntuacion (score) | 3,3 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la información disponible. No se dispone de comparación con el modelo base ni con otras variantes del mismo experimento.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 6,5-7 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, 10-12 GB para contexto de 4.096 tokens.
- VRAM estimada en cuantización de 8 bits: aproximadamente 3,5-4 GB de pesos; en 4 bits, aproximadamente 2-2,5 GB.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluación a gran escala; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia en bf16 con holgura; RTX 4080 (16 GB) o RTX 4070 Ti (12 GB) para cuantización de 8 bits.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB o superiores con cuantización de 8 bits; en 4 bits, en GPUs de 8 GB.
- Opciones de despliegue: llama.cpp y Ollama requieren convertir los pesos safetensors a GGUF (no publicado por el autor); vLLM y TGI soportan safetensors directamente; también es posible usar transformers con `device_map="auto"`.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento WebShop | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRmemoR3S4_bs4_ILSR.1000.5273 | 3,21 B | 4.096 (entrenamiento) | success 0,0; score 3,3 | llama3.2 | Hugging Face (30 descargas) |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,21 B | 128.000 | no disponible en la informacion | llama3.2 | Hugging Face (ampliamente disponible) |
| Qwen2.5-3B-Instruct | 3,09 B | 32.768 | no disponible en la informacion | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,82 B | 128.000 | no disponible en la informacion | MIT | Hugging Face |

La comparación con alternativas de la misma categoría es limitada porque el modelo evaluado es un checkpoint de investigación específico de WebShop y no un modelo de propósito general. No se dispone de resultados de WebShop para los modelos base o alternativos en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio: solo se han completado 1.000 de 5.273 pasos (0,19 épocas); los pesos no representan el resultado final del experimento.
- Rendimiento nulo en la tarea objetivo: éxito 0,0 y puntuación 3,3 en WebShop indican que el modelo no resuelve la tarea en este estado.
- Riesgo de alucinación: heredado de Llama 3.2 3B, agravado por el ajuste con datos sintéticos de reflexión y un entrenamiento incompleto.
- Sesgos: no evaluados por el autor; se heredan los del modelo base, sin auditoría adicional.
- Contexto limitado en entrenamiento: 4.096 tokens, frente a los 128.000 del base; el ajuste puede haber degradado el manejo de contextos largos.
- Idiomas: no documentados; el ajuste se realizó sobre datos en inglés de WebShop, lo que probablemente reduce el rendimiento multilingüe.
- Licencia Llama 3.2: permite uso comercial bajo condiciones, pero exige cumplir la política de uso aceptable y atribuir "Built with Llama"; no es una licencia permisiva tipo Apache o MIT.
- Uso en producción no recomendado: es un artefacto de investigación sin evaluación de robustez, seguridad ni sesgos.
- Soporte de tool calling y agentes generales: no verificado tras el ajuste; el entrenamiento específico en WebShop puede haber estrechado el comportamiento.
- Reproducibilidad: el estado del optimizador no se publica (permanece en la máquina de entrenamiento), por lo que la reanudación exacta requiere reconstruirlo a partir de la configuración en `resume/`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRmemoR3S4_bs4_ILSR.1000.5273
- Repositorio del experimento: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset Early Experience (osunlp): https://huggingface.co/datasets/osunlp/early-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- LlamaFactory (framework de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
- verl-agent (framework de evaluación): https://github.com/volcengine/verl
