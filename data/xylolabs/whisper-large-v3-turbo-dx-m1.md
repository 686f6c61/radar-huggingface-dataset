# Xylolabs/whisper-large-v3-turbo-DX-M1

## Resumen

Whisper-large-v3-turbo-DX-M1 es una exportación cuantizada a INT8 del modelo de reconocimiento automático de voz openai/whisper-large-v3-turbo, publicada por Xylolabs para ejecutarse sobre la NPU DEEPX DX-M1 mediante el runtime dx-open-runtime. El paquete incluye 94 grafos DXNN que cubren el encoder, las proyecciones del decoder y la cabeza de vocabulario, mientras que el host ejecuta el log-mel, las LayerNorm, la atención del decoder y la decodificación greedy. El objetivo es ejecutar Whisper large-v3-turbo en hardware de borde con aceleración NPU de bajo consumo en lugar de GPU.

El modelo hereda la arquitectura encoder-decoder transformer de Whisper large-v3-turbo (aproximadamente 809 millones de parámetros en la versión original) y la licencia MIT del modelo base. La cuantización INT8 reduce el peso del repositorio a 1,3 GB y el uso de memoria del dispositivo a 1113,7 MB. La relevancia actual reside en que demuestra que un modelo ASR de calidad casi estatal puede desplegarse en NPU de borde con una pérdida mínima de precisión: el WER medido sobre 100 clips de LibriSpeech test-clean es del 3,16 %, frente al 3,52 % del modelo PyTorch en FP32.

La ficha describe el paquete tal como se publica: un artefacto de inferencia específico para DX-M1 con soporte únicamente para inglés y sin marcas de tiempo, orientado a integradores que necesitan ASR local en dispositivos con NPU DEEPX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (Whisper large-v3-turbo), exportado a grafos DXNN INT8 |
| Parametros totales | No disponible en la información proporcionada (modelo base: whisper-large-v3-turbo, ~809 M en su versión original) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; la inferencia documentada admite audio de hasta 30 s a 16 kHz mono |
| Tipos de cuantizacion | INT8 (grafos DXNN) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | Grafos DXNN (94 grafos) empaquetados en el repositorio; runtime dxrt / dx-open-runtime |
| Tamano del repositorio | 1,3 GB |
| Memoria de dispositivo | 1113,7 MB (94 grafos) |
| Libreria | dxrt |
| Modelo base | openai/whisper-large-v3-turbo (commit 41f01f3fe87f) |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

El paquete no entrena un modelo nuevo: cuantiza y particiona el checkpoint openai/whisper-large-v3-turbo (commit 41f01f3fe87f) en 94 grafos DXNN en INT8 para la NPU DEEPX DX-M1. La partición es híbrida: la NPU ejecuta el encoder, las proyecciones del decoder y la cabeza de vocabulario, mientras que el host (CPU) ejecuta el preprocesado log-mel, las LayerNorm, la atención del decoder y la decodificación greedy. Esta división implica que el rendimiento depende tanto de la NPU como del host, y que la atención del decoder no se acelera en la NPU.

No se documentan en la información disponible detalles sobre datos de entrenamiento, número de tokens, ni procesos de RLHF o DPO, ya que el modelo es una exportación cuantizada del modelo base de OpenAI. Tampoco se describe el método de cuantización (calibración, rangos por tensor, etc.) más allá de la etiqueta INT8 DXNN. El repositorio incluye un documento BENCHMARKS.md con la metodología de comparación, pero su contenido no está disponible en la información proporcionada.

## Capacidades

- Reconocimiento automático de voz (ASR) en inglés sobre audio de hasta 30 s a 16 kHz mono.
- Transcripción de audio sin marcas de tiempo (la model card indica explícitamente "English without timestamps").
- Inferencia en NPU de borde DEEPX DX-M1 con el runtime dx-open-runtime.
- Ejecución en modo fast con fijación de DMA (~24 MiB, requiere configurar `ulimit -l`).
- Salida de tokens en `out/ids.txt` y métricas de tiempo en `out/timing.json`, decodificables con el tokenizer de openai/whisper-large-v3-turbo.
- No se documentan capacidades de traducción, detección de idioma, tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Transcripción local en dispositivos de borde: integración en equipos con NPU DEEPX DX-M1 para transcribir voz sin enviar audio a la nube, con un RTF de 0,2641 (2,922 s para un clip de 11,065 s) y 1113,7 MB de memoria de dispositivo.
- Subtitulado y actas de reuniones en inglés: procesado por lotes de clips de hasta 30 s en un host con Ryzen 5 9600X y NPU M.2 PCIe 3.0 x4, generando texto sin timestamps para actas o notas.
- Asistentes de voz embebidos: uso como componente ASR en pipelines de comandos de voz en inglés donde la latencia y el consumo importan y no se dispone de GPU.
- Cumplimiento y privacidad de datos: transcripción on-premise de grabaciones en inglés para sectores regulados, evitando servicios externos.
- Evaluación de hardware de borde: banco de pruebas para medir el rendimiento de la NPU DX-M1 en cargas ASR reales, comparando con la referencia PyTorch FP32 (WER 3,16 % frente a 3,52 %).
- Integración en aplicaciones C++: el repositorio proporciona `src/whisper_dx.cpp` (C++20, Linux con dxm1-open) compilable con g++ y OpenMP, adecuado para sistemas embebidos o aplicaciones nativas.

## Benchmarks y rendimiento

Datos publicados en la model card. Entorno: DX-M1 M.2 (PCIe 3.0 x4, firmware 2.7.6), Ryzen 5 9600X, `dxm1-open 3.2.2`. Mediana de 10 ejecuciones sobre el clip de LibriSpeech test-clean `6930-75918-0004` de 11,065 s, y WER de corpus sobre otros 100 clips de test-clean (2.186 palabras).

| Metrica | Valor |
|---|---:|
| Tiempo del clip de 11,065 s | 2,922 s (RTF 0,2641) |
| Tiempo del encoder | 2,640 s |
| Memoria de dispositivo | 1113,7 MB (94 grafos) |
| Tokens del clip de benchmark | Igual que PyTorch FP32 |
| WER, 100 clips test-clean | 3,16 % (PyTorch FP32: 3,52 %) |

No se han publicado en la información disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros), ya que el modelo es un ASR y no un modelo de lenguaje general.

## Requisitos de hardware

- NPU DEEPX DX-M1 (formato M.2, PCIe 3.0 x4 en el benchmark), con firmware 2.7.6 y driver dxm1-open.
- Memoria de dispositivo: 1113,7 MB para los 94 grafos DXNN.
- Host: Linux con compilador C++20, OpenMP y ffmpeg para convertir audio a f32le mono 16 kHz; en el benchmark se usó un Ryzen 5 9600X con `OMP_NUM_THREADS=6`.
- No cabe en GPU de consumo: el artefacto está empaquetado como grafos DXNN para NPU DEEPX, no como pesos safetensors o GGUF para GPU/CPU.
- Opciones de despliegue: runtime dx-open-runtime con el binario `whisper_dx` compilado desde `src/whisper_dx.cpp` y `src/rt/dx_open_rt.cpp`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF 0,2641 (2,922 s para 11,065 s de audio) en la configuración de benchmark; el encoder consume 2,640 s de ese total.
- Modo fast: fija ~24 MiB de DMA y requiere configurar `ulimit -l`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| whisper-large-v3-turbo-DX-M1 | No disponible (~809 M en base) | Hasta 30 s | Inglés | MIT | Grafos DXNN INT8 para NPU DX-M1 |
| openai/whisper-large-v3-turbo | ~809 M | Hasta 30 s | Multilingüe | MIT | Safetensors / PyTorch |
| openai/whisper-large-v3 | ~1550 M | Hasta 30 s | Multilingüe | MIT | Safetensors / PyTorch |

La comparativa se limita al modelo base y a la versión large-v3 de la misma familia, ya que no se dispone de datos de otros modelos ASR en la información proporcionada. Frente al modelo base en PyTorch FP32, el paquete DX-M1 reporta un WER ligeramente inferior en la muestra de 100 clips (3,16 % frente a 3,52 %), a costa de restringirse a inglés, eliminar timestamps y depender de hardware DEEPX.

## Limitaciones y advertencias

- Solo admite inglés; no se documenta soporte multilingüe ni detección de idioma.
- No genera marcas de tiempo, lo que limita usos que requieran alineación temporal.
- Requiere hardware específico DEEPX DX-M1 y el runtime dx-open-runtime; no es portable a GPU o CPU genéricas sin reexportar el modelo.
- La atención del decoder, las LayerNorm y el log-mel se ejecutan en el host, por lo que el rendimiento depende de la CPU y no solo de la NPU.
- El modo fast necesita configurar `ulimit -l` para fijar ~24 MiB de DMA; sin ello puede fallar o degradarse.
- Riesgo de alucinación inherente a Whisper en audio con ruido, silencios o dominios alejados del entrenamiento; no se documentan evaluaciones fuera de LibriSpeech test-clean.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas de DEEPX.
- La licencia MIT se hereda de openai/whisper-large-v3-turbo; conviene revisar NOTICE y LICENSE del repositorio antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/whisper-large-v3-turbo-DX-M1
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo/tree/41f01f3fe87f28c78e2fbf8b568835947dd65ed9
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver dxm1-open: https://github.com/XylolabsInc/dx-open-driver
- Repositorio de assets y método: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del repositorio: BENCHMARKS.md (referenciado en la model card, no enlazado directamente en la información disponible)
- Licencia y avisos: LICENSE y NOTICE en el repositorio de Hugging Face
