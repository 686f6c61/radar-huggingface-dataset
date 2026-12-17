# wgfr/VLX-Decide-1.0-2B

## Resumen

VLX-Decide-1.0-2B es un modelo de decisión compacto de 2.213 millones de parámetros (2,21B) desarrollado por OmAI Lab (publicado en el Hub bajo el espacio `wgfr`). Su propósito no es generar texto libre, sino resolver decisiones tipadas sobre un conjunto finito de candidatos: dado un contexto multimodal (texto, JSON estructurado, imágenes o vídeo), una instrucción y hasta 255 opciones, devuelve una distribución de probabilidad calibrada sobre esas opciones en un único pase forward, sin decodificación autorregresiva.

Se enmarca en la categoría de modelos "System One", orientados a decisión rápida y acotada para agentes digitales y físicos (interfaces gráficas, robótica, vídeo, selección de elementos). Su relevancia radica en que sustituye el parseo frágil de salidas generativas por identificadores estables y puntuaciones calibradas, y en que, con solo 2B de parámetros, supera en el benchmark MADI₆ (80,4) a líneas base de 27B y 31B como D3-ultra (71,2) o karpo-decision-31B (55,5).

La arquitectura se apoya en una innovación propia, Mixture of Readouts (MoR), y en un ciclo de entrenamiento de mejora recursiva (RSI). El modelo se publica con licencia `omai-1.0` (marcada como "other" en el Hub) y en formato safetensors con código personalizado (`custom_code`), orientado a `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con Mixture of Readouts (MoR); familia `vlx_decide` (código personalizado) |
| Parametros totales | 2.213.241.664 (2,21B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | omai-1.0 (`license: other`, enlace a LICENSE en el repo de omlab) |
| Formato de pesos | safetensors (tamaño del repo: 4,4 GB) |

Otros metadatos del Hub: pipeline `zero-shot-classification`, librería `transformers`, etiquetas `decision-model`, `system-one`, `multimodal`, `agent`, `feature-extraction`, referencia `arxiv:2612.11416`, región `us`. Descargas y likes: 0 en el momento de la consulta. Fecha de creación y actualización: 2026-12-17.

## Arquitectura y entrenamiento

VLX-Decide-1.0-2B es un modelo de decisión de un solo pase forward con una interfaz unificada de candidatos multimodales. La observación (texto, JSON estructurado, imágenes o vídeo) se desacopla del dominio del candidato, que puede renderizarse como `text` (coordenadas, marcas temporales, waypoints), `marks` (superposiciones visuales dibujadas sobre imágenes o fotogramas) o `media` (recortes y clips en línea). Cada candidato conserva un identificador estable que enlaza su puntuación con la opción original, caja delimitadora, punto, elemento de GUI, segmento de vídeo o trayectoria de robot.

Soporta tres tipos nativos de decisión: selección (`choice`), verificación binaria (`noul`) y evaluación ordinal (`score`), con hasta 255 candidatos por pregunta. La pieza técnica destacada es Mixture of Readouts (MoR), que combina una lectura de código de respuesta en FP32 desde el estado final del prompt con una lectura de candidato con compuerta que empareja el estado de la consulta contra la representación del último token de cada candidato (`m = 256`). En un estudio controlado con tres semillas, MoR mejora la precisión global en dominio +1,0 puntos, la precisión en preguntas con 10 o más candidatos +4,1 puntos, y la consistencia ante inversión del orden de candidatos de 88,7% a 90,9%.

El entrenamiento se realizó mediante Recursive Self-Improvement (RSI): evaluación en bucle cerrado, atribución de fallos, actualizaciones dirigidas de la receta y validación comparativa, lo que elevó al modelo de 35,3 a 64,5 en Decision Index Public Text 0.3. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Decisión tipada en un único pase forward: selección (`choice`), verificación binaria (`noul`) y evaluación ordinal (`score`), con hasta 255 candidatos por pregunta.
- Salida calibrada: distribución de probabilidad sobre los candidatos suministrados, sin generación autorregresiva ni errores de parseo de texto libre.
- Interfaz multimodal unificada: texto, JSON estructurado, imágenes y vídeo como observación; candidatos en modalidades `text`, `marks` y `media`.
- Identificadores estables de candidato que enlazan la puntuación con cajas delimitadoras, puntos, elementos de GUI, segmentos de vídeo o trayectorias de robot.
- Capacidades de percepción y conteo, grounding referencial, inteligencia espacial, inteligencia temporal y comprensión de acción y estado (según el desglose de MADI₆).
- Decisiones generales de conocimiento, razonamiento, comprensión del lenguaje, recuperación y clasificación, herramientas y automatización, y gusto humano.
- Orientado a agentes: selección de acciones, elementos de interfaz y waypoints en entornos digitales y físicos.
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada.
- Capacidades multilingües: no disponible.
- Modo de razonamiento extendido o "thinking": no disponible.

## Casos de uso

- Automatización de agentes de interfaz gráfica (GUI): el modelo recibe una captura de pantalla y una lista de elementos candidatos (botones, campos, enlaces) y devuelve la probabilidad de cada uno en un solo pase, lo que permite seleccionar el elemento correcto sin parsear texto generado y con identificadores estables que enlazan con el DOM o la caja delimitadora.
- Robótica y planificación de trayectorias: dados waypoints o trayectorias candidatas y una observación visual, el modelo puntúa cada opción (tipo `choice` o `score`) para elegir la acción siguiente; su capacidad de inteligencia espacial (65,9 en MADI₆) lo hace adecuado para selección de puntos y trayectorias.
- Análisis de vídeo para agentes: con segmentos de vídeo como candidatos (`media`) y fotogramas como observación, el modelo selecciona el segmento relevante o verifica una condición binaria (`noul`), con una puntuación de inteligencia temporal de 70,6.
- Verificación binaria en pipelines de control de calidad: el tipo `noul` permite comprobar si una imagen o un estado cumple una condición (por ejemplo, si un componente está correctamente renderizado) con una probabilidad calibrada, útil como filtro previo a revisión humana.
- Clasificación zero-shot de opciones estructuradas: con el pipeline `zero-shot-classification`, el modelo puede asignar una distribución sobre etiquetas definidas en tiempo de inferencia para enrutamiento de tickets, categorización de documentos o selección de herramientas, sin reentrenamiento.
- Evaluación ordinal de calidad: el tipo `score` permite ordenar candidatos (por ejemplo, variantes de una respuesta o de un diseño) con una escala ordinal, aprovechando la consistencia ante inversión de orden (90,9%).
- Enrutamiento de decisiones en sistemas multiagente: al devolver una distribución calibrada sobre hasta 255 opciones, el modelo puede actuar como "System One" que preselecciona un subconjunto de acciones o candidatos antes de que un modelo mayor realice el razonamiento profundo.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden a Decision Index Public Text 0.3 y MADI₆ (4.400 decisiones retenidas de imagen y vídeo en 6 capacidades), con puntuaciones normalizadas por azar en escala 0-100 (mayor es mejor).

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

Desglose por capacidad (VLX-Decide-1.0-2B frente a VLX-Decide-1.0-27B):

| Capacidad | 2B | 27B |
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

Notas de evaluación recogidas en la model card: las puntuaciones de Decision Index de las líneas base proceden del leaderboard del 4 de noviembre de 2026; las líneas base de API recibieron 8 fotogramas muestreados por vídeo como imágenes; los filtros de contenido del proveedor bloquearon 25 ítems para Gemini Decision 1 y 5 para GPT-6 Luna Decisions. El desglose de MADI₆ se corta en la información disponible tras "Motion and tra…", por lo que la última capacidad no se incluye. La model card remite a las tablas 3 y 4 de arXiv:2612.11416 para los 29 baselines completos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa basada en el tamaño de pesos (2,21B parámetros, repo de 4,4 GB en safetensors), la inferencia en FP16/BF16 requeriría del orden de 4,4-5 GB de VRAM más el coste de los codificadores multimodales, y en cuantizaciones de 8 o 4 bits bajaría a rangos de 2-3 GB; estos valores son estimaciones no confirmadas por el autor.
- GPU recomendadas: no disponible. Por tamaño, cabría esperar ejecución en GPU de consumo con 8 GB o más en FP16 y en GPU con 4-6 GB en cuantización, pero no hay datos oficiales.
- ¿Cabe en consumer GPU?: no confirmado; el tamaño de pesos es compatible con GPU de consumo modernas en cuantización, pero la información disponible no lo verifica.
- Opciones de despliegue: `transformers` con `custom_code` (requiere `trust_remote_code=True`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible. La model card destaca que la decisión se resuelve en un único pase forward sin generación autorregresiva, lo que reduce la latencia frente a enfoques generativos, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Tamano | DI Text (0.3) | MADI₆ | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| VLX-Decide-1.0-2B | 2B | 64,5 | 80,4 | omai-1.0 | Hugging Face (`wgfr/VLX-Decide-1.0-2B`) |
| LiquidAI d1-2B | 2B | 51,1 | 54,2 | no disponible | Hugging Face / API |
| D3-nano | 2B | 42,2 | 50,6 | no disponible | no disponible |
| D3-mini | 4B | 54,9 | 62,1 | no disponible | no disponible |
| D3-ultra | 27B | 71,6 | 71,2 | no disponible | no disponible |
| karpo-decision-31B | 31B | 75,0 | 55,5 | no disponible | no disponible |
| VLX-Decide-1.0-27B | 27B | 75,1 | 85,9 | omai-1.0 | Hugging Face (`omlab/VLX-Decide-1.0-27B`) |

Frente a los modelos de su mismo tamaño (2B), VLX-Decide-1.0-2B obtiene +13,4 puntos sobre LiquidAI d1-2B en DI Text y +26,2 en MADI₆. Frente a modelos de 27B-31B, supera a todos en MADI₆ (80,4 frente a 71,2 de D3-ultra) pero queda por debajo en DI Text (64,5 frente a 75,0 de karpo-decision-31B y 75,1 de VLX-Decide-1.0-27B).

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. No se documentan sesgos específicos en la información proporcionada.
- Riesgo de alucinación: el modelo no genera texto libre, por lo que el riesgo de alucinación textual es bajo; sin embargo, las puntuaciones de probabilidad pueden estar mal calibradas en dominios fuera de distribución y no se publican métricas de calibración (ECE, Brier) en la información disponible.
- Limitaciones de contexto: la longitud de contexto no está disponible; el modelo está diseñado para hasta 255 candidatos por pregunta, y su rendimiento en conocimiento y razonamiento es notablemente inferior al de su variante de 27B (41,6 frente a 64,2).
- Idiomas: no se especifican idiomas soportados; no hay evidencia de cobertura multilingüe.
- Restricciones de licencia: licencia `omai-1.0` (marcada como "other" en el Hub). No se detallan los términos de uso comercial en la información disponible; es imprescindible revisar el archivo LICENSE enlazado antes de usarlo en producción.
- Requiere `trust_remote_code=True` por el uso de código personalizado (`custom_code`), lo que implica ejecutar código del autor en el entorno de inferencia.
- Procedencia: el repositorio está publicado bajo el espacio `wgfr` mientras que la model card y la licencia apuntan a `omlab`; conviene verificar la autoría y la integridad de los pesos antes de desplegar.
- Madurez: 0 descargas y 0 likes en el Hub en el momento de la consulta, y fecha de creación reciente (2026-12-17); no hay evidencia de uso en producción ni de validación independiente.
- Despliegue: no se documentan integraciones con motores de inferencia estándar (vLLM, llama.cpp, Ollama, TGI) ni requisitos de hardware, lo que dificulta la planificación de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wgfr/VLX-Decide-1.0-2B
- Variante de 27B: https://huggingface.co/omlab/VLX-Decide-1.0-27B
- Licencia: https://huggingface.co/omlab/VLX-Decide-1.0-2B/blob/main/LICENSE
- Paper (arXiv:2612.11416): https://arxiv.org/abs/2612.11416
- Página del proyecto en GitHub: https://github.com/om-ai-lab/VLX-Decide
- Figura de arquitectura: https://raw.githubusercontent.com/om-ai-lab/VLX-Decide/main/assets/figures/vlx-decide-overview.png
- Plataforma VLX: https://platform.om-ai.com
- Organización OmAI Lab en Hugging Face: https://huggingface.co/omlab
