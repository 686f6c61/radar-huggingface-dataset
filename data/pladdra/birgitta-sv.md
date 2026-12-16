# Pladdra/birgitta-sv

## Resumen

Birgitta es una voz sintética en sueco dentro de un modelo TTS multi-hablante basado en VITS y empaquetado para Piper, distribuido en formato ONNX por el usuario Pladdra. El modelo está pensado para entornos donde un modelo de 300 MB resulta excesivo: ocupa 23 MB en su variante recomendada, sintetiza a 22,05 kHz en mono y se ejecuta sobre CPU con ONNX Runtime, sin necesidad de GPU.

La relevancia práctica está en su relación calidad/tamaño/velocidad: con aproximadamente 17 millones de parámetros y cuantización int8 por canal (decodificador en fp32), alcanza una tasa de error de palabra del 4,1 % medida con KB-Whisper-large y 3,86 de naturalidad UTMOS, a unas 56 veces el tiempo real con 4 hilos en un portátil Apple Silicon. Se entrenó por destilación secuencial desde profesores como Kokoro-SV y Audio8-TTS-Realistic, partiendo del modelo sueco de KB-Lab como warm start.

La licencia Apache-2.0 cubre pesos, checkpoint, scripts y léxicos, pero la dependencia de fonemización (espeak-ng a través de piper-tts) es GPL-3, un detalle relevante para integraciones comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (TTS end-to-end, Piper), modelo multi-hablante con voz única identificada por speaker id 12 |
| Parametros totales | ~17 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS; no procesa contexto textual largo) |
| Tipos de cuantizacion | int8 por canal con decodificador fp32 (pcdec, recomendada), int8 por canal, int8 por tensor, fp32 |
| Idiomas soportados | sueco (sv); inserción de palabras en inglés detectada y fonemizada como inglés |
| Licencia | Apache-2.0 (pesos, checkpoint, scripts y léxicos); dependencia espeak-ng/piper-tts bajo GPL-3 |
| Formato de pesos | ONNX (con ficheros .onnx.json de configuración Piper) y checkpoint .ckpt fp32 de 288 MB para fine-tuning |

Otras especificaciones: frecuencia de muestreo 22,05 kHz mono; tamaño del repositorio 0,4 GB; variantes de pesos de 20 MB (int8), 23 MB (pcdec) y 67 MB (fp32).

## Arquitectura y entrenamiento

El modelo es una red VITS (variational inference with adversarial learning for end-to-end text-to-speech) dentro del ecosistema Piper, con un codificador de texto, un predictor de duración y un decodificador generativo que produce audio a 22,05 kHz. La voz Birgitta corresponde al speaker id 12 de un modelo estudiante multi-hablante pequeño.

El entrenamiento consistió en destilación a nivel de secuencia en cuatro etapas. Primero se partió de `kb-st-24000` de KB-Lab (licencia CC0) como warm start. Después se usaron dos profesores: Kokoro-SV (Apache-2.0, 12 voces, entrenado sobre datos CC0) para sueco general, nombres difíciles y palabras inglesas, y Audio8-TTS-Realistic (Apache-2.0) clonando la voz Birgitta (hablantes "A8" y su gemelo más vivo "A8L"). El estudiante solo ve audio de los profesores, nunca sus pesos. Los datos son frases en sueco escritas por un LLM (decenas de miles) más oleadas específicas de nombres, topónimos, préstamos, palabras con sj/tj e inserciones en inglés; cada clip se transcribe con KB-Whisper-large y se descarta si la tasa de error es demasiado alta. La mezcla final incluye aproximadamente 140 h de Audio8 (A8/A8L) y unas 20 000 muestras de Kokoro Ebba para pronunciación. El entrenamiento final hace fine-tuning solo del codificador de texto y el predictor de duración durante 6 000 pasos con el decodificador congelado, con promediado de pesos entre checkpoints (`avguw`). La cuantización int8 por canal se aplica tras el entrenamiento, dejando el decodificador en fp32.

## Capacidades

- Síntesis de voz en sueco a 22,05 kHz mono, con una voz concreta (speaker id 12).
- Normalización de texto: números, unidades, abreviaturas y expresiones matemáticas mediante `normalize.py`.
- Fonemización en sueco vía espeak-ng con capas de corrección y léxicos propios (`lexicon/`), incluyendo correcciones manuales de nombres y palabras con sj/tj.
- Detección y fonemización de palabras en inglés dentro de frases en sueco, o marcado explícito con corchetes (`[meeting]`).
- Ajuste de prosodia mediante parámetros de inferencia: `noise_scale`, `noise_w` y `length_scale` (recomendados 0,1 / 0,2 / 1,15).
- Ejecución en CPU con ONNX Runtime, sin requerir GPU.
- No dispone de tool calling, capacidades de agente, visión, audio de entrada ni modo de razonamiento: es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz en dispositivos embebidos: con 23 MB en ONNX y ejecución en CPU a 56x tiempo real con 4 hilos, cabe en Raspberry Pi o dispositivos con poca memoria y permite respuestas habladas en sueco sin GPU.
- Lectura de avisos y notificaciones en aplicaciones suecas: el modelo sintetiza frases cortas con baja latencia y normaliza números, unidades y abreviaturas, adecuado para leer importes, fechas o direcciones.
- Accesibilidad y lectores de pantalla: la ventana de 22,05 kHz mono y el bajo consumo de CPU permiten integrarlo en lectores de pantalla o aplicaciones de accesibilidad que leen contenido en sueco en tiempo real.
- Sistemas de atención telefónica o IVR en sueco: el modelo puede generar prompts y respuestas pregrabadas dinámicamente, con la posibilidad de corregir pronunciaciones de nombres propios mediante el léxico.
- Generación de audiolibros o contenido narrado en sueco: aunque la melodía es más plana que la voz humana (dispersión de tono de 2,3 semitonos frente a unos 3,6), el throughput de 56x permite procesar textos largos en pocos minutos.
- Integración en pipelines de CI/CD para pruebas de voz: el pequeño tamaño y la licencia Apache-2.0 facilitan incluirlo en tests automatizados de sistemas de voz en sueco.
- Prototipado rápido de interfaces conversacionales en sueco: el checkpoint de 288 MB permite fine-tuning adicional de la voz o adaptación a dominios concretos con los scripts incluidos.

## Benchmarks y rendimiento

Calidad automática sobre 300 frases de test (tasa de error de palabra con KB-Whisper-large; naturalidad con UTMOS, escala 1-5). Son diagnósticos automáticos, no valoraciones humanas.

| Variante | Tamano | Error de palabra | UTMOS |
|---|---|---|---|
| pcdec (recomendada) | 23 MB | 4,1 % | 3,86 |
| int8 por canal | 20 MB | 4,3 % | 3,77 |
| int8 por tensor | 20 MB | 4,9 % | 3,78 |
| fp32 | 67 MB | 3,9 % | 3,86 |
| Kokoro-SV Ebba (referencia, otro modelo) | 114 MB int8 | 4,0 % | 3,98 |

En 147 palabras difíciles aisladas (nombres, sonidos sj/tj), Birgitta se acerca más a la lectura del autor que Kokoro-SV Ebba (DTW de palabra 0,160 frente a 0,180, menor es mejor). El ruido entre ejecuciones es de aproximadamente ±0,5 puntos porcentuales, por lo que diferencias inferiores a 1 pp no son fiables.

Velocidad en CPU (portátil Apple Silicon, ONNX Runtime 1.31, ~25 s de texto, mejor de 3; RTFx = veces más rápido que tiempo real):

| Variante | MB | 4 hilos | 1 hilo |
|---|---|---|---|
| fp32 | 67 | 49x | 16x |
| int8 | 20 | 81x | 34x |
| int8pc | 20 | 80x | 34x |
| pcdec | 23 | 56x | 19x |

## Requisitos de hardware

- VRAM: no requiere GPU; ejecución en CPU con ONNX Runtime. El modelo ocupa entre 20 y 67 MB según la variante.
- GPU recomendadas: no aplica; el modelo está diseñado para CPU. ONNX Runtime con proveedor CPU es el modo soportado (fp16 ONNX no cargó en el proveedor CPU).
- Consumer GPU: irrelevante; cabe en cualquier CPU moderna, incluidos dispositivos embebidos.
- Opciones de despliegue: ONNX Runtime con el front-end de texto incluido en el Space (`1-space/`) y la librería `pladdra_speech`; dependencias `onnxruntime`, `numpy`, `num2words`, `soundfile` y `piper-tts==1.8.0` (espeak-ng, GPL-3).
- Latencia y throughput: 56x tiempo real con 4 hilos y 19x con 1 hilo en la variante pcdec; 81x con 4 hilos en int8. Medido en un portátil Apple Silicon; los números variarán según hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (WER / UTMOS) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Birgitta (pcdec) | ~17 M | no aplica | 4,1 % / 3,86 | Apache-2.0 (dependencia GPL-3) | ONNX, 23 MB |
| Kokoro-SV Ebba | no disponible | no aplica | 4,0 % / 3,98 | Apache-2.0 | 114 MB int8 |
| KB-Lab `kb-st-24000` (warm start) | no disponible | no aplica | no disponible | CC0 | Piper |

Birgitta es sustancialmente más pequeña que Kokoro-SV Ebba (23 MB frente a 114 MB int8) con una calidad automática cercana (4,1 % frente a 4,0 % de WER; 3,86 frente a 3,98 de UTMOS) y mejor rendimiento en palabras difíciles según la prueba DTW del autor. Frente al modelo base de KB-Lab, Birgitta añade la voz clonada de Birgitta y capas de corrección léxica, aunque no hay datos públicos de comparación directa.

## Limitaciones y advertencias

- La melodía es más plana que el habla natural: dispersión de tono de 2,3 semitonos frente a unos 3,6 de un lector humano, y sin acento de palabra tipo 2.
- Las frases completamente en inglés son más débiles que las suecas.
- Los nombres poco habituales pueden pronunciarse mal; la solución es añadirlos al léxico (`lexicon/user-fix.tsv`).
- El ruido entre ejecuciones es de ±0,5 pp en WER; diferencias menores de 1 pp no son fiables.
- La dependencia de fonemización espeak-ng vía piper-tts es GPL-3, lo que puede afectar a la distribución comercial aunque los pesos sean Apache-2.0.
- El modelo es solo TTS en sueco: no soporta otros idiomas como salida principal ni tareas de texto, razonamiento o visión.
- La cuantización int8 reduce ligeramente la calidad (hasta 0,8 pp de WER en int8 por tensor); la variante pcdec recupera calidad a costa de un ~30 % de velocidad.
- El modelo tiene 0 descargas y 1 like en Hugging Face en el momento de la consulta; es un proyecto reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Pladdra/birgitta-sv
- Space con el front-end de texto: carpeta `1-space/` dentro del repositorio (no se proporciona URL directa)
- Repositorio de scripts y receta de entrenamiento: carpeta `training/` dentro del repositorio
- Léxicos de pronunciación: carpeta `lexicon/` dentro del repositorio
- Modelo base KB-Lab `kb-st-24000`: no se proporciona URL directa en la información disponible
- Kokoro-SV: no se proporciona URL directa en la información disponible
- Audio8-TTS-Realistic: no se proporciona URL directa en la información disponible
