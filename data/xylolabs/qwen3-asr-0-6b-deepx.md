# Xylolabs/Qwen3-ASR-0.6B-DEEPX

## Resumen

Xylolabs/Qwen3-ASR-0.6B-DEEPX es un empaquetado cuantizado en INT8 del modelo de reconocimiento automatico del habla Qwen/Qwen3-ASR-0.6B, preparado por Xylolabs para ejecutarse sobre aceleradores NPU DEEPX DX-M1. Convertido al formato DXNN v9 propietario de DEEPX, el pack cubre tanto el codificador de audio (Conv2d y transformer) como el decodificador de texto Qwen3 en 319 grafos de NPU con una huella residente de 1,156 GiB.

El modelo base tiene 0,6 mil millones de parametros y se distribuye bajo licencia Apache 2.0. Su relevancia practica reside en habilitar transcripcion de voz en hardware de borde de bajo consumo, con un factor de tiempo real medido de 0,1710 en una tarjeta DX-M1 M.2 (PCIe Gen3 x4) y sin perdida de calidad en la transcripcion de prueba (0,00 % WER frente al modelo FP32).

Esta ficha describe el pack DXNN de Xylolabs; el modelo original subyacente es propiedad de Qwen. El proyecto es independiente y no esta afiliado a DEEPX Co., Ltd.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de audio Conv2d/Transformer y decodificador de texto Qwen3 (transformador), empaquetado en 319 grafos DXNN v9 para NPU DX-M1 |
| Parametros totales | 0,6B (modelo base Qwen3-ASR-0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens en prefill (valor usado en el ejemplo de uso; maximo no disponible) |
| Tipos de cuantizacion | INT8 (DXNN v9, tamano residente 1,156 GiB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen3-ASR-0.6B) |
| Formato de pesos | DXNN v9 (graficos de NPU propietarios de DEEPX); tamano del repo 1,6 GB |

## Arquitectura y entrenamiento

El modelo subyacente Qwen3-ASR-0.6B combina un codificador de audio con capas convolucionales (Conv2d) y transformer que transforma espectrogramas mel de 128 bins en tokens de audio, y un decodificador de texto Qwen3 que consume esos tokens mediante un mecanismo de splice (token 151676) para generar la transcripcion. En este pack, ambos componentes se convierten a INT8 y se distribuyen en 319 grafos de NPU para DX-M1 (aproximadamente 0,181 GiB para audio y 0,975 GiB para texto en memoria residente).

Los detalles de entrenamiento del modelo original (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada. El pack de Xylolabs no altera la arquitectura: es una conversacion post-entrenamiento a DXNN v9 con cuantizacion INT8, verificada frente al modelo FP32 con una similitud coseno de 0,993000 en la salida del codificador de audio.

## Capacidades

- Transcripcion de voz a texto (ASR) a partir de espectrogramas mel de 128 bins.
- Codificacion y decodificacion auto-regresiva de tokens de audio mediante splice token (151676).
- Inferencia en NPU DEEPX DX-M1 con el runtime dx-open-runtime (libreria dxrt).
- Decodificacion de texto con TTFT y velocidad de decodificacion medidos (522,61 ms / 35,47 tokens por segundo en DX-M1).
- Soporte de audio en tiempo real: factor de tiempo real de 0,0318 en el codificador de audio y 0,1710 end-to-end sobre una locucion de 11,065 s.
- Capacidades de tool calling, agentes, vision o multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Transcripcion local en dispositivos de borde: el pack se ejecuta en una tarjeta DX-M1 con 1,156 GiB residentes, lo que permite desplegar ASR sin GPU en equipos embebidos o sistemas de bajo consumo.
- Subtitulado o dictado en tiempo real: el factor de tiempo real de 0,1710 end-to-end permite transcribir audio de forma practicamente sincronica en aplicaciones de voz.
- Procesamiento de audio por lotes en hardware de bajo coste: la latencia del codificador (351,85 ms para 11,065 s de audio) y el decodificador (35,47 tok/s) permiten procesar colecciones de grabaciones en NPUs economicas.
- Integracion en pipelines C++ de bajo nivel: el ejemplo de uso compila dos ejecutables contra dx-open-runtime (qwen3_asr_enc y dxm1_new_rt), lo que facilita incrustar ASR en aplicaciones nativas sin dependencias de Python.
- Evaluacion de cuantizacion INT8 para ASR: el pack reporta 0,00 % WER frente a FP32 (36/36 tokens exactos) sobre un clip de LibriSpeech test-clean, util como referencia para decidir si INT8 es suficiente en produccion.
- Portabilidad a hardware DEEPX con dxrt: la libreria dxrt y los 319 grafos DXNN v9 permiten reutilizar el pack en despliegues que compartan firmware 2.7.6 y runtime dxm1-open 3.0.0.

## Benchmarks y rendimiento

Mediciones sobre DEEPX DX-M1 M.2 (PCIe Gen3 x4, firmware 2.7.6, host Ryzen 5 9600X) con dxm1-open 3.0.0, mediana de 10 ejecuciones sobre una locucion de 11,065 s de LibriSpeech test-clean (144 tokens de audio, 36 tokens de salida):

| Metrica | Valor |
|---|---:|
| Memoria residente DX-M1 | 1,156 GiB (0,181 GiB audio + 0,975 GiB texto) |
| Latencia del codificador de audio (11,065 s) | 351,85 ms (RTF 0,0318) |
| TTFT / velocidad de decodificacion del decodificador | 522,61 ms / 35,47 tokens por segundo |
| Latencia end-to-end de transcripcion | 1.891,62 ms (RTF 0,1710) |
| Coseno del codificador de audio frente a FP32 | 0,993000 |
| WER frente a FP32 y transcripcion de referencia | 0,00 % (36/36 tokens exactos) |

No se han publicado en la informacion proporcionada resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, WER multilingue) del modelo base Qwen3-ASR-0.6B.

## Requisitos de hardware

- NPU requerida: DEEPX DX-M1 (formato de tarjeta M.2, PCIe Gen3 x4) con firmware 2.7.6.
- Memoria residente en la NPU: 1,156 GiB (0,181 GiB audio y 0,975 GiB texto) para los 319 grafos DXNN v9.
- GPU consumer: no aplica; el pack esta orientado a NPU DX-M1 y no se distribuye en formatos GGUF, safetensors ni otros compatibles con GPU.
- Runtime: dx-open-runtime (etiqueta cpp-runtime-3.2.2) y dxm1-open 3.0.0; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Host de referencia: Ryzen 5 9600X (solo se menciona como host de las mediciones; requisitos minimos del host no disponibles).
- Latencia y throughput: 351,85 ms de codificacion de audio para 11,065 s de audio, 522,61 ms de TTFT, 35,47 tokens por segundo y 1.891,62 ms end-to-end en la configuracion citada.
- Especificaciones adicionales como consumo energetico o temperatura: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-ASR-0.6B-DEEPX | 0,6B | Prefill de 512 en ejemplo (maximo no disponible) | Apache 2.0 | Hugging Face; runtime dx-open-runtime | RTF end-to-end 0,1710; 35,47 tok/s en DX-M1 |
| Qwen/Qwen3-ASR-0.6B | 0,6B | no disponible | Apache 2.0 | Hugging Face | Modelo FP32 de referencia; WER 0,00 % frente al pack INT8 en el clip probado |
| Alternativas ASR de tamano similar (Whisper small, etc.) | no disponible | no disponible | no disponible | no disponible | No disponible en la informacion proporcionada |

No se dispone de datos de modelos comparables en la informacion proporcionada mas alla del modelo base.

## Limitaciones y advertencias

- El pack solo se ejecuta en NPU DEEPX DX-M1; no es portable a GPU ni CPU sin reconversion al formato DXNN.
- Requiere firmware 2.7.6 y runtime dxm1-open 3.0.0; versiones distintas no estan verificadas.
- La cuantizacion es INT8, lo que introduce una similitud coseno de 0,993000 frente a FP32 en el codificador de audio; en condiciones diferentes a la locucion probada el error podria aumentar.
- El WER de 0,00 % se midio sobre un unico clip de LibriSpeech test-clean (inglis); el rendimiento en otros dominios, idiomas o ruido no esta disponible.
- La lista de idiomas soportados no esta disponible; no se debe asumir cobertura multilingue.
- El modelo base es un ASR de 0,6B; no se reportan capacidades de razonamiento, codigo, vision ni tool calling.
- El proyecto es independiente y no esta afiliado a DEEPX Co., Ltd.; las marcas DEEPX y DX-M1 pertenecen a su propietario.
- La licencia Apache 2.0 del modelo base se mantiene; revisar NOTICE para condiciones adicionales del pack.

## Enlaces

- [Hugging Face: Xylolabs/Qwen3-ASR-0.6B-DEEPX](https://huggingface.co/Xylolabs/Qwen3-ASR-0.6B-DEEPX)
- [Modelo base: Qwen/Qwen3-ASR-0.6B](https://huggingface.co/Qwen/Qwen3-ASR-0.6B)
- [Guia del Model Zoo de Xylolabs](https://modelzoo.xylolabs.com/m/qwen3-asr-0.6b-deepx/)
- [Repositorio XylolabsInc/dx-open-suite](https://github.com/XylolabsInc/dx-open-suite)
- [Repositorio XylolabsInc/dx-open-runtime](https://github.com/XylolabsInc/dx-open-runtime)
- [Benchmarks entre NPUs: XylolabsInc/npu-benchmarks](https://github.com/XylolabsInc/npu-benchmarks)
- [BENCHMARKS.md en el repositorio del modelo](https://huggingface.co/Xylolabs/Qwen3-ASR-0.6B-DEEPX/blob/main/BENCHMARKS.md)
