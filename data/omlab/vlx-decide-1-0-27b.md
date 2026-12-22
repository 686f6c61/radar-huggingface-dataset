# omlab/VLX-Decide-1.0-27B

## Resumen

VLX-Decide-1.0-27B es un modelo de decisión de 26.085.330.160 parámetros (unos 26,09 B) desarrollado por OmAI Lab, diseñado para agentes multimodales en entornos digitales y físicos. Su particularidad es que no genera texto de forma autorregresiva: recibe una observación multimodal (texto, JSON estructurado, imágenes o vídeo), una instrucción y un conjunto finito de candidatos, y devuelve en una única pasada hacia delante una distribución de probabilidades calibrada sobre esos candidatos, con identificadores estables que enlazan cada puntuación con la opción, caja delimitadora, punto, elemento de interfaz, segmento de vídeo o trayectoria robótica original.

El modelo se presenta como un sistema de "System One" (decisión rápida, sin cadena de razonamiento explícita) y se publica bajo licencia omai-1.0, con código personalizado (`custom_code`) y pesos en safetensors. Su relevancia actual radica en que propone una interfaz unificada para tareas de selección, verificación binaria y evaluación ordinal con hasta 255 candidatos por pregunta, evitando el coste y la fragilidad del parseo de texto libre en pipelines de agentes.

Según la model card, el modelo lidera las 29 líneas base comparadas en el benchmark MADI, con 85,9 en MADI₆ y 75,1 en Decision Index Public Text 0.3, por delante de modelos de 27 B y 31 B de otros laboratorios y de APIs comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con Mixture of Readouts (MoR); detalles completos no disponibles |
| Parametros totales | 26.085.330.160 (26,09 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | omai-1.0 (license: other) |
| Formato de pesos | safetensors (librería transformers, custom_code) |
| Pipeline declarado | zero-shot-classification |
| Tamaño del repositorio | 104,4 GB |
| Modalidades de entrada | Texto, JSON estructurado, imágenes, vídeo |
| Candidatos por consulta | Hasta 255 |
| Tipo de salida | Distribución de probabilidad calibrada sobre candidatos (sin generación autorregresiva) |

## Arquitectura y entrenamiento

La arquitectura se describe como un pipeline de cuatro etapas en una sola pasada hacia delante, con una innovación central denominada Mixture of Readouts (MoR). MoR combina una lectura de código de respuesta en FP32 procedente del estado final del prompt con una lectura de candidato con compuerta que compara el estado de la consulta directamente contra la representación del último token de cada candidato (con `m = 256`). En un estudio controlado con tres semillas, MoR mejora la precisión global en dominio en +1,0 puntos, la precisión en preguntas con 10 o más candidatos en +4,1 puntos y la consistencia ante inversión del orden de candidatos del 88,7 % al 90,9 %.

La interfaz de candidatos es multimodal y desacopla la modalidad de la observación del dominio del candidato: admite renderizados de tipo `text` (coordenadas, marcas de tiempo y puntos de ruta estructurados), `marks` (superposiciones visuales dibujadas sobre imágenes o fotogramas) y `media` (recortes o clips incrustados). El modelo soporta tres tipos de decisión: selección (`choice`), verificación binaria (`noul`) y evaluación ordinal (`score`).

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. La model card menciona que los ítems de MADI proceden estrictamente de particiones de evaluación con todos los ficheros de imagen y vídeo compartidos eliminados del entrenamiento, la selección de checkpoints y el RSI, lo que indica que hubo un proceso de entrenamiento y selección con separación estricta de datos, pero sin más detalles públicos.

## Capacidades

- Decisión tipada en una sola pasada: selección entre hasta 255 candidatos, verificación binaria y evaluación ordinal, con probabilidades calibradas.
- Interfaz multimodal unificada: acepta texto, JSON estructurado, imágenes y vídeo como observación, y candidatos en forma de texto, marcas visuales o medios incrustados.
- Grounding referencial: enlaza cada puntuación con cajas delimitadoras, puntos, elementos de interfaz, segmentos de vídeo o trayectorias robóticas mediante identificadores estables.
- Percepción y conteo, inteligencia espacial y temporal, y comprensión de acciones y estados (según el desglose de capacidades de MADI).
- Comprensión de herramientas y automatización (puntuación de 88,9 en la categoría "Tools and automation" de Decision Index).
- Uso en agentes multimodales en entornos digitales (interfaces gráficas) y físicos (robótica, vídeo).
- Capacidad multilingüe: no disponible.
- Modo de razonamiento explícito, visión generativa o audio: no disponible.

## Casos de uso

- Automatización de interfaces gráficas: el modelo recibe una captura de pantalla y una lista de elementos candidatos (botones, campos, enlaces) y devuelve la probabilidad de cada uno en una sola pasada, lo que permite a un agente elegir la acción siguiente sin generar texto ni parsear respuestas.
- Selección de fotogramas en vídeo: dado un clip y varios segmentos candidatos con marcas de tiempo, el modelo puntúa cada segmento para tareas de recuperación temporal o detección de eventos, con identificadores estables que enlazan la puntuación con el intervalo original.
- Verificación binaria en pipelines de control de calidad: con la modalidad `noul`, el modelo evalúa si una imagen o un documento cumple una condición dada, útil para filtrado automático en producción.
- Enrutado y clasificación de consultas: el pipeline declarado es `zero-shot-classification`, por lo que puede asignar una consulta a una de hasta 255 etiquetas candidatas con probabilidad calibrada, sin necesidad de ajuste fino.
- Robótica y planificación de trayectorias: los candidatos pueden ser puntos de ruta o trayectorias codificadas como texto estructurado, y el modelo devuelve la distribución sobre las trayectorias propuestas en una sola pasada, adecuado para bucles de control con requisitos de latencia.
- Evaluación ordinal de calidad: con el tipo `score`, el modelo asigna puntuaciones ordinales a candidatos (por ejemplo, valorar la calidad de varias respuestas o imágenes), lo que sirve para ranking y selección en sistemas de recomendación.
- Agentes multimodales multi-paso: al devolver probabilidades calibradas y no texto libre, se integra en bucles de agente donde la decisión se toma por umbral o por muestreo, reduciendo fallos de parseo.

## Benchmarks y rendimiento

Los resultados publicados en la model card usan puntuaciones normalizadas respecto al azar en una escala de 0 a 100 (mayor es mejor). Las puntuaciones de Decision Index de las líneas base de texto proceden del leaderboard del 4 de noviembre de 2026.

| Modelo | Tamaño | DI Text (0.3) | MADI₆ |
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
| **VLX-Decide-1.0-27B** | **27B** | **75,1** | **85,9** |

Desglose por capacidad (Decision Index Public Text 0.3 y las seis capacidades de MADI, 4.400 ítems):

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
| Movimiento y trayectorias | no disponible (dato truncado en la model card) | no disponible |

Advertencias metodológicas de la propia model card: las líneas base de API recibieron 8 fotogramas muestreados por vídeo como imágenes, y los filtros de contenido del proveedor bloquearon 25 ítems para Gemini Decision 1 y 5 ítems para GPT-6 Luna Decisions. El agregado MADI de 7 capacidades se sitúa en 84,3.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 26,09 B de parámetros, en FP16/BF16 se necesitan aproximadamente 52 GB solo para pesos, más el estado de activaciones y la caché; en cuantización de 8 bits rondaría 26 GB y en 4 bits unos 13-15 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: no disponible. Por tamaño, encajaría en A100 80 GB, H100 80 GB o varias GPU con tensor parallelism; en consumer GPU solo cabría con cuantización agresiva, y no hay datos oficiales al respecto.
- Opciones de despliegue: la model card declara `transformers` con `custom_code` y `safetensors`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el modelo no es autorregresivo, por lo que los motores de inferencia de texto estándar podrían no ser aplicables sin adaptación.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | DI Text (0.3) | MADI₆ | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| VLX-Decide-1.0-27B | 26,09 B | No disponible | 75,1 | 85,9 | omai-1.0 | Hugging Face (transformers, custom_code) |
| D3-ultra | 27 B | No disponible | 71,6 | 71,2 | No disponible | No disponible |
| StartLux-Decision-v1.1-27B-Instant | 27 B | No disponible | 72,9 | 65,0 | No disponible | No disponible |
| Perplexity Decider v1.3 | 27 B | No disponible | 69,7 | 66,1 | No disponible | No disponible |
| karpo-decision-31B | 31 B | No disponible | 75,0 | 55,5 | No disponible | No disponible |
| VLX-Decide-1.0-2B | 2 B | No disponible | 64,5 | 80,4 | omai-1.0 | Hugging Face |

Frente a los modelos de 27 B y 31 B de la comparativa, VLX-Decide-1.0-27B obtiene la mejor puntuación en MADI₆ (85,9 frente a 71,2 del siguiente) y empata prácticamente en DI Text con karpo-decision-31B (75,1 frente a 75,0), con la mitad de tamaño que este último. La versión de 2 B del mismo laboratorio es una alternativa mucho más ligera que mantiene un MADI₆ alto (80,4) pero cae en DI Text (64,5).

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: el modelo no genera texto libre, sino distribuciones sobre candidatos; el riesgo se traslada a la calibración de las probabilidades, que puede degradarse fuera de dominio o con candidatos poco representados.
- Limitaciones de contexto e idioma: ni la longitud de contexto ni los idiomas soportados están documentados en la model card.
- Restricciones de licencia: la licencia es omai-1.0 (`license: other`), con enlace al fichero LICENSE en el repositorio; no se detallan en la información disponible las condiciones de uso comercial, por lo que deben revisarse antes de desplegar en producción.
- Requiere `custom_code` en `transformers`, lo que implica confiar en código remoto del autor y complica la integración con motores de inferencia estándar.
- El repositorio ocupa 104,4 GB, muy por encima de los ~52 GB que ocuparían los pesos en FP16, lo que sugiere la presencia de artefactos adicionales no detallados.
- Las puntuaciones de MADI₆ se obtuvieron en condiciones de evaluación en distribución respecto a los datasets de origen, según la model card; el rendimiento fuera de esas distribuciones no está documentado.
- El desglose por capacidad está truncado en la información disponible (la categoría de movimiento y trayectorias aparece incompleta).

## Enlaces

- Hugging Face: https://huggingface.co/omlab/VLX-Decide-1.0-27B
- Licencia: https://huggingface.co/omlab/VLX-Decide-1.0-27B/blob/main/LICENSE
- Paper (arXiv:2612.11416): https://arxiv.org/abs/2612.11416
- Página del proyecto (GitHub): https://github.com/om-ai-lab/VLX-Decide
- Figura de arquitectura: https://raw.githubusercontent.com/om-ai-lab/VLX-Decide/main/assets/figures/vlx-decide-overview.png
- Versión de 2 B: https://huggingface.co/omlab/VLX-Decide-1.0-2B
- Plataforma VLX: https://platform.om-ai.com
- Perfil del autor: https://huggingface.co/omlab
