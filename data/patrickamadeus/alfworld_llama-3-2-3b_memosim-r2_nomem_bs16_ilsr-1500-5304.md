# patrickamadeus/alfworld_Llama-3.2-3B_MemoSim-r2_nomem_bs16_ILSR.1500.5304

## Resumen

El modelo `alfworld_Llama-3.2-3B_MemoSim-r2_nomem_bs16_ILSR.1500.5304` es un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario de Hugging Face `patrickamadeus`. Está especializado en la resolución de tareas de ALFWorld (TextWorld), un entorno de referencia para agentes que deben completar tareas domésticas mediante comandos de texto. No se trata de un modelo de propósito general, sino de un checkpoint intermedio de un entrenamiento orientado a agentes.

El nombre del repositorio codifica la receta de entrenamiento: el benchmark (`alfworld`), el modelo base (`Llama-3.2-3B`), el método (`MemoSim-r2`), el tamaño de lote efectivo (`bs16`) y el estado del schedule (`ILSR.1500.5304`), lo que indica que los pesos corresponden al paso 1.500 de un total de 5.304. El autor advierte explícitamente de que solo se publican los pesos, sin el estado del optimizador, de modo que el checkpoint no es directamente reanudable.

La relevancia de este modelo es acotada: sirve como referencia de investigación para evaluar el efecto de la reflexión sintética (reflection rows generadas por un modelo mayor) en el ajuste fino de agentes pequeños. Con 3.606.752.256 parámetros reales y 7,2 GB de repositorio, es un modelo pequeño orientado a experimentación, no a despliegue en producción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens durante el entrenamiento (max length); no se especifica el contexto nativo del base |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors; no hay GGUF en el repo) |
| Idiomas soportados | No disponible en la model card; hereda los del base Llama-3.2-3B-Instruct |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de la familia Llama 3.2, y se somete a un ajuste fino completo (no LoRA) mediante LlamaFactory SFT. Los hiperparámetros declarados son: learning rate 1e-5, schedule coseno con 3% de warmup por etapa, precisión bf16, AdamW paginado de 8 bits, longitud máxima de 4.096 tokens y semilla 0. El lote efectivo es de 16 filas por paso, donde cada paso equivale a una actualización del optimizador.

El dataset de la primera etapa (`ILSR`) combina 21.335 filas expertas liberadas de ALFWorld (procedentes de `osunlp/early-experience`, fichero `alfworld/expert_sft.jsonl`) con 21.086 filas de reflexión generadas por `Qwen3.8-27B-FP8` a partir de alternativas del propio modelo base y sus resultados simulados con MemoSim (variante r2), filtradas con el modelo base según los criterios D-108 y D-128. En total son 42.421 filas, lo que equivale a 0,57 épocas en el paso 1.500 de un schedule de 5.304 pasos. La innovación metodológica reside en el uso de reflexión sintética simulada (MemoSim) para aumentar los datos de entrenamiento de agente sin interacción real con el entorno.

## Capacidades

- Generación de texto y razonamiento de propósito general heredados de Llama-3.2-3B-Instruct.
- Ejecución de tareas de agente en ALFWorld: interpretación de observaciones textuales y emisión de comandos de acción válidos.
- Razonamiento multi-paso orientado a completar tareas domésticas (localizar objetos, manipularlos, encender aparatos).
- Aprendizaje por imitación de trayectorias expertas y de reflexiones sintéticas sobre alternativas de acción.
- Soporte de tool calling: no disponible de forma explícita en la model card; el ajuste se orienta a comandos de entorno, no a function calling genérico.
- Capacidades multilingües: no documentadas; dependen del modelo base.
- Modo thinking o visión: no disponible.

## Casos de uso

- Investigación en agentes textuales: reproducir el resultado declarado (78,1% de éxito en 128 episodios del split seen de ALFWorld con 50 pasos y temperatura 0,4) para validar la metodología MemoSim-r2 frente a ajustes sin reflexión.
- Estudio de reflexión sintética: comparar este checkpoint (con filas de reflexión generadas por Qwen3.8-27B-FP8) frente a variantes `nomem` o sin reflexión para aislar el efecto de los datos aumentados.
- Ablación de checkpoints intermedios: al ser un snapshot en el paso 1.500 de 5.304, permite analizar la curva de aprendizaje y el sobreajuste temprano en tareas de agente.
- Generación de trayectorias de entrenamiento: usar el modelo para producir rollouts en ALFWorld que alimenten posteriores etapas de SFT o filtrado.
- Evaluación de generalización en entornos TextWorld: probar el modelo en variantes de ALFWorld o entornos similares para medir transferencia.
- Línea base para modelos de agente pequeños: servir como referencia de 3B parámetros frente a modelos mayores en tareas de manipulación doméstica textual.
- Docencia y experimentación con bajo coste: su tamaño permite ejecutarlo en una sola GPU consumer para prácticas de ajuste fino de agentes.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Resultado |
|---|---|---|
| ALFWorld (split seen, 128 episodios, seeds 1000+, 50 pasos, temperatura 0,4) | Pesos en la actualización 1.500 de 5.304 | 78,1 de éxito |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, entre 9 y 12 GB según longitud de contexto y lote.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2 GB, aunque no se distribuyen pesos cuantizados en el repositorio.
- GPU recomendadas: A100, H100 o L40S para evaluación a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia individual.
- Cabe en GPU consumer: sí, en tarjetas con 12 GB o más en bf16 y en tarjetas de 8 GB con cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama tras convertir los pesos safetensors a GGUF; el repo no incluye artefactos GGUF.
- Latencia y throughput: no disponibles; dependen del backend y del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_MemoSim-r2 (este) | 3,6B | 4.096 en entrenamiento | Agente ALFWorld con reflexión sintética | llama3.2 | Hugging Face, 21 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128K (nativo) | Propósito general, instrucciones | llama3.2 | Hugging Face, ampliamente disponible |
| Otros fine-tunes de ALFWorld sobre Llama-3.2-3B | ~3,6B | Variable | Agente ALFWorld | llama3.2 | No disponible en la información consultada |

No se dispone de datos de benchmarks comparativos con alternativas en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 1.500 de 5.304, por lo que el entrenamiento no está completado y el rendimiento puede mejorar con el checkpoint final.
- Solo se publican pesos: no se incluye el estado del optimizador, lo que impide reanudar el entrenamiento exactamente desde este punto.
- Especialización estrecha: el ajuste está orientado a ALFWorld; su rendimiento en tareas generales puede degradarse respecto al modelo base.
- Riesgo de alucinación: como todo modelo generativo, puede emitir comandos inválidos o inventar objetos y ubicaciones en el entorno.
- Sesgos: no documentados en la model card; hereda los del modelo base Llama-3.2-3B-Instruct.
- Idiomas: no se especifican; el entrenamiento se realiza sobre datos en inglés de ALFWorld, por lo que el rendimiento en castellano no está garantizado.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución; debe revisarse antes de cualquier despliegue productivo.
- Sin cuantizaciones publicadas: no hay GGUF ni otros formatos listos para usar en llama.cpp u Ollama sin conversión previa.
- Trazabilidad limitada: la model card está truncada en la sección de procedencia y no incluye información sobre evaluación fuera del split seen.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_MemoSim-r2_nomem_bs16_ILSR.1500.5304
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de filas expertas: https://huggingface.co/datasets/osunlp/early-experience
- ALFWorld (referencia del benchmark): no disponible en la información proporcionada
- LlamaFactory (framework de SFT): no disponible en la información proporcionada
- Repositorio verl-agent (protocolo de validación): no disponible en la información proporcionada
