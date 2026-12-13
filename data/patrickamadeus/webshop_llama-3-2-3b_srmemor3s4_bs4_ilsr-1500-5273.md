# patrickamadeus/webshop_Llama-3.2-3B_SRmemoR3S4_bs4_ILSR.1500.5273

## Resumen

webshop_Llama-3.2-3B_SRmemoR3S4_bs4_ILSR.1500.5273 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct realizado por el usuario patrickamadeus. No se trata de un modelo de propósito general, sino de un checkpoint experimental orientado a la tarea WebShop (compra online simulada), entrenado dentro de un pipeline de investigación sobre experiencias sintéticas y reflexión que el autor documenta en el repositorio github.com/patrickamadeus/imagined-experience. El checkpoint publicado corresponde al paso 1.500 de una planificación de 5.273 pasos, es decir, aproximadamente el 28% del entrenamiento previsto.

El modelo conserva la arquitectura original de Llama 3.2 3B Instruct (transformer decoder-only denso, 3.212.749.824 parámetros según los pesos en safetensors) y se distribuye bajo la licencia llama3.2. Su interés es fundamentalmente de investigación: permite reproducir y auditar un estado intermedio de un experimento de SFT sobre agentes que operan en entornos de compra, más que servir como modelo listo para producción general.

La relevancia actual es limitada fuera del contexto del experimento: se trata de un snapshot intermedio, con 22 descargas y sin métricas comparativas publicadas frente a otros modelos, pero resulta útil para quienes estudian el entrenamiento de agentes con datos de experto más datos de reflexión generados sintéticamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.2) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en entrenamiento) |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors en bf16) |
| Idiomas soportados | no disponible (heredados del modelo base Llama 3.2, sin evaluación específica) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only denso de 3,2 mil millones de parámetros, y se somete a un ajuste fino completo (no LoRA) mediante LlamaFactory SFT. La configuración declarada es: learning rate 1e-5, schedule coseno con 3% de warmup por etapa, precisión bf16, optimizador paged AdamW de 8 bits, longitud máxima de 4.096 tokens y semilla 0. El entrenamiento se organiza en etapas; la publicada es la primera (ILSR), con batch efectivo de 4 filas por paso.

El dataset de esta etapa combina 15.678 filas de experto del conjunto osunlp/early-experience (webshop/expert_sft.jsonl) con 5.413 filas de reflexión generadas por el propio Llama-3.2-3B-Instruct base a partir de resultados de MemoSim r3 S4-only usando un modelo del mundo Qwen3.8-27B, remuestreadas y filtradas según el criterio SRreal (decisiones D-108 del repositorio). En total son 21.091 filas mezcladas y barajadas, lo que equivale a 0,28 épocas sobre ese conjunto. El checkpoint corresponde al paso 1.500 de 5.273, por lo que el modelo no ha completado el plan de entrenamiento.

## Capacidades

- Generación de texto y razonamiento conversacional heredados de Llama 3.2 3B Instruct.
- Ejecución de tareas de agente en el entorno WebShop: interpretar instrucciones de compra, navegar por un catálogo y seleccionar productos.
- Seguimiento de instrucciones multi-paso dentro de episodios de interacción con el entorno.
- Aprendizaje de conductas de experto combinadas con datos de reflexión sintética (el arm SRmemoR3S4 del experimento).
- Soporte de tool calling y function calling: no documentado específicamente para este checkpoint.
- Capacidades multimodales, de audio o visión: no disponibles.
- Modo de razonamiento extendido (etiquetas think): no documentado.

## Casos de uso

- Investigación sobre agentes de compra: el modelo sirve para reproducir el estado intermedio del experimento y analizar cómo evoluciona la política del agente en WebShop entre el paso 1.500 y el final del schedule.
- Evaluación de datos sintéticos de reflexión: permite comparar el efecto de mezclar filas de experto con filas generadas por el modelo base en el rendimiento de la tarea, aislando la contribución del arm SRmemoR3S4.
- Reproducibilidad de experimentos: al incluir la configuración exacta, hashes de dataset y commit de git en la carpeta resume/, se puede reanudar el entrenamiento o auditar la receta.
- Estudio de checkpoints intermedios: útil para analizar fenómenos de olvido catastrófico o de especialización temprana en tareas de agente con presupuestos de cómputo limitados.
- Prototipado de entornos WebShop en laboratorio: con 3,2B parámetros y contexto de 4.096 tokens, puede ejecutarse en una GPU de consumo para pruebas de bucle cerrado con el simulador.
- Docencia y formación: ejemplo práctico de full fine-tune con LlamaFactory sobre un modelo pequeño y de licencia Llama, adecuado para cursos de ajuste fino y evaluación de agentes.

## Benchmarks y rendimiento

Resultados declarados por el autor en WebShop, con 256 episodios extraídos como validación de verl-agent (semillas 1000+, 1.000 productos, objetivos sintéticos), 15 pasos y temperatura 0,4, para los pesos en la actualización 1.500 de 5.273:

| Benchmark | Métrica | Valor |
|---|---|---|
| WebShop | Success | 9,0 |
| WebShop | Score | 20,2 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones con el modelo base o con otros checkpoints del mismo experimento.

## Requisitos de hardware

- VRAM estimada en bf16: en torno a 6,4 GB solo para pesos, más memoria para activaciones y caché KV; con contexto de 4.096 tokens se recomienda al menos 10-12 GB en bf16.
- VRAM estimada en cuantización de 8 bits: aproximadamente 3,5-4 GB de pesos, con un total práctico de 6-8 GB.
- VRAM estimada en cuantización de 4 bits: aproximadamente 2 GB de pesos, con un total práctico de 4-6 GB.
- GPU recomendadas: A100 40/80 GB, H100 para entrenamiento o evaluación a gran escala; RTX 4090, RTX 3090, RTX 4080 y RTX 4070 Ti para inferencia en bf16 o cuantizado.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más usando cuantización de 8 o 4 bits; en bf16 se recomienda 12 GB o más.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama (previa conversión a GGUF, no incluida en el repo), así como transformers con accelerate para evaluación.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRmemoR3S4_bs4_ILSR.1500.5273 | 3,2B | 4.096 | llama3.2 | Hugging Face (22 descargas) | Checkpoint intermedio, especializado en WebShop |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128.000 | llama3.2 | Hugging Face (ampliamente disponible) | Modelo base de propósito general |
| Qwen2.5-3B-Instruct | 3,1B | 32.768 | Apache 2.0 | Hugging Face | Alternativa generalista con licencia permisiva |
| Gemma-2-2B-it | 2,6B | 8.192 | Gemma | Hugging Face | Alternativa de tamaño similar para instrucciones |

La comparación directa de rendimiento no está disponible: el autor solo publica métricas en WebShop para este checkpoint, sin evaluar el modelo base ni alternativas en la misma configuración.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 1.500 de 5.273, por lo que el modelo no ha completado el entrenamiento previsto y su rendimiento puede ser inferior al de un modelo totalmente entrenado.
- Especialización estrecha: el ajuste está orientado a WebShop; su comportamiento en tareas generales puede degradarse respecto al modelo base.
- Datos de reflexión sintéticos: parte del entrenamiento usa filas generadas por el propio modelo base con un modelo del mundo Qwen3.8-27B, lo que puede introducir sesgos y errores propagados.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni de tasas de alucinación; el uso en producción requeriría validación adicional.
- Idiomas: no se documenta el soporte multilingüe específico de este checkpoint; se hereda del modelo base sin evaluación.
- Contexto limitado: 4.096 tokens de entrenamiento, muy por debajo de los 128.000 tokens del Llama 3.2 3B Instruct original.
- Licencia llama3.2: el uso comercial está sujeto a los términos de la licencia Llama 3.2, que incluyen restricciones y obligaciones de atribución; conviene revisarla antes de desplegar.
- Sin garantías de mantenimiento: el autor no publica pipeline, demo ni soporte; el repo incluye solo pesos y configuración de reanudación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRmemoR3S4_bs4_ILSR.1500.5273
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del experimento: https://github.com/patrickamadeus/imagined-experience
- Dataset de experto WebShop: https://huggingface.co/datasets/osunlp/early-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
