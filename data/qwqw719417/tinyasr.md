# qwqw719417/TinyASR

## Resumen
TinyASR es una colección de modelos de reconocimiento automático del habla (ASR) multilingües desarrollada por el autor qwqw719417, con librería de inferencia ligera asociada. Se basa en arquitecturas Zipformer y Zapformer, cuantizadas en INT4, con checkpoints en float32 en formato safetensors para reentrenamiento y ajuste fino. El objetivo declarado es llevar ASR multilingüe competitivo a dispositivos móviles, escritorio y navegador (WebAssembly) con descargas de entre 30 y 38 MiB por modelo y 75 idiomas cubiertos.

El modelo resuelve el problema del reconocimiento de voz en entornos con recursos limitados mediante modelos cuantizados y streaming, con soporte de segunda pasada de contexto completo, puntuación, mayúsculas, marcas de tiempo por palabra y detección de actividad de voz integrada. Incluye además un modelo auxiliar de identificación de idioma hablado (tinylid, 78 idiomas, ~4 MiB) y un segmentador de párrafos (tinypar, 700 KB).

Su relevancia actual radica en la combinación de tamaño reducido, licencia Apache 2.0 y despliegue sin dependencias en múltiples plataformas (ARM, x86_64 con AVX-512 VNNI, WebAssembly con SIMD128). El modelo tiene 0 descargas y 0 likes en Hugging Face en la fecha de consulta, lo que sugiere un proyecto recién publicado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Zipformer / Zapformer (codificador de reconocimiento de voz) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de streaming y modo de contexto completo, sin cifra) |
| Tipos de cuantización | INT4 (modelos de runtime .tzf.gz); checkpoints float32 en safetensors |
| Idiomas soportados | 75 idiomas (incluye variantes de escritura y yue, zh, en, es, fr, de, ru, ar, hi, etc.) |
| Licencia | Apache 2.0 |
| Formato de pesos | .tzf.gz (runtime INT4), safetensors (float32 y float32 desquantizado) |

## Arquitectura y entrenamiento
La arquitectura se basa en Zipformer y una variante denominada Zapformer, descritas en la model card como base de los modelos cuantizados. No se especifican en la información proporcionada el número total de parámetros, la composición exacta del dataset de entrenamiento ni el número de tokens o horas de audio empleados. La model card menciona scripts de entrenamiento desde cero, ajuste fino de checkpoints float32, promediado de checkpoints y entrenamiento con cuantización consciente (QAT) para exportar a `.tzf.gz`, pero no detalla el procedimiento de alineación (RLHF, DPO u otros).

Se incluyen componentes diferenciados: 40 modelos (30 checkpoints originales de entrenamiento y 10 checkpoints de runtime desquantizados) en formato safetensors, junto con `config.json`, `tokens.json` y tokenizadores SentencePiece recuperados. El repositorio contiene 38 paquetes de idioma ASR, un modelo de identificación de idioma hablado (`tinylid.bin.gz`, 78 idiomas, encoder Whisper-tiny de 4 bits) y un segmentador de párrafos (`tinypar`). El runtime usa kernels SIMD para ARM (`i8mm`, `dotprod`, NEON), x86_64 (AVX-512 VNNI, AVX-VNNI, AVX2, AVX) y WebAssembly (SIMD128).

## Capacidades
- Reconocimiento automático del habla (ASR) multilingüe en 75 idiomas, incluyendo variantes de escritura y chino y cantonés.
- Modo de streaming con actualizaciones en tiempo real de la frase abierta y segunda pasada de contexto completo sobre grabaciones finalizadas.
- Puntuación automática, capitalización, marcas de tiempo por palabra y división automática de párrafos para textos largos (mediante `tinypar`, ~700 KB).
- Detección de actividad de voz (VAD) integrada mediante Silero VAD y detección de fin de turno.
- Identificación de idioma hablado integrada (`tinylid`, 78 idiomas, ~4 MiB), con C API propia (`include/tinylid.h`) y uso restringido al habla detectada por VAD.
- Inferencia en dispositivo con bajo consumo de memoria (~100 MiB de RAM).
- Despliegue en plataformas móviles, escritorio y navegador (WebAssembly).
- Exportación de modelos cuantizados INT4 a partir de checkpoints float32.

## Casos de uso
- **Dictado en tiempo real en móviles**: el modelo soporta streaming con actualización de la frase abierta y detección de fin de turno, lo que permite usar transcripción continua en aplicaciones Android o iOS con detección automática de idioma hablado.
- **Transcripción de reuniones y grabaciones largas**: la segunda pasada de contexto completo sobre grabaciones finalizadas, junto con la segmentación de párrafos para textos de más de 300 caracteres, permite producir transcripciones formateadas sin postprocesado adicional.
- **Aplicaciones web sin servidor**: los modelos WebAssembly con SIMD128 permiten integrar ASR en el navegador sin enviar audio a servicios externos, adecuado para aplicaciones de privacidad estricta.
- **Subtitulado y transcripción de vídeo/audio**: la model card cita integraciones de referencia en Telegram-Android para captioning de vídeo y audio y dictado en directo, usando las marcas de tiempo por palabra para sincronización.
- **Procesamiento por lotes en infraestructura marginal**: con descargas de 30–38 MiB por idioma y ~100 MiB de RAM, es adecuado para dispositivos embebidos o servidores pequeños que procesan grabaciones de distintos idiomas con `tinylid` como selector previo.
- **Ajuste fino específico de dominio**: los checkpoints float32 en safetensors y los scripts de entrenamiento permiten adaptar un modelo por idioma a vocabulario especializado (médico, jurídico, técnico) y reexportar a INT4 con QAT.
- **Evaluación de implantación en dispositivos**: las métricas declaradas en la model card (~39× tiempo real en Samsung Galaxy Z Fold7, ~120× en Apple Silicon M5 Pro con 4 hilos, ~60× en Chrome con M5 Pro y 4 hilos en modo `beam=4`) permiten estimar el coste computacional antes de integrar el modelo en un producto.

## Benchmarks y rendimiento
La model card incluye una tabla comparativa de WER/CER sobre FLEURS y Common Voice 17 frente a MLKit, Apple Speech y Apple Dict. Los datos proporcionados están parcialmente truncados; se recogen los fragmentos disponibles a continuación:

| Tamaño | Idioma | FLEURS tinyasr (WER/CER) | FLEURS MLKit | FLEURS Apple Speech | FLEURS Apple Dict | CV17 tinyasr | CV17 MLKit | CV17 Apple Speech | CV17 Apple Dict |
|---|---|---|---|---|---|---|---|---|---|
| 31.9 MiB | Inglés | 7.8 / 3.4 | 11.6 / 5.6 | 7.4 / 3.2 | 12.1 / 5.6 | 13.5 / 6.6 | 22.3 / 12.9 | 11.7 / 5.8 | 20.4 / 11.7 |
| 31.9 MiB | Ruso | 5.1 / 1.4 | 11.6 / 3.4 | — | 10.8 / 3.0 | no disponible | no disponible | no disponible | no disponible |

No se han publicado en la información disponible resultados para otros idiomas ni benchmarks de tipos MMLU, HumanEval o GSM8K, que no aplican a un modelo ASR. La comparación completa está enlazada en la tabla de benchmark del autor.

## Requisitos de hardware
- **VRAM y RAM estimadas**: el modelo de runtime INT4 ocupa entre 30 y 38 MiB en disco (comprimido en gzip) y aproximadamente 100 MiB de RAM durante la inferencia. El checkpoint float32 tiene un tamaño mayor; el repositorio completo ocupa 11.4 GB.
- **GPU y aceleradores**: no se mencionan GPU concretas; las mediciones publicadas son con CPU clásica y móvil. La librería explota kernel SIMD en CPU: ARM (`i8mm`, `dotprod`, NEON), x86_64 (AVX-512 VNNI, AVX-VNNI, AVX2, AVX) y WebAssembly SIMD128. No se confirma soporte de CUDA.
- **Consumer GPU**: al no documentarse soporte GPU, no se puede afirmar compatibilidad con GPUs de consumo; el diseño está orientado a CPU y WebAssembly.
- **Opciones de despliegue**: librería Rust con C API (`include/tinyasr.h`, `include/tinylid.h`), binario nativo (`libtinyasr.a`) y build WebAssembly; la integración de referencia es Telegram-Android. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput declarados**: ~39× tiempo real en Samsung Galaxy Z Fold7, ~120× tiempo real en Apple Silicon M5 Pro con 4 hilos y ~60× tiempo real en Chrome con M5 Pro y 4 hilos, en modo de contexto completo con `beam=4`. No se ofrecen cifras para hardware genérico ni para streaming puro.

## Comparativa con modelos similares

| Modelo | Tamaño | Idiomas | Licencia | Rendimiento ASR (FLEURS, inglés) | Disponibilidad |
|---|---|---|---|---|---|
| TinyASR (31.9 MiB, INT4) | 30–38 MiB (INT4) | 75 | Apache 2.0 | WER 7.8 / CER 3.4 | Hugging Face + GitHub |
| MLKit | no disponible | no disponible | propietaria | WER 11.6 / CER 5.6 | SDK de Google |
| Apple Speech | no disponible | no disponible | propietaria | WER 7.4 / CER 3.2 | SDK de Apple |
| Apple Dict | no disponible | no disponible | propietaria | WER 12.1 / CER 5.6 | SDK de Apple |

La comparativa disponible en la información se limita a estas alternativas propietarias, que no permiten reconstruir tamaños ni parámetros. No se proporcionan comparaciones con Whisper, wav2vec2 ni otros modelos open source, por lo que no es posible completar esa dimensión con datos verificables.

## Limitaciones y advertencias
- No se documentan sesgos conocidos ni evaluación por subconjuntos demográficos o acentos; no puede asumirse equidad de rendimiento entre los 75 idiomas.
- El riesgo de alucinación en ASR se manifiesta como transcripciones incorrectas o inserciones en audio ruidoso; no se publican tasas de error en condiciones adversas (ruido de fondo, solapamiento de voz, audio de baja calidad).
- La tabla de benchmarks disponible está truncada; varios idiomas y métricas de Common Voice 17 no están presentes en la información recibida.
- La ventana de audio y las limitaciones de longitud de contexto no están especificadas; la segunda pasada de contexto completo actúa sobre grabaciones finalizadas, pero se desconoce el límite práctico de duración.
- La licencia Apache 2.0 permite uso comercial y modificación, siempre que se cumplan sus condiciones de atribución; no se indican restricciones adicionales.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta y una fecha de creación igual a la de actualización (2026-12-31); la madurez del proyecto y el soporte comunitario son inciertos.
- Al no haber soporte documentado para GPU (CUDA/ROCm), el rendimiento en servidores GPU dedicados no está caracterizado y puede no superar la inferencia en CPU optimizada.
- Los kernels SIMD dependen de instrucciones específicas (AVX-512 VNNI, AVX-VNNI, i8mm); en CPUs sin esas extensiones el rendimiento puede degradarse a los caminos de menor ancho (AVX2, AVX, NEON).

## Enlaces
- Hugging Face: https://huggingface.co/qwqw719417/TinyASR
- Repositorio GitHub (Rust / C API / WebAssembly): https://github.com/dkaraush/tinyasr
- Demo web en directo: https://dkaraush.github.io/tinyasr/web/
- Benchmark completo: https://dkaraush.github.io/tinyasr/benchmark.html
- Integración de referencia en Telegram-Android: https://github.com/TelegramMessenger/Telegram-Android
- Nota: la model card menciona el identificador `TelegramMessenger/TinyASR` en los comandos de descarga; el ID del repositorio consultado es `qwqw719417/TinyASR`.
