# TheStageAI/dtln-aec

## Resumen

TheStageAI/dtln-aec es un modelo de cancelación de eco acústico (AEC) empaquetado por TheStage AI para ejecución en dispositivo (on-device). Parte del modelo original DTLN-aec de Nils L. Westhausen, presentado en el artículo "Acoustic echo cancellation with the dual-signal transformation LSTM network" (ICASSP 2021) bajo licencia MIT. El modelo resuelve un problema concreto en agentes de voz: durante una conversación, el micrófono capta también la voz del propio asistente reproducida por el altavoz, lo que provoca que el asistente se responda a sí mismo. Este modelo elimina ese eco de la señal del micrófono, permitiendo que el usuario interrumpa al asistente sin realimentación.

La tarea es audio-a-audio: recibe la señal del micrófono junto con una referencia de reproducción y devuelve el micrófono limpio. Trabaja a 16 kHz en mono, se ejecuta en CPU, ocupa aproximadamente 8 MB y se distribuye como artefactos Core ML cifrados para Apple (macOS/iOS) y como build portátil de CPU para Android. No está pensado para abrirse directamente: se consume a través del SDK de voz de TheStage, seleccionando el método neural en la configuración de audio.

Es relevante para desarrolladores que construyen agentes de voz en dispositivos Apple o Android, donde la cancelación de eco por hardware (VPIO en Apple) no siempre está disponible o no cubre todos los escenarios. Al ser un modelo minúsculo y de ejecución local, no requiere red ni GPU y encaja en pipelines de audio en tiempo real.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DTLN (dual-signal transformation LSTM network), según el modelo original |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa audio por tramas; ventana no especificada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (procesa audio, no texto; independiente del idioma) |
| Licencia | MIT |
| Formato de pesos | Core ML (engines.zip cifrado); build CPU portátil para Android |

## Arquitectura y entrenamiento

El modelo se basa en DTLN (dual-signal transformation LSTM network), la arquitectura del trabajo original de Westhausen para cancelación de eco acústico. Según la model card, la tarea es transformar la señal del micrófono más una referencia de reproducción en un micrófono limpio, a 16 kHz en mono. No se detallan en la información disponible los datos de entrenamiento, el número de tokens ni procesos de RLHF/DPO (no aplicables a una tarea de audio).

El empaquetado de TheStage AI no es un release oficial del autor original: se distribuye como builds cifrados que el SDK descarga, cachea y abre automáticamente. La inferencia se ejecuta íntegramente en el dispositivo, en CPU.

## Capacidades

- Cancelación de eco acústico: elimina de la señal del micrófono la voz del asistente reproducida por el altavoz, usando una referencia de reproducción.
- Procesamiento de audio a 16 kHz en mono.
- Ejecución on-device en CPU, sin necesidad de red ni GPU.
- Integración con agentes de voz: permite la interrupción (barge-in) del usuario sin que el asistente se responda a sí mismo.
- Disponible para Apple (macOS/iOS) vía Core ML y para Android mediante un build portátil de CPU.
- No incluye generación de texto, razonamiento, código, visión ni tool calling: es exclusivamente un componente de procesamiento de audio.

## Casos de uso

- Agentes de voz en iOS con interrupción del usuario: cuando VPIO no está disponible o no es suficiente, se selecciona `aec_method = .NEURAL` para que el micrófono descarte la voz del asistente y el usuario pueda hablar encima sin realimentación.
- Aplicaciones de voz en Android: el build portátil de CPU permite incorporar cancelación de eco neural en dispositivos donde no existe cancelación de hardware equivalente, manteniendo el procesamiento local.
- Asistentes conversacionales en macOS: en escenarios con altavoz (sin auriculares) donde se requiere cancelación de eco, el modelo limpia la captura del micrófono antes de enviarla al reconocedor.
- Transcripción con reproducción simultánea: cuando la app reproduce audio mientras transcribe, el modelo evita que la transcripción capture el audio reproducido, mejorando la calidad del texto resultante.
- Kioscos y dispositivos de voz empotrados: al ocupar unos 8 MB y ejecutarse en CPU, encaja en hardware con recursos limitados que necesitan AEC local.
- Pipelines de voz en tiempo real de baja latencia: al no depender de la nube, el procesamiento del eco se realiza en el mismo dispositivo, reduciendo la latencia total del bucle de conversación.
- Prototipado con el SDK de TheStage: se activa cambiando una sola opción de configuración (`aec_method`), lo que permite comparar VPIO, NEURAL y NONE sin cambiar el código de integración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo se ejecuta en CPU.
- Tamaño en disco: aproximadamente 8 MB.
- GPU recomendadas: no aplica (inferencia en CPU).
- ¿Cabe en consumer GPU? No aplica; no requiere GPU.
- Plataformas: Apple (macOS/iOS) mediante Core ML; Android mediante build portátil de CPU.
- Opciones de despliegue: SDK de voz de TheStage (Apple SDK y Android SDK); el modelo no se carga directamente, sino que el SDK descarga y abre los engines cifrados.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tarea | Tamaño | Plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TheStageAI/dtln-aec | Cancelación de eco (AEC) | ~8 MB | Apple (Core ML), Android (CPU) | MIT | Hugging Face, vía SDK de TheStage |
| DTLN-aec (original) | Cancelación de eco (AEC) | no disponible | Genérico (código abierto) | MIT | GitHub (breizhn/DTLN-aec) |
| VPIO (cancelación de hardware de Apple) | Cancelación de eco | no aplica | iOS/macOS | Propietaria (sistema) | Integrada en el sistema Apple |

El modelo empaquetado deriva directamente del DTLN-aec original; la diferencia principal es el formato de distribución (Core ML cifrado y build Android) y su integración en el SDK de TheStage. VPIO es la alternativa nativa de Apple, pero no está disponible en todas las plataformas ni escenarios, lo que motiva el uso del modelo neural.

## Limitaciones y advertencias

- Los engines están cifrados y no están pensados para cargarse directamente; requieren el SDK de TheStage y un token de acceso creado en app.thestage.ai.
- Requiere captura de audio a 16 kHz; no se especifica comportamiento con otras frecuencias de muestreo.
- Es un componente de audio, no un modelo de lenguaje: no genera texto ni razona.
- No es un release oficial del autor original (Nils L. Westhausen); es un empaquetado de TheStage AI.
- No se dispone de datos sobre sesgos, tasas de alucinación (no aplicable) ni métricas de calidad objetivas en la información proporcionada.
- La licencia es MIT, pero conviene verificar las condiciones del SDK de TheStage para uso comercial, ya que la distribución depende de su plataforma.
- En macOS con auriculares o en transcripción sin reproducción, la model card recomienda `aec_method = .NONE` porque no hay eco que cancelar; en captura de audio de sistema en Mac solo se admite `.NONE`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TheStageAI/dtln-aec
- Modelo original DTLN-aec: https://github.com/breizhn/DTLN-aec
- TheStage Apple SDK: https://github.com/TheStageAI/AppleSDK
- TheStage Android SDK: https://github.com/TheStageAI/AndroidSDK
- Plataforma TheStage: https://app.thestage.ai
- Documentación: https://docs.thestage.ai
- Colección de modelos on-device iOS/Android: https://huggingface.co/collections/TheStageAI/ios-android-sdk-69a17f4744db23e25ab48be5
- TheStageAI en X: https://x.com/TheStageAI
- Contacto: contact@thestage.ai
