# nikitastheo/v6-mixed-25k-lower-shared-ewc5-srp-ell-sequential_interleaved

## Resumen

El modelo `nikitastheo/v6-mixed-25k-lower-shared-ewc5-srp-ell-sequential_interleaved` es un modelo de lenguaje causal de tipo GPT-2 publicado por el usuario nikitastheo en Hugging Face. Con 123.886.080 parámetros, se trata de un modelo de escala pequeña (aproximadamente 124 millones de parámetros) entrenado desde cero mediante un script propio de entrenamiento causal-LM basado en Hugging Face Accelerate, sin usar la clase `Trainer`. El identificador del modelo sugiere un experimento de entrenamiento continuo o multi-etapa, con referencias a técnicas como EWC (Elastic Weight Consolidation, ewc5), SRP (probablemente "shared" o alguna variante de regularización), y un esquema de datos "sequential_interleaved" con un cambio de idioma en la época 10.

El modelo emplea una arquitectura GPT-2 estándar (transformer causal decoder-only) con un tokenizador propio de 25.000 tokens (`nikitastheo/goldfish-25k-srp-lower-tokenizer`), lo que sugiere un vocabulario ajustado a un corpus específico, posiblemente con normalización a minúsculas ("lower" en el nombre). El entrenamiento se realizó durante 22.570 pasos con una tasa de aprendizaje de 1e-4, scheduler lineal, 2.257 pasos de warmup y un batch total de 32.

La relevancia de este modelo es limitada en el contexto actual: se trata de un experimento de investigación con muy pocas descargas (18) y sin métricas de rendimiento publicadas. No obstante, resulta interesante como ejemplo de entrenamiento multi-etapa con cambio de idioma y posibles técnicas de mitigación de olvido catastrófico (EWC), lo que puede ser útil para investigadores que estudien entrenamiento continuo en modelos pequeños.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer causal decoder-only) |
| Parametros totales | 123.886.080 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantización estándar de transformers) |
| Idiomas soportados | no disponible (el nombre sugiere entrenamiento multi-idioma con cambio en época 10) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura GPT-2 clásica, es decir, un transformer decoder-only con atención causal. La configuración base se define en `configurations/gpt_base_config.json`, aunque los detalles concretos de capas, dimensiones de hidden state y número de cabezas de atención no se especifican en la información disponible. Con 123,9 millones de parámetros, el tamaño es consistente con la configuración "base" de GPT-2 (124M), lo que sugiere 12 capas, 768 dimensiones de hidden state y 12 cabezas de atención, aunque este dato no se confirma explícitamente.

El entrenamiento se realizó con un script propio (`train_clm.py`) basado en Hugging Face Accelerate, sin usar `Trainer`. Los hiperparámetros incluyen 22.570 pasos máximos, learning rate de 1e-4, scheduler lineal, 2.257 pasos de warmup, batch size de 32 por dispositivo sin acumulación de gradientes. El nombre del modelo incluye referencias a "ewc5" (probablemente Elastic Weight Consolidation con un coeficiente de 5), "srp" y "sequential_interleaved", lo que apunta a un entrenamiento por etapas con datos intercalados y mecanismos de regularización para evitar el olvido catastrófico. También se menciona un "language switch epoch" en la época 10, lo que indica un cambio de idioma o de distribución de datos durante el entrenamiento. No se especifica el número total de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de texto causal: el modelo está diseñado para completar texto y generar secuencias coherentes a partir de un prompt.
- Entrenamiento multi-etapa con cambio de idioma: el "language switch epoch" en la época 10 sugiere capacidad de manejar más de un idioma, aunque no se especifican cuáles.
- Tokenizador propio de 25.000 tokens: optimizado para el corpus de entrenamiento, con normalización a minúsculas ("lower").
- No se ha documentado soporte de tool calling, function calling ni agentes multi-paso.
- No se ha documentado capacidad de razonamiento explícito, matemáticas avanzadas, código o visión.
- No se ha documentado modo "thinking" ni etiquetas think.
- Capacidades multilingües: no confirmadas, aunque el nombre del modelo sugiere un cambio de idioma durante el entrenamiento.

## Casos de uso

- Investigación en entrenamiento continuo: el modelo puede servir como caso de estudio para analizar el efecto de EWC y del cambio de idioma en la época 10 sobre el olvido catastrófico en modelos pequeños.
- Generación de texto experimental en dominios específicos: dado su tokenizador de 25k entrenado sobre un corpus concreto, puede usarse para generar texto en el mismo dominio de datos, aunque sin garantías de calidad.
- Prototipado rápido de pipelines de generación: al ser un modelo de 124M parámetros, es ligero y fácil de desplegar en entornos con recursos limitados para pruebas de concepto.
- Análisis de tokenizadores personalizados: útil para estudiar cómo un vocabulario de 25k con normalización a minúsculas afecta a la generación en comparación con tokenizadores estándar.
- Educación y docencia: adecuado para demostrar el funcionamiento de un transformer causal y el impacto de hiperparámetros como el warmup o el scheduler lineal.
- Experimentos de "sequential interleaved" training: el nombre del modelo sugiere que puede usarse para reproducir o comparar estrategias de intercalado de datos en entrenamiento multi-tarea.
- Base para fine-tuning en tareas de clasificación o generación específicas: al ser un modelo pequeño, es viable ajustarlo con recursos modestos, aunque su calidad base es desconocida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 124M parámetros, en fp32 requiere aproximadamente 500 MB; en fp16, unos 250 MB; en cuantización de 8 bits, unos 125 MB; en 4 bits, unos 65 MB (estimaciones teóricas, sin incluir overhead de activaciones).
- GPU recomendadas: cualquier GPU consumer moderna es suficiente, incluyendo RTX 3060, RTX 4060, RTX 4090, así como GPUs de datacenter como A100 o H100 (aunque sobredimensionadas para este tamaño).
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2 GB de VRAM, incluso en CPU.
- Opciones de despliegue: compatible con transformers (librería nativa), text-generation-inference (según tags), y previsiblemente con llama.cpp u Ollama si se convierte a GGUF (no confirmado). vLLM y TGI son viables por el tamaño.
- Latencia y throughput estimados: no disponibles. Dado el tamaño, se espera una latencia muy baja en GPU moderna (decenas de milisegundos por token) y throughput alto, pero no hay datos publicados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| nikitastheo/v6-mixed-25k-lower-shared-ewc5-srp-ell-sequential_interleaved | 123,9M | no disponible | no disponible | Hugging Face (18 descargas) |
| GPT-2 base (OpenAI) | 124M | 1.024 tokens | MIT | Hugging Face, ampliamente disponible |
| GPT-2 small (OpenAI) | 117M | 1.024 tokens | MIT | Hugging Face, ampliamente disponible |
| DistilGPT-2 (Hugging Face) | 82M | 1.024 tokens | Apache 2.0 | Hugging Face, ampliamente disponible |

La comparativa se limita a modelos de tamaño similar. No se dispone de datos de rendimiento del modelo evaluado para comparar con GPT-2 base o DistilGPT-2 en benchmarks estándar. La licencia del modelo evaluado no está disponible, lo que supone una desventaja frente a alternativas con licencias permisivas (MIT, Apache 2.0).

## Limitaciones y advertencias

- Licencia no disponible: no se puede garantizar el uso comercial ni la redistribución del modelo. Es imprescindible contactar con el autor antes de usarlo en producción.
- Sin benchmarks publicados: no hay evidencia de calidad en tareas estándar (MMLU, HumanEval, GSM8K, etc.), por lo que su rendimiento es desconocido.
- Riesgo de alucinación: como todo modelo de lenguaje causal, puede generar contenido falso o incoherente, especialmente al ser un modelo pequeño y de entrenamiento experimental.
- Idiomas no confirmados: aunque el nombre sugiere multi-idioma, no se especifican los idiomas soportados ni la calidad en cada uno.
- Contexto no disponible: se desconoce la longitud máxima de contexto, lo que limita su uso en tareas que requieran ventanas largas.
- Sesgos conocidos: no documentados, pero previsibles en función del corpus de entrenamiento (desconocido).
- Modelo de investigación con muy pocas descargas (18) y sin validación comunitaria: no recomendado para producción sin una evaluación exhaustiva previa.
- Tokenizador personalizado con normalización a minúsculas: puede perder información de capitalización y afectar a tareas que dependan de ella (nombres propios, siglas, código).
- Entrenamiento con cambio de idioma en época 10: posible olvido catastrófico del idioma inicial, aunque el uso de EWC sugiere que se intentó mitigar.

## Enlaces

- Hugging Face: https://huggingface.co/nikitastheo/v6-mixed-25k-lower-shared-ewc5-srp-ell-sequential_interleaved
- Tokenizador: https://huggingface.co/nikitastheo/goldfish-25k-srp-lower-tokenizer
- No se han encontrado papers, blogs, repositorios o demos adicionales en la información proporcionada.
