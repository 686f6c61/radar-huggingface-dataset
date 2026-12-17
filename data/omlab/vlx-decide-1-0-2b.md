# omlab/VLX-Decide-1.0-2B

## Resumen

VLX-Decide-1.0-2B es un modelo de decisiones de tipo "System One" de 2.213 millones de parámetros, desarrollado por OmAI Lab (omlab), diseñado para agentes multimodales que operan tanto en entornos digitales como físicos. Su particularidad principal es que no genera texto de forma autorregresiva: dado un contexto multimodal (texto, JSON estructurado, imágenes o vídeo), una instrucción y un conjunto finito de candidatos, devuelve en un único forward pass una distribución de probabilidad calibrada sobre esos candidatos, manteniendo un identificador estable que enlaza cada puntuación con su opción original (caja delimitadora, punto, elemento de interfaz, segmento de vídeo o trayectoria de robot).

El modelo se apoya en una arquitectura de lectura mixta (Mixture of Readouts, MoR) que combina una lectura de código de respuesta en FP32 desde el estado final del prompt con una lectura de candidato con compuerta que compara el estado de la consulta contra la representación del último token de cada candidato. Soporta hasta 255 candidatos por pregunta y tres tipos nativos de decisión: selección (choice), verificación binaria y evaluación ordinal. Su relevancia actual radica en que, con solo 2B de parámetros, supera a referencias de 27B y 31B en tareas de decisión multimodal fundamentada, lo que lo hace atractivo para despliegues con recursos limitados.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de decisión multimodal tipo transformer con Mixture of Readouts (MoR); detalles completos no disponibles |
| Parametros totales | 2.213.241.664 (2,21B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | omai-1.0 (licencia propia, "other") |
| Formato de pesos | safetensors (librería transformers, custom_code) |

## Arquitectura y entrenamiento

El modelo se presenta como un sistema de decisión de un solo paso (single-forward-pass) con una interfaz unificada de candidatos multimodales que desacopla la modalidad de observación del dominio del candidato. Soporta tres renderizaciones de candidato: `text` (coordenadas estructuradas, marcas temporales, waypoints), `marks` (superposiciones visuales dibujadas sobre imágenes o fotogramas) y `media` (recortes o clips en línea). La innovación técnica central es el Mixture of Readouts (MoR), que fusiona una lectura de código de respuesta en FP32 desde el estado final del prompt con una lectura con compuerta que empareja el estado de la consulta con la representación del último token de cada candidato (`m = 256`). En un estudio controlado con tres semillas, MoR mejora la precisión global en dominio en +1,0 puntos, la precisión en preguntas con 10 o más candidatos en +4,1 puntos, y la consistencia ante inversión del orden de candidatos del 88,7 % al 90,9 %.

El entrenamiento se realizó mediante un proceso de Recursive Self-Improvement (RSI) en bucle cerrado: evaluación, atribución de fallos, actualización dirigida de recetas y validación comparativa. Este proceso elevó al modelo de 35,3 a 64,5 en Decision Index Public Text 0.3. No se dispone en la información proporcionada de datos sobre número de tokens de entrenamiento, composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Decisión tipada en un solo forward pass sobre hasta 255 candidatos por pregunta, con tres tipos nativos: selección (choice), verificación binaria y evaluación ordinal.
- Interfaz multimodal de candidatos: texto estructurado (coordenadas, marcas temporales, waypoints), marcas visuales superpuestas y medios en línea (recortes de imagen, clips de vídeo).
- Comprensión de imágenes y vídeo para decisiones fundamentadas (grounding referencial, percepción y conteo, inteligencia espacial y temporal).
- Comprensión de acciones y estados en entornos físicos y digitales (elementos de interfaz, trayectorias de robot).
- Decisiones generales de conocimiento y razonamiento, comprensión del lenguaje, recuperación y clasificación, y herramientas y automatización.
- Salida de probabilidades calibradas con identificadores estables que enlazan cada puntuación con su candidato original, sin errores de parseo de texto libre.
- No es un modelo generativo de texto: no produce respuestas en lenguaje natural de forma autorregresiva.

## Casos de uso

- Agentes de interfaz gráfica (GUI): el modelo puede recibir una captura de pantalla y una lista de elementos candidatos (botones, campos, enlaces) y devolver la probabilidad de cada uno como siguiente acción, lo que permite automatizar flujos de navegación sin generar texto ni parsear salidas.
- Robótica y manipulación física: dados un fotograma y un conjunto de trayectorias o waypoints candidatos, el modelo puntúa cada opción en un solo paso, facilitando la selección de acciones en bucles de control con baja latencia.
- Verificación binaria en pipelines de datos: con el tipo de decisión binaria, puede comprobar si una imagen o un segmento de vídeo cumple una condición dada, integrándose como filtro en procesos de curación o control de calidad.
- Evaluación ordinal de calidad: el tipo `score` permite ordenar o puntuar candidatos (por ejemplo, variantes de un diseño o respuestas de un modelo) de forma consistente y calibrada.
- Análisis de vídeo para decisión temporal: el modelo puede localizar el segmento relevante de un vídeo entre varios candidatos con marcas temporales, útil en vigilancia, deportes o revisión de contenido.
- Enrutamiento y clasificación en sistemas de agentes: dado un conjunto de herramientas o intenciones candidatas, devuelve la distribución de probabilidad sobre ellas, sirviendo como router de bajo coste dentro de una arquitectura multi-agente.
- Selección de respuestas en pipelines de generación: puede puntuar varias respuestas candidatas generadas por otro modelo y elegir la más probable según la instrucción, actuando como re-ranker multimodal.

## Benchmarks y rendimiento

Los resultados se presentan en escala normalizada por azar de 0 a 100 (mayor es mejor). Las puntuaciones de referencia de Decision Index Text provienen de la tabla clasificatoria del 4 de noviembre de 2026.

| Modelo | Tamano | DI Text (0.3) | MADI₆ |
|---|---:|---:|---:|
| Gemini 3.8 Flash (API, reasoning) | — | — | 70,4 |
| Jev 1.14 (API) | — | 60,7 | 64,8 |
| Gemini Decision 1 (API) | — | — | 47,5 |
| GPT-6 Luna Decisions (API) | — | — | 47,4 |
| LiquidAI d1-2B | 2B | 51,1 | 54,2 |
| D3-nano | 2B | 42,2 | 50,6 |
| D3-mini | 4B | 54,9 | 62,1 |
| D3-flash | 9B | 57,8 | 64,3 |
| Perplexity Decider v1.3 | 27B | 69,7 | 66,1 |
| StartLux-Decision-v1.1-27B-Instant | 27B | 72,9 | 65,0 |
| D3-ultra | 27B | 71,6 | 71,2 |
| karpo-decision-31B | 31B | 75,0 | 55,5 |
| **VLX-Decide-1.0-2B** | **2B** | **64,5** | **80,4** |
| VLX-Decide-1.0-27B | 27B | 75,1 | 85,9 |

Desglose por capacidad (Decision Index Public Text 0.3 y las seis capacidades de MADI, 4.400 elementos):

| Capacidad | VLX-Decide-1.0-2B | VLX-Decide-1.0-27B |
|---|---:|---:|
| Decisiones generales (DI Text 0.3) | 64,5 | 75,1 |
| Conocimiento y razonamiento | 41,6 | 64,2 |
| Comprensión del lenguaje | 66,6 | 76,7 |
| Recuperación y clasificación | 74,3 | 78,1 |
| Herramientas y automatización | 86,1 | 88,9 |
| Artes y gusto humano | 60,0 | 68,2 |
| Percepción y conteo | 92,9 | 96,2 |
| Grounding referencial | 88,6 | 93,4 |
| Inteligencia espacial | 65,9 | 76,0 |
| Inteligencia temporal | 70,6 | 75,7 |
| Comprensión de acciones y estados | 75,1 | 83,0 |
| Movimiento y trayectoria | No disponible (dato truncado en la información) | No disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; como referencia orientativa, un modelo de 2,21B en FP16 requiere del orden de 4,5 GB solo para pesos, y en cuantizaciones de 8 o 4 bits bajaría a aproximadamente 2,5 GB y 1,5 GB respectivamente, pero estos valores no están confirmados por el autor.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no confirmado; por tamaño de pesos sería viable en tarjetas con 8 GB o más en FP16, pero el modelo emplea `custom_code` y no se detallan requisitos oficiales.
- Opciones de despliegue: librería `transformers` con `custom_code`; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles; el diseño de un solo forward pass sugiere baja latencia frente a modelos generativos, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Tamano | DI Text (0.3) | MADI₆ | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| VLX-Decide-1.0-2B | 2B | 64,5 | 80,4 | omai-1.0 | Hugging Face |
| LiquidAI d1-2B | 2B | 51,1 | 54,2 | No disponible | No disponible |
| D3-nano | 2B | 42,2 | 50,6 | No disponible | No disponible |
| D3-ultra | 27B | 71,6 | 71,2 | No disponible | No disponible |
| karpo-decision-31B | 31B | 75,0 | 55,5 | No disponible | No disponible |

Frente a los modelos de su mismo tamaño (LiquidAI d1-2B y D3-nano), VLX-Decide-1.0-2B obtiene ventajas de 13,4 y 22,3 puntos en DI Text, y de 26,2 y 29,8 puntos en MADI₆. Frente a modelos de 27B y 31B, pierde en DI Text (64,5 frente a 71,6–75,0) pero supera a todos ellos en MADI₆ (80,4 frente a 55,5–71,2), lo que indica un rendimiento especialmente fuerte en decisiones multimodales fundamentadas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información proporcionada.
- Riesgo de alucinación: el modelo no genera texto libre, por lo que el riesgo de alucinación textual es bajo; sin embargo, las probabilidades calibradas pueden estar mal calibradas fuera de dominio y no se detallan estudios de calibración externa.
- Limitación de idioma: no se especifican idiomas soportados; las evaluaciones son en inglés.
- Limitación de contexto: la longitud de contexto no está disponible, lo que impide estimar el límite para observaciones largas (vídeos extensos, documentos grandes).
- Restricción de licencia: la licencia omai-1.0 es una licencia propia ("other"); no se detallan en la información disponible las condiciones para uso comercial, por lo que debe revisarse el archivo LICENSE antes de cualquier despliegue en producción.
- Caveat técnico: el modelo requiere `custom_code` y `trust_remote_code` en transformers, lo que implica ejecutar código del autor; conviene auditar el código antes de usarlo en entornos sensibles.
- El repositorio ocupa 8,9 GB, muy por encima de lo esperable para 2,21B parámetros en FP16 (unos 4,4 GB), lo que sugiere pesos adicionales o artefactos no documentados; no se detalla su composición.
- Las puntuaciones de MADI₆ son en distribución para los datasets de origen, según la model card; la generalización a dominios nuevos no está cuantificada.

## Enlaces

- Hugging Face: https://huggingface.co/omlab/VLX-Decide-1.0-2B
- Artículo (arXiv): https://arxiv.org/abs/2612.11416
- Página del proyecto (GitHub): https://github.com/om-ai-lab/VLX-Decide
- Modelo hermano de 27B: https://huggingface.co/omlab/VLX-Decide-1.0-27B
- Plataforma VLX: https://platform.om-ai.com
- Licencia: https://huggingface.co/omlab/VLX-Decide-1.0-2B/blob/main/LICENSE
