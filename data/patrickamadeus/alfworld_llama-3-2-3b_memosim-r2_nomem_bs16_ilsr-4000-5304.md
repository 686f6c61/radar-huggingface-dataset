# patrickamadeus/alfworld_Llama-3.2-3B_MemoSim-r2_nomem_bs16_ILSR.4000.5304

## Resumen

alfworld_Llama-3.2-3B_MemoSim-r2_nomem_bs16_ILSR.4000.5304 es un ajuste fino completo (full fine-tune) de meta-llama/Llama-3.2-3B-Instruct realizado por el usuario patrickamadeus sobre el benchmark ALFWorld (tareas domésticas de TextWorld). El modelo está especializado en resolución de tareas de agente en entornos textuales, donde debe interpretar observaciones del entorno y emitir acciones válidas para completar objetivos como encontrar objetos, calentarlos o limpiarlos y colocarlos en su destino.

El checkpoint publicado corresponde al paso 4.000 de un esquema de 5.304 pasos de la etapa denominada ILSR, que combina 21.335 filas expertas del dataset osunlp/early-experience alfworld/expert_sft.jsonl con 21.086 filas de reflexión generadas por Qwen3.8-27B-FP8 y filtradas con el propio modelo base. El nombre del repositorio codifica el benchmark, el modelo base, la variante de memoria simulada (MemoSim-r2), el tamaño de batch efectivo (16) y el estado del checkpoint.

Se trata de un artefacto de investigación con 3.606.752.256 parámetros reales en safetensors (7,2 GB de repositorio), pensado para reproducir experimentos de agentes sobre ALFWorld más que para uso general en producción. Su relevancia radica en que documenta de forma explícita la receta de entrenamiento y el resultado obtenido (80,5 % de éxito en 128 episodios del split seen), lo que permite auditar el efecto del ajuste fino sobre un modelo base pequeño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, fine-tune completo) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud máxima de entrenamiento); la ventana nativa del modelo base Llama 3.2 3B es de 131.072 tokens, no verificada tras el fine-tune |
| Tipos de cuantizacion | no disponible (repo solo con safetensors en bf16) |
| Idiomas soportados | no disponible (el modelo base soporta principalmente inglés; el fine-tune se entrena sobre ALFWorld, en inglés) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.2-3B-Instruct, un transformer decoder-only denso con 3.606.752.256 parámetros, y se somete a un fine-tune completo (no LoRA) mediante LlamaFactory SFT. La configuración de entrenamiento es: learning rate 1e-5, scheduler coseno con 3 % de warmup por etapa, precisión bf16, optimizador paged AdamW de 8 bits, longitud máxima de 4.096 tokens y semilla 0. Un paso equivale a una actualización del optimizador sobre 16 filas efectivas.

La etapa ILSR mezcla y baraja 42.421 filas: 21.335 filas expertas liberadas de ALFWorld (osunlp/early-experience, alfworld/expert_sft.jsonl) y 21.086 filas de reflexión escritas por Qwen3.8-27B-FP8 a partir de alternativas del propio modelo base y sus resultados simulados con MemoSim (variante r2), filtradas con el modelo base según los criterios D-108 y D-128. El checkpoint publicado corresponde al paso 4.000 de 5.304, es decir, 1,51 épocas sobre el conjunto combinado; al ser un snapshot intermedio, no incluye el estado del optimizador. La innovación técnica destacable es el uso de reflexiones sintéticas simuladas (MemoSim) para aumentar la señal de aprendizaje en tareas de agente con recompensa escasa.

## Capacidades

- Generación de acciones de agente en entornos textuales de tipo ALFWorld: interpreta observaciones del entorno y emite comandos válidos (go to, take, heat, clean, put, examine, inventory).
- Razonamiento multi-paso orientado a objetivos dentro de episodios de hasta 50 pasos.
- Planificación implícita a partir de ejemplos expertos y reflexiones sintéticas sobre alternativas de acción.
- Generación de texto en inglés heredada del modelo base Llama-3.2-3B-Instruct.
- No se documenta soporte explícito de tool calling, function calling ni APIs estructuradas más allá del formato de acciones de ALFWorld.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido (thinking mode).
- Capacidades multilingües: no disponibles; el entrenamiento se limita a tareas en inglés.

## Casos de uso

- Investigación en agentes sobre ALFWorld: reproducir el resultado publicado (80,5 % de éxito en 128 episodios del split seen) y comparar variantes de la receta MemoSim-r2 frente al modelo base.
- Evaluación de fine-tuning completo en modelos pequeños: servir como referencia de qué rendimiento se obtiene con 3B parámetros y 42.421 filas de SFT frente a alternativas con LoRA o modelos mayores.
- Generación de datos de entrenamiento para agentes: usar el modelo como generador de trayectorias candidatas en entornos TextWorld, que luego se filtran con un modelo mayor.
- Estudio de currículos de reflexión sintética: analizar el efecto de las 21.086 filas de reflexión generadas por Qwen3.8-27B-FP8 sobre la tasa de éxito en tareas domésticas.
- Baseline en pipelines de evaluación de agentes: integrarlo en harnesses tipo verl-agent para validar métricas de éxito con semillas 1000+ y temperatura 0,4.
- Docencia y experimentación con licencia Llama 3.2: desplegarlo en un entorno controlado para enseñar ajuste fino de agentes sin depender de modelos propietarios.

## Benchmarks y rendimiento

| Benchmark | Configuracion | Resultado |
|---|---|---|
| ALFWorld (split seen) | 128 episodios, semillas 1000+, 50 pasos, temperatura 0,4, checkpoint paso 4.000/5.304 | 80,5 % de éxito |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 7,2 GB solo para pesos, más overhead de activaciones y KV cache; aproximadamente 9-10 GB en la práctica con contexto de 4.096 tokens.
- VRAM estimada en cuantización de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2,5 GB (requiere convertir los safetensors a GGUF o AWQ, no incluido en el repo).
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluación a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia en bf16 con comodidad.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB), RTX 3090 (24 GB), RTX 4080 (16 GB) e incluso en GPUs de 12 GB si se cuantiza a 8 bits.
- Opciones de despliegue: vLLM y TGI para serving en bf16; llama.cpp y Ollama tras conversión a GGUF; transformers con accelerate para scripts de evaluación.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ALFWorld (seen) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_MemoSim-r2 (este) | 3,6B | 4.096 (entrenamiento) | 80,5 % (128 episodios) | llama3.2 | Hugging Face, 25 descargas |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,2B | 131.072 | no disponible en esta ficha | llama3.2 | Hugging Face, ampliamente disponible |
| Alternativas de agente sobre ALFWorld de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos verificados de otros fine-tunes de agente de 3B parámetros sobre ALFWorld en la información proporcionada.

## Limitaciones y advertencias

- Es un snapshot intermedio (paso 4.000 de 5.304): no representa el modelo final de la etapa ILSR y no incluye el estado del optimizador, por lo que no es reanudable tal cual.
- Especialización estrecha: el rendimiento fuera de ALFWorld y de tareas domésticas textuales no está evaluado y probablemente degrade las capacidades generales del modelo base.
- Riesgo de alucinación de acciones y objetos: en entornos con inventario limitado, el modelo puede emitir comandos inválidos o referirse a objetos no presentes.
- Idiomas: el fine-tune se entrena en inglés; el comportamiento en castellano no está documentado.
- Contexto: la longitud de entrenamiento es de 4.096 tokens, muy inferior a la ventana nativa del modelo base; episodios largos pueden truncarse.
- Licencia llama3.2: el uso comercial está sujeto a los términos de la licencia Llama 3.2, que incluyen restricciones y obligaciones de atribución; conviene revisarla antes de cualquier despliegue en producción.
- Sesgos: no documentados por el autor; hereda los del modelo base y los del dataset experto de ALFWorld.
- Madurez: 25 descargas y 0 likes en el momento de la consulta; sin pipeline declarado ni demo asociada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_MemoSim-r2_nomem_bs16_ILSR.4000.5304
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset experto de referencia: osunlp/early-experience (alfworld/expert_sft.jsonl), disponible en Hugging Face
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- ALFWorld (paper y benchmark): https://alfworld.github.io/
- LlamaFactory (framework de SFT utilizado): https://github.com/hiyouga/LLaMA-Factory
- verl-agent (harness de validación citado): https://github.com/volcengine/verl
