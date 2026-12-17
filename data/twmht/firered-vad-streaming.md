# twmht/firered-vad-streaming

## Resumen

`firered-vad-streaming` es una exportación a ONNX de la variante causal y de streaming del modelo de detección de actividad de voz (VAD) FireRedVAD, desarrollado por FireRedTeam (Xiaohongshu). El autor de la conversión es el usuario de Hugging Face `twmht`. El modelo se publica en formato ONNX con una caché explícita de *look-back* empaquetada, de modo que puede invocarse fotograma a fotograma sin necesidad de disponer de audio futuro.

La relevancia de esta variante radica en que el modelo offline de FireRedVAD es bidireccional y necesita 16 fotogramas de audio futuro (orden de *look-ahead* 20) antes de emitir una probabilidad para el fotograma actual, lo que introduce un retardo medido de unos 192 ms si se envuelve con un búfer manual. Esta exportación emplea en cambio el checkpoint causal `Stream-VAD/model.pth.tar`, con orden de *look-ahead* 0 (`N2=0`), y produce cada probabilidad a partir únicamente del fotograma actual y de los anteriores (orden de *look-back* `N1=20`).

El modelo está pensado para pipelines de voz que requieren VAD en tiempo real con latencia cero añadida: segmentación de voz en ASR en streaming, detección de fin de turno, control de barge-in en asistentes de voz y filtrado de silencio en canal telefónico. La exportación se verificó frente al modelo PyTorch original con una diferencia máxima absoluta de probabilidad de aproximadamente `6.6e-7` y una correlación de Pearson de `0.9999999999998522`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal feedforward con memoria (DFSMN, *Deep Feedforward Sequential Memory Network*), variante causal |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica como contexto de texto; ventana de *look-back* de 20 fotogramas (200 ms a 10 ms/fotograma) y *look-ahead* 0 |
| Tipos de cuantizacion | no disponible (exportación en float32) |
| Idiomas soportados | no disponible (modelo acústico independiente del idioma) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`firered_vad_streaming.onnx`) más fichero de estadísticas CMVN (`cmvn.ark`) |

## Arquitectura y entrenamiento

El modelo es una red DFSMN con 8 bloques, 128 canales por bloque y las siguientes dimensiones de arquitectura confirmadas en los argumentos almacenados del checkpoint `Stream-VAD`: `R=8, M=1, H=256, P=128, N1=20, S1=1, N2=0, S2=1`. El parámetro `N2=0` implica que el filtro FSMN de *look-ahead* es `nn.Identity()`, es decir, no se construye ni se aplica, lo que garantiza la causalidad estricta. La memoria de *look-back* tiene orden `N1=20` con paso `S1=1`, lo que se traduce en 19 fotogramas cacheados por bloque (`(N1-1)*S1`).

La entrada es un vector de características fbank de 80 dimensiones por fotograma, con ventana de 25 ms, desplazamiento de 10 ms y frecuencia de muestreo de 16 kHz, normalizado mediante las estadísticas CMVN incluidas en `cmvn.ark`. La salida es una probabilidad de voz por fotograma tras aplicar una función sigmoide. La interfaz de streaming expone cuatro tensores: `feat` (`[1, 1, 80]`, float32), `caches_packed` (`[1, 1024, 19]`, float32, inicializado a ceros al comienzo de cada enunciado), `probs` (`[1, 1, 1]`, float32) y `new_caches_packed` (`[1, 1024, 19]`, float32), que se realimenta como `caches_packed` en la llamada siguiente. Para reiniciar el flujo basta con volver a pasar una caché de ceros.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO. La conversión a ONNX no modifica pesos ni arquitectura respecto al checkpoint original de FireRedTeam. La verificación reportada compara una pasada completa en PyTorch frente a una pasada fotograma a fotograma en PyTorch (diferencia máxima absoluta de probabilidad de aproximadamente `6.6e-7`) y esta última frente a la inferencia fotograma a fotograma en ONNX Runtime con `CPUExecutionProvider` (misma diferencia máxima y correlación de Pearson de `0.9999999999998522`).

## Capacidades

- Detección de actividad de voz (VAD) causal, fotograma a fotograma, con 10 ms de resolución temporal.
- Inferencia en streaming con latencia cero añadida: no requiere audio futuro.
- Gestión explícita de estado mediante una caché empaquetada de `[1, 1024, 19]` que se realimenta entre llamadas.
- Reinicio de flujo mediante caché a ceros, adecuado para segmentar enunciados independientes.
- Salida probabilística continua (sigmoide) por fotograma, apta para umbralización configurable.
- Ejecución en ONNX Runtime, con soporte declarado para `CPUExecutionProvider`.
- No dispone de capacidades de generación de texto, razonamiento, código, visión, tool calling ni agentes; es un modelo acústico especializado.

## Casos de uso

- Segmentación de voz para ASR en streaming: el modelo emite una probabilidad por fotograma de 10 ms sin *look-ahead*, por lo que puede alimentar un reconocedor en tiempo real y delimitar el inicio y el fin de cada segmento de habla sin introducir los aproximadamente 192 ms de retardo que exige la variante offline con búfer.
- Detección de fin de turno en asistentes de voz: al ser causal, permite decidir cuándo el usuario ha dejado de hablar con la mínima latencia posible, lo que reduce el tiempo de respuesta percibido en diálogos de voz.
- Control de barge-in: en sistemas de atención al cliente con reproducción de audio, el VAD causal detecta voz del usuario mientras el sistema habla y permite interrumpir la reproducción sin esperar a audio futuro.
- Filtrado de silencio en canal telefónico: con entrada de 16 kHz, ventana de 25 ms y desplazamiento de 10 ms, el modelo descarta tramos sin voz antes de enviarlos al reconocedor, lo que reduce coste de cómputo y ancho de banda en pasarelas VoIP.
- Puerta de activación en dispositivos de borde: la exportación ONNX con caché explícita se integra en runtimes ligeros y permite mantener el micrófono procesado localmente sin enviar audio al servidor hasta que se detecta voz.
- Análisis de grabaciones en tiempo casi real: aunque el modelo es causal, puede aplicarse a ficheros completos iterando fotograma a fotograma con la misma caché, lo que simplifica la reutilización del mismo código entre streaming y procesado por lotes.
- Integración en pipelines de diarización o separación de hablantes: las probabilidades por fotograma sirven como máscara de actividad previa a etapas posteriores de agrupación de segmentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La única métrica de rendimiento reportada en la model card es la verificación numérica de la exportación: diferencia máxima absoluta de probabilidad de aproximadamente `6.6e-7` entre PyTorch y ONNX fotograma a fotograma, y correlación de Pearson de `0.9999999999998522`. No se proporcionan tasas de error de detección (por ejemplo, FAR/FDR) ni latencias o throughput medidos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. La entrada es de 80 valores float32 por fotograma y la caché de `[1, 1024, 19]` float32 ocupa aproximadamente 77,8 KB por flujo, por lo que el modelo es apto para ejecución en CPU.
- GPU recomendadas: no se especifican. Al ser una exportación ONNX de un modelo DFSMN pequeño, no requiere GPU dedicada; la verificación se realizó con `CPUExecutionProvider`.
- Cabe en GPU de consumo: sí, con toda probabilidad, dado el tamaño reducido de la caché y de la entrada, aunque no se publican requisitos concretos.
- Opciones de despliegue: ONNX Runtime (verificado con `CPUExecutionProvider`), con posibilidad de usar proveedores de ejecución de GPU de ONNX Runtime. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput estimados: no disponibles. La model card solo indica que la variante offline con búfer manual introduce unos 192 ms de retardo añadido, y que esta variante causal evita ese retardo.

## Comparativa con modelos similares

| Modelo | Tipo | Causalidad | Look-ahead | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `twmht/firered-vad-streaming` (esta ficha) | DFSMN VAD | Causal | 0 fotogramas | ONNX + CMVN | Apache-2.0 | Hugging Face |
| `FireRedTeam/FireRedVAD` (checkpoint offline `VAD/`) | DFSMN VAD | Bidireccional | 20 (16 fotogramas en el wrapper, ~192 ms) | PyTorch (`model.pth.tar`) | Apache-2.0 | Hugging Face y GitHub |
| `FireRedTeam/FireRedVAD` (checkpoint `Stream-VAD/model.pth.tar`) | DFSMN VAD | Causal | 0 fotogramas | PyTorch (`model.pth.tar`) | Apache-2.0 | Hugging Face y GitHub |

No se dispone de información sobre otros modelos VAD comparables (por ejemplo, Silero VAD o WebRTC VAD) en la documentación proporcionada, por lo que no se incluyen en la tabla.

## Limitaciones y advertencias

- No debe confundirse con el checkpoint offline de `FireRedTeam/FireRedVAD`: son pesos distintos, con formas de caché distintas y sin filtro de *look-ahead* en esta variante.
- El modelo requiere el fichero `cmvn.ark` y la extracción de características fbank de 80 dimensiones con ventana de 25 ms, desplazamiento de 10 ms y 16 kHz; usar otras características o no aplicar CMVN invalida las probabilidades.
- La caché debe reinicializarse a ceros al comienzo de cada enunciado; reutilizarla entre flujos distintos contamina la inferencia.
- No se publican tasas de error de detección ni evaluaciones en dominios ruidosos, por lo que el umbral de decisión debe calibrarse en el dominio de despliegue.
- No se especifican sesgos conocidos ni cobertura lingüística; al ser un modelo acústico, su comportamiento depende de las condiciones de grabación y del idioma del entrenamiento, no documentado.
- La licencia Apache-2.0 permite uso comercial, pero se trata de una obra derivada (solo conversión a ONNX) y debe mantenerse la atribución a FireRedTeam y a los autores originales (Kaituo Xu, Wenpeng Li, Kai Huang, Kun Liu).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo figura como 0.0 GB, lo que puede indicar que los ficheros de pesos no están presentes o que la información del repositorio está incompleta; conviene verificarlo antes de usarlo en producción.
- La fecha de creación y actualización del repositorio (2026-12-17) y la referencia al paper arXiv:2603.10420 deben verificarse, ya que no se han podido contrastar con fuentes independientes en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/twmht/firered-vad-streaming
- Repositorio original FireRedVAD (GitHub): https://github.com/FireRedTeam/FireRedVAD
- Model card original FireRedVAD (Hugging Face): https://huggingface.co/FireRedTeam/FireRedVAD
- Paper: arXiv:2603.10420, "FireRedASR2S", sección 4.3
- Fichero de conversión de referencia en el repositorio original: `runtime/convert/export_packed_cache_stream_vad.py`
