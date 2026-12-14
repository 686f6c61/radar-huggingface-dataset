# nkthebass/tinybrainbot-10m-v2-base

## Resumen

TinyBrainBot-10M-v2-Base es un modelo de lenguaje base de tipo causal entrenado desde cero por el desarrollador independiente nkthebass. Con 9,9 millones de parámetros, se posiciona en la categoría de modelos extremadamente pequeños (SLM), un nicho que prioriza la eficiencia computacional y la investigación sobre el entrenamiento de arquitecturas transformer a escala reducida. La arquitectura es un Llama estándar (`LlamaForCausalLM`) sin código personalizado, entrenado sobre 10,2 mil millones de tokens procedentes de una mezcla diversa de corpus web, Q&A, matemáticas y cuentos.

El modelo se presenta como sucesor de TinyBrainBot-10M-Base y sigue la línea de TinyBrainBot-3M-v2-Base, con un enfoque en texto web, preguntas y respuestas, hechos y sentido común, dejando la aritmética como una parte menor de la mezcla. La versión actual (pesos reemplazados el 11 de diciembre de 2026) incorpora un ajuste breve de Q&A de 300 pasos y 39 millones de tokens que mejora ligeramente tareas como ARC-Easy, a costa de un leve descenso en aritmética.

Su relevancia actual radica en ser un banco de pruebas accesible para estudiar el comportamiento de modelos transformer a muy pequeña escala, con métricas publicadas en benchmarks estándar y comparaciones con otros modelos de menos de 10M de parámetros en el Open SLM Leaderboard. No está pensado para uso en producción real, sino como objeto de investigación y experimentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (`LlamaForCausalLM`), transformer decoder-only estándar |
| Parametros totales | 9.902.336 (8,85M no-embedding + 1,05M embedding atado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF F16 y Q8_0 disponibles; safetensors en precisión nativa |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF (F16 y Q8_0) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only estándar de la familia Llama, sin modificaciones arquitectónicas ni código personalizado. Con 9,9M de parámetros totales, de los cuales 8,85M corresponden a capas no-embedding y 1,05M a un embedding atado (tied embedding), se trata de una implementación minimalista pensada para entrenamiento desde cero. El entrenamiento se realizó sobre 10,20 mil millones de tokens (10,16B en la carga del 29 de noviembre de 2026) procedentes de una mezcla de datasets que incluye DCLM-Ultra, DCLM-Ultra-1.1, smollm-corpus, gooaq, youtube_filtered, fineweb-edu, cosmopedia, TinyStories, Wikipedia, orca-math-word-problems-200k y UltraData-Math.

La composición del dataset prioriza texto web, Q&A, hechos y sentido común, con la aritmética como componente menor. La versión actual incorpora un ajuste de Q&A de 300 pasos sobre 39M de tokens que introduce respuestas con el trabajo mostrado en un bloque de etiquetas think, preguntas cortas de ciencia, hechos y respuestas explicadas. No se menciona el uso de RLHF ni DPO. El modelo emplea una plantilla de chat incluida en el tokenizer y un token especial `<|end|>` que actúa como marcador de fin de turno; el autor recomienda pasarlo como `eos_token_id` para evitar que el modelo continúe con preguntas no relacionadas tras una continuación de texto.

## Capacidades

- Generación de texto autoregresiva: continuación de texto simple y coherente a nivel de frase, propia de un modelo base de muy pequeño tamaño.
- Respuesta a preguntas en formato chat: el tokenizer incluye una plantilla de chat que permite formular preguntas únicas y recibir respuestas, en ocasiones con el razonamiento mostrado en un bloque de etiquetas think.
- Aritmética básica: resuelve problemas aritméticos verbales y ecuaciones simples con precisión limitada (39,0 en ArithMark-3, 37,8 en ecuaciones desnudas).
- Conocimiento factual y de sentido común: cubre preguntas de ciencia cortas y hechos generales, con aciertos parciales (44,49 en ARC-Easy, 28,61 en HellaSwag).
- Multilingüe: no disponible; solo inglés.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales: modo de razonamiento con etiquetas think en el ajuste de Q&A; no dispone de visión ni audio.

## Casos de uso

- Investigación sobre entrenamiento de transformers a muy pequeña escala: el modelo sirve como referencia reproducible para estudiar cómo se comportan arquitecturas Llama con menos de 10M de parámetros y qué capacidades emergen con 10B tokens de entrenamiento. Su licencia Apache 2.0 y sus pesos abiertos facilitan la experimentación académica.
- Banco de pruebas para evaluación de benchmarks: al publicar resultados en ARC-Easy, ARC-Challenge, HellaSwag, PIQA y ArithMark-3, permite validar pipelines de evaluación zero-shot y comparar metodologías de scoring (acc_norm frente a accuracy bruta) en modelos de tamaño reducido.
- Educación y divulgación: su tamaño mínimo (20 MB en F16 GGUF, 11 MB en Q8_0) permite ejecutarlo en cualquier portátil o incluso en dispositivos embebidos, lo que lo convierte en una herramienta didáctica para explicar el funcionamiento interno de un LLM sin necesidad de infraestructura GPU.
- Experimentación con cuantización y despliegue ligero: los archivos GGUF para llama.cpp, LM Studio y Jan permiten probar flujos de despliegue en CPU y comparar el impacto de la cuantización Q8_0 frente a F16 en un modelo donde cada parámetro cuenta.
- Generación de texto creativo breve: puede producir continuaciones de una o dos frases en contextos como cuentos simples (entrenado con TinyStories) o descripciones cortas, útil para prototipos de aplicaciones de escritura asistida a muy baja escala.
- Estudio de sesgos y alucinaciones en modelos pequeños: al ser un modelo entrenado desde cero con una mezcla de datos conocida, permite analizar cómo se manifiestan los sesgos y las alucinaciones en ausencia de ajuste por RLHF, como caso base para investigaciones sobre alineación.
- Pruebas de integración en pipelines de transformers: su compatibilidad con la librería `transformers` y con text-generation-inference permite usarlo como modelo de prueba en el desarrollo de infraestructura de serving antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Resultados zero-shot sobre conjuntos de test completos, métrica acc_norm, evaluados como texto plano sin plantilla de chat. Datos declarados por el autor del modelo.

| Modelo | Params | HellaSwag | ARC-E | ARC-C | PIQA | ArithMark-3 |
|---|---:|---:|---:|---:|---:|---:|
| **TinyBrainBot-10M-v2-Base** (este modelo) | **9,90M** | 28,61 | **44,49** | **26,54** | 58,71 | 39,00 |
| *(raw acc)* | | *27,32* | *47,64* | *21,93* | *59,52* | *39,00* |
| min-spark-1.7 | 9,98M | 29,65 | 39,90 | 24,15 | 60,39 | 36,60 |
| Ethoric-10M | 9,97M | 28,75 | 37,58 | 24,66 | 59,85 | 41,60 |
| ForgePlex-M2.2-10M | 9,99M | 29,19 | 39,77 | 22,70 | 59,79 | 37,40 |
| heron1i-flash-lite-v2 | 9,92M | 28,86 | 38,89 | 23,38 | 58,54 | 36,70 |

Resultados aritméticos adicionales sobre conjuntos no vistos durante el entrenamiento (todos acc_norm):

| Conjunto | Puntuación |
|---|---:|
| ArithMark-3 (público) | 39,0 |
| Cuentos aritméticos escritos por Gemma (544) | 33,8 |
| Cuentos aritméticos escritos por Llama (1.093) | 39,1 |
| 23 temas aritméticos ausentes en ArithMark-3, nuevas formulaciones (1.380) | 39,9 |
| Formatos numéricos retenidos: grandes / comas / dinero | 46,0 / 56,5 / 54,5 |
| Ecuaciones desnudas de ArithMark-3 ("43 + 19 =") | 37,8 |
| ArithMark-2 | 30,8 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en cualquier precisión; el modelo completo en F16 ocupa aproximadamente 20 MB y en Q8_0 unos 11 MB, por lo que cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquier GPU con soporte CUDA es sobredimensionada para este modelo; una GTX 1050, RTX 3050 o incluso una iGPU son suficientes. Para entrenamiento o fine-tuning, una RTX 3060 o superior permite iterar rápidamente.
- Cabe en consumer GPU: sí, en cualquier GPU consumer moderna e incluso en Raspberry Pi o dispositivos embebidos con los GGUF.
- Opciones de despliegue: `transformers` (nativo), llama.cpp, LM Studio, Jan (mediante los GGUF F16 y Q8_0), text-generation-inference (tag `text-generation-inference` en el Hub) y endpoints compatibles.
- Latencia y throughput estimados: no disponibles de forma oficial; por el tamaño del modelo, la latencia es de milisegundos en GPU y de decenas de milisegundos por token en CPU, aunque no se han publicado mediciones formales.

## Comparativa con modelos similares

| Modelo | Params | Contexto | HellaSwag | ARC-E | ARC-C | PIQA | ArithMark-3 | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---:|---:|---:|---|---|
| TinyBrainBot-10M-v2-Base | 9,90M | no disponible | 28,61 | 44,49 | 26,54 | 58,71 | 39,00 | Apache 2.0 | Hugging Face, GGUF |
| min-spark-1.7 | 9,98M | no disponible | 29,65 | 39,90 | 24,15 | 60,39 | 36,60 | no disponible | Open SLM Leaderboard |
| Ethoric-10M | 9,97M | no disponible | 28,75 | 37,58 | 24,66 | 59,85 | 41,60 | no disponible | Open SLM Leaderboard |
| ForgePlex-M2.2-10M | 9,99M | no disponible | 29,19 | 39,77 | 22,70 | 59,79 | 37,40 | no disponible | Open SLM Leaderboard |
| heron1i-flash-lite-v2 | 9,92M | no disponible | 28,86 | 38,89 | 23,38 | 58,54 | 36,70 | no disponible | Open SLM Leaderboard |

TinyBrainBot-10M-v2-Base destaca en ARC-Easy (44,49) y ARC-Challenge (26,54) frente a sus competidores directos, mientras que queda por detrás en HellaSwag y PIQA. En aritmética, Ethoric-10M obtiene mejor puntuación (41,60 frente a 39,00). La ventaja principal del modelo es su licencia Apache 2.0 explícita y la disponibilidad de pesos en safetensors y GGUF, frente a la opacidad de licencias y formatos de los modelos comparados.

## Limitaciones y advertencias

- Tamaño extremadamente reducido: con 9,9M de parámetros, el modelo produce texto corto y simple, y falla con frecuencia. El propio autor indica que acierta 9 de las 20 preguntas de test en `samples.md`.
- Riesgo elevado de alucinación: al ser un modelo base sin RLHF, genera continuaciones plausibles pero incorrectas con alta frecuencia, especialmente en hechos y aritmética.
- Sesgos conocidos: no se documentan sesgos específicos, pero al entrenarse sobre corpus web (DCLM, fineweb-edu, cosmopedia) es probable que reproduzca sesgos presentes en esos datos; no se ha realizado ninguna mitigación.
- Limitación de idioma: solo soporta inglés; no se ha entrenado ni evaluado en castellano ni en otros idiomas.
- Contexto limitado: la longitud de contexto no está documentada, lo que impide planificar su uso en tareas que requieran ventanas largas; por el tamaño del modelo, es previsible que sea corta.
- Comportamiento de continuación anómalo: tras una continuación de texto, el modelo tiende a terminar con el token `<|end|>` y a iniciar una pregunta no relacionada; es necesario pasar `eos_token_id` para detener la generación correctamente.
- Los GGUF no incluyen plantilla de chat: para usar el formato conversacional con llama.cpp, LM Studio o Jan es necesario aplicar la plantilla manualmente.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo no es apto para producción real por su baja calidad; cualquier uso comercial debe asumir una tasa de error muy alta.
- Sin soporte de tool calling, agentes ni razonamiento multi-paso: no es adecuado para pipelines que requieran estas capacidades.
- Pesos reemplazados recientemente: los pesos actuales (11 de diciembre de 2026) sustituyen a una versión anterior y a una sintonización intermedia de un solo día; los resultados publicados corresponden a los pesos actuales, pero la reproducibilidad de experimentos anteriores puede verse afectada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nkthebass/tinybrainbot-10m-v2-base
- Modelo predecesor TinyBrainBot-10M-Base: https://huggingface.co/nkthebass/tinybrainbot-10m-base
- Modelo de referencia TinyBrainBot-3M-v2-Base: https://huggingface.co/nkthebass/tinybrainbot-3m-v2-base
- Open SLM Leaderboard: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
- Muestras de evaluación (samples.md): https://huggingface.co/nkthebass/tinybrainbot-10m-v2-base/blob/main/samples.md
