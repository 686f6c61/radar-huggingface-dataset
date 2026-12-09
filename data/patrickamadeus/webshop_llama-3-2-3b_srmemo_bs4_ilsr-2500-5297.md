# patrickamadeus/webshop_Llama-3.2-3B_SRmemo_bs4_ILSR.2500.5297

## Resumen

`webshop_Llama-3.2-3B_SRmemo_bs4_ILSR.2500.5297` es un ajuste fino completo (full fine-tune) del modelo `meta-llama/Llama-3.2-3B-Instruct` de Meta, publicado por el usuario patrickamadeus. El modelo está especializado en la tarea WebShop, un entorno de compras online simulado en el que un agente debe navegar por un catálogo, buscar productos y completar objetivos de compra expresados en lenguaje natural. No es un modelo de propósito general: es un artefacto de investigación que representa un punto de control intermedio de un experimento de aprendizaje por imitación con reflexión (ILSR, imitation learning with self-reflection).

El checkpoint corresponde al paso 2.500 de una programación de 5.297 pasos, es decir, aproximadamente 0,47 épocas sobre un conjunto de 21.185 filas. El nombre del repositorio codifica toda la configuración del entrenamiento: benchmark (`webshop`), modelo base (`Llama-3.2-3B`), brazo experimental (`SRmemo`), tamaño de lote efectivo (`bs4`) y la etiqueta de etapa (`ILSR.2500.5297`). El autor mantiene la convención de nombres y la trazabilidad del experimento en el repositorio GitHub `patrickamadeus/imagined-experience`.

Su relevancia es acotada pero clara para quien investiga agentes LLM en entornos interactivos: ofrece pesos reproducibles de un experimento concreto, con hashes de dataset, configuración exacta y commit de git en la carpeta `resume/`, lo que facilita la replicación. Con 29 descargas y 0 likes, es un modelo de nicho sin validación comunitaria amplia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (repo en safetensors bf16) |
| Idiomas soportados | no disponible (el base es multilingüe, pero no se documenta para este fine-tune) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de 3.212 millones de parámetros. El ajuste es completo (no LoRA ni QLoRA), realizado con LlamaFactory SFT en bf16, con AdamW paginado de 8 bits, learning rate 1e-5, programación coseno con 3% de warmup por etapa, longitud máxima de 4.096 tokens y semilla 0. El lote efectivo es de 4 filas por paso de optimizador.

Los datos de la etapa 1 (`ILSR`) combinan 15.678 filas expertas liberadas del dataset Early Experience de WebShop (`osunlp/early-experience`, archivo `webshop/expert_sft.jsonl`) con 5.507 filas de reflexión generadas por el propio Llama-3.2-3B-Instruct base a partir de resultados de MemoSim r2, usando un modelo del mundo Qwen3.8-27B, remuestreadas y filtradas según el criterio SRreal (decisión D-108 del proyecto). En total, 21.185 filas mezcladas y barajadas. El checkpoint subido es una instantánea en el paso 2.500 de 5.297, por lo que el entrenamiento no está terminado en estos pesos.

## Capacidades

- Generación de texto y razonamiento de propósito general heredados de Llama-3.2-3B-Instruct.
- Ejecución de la tarea WebShop: interpretar objetivos de compra en lenguaje natural, emitir acciones de búsqueda y navegación sobre un catálogo de productos y seleccionar artículos.
- Aprendizaje por imitación de trayectorias expertas más reflexión sobre resultados simulados (ILSR con memoria).
- Soporte de conversación multi-turno dentro del entorno de agente (hasta 15 pasos por episodio en la evaluación reportada).
- No se documenta soporte específico de tool calling, function calling, visión, audio ni modo thinking explícito para este fine-tune.

## Casos de uso

- Investigación en agentes LLM para entornos interactivos: usar el checkpoint como línea base reproducible en experimentos de WebShop, comparando el paso 2.500 con el modelo base o con el checkpoint final de la programación.
- Estudio de aprendizaje por imitación con reflexión: analizar cómo influyen las 5.507 filas de reflexión generadas por el propio modelo sobre las 15.678 filas expertas en el comportamiento del agente.
- Replicación de experimentos: la carpeta `resume/` contiene configuración exacta, hashes de dataset y commit de git, lo que permite reconstruir el entrenamiento y verificar resultados.
- Evaluación de agentes en comercio electrónico simulado: medir éxito y puntuación en WebShop con el protocolo de validación de verl-agent (256 episodios, semillas 1000+, 1.000 productos, 15 pasos, temperatura 0,4).
- Generación de trayectorias sintéticas: emplear el modelo para producir rollouts de navegación de compras que sirvan como datos de entrenamiento o de análisis cualitativo.
- Docencia y demostraciones: ilustrar el ciclo completo de un proyecto de fine-tuning de agentes (dataset, configuración, checkpoints intermedios, métricas) con un artefacto pequeño que cabe en una GPU de consumo.

## Benchmarks y rendimiento

Evaluación reportada por el autor en WebShop, con 256 episodios de validación al estilo verl-agent (semillas 1000+, 1.000 productos, objetivos sintéticos), 15 pasos y temperatura 0,4:

| Metrica | Valor |
|---|---|
| Tasa de exito (success) | 19,9 |
| Puntuacion (score) | 31,4 |
| Checkpoint | paso 2.500 de 5.297 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni comparaciones numéricas con otros modelos en esta ficha.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 6,5-7 GB solo para pesos, más overhead de activaciones y caché KV; con contexto de 4.096 tokens conviene reservar 10-12 GB.
- En cuantización de 8 bits: aproximadamente 3,5-4 GB de pesos; en 4 bits, alrededor de 2 GB, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: A100, H100 o L40S para entrenamiento y evaluación a escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia en bf16.
- Cabe en GPU de consumo: sí, en tarjetas con 12 GB o más en bf16, y en 8 GB con cuantización de 8 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama tras convertir los pesos a GGUF; el repo solo incluye safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRmemo_bs4_ILSR.2500.5297 | 3,21 B | 4.096 | Agente WebShop (checkpoint intermedio) | llama3.2 | Hugging Face, 29 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,21 B | 128.000 | Propósito general, instrucciones | llama3.2 | Hugging Face, ampliamente usado |
| osunlp/early-experience (WebShop expert) | no disponible | no disponible | Trayectorias expertas WebShop | no disponible | Hugging Face |

La comparación más directa es con el modelo base: este fine-tune sacrifica generalidad y ventana de contexto (4.096 frente a 128.000) a cambio de especialización en WebShop, con un éxito del 19,9 % reportado. No se dispone de cifras del modelo base en el mismo protocolo para cuantificar la mejora.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 2.500 de 5.297, por lo que no representan el modelo final del experimento.
- Especialización estrecha: el modelo está entrenado para WebShop y su rendimiento fuera de ese entorno no está documentado; no debe usarse como asistente general sin validación.
- Ventana de contexto limitada a 4.096 tokens por el entrenamiento, muy inferior a la del modelo base.
- Sin validación comunitaria: 0 likes y 29 descargas; no hay evaluaciones independientes.
- Riesgo de alucinación y de acciones inválidas en el entorno, propio de agentes entrenados por imitación con datos parciales (0,47 épocas).
- Idiomas soportados no documentados para este fine-tune; los datos de entrenamiento son presumiblemente en inglés.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución ("Built with Llama"); conviene revisar los términos antes de cualquier despliegue en producción.
- El estado del optimizador no está incluido; reanudar el entrenamiento exacto requiere la configuración de `resume/` y la máquina original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRmemo_bs4_ILSR.2500.5297
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Dataset de experiencias expertas WebShop: https://huggingface.co/datasets/osunlp/early-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
