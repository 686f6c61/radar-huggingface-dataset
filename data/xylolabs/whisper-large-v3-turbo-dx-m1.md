# Xylolabs/whisper-large-v3-turbo-DX-M1

## Resumen

whisper-large-v3-turbo-DX-M1 es una version cuantizada a INT8 de openai/whisper-large-v3-turbo empaquetada como grafos DXNN para la NPU DEEPX DX-M1. Lo publica Xylolabs (cuenta comunitaria independiente, no afiliada a DEEPX Co., Ltd.) y su proposito es ejecutar reconocimiento automatico del habla en hardware de borde con aceleracion NPU en lugar de GPU.

El paquete contiene 94 grafos DXNN que cubren el encoder, las proyecciones del decoder y la cabeza de vocabulario (vocab head); el host ejecuta el log-mel, las LayerNorm, la atencion del decoder y la decodificacion greedy. La ejecucion se realiza mediante dx-open-runtime sobre el driver dxm1-open, con un ejemplo en C++20 (`src/whisper_dx.cpp`) para audio mono de 16 kHz de hasta 30 segundos.

Es relevante porque demuestra una via practica de desplegar Whisper large-v3-turbo (un modelo de ~809 M de parametros en su version original) en una NPU de consumo de bajo perfil energetico con un WER de 3,16 % en 100 clips de LibriSpeech test-clean, ligeramente mejor que la referencia PyTorch FP32 (3,52 %). El modelo esta orientado exclusivamente a ingles y sin marcas de tiempo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper large-v3-turbo (transformer encoder-decoder) cuantizado a INT8 en grafos DXNN |
| Parametros totales | no disponible (el modelo base openai/whisper-large-v3-turbo tiene ~809 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (limite practico del ejemplo: audio de hasta 30 s, ventana estandar de Whisper) |
| Tipos de cuantizacion | INT8 (grafos DXNN para NPU) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT (heredada de openai/whisper-large-v3-turbo) |
| Formato de pesos | grafos DXNN (94 grafos) para DEEPX DX-M1; tamano del repo 1,3 GB |

## Arquitectura y entrenamiento

El modelo es una cuantizacion INT8 del checkpoint openai/whisper-large-v3-turbo (commit `41f01f3fe87f`), un transformer encoder-decoder de Whisper disenado para transcripcion rapida. Xylolabs no ha reentrenado el modelo: la model card no documenta datos de entrenamiento propios, ni RLHF/DPO, ni modificaciones de arquitectura; se limita a describir el particionado de ejecucion entre NPU y host.

La innovacion tecnica esta en el reparto de computo: la NPU DX-M1 ejecuta el encoder, las proyecciones del decoder y la vocab head como 94 grafos DXNN, mientras que la CPU host ejecuta el preprocesado log-mel, las LayerNorm, la atencion del decoder y la decodificacion greedy. El ejemplo `src/whisper_dx.cpp` (C++20, Linux, OpenMP) admite un modo `WHISPER_MODE=fast` que fija aproximadamente 24 MiB de DMA (`ulimit -l`), y el runtime es dx-open-runtime sobre el driver dxm1-open.

## Capacidades

- Reconocimiento automatico del habla (ASR) en ingles, mediante el pipeline `automatic-speech-recognition`.
- Transcripcion de audio mono de 16 kHz de hasta 30 segundos por pasada en el flujo de ejemplo.
- Salida de ids de token (`out/ids.txt`) y metricas de tiempo (`out/timing.json`), decodificables con el tokenizer de `openai/whisper-large-v3-turbo`.
- Ejecucion en NPU DEEPX DX-M1 con cuantizacion INT8.
- No incluye marcas de tiempo en el flujo documentado ("English without timestamps").
- No se documentan capacidades de traduccion, deteccion de idioma, tool calling, agentes ni multimodalidad mas alla del audio.

## Casos de uso

- Transcripcion en dispositivos de borde: el modelo se ejecuta sobre una NPU DX-M1 con 1113,7 MB de memoria de dispositivo, lo que permite integrar ASR en equipos sin GPU dedicada (kioscos, grabadoras, paneles industriales).
- Subtitulado y actas de reuniones en ingles: con un RTF de 0,2641 en un clip de 11,065 s, un audio de 10 minutos se procesa en algo menos de 3 minutos en el hardware de referencia, adecuado para procesado por lotes.
- Automatizacion de soporte telefonico en ingles: la salida de token ids puede alimentar un pipeline posterior de comprension o busqueda, siempre que se respete el limite de 30 s por pasada.
- Evaluacion de hardware de borde: el paquete sirve como banco de pruebas reproducible para medir latencia y WER de DX-M1 frente a CPU/GPU (incluye `BENCHMARKS.md` con metodologia).
- Investigacion en cuantizacion INT8: permite estudiar el impacto de la cuantizacion en ASR comparando 3,16 % de WER (INT8/DXNN) frente a 3,52 % (PyTorch FP32) en 100 clips de test-clean.
- Integracion en suites C++ embebidas: el ejemplo `whisper_dx.cpp` y dx-open-runtime ofrecen una ruta sin dependencias de Python en tiempo de ejecucion (solo se usa Python para decodificar tokens offline).
- Pipelines de transcripcion offline en Linux: el flujo usa ffmpeg para remuestrear a 16 kHz mono f32le, facil de encadenar en scripts de servidor.

## Benchmarks y rendimiento

Datos publicados en la model card: DX-M1 M.2 (PCIe 3.0 x4, firmware 2.7.6), Ryzen 5 9600X, `dxm1-open 3.2.2`; mediana de 10 ejecuciones sobre el clip de 11,065 s `6930-75918-0004` de LibriSpeech test-clean y WER sobre 100 clips adicionales (2.186 palabras).

| Metrica | Valor |
|---|---|
| Tiempo del clip de 11,065 s | 2,922 s (RTF 0,2641) |
| Tiempo del encoder | 2,640 s |
| Memoria de dispositivo | 1113,7 MB (94 grafos) |
| Tokens del clip de benchmark | identicos a PyTorch FP32 |
| WER, 100 clips test-clean | 3,16 % (PyTorch FP32: 3,52 %) |

No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de texto, por no tratarse de un modelo de lenguaje generativo.

## Requisitos de hardware

- NPU: DEEPX DX-M1 (probado en formato M.2 PCIe 3.0 x4 con firmware 2.7.6); no se indica soporte para otras NPU.
- Memoria de dispositivo: 1113,7 MB para los 94 grafos DXNN.
- Memoria DMA fijada: ~24 MiB en modo `WHISPER_MODE=fast` (requiere `ulimit -l`).
- CPU host: la model card usa un Ryzen 5 9600X y `OMP_NUM_THREADS=6` en el ejemplo; no se especifica minimo.
- GPU: no aplica; el despliegue no usa CUDA. La comparacion con PyTorch FP32 se ofrece solo como referencia de calidad.
- Sistema operativo y driver: Linux con dxm1-open 3.2.2.
- Despliegue: dx-open-runtime + ejemplo C++20 (`src/whisper_dx.cpp`); no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia/throughput: RTF 0,2641 en el clip de 11,065 s; encoder 2,640 s; mediana de 10 ejecuciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/audio | Rendimiento ASR | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-large-v3-turbo-DX-M1 (este) | no disponible (~809 M en base) | hasta 30 s por pasada (flujo de ejemplo) | WER 3,16 % en 100 clips test-clean (hardware DX-M1) | MIT | Hugging Face, repo de 1,3 GB |
| openai/whisper-large-v3-turbo (FP32) | ~809 M | ventana estandar Whisper de 30 s | WER 3,52 % en los mismos 100 clips (referencia de la card) | MIT | Hugging Face |
| openai/whisper-large-v3 | ~1550 M | ventana estandar Whisper de 30 s | no disponible en esta informacion | MIT | Hugging Face |

## Limitaciones y advertencias

- Solo ingles: la model card declara `language: en` y el flujo no genera marcas de tiempo; no se documenta soporte multilingue ni traduccion.
- Dependencia de hardware: requiere NPU DEEPX DX-M1 y el driver dxm1-open; no hay ruta documentada para GPU, CPU pura u otras NPU.
- El reparto NPU/host deja en CPU el log-mel, las LayerNorm, la atencion del decoder y la decodificacion greedy, por lo que el rendimiento final depende tambien del host (6 hilos OpenMP en el ejemplo).
- Cuantizacion INT8: aunque la card reporta un WER ligeramente mejor que FP32 en 100 clips (3,16 % frente a 3,52 %), la muestra es pequena (2.186 palabras) y no se han publicado evaluaciones en dominios ruidosos, acentos o audio fuera de LibriSpeech.
- Repo de 1,3 GB: el despliegue exige descargar los 94 grafos; no hay versiones reducidas documentadas.
- Licencia MIT heredada del modelo base; se recomienda revisar `NOTICE` y `LICENSE` del repo para atribuciones.
- Proyecto comunitario independiente: no afiliado, respaldado ni patrocinado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas de DEEPX Co., Ltd.
- Sin descargas ni likes registrados en Hugging Face en la fecha de consulta (0/0), lo que implica poca validacion externa del artefacto.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/whisper-large-v3-turbo-DX-M1
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo/tree/41f01f3fe87f28c78e2fbf8b568835947dd65ed9
- Guia de ejecucion del model zoo: https://modelzoo.xylolabs.com/m/whisper-large-v3-turbo-deepx/
- Repositorio dx-open-suite: https://github.com/XylolabsInc/dx-open-suite
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver dxm1-open: https://github.com/XylolabsInc/dx-open-driver
- Referencias internas del repo: `BENCHMARKS.md`, `LICENSE`, `NOTICE`, `src/whisper_dx.cpp`
- Activos de marca: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
