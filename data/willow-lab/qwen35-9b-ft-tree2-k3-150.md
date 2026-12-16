# willow-lab/qwen35-9b-ft-tree2-k3-150

## Resumen

willow-lab/qwen35-9b-ft-tree2-k3-150 es un ajuste fino (fine-tuning) del modelo base Qwen/Qwen3.5-9B, desarrollado por el usuario willow-lab y publicado en Hugging Face bajo licencia Apache 2.0. El modelo ha sido entrenado mediante CISPO (un algoritmo de optimización de política para modelos de lenguaje) durante 150 pasos sobre el conjunto de datos contest_math_hard_v2, con el objetivo de mejorar el razonamiento matemático de competición mediante un esquema de "árboles de 3 agentes": un agente raíz que descompone el problema y dos agentes informadores que resuelven y reportan, comunicándose mediante un protocolo de correo interno.

El checkpoint corresponde al paso 150 del experimento `up_cmh_cispo_q359b_tree2_s1_k3_16k_v5` (rama recursiva, commit 2be6d755). Según la model card, en comprobaciones dentro del entrenamiento sobre 90 problemas de AIME 24/25 y HMMT 25, el modelo alcanza un 74,4 % de acierto con un árbol de 3 agentes, frente al 61,1 % del paso 0. El repositorio contiene únicamente los pesos en bf16 safetensors (9.409.813.744 parámetros, 18,8 GB), y el tokenizador y la plantilla de chat deben tomarse del modelo base Qwen/Qwen3.5-9B.

Es relevante ahora porque documenta una técnica de entrenamiento multi-agente aplicada a razonamiento matemático de competición sobre un modelo de 9B parámetros, con resultados medibles en benchmarks difíciles (AIME, HMMT) y una licencia permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-9B; detalles internos no disponibles) |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la ficha; el entrenamiento usa 16k tokens de escritura propia por agente |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16 safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer de 9.409.813.744 parámetros. El ajuste fino se realizó con CISPO durante 150 pasos, con una actualización por paso, sobre el dataset contest_math_hard_v2. El esquema de entrenamiento es multi-agente en forma de árbol: un agente raíz descompone el problema, dos agentes "reports" resuelven y devuelven resultados mediante un protocolo de correo, y el agente raíz envía la respuesta final. Cada agente dispone de 16k tokens de escritura propia, y en cada paso se procesan 16 problemas por 8 equipos.

La innovación técnica destacable es precisamente este entrenamiento con árboles de agentes (tree of 3) y protocolo de comunicación interno, en lugar de un ajuste fino convencional de un solo paso. La model card reporta comprobaciones en ejecución sobre AIME 24/25 y HMMT 25 (90 problemas, un equipo por problema): con árbol de 3 se obtiene 74,4; con árbol de 7, 77,8; con árbol de 15, 77,8; frente a 61,1 / 58,9 / 61,1 en el paso 0. No se especifican en la información disponible detalles sobre el dataset de preentrenamiento original, el uso de RLHF/DPO adicional ni innovaciones de decodificación como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento matemático de competición (AIME, HMMT), con mejora medida respecto al paso 0 del entrenamiento.
- Razonamiento multi-paso mediante árboles de agentes (raíz + informadores) con protocolo de correo interno.
- Resolución de problemas matemáticos difíciles del conjunto contest_math_hard_v2.
- Capacidad de descomposición de problemas: el agente raíz divide el enunciado y delega en agentes secundarios.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; los idiomas soportados no se indican.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Resolución de problemas matemáticos de competición: el modelo está ajustado específicamente sobre contest_math_hard_v2 y evaluado en AIME y HMMT, por lo que es adecuado para generar soluciones paso a paso de problemas de nivel olimpiada, aprovechando el esquema de árbol de agentes para descomponer enunciados complejos.
- Sistemas multi-agente de razonamiento: al haberse entrenado con un protocolo de correo entre un agente raíz y dos informadores, puede integrarse en pipelines donde un orquestador delega subproblemas en agentes secundarios y consolida las respuestas.
- Generación de datos sintéticos matemáticos: puede utilizarse para producir soluciones razonadas y verificables sobre problemas difíciles, útiles para ampliar datasets de entrenamiento o para destilar razonamiento en modelos más pequeños.
- Evaluación comparativa de técnicas de RL: el checkpoint sirve como referencia reproducible (paso 150, commit 2be6d755) para comparar CISPO con árboles de agentes frente a ajustes finos convencionales en tareas de matemáticas.
- Asistencia en investigación matemática exploratoria: para explorar enfoques de resolución de problemas no triviales donde se requiere descomposición y verificación intermedia, aunque con supervisión humana por el riesgo de alucinación.
- Integración en entornos de evaluación automática: con 9,4B parámetros y pesos bf16 (18,8 GB), puede desplegarse en una GPU de 24 GB o superior para servir evaluaciones por lotes de problemas matemáticos.

## Benchmarks y rendimiento

La model card reporta comprobaciones en ejecución (in-run checks) en el paso 150 sobre AIME 24/25 y HMMT 25 (90 problemas, un equipo por problema):

| Configuracion | Paso 0 | Paso 150 |
|---|---|---|
| Arbol de 3 | 61,1 | 74,4 |
| Arbol de 7 | 58,9 | 77,8 |
| Arbol de 15 | 61,1 | 77,8 |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 18,8 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda al menos 24 GB de VRAM para contexto moderado.
- GPU recomendadas: A100 (40/80 GB), H100 (80 GB) para despliegue en producción; RTX 4090 (24 GB) para inferencia en bf16 con contexto limitado.
- Cabe en GPU consumer: sí, en RTX 4090 (24 GB) en bf16 con contexto reducido; en GPUs de 16 GB requeriría cuantización (no publicada en el repo, pero convertible a GGUF/AWQ/GPTQ por el usuario).
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama tras conversión a GGUF; el tokenizador y la plantilla de chat deben tomarse de Qwen/Qwen3.5-9B.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| willow-lab/qwen35-9b-ft-tree2-k3-150 | 9,41B | no disponible | 74,4 en AIME/HMMT (árbol de 3), 77,8 (árbol de 7/15) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | 9,41B | no disponible | no disponible | Apache 2.0 (según base) | Hugging Face |
| Alternativas de 9B para matemáticas | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para comparar con otros modelos de la misma categoría más allá del modelo base.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser un ajuste fino sobre matemáticas de competición, el modelo puede degradar su rendimiento en tareas generales de conversación o código.
- Riesgo de alucinación: presente, como en cualquier modelo de lenguaje; las soluciones matemáticas deben verificarse, especialmente fuera del dominio de entrenamiento.
- Limitaciones de contexto o idioma: los idiomas soportados no se indican; el entrenamiento usa 16k tokens de escritura propia por agente, lo que sugiere ventanas de contexto acotadas en el esquema multi-agente.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-9B debe cumplir su propia licencia (indicada como Apache 2.0 en los metadatos).
- Caveats para producción: el repositorio contiene solo pesos (bf16 safetensors); es necesario cargar tokenizador y plantilla de chat del modelo base. El pipeline no está definido en el Hub y no hay likes ni documentación adicional sobre estabilidad fuera del dominio matemático.
- El esquema de árbol de agentes requiere infraestructura de orquestación (protocolo de correo entre agentes) para reproducir los resultados reportados; la inferencia en un solo paso no equivale a los números de la model card.

## Enlaces

- Hugging Face: https://huggingface.co/willow-lab/qwen35-9b-ft-tree2-k3-150
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
