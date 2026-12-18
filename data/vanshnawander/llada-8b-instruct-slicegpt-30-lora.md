# vanshnawander/LLaDA-8B-Instruct-SliceGPT-30-LoRA

## Resumen

LLaDA-8B-Instruct-SliceGPT-30-LoRA es un adaptador LoRA entrenado sobre una versión podada al 30 % del modelo LLaDA-8B-Instruct mediante SliceGPT, un método de compresión estructural que elimina dimensiones enteras de las matrices de pesos. El adaptador se ha fusionado en la arquitectura SliceGPT guardada, de modo que el checkpoint resultante es un modelo de difusión de 8.000 millones de parámetros (antes de la poda) con aproximadamente un 30 % de sus parámetros eliminados, orientado a generación de texto mediante decodificación por difusión en lugar de autoregresiva.

El modelo pertenece a la familia LLaDA (Large Language Diffusion Model), una línea de modelos de lenguaje basados en difusión enmascarada que generan texto denoising bloques de tokens de forma iterativa. El autor, vanshnawander, publica este checkpoint como parte de una pipeline de evaluación de modelos de difusión podados, con benchmarks completos y trazabilidad de pesos mediante hashes de revisión.

Su relevancia radica en que combina dos técnicas poco habituales en modelos de lenguaje abiertos: la poda estructural SliceGPT (que reduce el coste computacional y de memoria sin cambiar la arquitectura a nivel de capa) y la decodificación por difusión (que permite generar bloques de tokens en paralelo en lugar de token a token). El repositorio ocupa 12,8 GB e incluye el adaptador fusionado, adaptadores intermedios y scripts de carga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión enmascarada (LLaDA) podado con SliceGPT al 30 % |
| Parametros totales | 8B nominales (LLaDA-8B-Instruct); tras poda SliceGPT 30 % se reduce aproximadamente un 30 % (valor exacto no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | BF16 (evaluado en BF16); otras cuantizaciones no disponibles |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (con custom_code) |

## Arquitectura y entrenamiento

El modelo base LLaDA-8B-Instruct es un transformer de difusión enmascarada: en lugar de predecir el siguiente token de forma autoregresiva, el modelo parte de una secuencia enmascarada y aplica un proceso de denoising iterativo para reconstruir el texto. En la evaluación publicada se indica que HumanEval y tinyGSM8k generan 512 tokens con 512 pasos de denoising, lo que corresponde a un único bloque de 512 tokens en LLaDA.

Sobre ese modelo se aplicó SliceGPT, una técnica de poda estructural que proyecta las representaciones en un subespacio de menor dimensión y elimina filas y columnas de las matrices de pesos, reduciendo el número de parámetros y el coste de inferencia. El adaptador LoRA se entrenó sobre los splits de entrenamiento en el orden WikiText-2, C4 y Alpaca, y el adaptador final se fusionó en la arquitectura SliceGPT guardada. Los adaptadores intermedios y finales se encuentran en el directorio `adapters/`, y los ajustes y revisiones fuente se registran en `finetune_manifest.json`. La verificación de recarga y forward pass se superó según la model card.

## Capacidades

- Generación de texto mediante difusión enmascarada (decodificación por denoising iterativo, no autoregresiva).
- Razonamiento y respuesta a preguntas de opción múltiple (evaluado en ARC, OpenBookQA, BoolQ, PIQA, Winogrande).
- Generación de código (evaluado en HumanEval con 512 tokens y 512 pasos de denoising).
- Razonamiento matemático (evaluado en GSM8K y tinyGSM8k con 5-shot integrado).
- Modelado de lenguaje y perplejidad (evaluado en C4 y WikiText-2).
- Capacidad de instrucciones heredada de LLaDA-8B-Instruct (el adaptador se entrenó sobre Alpaca).
- Soporte de tool calling, agentes, visión, audio o modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Evaluación de técnicas de compresión de modelos: este checkpoint sirve como referencia reproducible para medir el impacto de SliceGPT al 30 % sobre un modelo de difusión, comparando perplejidad en C4 (27,12) y WikiText-2 (13,54) frente al modelo sin podar.
- Investigación en modelos de difusión para lenguaje: permite estudiar el comportamiento de la decodificación por denoising en bloques de 512 tokens con 512 pasos, y comparar con modelos autoregresivos de tamaño similar.
- Generación de código en entornos de investigación: el modelo puede generar funciones y completar código (evaluado en HumanEval), aunque su uso en producción requeriría validar la calidad tras la poda.
- Razonamiento matemático de pocos pasos: con el ajuste 5-shot integrado en GSM8K/tinyGSM8k, puede emplearse en pipelines de evaluación de razonamiento aritmético.
- Clasificación y respuesta a preguntas de opción múltiple: los resultados en ARC, OpenBookQA, BoolQ, PIQA y Winogrande permiten usarlo como baseline en tareas de comprensión y sentido común.
- Fine-tuning adicional sobre dominios específicos: al incluir adaptadores intermedios y un manifiesto de entrenamiento, el repositorio facilita reproducir o continuar el ajuste sobre nuevos datasets siguiendo el orden WikiText-2 → C4 → Alpaca.
- Despliegue en entornos con memoria limitada: la poda SliceGPT al 30 % reduce el footprint respecto al LLaDA-8B-Instruct original, lo que puede interesar en escenarios donde la VRAM es un cuello de botella.

## Benchmarks y rendimiento

Resultados publicados en la model card (BF16, seed 42, MC=128, batch size 32, zero-shot salvo GSM8K/tinyGSM8k con 5-shot integrado; HumanEval y tinyGSM8k con 512 tokens y 512 pasos de denoising):

| Benchmark | Metrica | Valor |
|---|---|---|
| ppl:c4 | perplexity | 27,122747 |
| ppl:wikitext2 | perplexity | 13,535042 |
| task:arc_challenge | acc | 0,412969 |
| task:arc_challenge | acc_norm | 0,437713 |
| task:arc_easy | acc | 0,662037 |
| task:arc_easy | acc_norm | 0,624158 |
| task:boolq | acc | 0,687768 |
| task:openbookqa | acc | 0,270000 |
| task:openbookqa | acc_norm | 0,406000 |
| task:piqa | acc | 0,707835 |
| task:piqa | acc_norm | 0,699674 |
| task:winogrande | acc | 0,631413 |

Los benchmarks ausentes están pendientes, no son cero. No se han publicado en la información disponible resultados de HumanEval, GSM8K ni tinyGSM8k, aunque la model card indica que se generan con 512 tokens y 512 pasos de denoising.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: el modelo base LLaDA-8B-Instruct requiere aproximadamente 16 GB en BF16; tras la poda SliceGPT al 30 % el requisito debería reducirse de forma proporcional (valor exacto no disponible).
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, cabría esperar viabilidad en GPUs de 24 GB o superiores en BF16, y en GPUs consumer de 16 GB con cuantización, pero no hay datos confirmados.
- Cabe en GPU consumer: no confirmado en la información disponible.
- Opciones de despliegue: carga mediante `load_checkpoint.py` incluido en el repositorio o mediante el runner portable `structured-diffusion-eval`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La generación por difusión con 512 pasos de denoising para 512 tokens implica un coste computacional elevado por secuencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LLaDA-8B-Instruct-SliceGPT-30-LoRA (este) | 8B nominales, ~30 % podado | No disponible | Ver tabla de benchmarks | No disponible | Hugging Face (12 descargas) |
| LLaDA-8B-Instruct (base sin podar) | 8B | No disponible | No disponible en esta ficha | No disponible | Hugging Face |
| LLaDA-8B-Instruct-SliceGPT-30 (base del adaptador) | 8B nominales, ~30 % podado | No disponible | No disponible en esta ficha | No disponible | Hugging Face |

No se dispone de datos suficientes en la información proporcionada para comparar con alternativas de difusión para lenguaje (como modelos de la familia Diffusion-LM) ni con modelos autoregresivos de 8B, ya que no se incluyen sus métricas.

## Limitaciones y advertencias

- La poda SliceGPT al 30 % introduce pérdida de calidad respecto al LLaDA-8B-Instruct original; los benchmarks publicados reflejan el rendimiento del checkpoint podado, no del modelo completo.
- La licencia no está especificada en la información disponible, por lo que no se puede confirmar el uso comercial.
- Los idiomas soportados no están documentados; el entrenamiento del adaptador se realizó sobre WikiText-2, C4 y Alpaca, predominantemente en inglés.
- La generación por difusión con 512 pasos de denoising para 512 tokens tiene un coste computacional y una latencia superiores a la decodificación autoregresiva token a token, lo que limita su uso en producción de baja latencia.
- Riesgo de alucinación: no evaluado en la información disponible; los modelos de difusión para lenguaje pueden presentar comportamientos de generación distintos a los autoregresivos.
- El repositorio requiere `custom_code` y scripts específicos (`load_checkpoint.py`), lo que añade fricción de integración frente a checkpoints estándar.
- Los benchmarks de HumanEval, GSM8K y tinyGSM8k están pendientes según la model card; no deben interpretarse como cero.
- El número de descargas (12) y likes (0) indica un uso muy limitado y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/vanshnawander/LLaDA-8B-Instruct-SliceGPT-30-LoRA
- Modelo base del adaptador: https://huggingface.co/vanshnawander/LLaDA-8B-Instruct-SliceGPT-30
- Repositorio de evaluación estructurada de difusión: no disponible como enlace directo en la información proporcionada (se menciona el runner `structured-diffusion-eval`).
- Paper de LLaDA: no disponible en la información proporcionada.
- Paper de SliceGPT: no disponible en la información proporcionada.
