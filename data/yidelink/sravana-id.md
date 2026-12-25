# yidelink/Sravana.iD

## Resumen

Sravana.iD es un modelo de reconocimiento automático del habla (ASR) en indonesio desarrollado por el usuario yidelink, diseñado para ejecutarse íntegramente en el dispositivo del usuario (navegador mediante WebAssembly, Android o CPU de escritorio) sin conexión a red. Se trata de un modelo extremadamente ligero: 9,95 millones de parámetros (aproximadamente 0,01B), con arquitectura Conformer CTC de 16 capas, cuantizado a INT8 y distribuido en formato ONNX junto con tablas auxiliares de contexto de 3-gramas.

Su relevancia radica en que demuestra que es posible obtener transcripción de voz en tiempo real con una huella de disco de aproximadamente 16,8 MB y un factor de tiempo real (RTF) de 0,045 en CPU, lo que lo hace apto para subtitulado en vivo, dictado y aplicaciones de privacidad estricta donde el audio no puede salir del dispositivo. El modelo se ha reentrenado específicamente para indonesio, con tokenizador BPE de 256 tokens y una tabla de contexto de 3-gramas en indonesio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer CTC (16 capas) |
| Parametros totales | 9,95 M (~0,01B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada de audio mono a 16 kHz) |
| Tipos de cuantizacion | INT8 (ONNX) |
| Idiomas soportados | Indonesio (id) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (INT8) + tablas auxiliares binarias (`context.bin`, `head.bin`, `bpe256.model`, `words.tsv.gz`) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura Conformer CTC de 16 capas, heredada de `n4ze3m/tiny-eco` (Apache-2.0), y posteriormente reentrenada para indonesio. El pipeline de inferencia combina el encoder Conformer cuantizado a INT8 (`tiny-eco.int8.onnx`, 10,75 MB) con un decodificador basado en una tabla de contexto de 3-gramas en indonesio (`context.bin`, 5,0 MB, con 42.567 palabras y 489.134 trigramas), un head de contexto de etiquetas (`head.bin`, 557,6 KB) y un tokenizador SentencePiece BPE-256 específico para indonesio (`bpe256.model`, 243,3 KB).

Los datos de entrenamiento citados en la model card son los conjuntos `google/fleurs` y `espnet/yodas`. No se especifica el número total de horas de audio ni la composición detallada del dataset, ni si se emplearon técnicas de ajuste fino supervisado o refuerzo. La innovación técnica principal es la combinación de un encoder Conformer diminuto con una tabla de contexto de 3-gramas que permite decodificar con precisión aceptable sin necesidad de un modelo de lenguaje neuronal, reduciendo el paquete total de inferencia a unos 16,8 MB y habilitando ejecución en navegador vía `onnxruntime-web` con WebAssembly.

## Capacidades

- Reconocimiento automático del habla (ASR) en indonesio, con salida de texto en minúsculas.
- Transcripción offline en tiempo real con RTF de 0,045 (aproximadamente 22 veces más rápido que el tiempo real) en CPU con WebAssembly a 4 hilos.
- Ejecución en navegador mediante WebAssembly, en Android y en CPU de escritorio.
- Procesamiento local y privado: el audio no se envía a servidores externos.
- Decodificación CTC con asistencia de tabla de 3-gramas en indonesio.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio generativo ni modo de pensamiento.
- No soporta otros idiomas distintos del indonesio.

## Casos de uso

- Subtitulado en vivo en navegador: el modelo puede transcribir audio de micrófono en tiempo real gracias a su RTF de 0,045 y a su ejecución en WebAssembly, sin enviar datos a servidores.
- Dictado offline en aplicaciones Android: con 16,8 MB de paquete y soporte INT8, puede integrarse en apps de notas de voz que funcionan sin conexión.
- Transcripción de reuniones con requisitos de privacidad: al procesarse todo en local, es apto para entornos donde el audio no puede salir del dispositivo.
- Atención al cliente en indonesio en entornos con conectividad limitada: permite transcribir llamadas o mensajes de voz en dispositivos de gama baja.
- Sistemas de accesibilidad para personas con discapacidad auditiva: subtitulado en directo en navegador o móvil sin dependencia de la nube.
- Procesamiento por lotes en CPU de escritorio: transcripción de archivos de audio en Indonesia con un coste computacional muy reducido.
- Integración en pipelines de búsqueda de voz en aplicaciones móviles: conversión de consultas habladas a texto antes de enviar la consulta a un backend.

## Benchmarks y rendimiento

Evaluación sobre FLEURS `id_id` con INT8 y contexto de 3-gramas, medida con `onnxruntime-web` WASM (4 hilos, CPU Intel Core i7-3720QM), sobre los 100 primeros clips de cada split, normalización a minúsculas sin puntuación:

| Split | Clips | Duracion audio | WER % | CER % | RTF (inferencia) | Tiempo de carga |
|---|---:|---:|---:|---:|---:|---:|
| FLEURS `id_id` test | 100 / 687 | 1.213,1 s | 11,17 % | 4,09 % | 0,045 | ~4,8 s |
| FLEURS `id_id` validation | 100 | 1.164,7 s | 12,12 % | 4,32 % | 0,046 | ~4,7 s |

No se han publicado resultados de benchmarks comparativos con otros modelos ASR en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está pensado para CPU y ejecución en navegador (WebAssembly). El paquete completo ocupa aproximadamente 16,8 MB.
- GPU recomendadas: no disponibles; el modelo no está orientado a GPU.
- Cabe en cualquier dispositivo con CPU moderna, incluidos móviles Android y portátiles de gama baja (se ha medido en un Intel Core i7-3720QM).
- Opciones de despliegue: `onnxruntime-web` (WebAssembly en navegador), `onnxruntime` en CPU de escritorio y Android; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: RTF de 0,045 en inferencia con 4 hilos WASM; tiempo de carga del modelo de aproximadamente 4,7-4,8 s.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información proporcionada. Como referencia estructural, el modelo base del que deriva es `n4ze3m/tiny-eco` (Apache-2.0), pero no se han incluido métricas de este ni de otros modelos ASR en indonesio para establecer una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sravana.iD | 9,95 M | No disponible | WER 11,17 % en FLEURS `id_id` test | Apache-2.0 | Hugging Face |
| `n4ze3m/tiny-eco` (base) | No disponible | No disponible | No disponible | Apache-2.0 | Hugging Face / GitHub |
| Otros modelos ASR en indonesio | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Solo soporta indonesio; el habla en inglés u otros idiomas tendrá una precisión mucho menor.
- La salida es en minúsculas y sin puntuación, números ni marcas de tiempo.
- La entrada debe ser audio mono a 16 kHz (la demo de navegador realiza la conversión y el remuestreo automáticamente).
- El modelo es muy pequeño (9,95 M de parámetros), por lo que su precisión en condiciones de ruido, acentos marcados o vocabulario técnico puede degradarse respecto a modelos de mayor tamaño.
- No se han publicado datos sobre sesgos específicos del modelo.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base `n4ze3m/tiny-eco` también debe cumplir dicha licencia.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo se indica como 0,0 GB, lo que sugiere que los archivos pueden no estar publicados o que las métricas no están actualizadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yidelink/Sravana.iD
- Demo en vivo (HF Static Space): https://huggingface.co/spaces/yidelink/Sravana
- Modelo TTS complementario (ANUSvara.iD): https://huggingface.co/yidelink/ANUSvara.iD
- Colección TTS y ASR en indonesio: https://huggingface.co/collections/yidelink/tts-and-asr-indonesian-lightweight-audio-models-6b2c6bc1572d70963657034f
- Modelo base `n4ze3m/tiny-eco`: https://github.com/n4ze3m/tiny-eco
