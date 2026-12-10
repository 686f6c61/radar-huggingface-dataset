# sanggusti/gsm8k-jv-s01c_language_medium-llama32-3b-sft-r7

## Resumen

El modelo `sanggusti/gsm8k-jv-s01c_language_medium-llama32-3b-sft-r7` es un ajuste fino supervisado (SFT) mediante la librería TRL sobre una base Llama 3.2 de 3B parámetros. Lo publica el usuario sanggusti en Hugging Face y su nombre sugiere que se ha entrenado sobre el conjunto de datos GSM8K, probablemente en una variante lingüística identificada como "jv" (javanés) y con una configuración de idioma "medium". El problema que aborda es el razonamiento aritmético de varios pasos en un idioma distinto del inglés, un área donde los modelos pequeños suelen degradarse con rapidez.

La relevancia de esta ficha es limitada pero ilustrativa: se trata de un experimento de ajuste fino de bajo coste sobre un modelo de 3B, con cero descargas y cero likes en el momento de la consulta, y una model card generada automáticamente que no documenta nada. Sirve como ejemplo de los "micro-checkpoints" que proliferan en el Hub y que exigen una evaluación independiente antes de cualquier uso.

Arquitectónicamente hereda todo del Llama 3.2 3B original (transformer denso, atención con RoPE, tokenizador BPE de 128k entradas), pero los detalles de entrenamiento, licencia e idiomas no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Llama 3.2), inferida del nombre del modelo |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (la base Llama 3.2 3B soporta 128k, pero no se confirma en este checkpoint) |
| Tipos de cuantizacion | no disponible en el repo; al ser safetensors en fp16/bf16 se puede cuantizar a GGUF/AWQ/GPTQ con herramientas externas |
| Idiomas soportados | no disponible (el nombre sugiere javanés, sin confirmación) |
| Licencia | no disponible |
| Formato de pesos | safetensors (repo de 6,4 GB) |

## Arquitectura y entrenamiento

El checkpoint es un fine-tuning supervisado (SFT) realizado con TRL, según las etiquetas del Hub (`trl`, `sft`). La base es un Llama 3.2 de 3B parámetros, un transformer denso con atención agrupada (GQA), normalización RMSNorm, activaciones SwiGLU y embeddings rotatorios. El número exacto de parámetros (3.212.749.824) coincide con la variante 3B de Llama 3.2, lo que confirma que no se ha modificado la topología, solo los pesos.

No hay información sobre el número de tokens de entrenamiento, la composición del dataset (más allá de la referencia a GSM8K en el nombre), hiperparámetros, precisión mixta, ni si hubo etapas de DPO o RLHF posteriores. Tampoco se documenta ninguna innovación técnica adicional. El sufijo `s01c_language_medium` y `r7` sugiere una rejilla de experimentos (semilla, variante de idioma, ronda), pero es especulación a partir del nombre.

## Capacidades

- Generación de texto conversacional en formato chat (etiqueta `conversational`).
- Razonamiento aritmético de varios pasos, presumiblemente entrenado sobre GSM8K.
- Razonamiento matemático elemental en el idioma de entrenamiento (probablemente javanés, sin confirmar).
- No hay evidencia de soporte de tool calling ni function calling.
- No hay evidencia de capacidades de agente ni multi-step reasoning más allá de cadenas de razonamiento aritmético.
- No hay evidencia de visión, audio ni modo "thinking" explícito.
- Capacidades multilingües: no disponibles; el modelo base Llama 3.2 soporta ocho idiomas oficiales, pero el fine-tuning puede haber erosionado parte de esa cobertura.

## Casos de uso

- Evaluación académica de fine-tuning en lenguas de bajos recursos: usar el checkpoint como punto de partida para reproducir experimentos de SFT sobre GSM8K en javanés y comparar con la base Llama 3.2 3B.
- Prototipado de tutores de matemáticas en javanés: el modelo puede generar cadenas de razonamiento paso a paso para problemas aritméticos escolares, aunque requiere validación humana por el riesgo de alucinación.
- Generación de datos sintéticos de razonamiento matemático: emplear el modelo para producir pares pregunta-respuesta que luego se filtren y se usen en el entrenamiento de modelos mayores.
- Investigación sobre degradación multilingüe: comparar su rendimiento en javanés frente a inglés para medir cuánto del conocimiento matemático original se conserva tras el SFT.
- Despliegue en entornos con recursos limitados: al ser un modelo de 3B, cabe en una GPU de consumo de 8-12 GB en cuantización de 4 bits, lo que permite experimentar en portátiles o estaciones de trabajo modestas.
- Base para ajustes posteriores con DPO o RLHF: el checkpoint sirve como inicialización para pipelines de alineamiento en dominios educativos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de GSM8K, MMLU ni ninguna otra evaluación, y el repositorio no aporta informes de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 6,5-7 GB solo para pesos, más KV cache; con contexto de 8k y batch 1, en torno a 8-9 GB.
- VRAM estimada en cuantización de 4 bits (GGUF Q4_K_M): aproximadamente 2,2-2,5 GB de pesos, más overhead; cabe en GPUs de 6-8 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A10, L4, A100 y H100 para despliegues de mayor throughput.
- Cabe en GPU de consumo: sí, en RTX 3060/4060/4070/4080/4090 con cuantización, y en fp16 en GPUs de 12 GB o más.
- Opciones de despliegue: transformers (nativo), vLLM, TGI, llama.cpp/Ollama tras convertir a GGUF, y endpoints compatibles de Hugging Face (la etiqueta `endpoints_compatible` está presente).
- Latencia y throughput: no disponibles; no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sanggusti/gsm8k-jv-s01c_language_medium-llama32-3b-sft-r7 | 3,21B | no disponible | no disponible | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | 128k | Llama 3.2 Community License | Hugging Face, ampliamente usado |
| Qwen/Qwen2.5-3B-Instruct | 3,09B | 32k | Apache 2.0 | Hugging Face, muy usado |
| google/gemma-2-2b-it | 2,61B | 8k | Gemma Terms of Use | Hugging Face, ampliamente usado |

La comparación con los modelos base es la única posible: no hay datos de rendimiento del checkpoint ajustado, por lo que no se puede afirmar que supere o iguale a sus alternativas en GSM8K ni en ninguna otra tarea.

## Limitaciones y advertencias

- La model card está generada automáticamente y no documenta sesgos, riesgos ni recomendaciones de uso.
- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; además, al derivar de Llama 3.2, arrastra las restricciones de la Llama 3.2 Community License.
- Riesgo elevado de alucinación en matemáticas: los modelos de 3B ajustados con SFT sobre GSM8K suelen sobreajustar el formato de razonamiento y fallar en problemas fuera de distribución.
- Idiomas no confirmados: el sufijo "jv" sugiere javanés, pero no hay evidencia de la cobertura real; el rendimiento en castellano es incierto.
- Contexto no documentado: no se puede asumir que herede los 128k de la base sin verificación empírica.
- Cero descargas y cero likes: no hay señal de validación por parte de la comunidad.
- Fecha de creación anómala (2026-12-10): el timestamp del Hub es posterior a la fecha actual, lo que sugiere un error de metadatos o una fecha programada; conviene tratar el checkpoint con cautela.
- No hay información sobre el dataset exacto, la tokenización del javanés ni el preprocesamiento, lo que impide reproducir el entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-llama32-3b-sft-r7
- TRL (librería de entrenamiento): https://github.com/huggingface/trl
- Paper de Llama 3.2 (familia base): https://ai.meta.com/blog/llama-3-2-connect-2024-vision-edge-mobile-devices/
- Dataset GSM8K (referencia del nombre): https://huggingface.co/datasets/openai/gsm8k
- Calculadora de impacto ambiental citada en la model card: https://mlco2.github.io/impact
- Paper de Lacoste et al. (2019) citado en la model card: https://arxiv.org/abs/1910.09700
