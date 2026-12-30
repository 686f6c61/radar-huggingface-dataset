# Xylolabs/whisper-medium.en-DX-M1

## Resumen

whisper-medium.en-DX-M1 es una versión cuantizada a INT8 del modelo de reconocimiento automático del habla openai/whisper-medium.en, publicada por Xylolabs para su ejecución sobre aceleradores NPU DEEPX DX-M1 mediante el formato de grafos DXNN y la librería dxrt. El objetivo es desplegar transcripción en inglés en hardware de borde con una huella de memoria inferior a 1,2 GB y un factor de tiempo real (RTF) de 0,2351.

El paquete no contiene un checkpoint PyTorch convencional, sino grafos compilados (206 grafos, 1157,8 MB en dispositivo) que cubren el codificador, las proyecciones del decodificador y la cabeza de vocabulario; el host ejecuta el log-mel, las LayerNorm, la atención del decodificador y la decodificación greedy. La cuantización INT8 apenas degrada la precisión: el WER medido sobre 500 clips de LibriSpeech test-clean es del 3,83 %, frente al 3,96 % del modelo original en FP32.

Resulta relevante para proyectos de ASR embebido que necesiten ejecutar un Whisper de tamaño medio sin GPU dedicada, manteniendo la licencia Apache 2.0 del modelo base y una integración en C++20 sobre Linux con el runtime y el driver abiertos de Xylolabs.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), cuantizado a INT8 y compilado a grafos DXNN |
| Parametros totales | No disponible en la información del paquete (el modelo base whisper-medium.en tiene 769 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; el ejemplo de uso limita la entrada a audio de 16 kHz mono de hasta 30 s |
| Tipos de cuantizacion | INT8 (grafos DXNN) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos DXNN para NPU DX-M1 (no safetensors ni GGUF); repositorio de 1,2 GB |

## Arquitectura y entrenamiento

Se trata de una cuantización post-entrenamiento del checkpoint openai/whisper-medium.en (revisión 2e98eb6279edf5095af0c8dedb36bdec0acd172b) a INT8, convertida a 206 grafos DXNN ejecutables con dx-open-runtime sobre la NPU DX-M1. La partición de cómputo es explícita: la NPU ejecuta el codificador, las proyecciones del decodificador y la cabeza de vocabulario; la CPU anfitriona ejecuta el preprocesado log-mel, las LayerNorm, la atención del decodificador y la decodificación greedy. No se menciona entrenamiento adicional ni ajuste fino: es una conversión de inferencia.

No se documentan en la información disponible datos de entrenamiento propios (número de tokens, composición del dataset o fases de RLHF/DPO); estos corresponden al modelo base de OpenAI. La innovación técnica destacable es la compilación a grafos INT8 para NPU de borde con runtime abierto, junto con un modo `WHISPER_MODE=fast` que fija unos 24 MiB de DMA y requiere ajustar `ulimit -l`.

## Capacidades

- Reconocimiento automático del habla en inglés a partir de audio de 16 kHz mono de hasta 30 s.
- Transcripción sin marcas de tiempo (la model card indica explícitamente "English without timestamps").
- Ejecución íntegra en borde sobre NPU DX-M1 con salida de tokens (`ids.txt`) y métricas de tiempo (`timing.json`).
- Decodificación greedy en host.
- Pipeline `automatic-speech-recognition`, integrable con el tokenizer de `openai/whisper-medium.en` para decodificar los IDs de salida.
- No se documentan capacidades de traducción, identificación de idioma, tool calling, agentes ni multimodales adicionales.

## Casos de uso

- Transcripción en dispositivos de borde sin GPU: el paquete ejecuta el codificador y parte del decodificador en una NPU DX-M1 con 1157,8 MB de memoria de dispositivo, adecuado para cajas industriales o equipos con PCIe 3.0 x4 y Linux.
- Subtitulado y actas en tiempo casi real: con RTF 0,2351 sobre un clip de 11,065 s (2,601 s de proceso), permite transcribir audio en inglés más rápido que tiempo real en un Ryzen 5 9600X, aunque sin timestamps.
- Procesado por lotes de grabaciones cortas (hasta 30 s): el script `whisper_dx` acepta audio 16 kHz mono y escribe tokens para postprocesado con el tokenizer de Whisper.
- Integración en pipelines C++20: el repositorio incluye `src/whisper_dx.cpp` y `src/rt/dx_open_rt.cpp`, compilables con `g++ -O3 -std=c++20 -march=native -fopenmp`, lo que facilita incrustar la inferencia en aplicaciones nativas.
- Evaluación y reproducción de benchmarks: el paquete permite verificar el WER de 3,83 % sobre 500 clips de LibriSpeech test-clean y comparar con la referencia PyTorch FP32 (3,96 %).
- Prototipado con agentes de código: la model card ofrece un prompt de inicio rápido para que un agente descargue el repositorio, compile y ejecute el pipeline `whisper_dx`.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en DX-M1 M.2 (PCIe 3.0 x4, firmware 2.7.6), Ryzen 5 9600X, dxm1-open 3.2.2; media de 2 medianas de 10 ejecuciones, con temperatura de dispositivo igual o inferior a 70 °C, sobre el clip de LibriSpeech test-clean `6930-75918-0004` y WER de corpus en 500 clips (10.027 palabras).

| Metrica | whisper-medium.en-DX-M1 | Referencia PyTorch FP32 |
|---|---|---|
| Tiempo clip 11,065 s | 2,601 s (RTF 0,2351) | No disponible |
| Tiempo del codificador | 1,510 s | No disponible |
| Memoria de dispositivo | 1157,8 MB (206 grafos) | No disponible |
| Tokens del clip de benchmark | Iguales que PyTorch FP32 | — |
| WER (500 clips) | 3,83 % | 3,96 % |

No se han publicado resultados de benchmarks de referencia estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- NPU DEEPX DX-M1 (formato M.2, PCIe 3.0 x4, firmware 2.7.6) con 1157,8 MB de memoria de dispositivo.
- CPU anfitriona Linux con soporte C++20; en el benchmark se usó un Ryzen 5 9600X con `OMP_NUM_THREADS=6`.
- Driver `dxm1-open` (versión 3.2.2 usada en el benchmark) y runtime `dx-open-runtime`.
- No cabe en GPU consumer convencional porque el formato de pesos son grafos DXNN, no safetensors ni GGUF; no se documenta despliegue en CUDA, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: 2,601 s por clip de 11,065 s (codificador 1,510 s), RTF 0,2351.
- El modo `WHISPER_MODE=fast` fija aproximadamente 24 MiB de DMA y requiere ajustar `ulimit -l`.
- No se documenta VRAM estimada para inferencia en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / duracion | Rendimiento | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| whisper-medium.en-DX-M1 | No disponible (base 769 M) | Audio de hasta 30 s (según ejemplo) | WER 3,83 % en 500 clips LibriSpeech test-clean; RTF 0,2351 en DX-M1 | Apache 2.0 | Grafos DXNN para NPU DX-M1 |
| openai/whisper-medium.en | 769 M | Audio de hasta 30 s | WER 3,96 % en FP32 (referencia del autor) | Apache 2.0 | PyTorch / safetensors |
| whisper-medium (multilingüe) | 769 M | Audio de hasta 30 s | No disponible en esta información | Apache 2.0 | PyTorch / safetensors |
| whisper-small.en | No disponible en esta información | Audio de hasta 30 s | No disponible en esta información | Apache 2.0 | PyTorch / safetensors |

## Limitaciones y advertencias

- Solo inglés: el paquete no soporta otros idiomas y no realiza traducción.
- Sin timestamps: la model card indica explícitamente "English without timestamps", lo que limita subtitulado sincronizado y diarización.
- Entrada acotada a unos 30 s de audio 16 kHz mono en el ejemplo de uso; no se documenta procesado de audio más largo.
- Dependencia de hardware y software específicos: requiere NPU DX-M1, Linux, `dxm1-open` y `dx-open-runtime`; no es portable a GPU o CPU convencional con este formato.
- Riesgo de alucinación propio de Whisper en audios ruidosos, con acentos no nativos o con silencio; no se aportan métricas fuera de LibriSpeech test-clean.
- El WER de 3,83 % se midió sobre 500 clips de LibriSpeech test-clean, un corpus limpio; no hay datos sobre condiciones reales o ruidosas.
- Licencia Apache 2.0 heredada de openai/whisper-medium.en; se debe consultar el archivo NOTICE del repositorio.
- Proyecto comunitario independiente, no afiliado ni patrocinado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas de dicha empresa.
- El repositorio tenía 0 descargas y 0 likes en el momento de la consulta, por lo que la validación externa es escasa.
- El uso del modo `WHISPER_MODE=fast` implica fijar memoria DMA (aproximadamente 24 MiB) y ajustar límites de memoria bloqueada del sistema.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/whisper-medium.en-DX-M1
- Modelo base: https://huggingface.co/openai/whisper-medium.en
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/whisper-medium.en-deepx/
- Repositorio dx-open-suite: https://github.com/XylolabsInc/dx-open-suite
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver dxm1-open: https://github.com/XylolabsInc/dx-open-driver
- Repositorio del autor citado en los assets: https://github.com/XylolabsInc/tensix-bfp-gptq
