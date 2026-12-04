# vanch007/GigaAM-Multilingual-v2-MLX

## Resumen

GigaAM-Multilingual-v2-MLX es una conversión a formato MLX del modelo de reconocimiento automático del habla (ASR) ai-sage/GigaAM-Multilingual-v2, publicada por el usuario vanch007. El modelo original, desarrollado por el equipo Giga (ai-sage), es un sistema ASR multilingüe de 776 millones de parámetros que cubre 21 idiomas más un modo automático de detección de idioma. Esta versión MLX reempaqueta los pesos para su ejecución nativa en Apple Silicon sin dependencias de PyTorch ni Torchaudio en tiempo de inferencia.

La arquitectura combina un encoder de tipo Conformer (denominado ZapFormer en la model card) con dos cabezas RNN-T, una de salida "raw" y otra "e2e", e incorpora mecanismos LanguageFiLM y LanguageLateFusion para condicionar el reconocimiento según el idioma seleccionado. El modelo soporta streaming con estados persistentes en ventanas de 160, 320 y 640 ms, lo que lo hace adecuado para transcripción en tiempo real además de para transcripción por lotes.

La relevancia de esta conversión radica en su rendimiento en hardware de consumo Apple: según los datos del autor, la versión cuantizada a 8 bits alcanza un factor de tiempo real (RTF) de 0,0103 en un M3 Max, aproximadamente 4,5 veces más rápido que PyTorch sobre MPS y con paridad numérica exacta frente a la implementación de referencia. El repositorio ocupa 1,6 GB y se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conformer (ZapFormer) con doble cabeza RNN-T (raw y e2e), LanguageFiLM y LanguageLateFusion |
| Parametros totales | 776.477.605 (776M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo ASR; procesa audio en ventanas de streaming de 160/320/640 ms y contexto completo) |
| Tipos de cuantizacion | float16 nativo y cuantizacion 8 bits (Q8) en MLX |
| Idiomas soportados | 21 idiomas mas modo `auto` de deteccion automatica (la lista completa no esta disponible) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX); incluye model.safetensors (1.574.765.402 B) y vad.safetensors (5,1M) |

## Arquitectura y entrenamiento

El modelo es un sistema ASR end-to-end basado en un encoder Conformer (referido como ZapFormer en la documentacion del autor) acoplado a dos cabezas RNN-T: una cabeza "raw" que emite la transcripcion directa y una cabeza "e2e" que produce la salida final del pipeline. La incorporacion de los mecanismos LanguageFiLM (modulacion de caracteristicas condicionada por idioma) y LanguageLateFusion (fusion tardia de informacion linguistica) permite explotar la seleccion explicita de idioma o el modo automatico para mejorar la precision por lengua. El modelo incluye ademas un modulo VAD (deteccion de actividad de voz) basado en Conformer, distribuido como pesos separados en vad.safetensors.

El entrenamiento original corresponde a ai-sage/GigaAM-Multilingual-v2; esta publicacion es una conversion de pesos, no un reentrenamiento. No se dispone en la informacion proporcionada del numero de tokens de audio, la composicion del dataset ni si se aplicaron tecnicas de RLHF o ajuste fino supervisado adicional. La innovacion tecnica destacable de esta version es la implementacion pura en MLX con paridad numerica verificada: el autor reporta diferencias maximas de 3,54e-5 (coseno 1,000) en float16 y coincidencia exacta en Q8 frente a PyTorch, y una diferencia maxima de 5,364e-7 en el modulo VAD.

## Capacidades

- Reconocimiento automatico del habla multilingue en 21 idiomas mas modo automatico de deteccion de idioma.
- Transcripcion por lotes de audio completo con contexto completo.
- Streaming ASR con estado persistente en fragmentos de 160, 320 y 640 ms.
- Doble salida (raw y e2e) mediante dos cabezas RNN-T independientes.
- Deteccion de actividad de voz (VAD) integrada mediante un Conformer separado.
- Ejecucion nativa en Apple Silicon a traves de MLX, sin dependencias de PyTorch ni Torchaudio en tiempo de ejecucion.
- API de Python (`GigaAMModel.from_pretrained` y `model.transcribe`) y CLI (`mlx-gigaam`) con salida JSON.
- No se documentan capacidades de traduccion, diarizacion de hablantes, tool calling ni agentes.

## Casos de uso

- Transcripcion de reuniones en local: el modelo procesa audio completo con contexto largo y VAD integrado para segmentar automaticamente las intervenciones, ejecutandose en un Mac sin enviar datos a la nube.
- Subtitulado en tiempo real: el modo streaming con fragmentos de 160 ms y un RTF de 0,0103 permite generar subtitulos con latencia muy baja en un M3 Max, adecuado para retransmisiones o videoconferencias.
- Asistentes de voz en aplicaciones macOS/iOS: la integracion nativa con MLX y la API de Python facilitan incorporar dictado multilingue en herramientas de escritorio sin dependencias pesadas.
- Procesamiento por lotes de archivos de audio: la CLI con salida JSON permite automatizar la transcripcion de grandes volumenes de grabaciones en pipelines de datos.
- Investigacion en ASR multilingue: la doble cabeza raw/e2e y los mecanismos de condicionamiento por idioma permiten analizar el comportamiento del modelo por lengua y comparar estrategias de fusion linguistica.
- Prototipado rapido en Apple Silicon: al no requerir PyTorch, el modelo se puede desplegar en entornos Python ligeros con `uv`, reduciendo el tiempo de puesta en marcha para pruebas de concepto.
- Transcripcion de contenido audiovisual multilingue: el modo `auto` y los 21 idiomas soportados permiten procesar material en varias lenguas sin configurar manualmente el idioma por archivo.

## Benchmarks y rendimiento

Datos de rendimiento publicados por el autor sobre un Apple M3 Max con audio de 6,08 s:

| Precision / backend | Media contexto completo (ms) | RTF | Fragmento streaming 160 ms (ms) | Memoria activa | Paridad raw/e2e vs PyTorch |
|---|---:|---:|---:|---:|---|
| MLX 8 bits (Q8) | 62,5 | 0,0103 (~97x tiempo real) | 18,21 (4,0x vs MPS) | 828,4 MB | 100% exacta (EN/RU/DE/auto) |
| MLX float16 | 68,9 | 0,0113 (~88x tiempo real) | 21,73 (3,4x vs MPS) | 1.648,1 MB | 100% (diff 3,54e-5, cos=1,000) |
| PyTorch MPS (fp32) | 281,2 | 0,0463 | 72,98 | 3.149,1 MB | Referencia |
| PyTorch CPU (fp32) | 1.602,9 | 0,2636 | 3.205,47 | 4.907,8 MB RSS | Referencia |

El modulo VAD en MLX presenta una diferencia absoluta maxima de 5,364e-7 (coseno 1,000000000) frente a PyTorch. No se han publicado resultados de benchmarks de calidad ASR (WER, CER) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 828,4 MB en cuantizacion Q8 y 1.648,1 MB en float16 para inferencia en MLX.
- Hardware objetivo: Apple Silicon (probado en M3 Max); el modelo esta disenado especificamente para MLX y no para GPU NVIDIA.
- Cabe en cualquier Mac con Apple Silicon con al menos 8 GB de memoria unificada, dado el reducido consumo observado.
- Opciones de despliegue: runtime MLX propio del autor (`mlx-gigaam`, instalable con `uv pip install -e .`), API de Python y CLI. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al tratarse de un modelo ASR y no de un LLM.
- Latencia y throughput: 62,5 ms de media para 6,08 s de audio en Q8 (RTF 0,0103, ~97x tiempo real) y 18,21 ms por fragmento de 160 ms en streaming en M3 Max.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto/streaming | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GigaAM-Multilingual-v2-MLX (este) | 776M | 21 + auto | Streaming 160/320/640 ms | MIT | MLX / Apple Silicon |
| ai-sage/GigaAM-Multilingual-v2 | 776M | 21 + auto | Streaming 160/320/640 ms | MIT | PyTorch (Hugging Face) |
| vanch007/GigaAM-v4-MLX | 238M (repo 469M) | RU + EN | No disponible | MIT | MLX / Apple Silicon |
| Whisper large-v3 | ~1.550M | ~99 idiomas | No streaming nativo | MIT | Multiplataforma (PyTorch, CTranslate2) |

La comparacion con Whisper large-v3 se ofrece como referencia de categoria (ASR multilingue) a partir de conocimiento general; no se dispone de datos de calidad comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo se ejecuta en Apple Silicon mediante MLX; no hay soporte documentado para CUDA, ROCm ni CPU x86.
- La lista completa de los 21 idiomas no esta disponible en la informacion proporcionada; conviene verificar la cobertura antes de usarlo en produccion.
- No se han publicado metricas de calidad (WER/CER) en esta ficha, por lo que el rendimiento en precision no esta cuantificado.
- Al ser una conversion de pesos, hereda los sesgos y limitaciones del modelo original ai-sage/GigaAM-Multilingual-v2.
- Riesgo de errores de transcripcion en audio ruidoso, con acentos marcados o en idiomas con menor representacion en el entrenamiento original.
- El modo `auto` de deteccion de idioma puede confundirse en grabaciones con cambios frecuentes de lengua o audio muy corto.
- La licencia MIT permite uso comercial, pero se debe preservar la atribucion al modelo original (Copyright (c) 2026 Giga).
- El repositorio tiene muy pocas descargas y likes (34 y 0 en el momento de la consulta), por lo que la validacion por parte de la comunidad es limitada.
- No dispone de capacidades de traduccion, diarizacion ni razonamiento; es exclusivamente un sistema ASR.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vanch007/GigaAM-Multilingual-v2-MLX
- Modelo base: https://huggingface.co/ai-sage/GigaAM-Multilingual-v2
- Runtime MLX y benchmarks: https://github.com/vanch007/mlx-gigaam
- Version hermana RU+EN: https://huggingface.co/vanch007/GigaAM-v4-MLX
