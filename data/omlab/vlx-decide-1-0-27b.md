# omlab/VLX-Decide-1.0-27B

## Resumen

VLX-Decide-1.0-27B es un modelo de decisión multimodal de 26.085 millones de parámetros (26,09B) desarrollado por OmAI Lab. Su particularidad es que no genera texto de forma autorregresiva: dado un estado de observación multimodal (texto, JSON estructurado, imágenes o vídeo), una instrucción y un conjunto finito de candidatos, devuelve en un único forward pass una distribución de probabilidad calibrada sobre esos candidatos. Cada candidato conserva un identificador estable que enlaza su puntuación con la opción original (caja delimitadora, punto, elemento de interfaz, segmento de vídeo o trayectoria de robot).

El modelo se enmarca en la categoría de "System One": decisiones rápidas y tipadas, sin coste de parseo de texto libre, orientadas a agentes que operan en entornos digitales y físicos. Soporta hasta 255 candidatos por pregunta en tres modalidades de decisión: selección (`choice`), verificación binaria (`noul`) y evaluación ordinal (`score`). Su arquitectura incorpora un mecanismo propio denominado Mixture of Readouts (MoR), que combina una lectura de código de respuesta en FP32 con una lectura con compuerta que empareja el estado de la consulta con la representación del último token de cada candidato.

Es relevante ahora porque propone una alternativa a los pipelines de agentes basados en LLM generativos para tareas de grounding y selección, con una interfaz unificada multimodal y resultados que, según la model card, superan a 29 baselines en el benchmark MADI₆ (85,9 frente a 71,2 del mejor baseline) y lideran el Decision Index Public Text 0.3 con 75,1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con Mixture of Readouts (MoR); detalles de capas y dimensiones no disponibles |
| Parametros totales | 26.085.330.160 (26,09B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponible |
| Licencia | omai-1.0 (categoría "other", enlace a LICENSE en el repo) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La model card describe una arquitectura de transformer multimodal con un pipeline de cuatro etapas en un único forward pass. La innovación principal es el Mixture of Readouts (MoR): combina una lectura de código de respuesta en FP32 procedente del estado final del prompt con una lectura con compuerta que compara directamente el estado de la consulta con la representación del último token de cada candidato (con `m = 256`). Según un estudio controlado con tres semillas, MoR mejora la precisión global en dominio en +1,0 punto, la precisión en preguntas con 10 o más candidatos en +4,1 puntos y la consistencia ante inversión del orden de candidatos de 88,7% a 90,9%.

La interfaz de candidatos es unificada y desacopla la modalidad de observación del dominio del candidato: admite renderizados de tipo `text` (coordenadas, marcas de tiempo y waypoints estructurados), `marks` (superposiciones visuales dibujadas sobre imágenes o fotogramas) y `media` (recortes o clips en línea). No se han publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Decisión tipada en un único forward pass sobre hasta 255 candidatos, con probabilidades calibradas y sin generación de texto autorregresiva.
- Tres modalidades de decisión: selección (`choice`), verificación binaria (`noul`) y evaluación ordinal (`score`).
- Procesamiento de observaciones multimodales: texto, JSON estructurado, imágenes y vídeo.
- Grounding referencial: devolución de identificadores estables que enlazan cada puntuación con cajas delimitadoras, puntos, elementos de interfaz, segmentos de vídeo o trayectorias de robot.
- Comprensión espacial y temporal (puntuaciones de 76,0 y 75,7 respectivamente en MADI según la model card).
- Percepción y conteo (96,2 en MADI) y comprensión de acciones y estados (83,0 en MADI).
- Uso en agentes: la model card etiqueta el modelo como "agent" y "decision-model", orientado a selección de acciones y elementos en entornos digitales y físicos.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no documentado explícitamente; la categoría "Tools and automation" obtiene 88,9 en el Decision Index, pero no se describe una interfaz de function calling.

## Casos de uso

- Agentes de interfaz gráfica (GUI): dado un captura de pantalla y una instrucción, el modelo puntúa los elementos de la interfaz como candidatos y devuelve el identificador del elemento a pulsar, sin necesidad de parsear texto generado. Es adecuado porque la salida es directamente una distribución sobre candidatos con identificadores estables.
- Grounding visual en pipelines de robótica: con observaciones de vídeo o imagen y un conjunto de trayectorias o waypoints candidatos, el modelo selecciona la acción más probable en un solo paso, lo que reduce la latencia frente a un LLM generativo que deba emitir coordenadas como texto.
- Verificación binaria en control de calidad: la modalidad `noul` permite comprobar si una imagen o un fotograma cumple una condición (por ejemplo, si un componente está correctamente colocado) devolviendo una probabilidad calibrada.
- Evaluación ordinal de estados: la modalidad `score` sirve para tareas como estimar el grado de avance de una tarea a partir de un fotograma o de un segmento de vídeo, con una escala ordinal definida por el usuario.
- Selección de segmentos de vídeo: dado un vídeo y una instrucción, el modelo puntúa segmentos candidatos y devuelve el identificador del segmento relevante, útil en búsqueda y anotación de vídeo.
- Clasificación zero-shot con candidatos dinámicos: el pipeline declarado es `zero-shot-classification`, de modo que el conjunto de etiquetas puede definirse en tiempo de inferencia sin reentrenamiento, lo que encaja en sistemas de enrutamiento de tickets o clasificación de documentos.
- Enrutamiento de decisiones en agentes multi-paso: al devolver una distribución calibrada sobre acciones candidatas, el modelo puede integrarse como cabecera de decisión en un bucle de agente donde el LLM planificador propone los candidatos y VLX-Decide los puntúa.

## Benchmarks y rendimiento

La model card publica resultados en el Decision Index Public Text 0.3 y en MADI₆ (4.400 decisiones de imagen y vídeo en 6 capacidades con grounding). Las puntuaciones están normalizadas por azar en una escala 0-100.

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
| VLX-Decide-1.0-2B | 2B | 64,5 | 80,4 |
| VLX-Decide-1.0-27B (este modelo) | 27B | 75,1 | 85,9 |

Desglose por capacidad (Decision Index Text 0.3 y las seis capacidades con grounding de MADI):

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

Nota metodológica de la model card: los baselines de API recibieron 8 fotogramas muestreados por vídeo como imágenes; los filtros de contenido del proveedor bloquearon 25 ítems para Gemini Decision 1 y 5 para GPT-6 Luna Decisions. Los ítems de MADI provienen estrictamente de splits de evaluación con los ficheros de imagen y vídeo compartidos eliminados del entrenamiento, la selección de checkpoint y RSI.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa por tamaño, un modelo de 26,09B en FP16/BF16 requiere del orden de 52 GB solo de pesos, más overhead de activaciones y del procesamiento multimodal; en cuantización de 8 bits rondaría los 26-28 GB y en 4 bits los 14-16 GB, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: no disponibles en la model card. Por tamaño, cabría esperar despliegue en A100 80GB, H100 80GB o H200 para precisión completa; en consumer GPU solo sería viable con cuantización agresiva.
- Cabe en consumer GPU: no confirmado. El tamaño del repo (104,4 GB) sugiere pesos en varios ficheros safetensors en precisión alta, lo que en la práctica exige GPUs de centro de datos o cuantización no oficial.
- Opciones de despliegue: la model card indica `transformers` como librería y el tag `endpoints_compatible` de Hugging Face. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; dado que el modelo no genera texto autorregresivamente, los motores de inferencia de LLM estándar podrían no ser directamente aplicables.
- Latencia y throughput estimados: no disponibles. La model card destaca que la decisión se resuelve en un único forward pass, lo que en principio reduce la latencia frente a generación autorregresiva, pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | DI Text (0.3) | MADI₆ | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| VLX-Decide-1.0-27B | 26,09B | Decisión multimodal, single-pass | 75,1 | 85,9 | omai-1.0 | Hugging Face (omlab) |
| VLX-Decide-1.0-2B | 2B | Decisión multimodal, single-pass | 64,5 | 80,4 | no disponible | Hugging Face (omlab) |
| D3-ultra | 27B | Decisión | 71,6 | 71,2 | no disponible | no disponible |
| Perplexity Decider v1.3 | 27B | Decisión | 69,7 | 66,1 | no disponible | no disponible |
| StartLux-Decision-v1.1-27B-Instant | 27B | Decisión | 72,9 | 65,0 | no disponible | no disponible |
| karpo-decision-31B | 31B | Decisión | 75,0 | 55,5 | no disponible | no disponible |
| Gemini 3.8 Flash (API, reasoning) | — | LLM multimodal con razonamiento | — | 70,4 | propietaria | API |

La comparativa se limita a los datos publicados en la model card; las licencias y la disponibilidad de los modelos de terceros no están detalladas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible.
- Riesgo de alucinación: el modelo no genera texto libre, por lo que el modo de fallo típico no es la alucinación textual sino una distribución de probabilidad mal calibrada o la selección de un candidato incorrecto cuando el conjunto de candidatos no contiene la respuesta correcta. La model card no detalla el comportamiento fuera de distribución.
- Limitaciones de contexto o idioma: la longitud de contexto no está disponible y no se especifican idiomas soportados. Las capacidades de conocimiento y razonamiento (64,2) y de artes y gusto humano (68,2) son las más bajas del desglose, lo que sugiere menor fiabilidad en tareas que requieren conocimiento factual o juicio estético.
- Restricciones de licencia: la licencia es `omai-1.0`, etiquetada como "other" en el Hub. No se detallan en la información proporcionada los términos de uso comercial; es necesario consultar el fichero LICENSE del repositorio antes de desplegarlo en producción.
- Caveats para producción: el modelo está diseñado exclusivamente para selección sobre un conjunto finito de candidatos; no sirve como generador de texto. El tamaño del repositorio (104,4 GB) implica requisitos de almacenamiento y ancho de banda considerables. No se documentan cuantizaciones oficiales, lo que dificulta el despliegue en hardware limitado. La evaluación de baselines de API en MADI₆ se realizó con 8 fotogramas por vídeo y con bloqueos de filtros de contenido en dos de los modelos, lo que introduce asimetrías metodológicas a tener en cuenta al interpretar la comparativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/omlab/VLX-Decide-1.0-27B
- Licencia: https://huggingface.co/omlab/VLX-Decide-1.0-27B/blob/main/LICENSE
- Paper (arXiv:2612.11416): https://arxiv.org/abs/2612.11416
- Página de proyecto (GitHub): https://github.com/om-ai-lab/VLX-Decide
- Modelo hermano VLX-Decide-1.0-2B: https://huggingface.co/omlab/VLX-Decide-1.0-2B
- Plataforma VLX: https://platform.om-ai.com
- Organización OmAI Lab: https://huggingface.co/omlab
