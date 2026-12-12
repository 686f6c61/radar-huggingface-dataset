# patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16-s2_ILSR.4500.5308

## Resumen

El modelo `alfworld_Llama-3.2-3B_SRq38_bs16-s2_ILSR.4500.5308` es un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct`, desarrollado por el usuario de Hugging Face patrickamadeus, especializado en la resolución de tareas de ALFWorld, un entorno de referencia basado en TextWorld que plantea tareas domésticas en lenguaje natural. El modelo no es un LLM de propósito general, sino un artefacto de investigación orientado a agentes que deben navegar, manipular objetos y completar objetivos dentro de un hogar simulado.

La relevancia del checkpoint radica en su proceso de entrenamiento: combina 21.335 filas expertas del conjunto `osunlp/early-experience` con 21.122 filas de reflexión generadas por Qwen3.8-27B-FP8 a partir de las alternativas del propio modelo base y sus resultados reales, filtradas con el propio Llama-3.2-3B. El resultado es un ajuste supervisado (SFT) de 5.308 pasos del que se publica el snapshot en el paso 4.500, con una tasa de éxito reportada del 83,6 % en 128 episodios de la partición vista de ALFWorld.

Se trata, por tanto, de un modelo de nicho, con licencia Llama 3.2, pesos en safetensors (3.606.752.256 parámetros, 7,2 GB de repositorio) y sin pipeline declarado. Su interés es fundamentalmente metodológico: demuestra que un modelo de 3B puede alcanzar un rendimiento alto en ALFWorld mediante SFT con datos de reflexión sintéticos y filtrado, sin necesidad de RL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, basado en `meta-llama/Llama-3.2-3B-Instruct`) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el entrenamiento usa `max length` de 4.096 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente bf16) |
| Idiomas soportados | no disponible (heredados del modelo base Llama 3.2, que soporta 8 idiomas oficiales) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Llama 3.2 de 3B parámetros, un transformer decoder-only con atención agrupada (GQA) y RoPE, en su variante Instruct. Sobre esa base se aplica un ajuste fino completo (no LoRA) mediante LlamaFactory SFT, con learning rate 1e-5, scheduler coseno con 3 % de warmup por etapa, precisión bf16, AdamW paginado de 8 bits, longitud máxima de 4.096 tokens y semilla 2. El tamaño efectivo de batch es de 16 filas por paso (bs16-s2).

El conjunto de entrenamiento de la etapa 1 (`ILSR`) combina 21.335 filas expertas liberadas del dataset `osunlp/early-experience` (archivo `alfworld/expert_sft.jsonl`) con 21.122 filas de reflexión escritas por Qwen3.8-27B-FP8 a partir de las alternativas generadas por el propio modelo base y sus resultados reales, filtradas con el modelo base (decisiones D-108 y D-122 del proyecto). En total, 42.457 filas, lo que equivale a 1,70 épocas sobre el schedule de 5.308 pasos. El checkpoint publicado corresponde al paso 4.500, es decir, un snapshot a mitad de schedule. No se menciona RLHF, DPO ni decodificación especulativa en la información disponible.

## Capacidades

- Generación de texto y razonamiento paso a paso en el dominio de tareas domésticas de ALFWorld (TextWorld).
- Ejecución de acciones de agente: navegación entre habitaciones, búsqueda, recogida, colocación, apertura y cierre de objetos y contenedores, calentamiento y enfriamiento de objetos, limpieza.
- Razonamiento multi-paso orientado a objetivos: el modelo debe planificar secuencias de acciones para completar la tarea asignada.
- Capacidad de reflexión entrenada explícitamente: el dataset incluye filas de reflexión sobre alternativas y resultados reales, lo que favorece la auto-corrección.
- Soporte de tool calling / function calling: no disponible de forma explícita en la model card; el entorno ALFWorld usa un formato de acciones textual, no herramientas externas.
- Capacidades multilingües: no evaluadas; heredadas del modelo base Llama 3.2 (8 idiomas oficiales), pero el ajuste se ha hecho exclusivamente sobre datos en inglés de ALFWorld.
- Capacidades especiales: no se declara modo thinking explícito ni visión ni audio.

## Casos de uso

- Investigación en agentes de texto: reproducción de experimentos de ALFWorld con un modelo de 3B que alcanza 83,6 % de éxito, útil como baseline ligero frente a modelos mucho mayores en entornos TextWorld.
- Evaluación de metodologías de SFT con datos sintéticos: el checkpoint permite comparar el efecto de las filas de reflexión generadas por un modelo mayor (Qwen3.8-27B-FP8) frente a SFT solo con datos expertos.
- Desarrollo de agentes domésticos simulados: prototipado de políticas de manipulación de objetos en entornos TextWorld antes de trasladar el pipeline a robótica o simulación 3D.
- Estudio de currículos de entrenamiento: al publicarse un snapshot intermedio (paso 4.500 de 5.308), sirve para analizar la curva de aprendizaje y el efecto del número de épocas (1,70) sobre el rendimiento final.
- Generación de trayectorias para destilación: el modelo puede usarse para producir rollouts en ALFWorld que alimenten el entrenamiento de modelos más pequeños o de políticas de RL.
- Benchmarking de infraestructura de inferencia: al ser un modelo de 3B con contexto de 4.096 tokens, es adecuado para medir throughput y latencia en vLLM, TGI o llama.cpp en GPUs de consumo.
- Reproducibilidad de experimentos: el repositorio incluye `resume/` con la configuración exacta, hashes de dataset y commit de git, lo que facilita la réplica del entrenamiento.

## Benchmarks y rendimiento

| Benchmark | Métrica | Resultado | Configuración |
|---|---|---|---|
| ALFWorld (split visto) | Tasa de éxito | 83,6 | 128 episodios, seeds 1000+, 50 pasos, temperatura 0,4, pesos en el update 4.500 de 5.308 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. La única métrica reportada es la tasa de éxito en ALFWorld.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 7,2 GB en bf16/fp16 (tamaño del repositorio); en cuantización de 8 bits, en torno a 4 GB; en 4 bits, alrededor de 2,5 GB (estimaciones a partir del número de parámetros, no confirmadas por el autor).
- GPU recomendadas: A100 40 GB u H100 para despliegue en producción con contexto completo de 4.096 tokens y batches grandes; RTX 4090 (24 GB) y RTX 3090 (24 GB) para inferencia en bf16 sin problemas; GPUs de 8-12 GB (RTX 4070, RTX 3060 12 GB) solo con cuantización de 8 o 4 bits.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090 y equivalentes, especialmente con cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con `AutoModelForCausalLM`. Al ser un fine-tune de Llama 3.2 3B Instruct, es compatible con las herramientas estándar del ecosistema Llama.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | ALFWorld (visto) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_SRq38 (este) | 3,6 B | 4.096 (entrenamiento) | 83,6 % | llama3.2 | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,2 B | 128 K | no disponible | llama3.2 | Hugging Face |
| Modelos ALFWorld de referencia (p. ej. los reportados en `osunlp/early-experience`) | variable | variable | no disponible en esta ficha | variable | Hugging Face / GitHub |

La comparación directa con alternativas de la misma categoría (agentes para ALFWorld) no está disponible en la información proporcionada. El modelo base Llama-3.2-3B-Instruct no reporta resultados en ALFWorld en su model card, por lo que no se puede establecer una mejora cuantitativa atribuible al fine-tune a partir de los datos disponibles, más allá de la tasa de éxito reportada por el autor.

## Limitaciones y advertencias

- Especialización extrema: el modelo está ajustado exclusivamente para ALFWorld; su rendimiento en tareas generales de lenguaje, código o matemáticas puede degradarse respecto al modelo base.
- Riesgo de alucinación: en entornos de agente, el modelo puede generar acciones no válidas o inventar objetos y ubicaciones; el autor no reporta tasas de acciones inválidas.
- Snapshot intermedio: los pesos corresponden al paso 4.500 de 5.308, por lo que no es el checkpoint final del schedule; el rendimiento podría diferir del modelo completamente entrenado.
- Contexto limitado en entrenamiento: 4.096 tokens, aunque el modelo base soporta 128 K; no se ha validado el comportamiento con contextos largos.
- Idiomas: el ajuste se ha realizado sobre datos en inglés; no hay evaluación multilingüe.
- Sesgos: no se documentan análisis de sesgos; al heredar el modelo base Llama 3.2, arrastra los sesgos conocidos de esa familia.
- Licencia: Llama 3.2, con las restricciones de uso comercial y de redistribución de la licencia comunitaria de Meta; es necesario revisar los términos antes de un uso en producción.
- Uso en producción: no se declara pipeline, ni evaluación fuera de ALFWorld, ni pruebas de robustez; no se recomienda su despliegue en aplicaciones de usuario final sin una evaluación adicional.
- Reproducibilidad: el autor indica que el estado del optimizador no se publica, solo los pesos y la configuración en `resume/`; la réplica exacta del entrenamiento no está garantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16-s2_ILSR.4500.5308
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Dataset de experiencias expertas: https://huggingface.co/datasets/osunlp/early-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
