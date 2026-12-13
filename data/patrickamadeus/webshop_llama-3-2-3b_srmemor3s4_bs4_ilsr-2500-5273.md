# patrickamadeus/webshop_Llama-3.2-3B_SRmemoR3S4_bs4_ILSR.2500.5273

## Resumen

webshop_Llama-3.2-3B_SRmemoR3S4_bs4_ILSR.2500.5273 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El modelo está especializado en la tarea WebShop, un entorno de compras online simulado en el que un agente debe navegar por un catálogo de productos y completar objetivos sintéticos de compra. No se trata de un modelo de propósito general, sino de un checkpoint intermedio de un experimento de investigación sobre aprendizaje por experiencia imaginada (imagined-experience).

El nombre del repositorio codifica la configuración del entrenamiento: benchmark webshop, modelo base Llama-3.2-3B, brazo experimental SRmemoR3S4, batch efectivo de 4 filas y una etapa ILSR que abarca 5.273 pasos programados. Los pesos publicados corresponden al paso 2.500, es decir, a un 47 % del schedule (aproximadamente 0,47 épocas sobre 21.091 filas). Esto implica que no es un modelo terminado, sino una instantánea intermedia de un proceso de entrenamiento en curso.

El modelo tiene 3.212.749.824 parámetros y un repositorio de 12,9 GB en formato safetensors. Su relevancia es acotada: sirve como artefacto reproducible de un experimento concreto de investigación en agentes basados en modelos de lenguaje, más que como herramienta de producción general. La model card documenta con precisión la procedencia, los datos y la convención de nombres, lo que facilita la trazabilidad del experimento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parámetros totales | 3.212.749.824 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantización | no disponible (pesos publicados en bf16 safetensors) |
| Idiomas soportados | no disponible (heredados del modelo base Llama-3.2-3B-Instruct) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only de 3.212 millones de parámetros con atención causal estándar. Sobre esta base se realiza un ajuste fino completo (no LoRA ni adaptadores) mediante LlamaFactory SFT, con learning rate 1e-5, schedule coseno con un 3 % de warmup por etapa, precisión bf16, optimizador paged AdamW de 8 bits, longitud máxima de 4.096 tokens y semilla 0.

Los datos de entrenamiento de la etapa ILSR combinan 15.678 filas expertas liberadas del dataset osunlp/early-experience (webshop/expert_sft.jsonl) con 5.413 filas de reflexión generadas por el propio Llama-3.2-3B-Instruct base a partir de resultados de MemoSim r3 S4-only, usando un modelo del mundo Qwen3.8-27B, remuestreadas y filtradas según el criterio SRreal (D-108). En total, 21.091 filas mezcladas y barajadas, con batch efectivo de 4 filas por paso. El checkpoint publicado corresponde al paso 2.500 de un schedule de 5.273 pasos, lo que equivale a 0,47 épocas. No se documenta uso de RLHF ni DPO en esta etapa; el proceso es SFT supervisado.

La innovación metodológica del experimento reside en la generación de datos de reflexión a partir de un modelo del mundo y en la convención de nombres que codifica cada etapa del entrenamiento, permitiendo identificar de forma unívoca el estado exacto de los pesos. El repositorio incluye una carpeta resume/ con la configuración exacta, hashes de datasets y el commit de git, lo que garantiza la reproducibilidad.

## Capacidades

- Generación de texto y razonamiento de propósito general, heredados del modelo base Llama-3.2-3B-Instruct.
- Ejecución de tareas de agente en el entorno WebShop: navegación por catálogo, selección de productos y cumplimiento de objetivos de compra sintéticos.
- Razonamiento multi-paso orientado a acciones dentro de un entorno simulado.
- Ajuste específico sobre filas expertas y filas de reflexión, lo que refuerza el comportamiento de planificación en el dominio de compras.
- Capacidades multilingües heredadas del modelo base (no verificadas en este checkpoint).
- No se documenta soporte explícito de tool calling, function calling, visión, audio ni modo thinking en la información disponible.

## Casos de uso

- Investigación en agentes basados en modelos de lenguaje: el checkpoint sirve como referencia reproducible para comparar estrategias de entrenamiento (expertas frente a reflexión) en el benchmark WebShop, gracias a la documentación exacta de datos y configuración.
- Evaluación de aprendizaje por experiencia imaginada: permite reproducir el experimento SRmemoR3S4 y medir el efecto de las filas de reflexión generadas por un modelo del mundo sobre el rendimiento del agente.
- Baseline para ajustes finos en dominios de comercio electrónico: puede utilizarse como punto de partida para experimentos de SFT sobre catálogos y objetivos de compra propios.
- Estudio de checkpoints intermedios: al ser una instantánea del paso 2.500 de 5.273, permite analizar la evolución del aprendizaje a mitad de schedule y comparar con el checkpoint final.
- Reproducción de resultados de benchmark: la model card documenta la evaluación en WebShop (256 episodios, semillas 1000+, 1.000 productos, 15 pasos, temperatura 0,4), lo que facilita la verificación independiente.
- Docencia y divulgación: ejemplo práctico de convención de nombres, trazabilidad de datos y publicación de pesos intermedios en investigación abierta.

## Benchmarks y rendimiento

| Benchmark | Métrica | Resultado |
|---|---|---|
| WebShop (256 episodios, 15 pasos, temperatura 0,4) | Success | 17,6 |
| WebShop (256 episodios, 15 pasos, temperatura 0,4) | Score | 32,6 |

Los resultados corresponden a los pesos del paso 2.500 de 5.273. No se han publicado en la información disponible resultados comparativos con otros modelos ni métricas adicionales (MMLU, HumanEval, GSM8K, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,5 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, entre 8 y 12 GB según longitud de contexto y batch.
- VRAM estimada en cuantización de 8 bits: alrededor de 3,5 a 5 GB; en 4 bits: alrededor de 2 a 3 GB (cuantizaciones no publicadas por el autor, requieren conversión).
- GPU recomendadas: A100, H100 o L40S para entrenamiento e inferencia a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia en bf16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con holgura en bf16; en RTX 3080/4070 (10-12 GB) requiere cuantización o contextos cortos.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers, previa conversión a GGUF si se usa llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRmemoR3S4_bs4_ILSR.2500.5273 | 3.212 M | 4.096 | Agente WebShop (checkpoint intermedio) | llama3.2 | Hugging Face (30 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3.212 M | 128.000 | Propósito general, instrucciones | llama3.2 | Hugging Face (oficial) |
| Qwen2.5-3B-Instruct | ~3.000 M | 32.768 | Propósito general, instrucciones | Apache 2.0 | Hugging Face (oficial) |

La comparación con el modelo base es la más directa: comparten arquitectura y tamaño, pero el checkpoint especializado reduce el contexto efectivo a 4.096 tokens y pierde capacidades generales en favor del dominio WebShop. Frente a Qwen2.5-3B-Instruct, la diferencia principal es la licencia (Apache 2.0 frente a llama3.2) y el enfoque generalista del modelo de Alibaba. No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 2.500 de 5.273, por lo que el entrenamiento no ha finalizado y el rendimiento puede ser inferior al del modelo final del experimento.
- Especialización estrecha: el ajuste está orientado al entorno WebShop; su rendimiento en tareas generales puede degradarse respecto al modelo base.
- Contexto limitado: la longitud máxima de entrenamiento es de 4.096 tokens, inferior a los 128.000 tokens del modelo base, lo que restringe conversaciones y documentos largos.
- Riesgo de alucinación: inherente a los modelos de lenguaje de 3B parámetros; no se documentan mitigaciones específicas.
- Sesgos: no se documentan análisis de sesgo en la información disponible; se heredan los del modelo base y los de los datasets expertos y de reflexión.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución; debe revisarse antes de cualquier despliegue en producción.
- Idiomas: no se documenta qué idiomas conserva el ajuste fino; el entrenamiento se realiza sobre datos en inglés del entorno WebShop.
- Uso en producción: no recomendado como modelo generalista; su valor es principalmente investigador y reproducible.
- Datos de reflexión generados por modelo: las 5.413 filas de reflexión proceden de un modelo del mundo (Qwen3.8-27B) y del propio modelo base, lo que puede introducir sesgos y errores propagados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRmemoR3S4_bs4_ILSR.2500.5273
- Repositorio del experimento: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de experiencia temprana: https://huggingface.co/datasets/osunlp/early-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
