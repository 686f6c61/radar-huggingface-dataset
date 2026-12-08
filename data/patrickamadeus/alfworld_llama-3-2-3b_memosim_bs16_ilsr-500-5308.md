# patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16_ILSR.500.5308

## Resumen

alfworld_Llama-3.2-3B_MemoSim_bs16_ILSR.500.5308 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El modelo está especializado en la resolución de tareas de ALFWorld, un entorno de referencia (benchmark) de tareas domésticas basado en TextWorld en el que un agente debe completar objetivos mediante comandos en lenguaje natural. El nombre codifica la receta de entrenamiento: benchmark `alfworld`, modelo `Llama-3.2-3B`, método `MemoSim`, batch efectivo de 16 filas por paso y una etapa de entrenamiento `ILSR` con snapshot en el paso 500 de un total de 5.308.

Se trata de un modelo de 3.606.752.256 parámetros (3,6 B) con arquitectura transformer de tipo Llama 3.2, derivado de la variante Instruct de Meta. El ajuste se realizó con LlamaFactory mediante SFT supervisado, con learning rate 1e-5, schedule coseno con 3 % de warmup, precisión bf16, AdamW paginado de 8 bits y longitud máxima de 4.096 tokens. El checkpoint publicado corresponde a un estado intermedio del entrenamiento (0,19 épocas sobre 42.461 filas), no al modelo final.

Su relevancia actual reside en que demuestra una receta concreta de ajuste de un modelo pequeño (3 B) para tareas agénticas en entornos textuales, con datos de expertos más datos de reflexión generados por un modelo mayor (Qwen3.8-27B-FP8) y filtrados por el modelo base. El resultado reportado es un 77,3 % de éxito en 128 episodios del split "seen" de ALFWorld, una cifra notable para un modelo de este tamaño en ese entorno.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parámetros totales | 3.606.752.256 (3,6 B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento; contexto nativo de Llama 3.2-3B no especificado en la información disponible) |
| Tipos de cuantización | No disponible (pesos publicados en safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible (heredados presumiblemente del modelo base, sin confirmación en la model card) |
| Licencia | Llama 3.2 (llama3.2) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con la arquitectura estándar de Llama 3.2-3B, inicializado desde meta-llama/Llama-3.2-3B-Instruct y sometido a un ajuste fino completo (no LoRA) mediante LlamaFactory SFT. La configuración de entrenamiento incluye learning rate 1e-5, schedule coseno con 3 % de warmup por etapa, precisión bf16, optimizador paged AdamW de 8 bits, longitud máxima de 4.096 tokens y semilla 0. El batch efectivo es de 16 filas por paso, donde cada paso equivale a una actualización del optimizador.

La etapa publicada, etiquetada `ILSR.500.5308`, combina dos fuentes de datos mezcladas y barajadas: 21.335 filas de expertos liberadas (osunlp/early-experience, fichero alfworld/expert_sft.jsonl) y 21.126 filas de reflexión generadas por Qwen3.8-27B-FP8 a partir de las alternativas del propio modelo base y sus resultados simulados con MemoSim (r2), filtradas posteriormente con el modelo base. En total, 42.461 filas, de las que el checkpoint en el paso 500 representa 0,19 épocas de un schedule de 5.308 pasos. El nombre indica que se trata de un snapshot intermedio: los dos números de la etapa no coinciden (500 frente a 5.308), por lo que los pesos no corresponden al final del entrenamiento. MemoSim es el método de simulación de memoria/resultados empleado para generar y filtrar las reflexiones, aunque la model card no detalla su funcionamiento interno.

## Capacidades

- Generación de texto y razonamiento en lenguaje natural orientado a la resolución de tareas.
- Ejecución de tareas agénticas multi-paso en entornos textuales: el modelo está entrenado para ALFWorld, donde debe encadenar comandos (moverse, coger, examinar, usar objetos) hasta cumplir un objetivo doméstico.
- Razonamiento sobre el estado del entorno a partir de observaciones textuales y memoria de acciones previas.
- Aprendizaje por reflexión: el entrenamiento incorpora filas de reflexión generadas a partir de alternativas y resultados simulados, lo que refuerza la capacidad de corregir trayectorias fallidas.
- Capacidades heredadas del modelo base Llama-3.2-3B-Instruct (generación, instrucciones, código básico), aunque el ajuste fino puede haber desplazado la distribución hacia el dominio ALFWorld.
- Soporte de tool calling / function calling: no documentado de forma específica en la model card; heredado potencialmente del modelo base Instruct, sin confirmación.
- Capacidades multilingües: no documentadas; el entrenamiento se realiza sobre datos en inglés de ALFWorld.

## Casos de uso

- Investigación en agentes basados en lenguaje: servir como punto de partida o línea base para experimentos de planificación y ejecución en entornos textuales tipo ALFWorld, comparando recetas de ajuste (SFT con expertos frente a SFT con reflexiones).
- Evaluación de métodos de síntesis de datos: el modelo permite estudiar el efecto de mezclar datos de expertos con reflexiones generadas por un modelo mayor y filtradas por el propio modelo base, replicando la receta ILSR.
- Agente doméstico simulado: integración en pipelines de evaluación de ALFWorld o TextWorld para medir tasas de éxito en tareas de manipulación de objetos con comandos en lenguaje natural.
- Estudio de ajuste fino completo en modelos pequeños: al ser un full fine-tune de 3 B con receta documentada, sirve para analizar el coste y el rendimiento de este enfoque frente a LoRA en tareas agénticas.
- Generación de trayectorias de entrenamiento: el modelo puede producir secuencias de acciones que, tras filtrado, alimenten nuevos ciclos de entrenamiento (auto-destilación o reflexión) en el mismo dominio.
- Reproducibilidad de recetas: el nombre del checkpoint codifica etapa, batch y pasos, lo que facilita reproducir y comparar snapshots intermedios en estudios de dinámica de entrenamiento.
- Prototipado de asistentes de instrucciones paso a paso: en escenarios donde el usuario describe un objetivo y el modelo debe descomponerlo en acciones verificables sobre un estado textual.

## Benchmarks y rendimiento

| Benchmark | Split | Episodios | Pasos máx. | Temperatura | Métrica | Resultado |
|---|---|---|---|---|---|---|
| ALFWorld | seen (semillas 1000+, validación estilo verl-agent) | 128 | 50 | 0,4 | Tasa de éxito | 77,3 % (pesos en la actualización 500 de 5.308) |

No se han publicado en la información disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros) ni comparaciones directas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB para contextos moderados.
- Cuantización: al no publicarse versiones GGUF/AWQ/GPTQ, la inferencia en cuantización requeriría convertir los pesos manualmente; en 8 bits se estiman unos 4 GB y en 4 bits unos 2,5 GB de pesos.
- GPU recomendadas: A100, H100 o L40S para despliegue en producción con concurrencia; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia en bf16 sin problemas; RTX 4080/4070 Ti (16 GB) también suficiente en bf16 para un solo usuario.
- Cabe en GPU de consumo: sí, en RTX 4090, 3090, 4080 y, con cuantización, en GPUs de 8-12 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp (previa conversión a GGUF), Ollama (previa conversión) y transformers con accelerate.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_MemoSim_bs16_ILSR.500.5308 | 3,6 B | 4.096 (entrenamiento) | ALFWorld (agentes textuales) | Llama 3.2 | Hugging Face (39 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128 K (nativo) | Propósito general, instrucciones | Llama 3.2 | Hugging Face (oficial) |
| Qwen2.5-3B-Instruct | 3,1 B | 32 K | Propósito general, instrucciones | Apache 2.0 | Hugging Face |
| Modelos agénticos en ALFWorld de tamaño similar | No disponible | No disponible | Agentes textuales | No disponible | No disponible |

La comparación con alternativas específicas de ALFWorld no está disponible en la información proporcionada; los modelos de propósito general incluidos sirven como referencia de tamaño y licencia, no de rendimiento en la tarea.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 500 de un schedule de 5.308, es decir, 0,19 épocas; no es el modelo final y su rendimiento podría mejorar con el entrenamiento completo.
- Especialización estrecha: el ajuste está orientado a ALFWorld; su rendimiento en tareas generales de lenguaje, código o matemáticas puede haberse degradado respecto al modelo base.
- Sesgos: no documentados en la model card; al heredar de Llama 3.2, pueden persistir sesgos del modelo base, pero no se han evaluado.
- Riesgo de alucinación: en entornos agénticos, el modelo puede generar acciones no válidas o inventar estados; el entrenamiento con reflexiones mitiga parcialmente este riesgo, sin garantías.
- Idiomas: no se documenta soporte multilingüe; los datos de entrenamiento son en inglés, por lo que el rendimiento en castellano no está garantizado.
- Licencia Llama 3.2: el uso comercial está permitido bajo los términos de la licencia de Meta, que incluye restricciones (por ejemplo, políticas de uso aceptable y obligaciones de atribución); es necesario revisar el texto completo antes de desplegar en producción.
- Datos de entrenamiento generados por un modelo mayor (Qwen3.8-27B-FP8): la calidad de las reflexiones depende de ese modelo y del filtrado aplicado; no se documenta el proceso de filtrado en detalle.
- Sin cuantizaciones oficiales: la ausencia de versiones GGUF/AWQ/GPTQ publicadas obliga a convertir los pesos para despliegues de bajo consumo.
- Escasa adopción: 39 descargas y 0 likes en el momento de la consulta, lo que limita la validación comunitaria del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16_ILSR.500.5308
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de expertos citado: osunlp/early-experience (alfworld/expert_sft.jsonl)
- ALFWorld (benchmark): no disponible en la información proporcionada
- LlamaFactory (framework de entrenamiento): no disponible en la información proporcionada
- verl-agent (referencia de validación): no disponible en la información proporcionada
