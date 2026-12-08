# patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16-s1_ILSR.4000.5308

## Resumen

El modelo `alfworld_Llama-3.2-3B_MemoSim_bs16-s1_ILSR.4000.5308` es un ajuste fino completo de `meta-llama/Llama-3.2-3B-Instruct` publicado por el usuario patrickamadeus en Hugging Face. No es un modelo de propósito general, sino un checkpoint especializado en la resolución de tareas domésticas del benchmark ALFWorld (TextWorld), un entorno de agentes textuales donde el modelo debe interpretar observaciones, planificar acciones y manipular objetos mediante comandos. El nombre codifica la receta de entrenamiento: benchmark `alfworld`, modelo base Llama-3.2-3B, método `MemoSim`, batch efectivo 16 y una etapa de SFT con *expert + reflection rows* que se detuvo en el paso 4.000 de 5.308.

Arquitectura transformer decoder-only con 3.606.752.256 parámetros (3,6B), heredada íntegramente de Llama-3.2-3B-Instruct. El ajuste se realizó con LlamaFactory en modo full fine-tune, learning rate 1e-5, schedule coseno con 3% de warmup, bf16, AdamW 8-bit paginado y longitud máxima de 4.096 tokens. El resultado reportado es un 85,2% de éxito en 128 episodios del split *seen* de ALFWorld, una cifra notable para un modelo de 3B en tareas de agente multi-paso.

Su relevancia es acotada pero clara: demuestra que un modelo pequeño, con una estrategia de datos que combina trayectorias expertas con filas de reflexión generadas por un modelo mayor (Qwen3.8-27B-FP8) y filtradas, puede alcanzar un rendimiento alto en un benchmark de agentes sin necesidad de un LLM de decenas de miles de millones de parámetros. Es un artefacto de investigación, no un modelo listo para producción general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento; contexto nativo de Llama 3.2: 131.072) |
| Tipos de cuantizacion | no disponible (repo solo en safetensors; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | no disponibles (el modelo base soporta 8 idiomas oficiales; el ajuste fino está orientado a inglés de ALFWorld) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Tamano del repo | 7,2 GB |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Benchmark de entrenamiento | ALFWorld (TextWorld) |
| Método | MemoSim, SFT full fine-tune |
| Descargas | 39 |
| Likes | 0 |

## Arquitectura y entrenamiento

La arquitectura es la de Llama-3.2-3B-Instruct sin modificaciones estructurales: transformer decoder-only con atención por grupos (GQA), RoPE y normalización RMSNorm, entrenado originalmente por Meta con 131.072 tokens de contexto nativo. El ajuste fino no altera la arquitectura; solo actualiza los pesos mediante SFT supervisado con LlamaFactory, en precisión bf16 y con AdamW 8-bit paginado para reducir el consumo de memoria del optimizador durante el full fine-tune.

El entrenamiento se organiza en una única etapa de SFT (`ILSR.4000.5308`) sobre 42.461 filas: 21.335 filas expertas liberadas del dataset `osunlp/early-experience` (archivo `alfworld/expert_sft.jsonl`) más 21.126 filas de reflexión generadas por Qwen3.8-27B-FP8 a partir de las alternativas del propio modelo base y de sus resultados simulados con MemoSim (r2), filtradas posteriormente con el modelo base. Las filas se mezclan y se barajan. El checkpoint publicado corresponde al paso 4.000 de un schedule de 5.308 pasos, es decir, 1,51 épocas sobre las 42.461 filas y un snapshot tomado a mitad del schedule (no es el modelo final). El learning rate es 1e-5 con schedule coseno y 3% de warmup, batch efectivo de 16 filas por paso, seed 0 y longitud máxima de 4.096 tokens.

La innovación técnica no está en la arquitectura sino en la receta de datos: el uso de un modelo mayor (Qwen3.8-27B-FP8) para generar filas de reflexión sobre las propias alternativas del modelo pequeño, simuladas con MemoSim y filtradas con el propio base model, es una forma de destilación de razonamiento agéntico que evita depender únicamente de trayectorias expertas humanas o de un profesor del mismo tamaño.

## Capacidades

- Generación de texto y razonamiento multi-paso en entornos textuales de agentes.
- Planificación y ejecución de acciones en ALFWorld: navegación entre habitaciones, búsqueda de objetos, manipulación (tomar, dejar, abrir, calentar, enfriar, limpiar) y cumplimiento de tareas domésticas compuestas.
- Interpretación de observaciones textuales del entorno y emisión de comandos válidos según la gramática de TextWorld.
- Razonamiento con reflexión: el ajuste incorpora filas de reflexión que enseñan al modelo a evaluar alternativas y sus consecuencias simuladas.
- Soporte de tool calling / function calling: no disponible de forma explícita; el modelo base Llama-3.2-3B-Instruct lo soporta, pero el ajuste fino no documenta preservación de esta capacidad.
- Capacidades de agente multi-paso: sí, es el núcleo del ajuste (hasta 50 pasos por episodio en la evaluación).
- Capacidades multilingües: no evaluadas; el ajuste se realizó sobre datos en inglés de ALFWorld.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- **Investigación en agentes textuales**: usar el checkpoint como baseline o punto de partida para experimentos de planificación en ALFWorld, comparando recetas de datos (expertas vs. reflexión) con un modelo de 3B que cabe en una sola GPU.
- **Evaluación de técnicas de destilación de razonamiento**: el modelo sirve para estudiar si filas de reflexión generadas por un profesor mayor (Qwen3.8-27B-FP8) y filtradas mejoran el rendimiento agéntico de un modelo pequeño; su tasa de éxito del 85,2% en el split *seen* es una referencia útil.
- **Prototipado de asistentes domésticos simulados**: en entornos de simulación tipo TextWorld o Household, el modelo puede generar secuencias de acciones para tareas como "calienta una manzana y colócala en el frigorífico", útil para validar pipelines de agente antes de escalar a modelos mayores.
- **Generación de datos sintéticos de trayectorias**: dado que el modelo resuelve ALFWorld con alta tasa de éxito, puede emplearse para producir rollouts que alimenten posteriores rondas de SFT o RL en el mismo dominio.
- **Ablaciones de recetas de entrenamiento**: al estar publicado un checkpoint intermedio (paso 4.000 de 5.308), es útil para analizar la curva de aprendizaje y el efecto del número de pasos en el rendimiento agéntico.
- **Despliegue en hardware limitado para agentes de dominio cerrado**: con 3,6B parámetros y pesos en bf16 (7,2 GB), el modelo puede ejecutarse en una GPU consumer de 16 GB o en cuantización de 8 bits en GPUs de 8-12 GB, lo que permite iterar rápido en experimentos de agente sin clúster.

## Benchmarks y rendimiento

| Benchmark | Split | Episodios | Pasos máx. | Temperatura | Métrica | Resultado |
|---|---|---|---|---|---|---|
| ALFWorld | seen | 128 | 50 | 0,4 | Tasa de éxito | 85,2 |

El resultado corresponde a los pesos del update 4.000 de 5.308, evaluados con la validación de verl-agent (seeds 1000+). No se han publicado resultados en MMLU, HumanEval, GSM8K ni otros benchmarks de propósito general en la información disponible, ni comparaciones directas con otros modelos en la model card.

## Requisitos de hardware

- **VRAM en bf16**: aproximadamente 7,2 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, 10-12 GB para inferencia con contexto de 4.096 tokens.
- **VRAM en cuantización 8 bits**: ~3,6-4 GB de pesos; viable en GPUs de 8 GB con contexto moderado.
- **VRAM en cuantización 4 bits**: ~2 GB de pesos; viable en GPUs de 6-8 GB, aunque no se publican GGUF oficiales y habría que convertir los safetensors.
- **GPU recomendadas**: RTX 4090 (24 GB) o A100/H100 para full fine-tune o evaluación a gran escala; RTX 3090/4080 (16-24 GB) para inferencia en bf16; RTX 4060 Ti 16 GB o similar para inferencia cuantizada.
- **Cabe en GPU consumer**: sí, en bf16 en tarjetas de 16 GB o más; en 8 bits en tarjetas de 8-12 GB.
- **Opciones de despliegue**: vLLM y TGI para serving con throughput alto; llama.cpp/Ollama tras conversión a GGUF (no publicada); transformers + accelerate para scripts de evaluación de agentes.
- **Latencia y throughput**: no disponibles en la información proporcionada. Al ser un modelo de 3,6B denso, se espera un throughput alto en A100/H100, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_MemoSim (este) | 3,6B | 4.096 (entrenamiento) | ALFWorld, agentes textuales | llama3.2 | Hugging Face, 39 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 131.072 | Propósito general, instrucciones | llama3.2 | Hugging Face, ampliamente disponible |
| Qwen2.5-3B-Instruct | 3,1B | 32.768 | Propósito general, multilingüe | Apache 2.0 | Hugging Face, ampliamente disponible |

La comparación con los modelos base es directa en tamaño y arquitectura, pero no en especialización: este checkpoint está optimizado para ALFWorld y no se han publicado evaluaciones en benchmarks de propósito general que permitan comparar su rendimiento fuera del dominio. No se dispone de datos de otros modelos ajustados específicamente en ALFWorld en la información proporcionada.

## Limitaciones y advertencias

- **Checkpoint intermedio**: los pesos publicados corresponden al paso 4.000 de 5.308, no al modelo final del schedule; el rendimiento podría diferir del modelo completamente entrenado.
- **Especialización estrecha**: el ajuste está orientado a ALFWorld/TextWorld; fuera de ese dominio, el modelo puede degradar su comportamiento respecto al base y no se han evaluado sus capacidades generales.
- **Riesgo de alucinación en comandos**: en entornos de agente, el modelo puede emitir acciones no válidas según la gramática de TextWorld; no se documenta un validador de acciones en la model card.
- **Idioma**: el ajuste se realizó sobre datos en inglés; el rendimiento en castellano u otros idiomas no está evaluado y probablemente sea inferior al del base.
- **Contexto de entrenamiento limitado a 4.096 tokens**: aunque el base soporta 131.072, el ajuste fino se hizo con esa longitud máxima, por lo que el comportamiento con contextos más largos no está garantizado.
- **Licencia Llama 3.2**: uso comercial permitido bajo la Llama 3.2 Community License, con restricciones (p. ej., umbral de 700 millones de usuarios mensuales para licencia adicional, obligación de atribución "Built with Llama" y cláusulas de uso aceptable). Revisar los términos antes de desplegar en producción.
- **Sin datos de sesgo**: no se han publicado análisis de sesgos ni evaluaciones de seguridad específicas para este checkpoint.
- **Escaso soporte comunitario**: 39 descargas y 0 likes; no hay issues, demos ni documentación adicional más allá de la model card.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_MemoSim_bs16-s1_ILSR.4000.5308
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de filas expertas: https://huggingface.co/datasets/osunlp/early-experience
- ALFWorld (benchmark): https://alfworld.github.io/
- verl-agent (validación): https://github.com/langfengQ/verl-agent
- LlamaFactory: https://github.com/hiyouga/LLaMA-Factory
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
