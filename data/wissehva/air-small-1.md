# wissehva/AIR-small-1

## Resumen

AIR-small-1 es un modelo de lenguaje de tipo decoder-only con arquitectura Llama, desarrollado por wissehva en el marco del proyecto estudiantil AIR (Responsible AI studio) de la Universidad de Ciencias Aplicadas de Ámsterdam. Se trata de un fine-tuning completo de SmolLM2-135M-Instruct (135 millones de parámetros) especializado en una única tarea: resumir artículos de noticias en inglés de entre 200 y 800 palabras en un párrafo de aproximadamente 60 palabras.

El modelo surge como candidato de "modelo ligero" para un router que envía textos fáciles a un modelo pequeño y textos difíciles a uno grande. Su propósito es medir hasta dónde puede llegar un modelo 4,4 veces más pequeño que el modelo ligero actual del router (Qwen3-0.6B). Está entrenado exclusivamente sobre el split de entrenamiento de CNN/DailyMail 3.0.0 y su licencia es Apache 2.0, igual que la del modelo base.

La relevancia de esta ficha es acotada: no es un modelo de propósito general, sino un artefacto de investigación educativa con un dominio y un idioma muy restringidos. Aun así, resulta útil como referencia de hasta dónde rinde un transformer de 135M completamente ajustado frente a alternativas de mayor tamaño y frente a heurísticas triviales como Lead-3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (arquitectura Llama) |
| Parametros totales | 134.515.008 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el entrenamiento trunca la entrada a 512 tokens) |
| Tipos de cuantizacion | safetensors en float32; GGUF BF16 para llama.cpp (no se documentan otras) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF (smollm2-BF16.gguf) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con arquitectura Llama y 135 millones de parámetros, derivado del modelo base SmolLM2-135M-Instruct mediante fine-tuning completo (todos los pesos). El entrenamiento se realizó durante 1 época con AdamW, learning rate de 2e-5 con warm-up del 5% y decaimiento lineal, batch efectivo de 16, pesos en float32 con cómputo en bfloat16. La pérdida se calcula únicamente sobre el resumen generado, no sobre el prompt, de modo que el modelo aprende a resumir y no a repetir el artículo.

Los datos de entrenamiento son 19.981 artículos del split de entrenamiento de CNN/DailyMail 3.0.0 (los primeros 20.000 tras barajar con semilla 42, menos 19 cuyos highlights superan los 256 tokens). Los artículos se truncan a 512 tokens y el objetivo es la concatenación de los highlights en un único párrafo. El prompt solicita la longitud del objetivo redondeada a 10 palabras, de forma que el modelo aprende a seguir la longitud pedida. El entrenamiento completo llevó 13 minutos en una NVIDIA A10 (SURF Research Cloud), con pérdida de validación de 1,90 sobre 200 artículos. La versión 1.0, entrenada en un Apple M4 Pro durante 90 minutos sin filtrado, obtuvo prácticamente el mismo resultado (ROUGE-L 0.334), lo que indica reproducibilidad.

## Capacidades

- Generación de texto en inglés orientada a resumen extractivo-abstravo de noticias.
- Resumen de un solo párrafo de longitud controlada mediante instrucción en el prompt.
- Conversación básica heredada del modelo base SmolLM2-135M-Instruct (no evaluada en la model card).
- Seguimiento de instrucciones simples de longitud.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe: solo inglés.
- No se documenta visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Resumen rápido de noticias en inglés en pipelines de bajo coste: el modelo procesa artículos de 200 a 800 palabras y genera un párrafo de unas 60 palabras con una latencia mediana de 504 ms en un Apple M4 Pro, lo que lo hace adecuado para preprocesar grandes volúmenes de titulares y cuerpos de noticia antes de un paso de filtrado o indexación.
- Componente ligero de un router de modelos: tal como plantea el proyecto AIR, se puede usar como primer nivel que resuelve textos fáciles y deriva los difíciles a un modelo mayor, reduciendo el coste medio por petición en sistemas con mucho tráfico de resúmenes.
- Generación de sumarios para agregadores y boletines: al estar especializado en el estilo de dos medios (CNN y Daily Mail) y producir un único párrafo, encaja en la generación automática de resúmenes de boletines informativos en inglés.
- Etiquetado y enriquecimiento de datasets: puede generar resúmenes de referencia para artículos periodísticos en inglés dentro de procesos de anotación semiautomática, siempre con revisión humana por el riesgo de alucinación.
- Prototipado educativo y experimentación: sirve como caso de estudio reproducible de fine-tuning completo de un modelo de 135M en hardware modesto (una A10 durante 13 minutos), útil para docencia e investigación sobre eficiencia.
- Despliegue en entornos con recursos muy limitados: al pesar 1,6 GB en el repositorio y contar con un GGUF BF16, puede ejecutarse en CPU o en GPUs de gama baja para tareas de resumen no críticas.
- Filtrado previo en sistemas de recomendación de noticias: generar un resumen corto por artículo para mostrarlo en tarjetas o listados, aceptando que la calidad es inferior a Lead-3 en ROUGE-L.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre los primeros 1.000 artículos de una muestra de 2.000 del split de test de CNN/DailyMail 3.0.0 (semilla 42):

| Método | ROUGE-1 | ROUGE-2 | ROUGE-L | Palabras | Repeticiones | Latencia |
|---|---|---|---|---|---|---|
| Lead-3 (tres primeras frases) | 0.403 | 0.177 | 0.365 | 78 | – | 11 ms |
| Qwen3-0.6B sin fine-tuning | 0.357 | 0.105 | 0.318 | 56 | – | 918 ms |
| AIR-small-1 | 0.362 | 0.148 | 0.337 | 63 | 17% | 504 ms |
| AIR-small-2 (Qwen3-0.6B + LoRA) | 0.403 | 0.176 | 0.374 | 60 | 3% | 913 ms |

Desglose por subgrupo (ROUGE-L):

| Subgrupo | Artículos | Lead-3 | Qwen3-0.6B sin fine-tuning | AIR-small-1 | AIR-small-2 |
|---|---|---|---|---|---|
| Menos de 400 palabras | 241 | 0.387 | 0.341 | 0.378 | 0.410 |
| 400 a 800 palabras | 464 | 0.366 | 0.319 | 0.340 | 0.374 |
| Más de 800 palabras | 295 | 0.344 | 0.296 | 0.300 | 0.345 |
| Estilo CNN (dateline "(CNN)") | 84 | 0.241 | 0.244 | 0.231 | 0.257 |
| Otros (mayoritariamente Daily Mail) | 916 | 0.376 | 0.324 | 0.347 | 0.385 |

AIR-small-1 supera a Qwen3-0.6B sin ajustar en todas las métricas ROUGE y es 1,8 veces más rápido, pero no alcanza a Lead-3 (que tiene mayor ROUGE-L en el 41% de los artículos) ni a AIR-small-2. La pérdida de calidad se concentra en artículos largos (de 0.378 a 0.300) y en el estilo CNN.

## Requisitos de hardware

- VRAM estimada para inferencia: en float32, unos 540 MB solo de pesos (135M × 4 bytes), más overhead de activaciones y KV cache; en BF16, unos 270 MB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor reporta entrenamiento en una NVIDIA A10 y evaluación en un Apple M4 Pro de 24 GB.
- Cabe en GPU consumer: sí, en cualquier RTX 20xx o superior, e incluso en iGPU y CPU.
- Opciones de despliegue: llama.cpp mediante el GGUF BF16 incluido, Transformers con safetensors, y servidores compatibles con endpoints (el repo está marcado como endpoints_compatible).
- Latencia y throughput: latencia mediana de 504 ms por resumen en un Apple M4 Pro (M4 Pro 24GB) según el autor; no se documenta throughput agregado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | ROUGE-L (CNN/DM) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AIR-small-1 | 135M | no disponible (entrada truncada a 512 tokens en entrenamiento) | 0.337 | Apache 2.0 | Hugging Face |
| AIR-small-2 (Qwen3-0.6B + LoRA) | 0,6B | no disponible | 0.374 | no disponible | Hugging Face |
| Qwen3-0.6B sin fine-tuning | 0,6B | no disponible | 0.318 | no disponible | Hugging Face |
| Lead-3 (heurística) | 0 | – | 0.365 | – | – |

La comparativa se limita a los métodos evaluados por el propio autor en la model card; no se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Dominio restringido: solo se entrenó con artículos de noticias en inglés de dos medios (CNN y Daily Mail); fuera de ese dominio tiende a copiar frases y, con textos muy cortos, a inventar contenido y entrar en bucles.
- Riesgo de alucinación: ROUGE mide solapamiento, no veracidad, por lo que no detecta hechos inventados; el autor desaconseja usos donde un dato erróneo cause daño sin revisión humana.
- Longitud de entrada: los artículos se truncaron a 512 tokens durante el entrenamiento y el rendimiento cae claramente en artículos largos (ROUGE-L de 0.378 a 0.300 entre menos de 400 y más de 800 palabras).
- Fluidez: el 17% de los resúmenes contienen una frase repetida, frente al 3% de AIR-small-2.
- Estilo CNN: es el método más débil en artículos con dateline "(CNN)" (ROUGE-L 0.231), aunque el subgrupo es pequeño (84 artículos).
- Idioma: solo inglés; no se documenta soporte de otros idiomas.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento (CNN/DailyMail) deben verificarse por separado para usos comerciales.
- Estado del modelo: proyecto estudiantil con 0 likes y 305 descargas; los resultados de benchmarks están declarados por el autor y no verificados (verified: false).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wissehva/AIR-small-1
- Modelo comparativo AIR-small-2: https://huggingface.co/wissehva/AIR-small-2
- Modelo base SmolLM2-135M-Instruct: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Dataset CNN/DailyMail 3.0.0: https://huggingface.co/datasets/abisee/cnn_dailymail
- Framework de model cards de Google: https://modelcards.withgoogle.com/about
- Requisitos de model cards del programa BoKSA: https://boksa.hbo-ict-hva.nl/profiles/ai-engineer/design-and-realise/model-cards/#model-cards
