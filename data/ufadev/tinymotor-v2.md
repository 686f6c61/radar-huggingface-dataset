# ufadev/TinyMotor-v2

## Resumen

TinyMotor v2 es un modelo de seguimiento de puntos (point tracking) sobre interfaces gráficas de usuario, desarrollado por el usuario ufadev y publicado en Hugging Face. No es un modelo de lenguaje: es un componente de visión por computador que rastrea un punto previamente seleccionado en una interfaz a lo largo de una secuencia de frames, pensado para integrarse en pipelines de automatización de GUI junto a modelos de grounding como Dexter. Su propuesta es extrema en eficiencia: 6.596 bytes de pesos en formato NumPy, con una actualización mediana de 1,99 ms en CPU (Apple M1 Pro), sin necesidad de GPU.

El release incluye dos redes neuronales pequeñas: el ranker de similitud original de v2 (`rank.npz`, 2.306 bytes) y el clasificador de visibilidad de v2.1 (`visibility.npz`, 4.290 bytes). OpenCV se encarga de calcular las características de template matching. El modelo no interpreta instrucciones ni decide qué control quiere pulsar el usuario: solo mantiene el seguimiento de un punto dado, lo que lo convierte en una pieza de bajo coste para agentes de automatización de escritorio que necesitan tracking rápido entre frames.

Su relevancia actual radica en que demuestra que el tracking de UI puede resolverse con redes de unos pocos kilobytes y latencia de milisegundos en CPU, frente a alternativas que requieren modelos de grounding de cientos de millones de parámetros en cada paso. El modelo se distribuye con un demo en navegador (Hugging Face Spaces) que ejecuta una implementación JavaScript independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales pequeñas con pesos NumPy (ranker de similitud + clasificador de visibilidad); features de template matching calculadas con OpenCV |
| Parametros totales | No disponible en numero de parametros; pesos de 6.596 bytes en total (ranker 2.306 bytes, visibilidad 4.290 bytes) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; requiere frames RGB del mismo tamano, minimo 64 px por lado |
| Tipos de cuantizacion | No aplica; pesos en NumPy (.npz) |
| Idiomas soportados | No disponible (modelo de vision, sin componente de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | NumPy (.npz) |

## Arquitectura y entrenamiento

TinyMotor v2 combina dos componentes: un ranker de similitud (v2, `rank.npz`) y un clasificador de visibilidad (v2.1, `visibility.npz`). Ambos son redes neuronales pequeñas con pesos almacenados en NumPy, y el pipeline utiliza OpenCV para extraer características de template matching. El tracker se inicializa con una coordenada de pixel (proporcionada por una persona o por un modelo de grounding como Dexter) y en cada actualización devuelve estado, punto, confianza y escala. El modo opcional `jump=True` activa una búsqueda global para tableros pequeños con movimiento discontinuo.

El ranker se entrenó con ejemplos sinteticos de emparejamiento, mientras que la red de visibilidad aprende de pares de parches de imagen positivos y negativos sobre interfaces renderizadas. La búsqueda local prueba escalas aproximadas de 0,8 a 1,2. No se dispone de informacion sobre numero de tokens, composicion del dataset ni uso de RLHF/DPO, al no tratarse de un modelo de lenguaje.

## Capacidades

- Seguimiento de un punto previamente seleccionado en una interfaz de usuario a lo largo de frames sucesivos.
- Actualizacion en CPU con latencia mediana de 1,99 ms (excluyendo captura de pantalla, grounding inicial y entrega del clic).
- Clasificacion de visibilidad del objetivo (el clasificador v2.1 distingue si el punto sigue visible).
- Busqueda local con escalas aproximadas de 0,8 a 1,2 y modo opcional de busqueda global (`jump=True`) para movimiento discontinuo.
- Abstención explicita: un punto ausente significa que el tracker se abstiene.
- Gestion de fallos: tras cuatro fallos consecutivos o un cambio de tamano de imagen, requiere re-adquisicion externa y nueva llamada a `begin`.
- Soporte de multiples objetivos mediante un tracker independiente por objetivo.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (no es un modelo de lenguaje).

## Casos de uso

- Automatizacion de escritorio asistida por agentes: un modelo de grounding (por ejemplo Dexter) localiza un control en el primer frame y TinyMotor mantiene el seguimiento durante los frames siguientes a coste casi nulo, reduciendo el numero de invocaciones al modelo grande.
- Rastreo de cursores o controles en grabaciones de video de interfaces: el tracker sigue un punto seleccionado a traves de frames consecutivos para reconstruir trayectorias de interaccion.
- Demos interactivas en navegador: el Space oficial permite probar el tracking con Click Grid, dos imagenes o un video local sin enviar archivos al servidor.
- Pipelines de QA visual de UI: verificar que un elemento permanece visible y estable tras cambios de layout, usando la confianza y el estado de visibilidad como senal.
- Automatizacion de tests de interfaz: seguir un boton o campo concreto a traves de animaciones, zoom u oclusion parcial para validar que la interaccion llega al objetivo correcto.
- Sistemas embebidos o de bajo consumo: al ejecutarse en CPU con 6.596 bytes de pesos, es viable en entornos sin GPU donde un modelo de grounding no cabe o es demasiado lento.
- Prototipado de agentes de GUI en local: combinado con un grounding externo, permite construir un bucle de clic-seguimiento-verificacion sin dependencias de red.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos en Apple M1 Pro:

| Metrica | Dexter-1-0.8B | Dexter + TinyMotor v2.1 |
|---|---:|---:|
| Aciertos en Click Grid en 60 segundos | 309 / 311 | 3.180 / 3.180 |
| Intervalo mediano entre aciertos | 148,81 ms | 16,67 ms |
| Aciertos finales sobre 500 objetivos UI en movimiento | 448 / 500 | 380 / 500 |
| Propuestas de clic falsas sobre objetivos ocultos (menor es mejor) | 117 / 200 | 70 / 200 |

Notas de la model card: Click Grid reutiliza una apariencia de objetivo; la ejecucion final uso una semilla familiar tras correcciones en el manejo de reintentos y retencion de plantillas. Dexter se encargo de la seleccion inicial y del fallback. Las 500 secuencias sinteticas incluyen zoom y oclusion. Dexter busco el frame final de forma independiente, mientras que TinyMotor rastreo desde la prediccion inicial de Dexter durante cinco frames. La actualizacion de 1,99 ms excluye captura, grounding inicial y entrega del clic.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo se ejecuta en CPU con pesos NumPy de 6.596 bytes.
- GPU recomendadas: no requiere GPU; los benchmarks se midieron en CPU Apple M1 Pro.
- Cabe en cualquier equipo consumer, incluidos portatiles y sistemas embebidos, al no necesitar aceleracion grafica.
- Opciones de despliegue: paquete Python `tinymotor` (Python 3.10 o superior, con `requirements.txt`), dependiente de OpenCV y Pillow; demo en navegador mediante implementacion JavaScript independiente en Hugging Face Spaces.
- Latencia: mediana de 1,99 ms por actualizacion de tracking (excluyendo captura, grounding inicial y entrega del clic); intervalo mediano entre aciertos de 16,67 ms en el benchmark Click Grid.
- Throughput: no disponible de forma explicita; el intervalo mediano entre aciertos de 16,67 ms implica aproximadamente 60 aciertos por segundo en el escenario Click Grid.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento en tracking UI | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyMotor v2 | 6.596 bytes de pesos | Frames RGB >= 64 px por lado | 3.180 / 3.180 aciertos en Click Grid; 1,99 ms por actualizacion | No disponible | Hugging Face (ufadev/TinyMotor-v2) |
| Dexter-1-0.8B | 0,8B (segun nombre) | No disponible | 309 / 311 aciertos en Click Grid; 148,81 ms entre aciertos; 448 / 500 en objetivos en movimiento | No disponible | Usado como baseline y grounding en la model card |
| Dexter + TinyMotor v2.1 | Combinacion | No disponible | 3.180 / 3.180 en Click Grid; 380 / 500 en objetivos en movimiento; 70 / 200 falsos clics | No disponible | Combinacion descrita en la model card |

No se dispone de informacion sobre otros modelos comparables de tracking de puntos en GUI en la informacion proporcionada.

## Limitaciones y advertencias

- TinyMotor no interpreta instrucciones ni decide que control quiere el usuario; requiere una coordenada inicial de una persona o de un modelo de grounding.
- La puntuacion de confianza no esta calibrada.
- Controles similares, oclusion, fondos uniformes, movimiento fuera de la ventana de busqueda y cambios de apariencia pueden provocar emparejamientos falsos.
- En objetivos UI en movimiento (500 secuencias sinteticas con zoom y oclusion) rinde peor que Dexter en solitario: 380 / 500 frente a 448 / 500.
- Tras cuatro fallos consecutivos o un cambio de tamano de imagen es obligatorio re-adquirir el objetivo externamente y llamar a `begin` de nuevo.
- La licencia no esta disponible en la informacion proporcionada, por lo que no se puede confirmar el uso comercial.
- No incluye pesos de Dexter, capturas de pantalla ni automatizacion de clics; el demo en navegador es una implementacion JavaScript separada sin fallback a Dexter.
- Se recomienda verificar de forma independiente antes de ejecutar acciones con consecuencias.
- El modelo no tiene capacidades de lenguaje, razonamiento ni multilingues.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ufadev/TinyMotor-v2
- Demo en navegador (Hugging Face Spaces): https://huggingface.co/spaces/ufadev/TinyMotor-v2
- GIF de Click Grid incluido en la model card: ./click-grid.gif (relativo al repositorio)
