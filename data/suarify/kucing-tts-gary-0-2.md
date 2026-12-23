# Suarify/kucing-tts-gary-0.2

## Resumen

Kucing TTS: Gary es un modelo compacto de síntesis de voz (text-to-speech) para malayo desarrollado por Suarify, distribuido como un único archivo ONNX de 8,46 MB con pesos cuantizados a int8. Forma parte de la serie Kucing TTS, en la que cada voz se empaqueta en un archivo ONNX independiente y se ejecuta tanto en navegador (WebGPU o WASM) como en una sola hebra de CPU en Node.js o Python.

La voz Gary se describe como andrógina, con una F0 natural más alta que el resto de voces de la serie. El modelo emplea un decodificador compacto de tipo source-filter para habla en malayo, con un front end de G2P (grafema a fonema) basado en reglas. Su relevancia radica en el despliegue en entornos con recursos muy limitados: 7,9 millones de pesos int8, inferencia a unas 24 veces el tiempo real en una hebra de CPU y 4,4 veces en WASM, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador source-filter compacto con front end G2P basado en reglas |
| Parametros totales | Aproximadamente 7,9 M (7.795.388 pesos int8) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | int8 (pesos), fp16 (constantes), bases DFT generadas |
| Idiomas soportados | Malayo (ms) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`onnx/model_quantized.onnx`, 8.456.419 bytes) |

## Arquitectura y entrenamiento

El modelo es un decodificador source-filter compacto orientado a habla en malayo. La entrada de texto se procesa mediante el front end G2P basado en reglas del proyecto Kucing TTS, que convierte grafemas en fonemas antes de la síntesis. Los pesos se almacenan en int8 con constantes en fp16 y bases DFT generadas, lo que reduce el tamaño del archivo a 8,46 MB (8,06 MiB); el repositorio completo ocupa unos 8,7 MB incluyendo G2P, configuración y código de inferencia.

No se han publicado en la información disponible datos sobre el número de tokens o horas de audio de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La versión 0.2 introduce un grafo seguro para WebGPU (sin operaciones float64 y con límites de slice int64 acotados), manteniendo los pesos sin cambios respecto a la versión 0.1.

## Capacidades

- Síntesis de voz (text-to-speech) en malayo a partir de texto.
- Salida de audio float32 a 24 kHz.
- Voz andrógina con F0 natural más alta dentro de la serie Kucing TTS.
- Ejecución en navegador mediante WebGPU o WASM.
- Ejecución en Node.js y Python sobre una sola hebra de CPU con ONNX Runtime.
- Front end G2P basado en reglas para el malayo.
- No dispone de soporte de tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso, al ser un modelo exclusivamente de TTS.

## Casos de uso

- Lectura de avisos y notificaciones en aplicaciones web: el modelo se ejecuta en el navegador vía WebGPU o WASM, por lo que puede sintetizar mensajes en malayo sin enviar texto a un servidor externo.
- Asistentes de voz embebidos en dispositivos con recursos limitados: con 8,46 MB de pesos y ejecución en una hebra de CPU a unas 24 veces el tiempo real, es viable en hardware sin GPU.
- Generación de audio para contenidos en malayo en pipelines de Node.js: la API `speak()` de `@suarify/kucing-tts` permite producir WAV de forma programática en servidores ligeros.
- Prototipado de interfaces accesibles: lectura en voz alta de texto en malayo para personas con discapacidad visual en aplicaciones web.
- Locuciones sintéticas para vídeos o tutoriales en malayo: la velocidad de síntesis (4,4 veces el tiempo real en WASM) permite generar audio por lotes en el propio navegador.
- Pruebas de integración de TTS en entornos CI: al ser un único archivo ONNX con inferencia determinista en CPU, se puede incluir en tests automáticos de audio sin dependencias pesadas.
- Aplicaciones offline de aprendizaje de malayo: pronunciación de frases mediante el front end G2P basado en reglas, sin conexión a red.

## Benchmarks y rendimiento

Evaluación con Whisper large-v3 sobre 40 frases de malayo reservadas (solo voz Gary):

| Metrica | Valor |
|---|---|
| CER medio | 24,97 % |
| CER mediana | 19,55 % |
| Velocidad en CPU (1 hebra, ONNX Runtime) | Aproximadamente 24x tiempo real |
| Velocidad en navegador (WASM) | Aproximadamente 4,4x tiempo real |
| UTMOS | No medido |
| Test de escucha humano | No medido |

Notas del autor: la métrica es CER, no WER; la transcripción de Whisper es un proxy imperfecto de la escucha humana, y el tono andrógino alto resulta más difícil para Whisper, por lo que la escucha debe ser el criterio principal de calidad. Las mediciones de velocidad se realizaron sobre la voz Elena, no cronometradas por separado para Gary.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo está diseñado para ejecutarse en CPU o en navegador sin GPU dedicada.
- GPU recomendadas: no aplica; la ejecución en navegador puede usar WebGPU, pero no se especifican modelos de GPU.
- Cabe en cualquier equipo consumer: 8,46 MB de pesos int8 y ejecución en una sola hebra de CPU.
- Opciones de despliegue: ONNX Runtime (Python y Node.js), navegador con WebGPU o WASM, paquete `@suarify/kucing-tts` para JavaScript y librería `kucing` para Python.
- Latencia y throughput: aproximadamente 24x tiempo real en una hebra de CPU y 4,4x en WASM en navegador (medido sobre la voz Elena).

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la información disponible. Como referencia de categoría, los sistemas TTS neuronales habituales (por ejemplo, modelos basados en VITS o FastSpeech) suelen requerir decenas o cientos de megabytes de pesos y GPU para inferencia en tiempo real, mientras que Kucing TTS: Gary se limita a 8,46 MB y CPU; sin embargo, no se dispone de cifras de benchmarks de esos modelos en esta ficha para una comparación cuantitativa.

## Limitaciones y advertencias

- Calidad no de nivel de estudio; el autor lo indica explícitamente.
- Nombres propios, siglas y préstamos del inglés pueden pronunciarse incorrectamente debido al G2P basado en reglas.
- No hay puntuación publicada de code-switching.
- El texto largo se divide en fragmentos, lo que puede alterar el ritmo de la locución.
- El CER medio de 24,97 % con Whisper large-v3 indica una fidelidad limitada en la transcripción automática; se recomienda validar con escucha humana.
- El tono andrógino alto es más difícil de transcribir para Whisper, lo que puede inflar el CER.
- Solo soporta malayo (ms); no hay soporte multilingüe.
- Es voz sintética: el autor pide indicar explícitamente su uso como tal.
- Licencia Apache 2.0: permite uso comercial con atribución según los términos de `LICENSE` y `NOTICE`.
- No se han publicado resultados de UTMOS ni de pruebas de escucha humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kucing-tts-gary-0.2
- Demo en navegador (Space): https://huggingface.co/spaces/Suarify/kucing-tts-web
