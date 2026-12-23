# rabiskrl/gemma-3-270m-it-tr-kademeli-104tok

## Resumen

`rabiskrl/gemma-3-270m-it-tr-kademeli-104tok` es un ajuste fino del modelo `google/gemma-3-270m-it` publicado por el usuario rabiskrl. Su propuesta no es un reentrenamiento completo, sino una **expansión de vocabulario por etapas** (curriculum): se añaden 104 tokens nuevos que representan 70 palabras turcas frecuentes que el tokenizador original de Gemma fragmentaba en varios subtokens ("seviyorum", "yarın", "bilmiyorum", etc.). La extensión se hace en tres fases (20 → +30 → +20 palabras) y solo se entrenan las filas de embedding de los tokens nuevos; el resto de los pesos permanece congelado.

El modelo se distribuye en formato `safetensors` con la librería `transformers` y arquitectura `gemma3_text`, con 268.165.376 parámetros totales (aproximadamente 270 M) y un tamaño de repositorio de 1,1 GB. Está orientado a generación de texto conversacional en turco e inglés y su relevancia radica en documentar, con métricas propias, hasta qué punto una expansión de vocabulario de bajo coste mejora la tokenización del turco sin degradar el rendimiento del modelo base.

La ficha se basa únicamente en la información publicada en el Hub y en la model card del autor; los datos no disponibles se indican explícitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `gemma3_text` (transformer decoder-only, según el campo `architectures` del Hub) |
| Parametros totales | 268.165.376 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada del modelo base `google/gemma-3-270m-it`) |
| Tipos de cuantizacion | no disponible (el repo contiene pesos `safetensors`; no se publican versiones GGUF ni cuantizaciones) |
| Idiomas soportados | tr, en |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |
| Modelo base | google/gemma-3-270m-it |
| Libreria | transformers |
| Tamano del repo | 1,1 GB |
| Descargas / likes | 89 descargas, 0 likes (en el momento de la consulta) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-3-270m-it` y **no modifica la arquitectura**: el cuerpo del transformer, las capas de atención y las filas de embedding del vocabulario original de Gemma quedan congeladas. La única intervención estructural es la **extensión del vocabulario** con 104 tokens nuevos derivados de 70 palabras turcas frecuentes (extraídas de las 20.000 palabras más frecuentes del turco, excluyendo nombres propios), incluyendo variantes de escritura con espacio inicial y mayúscula inicial (" evet", " Evet"). Las nuevas filas de embedding se inicializan con la media de las filas correspondientes a los subtokens originales de cada palabra.

El entrenamiento se organiza en **tres etapas de curriculum**: etapa 1 con 20 palabras (30 tokens), etapa 2 con 30 palabras adicionales (49 tokens) y etapa 3 con 20 palabras más (25 tokens). En cada etapa solo se actualizan las filas de embedding de los tokens de esa etapa; las de etapas anteriores permanecen congeladas, lo que según el autor evita el olvido catastrófico observado al seguir entrenando etapas previas (la preferencia de la etapa 1 caía del 83,9 % al 75,4 %). Los datos de entrenamiento son tweets en turco (`yankihue/tweets-turkish`), `AlicanKiraz0/Turkce-Atlas-Instruct` y Wikipedia en turco (`wikimedia/wikipedia`).

Como innovación destacable, en las etapas 2 y 3 se aplica una **penalización de retroceso (ağırlık 0,5)** que añade error cuando el modelo promueve un token nuevo en contextos donde esa palabra no es necesaria, con el objetivo de reducir el uso espurio de los tokens añadidos. No se documenta uso de RLHF ni DPO.

## Capacidades

- Generación de texto conversacional en turco e inglés, heredada del modelo instruct base.
- Tokenización más compacta del turco para 70 palabras frecuentes: cada una se codifica como un único token en lugar de varios subtokens.
- Capacidad de seguir instrucciones y mantener conversaciones multi-turno (el modelo base es `-it`, ajustado para instrucciones).
- Soporte de plantilla de chat (`chat template`) para entradas con formato de conversación, según los ejemplos de la model card.
- Capacidad multilingüe limitada a turco e inglés; el autor indica que las respuestas en inglés no se degradaron tras el ajuste.
- No se documentan capacidades de visión, audio, tool calling, function calling ni razonamiento multi-paso con etiquetas think.

## Casos de uso

- **Tokenización eficiente de texto turco en producción**: al codificar 70 palabras muy frecuentes como un solo token, se reduce el número de tokens por frase en tareas de generación y clasificación en turco, lo que disminuye coste de inferencia y latencia en servicios de texto en ese idioma.
- **Prototipado de asistentes conversacionales en turco**: el modelo puede gestionar diálogos de varios turnos con la plantilla de chat de Gemma; su tamaño de 270 M permite ejecutarlo en una GPU de consumo para demos y pruebas de concepto.
- **Investigación sobre expansión de vocabulario**: sirve como caso reproducible de curriculum de tokens por etapas, con métricas de preferencia, tasa de omisión y uso espurio publicadas, útil para estudiar olvido catastrófico en modelos pequeños.
- **Evaluación de técnicas de inicialización de embeddings**: las filas nuevas se inicializan con la media de los subtokens originales; el modelo permite comparar esta estrategia frente a inicializaciones aleatorias en tareas de tokenización turca.
- **Generación de texto corto en dispositivos con recursos limitados**: con 268 M de parámetros y pesos en safetensors, puede desplegarse en entornos con poca VRAM para tareas de autocompletado o generación de respuestas breves en turco.
- **Filtrado y moderación de contenido en turco**: como modelo pequeño y rápido, puede usarse para clasificar o generar etiquetas sobre tweets y textos breves, aprovechando el vocabulario ampliado para palabras coloquiales frecuentes ("evet", "hayır", "bilmiyorum").
- **Base para ajustes posteriores en turco**: al disponer de tokens únicos para palabras frecuentes, puede servir de punto de partida para fine-tuning en dominios turcos (atención al cliente, redes sociales) con menor longitud de secuencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor publica métricas propias de la expansión de vocabulario:

| Aşama | Yeni token | Ceza | Tercih (önce → sonra) | Kaçırma | Gereksiz, 100 TR metin | Gereksiz, 100 EN metin |
|---|---|---|---|---|---|---|
| 1 | 30 | yok | %7,6 → %88,3 | %2,4 | 0 → 6 | – |
| 2 | 49 | 0,5 | %4,9 → %75,6 | %8,3 | 9 → 11 | 0 |
| 3 | 25 | 0,5 | %6,1 → %72,6 | %8,6 | 9 → 9 | 0 |

Definiciones según la model card: "tercih" mide si el modelo prefiere el token nuevo frente al primer subtoken antiguo en el lugar donde debería aparecer la palabra; "kaçırma" es la tasa de veces que el modelo escribe la palabra con los subtokens antiguos; "gereksiz kullanım" cuenta los tokens nuevos generados al continuar 100 textos que no contienen esas palabras. El autor también reporta que congelar etapas previas evita el olvido (preferencia de la etapa 1: 83,9 % → 75,4 % si se sigue entrenando) y que la penalización de retroceso redujo el uso espurio de 17 a 11, a costa de menor preferencia por los tokens nuevos en contextos correctos.

## Requisitos de hardware

- **VRAM estimada para inferencia**: con 268 M de parámetros en fp16/bf16, aproximadamente 0,6 GB solo de pesos; en la práctica, entre 1 y 2 GB de VRAM para inferencia con contexto moderado. En cuantización de 8 bits o 4 bits (no publicada en el repo) bajaría por debajo de 1 GB.
- **GPU recomendadas**: cualquier GPU con al menos 2 GB de VRAM; cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, A100, H100 y en GPUs integradas con suficiente memoria compartida.
- **Consumer GPU**: sí, cabe en GPUs de consumo de gama baja y media; también es viable en CPU para inferencia de baja latencia en textos cortos.
- **Opciones de despliegue**: `transformers` (librería declarada), `text-generation-inference` (etiqueta del Hub) y endpoints compatibles; no se publican pesos GGUF, por lo que llama.cpp u Ollama requerirían conversión previa.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| `rabiskrl/gemma-3-270m-it-tr-kademeli-104tok` | 268 M | no disponible | tr, en | gemma | Expansión de vocabulario turco en 3 etapas sobre Gemma 3 270M IT |
| `google/gemma-3-270m-it` | 268 M | no disponible | multilingüe (según model card del base) | gemma | Modelo base sin expansión de vocabulario; tokeniza las 70 palabras en varios subtokens |
| Otros modelos de ~270 M | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

La comparación directa más relevante es con el modelo base `google/gemma-3-270m-it`: misma arquitectura y número de parámetros, con la diferencia de los 104 tokens adicionales y el ajuste de sus embeddings. No se dispone de benchmarks comparativos frente a otros modelos de tamaño similar.

## Limitaciones y advertencias

- **Uso espurio de tokens nuevos**: el autor documenta que el modelo inserta ocasionalmente tokens nuevos en contextos donde no corresponden (por ejemplo, "Annem", "evet", "musun" en mitad de una frase), con 9 apariciones en 100 textos turcos sin esas palabras tras la etapa 3.
- **Degradación cualitativa en turco**: en las pruebas manuales del autor se observan continuaciones incoherentes, respuestas cortadas y, en un caso, aparición de texto en árabe tras un token nuevo; el modelo "necesita más pasos" según el autor.
- **Riesgo de alucinación**: como modelo de 270 M, la generación puede ser incoherente o inventar contenido; no se han publicado evaluaciones de fidelidad.
- **Idiomas**: solo turco e inglés; no hay soporte documentado para otras lenguas.
- **Contexto**: la longitud de contexto no se especifica en la información disponible; debe consultarse la model card del base.
- **Licencia**: licencia `gemma` (Gemma Terms of Use), con restricciones de uso comercial y obligaciones de atribución propias de la familia Gemma; revisar los términos antes de uso en producción.
- **Formato**: solo se publican pesos `safetensors`; no hay GGUF ni cuantizaciones listas para usar, lo que limita el despliegue en herramientas como llama.cpp u Ollama sin conversión.
- **Madurez**: 89 descargas y 0 likes; el modelo es un experimento de investigación con pruebas manuales limitadas (11 ensayos propios y 15 preguntas en la "canlı sınav"), no un modelo validado para producción.

## Enlaces

- Hugging Face: https://huggingface.co/rabiskrl/gemma-3-270m-it-tr-kademeli-104tok
- Modelo base: https://huggingface.co/google/gemma-3-270m-it
- Tokenizador turco del autor: https://huggingface.co/rabiskrl/rk-tr-tokenizer-64k
- Dataset de tweets turcos: https://huggingface.co/datasets/yankihue/tweets-turkish
- Dataset Turkce-Atlas-Instruct: https://huggingface.co/datasets/AlicanKiraz0/Turkce-Atlas-Instruct
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
