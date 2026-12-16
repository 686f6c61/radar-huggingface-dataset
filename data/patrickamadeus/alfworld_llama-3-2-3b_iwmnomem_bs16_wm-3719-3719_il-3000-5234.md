# patrickamadeus/alfworld_Llama-3.2-3B_IWMnomem_bs16_WM.3719.3719_IL.3000.5234

## Resumen

Este repositorio contiene un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct` realizado por el usuario patrickamadeus para la tarea de ALFWorld, un entorno de tareas domésticas en texto (TextWorld). El modelo forma parte de un proyecto de investigación sobre "experiencia imaginada" (imagined experience) y se ha entrenado en dos etapas: primero como modelo del mundo (world model) que predice la siguiente observación a partir de un estado y una acción, y después con filas expertas de la tarea. El checkpoint publicado corresponde al paso 3.000 de una planificación de 5.234 pasos de la segunda etapa, por lo que es una instantánea intermedia y no el modelo final.

El modelo tiene 3.606.752.256 parámetros (3,6 mil millones) y se distribuye en formato safetensors con un tamaño de repositorio de 7,2 GB. Su relevancia es acotada: es un artefacto de investigación con muy pocas descargas (28) y sin likes, orientado a reproducir experimentos de agentes en entornos textuales, no a un uso generalista. La model card reporta una tasa de éxito de 71,1 en ALFWorld (128 episodios del split "seen", 50 pasos, temperatura 0,4).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Llama 3.2, decoder-only), ajuste fino completo de Llama-3.2-3B-Instruct |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima durante el entrenamiento) |
| Tipos de cuantizacion | no disponible (solo pesos en safetensors; la cuantizacion dependería del runtime) |
| Idiomas soportados | no disponible (heredados del modelo base, no declarados en la model card) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct` y se entrena con LlamaFactory SFT mediante ajuste fino completo, con tasa de aprendizaje 1e-5, planificación coseno con un 3% de warmup por etapa, precisión bf16, AdamW 8-bit paginado, longitud máxima de 4.096 tokens y semilla 0.

El entrenamiento consta de dos etapas. La primera (etiquetada `WM.3719.3719`) es de modelo del mundo: 59.495 filas de transiciones (estado, acción) a siguiente observación, combinando transiciones expertas con observaciones reales y alternativas generadas por Llama-3.2-3B-Instruct en el mismo simulador sin memoria (`MEMOSIM_MEMORY=none`); se completó una época (3.719 pasos de 3.719). La segunda etapa (etiquetada `IL.3000.5234`) usa 21.335 filas expertas del dataset `osunlp/early-experience` (`alfworld/expert_sft.jsonl`), con una planificación de 5.234 pasos (2,25 épocas); el checkpoint publicado es una instantánea en el paso 3.000, no el final. El nombre del repositorio codifica benchmark, modelo, brazo experimental (`IWMnomem`), tamaño de lote efectivo (16 filas por paso) y las dos etapas con sus pasos.

## Capacidades

- Generación de texto y razonamiento en el dominio de tareas domésticas de ALFWorld (TextWorld).
- Predicción de la siguiente observación dado un estado y una acción (capacidad de modelo del mundo adquirida en la etapa 1).
- Ejecución de tareas de agente en entornos textuales mediante instrucciones e interacción multi-paso (hasta 50 pasos en la evaluación reportada).
- Hereda las capacidades generales del modelo base Llama-3.2-3B-Instruct (generación de texto, código y matemáticas básicas), aunque el ajuste fino está especializado en ALFWorld.
- Soporte multilingüe: no disponible en la model card (depende del modelo base).
- No se declara soporte de tool calling, visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.

## Casos de uso

- Evaluación de agentes en entornos textuales: usar el modelo como política de agente en ALFWorld para reproducir la tasa de éxito reportada (71,1 en 128 episodios del split "seen"), útil en investigación sobre planificación y aprendizaje por experiencia.
- Modelo del mundo para planificación: la etapa 1 permite simular transiciones (estado, acción) -> siguiente observación, lo que sirve para entrenar o validar agentes que razonan sobre consecuencias antes de actuar.
- Investigación en "experiencia imaginada": el checkpoint permite reproducir el brazo experimental `IWMnomem` del proyecto `imagined-experience` y comparar con otras variantes del mismo estudio.
- Generación de datos sintéticos de transiciones: el modelo puede proponer observaciones alternativas en el simulador sin memoria, tal como se hizo durante el entrenamiento de la etapa 1.
- Estudio de ajuste fino completo en modelos de 3B: sirve como referencia metodológica (LlamaFactory SFT, bf16, AdamW 8-bit paginado, lr 1e-5) para replicar experimentos similares.
- Análisis de checkpoints intermedios: al ser una instantánea en el paso 3.000 de 5.234, permite estudiar la evolución del rendimiento a lo largo del entrenamiento.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| ALFWorld (split "seen") | Tasa de éxito (128 episodios, 50 pasos, temperatura 0,4) | 71,1 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 7,2 GB solo de pesos, más memoria para el contexto (hasta 4.096 tokens) y el runtime; en la práctica, del orden de 8-10 GB.
- En cuantización de 8 bits: alrededor de 3,6 GB de pesos; en 4 bits, alrededor de 1,8 GB (estimaciones a partir del número de parámetros, no publicadas por el autor).
- GPU recomendadas: cabe en GPUs de consumo como RTX 4090 (24 GB) en bf16 sin problemas; también en RTX 3090, RTX 4080 y similares con 12 GB o más en bf16, o en GPUs de 8 GB con cuantización. Para despliegue en producción, A100 o H100 son sobredimensionadas para este tamaño.
- Opciones de despliegue: al ser un modelo Llama 3.2 en safetensors, es compatible con vLLM, TGI, llama.cpp (previa conversión a GGUF), Ollama y transformers.
- Latencia y throughput estimados: no disponible (no se han publicado mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (alfworld_Llama-3.2-3B_IWMnomem) | 3,6B | 4.096 (entrenamiento) | ALFWorld: 71,1 de éxito | llama3.2 | Hugging Face, 28 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128K (modelo base) | No evaluado en ALFWorld en esta ficha | llama3.2 | Hugging Face, ampliamente disponible |
| Otros ajustes finos de Llama-3.2-3B para agentes | no disponible | no disponible | no disponible | llama3.2 | no disponible |

La comparación con alternativas de la misma categoría (ajustes finos de 3B para ALFWorld) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Es una instantánea intermedia (paso 3.000 de 5.234): el rendimiento puede no ser el final del entrenamiento y el autor no publica el checkpoint final.
- El ajuste fino está especializado en ALFWorld; fuera de ese dominio, el comportamiento puede degradarse respecto al modelo base.
- La model card no declara idiomas soportados ni sesgos conocidos; se heredan los del modelo base Llama-3.2-3B-Instruct, no documentados aquí.
- Riesgo de alucinación: no evaluado en la información disponible; en tareas de agente textual, las observaciones generadas por el modelo del mundo pueden ser inexactas.
- Licencia llama3.2: el uso comercial está sujeto a los términos de la licencia de Llama 3.2, que incluyen restricciones y obligaciones de atribución; conviene revisarla antes de cualquier uso en producción.
- El repositorio no incluye el estado del optimizador ni el checkpoint final; la carpeta `resume/` contiene la configuración, hashes del dataset y el commit de git, pero no los pesos finales.
- El pipeline no está declarado en el Hub y el número de descargas (28) y likes (0) indican un uso muy limitado; no hay evidencia de validación por terceros.
- La evaluación se limita a 128 episodios del split "seen" con una configuración concreta (50 pasos, temperatura 0,4); no hay datos sobre el split "unseen" ni sobre robustez.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IWMnomem_bs16_WM.3719.3719_IL.3000.5234
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Dataset de filas expertas: https://huggingface.co/datasets/osunlp/early-experience (archivo `alfworld/expert_sft.jsonl`)
