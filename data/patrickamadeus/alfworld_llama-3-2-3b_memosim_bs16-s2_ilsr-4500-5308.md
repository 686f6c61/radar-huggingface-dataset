# patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16-s2_ILSR.4500.5308

## Resumen

alfworld_Llama-3.2-3B_MemoSim_bs16-s2_ILSR.4500.5308 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El modelo está especializado en la resolución de tareas de ALFWorld, un entorno de referencia (benchmark) de tareas domésticas en texto basado en TextWorld, donde un agente debe completar objetivos como colocar objetos en sus ubicaciones correctas mediante comandos en lenguaje natural. El sufijo del nombre indica la receta de entrenamiento: la variante MemoSim, un batch efectivo de 16 filas por paso y una etapa de SFT con filas de experto y de reflexión mezcladas (ILSR) que se detuvo en el paso 4.500 de un total de 5.308.

Se trata de un modelo denso de 3.606.752.256 parámetros, con la arquitectura transformer decoder-only propia de la familia Llama 3.2, entrenado con LlamaFactory mediante SFT, learning rate 1e-5, programación coseno con un 3% de warmup, precisión bf16, AdamW paginado de 8 bits y una longitud máxima de 4.096 tokens. El resultado reportado por el autor es un 82,0% de éxito en 128 episodios del split "seen" de ALFWorld, evaluados con 50 pasos y temperatura 0,4.

Su relevancia es acotada pero concreta: es un artefacto de investigación que documenta de forma muy detallada la receta de entrenamiento y el checkpoint exacto, lo que lo hace útil para reproducir experimentos de agentes sobre ALFWorld y para estudiar el efecto del entrenamiento con filas de reflexión generadas por un modelo mayor (Qwen3.8-27B-FP8). No es un modelo de propósito general ni está pensado para despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento; la ventana nativa de Llama 3.2 3B es 128K, no verificada para este ajuste) |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors en bf16) |
| Idiomas soportados | no disponible (hereda los de Llama 3.2, sin confirmación del autor) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only denso con atención por grupos (GQA) y RoPE, y se ajusta de forma completa (todos los pesos) mediante SFT con LlamaFactory. El entrenamiento usa learning rate 1e-5, programación coseno con un 3% de warmup por etapa, bf16, AdamW paginado de 8 bits, longitud máxima de 4.096 tokens y semilla 0. El batch efectivo es de 16 filas por paso, donde un paso equivale a una actualización del optimizador.

La etapa 1 (ILSR) mezcla y baraja dos conjuntos de datos: 21.335 filas de experto publicadas (osunlp/early-experience, alfworld/expert_sft.jsonl) y 21.126 filas de reflexión escritas por Qwen3.8-27B-FP8 a partir de las alternativas del propio modelo base y sus resultados simulados con MemoSim (r2), filtradas con el modelo base. En total son 42.461 filas, lo que supone 1,70 épocas sobre el conjunto. El checkpoint publicado corresponde al paso 4.500 de una programación de 5.308 pasos, es decir, una instantánea tomada a mitad de la programación y no el modelo final. La innovación destacable es precisamente el uso de reflexiones generadas por un modelo mayor y filtradas, combinadas con datos de experto, para mejorar el comportamiento del agente en ALFWorld.

## Capacidades

- Generación de texto y razonamiento de propósito general heredados de Llama 3.2 3B Instruct, pero orientados y especializados en tareas de agente.
- Ejecución de tareas domésticas de ALFWorld: navegación por habitaciones, manipulación de objetos (coger, colocar, calentar, enfriar, limpiar) y cumplimiento de objetivos en lenguaje natural.
- Razonamiento multi-paso dentro del entorno: el modelo opera en episodios de hasta 50 pasos con observaciones y comandos sucesivos.
- Formato de interacción de agente (observación-acción) propio de ALFWorld/TextWorld.
- Capacidades multilingües: no verificadas para este ajuste; el entrenamiento se realizó sobre datos en inglés.
- Tool calling / function calling: no documentado para este ajuste.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación en agentes de texto: reproducir y extender los experimentos de ALFWorld con un checkpoint documentado paso a paso, útil para comparar recetas de SFT con y sin filas de reflexión.
- Estudio del entrenamiento con reflexiones sintéticas: analizar cómo influyen las 21.126 filas de reflexión generadas por Qwen3.8-27B-FP8 y filtradas por el modelo base en el éxito de la tarea.
- Evaluación de metodologías de ajuste fino: servir como referencia de una receta concreta (lr 1e-5, coseno con 3% de warmup, bf16, AdamW 8-bit paginado) para replicar en otros entornos.
- Generación de trayectorias de agente para destilación: usar el modelo para producir secuencias observación-acción en ALFWorld que alimenten otros entrenamientos.
- Pruebas de robustez de agentes: evaluar el comportamiento del modelo ante variaciones del entorno, temperatura o número de pasos, dado que el autor documenta la configuración exacta de evaluación.
- Docencia y demostraciones: ejemplo compacto (3,6B parámetros) de un agente entrenado para un benchmark concreto, fácil de ejecutar en hardware modesto.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Resultado |
|---|---|---|
| ALFWorld (split seen) | 128 episodios, 50 pasos, temperatura 0,4, pesos del update 4500/5308 | 82,0% de éxito |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: alrededor de 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, unos 9-12 GB según longitud de contexto y batch.
- Cuantización: el repo solo publica safetensors en bf16; no hay GGUF ni cuantizaciones publicadas. Sería necesario convertir manualmente para usar 4 u 8 bits.
- GPU recomendadas: cabe en GPUs de consumo con 12-16 GB o más (RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090); en profesionales, A100, H100 o L40S sin problema.
- Despliegue: compatible con vLLM, TGI, llama.cpp u Ollama tras conversión a GGUF, y con transformers + accelerate para inferencia directa.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_MemoSim (este) | 3,6B | 4.096 (entrenamiento) | ALFWorld, agente | llama3.2 | Hugging Face, 40 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128K | Propósito general | llama3.2 | Hugging Face, ampliamente disponible |
| Qwen3.8-27B-FP8 (generador de reflexiones) | 27B (aproximado) | no disponible | Propósito general | no disponible | Referenciado en la model card |

No se dispone de datos de rendimiento comparables de otros ajustes de ALFWorld en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 4.500 de 5.308): no es el modelo final de la programación y puede rendir por debajo del modelo completamente entrenado.
- Especialización estrecha: está entrenado exclusivamente para ALFWorld; su rendimiento en tareas generales de conversación o código puede haberse degradado respecto al modelo base.
- Entrenamiento solo en inglés y sobre un entorno de texto concreto; no hay evidencia de generalización a otros idiomas ni a otros benchmarks de agente.
- Riesgo de alucinación en las acciones: puede generar comandos inválidos o inconsistentes con el estado del entorno, especialmente fuera de la distribución de entrenamiento.
- Licencia llama3.2: el uso comercial está sujeto a la Llama 3.2 Community License, que impone restricciones (por ejemplo, umbral de 700 millones de usuarios mensuales y obligaciones de atribución); conviene revisarla antes de cualquier uso en producción.
- Sin cuantizaciones publicadas ni pipeline declarado en Hugging Face; el autor no documenta limitaciones adicionales ni sesgos conocidos.
- Repo de 7,2 GB con solo 40 descargas y 0 likes: no hay evidencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16-s2_ILSR.4500.5308
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de filas de experto: https://huggingface.co/datasets/osunlp/early-experience (alfworld/expert_sft.jsonl)
- ALFWorld (benchmark): https://alfworld.github.io/
- TextWorld: https://github.com/microsoft/TextWorld
- LlamaFactory: https://github.com/hiyouga/LLaMA-Factory
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
