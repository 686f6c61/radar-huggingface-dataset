# RedHatAI/GLM-4.6-quantized.w8a8

## Resumen

GLM-4.6-quantized.w8a8 es una versión cuantizada a INT8 (pesos y activaciones, esquema W8A8) del modelo zai-org/GLM-4.6, publicada por RedHatAI. El modelo base es un transformer de tipo Mixture-of-Experts (arquitectura glm4_moe) con 356.785.898.816 parámetros totales, orientado a generación de texto, razonamiento y conversación. La cuantización reduce el peso del repositorio a 562,5 GB y permite servir el modelo con vLLM (versión 0.11.0 o superior) manteniendo una recuperación de precisión muy alta respecto al modelo de referencia en FP8.

El interés de esta ficha está en que permite desplegar un modelo de escala frontera en hardware con memoria limitada, sin renunciar apenas a calidad: según la model card, la recuperación media frente a GLM-4.6-FP8 se sitúa en torno al 98-101 % en MMLU Pro e IFEVAL, y entre el 93 % y el 102 % en pruebas de razonamiento como AIME25, Math-500 y GPQA Diamond. Es, por tanto, una opción práctica para equipos que ya trabajan con vLLM y quieren reducir coste de VRAM y latencia.

La model card declara soporte únicamente para inglés y chino, y excluye explícitamente el uso en otros idiomas. No se especifica la licencia del modelo en la información disponible, por lo que conviene consultar la del modelo base antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | glm4_moe (Mixture-of-Experts, transformer) |
| Parametros totales | 356.785.898.816 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la evaluación usa max_length de 90.000 tokens) |
| Tipos de cuantizacion | INT8 en pesos y activaciones (W8A8, compressed-tensors); solo operadores lineales de los bloques transformer |
| Idiomas soportados | en, zh |
| Licencia | no disponible |
| Formato de pesos | safetensors (compressed-tensors) |
| Tamano del repositorio | 562,5 GB |
| Version | 1.0 |
| Desarrollador de la cuantizacion | RedHatAI |
| Modelo base | zai-org/GLM-4.6 |

## Arquitectura y entrenamiento

El modelo base zai-org/GLM-4.6 emplea una arquitectura Mixture-of-Experts (identificador glm4_moe en la librería de transformers), con capas decodificadoras Glm4MoeDecoderLayer. RedHatAI no reentrena el modelo: aplica una cuantización post-entrenamiento con LLM Compressor sobre los pesos y activaciones de los operadores lineales de los bloques transformer, dejando fuera de la cuantización la cabeza de salida (lm_head) y las compuertas del MoE (mlp.gate). El esquema es GPTQModifier con scheme W8A8, calibrado con 512 muestras de UltraChat 200k (split train_sft) y longitud máxima de secuencia de 2.048 tokens, en pipeline secuencial sobre las capas decodificadoras.

No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición del dataset, ni sobre fases de RLHF o DPO. Tampoco se documentan innovaciones de decodificación o atención específicas en la información proporcionada. La contribución técnica de esta versión es la propia cuantización W8A8 con preservación de precisión, junto con la integración lista para vLLM 0.11.0 o superior.

## Capacidades

- Generación de texto y conversación multi-turno con plantilla de chat.
- Razonamiento matemático y de dominio científico (evaluado en AIME25, Math-500 y GPQA Diamond).
- Seguimiento de instrucciones complejas (evaluado en IFEVAL).
- Conocimiento general y tareas de tipo MMLU Pro.
- Capacidades multilingües limitadas a inglés y chino.
- Servicio compatible con la API OpenAI a través de vLLM.
- Soporte de tool calling y de agentes: no disponible en la información proporcionada.
- Modo thinking o etiquetas think: no disponible en la información proporcionada.
- Vision o audio: no disponible; la entrada y salida declaradas son únicamente texto.

## Casos de uso

- Asistente conversacional de atención al cliente en inglés o chino: el modelo puede gestionar diálogos multi-turno con una ventana de contexto amplia (la evaluación emplea hasta 90.000 tokens de longitud máxima), lo que permite incorporar historial extenso y documentación de soporte en el mismo prompt.
- Razonamiento matemático asistido: con resultados del 90,60 % en Math-500 y del 90,00 % en AIME25, es adecuado para herramientas de resolución de problemas paso a paso, verificación de cálculos y tutoría técnica.
- Generación y revisión de código en pipelines internos: aunque no se documenta tool calling, el modelo puede integrarse como generador de texto en flujos de revisión y documentación técnica servidos vía vLLM con API compatible con OpenAI.
- Evaluación automática de calidad de instrucciones: su rendimiento en IFEVAL (93,68 %) lo hace útil para clasificar, reescribir o validar instrucciones en sistemas de anotación y control de calidad.
- Preguntas y respuestas sobre documentación técnica extensa: la ventana de contexto grande permite introducir manuales o bases de conocimiento completas y formular preguntas sobre ellos en inglés o chino.
- Despliegue en clústeres con VRAM limitada: al estar cuantizado a INT8, permite servir un modelo de 356.000 millones de parámetros en 4 GPUs con tensor parallelism, reduciendo el coste frente a versiones en BF16.
- Backend de agentes internos con API OpenAI: cualquier orquestador que hable el protocolo de OpenAI puede apuntar al servidor vLLM y usar el modelo como motor de razonamiento.

## Benchmarks y rendimiento

Resultados publicados en la model card, comparando esta versión W8A8 con zai-org/GLM-4.6-FP8:

| Categoria | Metrica | GLM-4.6-FP8 | GLM-4.6-quantized.w8a8 | Recuperacion |
|---|---|---|---|---|
| Leaderboard | MMLU Pro | 50,65 % | 50,08 % | 98,87 % |
| Leaderboard | IFEVAL | 91,97 % | 93,68 % | 101,86 % |
| Razonamiento | AIME25 | 96,67 % | 90,00 % | 93,10 % |
| Razonamiento | Math-500 (0-shot) | 88,80 % | 90,60 % | 102,03 % |
| Razonamiento | GPQA Diamond (0-shot) | 81,82 % | 78,78 % | 96,28 % |

Las evaluaciones se realizaron con lm-evaluation-harness y lighteval, con 5 ejemplos few-shot en MMLU Pro, plantilla de chat aplicada y generación con temperatura 1.0 y top_p 0.95.

## Requisitos de hardware

- VRAM estimada: al tratarse de pesos INT8, el modelo ocupa aproximadamente 1 byte por parámetro, es decir, unos 357 GB solo para pesos; con overhead de activaciones, KV cache y paralelismo conviene reservar bastante más.
- Configuración mínima razonable: 4 GPUs con tensor parallelism, tal como muestra el ejemplo oficial de la model card (number_gpus = 4). Con GPUs de 80 GB (A100/H100) son necesarios al menos 5-6 dispositivos para acomodar pesos y caché con holgura; con H200 (141 GB) el número se reduce.
- No cabe en GPUs de consumo (RTX 4090, 24 GB) ni en configuraciones de una sola GPU de gama alta.
- Despliegue: vLLM 0.11.0 o superior, con soporte de compressed-tensors. El ejemplo oficial usa la API Python de vLLM y también se puede servir con la API compatible con OpenAI.
- llama.cpp, Ollama y TGI: no disponibles para este formato W8A8 según la información proporcionada.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RedHatAI/GLM-4.6-quantized.w8a8 | 356,8 B (MoE) | no disponible | INT8 W8A8 | no disponible | Hugging Face, vLLM >= 0.11.0 |
| zai-org/GLM-4.6-FP8 | mismo modelo base | no disponible | FP8 | no disponible | Hugging Face |
| zai-org/GLM-4.6 | mismo modelo base | no disponible | BF16 | no disponible | Hugging Face |

La comparación relevante es interna a la familia GLM-4.6: la versión W8A8 ofrece menor huella de memoria que FP8 y BF16 a cambio de una pérdida de precisión medida entre el 0 % y el 7 % según la tarea. No se dispone de datos de benchmarks frente a otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Idiomas: la model card restringe el uso a inglés y chino y excluye explícitamente otros idiomas, incluido el español.
- Licencia: no disponible en la información proporcionada; es imprescindible consultar la licencia del modelo base zai-org/GLM-4.6 antes de cualquier uso comercial.
- Precisión: la cuantización W8A8 introduce una degradación medible, especialmente en AIME25 (recuperación del 93,10 %) y GPQA Diamond (96,28 %). En tareas de razonamiento matemático de alta dificultad conviene validar los resultados.
- Sesgos: no se documentan en la model card; al ser una cuantización del modelo base, hereda los sesgos de este, pero no hay información específica disponible.
- Alucinación: no se han publicado tasas de alucinación para esta versión.
- Contexto: la longitud máxima de contexto no está declarada; la evaluación usa 90.000 tokens, pero no debe asumirse como límite oficial.
- Tool calling y agentes: no confirmados para esta versión; verificar contra el modelo base antes de diseñar flujos agénticos.
- Restricciones de uso: la model card prohíbe cualquier uso que infrinja leyes aplicables, incluidas las de cumplimiento comercial.
- Producción: requiere vLLM >= 0.11.0 y un clúster multi-GPU; no es apto para entornos de una sola GPU de consumo.

## Enlaces

- Hugging Face: https://huggingface.co/RedHatAI/GLM-4.6-quantized.w8a8
- Modelo base: https://huggingface.co/zai-org/GLM-4.6
- LLM Compressor: https://github.com/vllm-project/llm-compressor
- Ejemplo de cuantización MoE GLM4: https://github.com/vllm-project/llm-compressor/blob/main/examples/quantizing_moe/glm4_7_example.py
- Documentación de vLLM: https://docs.vllm.ai/en/latest/
- lm-evaluation-harness (fork Neural Magic): https://github.com/neuralmagic/lm-evaluation-harness
- lighteval (fork Neural Magic): https://github.com/neuralmagic/lighteval
