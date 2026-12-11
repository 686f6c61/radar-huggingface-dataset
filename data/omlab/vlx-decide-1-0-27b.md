# omlab/VLX-Decide-1.0-27B

## Resumen

VLX-Decide-1.0-27B es un modelo de decisión multimodal desarrollado por OmAI Lab, disenado especificamente para agentes que operan en entornos digitales y fisicos. A diferencia de los modelos generativos convencionales, no produce texto autoregresivo: recibe una observacion multimodal (texto, JSON estructurado, imagenes o video), una instruccion y un conjunto finito de candidatos, y devuelve en un unico forward pass una distribucion de probabilidad calibrada sobre esos candidatos. Cada candidato conserva un identificador estable que enlaza su puntuacion con la opcion original, caja delimitadora, punto, elemento de GUI, segmento de video o trayectoria de robot.

El modelo cuenta con 26.085.330.160 parametros (aproximadamente 26,09 mil millones) y se presenta como el buque insignia de la familia VLX-Decide, que tambien incluye una variante de 2B. Su proposito es resolver el cuello de botella de los agentes multimodales que deben elegir entre opciones discretas (que boton pulsar, que region de la imagen recortar, que trayectoria seguir), evitando el coste y la fragilidad del parseo de texto libre generado por modelos autoregresivos.

La relevancia actual del modelo radica en su enfoque de "System One": decisiones rapidas, tipadas y calibradas en una sola pasada, con soporte para hasta 255 candidatos por pregunta en modos de seleccion, verificacion binaria y evaluacion ordinal. Segun la model card, lidera los 29 baselines comparados en el benchmark MADI con una puntuacion de 85,9 en MADI6 y alcanza 75,1 en Decision Index Public Text 0.3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con Mixture of Readouts (MoR); no generativa, basada en forward pass unico |
| Parametros totales | 26.085.330.160 (26,09B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | omai-1.0 (license: other) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

VLX-Decide-1.0-27B emplea una arquitectura transformer multimodal con una innovacion central denominada Mixture of Readouts (MoR). Esta combina dos vias de lectura: una lectura de codigo de respuesta en FP32 a partir del estado final del prompt, y una lectura de candidato con compuerta que compara directamente el estado de la consulta con la representacion del ultimo token de cada candidato (m = 256). Segun la model card, en un estudio controlado con tres semillas, MoR mejora la precision global en dominio en +1,0 puntos, la precision en preguntas con 10 o mas candidatos en +4,1 puntos, y la consistencia ante reversion del orden de candidatos del 88,7% al 90,9%.

El modelo procesa la observacion y los candidatos en una unica pasada de cuatro etapas, sin generacion autoregresiva de texto. La interfaz de candidatos es unificada y desacopla la modalidad de observacion del dominio del candidato, soportando renderizados de tipo `text` (coordenadas estructuradas, marcas de tiempo, waypoints), `marks` (superposiciones visuales dibujadas sobre imagenes o fotogramas) y `media` (recortes o clips en linea). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. La model card menciona que los elementos de MADI provienen estrictamente de splits de evaluacion, con todos los archivos de imagen y video compartidos eliminados del entrenamiento, la seleccion de checkpoints y el RSI.

## Capacidades

- Decisiones tipadas en un solo forward pass: puntua hasta 255 candidatos por pregunta con probabilidades calibradas y sin parseo de texto libre.
- Tres modos de decision: seleccion (`choice`), verificacion binaria (`noul`) y evaluacion ordinal (`score`).
- Interfaz multimodal unificada de candidatos: soporta texto, JSON estructurado, imagenes y video como observacion, y candidatos en formato texto, marcas visuales o media en linea.
- Grounding referencial: asigna puntuaciones a cajas delimitadoras, puntos, elementos de GUI, segmentos de video y trayectorias de robot, manteniendo identificadores estables.
- Percepcion y conteo, inteligencia espacial y temporal, y comprension de accion y estado (segun los desgloses de MADI).
- Capacidades de conocimiento y razonamiento, comprension del lenguaje, recuperacion y clasificacion, herramientas y automatizacion, y artes y gusto humano (segun Decision Index).
- Integracion como modelo de agente para entornos digitales y fisicos.
- Soporte de tool calling / function calling: no disponible explicitamente en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades especiales (thinking mode, vision, audio): vision y video confirmados; audio no disponible.

## Casos de uso

- Agentes de interfaz grafica (GUI): el modelo puntua elementos de interfaz como candidatos y selecciona el mas probable para hacer clic, escribir o navegar, evitando el parseo de texto generado y reduciendo errores en automatizacion de escritorio y web.
- Robótica y navegacion: dado un fotograma o video y un conjunto de trayectorias o waypoints candidatos, devuelve la distribucion de probabilidad sobre cada trayectoria, adecuado para planificacion motora de bajo nivel en un solo paso.
- Verificacion binaria en pipelines de control de calidad: el modo `noul` permite comprobar si una imagen cumple una condicion (por ejemplo, si un producto esta correctamente empaquetado) con una probabilidad calibrada.
- Evaluacion ordinal de contenido: el modo `score` asigna puntuaciones ordinales a candidatos, util para ranking de respuestas, priorizacion de tickets o evaluacion de calidad de assets visuales.
- Grounding visual y recorte de regiones: con candidatos de tipo `marks` o `media`, el modelo selecciona la region de interes en una imagen o el segmento relevante en un video, aplicable a pipelines de vision por computador que necesitan localizacion precisa.
- Clasificacion zero-shot con candidatos definidos en tiempo de ejecucion: dado un texto o imagen y un conjunto de etiquetas, devuelve la distribucion calibrada sobre ellas, util para enrutamiento de documentos o moderacion de contenido.
- Toma de decisiones en agentes multi-paso: al devolver decisiones tipadas y calibradas, se integra en bucles de agente donde cada paso requiere elegir entre acciones discretas con una medida de confianza fiable.

## Benchmarks y rendimiento

Los resultados se presentan en escala normalizada por azar de 0 a 100 (mayor es mejor). Los baselines de Decision Index text provienen del leaderboard del 4 de noviembre de 2026.

| Modelo | Tamano | DI Text (0.3) | MADI6 |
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

Desglose por capacidad (Decision Index Public Text 0.3 y las seis capacidades de MADI, 4.400 elementos):

| Capacidad | VLX-Decide-1.0-2B | VLX-Decide-1.0-27B |
|---|---:|---:|
| Decisiones generales (DI Text 0.3) | 64,5 | 75,1 |
| Conocimiento y razonamiento | 41,6 | 64,2 |
| Comprension del lenguaje | 66,6 | 76,7 |
| Recuperacion y clasificacion | 74,3 | 78,1 |
| Herramientas y automatizacion | 86,1 | 88,9 |
| Artes y gusto humano | 60,0 | 68,2 |
| Percepcion y conteo | 92,9 | 96,2 |
| Grounding referencial | 88,6 | 93,4 |
| Inteligencia espacial | 65,9 | 76,0 |
| Inteligencia temporal | 70,6 | 75,7 |
| Accion y comprension de estado | 75,1 | 83,0 |
| Movimiento y trayectorias | no disponible | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia orientativa, un modelo de 26,09B parametros en FP16 requiere aproximadamente 52 GB solo para pesos, mas overhead de activaciones y KV cache; en cuantizacion de 8 bits rondaria los 26 GB y en 4 bits unos 13-14 GB, aunque estas cifras no estan confirmadas por el autor.
- GPU recomendadas: no disponibles de forma explicita. Por tamano, cabria esperar A100 80GB, H100 80GB o configuraciones multi-GPU para FP16.
- Cabe en consumer GPU: no confirmado; en cuantizacion agresiva (4 bits) podria caber en GPUs de 24 GB como la RTX 4090, pero no hay datos del autor que lo confirmen.
- Opciones de despliegue: la model card indica compatibilidad con transformers y endpoints_compatible; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. La propuesta de un unico forward pass sugiere latencias bajas frente a modelos generativos, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | DI Text (0.3) | MADI6 | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| VLX-Decide-1.0-27B | 26,09B | no disponible | 75,1 | 85,9 | omai-1.0 | Hugging Face |
| D3-ultra | 27B | no disponible | 71,6 | 71,2 | no disponible | no disponible |
| StartLux-Decision-v1.1-27B-Instant | 27B | no disponible | 72,9 | 65,0 | no disponible | no disponible |
| Perplexity Decider v1.3 | 27B | no disponible | 69,7 | 66,1 | no disponible | no disponible |
| karpo-decision-31B | 31B | no disponible | 75,0 | 55,5 | no disponible | no disponible |

VLX-Decide-1.0-27B supera a los modelos de decision de 27B comparados tanto en Decision Index como en MADI6, con una ventaja especialmente amplia en MADI6 (+14,7 puntos sobre D3-ultra). Frente a APIs propietarias como Gemini 3.8 Flash, la ventaja en MADI6 es de +15,5 puntos.

## Limitaciones y advertencias

- El modelo no genera texto libre: solo produce distribuciones sobre candidatos suministrados, por lo que no sirve para tareas generativas abiertas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: al no generar texto, el riesgo se traslada a la calibracion de probabilidades; no hay datos del autor sobre fiabilidad fuera de dominio.
- Limitaciones de contexto o idioma: la longitud de contexto y los idiomas soportados no estan disponibles.
- Restricciones de licencia: la licencia omai-1.0 es de tipo "other"; deben revisarse los terminos en el archivo LICENSE del repositorio antes de cualquier uso comercial.
- El rendimiento reportado en MADI es en distribucion respecto a los datasets de origen; el comportamiento fuera de esas distribuciones no esta cuantificado.
- El tamano del repositorio (104,4 GB) implica requisitos de almacenamiento y transferencia considerables.
- No se dispone de informacion sobre cuantizaciones oficiales ni sobre soporte en motores de inferencia de alto rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/omlab/VLX-Decide-1.0-27B
- Variante 2B: https://huggingface.co/omlab/VLX-Decide-1.0-2B
- Paper (arXiv:2612.11416): https://arxiv.org/abs/2612.11416
- Repositorio GitHub del proyecto: https://github.com/om-ai-lab/VLX-Decide
- Plataforma VLX: https://platform.om-ai.com
- Licencia: https://huggingface.co/omlab/VLX-Decide-1.0-27B/blob/main/LICENSE
- Figura de arquitectura: https://raw.githubusercontent.com/om-ai-lab/VLX-Decide/main/assets/figures/vlx-decide-overview.png
