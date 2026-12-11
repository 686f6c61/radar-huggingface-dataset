# paopao-ai/VLX-Decide-1.0-27B

## Resumen

VLX-Decide-1.0-27B es un modelo de decisión multimodal de 26.085.330.160 parámetros (aproximadamente 26,09B) desarrollado por OmAI Lab. A diferencia de los modelos generativos convencionales, no produce texto autoregresivo: recibe una observación multimodal (texto, JSON estructurado, imágenes o vídeo), una instrucción y un conjunto finito de candidatos, y devuelve en un único forward pass una distribución de probabilidad calibrada sobre esos candidatos. Cada candidato conserva un identificador estable que enlaza su puntuación con la opción original, la caja delimitadora, el punto, el elemento de interfaz gráfica, el segmento de vídeo o la trayectoria de robot correspondiente.

El modelo se enmarca en la categoría que el autor denomina "System One": decisiones rápidas y tipadas (selección, verificación binaria y evaluación ordinal) en lugar de razonamiento extendido. Soporta hasta 255 candidatos por consulta y unifica la interfaz de candidatos mediante tres modalidades de representación: texto (coordenadas, marcas temporales, waypoints), marcas visuales superpuestas sobre imágenes o fotogramas y recortes o clips en línea.

Su relevancia actual radica en que ataca un cuello de botella práctico de los agentes multimodales: convertir observaciones complejas en elecciones discretas y calibradas sin el coste y la fragilidad del parseo de texto libre. Según la model card, lidera los 29 baselines comparados en MADI₆ con 85,9 puntos y obtiene 75,1 en Decision Index Public Text 0.3. La información pública disponible no detalla la composición del dataset de entrenamiento ni los idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con cabecera Mixture of Readouts (MoR) para decisión tipada; detalles completos en arXiv:2612.11416 |
| Parametros totales | 26.085.330.160 (aprox. 26,09B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | omai-1.0 (license: other; enlace a LICENSE en el repo de omlab) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura se describe como un pipeline de cuatro etapas en un único forward pass que va de las entradas de decisión multimodal a probabilidades calibradas y a identificadores de candidato resueltos. El componente diferencial es Mixture of Readouts (MoR), que combina una lectura de código de respuesta en FP32 a partir del estado final del prompt con una lectura de candidato con compuerta que compara directamente el estado de la consulta con la representación del último token de cada candidato (m = 256). En un estudio controlado con tres semillas, MoR mejora la precisión global en dominio en +1,0 puntos, la precisión en preguntas con 10 o más candidatos en +4,1 puntos y la consistencia ante inversión del orden de candidatos del 88,7% al 90,9%.

La interfaz de candidatos desacopla la modalidad de la observación del dominio del candidato, admitiendo representaciones de texto, marcas visuales y media en línea. La model card no especifica el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon RLHF o DPO. Sí indica que los ítems de MADI proceden estrictamente de particiones de evaluación, con todos los ficheros de imagen y vídeo compartidos eliminados del entrenamiento, la selección de checkpoint y el RSI.

## Capacidades

- Decisión tipada en un solo forward pass sobre hasta 255 candidatos por pregunta, en tres modos: selección (`choice`), verificación binaria (`noul`) y evaluación ordinal (`score`), con probabilidades calibradas y sin parseo de texto libre.
- Procesamiento multimodal de observaciones: texto, JSON estructurado, imágenes y vídeo.
- Representación de candidatos en tres formatos: texto (coordenadas, marcas temporales, waypoints), marcas visuales superpuestas y media en línea (recortes y clips).
- Grounding referencial y espacial: selección de cajas delimitadoras, puntos y elementos de interfaz gráfica.
- Comprensión temporal y de acción: segmentos de vídeo, estados y trayectorias de robot.
- Percepción y conteo, según la desagregación de capacidades de MADI.
- Clasificación zero-shot (pipeline declarado en Hugging Face).
- Integración con agentes: el modelo está etiquetado como `agent` y orientado a entornos digitales y físicos.
- No se documenta soporte de tool calling ni de generación de texto libre; la salida es una distribución sobre candidatos.

## Casos de uso

- Agentes de interfaz gráfica: dado un pantallazo y una instrucción, el modelo puntúa los elementos de la GUI candidatos y devuelve la probabilidad de cada uno, lo que permite seleccionar el control correcto sin parsear texto generado.
- Automatización de escritorio y RPA: verificación binaria de si un estado de pantalla cumple una condición antes de ejecutar un paso, con probabilidad calibrada para decidir si se requiere revisión humana.
- Robótica y manipulación: puntuación de waypoints y trayectorias candidatas a partir de observaciones visuales y de estado, eligiendo la acción más probable en un único paso.
- Análisis de vídeo: localización de segmentos temporales relevantes y evaluación ordinal de acciones o estados en fotogramas y clips.
- Grounding visual en pipelines de datos: selección de la caja delimitadora o región correcta entre candidatos generados por un detector previo, con identificadores estables para trazar la decisión.
- Enrutado y clasificación zero-shot en producción: asignación de una consulta o documento a una de hasta 255 categorías con distribución de probabilidad, útil para triaje y enrutado de tickets.
- Evaluación de calidad y preferencias: uso del modo `score` para ordenar candidatos según criterios ordinales en tareas de anotación asistida.

## Benchmarks y rendimiento

Puntuaciones normalizadas por azar en escala 0-100 (mayor es mejor). Los baselines de Decision Index textual proceden del leaderboard del 4 de noviembre de 2026; los baselines de API recibieron 8 fotogramas muestreados por vídeo como imágenes.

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
| **VLX-Decide-1.0-27B** | **27B** | **75,1** | **85,9** |

Desglose por capacidad (Decision Index textual y las seis capacidades de MADI, 4.400 ítems):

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
| Comprensión de acción y estado | 75,1 | 83,0 |
| Movimiento y trayectorias | (truncado en la información disponible) | (truncado) |

Según la model card, el modelo supera al mejor baseline (D3-ultra, 71,2) en MADI₆ por 14,7 puntos y a Gemini 3.8 Flash (70,4) por 15,5 puntos. El agregado MADI de 7 capacidades es 84,3.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa por tamaño, con pesos en FP16 (52,2 GB de repo) harían falta del orden de 55-60 GB de VRAM; en BF16 similar. Las cifras exactas dependen de la implementación y no están documentadas.
- GPU recomendadas: no disponible. Por tamaño, un modelo de ~26B en precisión completa requiere GPU de centro de datos (A100 80 GB, H100 80 GB) o varias GPU.
- ¿Cabe en GPU de consumo? No hay datos oficiales. En FP16 no cabría en una RTX 4090 (24 GB); solo sería viable con cuantización agresiva, para la que no se documentan formatos.
- Opciones de despliegue: la librería declarada es transformers; no se confirma soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles. El diseño de un único forward pass sugiere menor latencia que la generación autoregresiva, pero no se publican medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | DI Text (0.3) | MADI₆ | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| VLX-Decide-1.0-27B | ~26,09B | no disponible | 75,1 | 85,9 | omai-1.0 | Hugging Face (transformers) |
| D3-ultra | 27B | no disponible | 71,6 | 71,2 | no disponible | baseline del paper |
| Perplexity Decider v1.3 | 27B | no disponible | 69,7 | 66,1 | no disponible | baseline del paper |
| karpo-decision-31B | 31B | no disponible | 75,0 | 55,5 | no disponible | baseline del paper |
| VLX-Decide-1.0-2B | 2B | no disponible | 64,5 | 80,4 | omai-1.0 | Hugging Face |

## Limitaciones y advertencias

- El modelo no genera texto: su salida es una distribución sobre candidatos suministrados. No es adecuado para tareas de generación libre, resumen o diálogo abierto.
- Sesgos conocidos: no documentados en la información disponible. Al entrenarse sobre datasets de decisión, puede heredar sesgos de las anotaciones y de la distribución de candidatos.
- Riesgo de alucinación: no aplica en el sentido generativo, pero las probabilidades pueden estar mal calibradas fuera de la distribución de entrenamiento; conviene validar la calibración en el dominio propio.
- Límites de idioma y contexto: no se especifican idiomas soportados ni longitud de contexto, lo que impide garantizar cobertura multilingüe o entradas largas.
- Restricciones de licencia: la licencia omai-1.0 (license: other) debe revisarse antes de uso comercial; no se detallan aquí sus términos.
- Los benchmarks provienen de la propia model card y del paper del autor; no hay evaluación independiente publicada en la información disponible.
- El modelo tiene 0 descargas y 0 likes en Hugging Face, lo que indica ausencia de validación por la comunidad.
- Los resultados de MADI y Decision Index son específicos de esos conjuntos; no deben extrapolarse a otros dominios sin evaluación propia.

## Enlaces

- Hugging Face: https://huggingface.co/paopao-ai/VLX-Decide-1.0-27B
- Paper: https://arxiv.org/abs/2612.11416
- Página del proyecto en GitHub: https://github.com/om-ai-lab/VLX-Decide
- Modelo 2B de la familia: https://huggingface.co/omlab/VLX-Decide-1.0-2B
- Plataforma VLX: https://platform.om-ai.com
- Licencia: https://huggingface.co/omlab/VLX-Decide-1.0-27B/blob/main/LICENSE
- Figura de arquitectura: https://raw.githubusercontent.com/om-ai-lab/VLX-Decide/main/assets/figures/vlx-decide-overview.png
