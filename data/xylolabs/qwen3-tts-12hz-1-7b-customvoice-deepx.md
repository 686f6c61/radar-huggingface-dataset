# Xylolabs/Qwen3-TTS-12Hz-1.7B-CustomVoice-DEEPX

## Resumen

Qwen3-TTS-12Hz-1.7B-CustomVoice-DEEPX es un empaquetado cuantizado en INT8 del modelo de texto a voz Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice, publicado por Xylolabs para su ejecución en aceleradores NPU DEEPX DX-M1 mediante el formato DXNN v9 y el runtime dx-open-runtime. El paquete, de 1,7 GB, convierte los pesos originales del modelo en 51 grafos fusionados (28 capas Talker, 5 capas Code Predictor y 16 cabezas de códec) que permanecen residentes en 1,43 GiB de memoria DRAM de la NPU, mientras que el resto del pipeline (embeddings, atención, RoPE, cachés KV y el decodificador de forma de onda de 12 Hz) se ejecuta en el host.

El objetivo es habilitar la síntesis de voz en hardware de borde con aceleración NPU, un escenario donde los modelos TTS de 1,7B parámetros en FP32 resultan demasiado exigentes. La cuantización a INT8 se valida frente al modelo original en FP32: el Talker mantiene un KL de 0,03489 y un top-1 del 93,5 %, y un ASR de ida y vuelta con Whisper reproduce 3 de 4 enunciados exactamente y 12 de 13 palabras en el cuarto.

Es relevante porque combina un modelo TTS de la familia Qwen3 con un formato de despliegue específico para NPUs de borde, con métricas publicadas de memoria residente, latencia y fidelidad numérica. La licencia Apache 2.0 se hereda del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo TTS con Talker (28 capas) y Code Predictor (5 capas), cuantizado a INT8 en 51 grafos DXNN v9 |
| Parametros totales | 1,7B (modelo base; recuento exacto del pack no disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (DXNN v9), empaquetado con el flujo tensix-bfp-gptq |
| Idiomas soportados | No disponibles (los benchmarks cubren ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pack DXNN v9 para DEEPX DX-M1 NPU; el decodificador de audio usa el tokenizer de 12 Hz del modelo base |

## Arquitectura y entrenamiento

El paquete no se entrena desde cero: es una conversión cuantizada del checkpoint Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice (revisión 0c0e3051f131). La arquitectura TTS original se compone de un Talker de 28 capas, un Code Predictor de 5 capas y 16 cabezas de códec; el pack fusiona esos componentes en 51 grafos DXNN v9. Los grafos residen en 1,43 GiB de DRAM de la NPU DX-M1, y el host asume las operaciones no descargadas: embeddings, atención, RoPE, cachés KV y el decodificador de forma de onda a 12 Hz.

La cuantización sigue el flujo tensix-bfp-gptq de Xylolabs. Los detalles sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF o DPO) no están disponibles en la información proporcionada. Como validación de fidelidad, el pack publica métricas comparativas frente a FP32: KL 0,03489, top-1 93,5 % y top-5 99,7 % para el Talker; KL 0,04495, top-1 79,3 % y top-5 98,7 % para el Code Predictor.

## Capacidades

- Síntesis de voz de texto a audio (pipeline text-to-speech) con decodificación a 24 kHz mediante el tokenizer de 12 Hz del modelo base.
- Generación de códigos de códec a 12 Hz, con 80 ms por frame.
- Ejecución acelerada en NPU DEEPX DX-M1 con los 51 grafos residentes en 1,43 GiB.
- Validación de la salida mediante ASR de ida y vuelta con Whisper sobre enunciados en inglés y coreano.
- Modo de inferencia `--fast` con ajuste de `--spin-us` para políticas de espera activa de la NPU.
- Idiomas adicionales a inglés y coreano: no disponibles.
- Tool calling, agentes, visión, audio de entrada, modo razonamiento: no disponibles (el modelo es exclusivamente TTS).

## Casos de uso

- Síntesis de voz embebida en dispositivos de borde con NPU DEEPX DX-M1: el pack permite ejecutar un TTS de 1,7B cuantizado a INT8 con 1,43 GiB de DRAM NPU, idóneo para hardware con presupuesto de memoria y consumo restringidos.
- Asistentes de voz locales en Linux: usando dx-open-runtime, el pipeline completo (prefill, generación de códigos y decodificación a 24 kHz) puede ejecutarse en el host local con la NPU dedicada a los grafos pesados.
- Generación de avisos hablados en tiempo casi real: la decodificación de códec mide 85,27 ms por frame a 12 Hz (80 ms por frame), lo que equivale a 1,07x tiempo real y permite servicios de locución continua con latencia acotada.
- Evaluación y prototipado de TTS cuantizado frente a FP32: las métricas publicadas de KL, top-1 y top-5 permiten comparar la fidelidad de la cuantización INT8 con el modelo original antes de desplegar en producción.
- Fine-tuning posterior en el host: dado que el pack conserva el formato de códigos `codes.u16` y un decodificador de audio estándar, puede integrarse en un pipeline de evaluación de calidad de voz con ASR (por ejemplo, Whisper) para validar transcripciones.
- Benchmarking comparativo entre NPUs: la disponibilidad de `BENCHMARKS.md` y del repositorio `npu-benchmarks` facilita medir throughput y latencia de un TTS de 1,7B en distintas aceleradoras.

## Benchmarks y rendimiento

Medido en una tarjeta DEEPX DX-M1 M.2 (PCIe 3.0 x4, firmware 2.7.6, dxm1-open 3.2.2, host Ryzen 5 9600X, Ubuntu 26.04.1 LTS) con `dx_open_tts --fast --spin-us 2000` (mediana de 5 ejecuciones) frente a PyTorch FP32 sobre 4 enunciados en inglés y coreano (292 pasos Talker, 4.380 pasos Code Predictor):

| Metrica | Valor |
| --- | ---: |
| Memoria residente DX-M1 (51 grafos) | 1,43 GiB |
| Carga del pack / prefill de prompt de 10 tokens | 987 ms / 371,6 ms |
| Velocidad de decodificacion de codec (12 Hz, 80 ms/frame) | 85,27 ms/frame (1,07x tiempo real) |
| Tiempo en firmware NPU (54 frames + prefill) | 4,30 s / 4,98 s wall |
| Talker KL / top-1 / top-5 vs FP32 | 0,03489 / 93,5 % / 99,7 % |
| Code Predictor KL / top-1 / top-5 vs FP32 | 0,04495 / 79,3 % / 98,7 % |
| ASR Whisper de ida y vuelta (4 enunciados EN/KO) | 3/4 exactos, 12/13 palabras en el cuarto |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- NPU DEEPX DX-M1 (tarjeta M.2, PCIe 3.0 x4) con 1,43 GiB de DRAM NPU ocupados por los 51 grafos residentes.
- Host Linux con dispositivo `/dev/dxrt0`, dxm1-open 3.2.2 y firmware 2.7.6; el entorno de referencia usa un Ryzen 5 9600X y Ubuntu 26.04.1 LTS.
- El pack completo ocupa 1,7 GB en disco.
- No cabe en GPU consumer: está empaquetado como DXNN v9 para NPU DEEPX, no para CUDA ni ROCm; no se proporcionan rutas alternativas de despliegue.
- Modelos de despliegue compatibles: dx-open-runtime (`dx_open_tts`), built from source; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput medidos: carga del pack 987 ms, prefill de 10 tokens 371,6 ms, 85,27 ms por frame de códec (1,07x tiempo real), 4,30 s de firmware NPU sobre 4,98 s de tiempo total de pared para 54 frames más prefill.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
| --- | --- | --- | --- | --- | --- |
| Xylolabs/Qwen3-TTS-12Hz-1.7B-CustomVoice-DEEPX | 1,7B (INT8 DXNN v9) | No disponible | Tabla anterior (Talker top-1 93,5 %, 85,27 ms/frame) frente a FP32 | Apache 2.0 | HF + dx-open-runtime en GitHub |
| Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice (FP32) | 1,7B | No disponible | Referencia FP32 del pack | Apache 2.0 | HF |
| Otros TTS cuantizados PPIs para NPUs o GPUs de borde | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado en la información proporcionada otros modelos comparables de la misma categoría y formato de despliegue.

## Limitaciones y advertencias

- El pack está atado al hardware DEEPX DX-M1: los 51 grafos DXNN v9 y el runtime dx-open-runtime no son portables a GPU u otras NPUs sin reconversión.
- La cuantización INT8 introduce divergencia numérica frente a FP32: top-1 del Code Predictor 79,3 % y Talker 93,5 %, con KL 0,04495 y 0,03489 respectivamente; la calidad audible del Code Predictor puede degradarse en casos límite.
- El ASR de ida y vuelta reproduce 3/4 enunciados exactamente y 12/13 palabras en el cuarto; existe riesgo de errores de pronunciación o inteligibilidad, especialmente en entradas fuera de inglés y coreano.
- Los idiomas oficialmente soportados por el modelo base no se listan en la información disponible; los benchmarks solo cubren inglés y coreano.
- No hay datos sobre sesgos, alucinación (en el sentido TTS, artefactos de audio o alucinación génica/espacial) ni sobre el comportamiento con hablantes personalizados adicionales.
- Restricciones de licencia: Apache 2.0 con NOTICE del modelo base; se debe conservar el aviso de licencia y el NOTICE al redistribuir.
- Aviso legal: proyecto comunitario independiente, no afiliado, respaldado ni patrocinado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas de DEEPX Co., Ltd.
- Requisitos de firmware y runtime muy concretos (dxm1-open 3.2.2, firmware 2.7.6, Ubuntu 26.04.1 LTS en la referencia); versiones distintas no están validadas en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-TTS-12Hz-1.7B-CustomVoice-DEEPX
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-1.7B-CustomVoice/tree/0c0e3051f131929182e2c023b9537f8b1c68adfe
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-tts-12hz-1.7b-customvoice-deepx/
- Repositorio dx-open-suite: https://github.com/XylolabsInc/dx-open-suite
- Repositorio dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Flujo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks cruzados de NPUs: https://github.com/XylolabsInc/npu-benchmarks
- BENCHMARKS.md y LICENSE/NOTICE: incluidos en el repositorio del modelo en Hugging Face
