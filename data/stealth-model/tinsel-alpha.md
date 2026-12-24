# stealth-model/tinsel-alpha

## Resumen

Tinsel Alpha es el nombre en clave de un modelo de lenguaje multimodal de tipo cerrado, posteriormente revelado como Muse Ember 1.1 y atribuido a Meta. Se distribuye exclusivamente como API gestionada, sin pesos publicados: el repositorio de Hugging Face asociado al identificador `stealth-model/tinsel-alpha` tiene un tamano de 0,0 GB y no contiene ficheros de modelo, por lo que no es ejecutable localmente.

El modelo esta orientado a razonamiento con modo de pensamiento siempre activo y a tareas de planificacion a largo plazo y razonamiento visual. Su rasgo mas distintivo es una ventana de contexto de 1.048.576 tokens (1M), junto con soporte de entrada multimodal (texto, imagenes, video, ficheros y audio) y salida unicamente textual, ademas de tool calling.

Su relevancia actual es sobre todo evaluativa y comparativa: el lanzamiento se enmarca en un ejercicio de benchmarks de terceros (StealthMark y la plataforma Stealth Models) que situan al modelo en 54,2 puntos globales, por encima de la referencia citada de GPT-5.6 Sol (52,8) y de Claude Haiku 5.5 (45,6), con un desglose de 52,0 en inteligencia general y 59,8 en inteligencia visual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo propietario, solo acceso via API) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | No disponible (no se publican pesos; no hay GGUF ni safetensors) |
| Idiomas soportados | No disponible |
| Licencia | CC BY 4.0 (etiqueta del repositorio y de la model card) |
| Formato de pesos | No disponible: pesos no publicados, servicio solo por API |
| Modalidades de entrada | Texto, imagenes, video, ficheros y audio |
| Modalidades de salida | Texto |
| Razonamiento | Siempre activo; en la variante stealth solo existe el nivel maximo; Muse Ember 1.1 ofrece seis niveles y arranca en maximo |
| Tool calling | Si |
| Precio (referencia de la model card) | 0,07 USD por millon de tokens de entrada y 0,35 USD por millon de tokens de salida; gratuito hasta el 15 de diciembre de 2026 |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo: ni el tipo de red (transformer denso, mezcla de expertos o hibrido), ni el numero de parametros, ni la composicion del dataset de entrenamiento, ni si hubo fases de ajuste por refuerzo (RLHF/DPO). La model card no publica detalles tecnicos del entrenamiento.

Los unicos datos tecnicos observables son de comportamiento: el modo de razonamiento emite bloques de "thinking" cifrados o sellados, cuyas longitudes coinciden con las de Muse Ember (por ejemplo, 1.426, 2.791 y 5.522 caracteres), y el tiempo de pensamiento oculto antes de la primera palabra se situa entre 11 y 17 segundos en las pruebas del autor del benchmark. La identificacion del modelo como Muse Ember 1.1 se apoyo en esa coincidencia de longitudes, en la igualdad de contexto, limite de salida y tipos de entrada con Crouton Alpha, y en un cambio publicado en la pagina de OpenRouter el 8 de diciembre de 2026.

## Capacidades

- Generacion de texto con razonamiento encadenado de forma obligatoria (no es posible desactivar el pensamiento en la variante stealth).
- Razonamiento visual: puntuaciones destacadas en tareas de composicion de escenas, consistencia fisica e interaccion entre personajes.
- Entrada multimodal amplia: texto, imagenes, video, ficheros y audio, con salida exclusivamente textual.
- Planificacion a largo plazo y resolucion de problemas secuenciales dependientes de pasos previos.
- Recuerdo visual preciso y comprension de imagenes grandes a partir de su codigo.
- Razonamiento fisico y geometrico (trazado de luz, reglas de movimiento, planificacion con multiples agentes).
- Tool calling y function calling.
- Contexto de 1M tokens, apto para documentos o sesiones muy extensas.
- Generacion de personajes originales a partir de una descripcion breve.

## Casos de uso

- Analisis de documentos extensos: con 1.048.576 tokens de contexto, el modelo puede procesar libros tecnicos, expedientes completos o repositorios enteros en una sola llamada, y responder preguntas cruzadas sin fragmentacion ni recuperacion externa.
- Revision de codigo y auditoria de repositorios: combinando entrada de ficheros y tool calling, se puede integrar en un pipeline de CI/CD para analizar cambios, ejecutar herramientas y devolver informes textuales.
- Atencion al cliente con historial largo: la ventana de 1M tokens permite mantener conversaciones multi-turno con memoria completa de la interaccion previa sin resumen intermedio.
- Automatizacion de agentes multi-paso: el soporte de tool calling y el razonamiento siempre activo lo hacen adecuado para agentes que planifican, invocan herramientas y verifican resultados antes de responder.
- Analisis de video y audio para supervision: al aceptar video y audio como entrada, sirve para resumir reuniones grabadas, revisar material audiovisual o extraer incidencias de grabaciones de vigilancia.
- Planificacion logistica y de rutas: puntuaciones altas en tareas de planificacion secuencial (Stitchlight, 68,6) sugieren utilidad en problemas donde las decisiones dependen de estados descubiertos paso a paso.
- Apoyo al diseno de personajes y narrativa visual: la tarea Selfie (52,7) evalua la conversion de un brief en un personaje original, aplicable a preproduccion creativa.
- Evaluacion comparativa de modelos: util como referencia externa en estudios de benchmark, dado que su rendimiento esta publicado por tareas concretas y con comparaciones directas frente a GPT-5.6 Sol y Claude Haiku 5.5.

## Benchmarks y rendimiento

Resultados publicados en la model card (StealthMark 1.10.4):

| Benchmark | Habilidad evaluada | Puntuacion |
|---|---|---|
| StealthMark (global) | Indice agregado | 54,2 |
| General Intelligence | Inteligencia general | 52,0 |
| Visual Intelligence | Inteligencia visual | 59,8 |
| Beach | Composicion de escenas con luz sobre el agua | 77,1 |
| Raccoon | Personajes que se tocan e interactuan | 70,4 |
| Stitchlight | Planificacion a largo plazo en un mundo descubierto paso a paso | 68,6 |
| Ground Truth | Razonamiento fisico con dependencias entre detalles | 66,6 |
| Selfie | Conversion de un brief en un personaje original | 52,7 |
| Mona Lisa | Recuerdo visual preciso | 52,1 |
| Foresight | Planificacion anticipando fantasmas con reglas fijas | 48,0 |
| Last Hour | Comprension de una imagen grande a partir de su codigo | 44,0 |
| Latch | Mejor plan para dos robots, nivel a nivel | 39,9 |
| Newton's Mirror | Trazado de luz en una sala de espejos | 37,1 |

Comparacion con modelos de referencia citada por el autor:

| Modelo | StealthMark |
|---|---|
| Tinsel Alpha | 54,2 |
| GPT-5.6 Sol | 52,8 |
| Claude Haiku 5.5 | 45,6 |

Respecto a Crouton Alpha, version temprana del primer Muse Ember, Tinsel Alpha mejora en siete de los nueve benchmarks en los que ambos fueron evaluados; Crouton solo supera en Selfie y Latch.

No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras proceden en su totalidad del benchmark propietario StealthMark y no han sido verificadas de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al no publicarse pesos ni arquitectura, no es posible estimar memoria para ejecucion local.
- GPU recomendadas: no aplica; el modelo solo se ofrece como API gestionada.
- Ejecucion en GPU de consumo: no es posible con la informacion disponible, ya que no existen ficheros GGUF ni safetensors que descargar.
- Opciones de despliegue: unicamente consumo remoto via API (el autor indica que Meta lo opera solo como API). No hay soporte conocido para vLLM, llama.cpp, Ollama ni TGI.
- Rendimiento medido en las pruebas del autor: entre 11 y 17 segundos de pensamiento oculto antes de la primera palabra, seguidos de aproximadamente 131 tokens por segundo en generacion.
- Coste operativo de referencia: 0,07 USD por millon de tokens de entrada y 0,35 USD por millon de tokens de salida; gratuito hasta el 15 de diciembre de 2026.

## Comparativa con modelos similares

| Modelo | Desarrollador | Contexto | Modalidades de entrada | StealthMark | Licencia | Distribucion |
|---|---|---|---|---|---|---|
| Tinsel Alpha (Muse Ember 1.1) | Meta | 1.048.576 tokens | Texto, imagen, video, ficheros, audio | 54,2 | CC BY 4.0 en el repositorio; pesos no publicados | Solo API |
| GPT-5.6 Sol | No disponible | No disponible | No disponible | 52,8 | No disponible | API |
| Claude Haiku 5.5 | Anthropic | No disponible | No disponible | 45,6 | No disponible | API |
| Crouton Alpha | Meta (version temprana de Muse Ember 1.0) | Mismo contexto que Tinsel Alpha, segun la model card | Mismos tipos de entrada que Tinsel Alpha | Inferior en 7 de 9 benchmarks compartidos | No disponible | API |

No se dispone de datos de arquitectura, parametros ni ventanas de contexto de los modelos comparados mas alla de lo indicado, por lo que la comparacion se limita a los resultados publicados en StealthMark.

## Limitaciones y advertencias

- No hay pesos publicados: el repositorio de Hugging Face no contiene ficheros de modelo, de modo que no es posible reproducir, inspeccionar ni desplegar en infraestructura propia.
- La licencia CC BY 4.0 figura en las etiquetas y en la model card, pero choca con la ausencia de artefactos descargables: no esta claro que materiales quedan cubiertos ni que derechos de uso comercial aplican al servicio.
- Los benchmarks son propietarios (StealthMark) y los publica el mismo operador de la plataforma de evaluacion, sin verificacion independiente.
- El acceso estuvo restringido geograficamente: la model card indica que el modelo rechazo solicitudes desde Europa.
- El razonamiento es obligatorio y emite bloques cifrados, lo que anade entre 11 y 17 segundos de latencia fija antes de la primera palabra y reduce la observabilidad del proceso de decision.
- Riesgo de alucinacion no cuantificado; no se publican tasas de error ni evaluaciones de factualidad.
- No se declaran idiomas soportados, por lo que el rendimiento multilingue, y en particular en castellano, no puede darse por garantizado.
- No se documentan sesgos conocidos ni evaluaciones de seguridad o alineamiento.
- El precio y el periodo de gratuidad (hasta el 15 de diciembre de 2026) proceden de la propia model card y pueden cambiar en cualquier momento.
- El marco de "modelo stealth" y la atribucion a Meta se basan en inferencia del evaluador y en cambios observados en paginas de terceros, no en una confirmacion tecnica verificable.

## Enlaces

- Hugging Face: https://huggingface.co/stealth-model/tinsel-alpha
- Model guide: https://tinsel-alpha.com/
- Acceso y servicios: https://tinsel-alpha.com/#access
- Benchmarks y replays: https://stealthmodels.com/benchmarks/models/tinsel-alpha
- Comparativa con Crouton Alpha: https://stealthmodels.com/compare/crouton-alpha-vs-tinsel-alpha
- Jugar contra Tinsel Alpha: https://stealthmark.ai/models/tinsel-alpha
- Juego Stitchlight: https://stealthmark.ai/play/stitchlight
- Leaderboard de StealthMark: https://huggingface.co/spaces/stealth-model/stealthmark
- Sitio de Stealth Models: https://stealthmodels.com/
- Sitio de StealthMark: https://stealthmark.ai/
- Imagen social-card: https://huggingface.co/stealth-model/tinsel-alpha/resolve/main/panels/social-card.png
