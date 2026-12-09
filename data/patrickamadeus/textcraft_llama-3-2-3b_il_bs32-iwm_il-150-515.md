# patrickamadeus/textcraft_Llama-3.2-3B_IL_bs32-iwm_IL.150.515

## Resumen

`textcraft_Llama-3.2-3B_IL_bs32-iwm_IL.150.515` es un ajuste fino completo del modelo instructivo `meta-llama/Llama-3.2-3B-Instruct` de Meta, publicado por el usuario patrickamadeus en Hugging Face. El modelo está especializado en la tarea de textcraft, un entorno de razonamiento basado en texto en el que el modelo debe generar acciones a partir de un estado dado, siguiendo un paradigma de aprendizaje por imitación (imitation learning) sobre trayectorias expertas.

El entrenamiento se realizó con LlamaFactory mediante SFT, partiendo del modelo instructivo y entrenando sobre 2.992 trayectorias expertas publicadas (una fila por paso estado-acción). Los pesos publicados corresponden a una instantánea del paso 150 de un calendario de 515 pasos, es decir, aproximadamente 1,60 épocas sobre el conjunto de datos. El nombre del repositorio codifica toda esta información de entrenamiento de forma explícita.

Con 3.606.752.256 parámetros y un tamaño de repositorio de 7,2 GB en safetensors, es un modelo compacto orientado a una tarea concreta más que a uso conversacional general. Su relevancia es acotada: sirve como referencia reproducible de un experimento de imitación en un benchmark específico, no como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, ajuste fino completo) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens durante entrenamiento (max length); contexto nativo del modelo base: no disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (el repositorio solo contiene safetensors en bf16; no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | No disponible (no se declaran idiomas en la model card) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only denso de aproximadamente 3,6 mil millones de parámetros. No se introduce ninguna modificación arquitectónica: se conserva la arquitectura del modelo base y lo que cambia son los pesos tras el entrenamiento supervisado.

El entrenamiento se realizó con LlamaFactory en modalidad SFT con ajuste completo, tasa de aprendizaje 1e-5, calendario coseno con un 3 % de warmup por etapa, precisión bf16, AdamW paginado de 8 bits, longitud máxima de 4.096 tokens y semilla 0. El conjunto de datos son 2.992 trayectorias expertas liberadas del entorno textcraft (fichero `osunlp/early-experience` → `textcraft/expert_sft.jsonl`), con una fila por paso estado-acción. El lote efectivo es de 32 filas por actualización del optimizador. Los pesos publicados son una instantánea del paso 150 de un total de 515, lo que equivale a 1,60 épocas sobre las 2.992 filas. No se menciona RLHF ni DPO en la información disponible.

## Capacidades

- Generación de acciones en el entorno textcraft: dado un estado textual, el modelo produce la siguiente acción según el formato aprendido de las trayectorias expertas.
- Razonamiento multi-paso en entornos de texto: el protocolo de evaluación usa episodios de 20 rondas, lo que implica mantener coherencia a lo largo de una secuencia de acciones.
- Ajuste sobre comportamiento experto: imita la política de las trayectorias expertas liberadas, no una política aprendida por refuerzo.
- Herencia de capacidades del modelo base: al ser un ajuste fino completo de Llama-3.2-3B-Instruct, conserva en principio las capacidades del modelo instructivo (generación de texto, instrucciones), aunque el ajuste puede degradarlas parcialmente al estar especializado en una tarea concreta.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Capacidades especiales (visión, audio, modo thinking): no disponibles.

## Casos de uso

- Investigación en aprendizaje por imitación: el modelo sirve como referencia reproducible para estudiar cómo un ajuste fino completo sobre trayectorias expertas afecta al rendimiento en un entorno de acciones textuales, con hiperparámetros y pasos documentados en el nombre del repositorio.
- Evaluación de políticas en textcraft: se puede usar para comparar el éxito alcanzado (52,9 sobre 170 objetivos) con otras políticas, checkpoints intermedios o métodos alternativos de entrenamiento.
- Reproducción de experimentos: el nombre codifica benchmark, modelo base, método, lote y calendario, lo que facilita replicar o extender el entrenamiento con LlamaFactory.
- Generación de trayectorias sintéticas: las acciones producidas pueden emplearse para aumentar datos de entrenamiento en entornos de razonamiento textual similares, siempre con validación posterior.
- Estudio de checkpoints intermedios: al ser una instantánea del paso 150 de 515, permite analizar el efecto del entrenamiento parcial frente a un ajuste completo.
- Base para ajustes posteriores: al ser un modelo pequeño (3,6 B) y con licencia llama3.2, puede servir de punto de partida para experimentos de ajuste en tareas de agentes textuales con recursos limitados.

## Benchmarks y rendimiento

Resultados publicados en la model card para textcraft (170 objetivos sin trayectoria liberada, un episodio por objetivo, 20 rondas, temperatura 0,4):

| Benchmark | Métrica | Resultado |
|---|---|---|
| textcraft | Tasa de éxito (%) | 52,9 |

Los pesos evaluados corresponden a la actualización 150 de 515. No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, los 3,6 B de parámetros ocupan aproximadamente 7,2 GB solo en pesos; con caché KV y overhead, se recomienda al menos 10-12 GB de VRAM en bf16.
- Cuantización: no se publican versiones cuantizadas; para reducir VRAM habría que generarlas (por ejemplo, GGUF de 4 bits, que dejaría los pesos en torno a 2 GB).
- GPU recomendadas: A100, H100 o L40S para despliegue en bf16 con holgura; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes en bf16.
- GPU de consumo: cabe en GPUs de consumo con 12 GB o más en bf16 (RTX 3060 12 GB, RTX 4070 Ti, RTX 4080); con cuantización de 4 bits cabría en GPUs de 6-8 GB, aunque esas versiones no están publicadas.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama (estos dos últimos requieren convertir los pesos a GGUF, no incluido en el repositorio), o transformers directamente.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| textcraft_Llama-3.2-3B_IL (este modelo) | 3,6 B | 4.096 (entrenamiento) | textcraft, imitación | llama3.2 | Hugging Face, 35 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,6 B | no disponible en la información | propósito general, instructivo | llama3.2 | Hugging Face, ampliamente disponible |
| Modelos de la familia textcraft de otros autores | no disponible | no disponible | textcraft | no disponible | no disponible |

La comparación con alternativas de la misma tarea no está disponible en la información proporcionada; el único punto de referencia claro es el modelo base, del que este ajuste hereda arquitectura y licencia.

## Limitaciones y advertencias

- Es una instantánea intermedia (paso 150 de 515), no el modelo final del calendario de entrenamiento; su rendimiento puede no representar el de un ajuste completo.
- El ajuste está especializado en textcraft y puede degradar las capacidades conversacionales generales del modelo base.
- Riesgo de alucinación y de generar acciones inválidas fuera de la distribución de las trayectorias expertas; la tasa de éxito publicada es del 52,9 %, por lo que falla en casi la mitad de los objetivos evaluados.
- No se declaran idiomas soportados ni sesgos conocidos; al derivar de Llama-3.2, hereda los sesgos del modelo base, no documentados aquí.
- La licencia llama3.2 impone condiciones de uso (política de uso aceptable de Meta) que deben revisarse antes de cualquier uso comercial.
- No se publican versiones cuantizadas ni datos de latencia/throughput, lo que limita la planificación de despliegue en producción.
- El repositorio tiene un uso muy bajo (35 descargas, 0 likes) y no cuenta con validación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/textcraft_Llama-3.2-3B_IL_bs32-iwm_IL.150.515
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de trayectorias expertas: https://huggingface.co/datasets/osunlp/early-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- LlamaFactory (herramienta de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
