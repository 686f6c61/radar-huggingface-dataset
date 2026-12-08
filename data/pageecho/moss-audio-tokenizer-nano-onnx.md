# PageEcho/MOSS-Audio-Tokenizer-Nano-ONNX

## Resumen

MOSS-Audio-Tokenizer-Nano-ONNX es la versión en formato ONNX del codec de audio neuronal MOSS-Audio-Tokenizer-Nano, desarrollado por MOSI.AI y el equipo OpenMOSS. No es un modelo de lenguaje ni un generador de texto: es un códec que convierte audio en códigos discretos (encode) y códigos en forma de onda (decode), y que forma parte de la cadena de MOSS-TTS-Nano, un sistema de síntesis de voz de aproximadamente 100M de parámetros. Su función es doble: decodificar los códigos acústicos que produce el TTS para reconstruir la señal de audio, y codificar una grabación de referencia para clonación de voz.

El repositorio que nos ocupa, publicado por PageEcho, es un espejo (mirror) byte a byte del repositorio original `OpenMOSS-Team/MOSS-Audio-Tokenizer-Nano-ONNX` en un commit concreto. No se ha convertido, cuantizado ni renombrado ningún fichero; su razón de ser es garantizar que la app de lectura offline PageEcho para iOS pueda seguir accediendo a los mismos pesos con los que fue verificada. El conjunto ocupa 90,6 MB repartidos en seis ficheros.

La relevancia de esta ficha es práctica: documenta un códec de audio pensado para inferencia en dispositivo (on-device), con grafos ONNX separados para decodificación completa, decodificación en streaming y codificación de referencia, y con mediciones de memoria reales sobre Mac e iPhone 15 Pro. Es material útil para quien integre TTS neuronal en aplicaciones móviles con restricciones severas de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codec de audio neuronal (encoder/decoder) exportado a grafos ONNX; arquitectura interna no detallada en la información disponible |
| Parametros totales | no disponible (el repo pesa 90,6 MB, mayoritariamente pesos en ficheros `.data`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; trabaja por tramas de 3.840 muestras a 48 kHz estéreo |
| Tipos de cuantizacion | no disponible (el espejo no aplica cuantización; se distribuye tal cual) |
| Idiomas soportados | no disponible (el códec es agnóstico al idioma; el idioma lo determina el TTS que lo alimenta) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`.onnx` más ficheros `.data` de pesos compartidos) y metadatos JSON |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del códec (número de capas, tipo de bloques, tamaño de vocabulario de códigos ni estrategia de entrenamiento). Lo que sí se especifica es su empaquetado en tres grafos ONNX independientes: `moss_audio_tokenizer_decode_full.onnx` decodifica todas las tramas en una sola llamada; `moss_audio_tokenizer_decode_step.onnx` es un decodificador en streaming que procesa unas pocas tramas por llamada y arrastra estado entre invocaciones; y `moss_audio_tokenizer_encode.onnx` codifica una grabación de referencia para clonación de voz. Los dos decodificadores comparten pesos en `moss_audio_tokenizer_decode_shared.data`, que debe situarse junto a ellos.

Los parámetros de operación sí están documentados con precisión: 12,5 tramas por segundo, 3.840 muestras por trama, 48 kHz estéreo. Una referencia de 7,7 s se codifica en 96 tramas. El autor del espejo no aporta datos sobre el corpus de entrenamiento, el número de tokens vistos ni si hubo ajuste por RLHF o DPO; esos detalles corresponden al repositorio original y a los papers citados en la model card del TTS.

## Capacidades

- Decodificación de códigos acústicos a forma de onda PCM a 48 kHz estéreo.
- Decodificación completa en una sola llamada (`decode_full`) para audio corto o procesamiento por lotes.
- Decodificación en streaming (`decode_step`) con estado persistente entre llamadas, apta para reproducción progresiva.
- Codificación de una grabación de referencia en códigos, orientada a clonación de voz.
- Ejecución en dispositivo mediante ONNX Runtime, sin dependencia de servidor.
- Compatibilidad verificada con el TTS MOSS-TTS-Nano-100M-ONNX como fuente de códigos.
- No incluye generación de texto, razonamiento, código, matemáticas, visión, tool calling ni capacidades de agente: es exclusivamente un códec de audio.

## Casos de uso

- Lectura por voz offline en aplicaciones móviles: la app PageEcho usa `decode_step` para convertir los códigos del TTS en audio mientras el usuario lee un libro, manteniendo el pico de memoria en torno a 0,27 GB en lugar de los varios gigabytes de `decode_full`.
- Clonación de voz en el dispositivo: el encoder convierte una muestra de referencia de 3 a 10 s en códigos que el TTS reutiliza para sintetizar con la voz del usuario, sin enviar audio a ningún servidor.
- Síntesis de voz con memoria acotada: al procesar 10 tramas por llamada, el decodificador en streaming permite reproducir audio largo en un iPhone 15 Pro sin superar el límite de memoria por proceso del sistema.
- Reproducción progresiva de audio generado: `decode_step` encaja en pipelines donde el TTS va produciendo códigos y el reproductor necesita empezar a sonar antes de tener la secuencia completa.
- Integración en apps de accesibilidad: narración de contenido textual con voz personalizada y funcionamiento sin conexión, aprovechando que el códec corre en local vía ONNX Runtime.
- Verificación de reproducibilidad en producción: al ser un espejo con `SHA256SUMS` idéntico al commit original, sirve para fijar la versión exacta del códec que una aplicación distribuida utiliza, evitando que una actualización upstream rompa el comportamiento verificado.
- Prototipado de codecs de audio en entornos sin GPU: los grafos ONNX se ejecutan en CPU y caben en equipos de escritorio convencionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Las únicas mediciones son de memoria y fidelidad, realizadas por PageEcho en noviembre de 2026 en ejecuciones únicas (no constituyen un benchmark):

| Medición | Entorno | Resultado |
|---|---|---|
| `decode_full`, 250 tramas (20 s de audio) | Mac | ~4,4 GB de memoria de trabajo |
| `decode_step`, 10 tramas por llamada, mismas 250 tramas | Mac | ~0,27 GB de pico |
| `decode_step` frente a `decode_full` | Mac | muestras PCM16 difieren como máximo en 2; relación señal-ruido de 155 dB |
| Pico de `decode_full` al crecer las tramas | iPhone 15 Pro | +220 MB con 78 tramas; +1,6 GB con 196 tramas |
| Encoder, referencia de 10 s | Mac | ~1,35 GB |
| Encoder, referencia de 20 s | Mac | ~4,55 GB |
| Encoder en el teléfono | iPhone 15 Pro | memoria de la app de 252 MB a 870 MB; ~620 MB retenidos tras la llamada |

## Requisitos de hardware

- Inferencia en CPU mediante ONNX Runtime; no se documenta requisito de GPU.
- Decodificación en streaming: pico de ~0,27 GB con 10 tramas por llamada, apto para iPhone 15 Pro y presumiblemente para móviles de gama alta con memoria suficiente.
- Decodificación completa: ~4,4 GB para 20 s de audio en Mac y crecimiento superlineal con el número de tramas; desaconsejada en móvil.
- Encoder: ~1,35 GB para 10 s y ~4,55 GB para 20 s en Mac; en iPhone 15 Pro deja ~620 MB retenidos si no se libera la sesión.
- GPU recomendadas: no disponible (el despliegue documentado es en CPU vía ONNX Runtime).
- Cabe en GPU de consumo: no disponible; el caso de uso documentado es on-device en CPU.
- Opciones de despliegue: ONNX Runtime (CPU), integración nativa en iOS/iPadOS; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un códec.
- Throughput: 12,5 tramas por segundo, es decir, 48.000 muestras por segundo a 48 kHz estéreo; 10 tramas por llamada resultó tan rápido como lotes mayores.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones comparables de otros códecs de audio neuronal en la información proporcionada, por lo que la comparativa cuantitativa no está disponible.

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MOSS-Audio-Tokenizer-Nano-ONNX (este) | no disponible | no aplica (tramas de 3.840 muestras) | Apache 2.0 | ONNX | Códec para MOSS-TTS-Nano; streaming y encoder de clonación |
| OpenMOSS-Team/MOSS-Audio-Tokenizer-Nano (original) | no disponible | no aplica | Apache 2.0 | pesos originales | Fuente upstream del espejo |
| Otros códecs de audio neuronal | no disponible | no disponible | no disponible | no disponible | Sin datos en la información disponible |

## Limitaciones y advertencias

- No es un modelo generativo de texto ni un TTS completo: solo transforma entre audio y códigos; necesita un TTS como MOSS-TTS-Nano para producir voz.
- `decode_full` consume memoria de forma superlineal con el número de tramas y puede superar el límite por proceso en iOS; en móvil debe usarse `decode_step`.
- La memoria del encoder crece con la duración de la referencia; se recomienda limitarla a 3-10 s y liberar la sesión ONNX tras su uso, porque la arena de CPU de ONNX Runtime retiene la memoria asignada.
- El espejo no recibe mantenimiento propio: si se necesita una versión más reciente, hay que acudir al repositorio original de OpenMOSS.
- No se documentan sesgos, tasas de alucinación ni cobertura idiomática; al ser un códec, el riesgo de alucinación se traslada al TTS que lo alimenta.
- La licencia Apache 2.0 permite uso comercial, pero el espejo no está afiliado ni respaldado por OpenMOSS; conviene citar los papers originales en trabajos de investigación.
- Las mediciones de memoria son ejecuciones únicas del integrador, no un benchmark reproducible; deben tomarse como orientativas.

## Enlaces

- Repositorio espejo: https://huggingface.co/PageEcho/MOSS-Audio-Tokenizer-Nano-ONNX
- Repositorio original ONNX: https://huggingface.co/OpenMOSS-Team/MOSS-Audio-Tokenizer-Nano-ONNX
- Códec original (pesos fuente): https://huggingface.co/OpenMOSS-Team/MOSS-Audio-Tokenizer-Nano
- TTS asociado: https://huggingface.co/PageEcho/MOSS-TTS-Nano-100M-ONNX
- TTS original: https://huggingface.co/OpenMOSS-Team/MOSS-TTS-Nano-100M-ONNX
- App PageEcho (App Store): https://apps.apple.com/app/id6755965837
- Web de PageEcho: https://page-echo.com
