# redenbacher/whisper-tiny-litert-exynos2500

## Resumen

Whisper Tiny para la NPU del Exynos 2500 es una compilación ahead-of-time del modelo de reconocimiento automático del habla `whisper_tiny_30s_f32.tflite` de la comunidad LiteRT, optimizada para ejecutarse sobre la unidad de procesamiento neuronal (NPU) del SoC Samsung Exynos 2500 (E9955). Lo publica el usuario redenbacher y deriva directamente de `openai/whisper-tiny`, el modelo de transcripción de OpenAI de arquitectura transformer encoder-decoder.

El problema que resuelve es la inferencia de ASR en dispositivo (on-device) con aceleración por hardware en teléfonos Samsung: en lugar de ejecutar el modelo en GPU o CPU, se compila para la NPU mediante el plugin de compilación de Samsung incluido en LiteRT 2.4.1. Según la model card, en un Galaxy Z Flip7 con Exynos 2500 un clip de 74 segundos en inglés se transcribe en 10,3-11,4 s frente a 38-39 s en GPU, con el mismo texto de salida y una similitud coseno de 0,9995 en la salida del encoder respecto a la GPU.

Es relevante para desarrolladores que despliegan ASR de baja latencia en móviles Samsung, ya que demuestra un pipeline completo de compilación NPU con LiteRT y un parche concreto al plugin del compilador (la indexación de tensores por índice en lugar de por tensor tras el inlineado de operaciones compuestas). El repositorio pesa 0,1 GB y mantiene las firmas `encode` y `decode` del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Tiny), compilado a LiteRT/TFLite con bloques NPU |
| Parametros totales | no disponible (Whisper Tiny de OpenAI: aproximadamente 39 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de audio de 30 s (nombre del fichero `whisper_tiny_30s_f32.tflite`) |
| Tipos de cuantizacion | float32 (fichero `_f32`); no se documentan otras variantes |
| Idiomas soportados | no disponible en la model card (Whisper es multilingue por diseno, sin listado explicito) |
| Licencia | Apache 2.0 (conversion LiteRT); modelo base Whisper bajo MIT |
| Formato de pesos | TFLite / LiteRT compilado para NPU Exynos 2500 |
| Firmas de entrada | `encode`, `decode` (sin cambios respecto al original) |
| Hardware objetivo | Samsung Exynos 2500 (E9955) |
| Herramientas de compilacion | LiteRT 2.4.1 (plugin Samsung) y Samsung Exynos AI LiteCore 1.3.0 |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo subyacente es Whisper Tiny de OpenAI, un transformer encoder-decoder entrenado para reconocimiento automático del habla multilingue y traduccion de voz. Esta publicacion no reentrena ni modifica los pesos: parte de `litert-community/whisper-tiny` (revision `9d0bc311c487b282cd37dc846a0a75624e0bcd74`), concretamente del fichero `whisper_tiny_30s_f32.tflite`, y lo compila ahead-of-time para la NPU del Exynos 2500.

La innovacion tecnica esta en el proceso de compilacion, no en el modelo. Se uso el plugin de compilacion de Samsung de LiteRT 2.4.1 con la invocacion `apply_plugin_main --soc_manufacturer=Samsung --soc_model=E9955 --samsung_soc_model=E9955`, apoyandose en Samsung Exynos AI LiteCore 1.3.0. El autor documenta un parche necesario en el plugin: este indexaba los tensores por indice y, tras el inlineado de operaciones compuestas, los indices colisionaban (el compilador de Samsung fallaba con "Tensor's producer must be unique"); el parche pasa a indexar por tensor. La inferencia se ejecuta con `CompiledModel` de LiteRT a traves de la libreria de despacho Samsung, que usa el runtime NPU propio del telefono (`libenn_public_api_cpp.so`). No se documentan datos de entrenamiento adicionales, RLHF ni DPO en la informacion disponible.

## Capacidades

- Reconocimiento automático del habla (transcripción de audio a texto) en inglés, verificado con un clip de 74 segundos en la model card.
- Ejecución acelerada en NPU del Exynos 2500 mediante LiteRT `CompiledModel`.
- Mantiene las firmas originales `encode` y `decode`, cada una como un único bloque NPU, lo que facilita la integración con el pipeline LiteRT existente.
- Salida del encoder equivalente a la de GPU (similitud coseno 0,9995).
- Capacidades multilingües: no documentadas explícitamente en esta publicación; dependen del modelo base Whisper Tiny.
- Tool calling / function calling: no disponible.
- Soporte de agentes o razonamiento multi-paso: no disponible (modelo de ASR).
- Capacidades de visión o audio más allá de la transcripción: no disponible.

## Casos de uso

- Transcripción en dispositivo en teléfonos Samsung con Exynos 2500: ejecutar ASR local sin enviar audio a la nube, usando la NPU para reducir latencia (10-11 s para 74 s de audio según la model card) y preservar la privacidad.
- Subtitulado y notas de voz offline: integrar el modelo en aplicaciones de grabación o mensajería que generen transcripciones automáticas en el propio dispositivo.
- Asistentes de voz locales: alimentar un pipeline de comandos de voz con la transcripción del modelo, aprovechando la aceleración NPU para mantener la respuesta interactiva.
- Accesibilidad: dictado y transcripción en tiempo casi real para usuarios con dificultades de escritura, sin dependencia de conectividad.
- Procesamiento por lotes en el dispositivo: transcribir grabaciones largas divididas en ventanas de 30 s, reutilizando un único `CompiledModel` cargado en NPU.
- Investigación y evaluación de compiladores NPU: usar este repositorio como referencia reproducible del pipeline LiteRT + plugin Samsung, incluido el parche de indexación de tensores, para portar otros modelos ASR a Exynos.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la model card son mediciones en un Galaxy Z Flip7 con Exynos 2500:

| Metrica | Resultado |
|---|---|
| Clip de audio de prueba | 74 s, inglés |
| Tiempo de transcripción en NPU | 10,3-11,4 s |
| Tiempo de transcripción en GPU (fichero original) | 38-39 s |
| Similitud coseno encoder NPU vs GPU | 0,9995 |
| Texto de salida | idéntico al de GPU |

No se han publicado resultados de benchmarks estándar (WER, MMLU, etc.) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: Samsung Exynos 2500 (E9955); la compilación está ligada a este SoC.
- VRAM/RAM: no disponible; el repositorio pesa 0,1 GB y el modelo es float32.
- GPU recomendadas: no aplica para la versión NPU; el fichero original de LiteRT puede ejecutarse en GPU (38-39 s para 74 s de audio en el dispositivo de prueba).
- Cabe en consumer GPU: sí, por el tamaño reducido del modelo (Whisper Tiny), aunque esta publicación está pensada para NPU móvil.
- Opciones de despliegue: LiteRT `CompiledModel` con la librería de despacho Samsung y el runtime NPU del dispositivo (`libenn_public_api_cpp.so`); el fichero TFLite original puede ejecutarse en LiteRT sobre GPU/CPU.
- Latencia y throughput: 10,3-11,4 s por clip de 74 s en NPU del Exynos 2500 (medición única, no se documenta throughput agregado).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Aceleracion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| redenbacher/whisper-tiny-litert-exynos2500 | no disponible (Whisper Tiny) | ventana de 30 s | NPU Exynos 2500 | Apache 2.0 (MIT el base) | Hugging Face |
| litert-community/whisper-tiny | no disponible (Whisper Tiny) | ventana de 30 s | GPU/CPU via LiteRT | Apache 2.0 | Hugging Face |
| openai/whisper-tiny | aproximadamente 39 M (no confirmado) | ventana de 30 s | GPU/CPU (PyTorch) | MIT | Hugging Face / GitHub |

La comparativa se limita a variantes del mismo modelo base; no se dispone de datos de benchmarks comparativos con otros modelos ASR en la información proporcionada.

## Limitaciones y advertencias

- La compilación está ligada al SoC Exynos 2500 (E9955); no es portable a otros hardware sin recompilar.
- Requiere el runtime NPU propietario de Samsung (`libenn_public_api_cpp.so`) y LiteRT con el plugin de compilación de Samsung.
- Solo se ha verificado la transcripción en inglés con un clip de 74 s; el rendimiento en otros idiomas o con audio ruidoso no está documentado.
- Riesgo de alucinación y errores de transcripción inherentes a Whisper Tiny, el modelo más pequeño de la familia; la model card no aporta métricas de WER.
- Ventana de audio limitada a 30 s por inferencia; audios más largos requieren segmentación.
- Licencia Apache 2.0 para la conversión LiteRT y MIT para el modelo base Whisper; conviene revisar ambas para uso comercial.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en producción ni mantenimiento continuado.
- El parche al plugin de compilación descrito por el autor no forma parte del plugin oficial; reproducir la compilación requiere aplicarlo manualmente.

## Enlaces

- Hugging Face: https://huggingface.co/redenbacher/whisper-tiny-litert-exynos2500
- Modelo base LiteRT: https://huggingface.co/litert-community/whisper-tiny
- Whisper de OpenAI (repositorio): https://github.com/openai/whisper
- Licencia MIT de Whisper: https://github.com/openai/whisper/blob/main/LICENSE
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
