# tetiai/euphon-backchannel-r-GGUF

## Resumen

Euphon Backchannel-R GGUF es la distribucion cuantizada en formato GGUF, con runtime propio en C++, del modelo Euphon Backchannel-R de tetiai. No es un modelo generativo de texto: es un clasificador de texto que, dado lo que el usuario ha dicho hasta el momento (y opcionalmente la ultima frase del agente), devuelve la reaccion de escucha ("backchannel") mas adecuada entre 14 posibles, como asentimiento, empatia o sorpresa.

El modelo original tiene un backbone mmBERT-small con 60.963.086 parametros y soporta 98 idiomas. La relevancia de esta version es de despliegue: elimina las dependencias de Python y ONNX Runtime y reduce el peso a 66,6 MB en cuantizacion q8_0 (frente a 245,6 MB en f32), lo que permite integrar la gestion de turnos y los estimulos de escucha en agentes de voz escritos en C++ o C.

Segun el autor, la cuantizacion q8_0 reproduce la misma reaccion que el modelo original en el 100% de 60 textos de prueba, con una diferencia maxima de 0,30 en las puntuaciones; la version f32 tiene una diferencia inferior a 0,0001. El repositorio ocupa 0,3 GB y el modelo se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador de texto sobre backbone mmBERT-small (transformer, segun el modelo base) |
| Parametros totales | 60.963.086 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q8_0 (66,6 MB) y f32 (245,6 MB) |
| Idiomas soportados | 98 idiomas (etiqueta multilingual) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria ggml; runtime propio en C++) |

## Arquitectura y entrenamiento

El modelo es un clasificador de 14 clases construido sobre un backbone mmBERT-small, con 60.963.086 parametros. El tokenizador esta embebido en el archivo GGUF y, segun el autor, produce los mismos segmentos que el original en 5.880 textos repartidos entre los 98 idiomas soportados. Esta version es una cuantizacion del modelo tetiai/euphon-backchannel-r y no reentrena los pesos.

El runtime en C++ usa ggml descargado por CMake en una version fija y expone una API (`euphon::ReactionModel`, `euphon::Reactor`) pensada para recibir texto parcial de un reconocedor de voz mediante `push()` y solicitar la reaccion con `react()`. Con la configuracion por defecto aplica la misma regla "careful" y la misma reaccion "late" que el paquete Python. Los detalles de datos de entrenamiento, composicion del dataset y si hubo ajuste con RLHF o DPO no estan disponibles en la informacion proporcionada; el autor remite a la model card del modelo original.

## Capacidades

- Clasificacion de texto en 14 reacciones de escucha (por ejemplo, `empathy`), con una puntuacion asociada, por ejemplo `{"type": "empathy", "score": 0.940}`.
- Gestion de turnos en agentes de voz: dado el texto acumulado del turno del usuario (fragmentos de ASR), decide la reaccion para el final del ultimo fragmento.
- Soporte de contexto de agente opcional: `start()` acepta la ultima frase del agente para condicionar la reaccion.
- Soporte multilingue en 98 idiomas.
- Procesamiento incremental de fragmentos, encaminado a funcionar con la salida en streaming de un reconocedor de voz.
- Integracion nativa en C++ mediante cabecera (`euphon_backchannel.h`) y libreria enlazable con CMake.
- Verificacion de builds con `verify.py` sobre los textos publicos de `reference.json`.

## Casos de uso

- Agentes de voz en produccion: el modelo recibe los fragmentos que emite el ASR y devuelve si conviene emitir un estimulo de escucha o una respuesta de empatia, lo que hace que el turno se sienta natural sin que el agente hable a destiempo.
- Integracion en telefonos y centralitas con backend en C++: al no requerir Python ni ONNX Runtime, se puede incrustar en un servicio ya escrito en C++ con solo enlazar `euphon_backchannel`.
- Aplicaciones en dispositivos con restricciones de memoria: el archivo q8_0 ocupa 66,6 MB y mantiene la misma reaccion que el modelo de referencia en las pruebas publicadas, por lo que es viable en sistemas empotrados o contenedores pequenos.
- Asistentes multilingues: la cobertura de 98 idiomas permite clasificar reacciones en mercados con varios idiomas sin desplegar un modelo distinto por idioma.
- Investigacion sobre toma de turnos y conversacion: los 14 tipos de reaccion y sus puntuaciones sirven como proxy cuantitativo para estudiar la sincronia conversacional en corpus de dialogo.
- Moderacion de la experiencia de usuario en IVR: detectar con `empathy` un mensaje como "mi padre esta en el hospital" permite activar rutas de atencion prioritaria.
- Integracion con pipelines propios de C/C++ en WebAssembly o sistemas nativos: la dependencia unica es ggml, lo que reduce la superficie de dependencias frente a un despliegue con ONNX Runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica medicion publicada es una comparacion de fidelidad de la cuantizacion frente al modelo original, sobre 60 textos de prueba (de 21 a 259 piezas) y donde el archivo f32 tiene una diferencia inferior a 0,0001:

| Archivo | Tamano | Misma reaccion que el original | Mayor diferencia en las puntuaciones |
|---|---|---|---|
| `euphon-backchannel-r-q8_0.gguf` | 66,6 MB | 100% | 0,30 |
| `euphon-backchannel-r-f32.gguf` | 245,6 MB | 100% | inferior a 0,0001 |

## Requisitos de hardware

- VRAM estimada: el modelo pesa 66,6 MB en q8_0 y 245,6 MB en f32; la inferencia probablemente se ejecuta en CPU, pero no se ha publicado una estimacion de VRAM o memoria necesaria en produccion.
- GPU recomendadas: no disponible. El autor no menciona aceleracion por GPU para este modelo.
- Cabe en GPU de consumo: no disponible. Con un tamano de 66,6 MB no hay impedimento de memoria, pero no se documenta el soporte de backend GPU en el runtime.
- Opciones de despliegue: unicamente el runtime C++ de este repositorio, construido con CMake sobre ggml (version fijada por CMake), enlazado con `euphon_backchannel`. El autor advierte explicitamente de que llama.cpp, Ollama y LM Studio no pueden abrirlo, porque no es un modelo de lenguaje.
- Compatibilidad de compilacion probada: Linux x86-64 con GCC 13.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han identificado modelos comparables publicados en la informacion disponible: se trata de un clasificador de reacciones de escucha con runtime propio, no de un LLM. La referencia mas cercana es el modelo original sin cuantizar.

| Aspecto | Euphon Backchannel-R GGUF | Euphon Backchannel-R (original) |
|---|---|---|
| Parametros | 60.963.086 | 60.963.086 |
| Formato | GGUF (q8_0, f32) | no disponible |
| Runtime | C++ sobre ggml, sin Python | paquete Python (segun el autor) |
| Tamano del artefacto | 66,6 MB (q8_0) / 245,6 MB (f32) | no disponible |
| Idiomas | 98 | 98 |
| Licencia | Apache 2.0 | no disponible en la informacion |

## Limitaciones y advertencias

- No es un modelo generativo: no se usa para generar texto, sino para clasificar en 14 reacciones. El uso de llama.cpp, Ollama o LM Studio esta explicitamente descartado.
- Cualquier sesgo del backbone mmBERT-small y de los datos de entrenamiento del modelo original se hereda; no hay un analisis de sesgos publicado en la informacion disponible.
- Riesgo de alucinacion: no aplica en el sentido habitual, pero las puntuaciones (por ejemplo 0,940) son calibraciones no auditadas en esta informacion, y la cuantizacion q8_0 introduce diferencias de hasta 0,30 en las puntuaciones, lo que exige no fijar umbrales demasiado estrictos.
- La evaluacion de fidelidad se realizo sobre 60 textos; el resto de las conclusiones de calidad depende de la model card del modelo original, no disponible aqui.
- La longitud maxima de contexto no esta documentada, un dato relevante para turnos largos.
- Licencia Apache 2.0: permite uso comercial con obligacion de atribucion y de conservar avisos; el modelo base mmBERT-small es MIT, segun `THIRD_PARTY_NOTICES.md`.
- El runtime solo se ha verificado en Linux x86-64 con GCC 13; no hay veredicto publicado sobre otras plataformas.
- La cuantizacion esta referida a una muestra de 60 textos entre 21 y 259 piezas; degradaciones en entradas muy cortas o muy largas no estan documentadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tetiai/euphon-backchannel-r-GGUF
- Modelo base: https://huggingface.co/tetiai/euphon-backchannel-r
- ggml: https://github.com/ggml-org/ggml
