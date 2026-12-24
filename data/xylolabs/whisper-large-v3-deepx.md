# Xylolabs/whisper-large-v3-DEEPX

## Resumen

whisper-large-v3-DEEPX es una compilación en grafos DXNN con cuantización INT8 de openai/whisper-large-v3, publicada por Xylolabs para ejecutarse en la NPU DEEPX DX-M1 mediante el runtime dx-open-runtime. No es un modelo entrenado desde cero: es un artefacto de despliegue derivado del checkpoint original de OpenAI (commit 06f233fe06e7), empaquetado en 237 grafos DXNN que ocupan 1.920,2 MB de memoria del dispositivo.

El objetivo es llevar un modelo de reconocimiento automático de voz de 1.550 millones de parámetros a hardware de borde basado en NPU, manteniendo la precisión del modelo original. La ejecución es híbrida: la NPU ejecuta el encoder, las proyecciones del decoder y la cabeza de vocabulario, mientras que el host (CPU) se encarga del log-mel, las LayerNorm, la atención del decoder y la decodificación greedy.

Es relevante porque demuestra una ruta de cuantización INT8 sin pérdida apreciable de calidad (WER de 2,84 % frente a 3,06 % de PyTorch FP32 en 100 clips de LibriSpeech test-clean) y con una tasa de tiempo real de 0,4070 sobre un clip de 11,065 s. Con 0 descargas y 0 likes en el momento de la consulta, es un artefacto muy reciente (creado el 15 de diciembre de 2026) y de nicho, orientado a integradores de hardware DEEPX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3), compilado a grafos DXNN INT8 para NPU DEEPX DX-M1 |
| Parametros totales | 1.550 millones (heredados de openai/whisper-large-v3) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 30 s a 16 kHz, audio mono; salida de hasta 448 tokens por segmento (herencia de Whisper large-v3) |
| Tipos de cuantizacion | INT8 (grafos DXNN precompilados) |
| Idiomas soportados | Ingles (la etiqueta del repositorio indica solo `en`; el modelo base Whisper large-v3 es multilingue, pero el artefacto no declara ni valida otros idiomas) |
| Licencia | Apache 2.0 (heredada de openai/whisper-large-v3) |
| Formato de pesos | Grafos DXNN (237 grafos, 1.920,2 MB de memoria de dispositivo); repositorio de 2,1 GB |

## Arquitectura y entrenamiento

El artefacto reutiliza el transformer encoder-decoder de Whisper large-v3, entrenado originalmente por OpenAI sobre datos de audio-etiqueta a gran escala con supervisión débil y fuerte, e incluye las etapas posteriores de ajuste del modelo base. Xylolabs no ha entrenado ni ajustado el modelo: ha tomado el checkpoint 06f233fe06e7 y lo ha particionado en 237 grafos DXNN cuantizados a INT8 para el acelerador DX-M1.

La particularidad técnica es la división de trabajo entre NPU y host. En la NPU residen el encoder completo, las proyecciones del decoder y la cabeza de vocabulario; en la CPU quedan el cálculo del espectrograma log-mel, las LayerNorm, la atención del decoder y la decodificación greedy. Esta partición explica el tiempo del encoder de 2,682 s dentro de los 4,504 s totales del clip de 11,065 s y que la memoria de dispositivo sea de 1.920,2 MB. El runtime dx-open-runtime, con el driver dxm1-open, expone la ejecución mediante una aplicación C++20 con OpenMP; el modo `WHISPER_MODE=fast` fija unos 24 MiB de DMA y requiere ajustar `ulimit -l`.

## Capacidades

- Reconocimiento automático de voz (ASR) en ingles sobre audio mono a 16 kHz de hasta 30 s por petición.
- Salida de tokens de texto que se descodifica con el tokenizer de openai/whisper-large-v3 para obtener la transcripción.
- Sin marcas de tiempo: la integración documentada genera transcripciones en ingles sin timestamps.
- Inferencia sobre NPU DEEPX DX-M1 con cuantización INT8, lo que reduce el consumo energetico y libera la CPU para otras tareas.
- Ejecución híbrida NPU/CPU con runtime nativo (C++20) y sin dependencia de PyTorch en tiempo de inferencia.
- Generacion de codigo, matemáticas, visión, tool calling, agentes y capacidades multilingües: no disponibles; el artefacto solo cubre ASR en ingles.

## Casos de uso

- Transcripcion en dispositivos de borde con NPU DX-M1: se ejecuta localmente sin GPU ni nube, con RTF de 0,4070 sobre un clip de 11,065 s; adecuado para cajas de voz, kioscos o equipos industriales donde no se puede enviar audio fuera.
- Subtitulado offline de audio en ingles: el pipeline se aplica a grabaciones de hasta 30 s por ventana y se encadena para archivos más largos; el WER de 2,84 % en test-clean lo hace viable para contenido limpio.
- Analitica de llamadas y reuniones en ingresos: el coste de computo recae en la NPU y la CPU solo ejecuta la atención del decoder y el decodificado greedy, lo que permite procesar lotes en un dispositivo embebido.
- Asistentes de voz con activación por voz: el tamaño de 1.920,2 MB de memoria de dispositivo cabe en una NPU dedicada, liberando la CPU para el detector de palabra de activación y la lógica de diálogo.
- Pipelines de accesibilidad para personas con discapacidad auditiva: transcripcion en tiempo casi real (menos de 0,5 s por segundo de audio) en hardware de bajo consumo.
- Evaluación y prototipado de hardware DEEPX: el repositorio incluye `BENCHMARKS.md` y scripts de compilacion que sirven como referencia para portar otros modelos de la familia Whisper a DX-M1.
- Procesado por lotes en el borde de archivos de audio de hasta 30 s con `WHISPER_MODE=fast`, útil para auditoría de contenidos y archivado documental en ingles.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en DX-M1 M.2 (PCIe 3.0 x4, firmware 2.7.6), CPU Ryzen 5 9600X y `dxm1-open 3.2.2`, mediana de 10 ejecuciones sobre el clip de 11,065 s `6930-75918-0004` de LibriSpeech test-clean y WER de corpus sobre 100 clips adicionales (2.186 palabras).

| Metrica | Valor |
|---|---|
| Tiempo del clip de 11,065 s | 4,504 s (RTF 0,4070) |
| Tiempo del encoder | 2,682 s |
| Memoria de dispositivo | 1.920,2 MB (237 grafos) |
| Tokens del clip de referencia | mismos que PyTorch FP32 |
| WER, 100 clips test-clean | 2,84 % (PyTorch FP32: 3,06 %) |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K u otros conjuntos estándar de LLM; el artefacto solo reporta métricas de ASR.

## Requisitos de hardware

- NPU DEEPX DX-M1 (por ejemplo, módulo M.2 sobre PCIe 3.0 x4, firmware 2.7.6) con 1.920,2 MB de memoria de dispositivo disponibles.
- CPU host para el log-mel, las LayerNorm, la atención del decoder y el decodificado greedy; el ejemplo usa un Ryzen 5 9600X con 6 hilos OpenMP.
- 2,1 GB de espacio en disco para el repositorio.
- No cabe en GPU de consumo (RTX 4090, etc.): los pesos están en formato DXNN para NPU, no en safetensors ni GGUF; no se soporta con vLLM, llama.cpp, Ollama ni TGI.
- Despliegue mediante dx-open-runtime y el driver dxm1-open: se compila `src/whisper_dx.cpp` con g++ C++20 y OpenMP y se ejecuta sobre audio convertido a float32 mono a 16 kHz con ffmpeg.
- Latencia y throughput: 4,504 s por un clip de 11,065 s (RTF 0,4070); la ejecución requiere `WHISPER_MODE=fast` y unos 24 MiB de memoria bloqueada para DMA (ajustar `ulimit -l`).
- Restricción del runtime: solo Linux; la inferencia está limitada a ingles y sin marcas de tiempo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Rendimiento ASR | Licencia | Disponibilidad / formato |
|---|---|---|---|---|---|
| Xylolabs/whisper-large-v3-DEEPX | 1.550 M | 30 s a 16 kHz, ingles | 2,84 % WER (100 clips LibriSpeech test-clean), RTF 0,4070 | Apache 2.0 | DXNN INT8 para DX-M1, solo Linux con dx-open-runtime |
| openai/whisper-large-v3 | 1.550 M | 30 s a 16 kHz, multilingue | 3,06 % WER en el mismo conjunto (PyTorch FP32 segun el autor) | Apache 2.0 | safetensors/PyTorch, ampliamente desplegable en GPU/CPU |
| openai/whisper-large-v2 | 1.550 M | 30 s a 16 kHz, multilingue (sin datos de tono/velocidad) | No disponible en la información proporcionada | Apache 2.0 | safetensors/PyTorch |
| Faster-whisper / CTranslate2 (versión cuantizada de large-v3) | 1.550 M | 30 s a 16 kHz | No disponible en la información proporcionada | Apache 2.0 | CTranslate2, ejecución en CPU/GPU |

## Limitaciones y advertencias

- El artefacto declara exclusivamente ingles; el modelo base es multilingue, pero el cálculo del log-mel, la atención del decoder y el decodificado se ejecutan en el host y no se ha validado el comportamiento fuera del ingles.
- No genera marcas de tiempo: los consumidores que necesiten alineación temporal deben usar el modelo base o una capa adicional.
- Riesgo de alucinación típico de Whisper, especialmente en silencios, ruido y audio fuera de dominio; el WER de 2,84 % se obtuvo en LibriSpeech test-clean, un conjunto muy limpio, por lo que en audio real el error será mayor.
- La cuantización INT8 y la partición en 237 grafos DXNN no están soportadas por los ecosistemas estándar (transformers, llama.cpp, vLLM); cualquier cambio de versión de firmware o del modelo base invalida los grafos.
- Dependencia fuerte de hardware y software específicos: NPU DX-M1, driver dxm1-open y `dxm1-open` 3.2.2. No se ha probado en otras NPU ni en GPU.
- Licencia Apache 2.0 heredada de openai/whisper-large-v3, con aviso de marcas: el proyecto es independiente y no está afiliado ni respaldado por DEEPX Co., Ltd.; los derechos sobre las marcas DEEPX y DX-M1 son de su titular.
- Repositorio sin descargas ni likes en el momento de la consulta; la documentación de benchmarks remite a `BENCHMARKS.md`, no incluido en la model card.
- La aplicación de ejemplo está pensada para clips de hasta 30 s; no hay en la información proporcionada un pipeline de streaming ni de ventana deslizante.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/whisper-large-v3-DEEPX
- Modelo base: https://huggingface.co/openai/whisper-large-v3
- Commit del modelo base: https://huggingface.co/openai/whisper-large-v3/tree/06f233fe06e710322aca913c1bc4249a0d71fce1
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver dxm1-open: https://github.com/XylolabsInc/dx-open-driver
- Referencia a benchmarks: BENCHMARKS.md (en el repositorio de Hugging Face)
- Referencia a licencia: LICENSE y NOTICE (en el repositorio de Hugging Face)
- Repositorio Tensix BFP GPTQ (usado para los activos): https://github.com/XylolabsInc/tensix-bfp-gptq
