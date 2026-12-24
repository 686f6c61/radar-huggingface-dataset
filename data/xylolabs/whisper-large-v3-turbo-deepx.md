# Xylolabs/whisper-large-v3-turbo-DEEPX

## Resumen

whisper-large-v3-turbo-DEEPX es una version cuantizada a INT8 de openai/whisper-large-v3-turbo, publicada por Xylolabs (repositorio comunitario, sin afiliacion con DEEPX Co., Ltd.) en formato de grafos DXNN listos para compilar y ejecutar sobre la NPU DEEPX DX-M1. El paquete no es un checkpoint generico de Hugging Face Transformers, sino un artefacto de despliegue para el runtime dx-open-runtime: la NPU ejecuta el encoder, las proyecciones del decoder y la head de vocabulario, mientras que el host (CPU) ejecuta el log-mel, las LayerNorm, la atencion del decoder y la decodificacion greedy.

El modelo hereda la arquitectura encoder-decoder de Whisper large-v3-turbo y su licencia MIT, y se distribuye como 94 grafos INT8 que ocupan aproximadamente 1113,7 MB de memoria en dispositivo (repo de 1,3 GB). Su interes radica en que habilita reconocimiento automatico del habla en tiempo casi real sobre hardware de borde sin GPU: con un DX-M1 en M.2 (PCIe 3.0 x4) se mide un RTF de 0,2641 sobre un clip de 11,065 s (2,922 s de inferencia, 2,640 s de encoder), con una WER del 3,16% en 100 clips de LibriSpeech test-clean.

Limitacion importante de la version publicada: solo esta declarado el idioma ingles y el ejemplo de uso genera transcripciones sin marcas de tiempo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder tipo Whisper (large-v3-turbo); encoder, proyecciones del decoder y vocab head en la NPU, atencion del decoder y LayerNorm en el host |
| Parametros totales | no disponible en la ficha (modelo base: openai/whisper-large-v3-turbo, commit 41f01f3fe87f) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible; el ejemplo de uso acepta audio de hasta 30 s, 16 kHz mono |
| Tipos de cuantizacion | INT8 (94 grafos DXNN) |
| Idiomas soportados | en (solo ingles declarado) |
| Licencia | MIT (heredada de openai/whisper-large-v3-turbo; ver NOTICE) |
| Formato de pesos | Grafos DXNN / dxrt (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

Se trata de una conversión de despliegue, no de un modelo entrenado desde cero. El autor parte del checkpoint openai/whisper-large-v3-turbo (commit 41f01f3fe87f) y lo cuantiza a INT8 en 94 grafos DXNN para el acelerador DEEPX DX-M1. La partición computacional es explícita: la NPU asume el encoder completo, las proyecciones del decoder y la head de vocabulario; el host asume el preprocesado log-mel, las LayerNorm, la atención del decoder y la decodificación greedy. El pipelines de ejemplo compila `src/whisper_dx.cpp` (C++20, OpenMP) enlazando `dx_open_rt`, y el modo `WHISPER_MODE=fast` fija unos 24 MiB de DMA (`ulimit -l`).

No hay información sobre el proceso de cuantización (calibración, precisión por capa, esquema de clipping) más allá de la etiqueta `int8` y del hecho de que la decodificación de tokens se compara favorablemente con PyTorch FP32 en el clip de referencia. No se documenta entrenamiento adicional, RLHF ni fine-tuning sobre el checkpoint base; la calidad heredada corresponde a la del modelo original de OpenAI.

## Capacidades

- Reconocimiento automatico del habla (ASR) en ingles para audio de 16 kHz mono de hasta 30 s por ventana.
- Inferencia sobre NPU de borde (DEEPX DX-M1) con runtime propietario dx-open-runtime / dxm1-open.
- Salida de ids de token en `out/ids.txt` y metricas de temporización en `out/timing.json`, destinadas a post-procesado con el tokenizer de openai/whisper-large-v3-turbo.
- Modo `fast` con fijación de buffer DMA; opción de ejecución con múltiples hilos OpenMP en el host.
- No soporta tool calling, agentes, vision, audio de salida ni razonamiento multi-paso: es un modelo puramente ASR.
- Timestamps y multilingue: el ejemplo documenta explicitamente inglés sin timestamps, aunque el modelo base sí los contempla; no se garantiza su disponibilidad en esta conversión.

## Casos de uso

- Transcripción de voz en dispositivos de borde sin GPU: el paquete ejecuta el encoder en la NPU DX-M1 con 1113,7 MB de memoria de dispositivo, lo que permite integrar ASR en equipos industriales, kioscos o cámaras IP con presupuesto térmico y eléctrico limitado.
- Subtitulado o dictado en tiempo casi real: con un RTF de 0,2641 sobre audio de 11 s en un M.2 PCIe 3.0 x4, el sistema procesa audio a unas 3,8 veces la velocidad real, suficiente para transcripción en streaming con ventanas de 30 s.
- Procesado por lotes de grabaciones en servidores sin GPU: el modo `pack` y la ejecución multihilo con OpenMP permiten transcribir corpus de audio largos, troceados en fragmentos de 30 s, en hardware x86 convencional con una NPU de bajo coste.
- Integración en pipelines de voz para centros de contacto: la salida de ids de token se decodifica con el tokenizer oficial (`WhisperTokenizer.from_pretrained('openai/whisper-large-v3-turbo')`), de modo que el texto se inyecta directamente en sistemas de analítica de llamadas.
- Evaluación y benchmarking de aceleradores: los grafos DXNN y el harness C++ (`whisper_dx run pack ...`) sirven como banco de pruebas reproducible de latencia, RTF y WER frente a PyTorch FP32 (3,16% frente a 3,52% de WER en 100 clips test-clean).
- Despliegue en entornos con restricciones de licencia permisiva: la licencia MIT permite redistribuir el artefacto dentro de productos comerciales, siempre que se respete el NOTICE y la marca DEEPX no se use de forma que sugiera patrocinio.
- Investigación en cuantización INT8 para ASR: al ser una conversión abierta de un checkpoint conocido, es un punto de partida para medir el impacto de la cuantización en WER y en tokens emitidos.

## Benchmarks y rendimiento

Condiciones declaradas: DX-M1 M.2 (PCIe 3.0 x4, firmware 2.7.6), CPU Ryzen 5 9600X, `dxm1-open 3.2.2`, mediana de 10 ejecuciones sobre el clip de 11,065 s de LibriSpeech test-clean `6930-75918-0004`, y WER de corpus sobre otros 100 clips de test-clean (2.186 palabras).

| Metrica | Valor |
|---|---:|
| Tiempo del clip de 11,065 s | 2,922 s (RTF 0,2641) |
| Tiempo de encoder | 2,640 s |
| Memoria de dispositivo | 1113,7 MB (94 grafos) |
| Tokens del clip de benchmark | iguales que PyTorch FP32 |
| WER, 100 clips test-clean | 3,16% (PyTorch FP32: 3,52%) |

No se han publicado en la información disponible otros benchmarks (MMLU, HumanEval, GSM8K y similares no aplican a un modelo ASR; no se reportan otros conjuntos de ASR fuera de LibriSpeech test-clean).

## Requisitos de hardware

- Acelerador obligatorio: DEEPX DX-M1 (el benchmark usa una tarjeta M.2 PCIe 3.0 x4 con firmware 2.7.6). No hay ruta de ejecución documentada sobre GPU.
- Memoria de dispositivo: 1113,7 MB para los 94 grafos DXNN; el paquete completo en disco ocupa 1,3 GB.
- Memoria del host: no cuantificada; el modo `fast` reserva aproximadamente 24 MiB de DMA y requiere ajustar `ulimit -l`.
- CPU: se recomienda x86-64 moderno con AES/AVX; el benchmark emplea un Ryzen 5 9600X con 6 hilos (`OMP_NUM_THREADS=6`). El host ejecuta el preprocesado, LayerNorm, atencion del decoder y decodificacion greedy.
- Software: Linux, `dxm1-open` (driver) y `dx-open-runtime`; compilacion con `g++ -O3 -std=c++20 -march=native -fopenmp`.
- Entrada: audio WAV convertido con ffmpeg a 16 kHz mono float32 (`-ac 1 -ar 16000 -f f32le`).
- Funciona en GPU de consumo: no disponible (no hay soporte CUDA ni Vulkan en esta conversion).
- Opciones de despliegue: runtime C++ propietario dx-open-runtime (`dxrt`); no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 2,922 s para 11,065 s de audio (RTF 0,2641), con 2,640 s concentrados en el encoder. El throughput en lotes no esta cuantificado en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | Rendimiento ASR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-large-v3-turbo-DEEPX | no disponible en la ficha (base: large-v3-turbo) | 30 s por ventana, 16 kHz mono | WER 3,16% en 100 clips LibriSpeech test-clean (RTF 0,2641 en DX-M1) | MIT | Hugging Face, formato DXNN, ejecucion solo en NPU DX-M1 |
| openai/whisper-large-v3-turbo | no especificado en la informacion disponible | 30 s por ventana | WER 3,52% en los mismos 100 clips (referencia PyTorch FP32 del autor) | MIT | Hugging Face, safetensors, ejecucion en GPU/CPU |
| whisper-large-v3 | no especificado en la informacion disponible | 30 s por ventana | no disponible en la informacion | MIT | Hugging Face |
| Otros modelos ASR INT8 para NPU de borde | — | — | no disponible | — | — |

Nota: la compara con Whisper large-v3 y variantes de terceros no puede cuantificarse con los datos suministrados; solo se dispone del par comparativo directo frente a PyTorch FP32 del propio conversion.

## Limitaciones y advertencias

- Solo se declara soporte de inglés (`language: en`); el uso en otros idiomas no esta verificado en esta conversión, aunque el modelo base sea multilingüe.
- El ejemplo documentado genera transcripciones sin marcas de tiempo; no hay evidencia en la información disponible de que la salida con timestamps funcione correctamente.
- La cuantización INT8 introduce una desviación frente a FP32 que, en este benchmark, mejora marginalmente la WER (3,16% frente a 3,52%), pero el conjunto evaluado es reducido (100 clips, 2.186 palabras) y no representativo de dominio abierto, acentos fuertes, ruido o audio de baja calidad.
- Riesgo de alucinación típico de Whisper en silencio, música o audio ininteligible; no hay mecanismo de detección de no-habla documentado en esta conversión.
- Dependencia total de hardware y software propietarios: DX-M1, `dxm1-open` y `dx-open-runtime`; el paquete no es portable a GPU, CPU estándar, vLLM, llama.cpp ni Ollama.
- Requisito de entorno Linux, compilador C++20 y compilación manual; no existe integración con `transformers` como modelo cargable (el tokenizer sí se usa desde `openai/whisper-large-v3-turbo`).
- Restricción de memoria fijada: el buffer DMA debe quedar bloqueado en el host (`ulimit -l`), lo que puede requerir privilegios o ajustes de sistema en contenedores.
- Licencia MIT: permite uso comercial, pero debe conservarse el NOTICE; no se permite sugerir afiliación, patrocinio o respaldo de DEEPX Co., Ltd., cuyas marcas aparecen en el proyecto.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: soporte comunitario limitado y escasa validación independiente.
- No se documenta la calibración de la cuantización ni la precisión numérica por capa, lo que dificulta auditar el comportamiento en dominios distintos de LibriSpeech.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/whisper-large-v3-turbo-DEEPX
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo/tree/41f01f3fe87f28c78e2fbf8b568835947dd65ed9
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver dxm1-open: https://github.com/XylolabsInc/dx-open-driver
- Documento de benchmarks: BENCHMARKS.md (referenciado en la model card del repositorio)
- Licencia: LICENSE y NOTICE (incluidos en el repositorio)
- Recursos de marca del proyecto: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/ (enlazados en la model card)
