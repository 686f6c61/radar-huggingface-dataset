# ronke21/rlcl-Qwen2.5-7B-igbo-s124

## Resumen

`ronke21/rlcl-Qwen2.5-7B-igbo-s124` es un ajuste fino (fine-tune) del modelo Qwen2.5-7B, publicado por el usuario ronke21 en Hugging Face. Por los tags del repositorio (`rlcl`, `forgetting`, `lora-merged`, `igbo-s124`) se trata de un experimento de investigación sobre aprendizaje continuo o regularización contra el olvido catastrófico (catastrophic forgetting), aparentemente orientado al idioma igbo, con adaptadores LoRA fusionados en los pesos base. El modelo se distribuye con acceso restringido (gated) y no cuenta con descargas ni valoraciones en el momento de redactar esta ficha.

El interés de este modelo es fundamentalmente académico: sirve como artefacto reproducible para estudiar cómo un ajuste específico sobre un idioma de bajos recursos afecta al rendimiento general del modelo base. No hay información pública sobre el dataset de entrenamiento, hiperparámetros ni resultados de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 7.615.616.512 (7,6 mil millones) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-7B soporta hasta 131.072 tokens) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; compatible con cuantizacion posterior mediante herramientas estandar) |
| Idiomas soportados | No disponibles en la model card; el nombre del repositorio sugiere igbo |
| Licencia | No disponible |
| Formato de pesos | safetensors (transformers) |
| Modelo base | Qwen/Qwen2.5-7B |
| Tamano del repositorio | 15,2 GB |
| Acceso | Restringido (gated) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen2.5-7B: un transformer decoder-only con atención por grupos (GQA), normalización RMSNorm y embeddings rotatorios (RoPE), entrenado originalmente por Alibaba Qwen con un corpus multilingüe de gran escala. Sobre esa base se ha aplicado un ajuste fino con LoRA cuyos adaptadores se han fusionado en los pesos finales (`lora-merged`), lo que permite cargar el modelo como un checkpoint convencional de 7,6 mil millones de parámetros.

Los tags `rlcl` y `forgetting` apuntan a una metodología de regularización o aprendizaje continuo destinada a mitigar el olvido catastrófico durante el ajuste. El sufijo `igbo-s124` sugiere un experimento sobre igbo en un escenario o semilla concretos, pero no se han publicado detalles sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni los hiperparámetros empleados. Toda esta información debe considerarse no disponible.

## Capacidades

- Generación de texto conversacional en el formato de chat de Qwen2.5 (etiquetas think no aplicables; el modelo base no es de razonamiento explícito).
- Razonamiento, código y matemáticas heredados del modelo base, aunque potencialmente degradados por el ajuste específico.
- Soporte de tool calling y function calling heredado del formato Qwen2.5 (no verificado tras el fine-tune).
- Capacidad multilingüe del modelo base, presumiblemente reforzada en igbo por el ajuste, sin datos públicos que lo confirmen.
- Capacidades de agente y razonamiento multi-paso dependientes del modelo base, no evaluadas.
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Investigación sobre olvido catastrófico: comparar el rendimiento del modelo antes y después del ajuste en tareas generales (MMLU, HumanEval) para medir la degradación introducida por el fine-tune en igbo.
- Evaluación de técnicas de regularización en aprendizaje continuo: usar el checkpoint como referencia reproducible en experimentos que comparen metodologías de ajuste sobre idiomas de bajos recursos.
- Procesamiento de texto en igbo: generación y traducción asistida en este idioma, siempre que se valide previamente la calidad con hablantes nativos, dado que no hay benchmarks publicados.
- Fine-tuning posterior como punto de partida: al estar fusionado el LoRA, puede servir como base para nuevos ajustes en tareas relacionadas con idiomas africanos.
- Estudio de la fusión de adaptadores LoRA: analizar el impacto de fusionar adaptadores en los pesos base frente a mantenerlos separados.
- Docencia y reproducción de experimentos: ejemplo práctico en cursos o talleres sobre ajuste fino y evaluación de modelos de lenguaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 15-16 GB (7,6 mil millones de parámetros a 2 bytes por parámetro más overhead de activaciones).
- Cuantización en 8 bits: alrededor de 8-9 GB de VRAM; en 4 bits (GGUF Q4_K_M o AWQ/GPTQ): aproximadamente 4,5-5,5 GB.
- GPU recomendadas: A100 40/80 GB o H100 para FP16 con contexto largo; RTX 4090 (24 GB) para FP16 con contexto moderado; RTX 3090/4080 para cuantización 8 bits; GPUs consumer de 8-12 GB para cuantización 4 bits.
- Cabe en GPU consumer: sí, con cuantización 4 bits en GPUs de 8 GB o más; en FP16 requiere 16 GB o más.
- Opciones de despliegue: transformers, vLLM, TGI (el repo incluye el tag `text-generation-inference`), llama.cpp y Ollama previa conversión a GGUF.
- Latencia y throughput: no disponibles; dependen de la GPU y la cuantización empleadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ronke21/rlcl-Qwen2.5-7B-igbo-s124 | 7,6 B | No disponible (base: 131.072) | No disponible | Gated en Hugging Face |
| Qwen/Qwen2.5-7B | 7,6 B | 131.072 tokens | Apache 2.0 (modelo base) | Publico en Hugging Face |
| Qwen/Qwen2.5-7B-Instruct | 7,6 B | 131.072 tokens | Apache 2.0 | Publico en Hugging Face |
| Meta-Llama-3.1-8B | 8,0 B | 131.072 tokens | Llama 3.1 Community License | Gated en Hugging Face |

El modelo comparado más directo es el propio Qwen2.5-7B, del que deriva; la diferencia principal es el ajuste en igbo y la posible degradación en tareas generales. No hay datos de rendimiento publicados para el modelo ajustado que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- No se ha publicado información sobre sesgos; al ser un ajuste sobre un idioma concreto, puede presentar sesgos específicos del corpus utilizado.
- Riesgo de alucinación no evaluado; se recomienda validar las salidas en cualquier uso en producción.
- La model card no documenta idiomas soportados ni el alcance real del ajuste en igbo.
- La licencia no está disponible, lo que impide confirmar si se permite el uso comercial; además, el acceso está restringido y requiere aceptar condiciones en Hugging Face.
- El ajuste puede haber degradado capacidades generales del modelo base (razonamiento, código, matemáticas) debido al olvido catastrófico, que es precisamente el fenómeno estudiado.
- No se dispone de hiperparámetros, dataset ni evaluaciones que permitan reproducir el entrenamiento.
- El modelo tiene 0 descargas y 0 valoraciones; no existe evidencia comunitaria de su calidad.

## Enlaces

- Hugging Face: https://huggingface.co/ronke21/rlcl-Qwen2.5-7B-igbo-s124
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
