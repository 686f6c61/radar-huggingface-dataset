# Suarify/kucing-tts-elena-0.2

## Resumen

Kucing TTS: Elena es un modelo compacto de sintesis de voz (text-to-speech) en malayo desarrollado por Suarify, disenado para ejecutarse en entornos con recursos muy limitados: navegador (WebGPU o WASM) o un unico hilo de CPU en Node.js y Python. Forma parte de la serie Kucing TTS, donde cada voz se distribuye como un unico archivo ONNX de aproximadamente 8,46 MB con pesos cuantizados a int8.

El modelo emplea un decodificador compacto de tipo source-filter para sintetizar voz femenina en malayo, con un front-end de texto basado en un G2P (grafema a fonema) de reglas propio del proyecto. Su relevancia radica en el reducido tamano (unos 7,9 millones de pesos int8) y en su velocidad de inferencia: aproximadamente 24x tiempo real en un hilo de CPU con ONNX Runtime y 4,4x en navegador sobre WASM, lo que lo hace adecuado para despliegues en cliente sin GPU dedicada.

La version 0.2 introduce un grafo seguro para WebGPU (sin operaciones float64 y con limites de slice int64 acotados), manteniendo los pesos sin cambios respecto a la 0.1. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador source-filter compacto con front-end G2P basado en reglas |
| Parametros totales | Aproximadamente 7,9 M (7.795.388 pesos int8) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (pesos), fp16 (constantes), bases DFT generadas |
| Idiomas soportados | Malayo (ms) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (model_quantized.onnx, 8,46 MB) |
| Frecuencia de muestreo de salida | 24 kHz, float32 |
| Tamano del repositorio | Aproximadamente 8,7 MB (incluye G2P, configuracion y codigo de inferencia) |

## Arquitectura y entrenamiento

El modelo es un decodificador source-filter compacto orientado a sintesis de voz en malayo. El texto de entrada se procesa mediante un G2P basado en reglas propio del proyecto Suarify, que convierte grafemas en fonemas antes de la sintesis. Los pesos se almacenan en un unico archivo ONNX cuantizado a int8 con constantes en fp16 y bases DFT generadas en tiempo de ejecucion, lo que reduce el tamano total del repositorio a unos 8,7 MB.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset, ni sobre el uso de tecnicas de ajuste como RLHF o DPO. La version 0.2 modifica unicamente el grafo para hacerlo seguro en WebGPU (eliminacion de operaciones float64 y acotado de limites de slice int64), sin cambios en los pesos respecto a la version 0.1.

## Capacidades

- Sintesis de voz (text-to-speech) en malayo con voz femenina calmada y clara (hablante por defecto de la serie Elena).
- Generacion de audio a 24 kHz en formato float32.
- Ejecucion en navegador mediante WebGPU o WASM.
- Ejecucion en Node.js y Python sobre un unico hilo de CPU con ONNX Runtime.
- Integracion mediante libreria Python (`kucing`) y paquete JavaScript (`@suarify/kucing-tts`).
- No dispone de soporte de tool calling, agentes, vision, audio de entrada ni modo de razonamiento.

## Casos de uso

- Lectura de textos en malayo en aplicaciones web: el modelo puede sintetizar frases directamente en el navegador via WebGPU o WASM sin enviar datos a un servidor, lo que reduce la latencia y evita problemas de privacidad.
- Asistentes de voz embebidos en dispositivos de bajo consumo: con unos 8,46 MB y ejecucion en un hilo de CPU a 24x tiempo real, es viable en Raspberry Pi o moviles sin GPU dedicada.
- Generacion de avisos y notificaciones habladas en malayo: la sintesis de frases cortas ("Selamat pagi, apa khabar?") se completa en milisegundos, adecuada para sistemas de alertas o accesibilidad.
- Prototipado de interfaces conversacionales en malayo: el paquete JavaScript permite integrar TTS en demos y prototipos web con una llamada a `speak()`.
- Contenido educativo o de accesibilidad: lectura de textos para personas con discapacidad visual en aplicaciones locales en malayo, con la advertencia de que la calidad no es de estudio.
- Pipelines de generacion de audio por lotes en servidor: en Node.js o Python sobre CPU, el rendimiento de 24x tiempo real permite procesar grandes volumenes de texto sin GPU.

## Benchmarks y rendimiento

Evaluado con Whisper large-v3 sobre 40 frases en malayo reservadas (solo voz Elena):

| Metrica | Valor |
|---|---|
| CER medio | 8,43 % |
| CER mediana | 4,0 % |
| Velocidad en CPU (1 hilo, ONNX Runtime) | Aproximadamente 24x tiempo real |
| Velocidad en navegador (WASM) | Aproximadamente 4,4x tiempo real |
| UTMOS | No medido |
| Test de escucha humana | No realizado |

Nota: la metrica es CER (tasa de error de caracteres), no WER, y la transcripcion con Whisper es un proxy imperfecto de la escucha humana.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo pesa 8,46 MB en int8 y puede ejecutarse en CPU.
- GPU recomendadas: no aplica; opcionalmente cualquier GPU compatible con WebGPU para acelerar en navegador.
- Cabe en cualquier GPU consumer y en dispositivos sin GPU (CPU de un solo hilo).
- Opciones de despliegue: ONNX Runtime en Python y Node.js, navegador con WebGPU o WASM, paquete `@suarify/kucing-tts` en JavaScript.
- Latencia y throughput: aproximadamente 24x tiempo real en un hilo de CPU; aproximadamente 4,4x en navegador sobre WASM.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni especificaciones de modelos comparables en la informacion proporcionada. Como referencia cualitativa, los sistemas TTS neuronales habituales (por ejemplo, modelos basados en VITS o FastSpeech) suelen requerir decenas o cientos de MB y GPU para inferencia en tiempo real, mientras que Kucing TTS Elena opera en 8,46 MB sobre CPU; sin embargo, no hay datos publicados que permitan una comparacion numerica rigurosa.

## Limitaciones y advertencias

- Calidad no de estudio: el propio autor indica que no es calidad de estudio.
- Nombres propios, siglas y prestamos del ingles pueden pronunciarse incorrectamente debido al G2P basado en reglas.
- No hay puntuacion publicada de code-switching (mezcla de idiomas).
- El texto largo se divide en fragmentos, lo que puede alterar el ritmo de la locucion.
- Solo soporta malayo (ms); no hay soporte multilingue.
- El CER de 8,43 % se midio con Whisper large-v3 como proxy, no con escucha humana; no se ha medido UTMOS.
- Es voz sintetica: el autor solicita indicar explicitamente que la voz es sintetica cuando se utilice.
- Licencia Apache 2.0: permite uso comercial con atribucion segun los terminos de la licencia y el archivo NOTICE del repositorio.
- Repositorio con 0 likes y 199 descargas en el momento de la consulta; ecosistema y soporte limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kucing-tts-elena-0.2
- Demo en navegador (Space): https://huggingface.co/spaces/Suarify/kucing-tts-web
