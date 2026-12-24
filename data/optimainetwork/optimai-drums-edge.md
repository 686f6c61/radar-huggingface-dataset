# optimainetwork/OptimAI-Drums-Edge

## Resumen

OptimAI-Drums-Edge es un modelo generativo de patrones de bateria en MIDI desarrollado por OptimAI como parte de su familia OptimAI Edge de modelos pequenos para creadores. Su proposito es escribir las notas de una bateria (que tambien suena, con que intensidad y con que desplazamiento temporal) para dos compases de 4/4 en semicorcheas, en lugar de sintetizar el audio. Con apenas 450 KB de pesos cuantizados a 8 bits y una implementacion de en torno a 50 lineas de Python basada unicamente en NumPy, no requiere ningun runtime de aprendizaje profundo ni GPU.

La relevancia practica del modelo radica en su huella minima y su portabilidad: los pesos se distribuyen en un unico fichero `drums.bin` (cabecera JSON mas pesos en 8 bits) que puede portarse linea a linea a JavaScript y ejecutarse en el navegador, con un coste medido de unos 19 milisegundos por cada par de compases en un Apple M1 Pro. El modelo esta entrenado sobre el Groove MIDI Dataset de Google y cubre los estilos rock, funk, jazz y latin, con nueve piezas de bateria (bombo, caja, charles cerrado y abierto, tres toms, crash y ride).

Se publica bajo licencia Apache 2.0 con uso comercial permitido, y el repositorio incluye ejemplos de audio y ficheros MIDI de muestra para cada estilo. Es un caso de estudio util de modelos generativos ultraligeros orientados a la creacion musical en dispositivos, aplicaciones de navegador y videojuegos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible con precision; la model card describe el modelo como "aritmetica pura" con pesos en 8 bits y una implementacion de ~50 lineas en NumPy, por lo que se trata de un modelo estadistico/tabular compacto mas que de una red neuronal profunda |
| Parametros totales | No disponible en numero de parametros (el fichero de pesos ocupa 450 KB en 8 bits) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica en tokens; genera dos compases de 4/4 en semicorcheas (32 posiciones rítmicas) |
| Tipos de cuantizacion | Pesos almacenados en 8 bits dentro de `drums.bin` (cabecera JSON precedida de 4 bytes con su longitud) |
| Idiomas soportados | No disponible (el modelo no procesa lenguaje natural; los estilos son rock, funk, jazz y latin) |
| Licencia | Apache 2.0 |
| Formato de pesos | `drums.bin` (formato propio binario: 4 bytes de longitud + cabecera JSON + pesos en 8 bits); salidas en MIDI y WAV de ejemplo |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura en detalle. Describe explicitamente que el modelo es "aritmetica pura" que "no necesita runtime de modelo", se implementa en unas 50 lineas de Python con NumPy y puede trasladarse linea por linea a JavaScript. El objeto `Drummer` expone una interfaz `play(style, bpm, seed)` que devuelve 32 semicorcheas, cada una como lista de tuplas `(drum, loudness, lateness)`, es decir, bateria elegida, intensidad y desplazamiento temporal, lo que produce timing humano en lugar de una rejilla mecanica. El parametro `heat` controla la variabilidad: valores bajos generan patrones mas conservadores y valores altos asumen mas riesgo (0.9 es el valor habitual).

El entrenamiento parte del Groove MIDI Dataset de Google (licencia CC BY 4.0), referencia citada en la model card como "Learning to Groove with Inverse Sequence Transformations" (Gillick, Roberts, Engel, Eck y Bamman, ICML 2019). La evaluacion se realiza sobre 2.110 grooves reservados para test, midiendo el error al elegir la bateria, que es de 1,56 frente a 2,41 de una tabla de frecuencias simple. La distancia de los grooves generados al groove de entrenamiento mas cercano es de 0,39 frente a 0,37 de grooves nuevos creados por bateristas humanos, lo que sugiere que el modelo no se limita a repetir ejemplos. No se detallan en la informacion disponible la composicion exacta del conjunto, el numero de tokens ni si hubo etapas de RLHF o DPO, que en este dominio no aplicarian de la forma habitual.

## Capacidades

- Generacion de patrones de bateria en MIDI para dos compases de 4/4 en semicorcheas (32 posiciones rítmicas).
- Control de tres dimensiones por golpe: pieza de bateria, intensidad (loudness) y desplazamiento temporal (lateness), permitiendo humanizacion del ritmo.
- Cuatro estilos con soporte consolidado: rock, funk, jazz y latin.
- Generacion de fills entre secciones mediante la opcion `--fill`.
- Control de variabilidad mediante el parametro `heat` y reproducibilidad mediante semilla (`seed`).
- Nueve piezas de bateria: bombo, caja, charles cerrado, charles abierto, tres toms, crash y ride.
- Ejecucion sin runtime de aprendizaje profundo: solo requiere NumPy en Python, y es portable a JavaScript para uso en navegador.
- Salida en MIDI para cualquier sampler de bateria y utilidades de ejemplo para exportar a WAV.
- No procesa lenguaje natural, no tiene soporte de tool calling, no es multimodal y no dispone de modo de razonamiento.

## Casos de uso

- Produccion musical y bandas sonoras: generar partes de bateria con timing humano para maquetas de canciones, videos o bandas sonoras de juegos, con una version nueva en cada generacion gracias al parametro `seed` y exportando directamente el MIDI al DAW.
- Aplicaciones musicales de navegador: el peso de 450 KB y la implementacion en JavaScript (unos 19 ms por par de compases en Apple M1 Pro) permiten ofrecer un generador de grooves interactivo en una pagina web sin backend.
- Humanizacion de ritmos programados: aplicar el modelo sobre un patron rigido para anadir microtiming y variacion de intensidad, sustituyendo rejillas cuantizadas por una sensacion organica.
- Rellenos entre secciones: la opcion `--fill` produce fills de dos compases que conectan estrofas y estribillos en composiciones editables en MIDI.
- Videojuegos y musica adaptativa: al ejecutarse en el dispositivo sin GPU, puede orquestarse en tiempo real para generar patrones de percusion en funcion del estado del juego o de la accion del jugador.
- Educacion y practica musical: generar grooves de referencia en estilos rock, funk, jazz y latin a un BPM dado para practicar con un instrumento o analizar la ubicacion temporal de los golpes.
- Prototipado rapido de ideas: obtener una base percusiva editable en MIDI en segundos para iterar sobre arreglos antes de grabar con un baterista real.

## Benchmarks y rendimiento

| Metrica | OptimAI-Drums-Edge | Tabla de frecuencias de golpeo |
|---|---|---|
| Error al elegir la bateria (menor es mejor) | 1,56 | 2,41 |

Evaluado sobre 2.110 grooves reservados para test del Groove MIDI Dataset. La distancia media al groove de entrenamiento mas cercano es de 0,39, frente a 0,37 para grooves nuevos de bateristas humanos, lo que indica una capacidad de novedad comparable a la humana en la metrica empleada. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros estandar) en la informacion disponible, al no ser aplicables a un modelo de generacion musical.

## Requisitos de hardware

- Inferencia solo en CPU: no requiere GPU; unicamente necesita NumPy en Python o un entorno JavaScript equivalente.
- VRAM estimada: no aplica (0 GB de VRAM); el fichero de pesos ocupa 450 KB y cabe en cualquier cache.
- GPU recomendadas: ninguna; cualquier CPU moderna es suficiente.
- Cabe en cualquier dispositivo consumer, incluidos navegadores y dispositivos moviles con soporte de JavaScript.
- Opciones de despliegue: ejecucion directa con `python example.py` tras `pip install numpy` y `hf download optimainetwork/OptimAI-Drums-Edge --local-dir drums-edge`; port a JavaScript para navegador.
- Latencia estimada: unos 19 ms por par de compases en JavaScript sobre Apple M1 Pro; no se han publicado mediciones para Python ni para otras plataformas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / salida | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OptimAI-Drums-Edge | 450 KB en 8 bits | 2 compases de 4/4 en semicorcheas | Error de seleccion de bateria 1,56 | Apache 2.0 | Hugging Face |
| Modelos de generacion de bateria basados en Transformers (p. ej. GrooVAE o MusicVAE de Magenta) | No disponible | No disponible | No disponible | No disponible | No disponible |
| Tabla de frecuencias simple | No aplica | 2 compases | Error de seleccion de bateria 2,41 | No aplica | Baseline interno |

No se dispone de datos suficientes en la informacion proporcionada para establecer una comparativa cuantitativa con modelos de terceros de la misma categoria; unicamente se ha publicado comparacion frente al baseline de tabla de frecuencias incluido en la model card.

## Limitaciones y advertencias

- Formato fijo: solo genera dos compases de 4/4 en semicorcheas; no admite tresillos, swing explicito (el swing se logra unicamente a traves del timing) ni formas de cancion mas largas.
- Estilos poco cubiertos: hip-hop, soul, afro-cubano y new orleans tuvieron menos ejemplos de entrenamiento; otros nombres en la lista de estilos del fichero tienen pocos o ninguno.
- Repertorio instrumental reducido a nueve piezas; no incluye percusion de mano ni instrumentos adicionales.
- No genera audio final: el resultado es MIDI y la calidad sonora depende del sampler o sintetizador de bateria que se utilice aguas abajo.
- Sin control explicito de estructura musical mas alla de dos compases y del fill opcional; no hay condicionamiento por armonia, tonalidad ni seccion.
- No hay informacion disponible sobre sesgos especificos del dataset, tasa de alucinacion o comportamiento fuera de los cuatro estilos principales.
- El formato binario `drums.bin` es propio y propietario de la implementacion: la compatibilidad depende de reutilizar el codigo de `example.py` o su port documentado.
- La licencia Apache 2.0 permite uso comercial, pero el dataset de origen Groove MIDI Dataset esta bajo CC BY 4.0, por lo que conviene mantener la atribucion a sus autores en productos derivados.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta y con una fecha de creacion muy reciente, por lo que no existe aun validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/optimainetwork/OptimAI-Drums-Edge
- Web del autor: https://optimai.studio
- Groove MIDI Dataset: https://magenta.tensorflow.org/datasets/groove
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
- Paper de referencia (ICML 2019): Gillick, Roberts, Engel, Eck y Bamman, "Learning to Groove with Inverse Sequence Transformations"
- Ejemplos de audio y MIDI en el repositorio: samples/rock.mp3, samples/funk.mp3, samples/jazz.mp3, samples/latin.mp3, junto con los ficheros MIDI equivalentes
