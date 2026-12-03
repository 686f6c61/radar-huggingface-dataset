# wesjos/Llama-3.2-3B-Thinking-SFT

## Resumen

Llama-3.2-3B-Thinking-SFT es un ajuste fino supervisado (SFT) de pleno parámetro sobre el checkpoint base meta-llama/Llama-3.2-3B, publicado por el usuario wesjos en Hugging Face. El modelo conserva la arquitectura original de Llama 3.2 (transformer denso, 3.212.749.824 parámetros, embeddings atados) pero incorpora un comportamiento de razonamiento explícito al estilo de los modelos "thinking": abre cada turno del asistente con un bloque de razonamiento delimitado por etiquetas think y después emite la respuesta final. Es relevante porque demuestra que es posible dotar de un modo de razonamiento estructurado a un modelo de 3B mediante un único entrenamiento SFT en una sola GPU de 24 GB, sin cambiar el vocabulario ni el tamaño de los embeddings.

El autor ha reutilizado dos tokens especiales reservados del tokenizador de Llama 3.2 (los antiguos reserved_special_token_0 y reserved_special_token_1, con ids 128002 y 128003) renombrándolos como etiquetas think, de modo que el modelo es un reemplazo directo del base siempre que se usen los ficheros de tokenizador y la plantilla de chat de este repositorio. Está entrenado sobre el dataset saidutta69/qwen-glm-kimi-distillation-clean, una destilación de trazas de razonamiento de modelos mayores, y declara soporte para inglés y chino.

El modelo se distribuye bajo licencia llama3.2, en un único safetensors de 6,4 GB en BF16, y cuenta con cuantizaciones GGUF publicadas en un repositorio complementario. Su contexto efectivo de inferencia viene determinado por la arquitectura base (Llama 3.2 soporta hasta 128K tokens, aunque los ejemplos de la model card usan max_model_len de 8192).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.2), embeddings atados (tie_word_embeddings: true) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No especificada en la model card; los ejemplos de vLLM usan max_model_len=8192. El base Llama 3.2 soporta hasta 128K |
| Tipos de cuantizacion | BF16 (pesos publicados); GGUF Q4_K_M, Q5_K_M y Q8_0 en el repo complementario |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors (BF16, un unico fichero de 6,4 GB); GGUF en repo aparte |

## Arquitectura y entrenamiento

El modelo parte del checkpoint base meta-llama/Llama-3.2-3B y aplica un ajuste fino supervisado de pleno parámetro (full-finetune, no LoRA) sobre aproximadamente 3,21B parámetros en BF16, incluyendo la matriz de embeddings atada dentro de la actualización. El entrenamiento se realizó en una única GPU de 24 GB, lo que da una idea del presupuesto de cómputo: es un SFT ligero, no un preentrenamiento ni un RLHF a gran escala. La herramienta citada en las etiquetas es Unsloth.

La innovación técnica principal es la reutilización in situ de dos tokens especiales reservados del tokenizador de Llama 3.2 (ids 128002 y 128003) como etiquetas think, sin redimensionar el vocabulario (se mantiene en 128.256). Esto permite que cualquier runtime compatible con Llama 3.2 ejecute el modelo sin cambios de arquitectura, siempre que cargue el tokenizador y la plantilla de chat de este repositorio; con los ficheros originales de Llama 3.2 el modelo emitiría las etiquetas como texto literal. La plantilla de chat no prellena la etiqueta de apertura: el modelo emite por sí mismo el token de apertura, y en preguntas fáciles puede producir un par vacío de etiquetas think y responder directamente (comportamiento dentro de la distribución, según el autor). También admite el campo reasoning_content estilo OpenAI para reproducir trazas del profesor en conversaciones multiturno. Los datos de entrenamiento provienen del dataset de destilación saidutta69/qwen-glm-kimi-distillation-clean; no se indica el número de tokens ni la composición detallada.

## Capacidades

- Generación de texto conversacional multiturno con plantilla de chat tipo Llama 3.2.
- Razonamiento explícito en modo thinking: bloque de razonamiento delimitado por etiquetas think antes de la respuesta final.
- Razonamiento aritmético y de sentido común de nivel básico (el ejemplo de la model card resuelve 89x12 con un bloque de razonamiento).
- Modo sin razonamiento: se puede desactivar suprimiendo los logits de los tokens think (por ejemplo, con logit_bias negativo sobre 128002 y 128003).
- Soporte multilingüe limitado a inglés y chino según la model card.
- Compatibilidad con vLLM, SGLang, llama.cpp y transformers; en llama.cpp el razonamiento se separa automáticamente en reasoning_content con --reasoning-format deepseek.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio.

## Casos de uso

- Asistente conversacional con trazas de razonamiento auditables: el bloque think permite revisar el proceso de razonamiento antes de la respuesta final, útil en entornos educativos o de depuración de cadenas de pensamiento.
- Despliegue en hardware de consumo: con 3,2B parámetros en BF16 (6,4 GB) o en GGUF Q4_K_M cabe en GPUs de 8-12 GB, lo que permite servir el modelo en estaciones de trabajo modestas o portátiles con GPU.
- Prototipado de pipelines de razonamiento en investigación: sirve como banco de pruebas barato para estudiar cómo un SFT de destilación induce cadenas de pensamiento en modelos pequeños.
- Sustitución directa de Llama 3.2 en aplicaciones existentes: al mantener arquitectura, config.json y vocabulario, se puede intercambiar el checkpoint sin reescribir el código de inferencia, solo actualizando tokenizador y plantilla.
- Generación de explicaciones paso a paso en inglés y chino: adecuado para aplicaciones de tutoría o generación de contenido divulgativo en esos dos idiomas.
- Evaluación de técnicas de desactivación de razonamiento: permite comparar latencia y calidad con y sin bloque think mediante supresión de logits, útil para optimizar coste en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que en GSM8K el bloque de razonamiento mediano ocupa unos 390 caracteres, pero no aporta cifras de precisión ni comparaciones numéricas.

## Requisitos de hardware

- VRAM estimada: BF16 requiere unos 6,4 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, 8-10 GB para contextos moderados.
- Cuantizaciones GGUF: Q4_K_M en torno a 2 GB, Q5_K_M en torno a 2,5 GB, Q8_0 en torno a 3,5 GB (estimaciones a partir del tamaño de pesos, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con 8 GB o más para BF16 (RTX 3060 Ti, RTX 4060 Ti, RTX 4070); A100/H100 sobredimensionadas para este tamaño, útiles solo para servir muchas peticiones concurrentes.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 y similares.
- Opciones de despliegue: transformers, vLLM (max_model_len de ejemplo 8192), SGLang, llama.cpp/llama-server con GGUF y --jinja, TGI (etiqueta text-generation-inference presente).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Razonamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-Thinking-SFT (este) | 3,21B | No especificado (ejemplos a 8192) | Bloque think explicito por SFT | llama3.2 | Hugging Face, GGUF complementario |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | Hasta 128K | Sin modo thinking nativo | llama3.2 | Hugging Face oficial |
| Qwen2.5-3B-Instruct | ~3,1B | 32K (128K en variantes) | Sin modo thinking nativo | Apache 2.0 (variantes) | Hugging Face |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | 64K | Bloque think nativo por destilacion | MIT | Hugging Face |

No se dispone de datos de benchmarks comparativos para este modelo concreto; la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Modelo de 3B: capacidad de razonamiento y conocimiento factual limitados en comparación con modelos de mayor tamaño; riesgo elevado de alucinación en dominios especializados.
- El modo thinking consume tokens adicionales; si no se presupuesta max_new_tokens para el bloque de razonamiento, la respuesta final puede truncarse.
- Dependencia estricta del tokenizador y la plantilla de este repositorio: con los ficheros originales de Llama 3.2 el modelo emite etiquetas think como texto literal.
- Idiomas declarados solo inglés y chino; el rendimiento en castellano no está documentado y probablemente sea deficiente.
- No se documenta soporte de tool calling, agentes ni visión, lo que limita su uso en pipelines agénticos.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución según los términos de Meta; revisar antes de desplegar en producción.
- Entrenado sobre un dataset de destilación de terceros (saidutta69/qwen-glm-kimi-distillation-clean) sin documentación pública detallada sobre composición, filtrado o sesgos.
- El autor advierte de que el par vacío de etiquetas think en preguntas fáciles es comportamiento esperado; los sistemas que parseen estrictamente el bloque de razonamiento deben tolerarlo.
- Sin datos de benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wesjos/Llama-3.2-3B-Thinking-SFT
- Cuantizaciones GGUF: https://huggingface.co/wesjos/Llama-3.2-3B-Thinking-SFT-GGUF
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B
- Dataset de entrenamiento: https://huggingface.co/datasets/saidutta69/qwen-glm-kimi-distillation-clean
- Demo de chat (imagen en el repo): https://huggingface.co/wesjos/Llama-3.2-3B-Thinking-SFT/resolve/main/assets/chat_demo.jpg
