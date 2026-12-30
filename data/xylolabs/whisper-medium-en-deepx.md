# Xylolabs/whisper-medium.en-DEEPX

## Resumen

`Xylolabs/whisper-medium.en-DEEPX` es una conversión a INT8 del modelo `openai/whisper-medium.en` de OpenAI, empaquetada en grafos DXNN para la NPU DEEPX DX-M1 y ejecutable mediante el runtime `dxrt` (dx-open-runtime). El objetivo es desplegar reconocimiento automático del habla en inglés sobre aceleradores de borde, reduciendo el coste computacional y la memoria frente a la ejecución en FP32 en GPU o CPU.

La partición de trabajo es híbrida: la NPU ejecuta el encoder, las proyecciones del decoder y la cabeza del vocabulario (206 grafos, 1157,8 MB de memoria de dispositivo), mientras que el host se encarga del log-mel, las LayerNorm, la atención del decoder y la decodificación greedy. El resultado es un RTF de 0,2351 en un clip de LibriSpeech de 11,065 s y un WER del 3,83 % en 500 clips de test-clean, ligeramente mejor que el 3,96 % del modelo PyTorch FP32 de referencia.

Es relevante porque demuestra que un modelo ASR de tamaño medio (769 M de parámetros en su versión original) puede ejecutarse en tiempo real en una NPU M.2 de bajo consumo con precisión INT8 y sin degradación medible de WER, algo poco habitual en el ecosistema de inferencia en borde. El repo ocupa 1,2 GB y se publica bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), cuantizado a INT8 en grafos DXNN |
| Parametros totales | 769 M (heredados de openai/whisper-medium.en; el dato no se explicita en la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de 30 s propia de Whisper, dato no explicito en la card) |
| Tipos de cuantizacion | INT8 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos DXNN para dxrt (206 grafos); no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es una cuantización INT8 de `openai/whisper-medium.en` (commit `2e98eb6279ed`), un transformer encoder-decoder con 769 M de parámetros orientado a transcripción de audio en inglés. La conversión genera 206 grafos DXNN compilados para la NPU DX-M1, que ejecuta el encoder completo, las proyecciones del decoder y la cabeza de vocabulario. El host asume el preprocesado log-mel, las LayerNorm, la atención del decoder y la decodificación greedy, lo que explica que la latencia total dependa tanto de la NPU como de la CPU anfitriona.

No se documenta en la información disponible ningún reentrenamiento, fine-tuning ni proceso de calibración específico más allá de la cuantización a INT8. Los pesos y la licencia Apache 2.0 se heredan del modelo original de OpenAI. La card indica que los tokens generados en el clip de benchmark coinciden con los de PyTorch FP32, y que el WER sobre 500 clips es de 3,83 % frente al 3,96 % de la referencia FP32, lo que sugiere que la cuantización no introduce degradación apreciable en esa evaluación.

## Capacidades

- Reconocimiento automático del habla en inglés (pipeline `automatic-speech-recognition`), sin timestamps.
- Procesamiento de audio de hasta 30 s en formato 16 kHz mono (la guía de inicio rápido usa f32le generado con ffmpeg).
- Ejecución en NPU de borde DEEPX DX-M1 mediante el runtime `dxrt` y el driver `dxm1-open`.
- Modo `WHISPER_MODE=fast` con fijación de aproximadamente 24 MiB de DMA (`ulimit -l`) para reducir overhead.
- Generación de salida en `ids.txt` (IDs de token) y `timing.json` (métricas de latencia), más decodificación posterior con `WhisperTokenizer` de `openai/whisper-medium.en`.
- Integración con agentes de código mediante prompt de inicio rápido documentado en la card.
- No se documentan capacidades de tool calling, agentes multi-paso, visión, audio bidireccional ni modo de razonamiento.

## Casos de uso

- Transcripción en tiempo real en dispositivos de borde: con un RTF de 0,2351, el modelo procesa audio aproximadamente 4,25 veces más rápido que en tiempo real sobre una NPU DX-M1 M.2, lo que permite subtitulado o dictado en equipos embebidos sin GPU dedicada.
- Asistentes de voz locales para inglés: al ejecutarse en NPU de bajo consumo, se integra en dispositivos con restricciones térmicas y de energía donde no cabe un modelo ASR en GPU.
- Procesado por lotes de grabaciones en kioscos o terminales industriales: la partición NPU+host permite encadenar clips de 30 s con la latencia medida y sin depender de servicios en la nube.
- Pipelines de transcripción de reuniones o llamadas en inglés con requisitos de privacidad: al ser un despliegue local con licencia Apache 2.0, evita enviar audio a terceros.
- Evaluación comparativa de precisión INT8 frente a FP32: el modelo sirve como referencia reproducible (WER 3,83 % vs 3,96 %) para validar conversiones DXNN en proyectos propios.
- Integración en flujos de CI/CD de audio: los scripts de construcción (`g++` sobre `src/whisper_dx.cpp`) y la salida `timing.json` permiten automatizar pruebas de regresión de latencia y WER.
- Prototipado con agentes de código: el prompt de inicio rápido documentado facilita que un agente reproduzca la ejecución completa (descarga, compilación, inferencia y decodificación) sin intervención manual.

## Benchmarks y rendimiento

Evaluación sobre DX-M1 M.2 (PCIe 3.0 x4, firmware 2.7.6), Ryzen 5 9600X y `dxm1-open 3.2.2`, con media de 2 medianas de 10 ejecuciones cada una, en condiciones de temperatura de dispositivo igual o inferior a 70 °C.

| Metrica | Valor |
|---|---:|
| Tiempo en clip de 11,065 s (LibriSpeech test-clean `6930-75918-0004`) | 2,601 s (RTF 0,2351) |
| Tiempo del encoder | 1,510 s |
| Memoria de dispositivo | 1157,8 MB (206 grafos) |
| Tokens del clip de benchmark | Igual que PyTorch FP32 |
| WER en 500 clips (10.027 palabras) | 3,83 % (PyTorch FP32: 3,96 %) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, al tratarse de un modelo exclusivamente ASR.

## Requisitos de hardware

- NPU DEEPX DX-M1 en formato M.2 (PCIe 3.0 x4) con firmware 2.7.6 o compatible; memoria de dispositivo estimada en 1157,8 MB para los 206 grafos.
- Driver `dxm1-open` (versión de referencia 3.2.2) sobre Linux; compilación con `g++` con C++20, `-O3`, `-march=native` y `-fopenmp`.
- CPU anfitriona: el host ejecuta log-mel, LayerNorm, atención del decoder y decodificación greedy; en el benchmark se usó un Ryzen 5 9600X con `OMP_NUM_THREADS=6`.
- Memoria DMA: aproximadamente 24 MiB fijados en modo `WHISPER_MODE=fast` (requiere ajustar `ulimit -l`).
- No cabe en GPU de consumo porque el formato de pesos es DXNN, no safetensors ni GGUF; no se documentan despliegues en vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 2,601 s para 11,065 s de audio (RTF 0,2351); no se documenta throughput agregado para lotes.
- Tamaño del repositorio: 1,2 GB (incluye grafos DXNN y código de runtime/ejemplo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Rendimiento ASR | Licencia | Formato |
|---|---|---|---|---|---|
| Xylolabs/whisper-medium.en-DEEPX | 769 M (INT8, grafos DXNN) | Clip de 30 s (Whisper) | WER 3,83 % en 500 clips test-clean; RTF 0,2351 en DX-M1 | Apache 2.0 | DXNN (dxrt) |
| openai/whisper-medium.en | 769 M (FP32/FP16) | Clip de 30 s | WER 3,96 % (referencia citada en la card) | Apache 2.0 | safetensors (transformers) |
| openai/whisper-small.en | 244 M | Clip de 30 s | No disponible en la informacion proporcionada | Apache 2.0 | safetensors |
| openai/whisper-large-v3 | 1550 M (aprox.) | Clip de 30 s | No disponible en la informacion proporcionada | Apache 2.0 | safetensors |

La comparativa se limita a la familia Whisper porque la card no cita alternativas de otros proveedores. El dato clave es que la versión DXNN mantiene el WER de la referencia FP32 con una reducción a INT8 y ejecución en NPU.

## Limitaciones y advertencias

- Solo soporta inglés (`en`); no transcribe otros idiomas ni traduce.
- No genera timestamps; la salida es únicamente la secuencia de tokens.
- La cuantización INT8 y la partición NPU/host implican dependencia fuerte del hardware DEEPX DX-M1 y del driver `dxm1-open`; no es portable a GPU o CPU genéricas.
- El WER de 3,83 % se midió en LibriSpeech test-clean (audio limpio); en audio con ruido, acentos no nativos o solapamiento de hablantes el rendimiento puede degradarse, aunque no se ofrecen cifras.
- No se documentan sesgos específicos, pero hereda los del corpus de entrenamiento de Whisper (sesgos de dominio, vocabulario y acento).
- Riesgo de alucinación propio de los modelos Whisper en segmentos silenciosos o ruidosos; no se documentan mecanismos de mitigación en esta conversión.
- El proyecto es una iniciativa comunitaria independiente no afiliada a DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas registradas de esa compañía.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene revisar el archivo `NOTICE` del repositorio para condiciones adicionales de atribución.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es inexistente; el soporte y mantenimiento no están garantizados.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/whisper-medium.en-DEEPX
- Modelo base: https://huggingface.co/openai/whisper-medium.en/tree/2e98eb6279edf5095af0c8dedb36bdec0acd172b
- Guía del Model Zoo: https://modelzoo.xylolabs.com/m/whisper-medium.en-deepx/
- Repositorio dx-open-suite: https://github.com/XylolabsInc/dx-open-suite
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver dxm1-open: https://github.com/XylolabsInc/dx-open-driver
- BENCHMARKS.md: https://huggingface.co/Xylolabs/whisper-medium.en-DEEPX/blob/main/BENCHMARKS.md
- Repositorio de referencia Xylolabs (assets y utilidades): https://github.com/XylolabsInc/tensix-bfp-gptq
