# patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16_ILSR.4000.5308

## Resumen

alfworld_Llama-3.2-3B_MemoSim_bs16_ILSR.4000.5308 es un ajuste fino completo del modelo meta-llama/Llama-3.2-3B-Instruct realizado por el usuario patrickamadeus. El modelo está especializado en tareas de agente sobre ALFWorld, un entorno de tareas domésticas basado en TextWorld, donde el modelo debe interpretar instrucciones en lenguaje natural y ejecutar secuencias de acciones sobre objetos y receptáculos. La nomenclatura del repositorio codifica la receta de entrenamiento: benchmark (alfworld), modelo base (Llama-3.2-3B), método (MemoSim), batch efectivo (16) y las etapas de entrenamiento con sus pasos.

La arquitectura subyacente es la de Llama 3.2 3B Instruct, un transformer decoder-only denso con aproximadamente 3.600 millones de parámetros. El ajuste se realizó con LlamaFactory en modalidad de fine-tuning completo (no LoRA), con learning rate 1e-5, scheduler coseno con 3 % de warmup, precisión bf16, AdamW paginado de 8 bits y longitud máxima de 4.096 tokens. La etapa documentada (ILSR) combina 21.335 filas expertas del dataset osunlp/early-experience con 21.126 filas de reflexión generadas por Qwen3.8-27B-FP8 y filtradas con el modelo base.

El modelo es relevante como ejemplo de receta reproducible de ajuste para agentes en entornos textuales: parte de un modelo pequeño, emplea datos de reflexión sintéticos y publica un resultado medido sobre 128 episodios del split seen de ALFWorld con una tasa de éxito del 81,2 %. Con solo 37 descargas y 0 likes, se trata de un artefacto de investigación más que de un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento); contexto nativo del base no especificado en la información disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible (heredados del base Llama 3.2, sin confirmación del autor) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune completo de Llama-3.2-3B-Instruct, un transformer decoder-only denso con atención causal estándar y RoPE. No se introducen cambios arquitectónicos: el ajuste modifica todos los pesos del modelo base mediante SFT con LlamaFactory. La configuración de entrenamiento incluye learning rate 1e-5, schedule coseno con 3 % de warmup por etapa, bf16, AdamW paginado de 8 bits, longitud máxima de 4.096 tokens y semilla 0.

La etapa ILSR combina dos fuentes de datos: 21.335 filas expertas publicadas en osunlp/early-experience (alfworld/expert_sft.jsonl) y 21.126 filas de reflexión escritas por Qwen3.8-27B-FP8 a partir de las alternativas del propio modelo base y sus resultados simulados con MemoSim (r2), filtradas posteriormente con el modelo base. El conjunto resultante tiene 42.461 filas barajadas, y el checkpoint publicado corresponde al paso 4.000 de un schedule de 5.308 pasos, equivalente a 1,51 épocas sobre esos datos. Cada paso es una actualización del optimizador sobre 16 filas efectivas. El nombre del repositorio indica que el snapshot se tomó a mitad del schedule, no al final.

## Capacidades

- Generación de texto y razonamiento en lenguaje natural, heredados del base Llama 3.2 3B Instruct.
- Ejecución de tareas de agente en entornos textuales tipo ALFWorld: interpretación de instrucciones, planificación de acciones y manipulación de objetos y receptáculos.
- Razonamiento multi-paso con reflexión: el entrenamiento incluye filas de reflexión sobre alternativas y resultados simulados, lo que favorece la corrección de trayectorias fallidas.
- Seguimiento de instrucciones en formato de conversación (chat), dado que el base es Instruct.
- Soporte de tool calling: no confirmado explícitamente para este fine-tune; el base Llama 3.2 Instruct lo soporta, pero el ajuste puede haber alterado ese comportamiento.
- Capacidades multilingües: no confirmadas; dependen del base y no se documentan en la model card.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Investigación en agentes textuales: reproducir o extender la receta MemoSim sobre ALFWorld para estudiar el efecto de los datos de reflexión sintéticos en la tasa de éxito de tareas domésticas.
- Evaluación de entornos de agente: usar el modelo como política de referencia en benchmarks tipo ALFWorld (TextWorld) para comparar métodos de entrenamiento con SFT y reflexión.
- Generación de trayectorias de demostración: el modelo puede producir secuencias de acciones plausibles para tareas domésticas que sirvan como datos de arranque en pipelines de imitación.
- Estudio de ajuste completo en modelos pequeños: con 3.600 millones de parámetros y fine-tuning completo en bf16, es un caso práctico para analizar costes y estabilidad de entrenamiento en una sola GPU de gama alta.
- Destilación de reflexiones: las filas de reflexión generadas por un modelo mayor y filtradas con el base pueden reutilizarse como metodología para otros entornos de agente.
- Base para posteriores etapas de entrenamiento: al ser un snapshot intermedio (paso 4.000 de 5.308), puede emplearse como punto de partida para continuar el schedule o aplicar RL sobre el entorno.
- Prototipado de asistentes de instrucciones paso a paso en dominios con estado textual (inventarios, recetas, procedimientos), aunque con validación previa.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Resultado |
|---|---|---|
| ALFWorld (split seen) | 128 episodios, seeds 1000+, 50 pasos, temperatura 0,4, pesos en el update 4000 de 5308 | 81,2 % de éxito |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada en bf16: en torno a 7,2 GB solo para pesos; con overhead de activaciones y KV cache, se recomienda al menos 16 GB para inferencia cómoda.
- VRAM estimada en cuantización de 8 bits: aproximadamente 4 GB de pesos; en 4 bits, alrededor de 2 GB, aunque no se publican versiones cuantizadas oficiales.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento completo en bf16; RTX 4090 (24 GB) o RTX 3090 (24 GB) suficientes para inferencia en bf16 y para fine-tuning con técnicas de ahorro de memoria.
- Cabe en GPU de consumo: sí, en tarjetas con 8-16 GB si se cuantiza; en bf16 requiere al menos 12-16 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama son compatibles con la arquitectura Llama, aunque no se publican artefactos GGUF en el repo; habría que convertirlos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_MemoSim (este) | 3,6 B | 4.096 (entrenamiento) | Agente ALFWorld con reflexión | llama3.2 | Hugging Face, 37 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128 K (nativo) | Instrucciones generales | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3,1 B | 32 K | Instrucciones generales, multilingüe | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8 B | 128 K | Instrucciones generales, razonamiento | MIT | Hugging Face |

La comparación de rendimiento en ALFWorld no está disponible para los modelos alternativos en la información proporcionada; el único dato medido es el 81,2 % de éxito de este modelo.

## Limitaciones y advertencias

- Snapshot intermedio: los pesos corresponden al paso 4.000 de un schedule de 5.308, por lo que no representan el modelo final de la receta.
- Especialización estrecha: el ajuste está orientado a ALFWorld y puede degradar el rendimiento en tareas generales de instrucciones respecto al base Instruct.
- Sin datos de sesgo, toxicidad o robustez publicados; se heredan los sesgos del base Llama 3.2 y de los datos sintéticos generados por Qwen3.8-27B-FP8.
- Riesgo de alucinación en la generación de acciones o estados del entorno; en entornos de agente conviene validar cada acción contra el estado real.
- Idiomas no documentados; el entrenamiento se realizó presumiblemente en inglés (ALFWorld y datasets en inglés), por lo que el rendimiento en castellano no está garantizado.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución; revisar los términos de la licencia de Meta antes de cualquier despliegue.
- Contexto de entrenamiento limitado a 4.096 tokens; tareas con historiales de interacción más largos pueden degradarse.
- Sin cuantizaciones ni pipelines publicados: el despliegue requiere conversión manual de safetensors a GGUF u otros formatos.
- Trazabilidad limitada: 37 descargas y 0 likes, sin documentación adicional sobre evaluación fuera de ALFWorld.

## Enlaces

- [Hugging Face: patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16_ILSR.4000.5308](https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16_ILSR.4000.5308)
- [Modelo base: meta-llama/Llama-3.2-3B-Instruct](https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct)
- [Dataset de filas expertas: osunlp/early-experience](https://huggingface.co/datasets/osunlp/early-experience)
- [LlamaFactory (framework de entrenamiento)](https://github.com/hiyouga/LLaMA-Factory)
- [verl-agent (referencia de validación ALFWorld)](https://github.com/langfengQ/verl-agent)
- [ALFWorld (benchmark)](https://github.com/alfworld/alfworld)
