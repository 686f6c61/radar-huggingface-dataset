# ttsfree/mirror-mrryoutchengdev-khmer-voice-tts-small

## Resumen

`ttsfree/mirror-mrryoutchengdev-khmer-voice-tts-small` es un espejo no modificado de los ficheros de inferencia que el servicio TTSFree4U descarga del repositorio original `mrryoutchengdev/khmer-voice-tts-small`. El modelo subyacente es un sistema de texto a voz (TTS) para jemer (khmer) basado en VITS y empaquetado en formato ONNX, pensado para inferencia offline en CPU y para su integracion en una aplicacion Android llamada `khmer-voice`.

El paquete incluye un modelo multi-hablante de 6 voces (`khmer_multi_v1.onnx`, 22.050 Hz mono, exportado desde `Lykheang/khmer_vits_tts_v1` y entrenado sobre el corpus DDD Khmer de 36,6 horas con 10 hablantes) y dos voces heredadas: una femenina de 22.050 Hz (`model.onnx`, derivada de `sengtha/khmer-tts-female-v2`) y una masculina de 16.000 Hz (`male.onnx`, derivada de `sengtha/khmer-tts-male-v2`).

Su relevancia es logistica mas que tecnica: el espejo fija las revisiones del origen y verifica los ficheros por SHA-256 para que las voces sigan funcionando si el repositorio original se mueve. No aporta pesos nuevos ni cambios de arquitectura; la licencia aplicable es CC BY-SA 4.0, con las obligaciones de atribucion y share-alike que ello implica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (modelo generativo TTS extremo a extremo, multi-hablante en la variante `khmer_multi_v1`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de texto fonemizada/grapemas; no es un modelo de contexto) |
| Tipos de cuantizacion | no disponible (los artefactos distribuidos son ficheros ONNX, sin variantes cuantizadas publicadas en esta ficha) |
| Idiomas soportados | jemer (km) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX (ONNX Runtime; `khmer_multi_v1.onnx`, `model.onnx`, `male.onnx`) mas metadatos JSON (`khmer_multi_v1_meta.json`, `tts_meta.json`, `male_meta.json`, `coqui_config.json`) |

Datos adicionales del paquete:

| Aspecto | Valor |
|---|---|
| Frecuencia de muestreo | 22.050 Hz mono (multi-hablante y voz femenina); 16.000 Hz mono (voz masculina) |
| Vocabulario | 81 simbolos en `khmer_multi_v1_meta.json`; graphemas con simbolo blank `@` en la voz femenina heredada |
| Hablantes | Mapa de speaker IDs `0..9` en el paquete multi-hablante (6 voces etiquetadas de uso) |
| Tamano del repositorio | 0,1 GB |
| Fichero principal | `khmer_multi_v1.onnx`, 120.937.325 bytes |
| Revision del origen fijada | `decacbba0931473c702ace5a2bd9e220859cb862` |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo multi-hablante es una exportacion a ONNX de `Lykheang/khmer_vits_tts_v1`, una implementacion VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) con soporte de multiples hablantes mediante el parametro `sid` y escalas nativas de VITS (`length_scale`, `noise_scale`, `noise_scale_w`). Se entreno sobre el corpus Khmer ASR Cultural Dataset de Digital Divide Data: 36,6 horas de audio con 10 hablantes. La exportacion anade ejes dinamicos en ONNX para permitir longitudes variables de entrada.

Las voces heredadas proceden de otros dos modelos: `model.onnx` se reempaqueto desde `sengtha/khmer-tts-female-v2` (Coqui TTS / VITS, corpus DDD-Cambodia, con `length_scale=1.15`, `noise_scale=0.5`, `noise_scale_w=0.6`) y `male.onnx` se exporto desde `sengtha/khmer-tts-male-v2` (VITS en formato Transformers, 16 kHz). No se documenta el numero de tokens, la composicion exacta del dataset ni el uso de tecnicas de ajuste como RLHF o DPO, que en un modelo VITS no resultan aplicables en el sentido habitual. Tampoco se describe decodificacion especulativa ni attention lineal.

## Capacidades

- Sintesis de voz en jemer (khmer) a partir de texto con graphemas jemer.
- Paquete multi-hablante con seleccion de voz mediante `sid`, lo que permite generar hasta 6 voces distintas con un mismo fichero ONNX.
- Control de prosodia a traves de las escalas VITS (`length_scale` para velocidad, `noise_scale` y `noise_scale_w` para variabilidad).
- Inferencia offline en CPU mediante ONNX Runtime, sin dependencia de red.
- Integracion directa en Android (`OfflineKhmerTts.kt` del proyecto `khmer-voice`) mediante URLs de resolucion de ficheros del repositorio.
- Voces heredadas separadas por genero: femenina (22.050 Hz) y masculina (16.000 Hz).
- No dispone de tool calling, soporte de agentes, razonamiento multi-paso, vision ni audio de entrada; es exclusivamente un modelo de sintesis.

## Casos de uso

- Aplicacion movil offline de lectura en voz alta: el fichero `khmer_multi_v1.onnx` de 120 MB se integra en una APK Android y sintetiza frases jemer sin conexion, lo que resulta adecuado para regiones con conectividad limitada.
- Avisos y notificaciones accesibles: generar audio para personas con discapacidad visual o baja alfabetizacion leyendo textos jemer desde servicios como notificaciones, recordatorios o mensajes de sistema.
- Narracion de contenido educativo: sintetizar lecciones, articulos o material de aprendizaje en jemer con multiples voces para dinamizar el audio.
- Interface de voz en aplicaciones locales: dar salida hablada a asistentes o bots que interactuen con usuarios jemeres, aprovechando las 6 voces para diferenciar personajes o roles.
- Prototipado de voice packs TTS: usar el paquete multi-hablante como base para experimentar con cambios de prosodia (`length_scale`, `noise_scale`) antes de pasar a un entrenamiento propio.
- Localizacion de audiolibros y podcasts de bajo coste: convertir guiones jemer en audio con voz masculina o femenina segun el publico objetivo, ejecutando la sintesis en servidores CPU sin GPU dedicada.
- Evaluacion comparativa de TTS jemer: emplear las voces heredadas (femenina 22.050 Hz y masculina 16.000 Hz) como lineas base frente a nuevos modelos VITS entrenados con el corpus DDD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo esta disenado para ejecucion en CPU via ONNX Runtime. El fichero principal pesa aproximadamente 120,9 MB, por lo que cabe holgadamente en memoria de cualquier dispositivo movil moderno.
- GPU recomendadas: no se documentan requisitos de GPU; para CPU se recomienda un procesador ARM de gama media o superior en Android y cualquier x86-64 moderno en escritorio.
- Cabe en consumer GPU y en dispositivos de gama baja: si, al ser un modelo de ~120 MB en ONNX puede ejecutarse en CPU; no se han publicado requisitos minimos de RAM.
- Opciones de despliegue: ONNX Runtime (Python, Android, C++/C#), integracion en aplicaciones Android mediante `OfflineKhmerTts.kt`, y carga directa de los ficheros ONNX por URL del repositorio. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a un modelo TTS.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la informacion disponible. Como referencia cualitativa del propio ecosistema, el repositorio cita `mrryoutchengdev/khmer-voice` como proyecto consumidor y los modelos origen `Lykheang/khmer_vits_tts_v1`, `sengtha/khmer-tts-female-v2` y `sengtha/khmer-tts-male-v2` como base de las voces incluidas.

| Modelo | Tipo | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|
| `ttsfree/mirror-mrryoutchengdev-khmer-voice-tts-small` | VITS ONNX multi-hablante | Jemer | CC BY-SA 4.0 | Espejo en Hugging Face (0 descargas) |
| `mrryoutchengdev/khmer-voice-tts-small` | VITS ONNX multi-hablante | Jemer | CC BY-SA 4.0 | Repositorio original |
| `Lykheang/khmer_vits_tts_v1` | VITS (origen de `khmer_multi_v1`) | Jemer | CC BY-SA 4.0 | Repositorio origen |
| `sengtha/khmer-tts-female-v2` / `sengtha/khmer-tts-male-v2` | VITS / Coqui TTS | Jemer | CC BY-SA 4.0 (femenina); no especificada (masculina) | Repositorios origen |

## Limitaciones y advertencias

- Es un espejo, no un modelo nuevo: cualquier problema del repositorio original se reproduce aqui; los derechos pertenecen a los autores originales.
- Licencia CC BY-SA 4.0: obliga a atribucion y a compartir bajo la misma licencia cualquier obra derivada; conviene revisar compatibilidad antes de usarlo en productos comerciales propietarios.
- La voz masculina heredada (`male.onnx`) procede de `sengtha/khmer-tts-male-v2` con licencia upstream no especificada, lo que anade incertidumbre legal a su uso comercial.
- La model card menciona ademas material de Meta MMS-TTS (CC BY-NC 4.0, solo uso no comercial) y de `willwade/mms-tts-multilingual-models-onnx`; aunque no se distribuyen en este repo, si el pipeline los usa hay que retirarlos antes de monetizar.
- El modelo solo cubre jemer: no hay soporte multilingue documentado.
- La salida de audio depende de la calidad del corpus DDD (36,6 h, 10 hablantes) y no se documentan evaluaciones objetivas (MOS, WER de re-sintesis, etc.).
- La conversion a ONNX anade ejes dinamicos, pero no se documenta compatibilidad con versiones concretas de ONNX Runtime ni con cuantizacion INT8.
- La ficha no refleja benchmarks ni cifras de latencia; para produccion conviene medir en el dispositivo objetivo antes de fijar expectativas de rendimiento.
- El repositorio tiene 0 descargas y 0 likes, sin senales de validacion por parte de la comunidad.

## Enlaces

- Repositorio del espejo en Hugging Face: https://huggingface.co/ttsfree/mirror-mrryoutchengdev-khmer-voice-tts-small
- Repositorio original del espejo: https://huggingface.co/mrryoutchengdev/khmer-voice-tts-small
- Proyecto consumidor (Android): https://github.com/mrryoutchengdev/khmer-voice
- Modelo origen de la voz multi-hablante: https://huggingface.co/Lykheang/khmer_vits_tts_v1
- Codigo de entrenamiento (MIT): https://github.com/LykheangPeng/Khmer_VITs_TTS
- Modelo origen de la voz femenina: https://huggingface.co/sengtha/khmer-tts-female-v2
- Modelo origen de la voz masculina: https://huggingface.co/sengtha/khmer-tts-male-v2
- Conversion ONNX de referencia MMS-TTS multilingue: https://huggingface.co/willwade/mms-tts-multilingual-models-onnx
- Servicio que consume el espejo: https://ttsfree4u.vercel.app
