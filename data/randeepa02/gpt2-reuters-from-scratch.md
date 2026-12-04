# randeepa02/gpt2-reuters-from-scratch

## Resumen

gpt2-reuters-from-scratch es un modelo de lenguaje causal de estilo GPT-2 entrenado desde inicialización aleatoria por el usuario randeepa02 sobre el conjunto de datos de artículos de Reuters (título y cuerpo concatenados). No se trata de un ajuste fino de un GPT-2 preentrenado, sino de un entrenamiento completo desde cero con el objetivo de predicción del siguiente token, lo que lo convierte en un ejercicio de investigación más que en un modelo de producción.

Con 30.713.856 parámetros, 6 capas, 6 cabezas de atención y una dimensión de modelo de 384, el modelo es muy compacto. Su longitud de contexto es de solo 256 tokens, lo que limita severamente las tareas que puede abordar. El tokenizador utilizado es `ingeniumacademy/gpt2-reuters-tokenizer`, específico para este proyecto.

El modelo alcanza una perplejidad de validación de 64,98 y de test de 53,22 tras 5 épocas de entrenamiento, con un tiempo total de entrenamiento de 587,5 segundos. Es relevante como ejemplo de entrenamiento desde cero de un LM pequeño sobre un dominio concreto (noticias financieras), pero sus capacidades prácticas son muy limitadas en comparación con modelos contemporáneos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (estilo GPT-2) |
| Parametros totales | 30.713.856 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización posible vía herramientas externas) |
| Idiomas soportados | no disponible (entrenado sobre Reuters, presumiblemente inglés) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura transformer decoder-only clásica de GPT-2, con 6 capas, 6 cabezas de atención y una dimensión de modelo de 384. Se entrenó desde inicialización aleatoria (no es un ajuste fino) sobre el dataset `ingeniumacademy/reuters_articles`, concatenando título y cuerpo de cada artículo. El objetivo de entrenamiento es la predicción del siguiente token.

Los hiperparámetros de entrenamiento incluyen 5 épocas, batch size de 32, learning rate de 0.0005 con scheduler cosine y un 5% de warmup. El tiempo total de entrenamiento fue de 587,5 segundos. No se menciona el uso de RLHF, DPO ni ninguna técnica de alineación. No se especifica el número total de tokens de entrenamiento ni la composición detallada del dataset más allá de que proviene de Reuters. El tokenizador es específico del proyecto (`ingeniumacademy/gpt2-reuters-tokenizer`), lo que implica que no es compatible directamente con tokenizadores GPT-2 estándar.

## Capacidades

- Generación de texto causal autoregresiva limitada a 256 tokens de contexto.
- Especialización en texto periodístico financiero (Reuters), incluyendo titulares y cuerpos de noticias.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües no documentadas; probablemente limitado al inglés por la fuente del corpus.
- No dispone de modo thinking, visión, audio ni capacidades multimodales.
- No se documenta capacidad de razonamiento explícito, matemáticas o código.

## Casos de uso

- Generación de titulares sintéticos de noticias financieras: el modelo puede producir titulares plausibles dado un contexto breve, útil para aumento de datos en dominios periodísticos.
- Completado de texto en artículos de Reuters: dado un fragmento inicial, el modelo continúa con texto de estilo periodístico, adecuado para experimentos de generación controlada.
- Investigación sobre entrenamiento desde cero: sirve como referencia reproducible para estudiar dinámicas de entrenamiento de LMs pequeños sobre dominios específicos.
- Prototipado rápido de pipelines de generación de texto: su tamaño reducido permite iterar rápidamente en entornos con recursos limitados.
- Aumento de datos para clasificadores de noticias: generar variantes de textos Reuters para entrenar modelos de clasificación o extracción de información.
- Docencia y experimentación educativa: ejemplo compacto para enseñar arquitecturas transformer y flujos de entrenamiento con Hugging Face Transformers.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Validation loss | 4.1740 |
| Validation perplexity | 64.98 |
| Test loss | 3.9745 |
| Test perplexity | 53.22 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 123 MB solo para pesos (30,7M parámetros × 4 bytes), más overhead de activaciones y caché KV para contexto de 256 tokens; en la práctica cabe en cualquier GPU consumer con al menos 1 GB de VRAM.
- GPU recomendadas: cualquier GPU moderna, incluidas GTX 1050, RTX 2060, RTX 3060, RTX 4090; también funciona en CPU.
- Cabe holgadamente en GPU consumer e incluso en Raspberry Pi o entornos embebidos con suficiente RAM.
- Opciones de despliegue: transformers (nativo), text-generation-inference (según tags), llama.cpp (requiere conversión a GGUF), Ollama (requiere conversión), vLLM (compatible con arquitecturas GPT-2).
- Latencia y throughput: no disponibles; por el tamaño, se espera latencia de milisegundos en GPU y decenas de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| gpt2-reuters-from-scratch | 30,7M | 256 | no disponible | Hugging Face |
| GPT-2 small (OpenAI) | 124M | 1024 | MIT | Hugging Face, ampliamente disponible |
| distilgpt2 | 82M | 1024 | Apache 2.0 | Hugging Face |
| GPT-2 medium | 355M | 1024 | MIT | Hugging Face |

El modelo es considerablemente más pequeño que GPT-2 small y distilgpt2, con un contexto mucho más reducido (256 frente a 1024). Su especialización en Reuters no compensa la falta de datos de benchmarks comparables ni la ausencia de licencia clara. No se dispone de datos de rendimiento comparativo en tareas estándar.

## Limitaciones y advertencias

- Contexto muy limitado (256 tokens), insuficiente para la mayoría de aplicaciones conversacionales o de documentos largos.
- Entrenado exclusivamente sobre Reuters, lo que introduce sesgos de dominio y estilo periodístico financiero; puede generar texto estereotipado o repetitivo fuera de ese ámbito.
- Riesgo elevado de alucinación y de generar contenido factualmente incorrecto, especialmente en dominios no vistos.
- Licencia no especificada: no se puede asumir uso comercial sin consultar al autor.
- Idiomas soportados no documentados; probablemente solo inglés.
- Sin técnicas de alineación (RLHF/DPO), por lo que puede producir contenido tóxico o sesgado presente en el corpus.
- Perplejidad de test de 53,22 indica un modelado limitado incluso en el dominio de entrenamiento.
- No apto para producción en tareas que requieran razonamiento, código, matemáticas o tool calling.
- El tokenizador específico del proyecto puede causar incompatibilidades con pipelines estándar.

## Enlaces

- Hugging Face: https://huggingface.co/randeepa02/gpt2-reuters-from-scratch
- Dataset: https://huggingface.co/datasets/ingeniumacademy/reuters_articles
- Tokenizador: https://huggingface.co/ingeniumacademy/gpt2-reuters-tokenizer
