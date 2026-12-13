# OpenVoiceOS-Model-Exports/precise-hey-scout-loom

## Resumen

Precise `hey_scout` para loom es una exportación del modelo de detección de palabra de activación (wake word) `hey_scout`, originalmente publicado por OpenVoiceOS dentro de su familia Precise-lite, convertido al formato GGUF con grafos compatibles con el runtime `loom-py-rt`. No es un modelo de lenguaje: es un clasificador binario de audio que decide, a partir de una ventana de muestras PCM, si se ha pronunciado la frase de activación "hey scout". Lo mantiene el repositorio OpenVoiceOS-Model-Exports y su propósito es integrarse en el ecosistema de asistentes de voz de OpenVoiceOS mediante el plugin `ovos-ww-plugin-loom`.

El modelo se distribuye como tres artefactos GGUF complementarios: un extractor de características MFCC por trama, un clasificador que opera sobre las últimas 29 tramas y un grafo de ventana completa que produce la misma puntuación en una sola llamada. El recuento de parámetros real disponible en safetensors es de 2264, coherente con un modelo de activación ligerísimo diseñado para ejecutarse en tiempo real en hardware modesto.

Su relevancia actual es acotada pero concreta: ofrece una alternativa al runtime ONNX para quienes ya trabajan con el stack loom, con paridad numérica verificada frente a onnxruntime sobre el fichero ONNX original. La licencia figura como "other" y el repositorio de origen no incluye fichero de licencia, por lo que su uso comercial requiere verificación previa de los términos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de deteccion de wake word (Precise-lite) exportada como grafos GGUF para loom-py-rt |
| Parametros totales | 2264 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de audio de 24000 muestras (1,5 s) en el grafo completo, tramas de 1600 muestras en el extractor |
| Tipos de cuantizacion | no disponible (los ficheros se distribuyen como GGUF; no se detalla la precision interna) |
| Idiomas soportados | no disponible (deteccion de una frase concreta, "hey scout") |
| Licencia | other (el repositorio de origen no incluye fichero de licencia) |
| Formato de pesos | GGUF (tres grafos: `precise_frame.gguf`, `hey_scout_classifier.gguf`, `hey_scout_fullwindow.gguf`) |

## Arquitectura y entrenamiento

El modelo procede de Precise-lite, la arquitectura ligera de deteccion de palabras de activacion de Mycroft, y se ha exportado a GGUF para el runtime `loom-py-rt`. La canalizacion se divide en dos etapas: `precise_frame.gguf` recibe 1600 muestras en coma flotante y emite 13 valores MFCC (expuestos como `m.embed`); `hey_scout_classifier.gguf` toma las ultimas 29 tramas aplanadas (29 x 13) y devuelve la pareja [no-wake, wake] mediante `m.speech2class.infer`. Existe ademas un grafo de ventana completa, `hey_scout_fullwindow.gguf`, que acepta 24000 muestras (1,5 s) y produce la misma puntuacion en una sola llamada, con mayor coste por salto.

El flujo de inferencia recomendado genera una trama por cada 800 muestras nuevas a partir de las ultimas 1600, y puntua las ultimas 29 tramas con el clasificador; el plugin `ovos-ww-plugin-loom` emplea los grafos divididos. No se dispone de informacion sobre el dataset de entrenamiento, el numero de horas de audio, la composicion de positivos y negativos ni si hubo aumentacion de datos. La model card unicamente documenta la paridad de puntuaciones con onnxruntime sobre el ONNX de origen usando el extractor MFCC de sonopy, con las diferencias medidas recogidas en `parity.json` y el script de extraccion en la carpeta `export/`.

## Capacidades

- Deteccion de la palabra de activacion "hey scout" en flujo de audio continuo.
- Extraccion de caracteristicas MFCC por trama (13 coeficientes) mediante un grafo GGUF independiente.
- Clasificacion binaria wake / no-wake sobre una ventana deslizante de 29 tramas.
- Puntuacion de ventana completa en una sola llamada (1,5 s de audio) como alternativa de mayor coste.
- Integracion con el ecosistema OpenVoiceOS a traves de `ovos-ww-plugin-loom`.
- Paridad numerica verificada con onnxruntime sobre el ONNX original.
- No soporta generacion de texto, razonamiento, codigo, vision, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Activacion por voz en asistentes OpenVoiceOS: el plugin `ovos-ww-plugin-loom` consume los grafos divididos para detectar "hey scout" en el flujo de microfono y despertar al asistente con el minimo consumo de CPU.
- Sustitucion del runtime ONNX en despliegues existentes: equipos que ya usan Precise-lite pueden migrar a loom-py-rt manteniendo las puntuaciones, gracias a la paridad documentada en `parity.json`.
- Dispositivos embebidos con recursos limitados: con 2264 parametros y tramas de 1600 muestras, el modelo cabe en microcontroladores y SBC (Raspberry Pi y similares) sin acelerador dedicado.
- Procesamiento por tramas de bajo coste: el flujo de una trama cada 800 muestras nuevas permite un consumo constante y predecible, adecuado para audio siempre activo.
- Validacion y depuracion de pipelines de audio: el grafo de ventana completa sirve como referencia para comparar puntuaciones contra la ruta incremental de los grafos divididos.
- Investigacion en deteccion de wake words: el par extractor MFCC + clasificador constituye una linea base reproducible para experimentar con nuevas frases o arquitecturas ligeras.
- Filtrado previo en sistemas de reconocimiento de voz: descartar audio sin la frase de activacion antes de invocar un ASR mas costoso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica documentada es la paridad de puntuaciones con onnxruntime sobre el ONNX de origen, cuyas diferencias medidas se recogen en `parity.json` del repositorio.

## Requisitos de hardware

- VRAM estimada: practicamente nula; con 2264 parametros el modelo ocupa unos pocos kilobytes en memoria, muy por debajo de 1 MB.
- GPU recomendadas: no requiere GPU; el modelo esta pensado para ejecucion en CPU.
- Cabe en cualquier GPU de consumo, asi como en CPU de escritorio, SBC y microcontroladores.
- Opciones de despliegue: runtime `loom-py-rt` con los ficheros GGUF; el plugin `ovos-ww-plugin-loom` para el stack OpenVoiceOS.
- Latencia y throughput: no disponibles; la model card solo indica que el grafo de ventana completa tiene mayor coste por salto que la ruta de grafos divididos.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Precise `hey_scout` para loom | 2264 | Wake word Precise-lite exportada a GGUF | GGUF (loom-py-rt) | other | Hugging Face, OpenVoiceOS-Model-Exports |
| Precise-lite `hey_scout` original | no disponible | Wake word Precise-lite | ONNX | no disponible (sin fichero de licencia en origen) | OpenVoiceOS/precise-lite-models |
| Otros modelos Precise-lite de OpenVoiceOS | no disponible | Wake word Precise-lite | ONNX | no disponible | OpenVoiceOS/precise-lite-models |

No se dispone de datos de rendimiento comparativo entre estas variantes; la unica relacion documentada es la paridad de puntuaciones entre la exportacion loom y el ONNX de origen.

## Limitaciones y advertencias

- Ambito funcional restringido: solo detecta la frase "hey scout"; no realiza transcripcion, generacion ni ninguna otra tarea.
- Licencia incierta: la licencia figura como "other" y el repositorio de origen no incluye fichero de licencia, por lo que el uso comercial exige revisar los terminos de `OpenVoiceOS/precise-lite-models` antes de desplegar.
- Riesgo de falsos positivos y falsos negativos inherente a cualquier detector de wake word; no se publican tasas de error ni curvas DET en la informacion disponible.
- Sensibilidad al entorno acustico y al microfono no documentada; el rendimiento puede degradarse con ruido de fondo o canales distintos de los usados en el desarrollo.
- Dependencia del extractor MFCC de sonopy para reproducir la paridad con onnxruntime; desviaciones en el front-end de caracteristicas pueden alterar las puntuaciones.
- Sin informacion sobre sesgos demograficos o acentuales en la deteccion; no hay datos de evaluacion por subgrupos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, lo que limita la validacion por parte de la comunidad.
- No apto para tareas de lenguaje natural: carece de vocabulario, contexto textual y capacidad de instruccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenVoiceOS-Model-Exports/precise-hey-scout-loom
- Repositorio de modelos de origen: https://huggingface.co/OpenVoiceOS/precise-lite-models
