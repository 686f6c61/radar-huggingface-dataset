# tetiai/euphon-backchannel-r-GGUF

## Resumen

Euphon Backchannel-R en GGUF es la distribucion cuantizada y con runtime C++ del modelo de clasificacion de texto Euphon Backchannel-R 1.0, desarrollado por tetiai. Su tarea es decidir, a partir de lo que el usuario ha dicho hasta ese momento en un turno de conversacion, cual de 14 reacciones de escucha (backchannel) encaja mejor, en 98 idiomas. No genera texto: clasifica y devuelve una etiqueta de reaccion junto con una puntuacion.

El modelo base tiene 60.963.086 parametros y deriva de mmBERT-small (licencia MIT). Esta publicacion aporta ficheros GGUF (q8_0 y f32) junto a un runtime propio en C++ sobre ggml, sin dependencias de Python ni de ONNX Runtime, pensado para agentes de voz con deteccion de turnos. La relevancia practica esta en que permite integrar la logica de backchannel en programas nativos con baja huella de memoria (66,6 MB en q8_0) y sin pila Python.

Es importante senalar que estos GGUF no son modelos de lenguaje: solo funcionan con el runtime del repositorio y no pueden abrirse con llama.cpp, Ollama ni LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base mmBERT-small; clasificador de texto) |
| Parametros totales | 60.963.086 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q8_0, f32 |
| Idiomas soportados | 98 idiomas (multilingue) |
| Licencia | Apache 2.0 (modelo base mmBERT-small bajo MIT) |
| Formato de pesos | GGUF (libreria ggml) |
| Pipeline | text-classification |
| Etiquetas de salida | 14 reacciones de backchannel |
| Tamano de ficheros | q8_0: 66,6 MB; f32: 245,6 MB |
| Tamano del repositorio | 0,3 GB |
| Tokenizador | incluido en el fichero GGUF |

## Arquitectura y entrenamiento

No hay informacion detallada sobre la arquitectura interna ni sobre el proceso de entrenamiento en la informacion disponible. Los metadatos indican que el modelo base es mmBERT-small (MIT) y que esta publicacion es una cuantizacion de tetiai/euphon-backchannel-r, cuyo pipeline es text-classification con 14 clases de salida (reacciones de escucha) y soporte para 98 idiomas.

La innovacion tecnica destacable de esta version es el empaquetado: los pesos se serializan en GGUF y se acompanan de un runtime C++ sobre ggml con API de reactor conversacional (`start`, `push`, `react`). El autor reporta que el tokenizador incluido produce los mismos fragmentos que el modelo original en 5.880 textos repartidos por los 98 idiomas, y que la cuantizacion q8_0 mantiene la misma reaccion que el modelo float en el 100% de 60 textos de prueba reservados (21 a 259 fragmentos), con una diferencia maxima de puntuacion de 0,30; en f32 la diferencia es inferior a 0,0001. Las pruebas se realizaron en Linux x86-64 con GCC 13.

## Capacidades

- Clasificacion de texto orientada a reacciones de escucha: devuelve una de 14 etiquetas de backchannel con su puntuacion (por ejemplo, `empathy` con 0.940).
- Procesamiento incremental de fragmentos: acepta varios textos que componen un mismo turno, tal como los entrega un reconocedor de voz, y emite la reaccion correspondiente al final del ultimo fragmento.
- Soporte multilingue en 98 idiomas.
- Integracion en C++ mediante API de reactor por conversacion (`Reactor`), con carga unica del modelo por proceso.
- Reglas de comportamiento configurables: con el runtime por defecto aplica la misma regla "careful" y reaccion "late" que el paquete Python.
- Verificacion reproducible con `verify.py` frente a `reference.json`.
- No realiza generacion de texto, razonamiento, codigo ni tool calling: es exclusivamente un clasificador.

## Casos de uso

- Agentes de voz con escucha activa: el runtime recibe los fragmentos del ASR conforme llegan y decide si procede emitir un backchannel (por ejemplo, "empathy") al final del turno, lo que permite al agente sonar atento sin interrumpir.
- Deteccion de turnos en pipelines de telefonia o call centers: al clasificar la reaccion adecuada al final de cada fragmento, el sistema puede decidir cuando ceder la palabra o cuando insertar una senal de escucha.
- Asistentes embebidos en C++ sin Python: el enlace con `euphon_backchannel` en CMake permite compilar el clasificador dentro de aplicaciones nativas, con un fichero q8_0 de 66,6 MB y sin ONNX Runtime.
- Sistemas de atencion al cliente automatizada: el modelo aporta la capa de reaccion empatica sobre transcripciones multilingues, manteniendo el coste de inferencia muy bajo al ser un clasificador de 61 millones de parametros.
- Robotica social y avatares conversacionales: la API `start`/`push`/`react` encaja con bucles de audio en tiempo real donde se necesita una reaccion discreta y rapida al final de cada turno del usuario.
- Evaluacion y analisis de conversaciones: al clasificar la reaccion esperada en cada turno se puede medir la adecuacion de los backchannels de un agente o generar datos etiquetados para entrenar sistemas de turn-taking.
- Despliegue en dispositivos con recursos limitados: la variante q8_0 (66,6 MB) permite ejecutar el clasificador en equipos sin GPU y con poca memoria, manteniendo la misma etiqueta que el modelo float en las pruebas del autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de evaluacion aportados por el autor son de fidelidad de la cuantizacion:

| Fichero | Tamano | Misma reaccion que el original | Diferencia maxima en puntuaciones |
|---|---|---|---|
| `euphon-backchannel-r-q8_0.gguf` | 66,6 MB | 100% | 0,30 |
| `euphon-backchannel-r-f32.gguf` | 245,6 MB | 100% | inferior a 0,0001 |

Medido sobre 60 textos de prueba reservados (21 a 259 fragmentos) frente al modelo float. La equivalencia del tokenizador se verifico en 5.880 textos de los 98 idiomas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por tamano de fichero, q8_0 requiere del orden de 67 MB de memoria y f32 unos 246 MB, mas el overhead del runtime ggml.
- GPU recomendadas: no disponible; el autor solo documenta pruebas en Linux x86-64 con GCC 13, sin especificar GPU.
- Cabe en GPU de consumo: si, dado el tamano (66,6 MB en q8_0), cabe en cualquier GPU consumer moderna; no se indican modelos concretos.
- Opciones de despliegue: exclusivamente el runtime C++ del repositorio (`./build/euphon-backchannel-r -m <fichero.gguf> ...`), integrable via CMake con `add_subdirectory` y `target_link_libraries(... euphon_backchannel)`. No es compatible con llama.cpp, Ollama, LM Studio ni TGI.
- Latencia y throughput: no disponibles. El autor menciona una reaccion "late" por defecto, pero no publica cifras de latencia.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de clasificacion de backchannel ni datos de rendimiento frente a alternativas. Como referencia estructural, el propio modelo base tetiai/euphon-backchannel-r (formato original, con paquete Python) es la alternativa directa a esta version GGUF; la diferencia es el formato de pesos y el runtime (C++/ggml frente a Python).

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni mantiene conversaciones; solo clasifica reacciones de escucha.
- Los ficheros GGUF solo funcionan con el runtime del repositorio; llama.cpp, Ollama y LM Studio no pueden abrirlos.
- No hay informacion publicada sobre sesgos, riesgo de alucinacion (limitado al tratarse de clasificacion) ni sobre el proceso de entrenamiento del modelo base.
- La longitud de contexto no esta documentada; el comportamiento con turnos muy largos no es verificable con los datos disponibles.
- Aunque se declaran 98 idiomas, no se aportan metricas de precision por idioma.
- Licencia Apache 2.0 para esta publicacion; el modelo base mmBERT-small es MIT y se detalla en `THIRD_PARTY_NOTICES.md`. Conviene revisar dichos avisos antes de redistribuir.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, por lo que la validacion por parte de la comunidad es practicamente inexistente.
- CMake descarga ggml en una version fija, lo que puede afectar a la reproducibilidad en entornos con red restringida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tetiai/euphon-backchannel-r-GGUF
- Modelo base: https://huggingface.co/tetiai/euphon-backchannel-r
- ggml: https://github.com/ggml-org/ggml
