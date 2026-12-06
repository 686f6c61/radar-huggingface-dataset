# wayne-SFT/Llama-3.1-8B-Instruct-SFT-WebShop

## Resumen

Llama-3.1-8B-Instruct-SFT-WebShop es un checkpoint de ajuste fino supervisado (SFT) sobre el modelo base `meta-llama/Llama-3.1-8B-Instruct`, desarrollado por el usuario wayne-SFT en el marco de un estudio sobre aprendizaje por refuerzo en entornos agénticos. El modelo está especializado en WebShop, un entorno de compra electrónica simulada en el que un agente debe navegar por un catálogo, buscar productos y completar pedidos a partir de instrucciones en lenguaje natural. No se trata de un modelo de propósito general, sino de una política inicial deliberadamente subentrenada que sirve como punto de partida para experimentos de RL.

La característica más relevante de este checkpoint es su naturaleza intencionadamente temprana: se detuvo el entrenamiento tras solo 23 pasos de optimización de un total de 300, con el objetivo de que la tasa de éxito en validación quedase dentro de una banda predefinida del 20-30%. El checkpoint alcanza un 24,07% de éxito (media de tres semillas de muestreo), lo que lo convierte en una base controlada para estudiar cómo el RL mejora una política débil, evitando partir de un modelo ya saturado.

El modelo conserva la arquitectura y el tamaño del Llama-3.1-8B-Instruct original (8.030.261.248 parámetros), con pesos en F32 guardados tal cual por el entrenador, sin conversión. Su relevancia es fundamentalmente metodológica: documenta con detalle el proceso de selección del checkpoint, las métricas de validación y la comparación con otros puntos de partida del mismo estudio (ALFWorld y WebShop con Llama-3.2-3B y Phi-4-mini).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), ajuste fino completo |
| Parámetros totales | 8.030.261.248 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el entrenamiento usó máximo 2432 tokens) |
| Tipos de cuantización | no disponible (pesos publicados en F32) |
| Idiomas soportados | no disponible |
| Licencia | llama3.1 |
| Formato de pesos | safetensors (291 tensores, F32) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.1-8B-Instruct` (revisión `0e9e39f249a16976918f6564b8830bc894c89659`) y aplica un ajuste fino supervisado de parámetros completos mediante clonación de comportamiento sobre pares (prompt, respuesta). El entrenamiento se realizó con el `fsdp_sft_trainer` de verl (commit `20bd331`, fsdp2) sobre el conjunto `ws_sft_div233`, compuesto por 9614 filas de entrenamiento de WebShop. El esquema preveía 2 épocas de 150 pasos cada una (300 pasos de optimización totales), con batch global de 64 filas por paso (2 GPUs, micro-batch de 4 por GPU) y longitud máxima de secuencia de 2432 tokens.

El optimizador fue AdamW con tasa de aprendizaje pico de 1e-05, betas [0.9, 0.95], weight decay de 0.01, gradient clipping de 1 y un schedule coseno con warm-up lineal de 30 pasos sobre el total de 300. El checkpoint publicado corresponde al paso 23 de 300 (0,15 épocas), tras detener el entrenamiento de forma deliberada en el paso 24. No se aplicó RLHF ni DPO; se trata exclusivamente de SFT por imitación. La semilla de entrenamiento fue 1 y los pesos se guardaron en F32 sin conversión posterior.

## Capacidades

- Generación de texto conversacional multi-turno en el contexto de tareas agénticas de compra electrónica.
- Navegación e interacción con el entorno WebShop: búsqueda de productos, selección de artículos y finalización de pedidos a partir de instrucciones en lenguaje natural.
- Razonamiento multi-paso limitado: las episodios se limitan a un máximo de 15 acciones.
- Capacidad de seguir instrucciones heredada del modelo base Llama-3.1-8B-Instruct, aunque atenuada por el ajuste fino temprano.
- Soporte de tool calling / function calling: no documentado específicamente para este checkpoint (el modelo base lo soporta, pero el ajuste se orienta a acciones de entorno).
- Capacidades multilingües: no documentadas en la información disponible.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Punto de partida para experimentos de RL en entornos agénticos: el modelo sirve como política inicial con una tasa de éxito moderada (24,07%) que permite medir de forma controlada la mejora introducida por algoritmos de refuerzo, evitando el problema de saturación que presentaría un SFT completo.
- Reproducción de estudios sobre clonación de comportamiento: al documentarse con precisión el conjunto de datos, el esquema de entrenamiento y la selección del checkpoint, permite replicar el pipeline SFT en WebShop con las mismas condiciones.
- Comparación de políticas base entre modelos: junto con los checkpoints de Llama-3.2-3B y Phi-4-mini del mismo estudio, facilita comparar cómo distintos modelos base afrontan la misma tarea agéntica antes del RL.
- Investigación en evaluación de agentes: útil para estudiar la varianza entre semillas de muestreo (25,10%, 22,70% y 24,40% en las semillas 0, 1 y 2) y el efecto de la temperatura de muestreo en tareas de compra.
- Desarrollo de entornos de simulación de comercio electrónico: el modelo puede emplearse como agente de referencia en pruebas de plataformas WebShop o entornos similares para validar la dinámica del entorno.
- Estudio de la dinámica de entrenamiento SFT: la tabla de tasas de éxito por paso (desde 0,00% en el paso 5 hasta 45,90% en el paso 30) permite analizar la no monotonicidad del aprendizaje y el efecto del schedule de learning rate.
- Base para ajustes posteriores específicos de dominio: aunque no es un modelo de producción, puede servir como inicialización para fine-tunings orientados a tareas de navegación web o agentes de compra.

## Benchmarks y rendimiento

Los únicos datos de rendimiento disponibles son las tasas de éxito en validación sobre WebShop (objetivos de desarrollo 500-1499, 1000 objetivos, episodios de máximo 15 acciones, muestreo con temperatura 0,4, top-p 1, sin top-k):

| Semilla de muestreo | Éxitos | Tasa de éxito |
|---|---:|---:|
| 0 | 251/1000 | 25,10% |
| 1 | 227/1000 | 22,70% |
| 2 | 244/1000 | 24,40% |
| **Media** | | **24,07%** |

Evolución por paso de optimización (semilla 0):

| Paso | Tasa de éxito (semilla 0) | Media semillas 0, 1, 2 |
|---:|---:|---:|
| 5 | 0,00% | |
| 10 | 11,30% | |
| 15 | 10,10% | |
| 20 | 2,80% | |
| 21 | 31,90% | 32,23% |
| 22 | 34,70% | |
| 23 (este checkpoint) | 25,10% | 24,07% |
| 24 | 38,60% | |
| 25 | 32,10% | |
| 30 | 45,90% | |
| 35 | 25,60% | |
| 40 | 28,50% | |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en F32 (32,1 GB de repositorio), se requieren aproximadamente 32 GB solo para los pesos, más overhead de activaciones y KV cache. En cuantización de 8 bits cabría en torno a 8-9 GB; en 4 bits, en torno a 4,5-5 GB (estimaciones orientativas, no verificadas en la información disponible).
- GPU recomendadas: A100 40/80 GB o H100 para inferencia en F32 sin cuantizar; RTX 4090 (24 GB) para cuantizaciones de 8 bits o inferiores.
- Cabe en GPU de consumo: sí, en cuantizaciones de 8 bits o 4 bits en GPUs con 12-24 GB de VRAM; en F32 no cabe en GPUs de consumo típicas.
- Opciones de despliegue: transformers (librería indicada en la model card), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), vLLM (usado en la evaluación del estudio con temperatura 0,4). No se documenta soporte explícito de llama.cpp u Ollama, aunque al ser un Llama 3.1 estándar podrían convertirse los pesos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

Comparación con los otros puntos de partida del mismo estudio (misma tarea WebShop):

| Modelo | Parámetros | Pasos SFT | Épocas | Éxito validación (media 3 semillas) | Licencia |
|---|---|---:|---:|---:|---|
| Llama-3.1-8B-Instruct-SFT-WebShop (este) | 8,03B | 23 | 0,15 | 24,07% | llama3.1 |
| Llama-3.2-3B-Instruct-SFT-WebShop | ~3B | 25 | 0,17 | 27,17% | llama3.2 |
| Phi-4-mini-instruct-SFT-WebShop | no disponible | 30 | 0,20 | 28,87% | no disponible |

En el entorno ALFWorld, el mismo estudio publica Llama-3.1-8B-Instruct-SFT-ALFWorld (15 pasos, 0,30 épocas, 21,19% de éxito), Llama-3.2-3B-Instruct-SFT-ALFWorld (18 pasos, 13,71%) y Phi-4-mini-instruct-SFT-ALFWorld (20 pasos, 18,51%). No se dispone de comparación con modelos fuera de este estudio en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint deliberadamente subentrenado: solo 23 de 300 pasos de optimización (0,15 épocas). No es un modelo SFT completo ni un modelo de producción.
- Tasa de éxito baja: 24,07% de media en validación, con alta varianza entre semillas (22,70%-25,10%) y comportamiento no monotónico durante el entrenamiento (caídas hasta 2,80% en el paso 20 y subidas hasta 45,90% en el paso 30).
- Especialización estrecha: entrenado exclusivamente en WebShop; no se espera un buen rendimiento fuera de ese entorno sin ajuste adicional.
- Riesgo de alucinación: al ser un modelo de 8B con ajuste temprano, puede generar acciones inválidas o respuestas incoherentes en el entorno.
- Idiomas soportados no documentados; el conjunto de datos de entrenamiento es de WebShop, presumiblemente en inglés, aunque no se confirma.
- Licencia llama3.1: el uso comercial está sujeto a los términos de la licencia de Meta para Llama 3.1, que incluyen restricciones y obligaciones de atribución.
- Pesos en F32 sin conversión: el repositorio ocupa 32,1 GB, lo que dificulta su despliegue sin cuantización previa.
- Sin datos de benchmarks estándar (MMLU, HumanEval, GSM8K) ni evaluación multilingüe.
- El proceso de selección del checkpoint usó la semilla 0, que también participa en la métrica final; las semillas 1 y 2 actúan como verificación no sesgada, pero el tamaño de muestra es limitado (3 semillas).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wayne-SFT/Llama-3.1-8B-Instruct-SFT-WebShop
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Checkpoint ALFWorld Llama-3.2-3B: https://huggingface.co/wayne-SFT/Llama-3.2-3B-Instruct-SFT-ALFWorld
- Checkpoint ALFWorld Phi-4-mini: https://huggingface.co/wayne-SFT/Phi-4-mini-instruct-SFT-ALFWorld
- Checkpoint ALFWorld Llama-3.1-8B: https://huggingface.co/wayne-SFT/Llama-3.1-8B-Instruct-SFT-ALFWorld
- Checkpoint WebShop Llama-3.2-3B: https://huggingface.co/wayne-SFT/Llama-3.2-3B-Instruct-SFT-WebShop
- Checkpoint WebShop Phi-4-mini: https://huggingface.co/wayne-SFT/Phi-4-mini-instruct-SFT-WebShop
- Repositorio verl (entrenador fsdp_sft_trainer): no disponible en la información proporcionada
- Paper o blog del estudio: no disponible en la información proporcionada
