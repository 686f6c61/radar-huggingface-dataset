# resoajoe/room-audio-event-nano-v2

## Resumen

`room-audio-event-nano-v2` es un clasificador de eventos sonoros de tipo "nano" desarrollado por `resoajoe`, pensado para deteccion de eventos acusticos en entornos con reverberacion y ruido de sala. Es una actualizacion directa (drop-in) de `resoajoe/room-audio-event-nano`, con exactamente 47.159 parametros y un modelo ONNX de 188 KB, lo que lo situa en la categoria de modelos ultra-ligeros aptos para despliegue en dispositivos edge.

El problema que aborda es la perdida de rendimiento que sufren los clasificadores de audio cuando se trasladan de audio "limpio" de estudio a salas reales con respuesta al impulso y ruido ambiente. Para ello, el entrenamiento integra respuestas al impulso de sala medidas realmente (OpenSLR SLR28), ruido ambiente con relaciones senal-ruido de 5 a 25 dB, SpecAugment, Mixup y media movil exponencial de pesos (EMA). La evaluacion se ha realizado sobre 1.744 clips retenidos, tanto en audio limpio como en condiciones de reverberacion real con 68 salas no vistas.

Sus siete clases son `cough`, `speech`, `alarm`, `mechanical`, `door_steps`, `vocal_other` y `other`. La relevancia actual radica en su tamano minimo (188 KB en ONNX) combinado con una mejora medible en condiciones reverberantes: Macro-AP sube de 0,3101 a 0,3439 en salas reales no vistas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (clasificador de audio; modelo ONNX) |
| Parametros totales | 47.159 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (entrada fija: `(1, 1, 40, 98)`) |
| Tipos de cuantizacion | no disponible (distribucion en ONNX) |
| Idiomas soportados | no disponible (clasificacion de eventos, no texto) |
| Licencia | cc-by-4.0 |
| Formato de pesos | ONNX (188 KB) |

## Arquitectura y entrenamiento

No se ha publicado en la informacion disponible la arquitectura interna concreta del modelo (tipo de red, capas, mecanismo de agregacion temporal). Lo que si se detalla es el pipeline de preprocesado y entrada: la forma de entrada es `(1, 1, 40, 98)`, con ficheros `preproc.json` y `audio_frontend.py` compartidos con la version anterior `v1`, lo que garantiza compatibilidad de reemplazo directo. El modelo recibe un espectrograma o representacion de 40 bandas y 98 marcos temporales por pasada.

El entrenamiento utiliza respuestas al impulso de sala reales medidas (OpenSLR SLR28), ruido ambiente de sala con SNR entre 5 y 25 dB, SpecAugment sobre el dominio temporal/frecuencial, Mixup entre ejemplos y un esquema de media movil exponencial (EMA) de pesos. Los conjuntos de datos citados son FSD50K y RIRS_NOISES. No se especifica en la informacion proporcionada si hubo fases de ajuste fino supervisado adicionales, destilacion ni tecnicas de cuantizacion/compresion posteriores al entrenamiento.

## Capacidades

- Clasificacion de eventos sonoros en siete clases: `cough`, `speech`, `alarm`, `mechanical`, `door_steps`, `vocal_other` y `other`.
- Inferencia sobre audio con reverberacion de sala y ruido ambiente (SNR 10-20 dB en evaluacion).
- Resolucion de entrada fija `(1, 1, 40, 98)` con preprocesado estandarizado (`preproc.json`, `audio_frontend.py`).
- Politica de rechazo integrada: devuelve `unknown` si el RMS es inferior al suelo de ruido de sala + 6 dB o si el margen de softmax superior es inferior a 0,30.
- Compatibilidad completa como sustituto de `v1` (misma interfaz de entrada y misma politica de rechazo).
- No dispone de capacidades de generacion de texto, razonamiento, codigo, vision ni tool calling.

## Casos de uso

- Monitorizacion acustica de salas para deteccion de `alarm`: el modelo discrimina alarmas frente a ruido de fondo con AP de 0,413 en salas reales no vistas, lo que permite construir un aviso de bajo coste para entornos donde no se requiere sustitucion de alarma reglamentaria.
- Deteccion de `cough` en entornos domesticos o de oficina: con AP de 0,631 en limpio y 0,327 en salas reales no vistas, es adecuado para aplicaciones de bienestar no clinicas y para estudios epidemiologicos de baja sensibilidad en dispositivos con micrófono de bajo coste.
- Clasificacion de eventos `door_steps` en sistemas de seguridad domestica: la mejora de +0,058 de AP en salas reales permite detectar aperturas y pisadas en pasillos con ruido ambiente y reverberacion moderada.
- Deteccion de `mechanical` en mantenimiento predictivo de baja exigencia: el modelo clasifica sonidos de maquinaria con AP 0,410 en salas reales, util para prefiltrar grabaciones y enviar solo fragmentos candidatos a un modelo mayor en la nube.
- Segmentacion de `speech` frente a `vocal_other` en grabadoras automaticas y asistentes de voz: con AP de 0,547 y 0,593 en limpio, sirve como etapa de activacion previa para ahorrar computo en un ASR mayor.
- Clasificacion en dispositivos edge con presupuesto minimo de memoria: el fichero ONNX de 188 KB cabe en microcontroladores con cuantizacion de activaciones y permite ejecucion en CPU sin GPU.
- Estudio comparativo de robustez acustica en investigacion: el modelo, por su tamano minimo, actua como linea base reproducible para medir el efecto de perturbaciones reales de sala en tareas de event detection.
- Filtrado de datos para anotacion: dado que devuelve `unknown` de forma conservadora, puede usarse para descartar fragmentos silenciosos o ambiguos antes de enviar audio a anotadores humanos.

## Benchmarks y rendimiento

Los unicos datos de evaluacion publicados son del autor, sobre 1.744 clips retenidos. Se presentan dos condiciones.

| Condicion de evaluacion | v1 Macro-AP | v2 Macro-AP | Delta Macro-AP |
|---|---:|---:|---:|
| Reverberacion real no vista + ruido (SNR 10-20 dB) | 0,3101 | 0,3439 | +0,0338 |
| Audio de estudio limpio | 0,5300 | 0,5288 | -0,0012 |

Por clase, en salas reales no vistas (n = 1.744):

| Clase | v1 AP | v2 AP | Delta | mejor escalar barato AP |
|---|---:|---:|---:|---:|
| `cough` | 0,294 | 0,327 | +0,033 | 0,253 |
| `speech` | 0,285 | 0,294 | +0,009 | 0,144 |
| `alarm` | 0,369 | 0,413 | +0,044 | 0,245 |
| `mechanical` | 0,358 | 0,410 | +0,053 | 0,263 |
| `door_steps` | 0,349 | 0,407 | +0,058 | 0,229 |
| `vocal_other` | 0,343 | 0,362 | +0,019 | 0,221 |
| `other` | 0,173 | 0,194 | +0,021 | 0,190 |

Por clase, en audio de estudio limpio (n = 1.744):

| Clase | v1 AP | v2 AP | Delta | mejor escalar barato AP |
|---|---:|---:|---:|---:|
| `cough` | 0,605 | 0,631 | +0,025 | 0,271 |
| `speech` | 0,526 | 0,547 | +0,021 | 0,143 |
| `alarm` | 0,644 | 0,600 | -0,044 | 0,235 |
| `mechanical` | 0,454 | 0,433 | -0,021 | 0,393 |
| `door_steps` | 0,632 | 0,644 | +0,012 | 0,232 |
| `vocal_other` | 0,588 | 0,593 | +0,005 | 0,230 |
| `other` | 0,261 | 0,254 | -0,006 | 0,225 |

No se han publicado resultados de benchmarks en la informacion disponible para comparaciones con otros modelos externos (p. ej. PANNs, YAMNet, AST), ni metricas de latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: minimo, inferior a 50 MB con el fichero ONNX de 188 KB y los tensores intermedios de una entrada `(1, 1, 40, 98)`.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente. En GPU, cualquier modelo consumer (RTX 3060 o superior) ejecuta en microsegundos por inferencia.
- Cabe en GPU consumer y tambien en dispositivos sin GPU: Raspberry Pi, moviles, microcontroladores con compiladores ONNX o TensorFlow Lite, siempre que se respete el frontend de audio.
- Opciones de despliegue: ONNX Runtime (CPU, GPU, TensorRT), ejecucion en navegador via ONNX Runtime Web, y compilacion a TensorFlow Lite/Edge TPU mediante conversion manual. No se indica soporte nativo de vLLM, llama.cpp, Ollama ni TGI, que no aplica a este tipo de modelo.
- Latencia y throughput estimados: no disponible en la informacion proporcionada. Dado el tamano (47.159 parametros) y la entrada reducida, se espera una latencia por inferencia inferior a decenas de milisegundos en CPU, pero no hay medida publicada.

## Comparativa con modelos similares

No se ha proporcionado comparativa con modelos externos. La unica referencia publicada es la version anterior del mismo autor, que se resume a continuacion.

| Modelo | Parametros | Contexto/entrada | Macro-AP salas reales | Macro-AP limpio | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `resoajoe/room-audio-event-nano-v2` | 47.159 | `(1, 1, 40, 98)` | 0,3439 | 0,5288 | cc-by-4.0 | Hugging Face |
| `resoajoe/room-audio-event-nano` (v1) | no disponible | `(1, 1, 40, 98)` | 0,3101 | 0,5300 | no disponible | Hugging Face |

## Limitaciones y advertencias

- No es un dispositivo medico ni un sustituto de alarma clinica: el autor indica explicitamente que no se ha probado con microfonos reales de sala hospitalaria y que se requiere validacion en sala real antes de un despliegue en produccion.
- El rendimiento en salas reales no vistas es modesto (Macro-AP 0,3439), muy por debajo del rendimiento en audio limpio (0,5288). Cualquier uso en produccion debe documentar la degradacion esperada.
- La clase `other` tiene un AP de 0,194 en salas reales, muy inferior a la de las clases principales, lo que limita su uso como clase de rechazo por si sola; la clase `unknown` cubre solo los casos de silencio o margen bajo.
- La politica de rechazo devuelve `unknown` con un umbral de RMS y de margen de softmax fijos: no se ha validado la calibracion de estos umbrales en salas concretas.
- Rendimiento uneven por clase: en audio limpio la clase `alarm` empeora -0,044 respecto a v1 y `mechanical` -0,021; en funcion de la aplicacion puede ser preferible mantener v1 para audio limpio.
- No hay datos sobre sesgos por tipo de microfono, posicion en sala ni duracion de sala, ni sobre robustez frente a ruido de baja frecuencia o clipping.
- La licencia cc-by-4.0 permite uso comercial con atribucion, pero no incluye clausula de exencion de responsabilidad por uso sanitario.
- No se proporcionan datos de idiomas ni de contenido linguistico; la clase `speech` es generica y no distingue idioma.
- El repositorio tiene 0 descargas y 0 likes en la fecha de consulta, lo que indica ausencia de validacion externa todavia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/resoajoe/room-audio-event-nano-v2
- Version anterior: https://huggingface.co/resoajoe/room-audio-event-nano
- OpenSLR SLR28 (OpenSLR, Room Impulse Responses): https://www.openslr.org/28/
- FSD50K: https://zenodo.org/communities/fsd50k
- RIRS_NOISES (datos de respuesta al impulso y ruido, usados en entrenamiento): referencia habitual en la literatura de simulacion de espacios de MIT/Microsoft, sin enlace confirmado en la informacion disponible.
