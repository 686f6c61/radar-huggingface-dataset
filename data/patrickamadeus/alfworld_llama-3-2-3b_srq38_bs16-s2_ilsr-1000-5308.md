# patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16-s2_ILSR.1000.5308

## Resumen

alfworld_Llama-3.2-3B_SRq38_bs16-s2_ILSR.1000.5308 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El modelo está especializado en la resolución de tareas de ALFWorld, un entorno de referencia basado en TextWorld que plantea tareas domésticas en lenguaje natural que requieren planificación y ejecución de acciones multi-paso. No se trata de un modelo de propósito general, sino de un checkpoint intermedio de un experimento de investigación sobre aprendizaje por experiencia imaginada.

El checkpoint corresponde al paso 1.000 de una planificación de 5.308 pasos, es decir, aproximadamente 0,38 épocas sobre un total de 42.457 filas de entrenamiento. El nombre del repositorio codifica la configuración experimental: el brazo SRq38, un tamaño de lote efectivo de 16 filas por paso y la etapa ILSR (expert + reflection). Los pesos son únicamente los del modelo; el estado del optimizador permanece en la máquina de entrenamiento.

Con 3.606.752.256 parámetros reales (según safetensors) y un tamaño de repositorio de 7,2 GB, se trata de un modelo compacto orientado a investigación en agentes. Su relevancia radica en que documenta de forma reproducible un pipeline de ajuste fino sobre ALFWorld combinando datos expertos liberados con filas de reflexión generadas sintéticamente, lo que lo convierte en material útil para quienes estudian el entrenamiento de agentes con datos aumentados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento usa max length 4.096 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF ni cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Llama 3.2 de 3B parámetros en su variante Instruct, un transformer decoder-only con atención causal estándar. El ajuste es un full fine-tune (no LoRA ni adaptadores) realizado con LlamaFactory SFT, con learning rate 1e-5, planificador coseno con un 3 % de warmup por etapa, precisión bf16, paged AdamW de 8 bits, longitud máxima de 4.096 tokens y semilla 2.

Los datos de entrenamiento de la etapa ILSR combinan 21.335 filas expertas liberadas (osunlp/early-experience, alfworld/expert_sft.jsonl) con 21.122 filas de reflexión escritas por Qwen3.8-27B-FP8 a partir de las alternativas del propio modelo base y sus resultados reales, filtradas posteriormente con el modelo base (decisiones D-108 y D-122 del proyecto). Ambas fuentes se mezclan y barajan conjuntamente. El checkpoint publicado es una instantánea en el paso 1.000 de un total de 5.308, por lo que representa un estado intermedio del entrenamiento y no el modelo final de la planificación.

## Capacidades

- Generación de texto y razonamiento en el dominio de tareas domésticas de ALFWorld (TextWorld), con planificación de acciones multi-paso.
- Ejecución de trayectorias de agente en entornos textuales: el modelo está entrenado para producir acciones válidas dentro del simulador.
- Aprendizaje por imitación de trayectorias expertas combinado con datos de reflexión sobre alternativas y sus resultados reales.
- Herencia de las capacidades generales de Llama-3.2-3B-Instruct, si bien el ajuste fino completo puede haber desplazado parte de ese comportamiento hacia el dominio de ALFWorld.
- Soporte de tool calling / function calling: no documentado específicamente para este checkpoint.
- Capacidades multimodales (visión, audio): no disponibles.
- Modo thinking explícito: no documentado.

## Casos de uso

- Investigación en agentes textuales: utilizar el checkpoint como referencia reproducible para estudiar el efecto del número de pasos de entrenamiento sobre la tasa de éxito en ALFWorld, comparando la instantánea del paso 1.000 con otras del mismo schedule.
- Evaluación de pipelines de datos aumentados: emplear el modelo para medir cómo influye la mezcla de filas expertas y filas de reflexión sintética en el rendimiento del agente, dado que el repositorio documenta los hashes del dataset y el commit de git.
- Reproducción de experimentos: servir como punto de partida para reanudar o replicar el entrenamiento descrito en el repositorio imagined-experience, ya que se incluye la configuración exacta en resume/.
- Generación de trayectorias de referencia: el modelo puede producir secuencias de acciones en entornos tipo TextWorld que sirvan como datos de partida para destilación o evaluación de otros agentes.
- Estudio de alineación en dominios acotados: analizar cómo un ajuste fino completo sobre 42.457 filas afecta a las capacidades generales del modelo base en comparación con la versión Instruct original.
- Docencia y formación: ejemplo práctico y documentado de un flujo completo de SFT con LlamaFactory sobre un modelo de 3B, adecuado para quienes aprenden a entrenar agentes con recursos limitados.

## Benchmarks y rendimiento

El único resultado publicado en la información disponible es la tasa de éxito en ALFWorld sobre 128 episodios del split seen, muestreados como la validación de verl-agent (semillas 1000+), con 50 pasos y temperatura 0.4.

| Benchmark | Configuracion | Resultado |
|---|---|---|
| ALFWorld (seen, 128 episodios) | 50 pasos, temperatura 0.4, pesos en el update 1000 de 5308 | 74,2 % de éxito |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks de propósito general en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 7,2 GB solo para los pesos, más overhead de activaciones y caché KV; se recomienda un mínimo de 10-12 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: aproximadamente 4 GB de pesos; en 4 bits, en torno a 2 GB, aunque no se publican variantes cuantizadas oficiales.
- GPU recomendadas: A100, H100 o L40S para despliegue en producción; RTX 4090, RTX 3090 o RTX 4080 para inferencia en bf16 en una sola GPU consumer.
- Cabe en GPU consumer: sí, en tarjetas con 12 GB o más en bf16, y en tarjetas de 8 GB si se cuantiza (requiere convertir los pesos, no incluidos en el repo).
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama tras conversión a GGUF, y transformers con PyTorch para uso directo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_SRq38 (este) | 3,6 B | no disponible (entrenado a 4.096) | ALFWorld / agentes textuales | llama3.2 | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128 K tokens | Propósito general, instrucciones | llama3.2 | Hugging Face |
| Modelos de agente ALFWorld de referencia (p. ej. los del paper original de ALFWorld) | variable | no disponible | ALFWorld | variable | repositorios de investigación |

La comparación directa con otros checkpoints de ALFWorld no está disponible en la información proporcionada, ya que no se aportan resultados de modelos alternativos bajo la misma configuración de evaluación.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 1.000 de 5.308), no el modelo final de la planificación; su rendimiento puede no representar el del entrenamiento completo.
- El ajuste fino completo sobre un dataset acotado de ALFWorld puede degradar las capacidades generales del modelo base fuera del dominio de tareas domésticas.
- Riesgo de alucinación en la generación de acciones no válidas dentro del simulador, especialmente fuera de la distribución de tareas vistas.
- No se documentan los idiomas soportados; el entrenamiento se realiza sobre datos en inglés propios de ALFWorld, por lo que el rendimiento en castellano no está garantizado.
- La licencia llama3.2 impone las condiciones de la Licencia Comunitaria de Llama 3.2, incluidos requisitos de atribución y restricciones de uso comercial que deben revisarse antes de un despliegue en producción.
- El repositorio no incluye el estado del optimizador, por lo que no es posible reanudar el entrenamiento exactamente desde este punto sin la máquina original.
- No se publican variantes cuantizadas ni datos de latencia, lo que limita la planificación de despliegues en producción.
- El modelo tiene 23 descargas y 0 likes, lo que sugiere que no ha pasado por una validación comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16-s2_ILSR.1000.5308
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset experto: https://huggingface.co/datasets/osunlp/early-experience
- Repositorio verl-agent (referencia de evaluación): no disponible como enlace directo en la información proporcionada
- Paper de ALFWorld: no disponible como enlace directo en la información proporcionada
