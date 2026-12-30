# xinyuan-h/lumen-moss-nano-drama3

## Resumen

Lumen · MOSS-TTS-Nano (Drama-3 Ep5 · Q4/Q8) es un paquete ONNX cuantizado de síntesis de voz (TTS) derivado de OpenMOSS-Team/MOSS-TTS-Nano, un modelo de 100 millones de parámetros desarrollado por OpenMOSS-Team. Publicado por el usuario xinyuan-h, el bundle destila el modelo base mediante fine-tuning durante 5 épocas sobre 223,0 horas de datos sintéticos del conjunto Drama-3 (144.605 clips), con el objetivo de ejecutar TTS en dispositivos de borde (móviles y escritorio) con un consumo de memoria contenido.

El modelo resuelve la inferencia de voz en local sin GPU: emplea una arquitectura de dos torres transformer (global y local) cuantizadas de forma asimétrica en bits enteros, con pesos del transformer global en Q4 y del local en Q8, lo que reduce el paquete a unos 0,3 GB en el repositorio. La salida es audio mono a 24 kHz y la velocidad por defecto es 1,0x dentro del ecosistema Lumen.

Su relevancia radica en la combinación de tamaño reducido, licencia Apache 2.0 y métricas de rendimiento verificadas en CPU pura (Rust): RTF de 0,260–0,276 (entre 3,6 y 3,8 veces tiempo real), 135–178 ms de tiempo hasta el primer audio (TTFA) y 721,6 MB de RSS máximo. Es una opción práctica para integrar voz sintética en aplicaciones sin infraestructura de servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de dos torres (global con prefill y decode_step, y local con local_fixed_sampled_frame), exportado a ONNX |
| Parametros totales | 100M (modelo base MOSS-TTS-Nano) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4-b32 (MatMulNBits simétrico, accuracy_level=4) para el transformer global; Q8-b32 (MatMulNBits simétrico, accuracy_level=4) para el transformer local |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (grafos .onnx con datos externos .data) y tokenizer.model |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de MOSS-TTS-Nano, un sistema TTS de 100M parámetros con dos componentes transformer: uno global que gestiona el prefill y el paso de decodificación (decode_step), y otro local que genera el marco fijo muestreado (local_fixed_sampled_frame). En esta adaptación, el transformer global se cuantiza en Q4 con bloques de 32 (154.232.832 bytes en moss_tts_global_shared.data) y el local en Q8 con bloques de 32 (162.149.376 bytes en moss_tts_local_shared.data), ambos mediante MatMulNBits simétrico con accuracy_level=4.

El entrenamiento consistió en destilación con 5 épocas sobre 223,0 horas de datos sintéticos Drama-3 (144.605 clips), alcanzando un val_loss de 3,5091 en la mejor época (época 05). La paridad de cuantización del prefill frente al PyTorch FP32 se documenta con una similitud coseno de 0,998444 en todos los elementos (cos_all) y 0,994722 en el último (cos_last). El decodificador del códec de audio se empareja en tiempo de ejecución con OpenMOSS-Team/MOSS-Audio-Tokenizer-Nano-ONNX (revisión @ceff0d0749bfb3fa2d61149794ec6feef0d1e1ae). Los parámetros de muestreo incluyen temperatura de texto 0,01 (EOS casi determinista), temperatura de audio 0,8, top_p 0,90, top_k 35 y penalización de repetición de audio 1,2.

## Capacidades

- Síntesis de voz (TTS) en local con salida de audio mono a 24 kHz y velocidad por defecto de 1,0x.
- Ejecución en CPU pura mediante el runtime Rust `moss-nano-onnx` (verificado E2E), sin requerir GPU.
- Inferencia en dispositivos de borde: el bundle está pensado para móvil y escritorio.
- Compatibilidad con navegador mediante ONNX (grafo y metadatos `tts_browser_onnx_meta.json`).
- Control determinista parcial: EOS casi determinista gracias a text_temperature=0,01.
- No se documentan capacidades de clonación de voz, tool calling, agentes, visión ni audio de entrada.

## Casos de uso

- Aplicaciones móviles sin conexión: el modelo se ejecuta en CPU con 721,6 MB de RSS máximo, lo que permite integrar narración o respuestas habladas en apps Android/iOS sin servidor ni GPU.
- Asistentes de voz embebidos en escritorio: con 135–178 ms de TTFA en Rust/CPU, es viable para avisos y respuestas cortas interactivas.
- Lectura de contenidos en el navegador: el bundle incluye metadatos para ONNX web, permitiendo TTS del lado del cliente en portales de noticias o lectores de artículos.
- Sistemas de accesibilidad (lectores de pantalla): sustituye servicios en la nube para sintetizar texto en dispositivos con recursos limitados y licencia Apache 2.0.
- Personajes narrativos o de juego con voz pregrabada no disponible: el modelo está destilado sobre datos Drama-3, adecuado para locución sintética de diálogos cortos.
- Pipelines de preproducción de audio: con un RTF de 0,26–0,28 y 3,6–3,8x tiempo real, se pueden generar borradores de locución a velocidad superior al tiempo real en CPU.
- Prototipado de aplicaciones de lectura por voz con privacidad: al ejecutarse completamente en local, no se envían textos a servicios externos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Similitud coseno prefill (cos_all vs FP32) | 0,998444 |
| Similitud coseno prefill (cos_last vs FP32) | 0,994722 |
| RTF (Rust, CPU, 1,0x) | 0,260–0,276 (~3,6x–3,8x tiempo real) |
| TTFA | 135–178 ms |
| RSS máximo | 721,6 MB |
| Tiempo de carga | 1481 ms |
| val_loss (epoca 05) | 3,5091 |

No se han publicado resultados de benchmarks estándar (tipo MMLU, HumanEval o similares) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica (inferencia en CPU; el paquete de pesos suma aproximadamente 316 MB en Q4/Q8 más el tokenizador de audio).
- GPU recomendadas: no aplica; el diseño es para CPU. No hay datos de ejecución en GPU.
- Cabe en cualquier GPU consumer, y de hecho está optimizado para no necesitarla (RSS máximo de 721,6 MB).
- Opciones de despliegue: runtime Rust `moss-nano-onnx` (verificado en CPU con 1,0x), inferencia ONNX en navegador con el bundle `tts_browser_onnx_meta.json`, y emparejamiento con `OpenMOSS-Team/MOSS-Audio-Tokenizer-Nano-ONNX` para el códec de audio.
- Latencia y throughput: TTFA de 135–178 ms y RTF de 0,260–0,276 en CPU (3,6–3,8x tiempo real), con carga del modelo en 1481 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Licencia | Ejecucion en CPU | Notas |
|---|---|---|---|---|---|
| Lumen · MOSS-TTS-Nano (Drama-3 Ep5) | 100M | ONNX Q4/Q8 | Apache 2.0 | Sí (RTF 0,26–0,28) | Bundle destilado, 5 épocas |
| OpenMOSS-Team/MOSS-TTS-Nano | 100M | no disponible | no disponible | no disponible | Modelo base sobre el que se destila |
| OpenMOSS-Team/MOSS-Audio-Tokenizer-Nano-ONNX | no disponible | ONNX | no disponible | no disponible | Códec de audio emparejado, no es un TTS completo |

No se dispone de comparativas con otros modelos TTS on-device en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente sobre datos sintéticos Drama-3 (144.605 clips, 223,0 horas), con 5 épocas; puede presentar artefactos en dominios o voces fuera de esa distribución.
- No se documentan los idiomas soportados; el tokenizador `tokenizer.model` está presente pero no se especifican idiomas.
- La temperatura de texto de 0,01 hace el EOS casi determinista, pero no garantiza control total de la prosodia.
- No hay información sobre sesgos demográficos o de voz.
- La cuantización Q4/Q8 introduce pequeñas diferencias frente a FP32 (cos_last 0,994722), que pueden ser perceptibles en algunos fonemas o entonaciones.
- No requiere el códec de audio en el mismo repo; es indispensable descargar OpenMOSS-Team/MOSS-Audio-Tokenizer-Nano-ONNX en la revisión indicada.
- El repositorio tiene 0 descargas y 0 likes y se creó el 2026-12-30; no hay evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/xinyuan-h/lumen-moss-nano-drama3
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-TTS-Nano
- Códec de audio emparejado: https://huggingface.co/OpenMOSS-Team/MOSS-Audio-Tokenizer-Nano-ONNX
- Runtime Rust (referenciado en la model card): `moss-nano-onnx` (sin URL en la información disponible)
