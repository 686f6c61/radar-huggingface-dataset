# omlab/VLX-Decide-1.0-2B

## Resumen

VLX-Decide-1.0-2B es un modelo compacto de decision de 2.213 millones de parametros desarrollado por OmAI Lab, disenado como un "System One" para agentes multimodales que operan en entornos digitales y fisicos. A diferencia de los modelos generativos convencionales, no produce texto autoregresivo: dada una observacion multimodal (texto, JSON estructurado, imagenes o video), una instruccion y un conjunto finito de candidatos, devuelve una distribucion de probabilidad calibrada sobre esos candidatos en un unico forward pass. Cada candidato conserva un identificador estable que enlaza su puntuacion con la opcion original, bounding box, punto, elemento de GUI, segmento de video o trayectoria de robot.

El modelo aborda un problema concreto de los pipelines de agentes: la seleccion entre alternativas discretas (que elemento pulsar, que region recortar, que accion ejecutar) suele resolverse mediante generacion de texto libre y parseo posterior, lo que introduce errores de formato y falta de calibracion. VLX-Decide sustituye ese esquema por una clasificacion tipada de hasta 255 candidatos por pregunta en tres modalidades nativas: seleccion (`choice`), verificacion binaria (`noul`) y evaluacion ordinal (`score`).

Su relevancia actual radica en que, con solo 2B parametros, supera a lineas base de 27B y 31B en decisiones multimodales fundamentadas: obtiene 80.4 en MADI₆ frente a los 71.2 del mejor modelo de 27B (`D3-ultra`), una diferencia de +9.2 puntos. Incorpora ademas una innovacion de lectura (Mixture of Readouts) y un proceso de entrenamiento en bucle cerrado (Recursive Self-Improvement) que lo llevo de 35.3 a 64.5 en el Decision Index Public Text 0.3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con cabecera de decision tipada y Mixture of Readouts (MoR); codigo personalizado (`vlx_decide`) |
| Parametros totales | 2.213.241.664 (2,21B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors, presumiblemente BF16/FP32; tamano del repo 8,9 GB) |
| Idiomas soportados | No disponible |
| Licencia | omai-1.0 (licencia propia, categoria "other") |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura parte de un transformer multimodal que procesa la observacion (texto, JSON, imagenes o video) junto con la instruccion y los candidatos en un unico forward pass de cuatro etapas. La innovacion central es Mixture of Readouts (MoR), que combina una lectura FP32 del codigo de respuesta derivada del estado final del prompt con una lectura de candidato con compuerta que compara directamente el estado de la consulta con la representacion del ultimo token de cada candidato (dimension `m = 256`). Segun el estudio controlado de tres semillas del autor, MoR mejora la precision global en dominio en +1,0 punto, la precision en preguntas con 10 o mas candidatos en +4,1 puntos y la consistencia ante reversion del orden de candidatos del 88,7% al 90,9%.

La interfaz de candidatos es unificada y desacopla la modalidad de observacion del dominio del candidato, admitiendo renderizados `text` (coordenadas, timestamps o waypoints estructurados), `marks` (superposiciones visuales sobre imagenes o fotogramas) y `media` (recortes o clips en linea). El entrenamiento se realizo mediante Recursive Self-Improvement (RSI), un bucle cerrado de evaluacion, atribucion de fallos, actualizacion dirigida de recetas y validacion comparativa, que elevo la puntuacion del modelo de 35.3 a 64.5 en el Decision Index Public Text 0.3. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Decision tipada en un solo forward pass: seleccion (`choice`), verificacion binaria (`noul`) y evaluacion ordinal (`score`) sobre hasta 255 candidatos por pregunta.
- Salida de probabilidades calibradas con identificadores estables vinculados a cada candidato original.
- Procesamiento multimodal de entrada: texto, JSON estructurado, imagenes y video.
- Decisiones fundamentadas en percepcion y conteo, grounding referencial, inteligencia espacial, inteligencia temporal, comprension de accion y estado, y movimiento.
- Decisiones generales de conocimiento, razonamiento, comprension del lenguaje, recuperacion y clasificacion, herramientas y automatizacion, y gusto artistico.
- Soporte de agentes: seleccion de elementos de GUI, regiones de recorte, segmentos de video y trayectorias de robot.
- Integracion con `transformers` mediante codigo personalizado (`trust_remote_code`).
- No se documentan capacidades de generacion de texto libre, tool calling generativo ni modo thinking.

## Casos de uso

- Automatizacion de interfaces graficas: dado un screenshot y una instruccion, el modelo puntua cada elemento de la GUI candidato y devuelve el identificador del que debe pulsarse, evitando el parseo de texto libre en pipelines de agentes de navegacion.
- Grounding referencial en vision por computador: con una imagen y una descripcion, selecciona el bounding box o punto correcto entre los candidatos suministrados, util en anotacion asistida y verificacion de detecciones.
- Seleccion de segmentos de video: recibe un video y una instruccion temporal y devuelve la distribucion sobre los segmentos candidatos, aplicable a resumen automatico o busqueda dentro de grabaciones.
- Control de robots y planificacion de movimiento: puntua trayectorias o waypoints candidatos expresados como texto estructurado, permitiendo seleccionar la accion mas probable en un entorno fisico sin generacion autoregresiva.
- Verificacion binaria en pipelines de QA: la modalidad `noul` permite comprobar si una afirmacion o elemento cumple una condicion, util para filtrado previo en sistemas de moderacion o validacion de datos.
- Evaluacion ordinal de calidad: la modalidad `score` permite puntuar candidatos en escala ordenada, aplicable a ranking de respuestas, seleccion de crops o priorizacion de resultados.
- Enrutamiento de decisiones en agentes multi-paso: al devolver probabilidades calibradas sobre alternativas discretas, se integra como modulo de decision entre pasos de un agente, reduciendo errores de formato frente a esquemas generativos.
- Despliegue en entornos con recursos limitados: con 2,21B parametros y un unico forward pass, es viable en infraestructura modesta comparado con las lineas base de 27B-31B a las que supera en MADI₆.

## Benchmarks y rendimiento

Puntuaciones normalizadas por azar en escala 0-100 (mayor es mejor). Las lineas base del Decision Index textual provienen del leaderboard del 4 de noviembre de 2026. Las lineas base de API recibieron 8 fotogramas muestreados por video como imagenes; los filtros de contenido bloquearon 25 items para `Gemini Decision 1` y 5 para `GPT-6 Luna Decisions`.

| Modelo | Tamano | DI Text (0.3) | MADI₆ |
|---|---:|---:|---:|
| Gemini 3.8 Flash (API, reasoning) | — | — | 70.4 |
| Jev 1.14 (API) | — | 60.7 | 64.8 |
| Gemini Decision 1 (API) | — | — | 47.5 |
| GPT-6 Luna Decisions (API) | — | — | 47.4 |
| LiquidAI d1-2B | 2B | 51.1 | 54.2 |
| D3-nano | 2B | 42.2 | 50.6 |
| D3-mini | 4B | 54.9 | 62.1 |
| D3-flash | 9B | 57.8 | 64.3 |
| Perplexity Decider v1.3 | 27B | 69.7 | 66.1 |
| StartLux-Decision-v1.1-27B-Instant | 27B | 72.9 | 65.0 |
| D3-ultra | 27B | 71.6 | 71.2 |
| karpo-decision-31B | 31B | 75.0 | 55.5 |
| **VLX-Decide-1.0-2B** | **2B** | **64.5** | **80.4** |
| VLX-Decide-1.0-27B | 27B | 75.1 | 85.9 |

Desglose por capacidad (Decision Index Public Text 0.3 y las seis capacidades de MADI, 4.400 items):

| Capacidad | VLX-Decide-1.0-2B | VLX-Decide-1.0-27B |
|---|---:|---:|
| Decisiones generales (DI Text 0.3) | 64.5 | 75.1 |
| Conocimiento y razonamiento | 41.6 | 64.2 |
| Comprension del lenguaje | 66.6 | 76.7 |
| Recuperacion y clasificacion | 74.3 | 78.1 |
| Herramientas y automatizacion | 86.1 | 88.9 |
| Artes y gusto humano | 60.0 | 68.2 |
| Percepcion y conteo | 92.9 | 96.2 |
| Grounding referencial | 88.6 | 93.4 |
| Inteligencia espacial | 65.9 | 76.0 |
| Inteligencia temporal | 70.6 | 75.7 |
| Comprension de accion y estado | 75.1 | 83.0 |
| Movimiento (dato truncado en la model card) | No disponible | No disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: con 2,21B parametros, aproximadamente 4,5 GB en BF16/FP16 y en torno a 1,5-2,5 GB en cuantizaciones de 4-8 bits, aunque el autor no publica variantes cuantizadas.
- GPU recomendadas: A100, H100 o L40S para despliegue en servidor; RTX 4090, RTX 3090 o RTX 4080 para inferencia local en BF16.
- Cabe en GPU de consumo: si, en tarjetas con 6 GB o mas en BF16 (RTX 3060, RTX 4060 Ti, RTX 4090); con cuantizacion podria caber en GPUs de 4 GB, aunque no se ofrecen pesos GGUF oficiales.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` (requiere cargar codigo personalizado `vlx_decide`); compatibilidad con vLLM, llama.cpp, Ollama o TGI no documentada en la informacion disponible.
- Latencia y throughput estimados: no disponibles; el diseno de un unico forward pass sugiere menor latencia que esquemas autoregresivos, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | DI Text (0.3) | MADI₆ | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| VLX-Decide-1.0-2B | 2,21B | No disponible | 64.5 | 80.4 | omai-1.0 | Hugging Face |
| LiquidAI d1-2B | 2B | No disponible | 51.1 | 54.2 | No disponible | Hugging Face |
| D3-mini | 4B | No disponible | 54.9 | 62.1 | No disponible | No disponible |
| D3-ultra | 27B | No disponible | 71.6 | 71.2 | No disponible | No disponible |
| VLX-Decide-1.0-27B | 27B | No disponible | 75.1 | 85.9 | omai-1.0 | Hugging Face |

Frente a modelos de su mismo tamano (LiquidAI d1-2B, D3-nano), VLX-Decide-1.0-2B mejora en +13,4 puntos el DI Text y en +26,2 puntos MADI₆. Frente a lineas base de 27B-31B, mantiene ventaja en MADI₆ pero queda por debajo en el Decision Index textual (64.5 frente a 69,7-75,0).

## Limitaciones y advertencias

- El modelo no genera texto libre: solo devuelve distribuciones sobre candidatos suministrados, por lo que requiere un pipeline externo que construya las opciones.
- Punto debil claro en conocimiento y razonamiento general (41.6) y en artes y gusto humano (60.0), muy por debajo de su variante de 27B.
- La licencia omai-1.0 es propia y de categoria "other"; es necesario revisar el archivo LICENSE antes de cualquier uso comercial.
- No se documentan idiomas soportados, longitud de contexto ni regimen de cuantizacion; estos datos son imprescindibles para planificar produccion.
- El modelo requiere `trust_remote_code=True` con codigo personalizado (`vlx_decide`), lo que implica auditar el codigo antes de desplegarlo en entornos sensibles.
- Riesgo de alucinacion y sesgos: no se publican analisis especificos; al tratarse de un clasificador sobre candidatos, el riesgo se traslada a la seleccion erronea de opciones cuando la observacion es ambigua.
- Los resultados MADI₆ son en distribucion para los datasets de origen (aunque con ficheros compartidos eliminados del entrenamiento); la generalizacion a dominios nuevos no esta cuantificada.
- El rendimiento en las lineas base de API puede estar afectado por filtros de contenido (25 y 5 items bloqueados), lo que condiciona la comparacion.
- La model card trunca el desglose de la capacidad de movimiento, por lo que no se dispone de ese dato.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/omlab/VLX-Decide-1.0-2B
- Paper (arXiv:2612.11416): https://arxiv.org/abs/2612.11416
- Pagina de proyecto en GitHub: https://github.com/om-ai-lab/VLX-Decide
- Variante de 27B: https://huggingface.co/omlab/VLX-Decide-1.0-27B
- Plataforma VLX: https://platform.om-ai.com
- Licencia: https://huggingface.co/omlab/VLX-Decide-1.0-2B/blob/main/LICENSE
