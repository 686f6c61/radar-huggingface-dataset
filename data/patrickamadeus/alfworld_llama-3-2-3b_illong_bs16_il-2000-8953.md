# patrickamadeus/alfworld_Llama-3.2-3B_ILlong_bs16_IL.2000.8953

## Resumen

`alfworld_Llama-3.2-3B_ILlong_bs16_IL.2000.8953` es un ajuste fino completo del modelo `meta-llama/Llama-3.2-3B-Instruct` realizado por el usuario patrickamadeus sobre el benchmark ALFWorld (tareas domésticas de TextWorld). El modelo está especializado en el seguimiento de instrucciones y la resolución de tareas secuenciales de tipo agente dentro del entorno ALFWorld, y se publica como un checkpoint intermedio: el paso 2.000 de una planificación total de 8.953 pasos.

El checkpoint corresponde a la etapa de imitación (IL) entrenada con 21.335 filas expertas del conjunto `osunlp/early-experience` (archivo `alfworld/expert_sft.jsonl`), lo que equivale a 1,50 épocas sobre ese conjunto con un tamaño de lote efectivo de 16. El autor reporta una tasa de éxito del 73,4 % en 128 episodios del split "seen" de ALFWorld, evaluados con 50 pasos, temperatura 0,4 y semillas 1000+.

Su relevancia es acotada: no es un modelo de propósito general, sino un artefacto de investigación reproducible que documenta una etapa concreta de un experimento de aprendizaje por imitación sobre agentes. Resulta útil para quienes estudian el ajuste fino de modelos pequeños en tareas de planificación con herramientas y entornos textuales, y como referencia para reproducir el pipeline del repositorio `imagined-experience`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.606.752.256 (3,6 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones derivadas no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de 3,6 mil millones de parámetros con atención por ventanas deslizantes y RoPE. El ajuste es un fine-tune completo (no LoRA ni adaptadores), realizado con LlamaFactory en precisión bf16, optimizador paged AdamW de 8 bits, tasa de aprendizaje 1e-5, planificación coseno con un 3 % de warmup por etapa, longitud máxima de 4.096 tokens y semilla 0.

El entrenamiento corresponde a la etapa de imitación (arm `IL`) del run `srralfillong`, rama `repro/srreal` del repositorio `github.com/patrickamadeus/imagined-experience`. El conjunto de datos son 21.335 filas expertas del split `alfworld/expert_sft.jsonl` de `osunlp/early-experience`. El checkpoint publicado es una instantánea del paso 2.000 sobre un total planificado de 8.953 pasos, es decir, 1,50 épocas. No se documenta en la información disponible el uso de RLHF, DPO ni otras técnicas de alineación posteriores al SFT.

## Capacidades

- Generación de texto y seguimiento de instrucciones heredadas de Llama-3.2-3B-Instruct.
- Resolución de tareas domésticas secuenciales en el entorno textual ALFWorld (búsqueda, manipulación y colocación de objetos).
- Razonamiento multi-paso orientado a agentes, con hasta 50 pasos por episodio en la evaluación reportada.
- Capacidad de actuar como política (policy) en un bucle de agente con observaciones textuales del entorno.
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible de forma explícita; el modelo base lo soporta, pero no se documenta en esta ficha.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Investigación en aprendizaje por imitación para agentes: el checkpoint sirve como punto de partida o referencia para reproducir la curva de éxito en ALFWorld a lo largo del entrenamiento y comparar etapas intermedias frente a checkpoints finales.
- Evaluación de políticas en entornos textuales: se puede cargar el modelo en un bucle de evaluación tipo `verl-agent` con 50 pasos por episodio y temperatura 0,4 para medir la tasa de éxito en el split "seen" de ALFWorld, replicando la configuración reportada.
- Ajuste fino posterior (continuación del entrenamiento): al ser un fine-tune completo y no un adaptador, puede reanudarse el SFT desde este checkpoint con el mismo optimizador y planificación, aunque el estado del optimizador no se publica y habría que reinicializarlo.
- Estudio de degradación o deriva durante el entrenamiento: al tratarse de una instantánea intermedia (paso 2.000 de 8.953), es útil para analizar si el modelo pierde capacidades generales del base a medida que se especializa en la tarea.
- Generación de trayectorias expertas sintéticas: el modelo puede usarse para producir rollouts en ALFWorld que sirvan como datos de entrenamiento adicionales o para análisis cualitativo de errores.
- Comparación de arquitecturas y tamaños en tareas de agente: con 3,6 mil millones de parámetros y 4.096 tokens de contexto, es un punto de referencia de bajo coste frente a modelos de 7B o 70B en el mismo benchmark.
- Despliegue en entornos con recursos limitados: al caber en una GPU de consumo con cuantización adecuada, permite ejecutar experimentos de agente en local sin depender de infraestructura en la nube.

## Benchmarks y rendimiento

| Benchmark | Métrica | Resultado | Configuración |
|---|---|---|---|
| ALFWorld (split seen) | Tasa de éxito | 73,4 % | 128 episodios, semillas 1000+, 50 pasos, temperatura 0,4, checkpoint paso 2.000 de 8.953 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB para contexto corto.
- VRAM estimada con cuantización de 8 bits: alrededor de 4 GB de pesos, con overhead adicional.
- VRAM estimada con cuantización de 4 bits: alrededor de 2,5 GB de pesos, apta para GPUs de consumo de 6-8 GB.
- GPU recomendadas: A100, H100 o L40S para evaluación a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia y experimentos individuales.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores con cuantización; en bf16 completo requiere al menos 10-12 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con `AutoModelForCausalLM`; el formato safetensors es compatible con todos ellos tras conversión a GGUF si se usa llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_ILlong_bs16_IL.2000.8953 | 3,6B | 4.096 | Agente ALFWorld (checkpoint intermedio) | llama3.2 | Hugging Face, 23 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,6B | 128K (según model card oficial) | Propósito general, instrucciones | llama3.2 | Hugging Face, ampliamente usado |
| Modelos de agente de 7B ajustados en ALFWorld (p. ej. variantes de Qwen2.5-7B o Llama-3.1-8B) | 7-8B | 32K-128K | Agente ALFWorld | variable | variable |

La comparación directa con otros checkpoints de ALFWorld no está disponible en la información proporcionada; el autor no incluye una tabla comparativa frente a alternativas.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 2.000 de 8.953): no representa el modelo final del run y su rendimiento puede mejorar o degradarse en pasos posteriores.
- El estado del optimizador no se publica, por lo que reanudar el entrenamiento de forma exacta no es posible sin reinicializarlo.
- La evaluación se limita a 128 episodios del split "seen" de ALFWorld; no hay datos sobre el split "unseen" ni sobre generalización fuera de distribución.
- El modelo está especializado en tareas domésticas textuales de ALFWorld y probablemente degrada sus capacidades generales de conversación, código o matemáticas respecto al base.
- No se documentan sesgos, comportamiento en idiomas distintos del inglés ni riesgos de alucinación específicos; al heredar de Llama-3.2-3B-Instruct, arrastra los sesgos y limitaciones del modelo base.
- La licencia llama3.2 impone restricciones de uso comercial y obligaciones de atribución; es necesario revisar los términos de la Llama 3.2 Community License antes de cualquier despliegue en producción.
- El repositorio ocupa 7,2 GB, coherente con pesos en bf16 de 3,6B parámetros; no se publican cuantizaciones derivadas.
- No hay información sobre el pipeline de inferencia recomendado ni sobre el formato exacto de prompts esperado por el modelo; el autor remite al repositorio `imagined-experience` para la configuración.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_ILlong_bs16_IL.2000.8953
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del experimento: https://github.com/patrickamadeus/imagined-experience
- Conjunto de datos de referencia: https://huggingface.co/datasets/osunlp/early-experience
- Benchmark ALFWorld: https://alfworld.github.io/
