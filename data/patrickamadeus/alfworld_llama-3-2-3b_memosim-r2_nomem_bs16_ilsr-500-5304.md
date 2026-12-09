# patrickamadeus/alfworld_Llama-3.2-3B_MemoSim-r2_nomem_bs16_ILSR.500.5304

## Resumen

El modelo `alfworld_Llama-3.2-3B_MemoSim-r2_nomem_bs16_ILSR.500.5304` es un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct`, desarrollado por el usuario patrickamadeus, orientado a la resolución de tareas de agente en el entorno ALFWorld (tareas domésticas de TextWorld). El modelo se publica como un checkpoint intermedio: los pesos corresponden al paso 500 de un plan de entrenamiento de 5.304 pasos, lo que equivale a 0,19 épocas sobre un conjunto de 42.421 filas.

El interés de esta ficha no reside en un modelo de propósito general, sino en un artefacto de investigación sobre entrenamiento de agentes: combina filas expertas liberadas del dataset `osunlp/early-experience` (21.335 filas de `alfworld/expert_sft.jsonl`) con 21.086 filas de reflexión generadas por Qwen3.8-27B-FP8 a partir de alternativas del propio modelo base y sus resultados simulados con MemoSim (r2). La nomenclatura del nombre codifica la receta completa: benchmark, modelo, brazo experimental, batch efectivo y etapas de entrenamiento con sus pasos.

Con 3.606.752.256 parámetros y un tamaño de repositorio de 7,2 GB, es un modelo pequeño que cabe en GPU de consumo. Su relevancia es acotada: es un snapshot de investigación con 24 descargas, sin métricas publicadas más allá de un único resultado en ALFWorld, y con la licencia Llama 3.2 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (repo solo en safetensors; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | no disponibles (heredados del modelo base, sin especificar) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only denso con atención causal estándar. El ajuste se realizó con LlamaFactory en modalidad SFT de fine-tune completo (no LoRA), con learning rate 1e-5, schedule coseno con 3% de warmup por etapa, precisión bf16, AdamW 8-bit paginado, longitud máxima de 4.096 tokens y semilla 0. El batch efectivo fue de 16 filas por paso, donde un paso equivale a una actualización del optimizador.

El conjunto de entrenamiento de la etapa 1 (`ILSR`, 5.304 pasos) mezcla y baraja 21.335 filas expertas liberadas de ALFWorld con 21.086 filas de reflexión escritas por Qwen3.8-27B-FP8 a partir de las alternativas del propio modelo base y sus resultados simulados con MemoSim-r2, filtradas con el modelo base (criterios D-108 y D-128). El checkpoint publicado corresponde al paso 500, es decir, 0,19 épocas sobre las 42.421 filas totales; el estado del optimizador no se incluye. La innovación metodológica es el pipeline de reflexión aumentada por simulación (MemoSim) para generar datos de entrenamiento de agente sin interacción real con el entorno.

## Capacidades

- Generación de texto y razonamiento de propósito general heredados de Llama 3.2 3B Instruct.
- Ejecución de tareas de agente en ALFWorld: navegación por habitaciones, manipulación de objetos y cumplimiento de instrucciones domésticas en formato TextWorld.
- Razonamiento multi-paso con planificación de acciones en entornos textuales parcialmente observables.
- Generación de reflexiones y alternativas de acción (capacidad inducida por las filas de reflexión del entrenamiento).
- Soporte de tool calling / function calling: no documentado en la información disponible.
- Capacidades multilingües: no documentadas; el entrenamiento se realizó sobre datos en inglés de ALFWorld.
- Capacidades especiales (visión, audio, modo thinking explícito): no disponibles.

## Casos de uso

- Investigación en entrenamiento de agentes: replicar o extender la receta ILSR con datos expertos más reflexiones simuladas para estudiar cómo afecta la composición del dataset al éxito en ALFWorld. El checkpoint intermedio permite analizar curvas de aprendizaje a 0,19 épocas.
- Evaluación de pipelines de reflexión sintética: usar el modelo como referencia para medir si las reflexiones generadas por un modelo mayor (Qwen3.8-27B-FP8) transferidas a un modelo de 3B mejoran la tasa de éxito frente a SFT solo con datos expertos.
- Baseline de agentes en entornos TextWorld: servir como punto de comparación de bajo coste (3,6B parámetros) frente a agentes basados en modelos de 7B o 70B en tareas domésticas.
- Estudio de checkpoints intermedios: comparar el rendimiento del paso 500 con el checkpoint final de 5.304 pasos para analizar el efecto del sobreentrenamiento o del olvido catastrófico en tareas de agente.
- Prototipado de entornos de simulación: integrar el modelo en bucles de simulación tipo MemoSim para generar trayectorias sintéticas y filtrar las de mayor calidad con un modelo juez.
- Docencia y experimentación con LlamaFactory: ejemplo reproducible de fine-tune completo con AdamW 8-bit paginado y schedule coseno sobre un dataset de 42.421 filas en una sola GPU de consumo.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Resultado |
|---|---|---|
| ALFWorld (split seen) | 128 episodios, validación estilo verl-agent (semillas 1000+), 50 pasos, temperatura 0.4 | 57,0 de éxito (pesos en la actualización 500 de 5.304) |

No se han publicado otros resultados de benchmarks en la información disponible (MMLU, HumanEval, GSM8K u otros no están documentados).

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, 10-12 GB con contexto de 4.096 tokens.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2 GB (no se publican cuantizaciones oficiales, habría que generarlas).
- GPU recomendadas: A100 40GB, H100, L40S para despliegue en producción; RTX 4090, RTX 3090, RTX 4080 para inferencia en bf16.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 (24 GB) en bf16 con holgura, y en GPUs de 12-16 GB con cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp (previa conversión a GGUF), Ollama (previa conversión), transformers con safetensors.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_MemoSim-r2 (este) | 3,6B | 4.096 | SFT completo, datos expertos + reflexión simulada | llama3.2 | Hugging Face, 24 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128K (modelo base) | Instruct general | llama3.2 | Hugging Face, ampliamente usado |
| Agentes ALFWorld basados en modelos 7B (p. ej. variantes de la familia osunlp/early-experience) | ~7B | variable | SFT sobre expert_sft | variable | Hugging Face |

La comparación de rendimiento con alternativas no está disponible: solo se documenta el 57,0 de éxito en ALFWorld para este checkpoint, sin resultados publicados de los modelos comparables en la misma configuración de evaluación.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden al paso 500 de 5.304 (0,19 épocas); no es un modelo terminado y su rendimiento puede ser sustancialmente inferior al del checkpoint final.
- Evaluación limitada: un único resultado en ALFWorld (split seen, 128 episodios); no hay datos en split unseen ni en otros benchmarks, por lo que la generalización no está caracterizada.
- Dominio estrecho: el ajuste está especializado en tareas domésticas de TextWorld; el rendimiento en conversación general, código o matemáticas puede degradarse respecto al modelo base.
- Idiomas: el entrenamiento usa datos en inglés de ALFWorld; no se documenta soporte multilingüe y es probable que el rendimiento en castellano sea limitado.
- Riesgo de alucinación: como modelo de 3B ajustado sobre datos sintéticos de reflexión, puede generar acciones o reflexiones plausibles pero incorrectas; el filtrado de las reflexiones se hizo con el propio modelo base, lo que puede propagar sesgos.
- Licencia Llama 3.2: uso comercial permitido bajo los términos de la licencia, con obligaciones de atribución ("Built with Llama") y restricciones de la política de uso aceptable de Meta; conviene revisar los términos completos antes de desplegar.
- Sin cuantizaciones oficiales ni pipeline declarado: el repositorio solo contiene safetensors; para llama.cpp u Ollama hay que convertir los pesos.
- Procedencia incompleta: la sección "Provenance" de la model card aparece vacía en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_MemoSim-r2_nomem_bs16_ILSR.500.5304
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de experiencias expertas: https://huggingface.co/datasets/osunlp/early-experience
- LlamaFactory (framework de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
- ALFWorld (entorno y benchmark): https://github.com/alfworld/alfworld
- verl-agent (referencia de validación): https://github.com/volcengine/verl
