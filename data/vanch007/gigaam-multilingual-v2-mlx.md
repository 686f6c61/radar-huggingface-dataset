# vanch007/GigaAM-Multilingual-v2-MLX

## Resumen

GigaAM-Multilingual-v2-MLX es la conversión a MLX del modelo de reconocimiento automático del habla (ASR) `ai-sage/GigaAM-Multilingual-v2`, publicada por el usuario vanch007. Se trata de un port nativo para Apple Silicon que elimina por completo las dependencias de PyTorch y Torchaudio en tiempo de ejecución, ofreciendo pesos en formato safetensors listos para ejecutarse con la librería MLX de Apple.

El modelo base tiene 776 millones de parámetros y cubre 21 idiomas más un modo `auto` de detección de idioma. Incorpora dos cabezas RNN-T (`raw` y `e2e`), mecanismos `LanguageFiLM` y `LanguageLateFusion` para condicionamiento por idioma, y soporte de streaming con estado en ventanas de 160 ms, 320 ms y 640 ms. El repositorio incluye además los pesos de un VAD basado en Conformer (`vad.safetensors`, 5,1 MB).

Su relevancia radica en el rendimiento en hardware Apple: según las cifras publicadas por el autor, la versión cuantizada a 8 bits alcanza un RTF de 0,0103 (unas 97 veces más rápido que tiempo real) en un M3 Max, con una memoria activa de 828,4 MB y paridad numérica exacta frente a PyTorch en inglés, ruso, alemán y modo `auto`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNN-T (transducer) con encoder tipo Conformer/Zapformer, doble cabeza `raw` y `e2e`, condicionamiento `LanguageFiLM` y `LanguageLateFusion` |
| Parametros totales | 776.477.605 (modelo base); el repo incluye ademas `vad.safetensors` de 5,1 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR; ventanas de streaming con estado de 160 ms, 320 ms y 640 ms) |
| Tipos de cuantizacion | float16 y 8-bit (Q8) en MLX |
| Idiomas soportados | 21 idiomas mas modo `auto` (la model card no enumera la lista completa) |
| Licencia | MIT, con atribucion al modelo base `ai-sage/GigaAM-Multilingual-v2` |
| Formato de pesos | safetensors (MLX), `model.safetensors` de 1.574.765.402 bytes y `vad.safetensors` de 5,1 MB; repo de 1,6 GB |

## Arquitectura y entrenamiento

El modelo es un sistema ASR de tipo RNN-T (Recurrent Neural Network Transducer) con un encoder basado en Conformer/Zapformer, según las etiquetas de la model card. Dispone de dos cabezas de decodificación, `raw` y `e2e`, que producen transcripciones en paralelo; el autor reporta paridad numérica del 100 % entre ambas cabezas respecto a la implementación de referencia en PyTorch. El condicionamiento multilingüe se realiza mediante `LanguageFiLM` y `LanguageLateFusion`, lo que permite fijar el idioma de transcripción o dejar que el modelo lo detecte automáticamente.

El modo streaming es con estado (stateful) y admite tres granularidades de ventana: 160 ms, 320 ms y 640 ms. El repositorio incluye además un detector de actividad de voz (VAD) con arquitectura Conformer cuyos pesos coinciden con la referencia PyTorch dentro de un error absoluto máximo de 5,364e-7 (coseno 1,000000000). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla multilingüe en 21 idiomas, con modo `auto` de detección de idioma.
- Transcripción en streaming con estado en ventanas de 160 ms, 320 ms y 640 ms.
- Doble salida de decodificación (`raw` y `e2e`) con paridad numérica verificada frente a PyTorch.
- Detección de actividad de voz (VAD) integrada mediante un modelo Conformer independiente.
- Condicionamiento explícito de idioma mediante `LanguageFiLM` y `LanguageLateFusion`.
- Ejecución nativa en Apple Silicon con MLX, sin dependencias de PyTorch ni Torchaudio.
- Cuantización a 8 bits (Q8) y float16 para reducir memoria y latencia.
- Salida estructurada en JSON desde la CLI del runtime `mlx-gigaam`.
- No dispone de capacidades de generación de texto, razonamiento, código, visión ni tool calling: es un modelo exclusivamente de ASR.

## Casos de uso

- Transcripción en tiempo real en aplicaciones de macOS e iOS: el modo streaming con ventanas de 160 ms y un RTF de 0,0103 en M3 Max permite subtitulado en directo con latencia baja sin salir del ecosistema Apple.
- Dictado por voz local y privado: al ejecutarse íntegramente en el dispositivo con MLX, las grabaciones no abandonan el equipo, lo que resulta adecuado para entornos con requisitos de confidencialidad.
- Procesado por lotes de archivos de audio multilingües: el modo `auto` y los 21 idiomas soportados permiten transcribir corpus heterogéneos sin configurar el idioma por archivo.
- Segmentación previa con VAD: el `vad.safetensors` incluido permite recortar silencios y dividir audio largo antes de pasarlo al reconocedor, reduciendo cómputo y errores en grabaciones con pausas.
- Integración en pipelines de reuniones o entrevistas: la doble cabeza `raw`/`e2e` y la salida JSON de la CLI facilitan el postprocesado y la comparación de hipótesis en sistemas de actas automáticas.
- Prototipado e investigación en ASR sobre Apple Silicon: el runtime `mlx-gigaam` sin PyTorch simplifica la instalación y permite medir latencia y memoria con precisión en equipos de desarrollo Mac.
- Aplicaciones de accesibilidad: subtitulado de vídeo o asistencia auditiva en local, aprovechando el bajo consumo de memoria (828,4 MB activos en Q8) para ejecución concurrente con otras apps.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (audio de 6,08 s, Apple M3 Max):

| Precision / Backend | Full-Ctx Mean (ms) | RTF | Chunk streaming 160 ms (ms) | Memoria activa | Paridad `raw` y `e2e` vs PyTorch |
|---|---:|---:|---:|---:|---|
| MLX 8-bit Q8 | 62,5 | 0,0103 (~97x tiempo real) | 18,21 (4,0x MPS) | 828,4 MB MLX | 100 % exacta (EN/RU/DE/`auto`) |
| MLX float16 | 68,9 | 0,0113 (~88x tiempo real) | 21,73 (3,4x MPS) | 1.648,1 MB MLX | 100 % exacta (diff 3,54e-5, cos=1,000) |
| PyTorch MPS (fp32) | 281,2 | 0,0463 | 72,98 | 3.149,1 MB MPS | Línea base |
| PyTorch CPU (fp32) | 1.602,9 | 0,2636 | 3.205,47 | 4.907,8 MB RSS | Línea base |

El VAD Conformer coincide con PyTorch con una diferencia absoluta máxima de 5,364e-7 y coseno 1,000000000.

## Requisitos de hardware

- Memoria activa de 828,4 MB en MLX con cuantización 8-bit y 1.648,1 MB en float16, según las mediciones del autor en M3 Max.
- Optimizado para Apple Silicon (M1, M2, M3 y M4 en sus distintas variantes); los benchmarks publicados corresponden a un M3 Max.
- No se han publicado mediciones para GPU NVIDIA, aunque el modelo base `ai-sage/GigaAM-Multilingual-v2` puede ejecutarse con PyTorch en CUDA o MPS.
- Despliegue mediante el runtime `mlx-gigaam` (CLI y API Python) del repositorio GitHub del autor; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Throughput estimado: RTF de 0,0103 en Q8 y 0,0113 en float16 sobre M3 Max, es decir, aproximadamente 88-97 veces más rápido que tiempo real para audio completo.
- Latencia de streaming: 18,21 ms por fragmento de 160 ms en Q8.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto / streaming | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GigaAM-Multilingual-v2-MLX (este) | 776M | 21 + `auto` | Streaming 160/320/640 ms | MIT | Hugging Face, runtime `mlx-gigaam` |
| ai-sage/GigaAM-Multilingual-v2 | 776M | 21 + `auto` | Streaming 160/320/640 ms | MIT | Hugging Face, PyTorch |
| vanch007/GigaAM-v4-MLX | 238M (repo 469M) | RU + EN | no disponible | no disponible | Hugging Face, runtime `mlx-gigaam` |

No se dispone de datos comparativos frente a otros sistemas ASR multilingües como Whisper o Parakeet en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo exclusivamente de reconocimiento del habla: no genera texto libre, no razona y no soporta tool calling ni agentes.
- No se han publicado datos sobre sesgos, tasas de error por idioma (WER) ni composición del dataset de entrenamiento.
- La lista completa de los 21 idiomas no aparece en la model card; conviene verificar el idioma concreto antes de desplegar.
- El rendimiento publicado se ha medido únicamente en Apple Silicon (M3 Max); no hay cifras para otras plataformas.
- El modelo está pensado para MLX: su uso fuera de Apple Silicon requiere recurrir al modelo base en PyTorch.
- Aunque la licencia es MIT, debe conservarse la atribución al modelo base `ai-sage/GigaAM-Multilingual-v2` (Copyright (c) 2026 Giga).
- El repositorio tiene pocas descargas (79) y ningún like en el momento de la ficha, por lo que la validación comunitaria es limitada.
- Riesgo de alucinación en ASR: en audio con ruido, solapamiento de hablantes o idiomas no cubiertos pueden aparecer transcripciones incorrectas; se recomienda usar el VAD incluido y fijar el idioma cuando se conozca.

## Enlaces

- Hugging Face: https://huggingface.co/vanch007/GigaAM-Multilingual-v2-MLX
- Modelo base: https://huggingface.co/ai-sage/GigaAM-Multilingual-v2
- Runtime MLX y benchmarks: https://github.com/vanch007/mlx-gigaam
- Modelo hermano RU+EN: https://huggingface.co/vanch007/GigaAM-v4-MLX
- Perfil del autor en Hugging Face: https://huggingface.co/vanch007
- X (Twitter) del autor: https://x.com/vanchYe
