# sorekuk/hermes-wake-pl

## Resumen

`hermes-wake-pl` es un detector de palabra de activacion (wake-word) para el termino polaco "hermes", desarrollado por el autor del proyecto hermes-l05g (usuario de Hugging Face `sorekuk`). No es un modelo de lenguaje generativo, sino una sonda temporal lineal (linear temporal probe) muy pequena que se aplica sobre los embeddings congelados del encoder de `faster-whisper-large-v3-turbo` y se exporta como una cabeza ONNX de apenas 36.245 bytes.

El modelo resuelve un problema concreto de ingenieria: abrir una sesion de asistente de voz local ante una palabra clave, de forma fiable y con latencia baja, antes de invocar un ASR completo (Whisper) para la transcripcion y el endpointing. Su relevancia radica en que demuestra un patron de reutilizacion de encoders de ASR ya disponibles en produccion para tareas de keyword spotting, sin reentrenar el encoder y con un artefacto de despliegue minimo.

La pieza entrenable es unicamente la cabeza lineal (una operacion `Gemm` seguida de `Squeeze`), mientras que el encoder de Whisper `large-v3-turbo` se ejecuta en `int8` sobre CUDA como proveedor de caracteristicas. El repositorio no redistribuye ni el encoder ni audio de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sonda temporal lineal (Gemm + Squeeze) sobre embeddings congelados del encoder de `faster-whisper-large-v3-turbo` |
| Parametros totales | No disponible (la cabeza ONNX ocupa 36.245 bytes; el encoder de Whisper no forma parte del repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa flujos de audio de 16 kHz mono y emite una puntuacion cada 0,24 s) |
| Tipos de cuantizacion | Encoder de Whisper en `int8` sobre CUDA; cabeza ONNX en su formato exportado (no se detallan otras cuantizaciones) |
| Idiomas soportados | Polaco (`pl`) |
| Licencia | MIT (pesos, repositorio y codigo asociado) |
| Formato de pesos | ONNX (`hermes_win_linear_dyn.onnx`) y `weights_folded.npz` |

## Arquitectura y entrenamiento

El modelo sigue un esquema de "linear probe": el encoder de Whisper `large-v3-turbo` (proveido por `faster-whisper`, bajo licencia MIT) permanece congelado y se ejecuta en `int8` sobre CUDA para calcular las caracteristicas `B_k`; sobre esas caracteristicas se aplica una cabeza lineal temporal exportada a ONNX que produce un logit crudo. La cabeza emplea operaciones `Gemm` y `Squeeze` y se ejecuta en CPU mediante `onnxruntime` (`CPUExecutionProvider`). El modelo emite una puntuacion cada 0,24 s y aplica un cooldown de 9 filas, equivalente a 2,16 s, con un umbral por defecto de logit crudo de 12,79725170135498.

Los datos de entrenamiento provienen, segun la declaracion del autor, de una combinacion de voz real y voz sintetica. Para evaluacion y calibracion se emplean conjuntos negativos de terceros que no se redistribuyen: FLEURS `pl_pl` (CC BY 4.0) y 348 clips negativos congelados de AudioSet (`agkphysics/AudioSet`, anotaciones CC BY 4.0, audio subyacente de YouTube). No se detalla el numero de tokens, horas de audio, ni si se aplicaron tecnicas de RLHF o DPO (no aplicables en el sentido habitual a un detector de palabra clave). No se han publicado innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Deteccion de la palabra clave polaca "hermes" sobre flujos de microfono de 16 kHz mono.
- Puntuacion por logit crudo cada 0,24 s, apta para umbralizacion y confirmacion por frames consecutivos.
- Integracion como front-end de apertura de sesion en un puente de altavoz local (Hermes L05G), previo al ASR de Whisper y al endpointing.
- Inferencia ligera en CPU para la cabeza ONNX, con el calculo de caracteristicas delegado en CUDA.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision, audio generativo, tool calling ni agentes multi-paso; su alcance es exclusivamente de keyword spotting binario.
- Multilenguaje limitado al polaco.

## Casos de uso

- Apertura de sesion en asistentes de voz locales: el detector activa el flujo de ASR solo cuando se pronuncia "hermes", reduciendo el consumo de Whisper frente a una escucha continua permanente.
- Front-end de un puente de altavoz tipo cliente fino: el cliente envia PCM a 16 kHz y el servidor ejecuta la cabeza ONNX en CPU, con el encoder en GPU, para decidir si se abre sesion.
- Despertar de dispositivos embebidos con GPU compartida: al reutilizar el encoder de Whisper ya cargado en el servidor, no se anade memoria de GPU adicional mas alla de la cabeza de 36 KB.
- Filtrado previo de audio en pipelines de transcripcion: se descartan segmentos que no contienen la palabra clave antes de invocar la transcripcion completa, ahorrando computo.
- Investigacion sobre linear probing en encoders de ASR: sirve como referencia reproducible de como una cabeza lineal sobre embeddings congelados de Whisper resuelve una tarea de clasificacion temporal.
- Evaluacion de umbrales y calibracion de wake-words: el repositorio incluye `eval/` con metadatos y matrices de puntuaciones, util para replicar el umbral por defecto y el cooldown de 2,16 s.
- Prototipado de asistentes en polaco: permite validar el ciclo completo wake-word + ASR + endpointing con licencia MIT y sin dependencias propietarias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el encoder `faster-whisper` `large-v3-turbo` en `int8` sobre CUDA es el componente que consume VRAM, mientras que la cabeza ONNX de 36.245 bytes se ejecuta en CPU.
- GPU recomendadas: no se especifican modelos concretos; el autor indica CUDA para el encoder y CPU (`CPUExecutionProvider`) para la cabeza. Cualquier GPU con soporte CUDA apta para Whisper `large-v3-turbo` en `int8` es suficiente.
- GPU de consumo: no disponible; aunque la cabeza cabe en cualquier CPU, el encoder de Whisper `large-v3-turbo` en `int8` requiere memoria de GPU considerable (no cuantificada en la informacion proporcionada).
- Opciones de despliegue: `faster-whisper` (CTranslate2) para el encoder, `onnxruntime` en CPU para la cabeza y el puente de altavoz del repositorio GitHub companion.
- Latencia y throughput: emite una puntuacion cada 0,24 s; cooldown de 9 filas (2,16 s). No se proporcionan cifras de throughput ni latencia extremo a extremo.

## Comparativa con modelos similares

| | `hermes-wake-pl` (este modelo) | `hey_hermes.tflite` (Nous Research) |
|---|---|---|
| Origen | Entrenado por el autor del proyecto (sonda lineal sobre encoder de Whisper `large-v3-turbo`) | Modelo de Nous Research en `NousResearch/hermes-agent` (pipeline openWakeWord) |
| Frase / idioma | Polaco "hermes" | Ingles "hey hermes" |
| Tamano / formato | 36.245 bytes, ONNX (`Gemm` + `Squeeze`), logit crudo | 206.764 bytes, TFLite, etiqueta `hey_hermes` |
| Motor y hardware | `faster-whisper` `large-v3-turbo` `int8` en CUDA + cabeza ONNX en CPU | `pyopen-wakeword` en CPU unicamente (cero VRAM) |
| Licencia | MIT | MIT (openWakeWord / pyopen-wakeword Apache-2.0) |
| Estilo de umbral | Logit crudo (por defecto 12,79725170135498), cooldown de 9 filas (2,16 s) | Puntuacion en escala 0-1 (por defecto 0,6) + 3 frames de confirmacion |

## Limitaciones y advertencias

- Alcance estrictamente limitado a la palabra "hermes" en polaco; no es un ASR ni un modelo generativo.
- Depende de `faster-whisper` `large-v3-turbo` en tiempo de inferencia; el encoder no se redistribuye y debe descargarse de Hugging Face.
- El umbral por defecto se expresa como logit crudo, no como probabilidad, lo que exige recalibracion si se cambia de encoder o de dominio acustico.
- Riesgo de falsos positivos y negativos en entornos ruidosos; no se publican tasas de error (no disponibles).
- Los datos de entrenamiento son reales y sinteticos, sin cifras de volumen; existe riesgo de sesgo hacia las condiciones acusticas del corpus utilizado.
- Los conjuntos negativos de evaluacion (FLEURS `pl_pl` y AudioSet) no se redistribuyen; su uso externo esta sujeto a CC BY 4.0 y a los terminos de YouTube y derechos de los creadores originales para AudioSet.
- Licencia MIT permite uso comercial, redistribucion y modificacion, siempre que se incluya el aviso de copyright y permiso; el encoder de terceros conserva su propia licencia MIT.
- Repositorio sin descargas ni likes en el momento de la ficha (0 descargas, 0 likes) y creado el 2027-01-01; no hay evidencia de uso en produccion fuera del puente del propio autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sorekuk/hermes-wake-pl
- Repositorio GitHub companion (codigo, entrenamiento, evaluacion, puente de altavoz, documentacion): https://github.com/handmade0octopus/hermes-l05g
- Encoder de terceros `faster-whisper-large-v3-turbo`: https://huggingface.co/mobiuslabsgmbh/faster-whisper-large-v3-turbo
- Dataset FLEURS (`pl_pl`): https://huggingface.co/datasets/google/fleurs
- Dataset AudioSet (copia en HF): https://huggingface.co/datasets/agkphysics/AudioSet
- Proyecto openWakeWord: https://github.com/dscripka/openWakeWord
- Modelo ingles de referencia `hey_hermes.tflite` (Nous Research): https://github.com/NousResearch/hermes-agent
