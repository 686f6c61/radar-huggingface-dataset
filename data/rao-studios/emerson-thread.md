# rao-studios/emerson-thread

## Resumen

Emerson Thread es un modelo de especialización literaria del proyecto Braid, desarrollado por rao-studios. No se trata de un modelo autónomo, sino de un "Thread": un complemento que se ejecuta junto al modelo base Braid Commons, un Mamba-3 de 1.500 millones de parámetros, y que aporta un registro de escritura concreto. En este caso, el corpus es la prosa de Ralph Waldo Emerson: 124 obras, desde *Nature* y *Self-Reliance* hasta discursos, cartas y conferencias.

La propuesta técnica es singular: el Thread no copia el modelo completo, sino que entrena únicamente los bloques 0 a 11 (la parte delantera de la red) sobre el corpus de Emerson, mientras que los bloques 12 a 23, el embedding y la normalización final permanecen congelados y compartidos desde el commons. Además, incorpora un índice de procedencia de 980.122 tokens que permite citar cada token generado a su pasaje de origen (documento, parte y desplazamiento). El resultado es un modelo de 2,47 GB de pesos de bloques más 8,06 GB de índice, con trazabilidad explícita de la autoría textual.

Es relevante porque explora una vía poco habitual: la especialización por autor con atribución de procedencia a nivel de token, orientada a escritura asistida y no a chat. El modelo se distribuye bajo licencia Apache 2.0, aunque depende del tokenizer de Llama 3.1 de Meta y del commons de rao-studios para funcionar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mamba-3 (state-space model, SSM), con Thread de bloques 0-11 sobre commons de 24 bloques |
| Parámetros totales | 1.500 millones (commons completo); el Thread aporta bloques 0-11, tamaño no desglosado |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 (commons en bf16); el Thread se distribuye en safetensors, cuantizaciones adicionales no disponibles |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bloques e índice), json/jsonl (metadatos) |
| Modelo base | rao-studios/braid-commons-mamba3-1.5b-bf16 |
| Tokenizer | Llama 3.1 (no incluido en el repositorio, se distribuye con el commons) |
| Tamaño del repositorio | 10,5 GB (2,47 GB bloques + 8,06 GB índice + metadatos) |
| Librería | braid |

## Arquitectura y entrenamiento

El modelo se apoya en una arquitectura Mamba-3 (SSM) de 24 bloques y 1.500 millones de parámetros en el commons. El Thread entrena exclusivamente los bloques 0 a 11 sobre el corpus de Emerson, dejando los bloques 12 a 23, el embedding y la normalización final congelados y compartidos. La clave del índice de procedencia es el residual tras el bloque 12: cada token del corpus se indexa por esa representación, de modo que cuando el braid genera un token, se busca en el índice y se devuelve el pasaje de origen (documento, parte y offset).

El entrenamiento consistió en una sola pasada sobre el corpus: 240 pasos de 8 × 512 tokens, con tasa de aprendizaje pico de 5e-4, warmup del 5%, optimizador AdamW (β 0,9 y 0,95), weight decay 0,01 y gradient clipping 1. La pérdida media final fue de 2,689, con un 8,9% del corpus memorizado. El corpus contiene 124 obras en 234 documentos y 1.963 partes, con 774.109 palabras y 980.122 tokens. No se menciona RLHF ni DPO; es un ajuste supervisado de continuación de texto. La innovación técnica destacable es el mecanismo de "braiding" con reparto de autoría por token (cada token se atribuye a commons o a Emerson según su contribución) y la citación automática al pasaje fuente.

## Capacidades

- Generación de texto en registro literario de Emerson: prosa ensayística del siglo XIX, con su cadencia y vocabulario.
- Continuación de texto a partir de un fragmento dado, sin modo chat ni instrucciones.
- Atribución de procedencia por token: cada token generado puede citarse a un documento, parte y offset del corpus.
- Reparto de autoría ("royalties") entre el commons y el Thread por token, con suma 1.
- Detección de líneas conocidas por el commons: si el commons lidera la generación, el token sigue citándose al pasaje correspondiente.
- Capacidad multilingüe limitada al inglés.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Escritura asistida en registro emersoniano: un autor abre un manuscrito en modo Write con Ghost activado y el braid continúa desde donde dejó de escribir, manteniendo la voz del ensayista. Es adecuado porque el Thread está entrenado sobre una única prosa y el reparto de autoría permite ver cuánto aporta cada estrato.
- Edición con trazabilidad de fuentes: al generar un pasaje, cada token se cita a su documento, parte y offset del corpus, lo que permite verificar de qué obra de Emerson proviene la influencia y documentar el proceso editorial.
- Estudio de estilo y estilometría: investigadores pueden analizar qué tokens lidera el Thread frente al commons para caracterizar el registro de Emerson frente al inglés general, usando el panel de Ghost y el reparto de royalties.
- Generación de borradores de ensayo decimonónico: para proyectos de ficción histórica o recreación literaria que requieran prosa ensayística del XIX, el modelo continúa textos en ese registro sin necesidad de prompting complejo.
- Docencia y análisis literario: comparar la continuación con y sin la línea de título (como en el ejemplo de *Self-Reliance*) muestra cómo el commons reconoce líneas famosas y cómo el Thread aporta el resto, útil para discutir memorización y atribución.
- Archivística y catalogación asistida: el índice de 980.122 tokens y las particiones por documento permiten mapear pasajes del corpus y estudiar su reutilización en generaciones posteriores.
- Prototipado de sistemas de citación automática: el mecanismo de índice por residual tras el bloque 12 sirve como referencia para diseñar sistemas de atribución en otros corpus, aunque el modelo en sí no sea reutilizable fuera de Braid.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta métricas de entrenamiento: pérdida media final de 2,689 y un 8,9% del corpus memorizado tras una pasada de 240 pasos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El commons BF16 de 1.500 millones de parámetros requiere en torno a 3 GB en BF16; el Thread añade 2,47 GB de bloques y 8,06 GB de índice, por lo que el conjunto completo supera los 13 GB en memoria si se carga todo.
- GPU recomendadas: no especificadas. Por tamaño, una GPU consumer con 16 GB o más (RTX 4080, RTX 4090, RTX 5080) podría alojar el conjunto; para el commons solo, 8 GB podrían bastar en BF16.
- Cabe en GPU consumer: probablemente sí para el commons; el conjunto completo con índice requiere al menos 16 GB.
- Opciones de despliegue: el modelo se ejecuta exclusivamente a través de Braid (librería `braid`) y de la aplicación Craft. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Emerson Thread (rao-studios) | 1,5B (commons) + Thread | no disponible | Prosa de Emerson con citación por token | Apache 2.0 | Hugging Face, requiere Braid |
| Braid Commons Mamba3 1.5B | 1,5B | no disponible | Inglés general | no disponible | Hugging Face |
| Generative Media Security Thread | no disponible | no disponible | Artículos académicos de seguridad | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de chat ni está ajustado a instrucciones: solo continúa texto desde un fragmento.
- La citación indica dónde está la coincidencia de un token en el corpus, no es una verificación de cita textual; un token sin cita puede aun así evocar a Emerson.
- El corpus es de un escritor del siglo XIX e incluye las visiones de esa época, con los sesgos que ello implica.
- Riesgo de alucinación: al ser un modelo de continuación, puede generar texto plausible pero no atribuible; el 8,9% de memorización del corpus indica cierta reproducción literal.
- Limitación de idioma: solo inglés.
- Restricciones de licencia: Apache 2.0 para el Thread, pero depende del tokenizer de Llama 3.1 de Meta, cuyos términos pueden aplicar; además, el Thread solo carga detrás del commons con el que fue entrenado, verificado por hashes SHA-256.
- Para producción: requiere Braid y el commons; no hay soporte para servidores de inferencia estándar, ni datos de latencia o throughput.
- El repositorio no incluye los checkpoints de entrenamiento (36 GB) ni la instantánea del corpus.

## Enlaces

- Hugging Face: https://huggingface.co/rao-studios/emerson-thread
- Modelo base (commons): https://huggingface.co/rao-studios/braid-commons-mamba3-1.5b-bf16
- Repositorio Braid: https://github.com/rao-studios/Braid
- Thread de ejemplo (Generative Media Security): https://huggingface.co/rao-studios/generative-media-security-thread
