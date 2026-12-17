# robinkrystufek/gemma-4-E4B-it-INT8-PLE-G5

## Resumen

Gemma 4 E4B IT INT8 PLE G5 es un paquete de generacion de texto para Android arm64 derivado de google/gemma-4-E4B-it, cuantizado a INT8 y empaquetado en el formato `.litertlm` de LiteRT-LM para ejecutarse sobre la TPU del Google Tensor G5. Lo publica el usuario robinkrystufek y no es un modelo nuevo: es una redistribucion optimizada del modelo instructivo de Google DeepMind con las tablas de proyeccion de embeddings por capa (PLE) firmadas en INT8 y escalas FP32, junto con programas nativos compilados, tokenizador y metadatos de generacion.

El interes practico esta en que demuestra inferencia de un modelo de ~4B parametros totalmente en dispositivo sobre un SoC movil, con decodificacion especulativa mediante prediccion multi-token (MTP) fija de tres tokens y ventana de atencion local de 512 tokens sobre 4.096 posiciones globales. Se ofrecen dos variantes: una optimizada para el runtime complementario del autor (4,62 GB) con cache local cronologica de 640 slots para prefill y 576 para decode, y otra compatible con LiteRT-LM v0.20.2 sin modificar (5,34 GB), que fija el contexto en 4.096 tokens.

Es relevante ahora porque muestra el estado del arte en despliegue on-device de LLM sobre aceleradores NPU/TPU propietarios, con cifras de rendimiento medidas en un Pixel 10 Pro (Android 17) y una ruta de integracion reproducible mediante ADB y el runtime de Google Tensor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base google/gemma-4-E4B-it); empaquetado LiteRT-LM para TPU Tensor G5 |
| Parametros totales | No disponible de forma explicita; el nombre E4B indica ~4B efectivos |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 posiciones globales; ventana de atencion local de 512 tokens; cache local de 640 slots (prefill) y 576 slots (decode) en la variante optimizada |
| Tipos de cuantizacion | INT8 con escalas FP32 por fila de salida en la proyeccion PLE; codigos INT8 firmados |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (LiteRT-LM); dos ficheros: 4.618.505.088 bytes (optimizado) y 5.335.908.362 bytes (stock-compatible) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Gemma 4 en su variante instructiva E4B, desarrollado por Google DeepMind. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO. Lo que si se documenta es la capa de cuantizacion: la proyeccion de embeddings por capa (PLE) compartida de Google se conserva con los codigos INT8 firmados y las escalas FP32 originales, lo que permite cargar la tabla sin recuantizar y mantener la fidelidad numerica.

La innovacion tecnica del paquete es el binario nativo compilado para la TPU del Tensor G5, con dos modos de decodificacion: greedy y muestreo, ambos con prediccion multi-token (MTP) fija de tres tokens como mecanismo de decodificacion especulativa. La variante optimizada usa bloques de prefill de 128 tokens y soporta chat rodante que reutiliza prefijos exactos de prompt y puede expulsar turnos completos antiguos. La variante stock-compatible solo admite muestreo cuando MTP esta desactivado, por limitaciones de LiteRT-LM v0.20.2.

## Capacidades

- Generacion de texto en modo instructivo (IT) con decodificacion greedy y por muestreo (temperatura, top-p, top-k).
- Decodificacion especulativa mediante prediccion multi-token (MTP) fija de tres tokens.
- Chat multi-turno con reutilizacion de prefijos y expulsión de turnos antiguos (solo en la variante optimizada).
- Razonamiento de logica, termodinamica y prosa, segun los prompts de benchmark publicados.
- Ejecucion on-device en Android arm64 sobre TPU Tensor G5 y, en la variante stock, sobre el runtime LiteRT-LM con libreria de dispatch de Google Tensor.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento explicito.

## Casos de uso

- Asistente conversacional offline en movil: el modelo corre en la TPU del Tensor G5 con cache local de 640 slots y chat rodante, de modo que conversaciones largas pueden mantener contexto reciente y expulsar turnos antiguos sin reiniciar la sesion.
- Generacion de texto en aplicaciones Android sin conexion: al ejecutarse integramente en dispositivo, evita enviar prompts a la nube y cumple requisitos de privacidad en apps de notas, correo o mensajeria.
- Autocompletado y redaccion asistida en editores moviles: con 10-15 tok/s de decodificacion y latencia de primer token de ~0,4 s, es viable para sugerencias de frase cortas en tiempo real.
- Clasificacion y resumen de texto local: prompts de logica, termodinamica o prosa con prefill de 500-680 tok/s permiten procesar documentos cortos en menos de un segundo antes de generar la respuesta.
- Pruebas de integracion de LiteRT-LM en CI: la variante stock-compatible con LiteRT-LM v0.20.2 permite validar pipelines de despliegue en Android arm64 con un comando reproducible via ADB.
- Investigacion en decodificacion especulativa on-device: el paquete expone MTP fijo de tres tokens y comparativas frente a AICore Full Preview y GPU OpenCL, util para medir el impacto de la especulacion en TPU.
- Demos de inferencia en dispositivo para desarrolladores: el smoke test con `tensor-g5-smoke.pyz` instala el bundle y lanza un prompt corto, sirviendo como punto de partida para prototipos.

## Benchmarks y rendimiento

Medidos en un Pixel 10 Pro con Android 17 build `CP3A.261005.005`. Cada celda es mediana de tres conversaciones frescas por prompt, con formato decode tok/s / prefill o input-rate tok/s / primer token o texto en segundos. Las filas TPU usan MTP fijo de tres tokens.

| Stack | Logica | Termodinamica | Prosa |
|---|---:|---:|---:|
| Tensor G5 TPU (runtime optimizado) | 15,57 / 680 / 0,39 | 12,14 / 529 / 0,42 | 10,69 / 567 / 0,42 |
| Tensor G5 TPU (optimizado, muestreo: T 1.0, top-p 0.95, top-k 6) | 15,02 / 512 / 0,47 | 12,60 / 512 / 0,42 | 10,71 / 563 / 0,42 |
| Tensor G5 TPU (stock-compatible v0.20.2) | 11,28 / 540 / 0,31 | 7,37 / 455 / 0,36 | 7,83 / 496 / 0,36 |
| AICore Full Preview | 20,80 / ~547 / 0,76 | 16,55 / ~608 / 0,63 | 16,99 / ~632 / 0,99 |
| Referencia stock GPU (litert-community) | 13,02 / 226 / 0,62 | 8,90 / 195 / 0,65 | 8,95 / 213 / 0,65 |

En el panel de chat rodante de seis turnos del runtime optimizado, la mediana de primer texto no vacio fue de 1,52-1,54 s en respuestas dentro de contexto y de 4,75-4,77 s cuando el runtime expulsaba un turno antiguo. La mediana de tiempo de finalizacion fue de 8,14 / 4,85 s en contexto y de 11,41 / 8,67 s tras la expulsion, para greedy y MTP fijo de tres tokens respectivamente. Ambos modos de decodificacion coincidieron en IDs de prompt y salida y en digests de cache firmada, logit inicial y condicionamiento del asistente.

## Requisitos de hardware

- Inferencia exclusiva en dispositivo Android arm64 con TPU Tensor G5; no se documenta ejecucion en GPU de escritorio ni en CPU x86.
- Tamano en disco: 4,62 GB (variante optimizada) y 5,34 GB (stock-compatible); el repo completo ocupa 10,0 GB.
- Hardware de referencia: Pixel 10 Pro con Android 17 build `CP3A.261005.005`, con depuracion USB autorizada y ADB.
- Requiere el runtime complementario `tensor-g5-companion` (variante optimizada) o LiteRT-LM v0.20.2 compilado para Android arm64 con `libLiteRtDispatch_GoogleTensor.so` (variante stock).
- No cabe en GPU consumer: el paquete esta compilado para el dispatch de Google Tensor y el runtime LiteRT-LM, no para llama.cpp, vLLM, Ollama ni TGI.
- Throughput estimado: 15,57 tok/s de decode en logica y 10,69 tok/s en prosa con la variante optimizada; prefill de 529-680 tok/s; primer token en 0,39-0,42 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (decode tok/s, Pixel 10 Pro) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 E4B IT INT8 PLE G5 (optimizado) | ~4B (E4B) | 4.096 globales, ventana local 512 | 15,57 (logica) / 10,69 (prosa) | Apache 2.0 | Hugging Face, runtime complementario |
| Gemma 4 E4B IT INT8 PLE G5 (stock-compatible) | ~4B (E4B) | 4.096 fijos | 11,28 / 7,83 | Apache 2.0 | Hugging Face, LiteRT-LM v0.20.2 |
| AICore Full Preview | No disponible | No disponible | 20,80 / 16,99 | No disponible | Servicio del sistema en Pixel |
| Referencia stock GPU (litert-community) | ~4B (E4B) | No disponible | 13,02 / 8,95 | No disponible | Hugging Face, LiteRT-LM |

## Limitaciones y advertencias

- Dependencia fuerte de hardware: solo funciona en TPU Tensor G5 con Android arm64 y runtime especifico; no es portable a otras GPU ni a servidores.
- La variante stock-compatible no admite muestreo con MTP activado por limitaciones de LiteRT-LM v0.20.2; el muestreo exige desactivar la especulacion.
- El contexto global esta limitado a 4.096 posiciones y la atencion local a 512 tokens, lo que restringe tareas de contexto largo.
- El chat rodante expulsa turnos antiguos: la latencia de primer texto sube de ~1,5 s a ~4,8 s cuando hay expulsion, y se pierde informacion de turnos previos.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinacion; al ser un modelo de ~4B, el riesgo de alucinacion en tareas factuales es relevante y debe validarse.
- La licencia Apache 2.0 del paquete no exime de verificar los terminos del modelo base google/gemma-4-E4B-it y de las librerias de dispatch de Google Tensor.
- El paquete incluye programas nativos compilados y requiere descargar artefactos de GitHub y Hugging Face autenticados; conviene auditar la procedencia antes de usarlo en produccion.
- El numero de descargas (23) y likes (0) indica un artefacto muy reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/robinkrystufek/gemma-4-E4B-it-INT8-PLE-G5
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Runtime complementario: https://github.com/robinkrystufek/tensor-g5-companion
- Release del runtime complementario: https://github.com/robinkrystufek/tensor-g5-companion/releases/tag/v0.1.0
- LiteRT-LM JNI release: https://github.com/robinkrystufek/litert-lm-tensor-g5/releases/tag/v0.20.2-g5.1
- LiteRT-LM upstream v0.20.2: https://github.com/google-ai-edge/LiteRT-LM/tree/v0.20.2
- Guia de LiteRT-LM NPU: https://developers.google.com/edge/litert/next/litert_lm_npu
- Referencia stock GPU: https://huggingface.co/litert-community/gemma-4-E4B-it-litert-lm/blob/main/gemma-4-E4B-it.litertlm
