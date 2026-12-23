# Xylolabs/Qwen3-TTS-12Hz-0.6B-CustomVoice-DEEPX

## Resumen

Qwen3-TTS-12Hz-0.6B-CustomVoice-DEEPX es un paquete de cuantizacion INT8 en formato DXNN v9 del modelo de sintesis de voz Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice, publicado por Xylolabs para aceleradores NPU DEEPX DX-M1. No es un modelo nuevo: es una adaptacion del modelo base de Qwen para ejecutarse sobre el runtime dx-open-runtime en tarjetas DX-M1, con todas las capas del Talker, del Code Predictor y las cabezas del codec compiladas como grafos residentes en la memoria de la NPU.

El modelo base es un sistema de text-to-speech de 0,6B parametros con codec de 12 Hz (80 ms por frame) y capacidad de clonacion de voz (CustomVoice). La variante DEEPX mantiene 51 grafos fusionados residentes en 0,53 GiB de DRAM de la NPU, mientras que embeddings, atencion, RoPE, caches KV y el decodificador de forma de onda a 24 kHz se ejecutan en el host. El paquete ocupa 0,6 GB y se distribuye bajo licencia Apache 2.0.

Su relevancia radica en que demuestra la viabilidad de ejecutar TTS de calidad con un modelo de 0,6B en hardware de borde con NPU dedicada, con una fidelidad frente a FP32 de 97,6% top-1 en el Talker y 88,6% top-1 en el Code Predictor, segun los benchmarks publicados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Talker (28 capas) + Code Predictor (5 capas) + 16 cabezas de codec, compilados como 51 grafos DXNN v9 |
| Parametros totales | 0,6B (segun el identificador del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (DXNN v9) |
| Idiomas soportados | no disponible (los benchmarks mencionan 4 enunciados en ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Paquete DXNN v9 (pack + graphs) para dx-open-runtime; el modelo base usa el tokenizer de 12 Hz de Qwen |

## Arquitectura y entrenamiento

El modelo base Qwen3-TTS-12Hz-0.6B-CustomVoice es un sistema de sintesis de voz basado en un Talker autorregresivo de 28 capas y un Code Predictor de 5 capas que generan tokens de codec a 12 Hz (80 ms por frame), que posteriormente se decodifican a audio de 24 kHz mediante un decodificador de forma de onda. La variante CustomVoice anade la capacidad de personalizar la voz.

La adaptacion DEEPX compila las 28 capas del Talker, las 5 capas del Code Predictor y las 16 cabezas del codec como 51 grafos fusionados en formato DXNN v9 cuantizados a INT8, que permanecen residentes en 0,53 GiB de DRAM de la NPU DX-M1. Las operaciones no compiladas (embeddings, atencion, RoPE, caches KV y el decodificador de forma de onda) se ejecutan en el host con el runtime dx-open-runtime. No se dispone de informacion sobre los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF o DPO) en la informacion proporcionada.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto, con codec de 12 Hz y salida de audio a 24 kHz.
- Personalizacion de voz (CustomVoice) segun la variante del modelo base.
- Ejecucion en NPU DEEPX DX-M1 con todos los grafos del Talker, Code Predictor y cabezas del codec residentes en la NPU.
- Inferencia en modo `--fast` con `--spin-us 2000` para reducir latencia.
- Soporte de prompts de audio mediante embeddings (`prompt_embeds.f32`, `trailing.f32`, `pad_embed.f32`).
- Generacion de hasta un numero configurable de frames (`--max-frames`).
- Multilingue: los benchmarks publicados incluyen enunciados en ingles y coreano, aunque no se detalla la lista completa de idiomas soportados.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni vision.

## Casos de uso

- Sintesis de voz en dispositivos de borde: el modelo cabe en 0,53 GiB de DRAM de NPU DX-M1, lo que permite ejecutar TTS local en hardware embebido sin depender de la nube, con latencia de 59,88 ms por frame (0,75x tiempo real).
- Asistentes de voz embebidos: integracion en dispositivos con NPU DX-M1 para convertir respuestas de texto en audio a 24 kHz, usando el modo `--fast` para minimizar la latencia percibida.
- Personalizacion de voz en aplicaciones de accesibilidad: la variante CustomVoice permite adaptar la voz del sintetizador a las preferencias del usuario en lectores de pantalla o interfaces habladas.
- Generacion de audio para contenido en tiempo casi real: con 0,75x tiempo real y 59,88 ms por frame, es adecuado para narracion de texto en aplicaciones interactivas donde no se requiere streaming estricto en tiempo real.
- Evaluacion de cuantizacion INT8 en TTS: el paquete incluye metricas de fidelidad frente a FP32 (KL, top-1, top-5) que permiten validar la perdida de calidad de la cuantizacion en pipelines de investigacion.
- Despliegue en Linux con runtime abierto: el repositorio dx-open-runtime y el comando `dx_open_tts` permiten construir y ejecutar el pipeline completo en Linux con `/dev/dxrt0`, firmware 2.7.6 y `dxm1-open 3.2.2`.
- Investigacion en TTS de bajo consumo: sirve como referencia para estudiar el compromiso entre cuantizacion INT8, memoria residente en NPU y calidad de sintesis en modelos de 0,6B.

## Benchmarks y rendimiento

Datos publicados por el autor, medidos en una tarjeta DEEPX DX-M1 M.2 (PCIe 3.0 x4, firmware 2.7.6, `dxm1-open 3.2.2`, host Ryzen 5 9600X, Ubuntu 26.04.1 LTS) con `dx_open_tts --fast --spin-us 2000` (arranque en frio a 62 C) frente a PyTorch FP32, sobre 4 enunciados en ingles y coreano (337 pasos de Talker, 5.055 pasos de Code Predictor):

| Metrica | Valor |
|---|---:|
| Memoria residente en DX-M1 (51 grafos) | 0,53 GiB |
| Carga del pack / prefill de prompt de 10 tokens | 408,9 ms / 143,7 ms |
| Velocidad de decodificacion del codec (12 Hz, 80 ms/frame) | 59,88 ms/frame (0,75x tiempo real) |
| Proporcion de firmware de NPU (65 frames + prefill) | 3,39 s / 4,04 s de tiempo total |
| Talker KL / top-1 / top-5 frente a FP32 | 0,00520 / 97,6% / 100,0% |
| Code Predictor KL / top-1 / top-5 frente a FP32 | 0,01137 / 88,6% / 99,8% |
| Round-trip Whisper ASR (4 enunciados EN/KO) | 3/4 exactos, 1 caracter de diferencia en el cuarto |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que se trata de un modelo de TTS y no de un modelo de lenguaje general.

## Requisitos de hardware

- NPU: DEEPX DX-M1 (tarjeta M.2, PCIe 3.0 x4), con firmware 2.7.6 y `dxm1-open 3.2.2`.
- Memoria residente en NPU: 0,53 GiB para los 51 grafos compilados.
- Host: Linux con acceso a `/dev/dxrt0`; los benchmarks se midieron con un Ryzen 5 9600X y Ubuntu 26.04.1 LTS.
- GPU consumer: no aplica; el modelo esta compilado para NPU DX-M1 y no se documenta ejecucion en GPU.
- Opciones de despliegue: dx-open-runtime (`dx_open_tts`) sobre Linux; el modelo base Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice puede ejecutarse en PyTorch, pero no se documentan otros runtimes para esta variante cuantizada.
- Latencia y throughput: 59,88 ms por frame (0,75x tiempo real) en decodificacion del codec; carga del pack de 408,9 ms y prefill de 143,7 ms para un prompt de 10 tokens.
- Tamano del repositorio: 0,6 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-TTS-12Hz-0.6B-CustomVoice-DEEPX | 0,6B | no disponible | 59,88 ms/frame (0,75x RT) en DX-M1; top-1 97,6% Talker vs FP32 | Apache 2.0 | Hugging Face (13 descargas) |
| Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice (base) | 0,6B | no disponible | Referencia FP32; no se publican cifras absolutas en la informacion disponible | Apache 2.0 | Hugging Face |
| Otras variantes cuantizadas de Qwen3-TTS | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada; la comparativa se limita al modelo base frente a su variante cuantizada INT8 para DX-M1.

## Limitaciones y advertencias

- El paquete esta compilado especificamente para NPU DEEPX DX-M1 con dx-open-runtime; no es portable a GPU, CPU u otras NPU sin recompilacion.
- Requiere Linux con `/dev/dxrt0`, firmware 2.7.6 y `dxm1-open 3.2.2`; versiones distintas no estan garantizadas.
- La cuantizacion INT8 introduce perdida de fidelidad frente a FP32: top-1 del 97,6% en el Talker y 88,6% en el Code Predictor, con KL de 0,00520 y 0,01137 respectivamente.
- El round-trip Whisper ASR muestra 3/4 enunciados exactos y 1 caracter de diferencia en el cuarto, lo que indica errores residuales de sintesis.
- La velocidad de decodificacion es 0,75x tiempo real, insuficiente para streaming estricto en tiempo real sin buffering.
- No se documentan sesgos conocidos, lista completa de idiomas soportados ni politica de uso comercial mas alla de la licencia Apache 2.0.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas registradas de DEEPX Co., Ltd.
- El modelo base es de 0,6B parametros, por lo que la calidad de sintesis y la naturalidad estan acotadas por ese tamano.
- No se dispone de informacion sobre datos de entrenamiento, sesgos o riesgos de alucinacion del modelo base en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-TTS-12Hz-0.6B-CustomVoice-DEEPX
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice
- Revision del modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-CustomVoice/tree/85e237c12c027371202489a0ec509ded67b5e4b5
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-tts-12hz-0.6b-customvoice-deepx/
- Repositorio dx-open-suite: https://github.com/XylolabsInc/dx-open-suite
- Repositorio dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Benchmarks cruzados entre NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
