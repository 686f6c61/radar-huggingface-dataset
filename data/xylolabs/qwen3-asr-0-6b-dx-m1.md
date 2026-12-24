# Xylolabs/Qwen3-ASR-0.6B-DX-M1

## Resumen

Qwen3-ASR-0.6B-DX-M1 es un paquete de cuantizacion INT8 en formato DXNN v9 del modelo de reconocimiento automatico del habla Qwen/Qwen3-ASR-0.6B, publicado por Xylolabs para ejecutarse sobre aceleradores NPU DEEPX DX-M1 mediante el runtime dx-open-runtime. El modelo base es un sistema ASR de 0,6B parametros de Qwen con encoder de audio Conv2d/Transformer y decoder de texto basado en Qwen3.

El paquete convierte ambos componentes en 319 grafos NPU con un consumo residente de 1.156 GiB (0.181 GiB para audio y 0.975 GiB para texto), lo que permite transcripcion de voz en hardware de borde sin GPU dedicada. Es relevante porque demuestra la viabilidad de ASR de calidad casi FP32 (WER identico en la prueba publicada, coseno 0.993 en audio frente a FP32) en placas M.2 de bajo consumo.

La ficha se centra en el paquete DX-M1; los datos de arquitectura del modelo base quedan parcialmente cubiertos y se marcan como no disponibles cuando la informacion proporcionada no los detalla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de audio Conv2d/Transformer + decoder de texto Qwen3 (transformer decoder) |
| Parametros totales | 0.6B (modelo base Qwen3-ASR-0.6B) |
| Parametros activos | no disponible |
| Longitud de contexto | 512 tokens en el ejemplo de prefill del runtime (max-new 96) |
| Tipos de cuantizacion | INT8 (DXNN v9) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | DXNN v9 (audio_graphs, text_graphs, packs DX-M1); repositorio de 1.6 GB con codigo C++ de ejemplo |

## Arquitectura y entrenamiento

El modelo base Qwen3-ASR-0.6B combina un encoder de audio Conv2d/Transformer que procesa espectrogramas mel de 128 bins y un decoder de texto Qwen3. En este paquete, ambos se compilan a 319 grafos DXNN v9 que se ejecutan sobre NPU DEEPX DX-M1, con 0.181 GiB dedicados al encoder de audio y 0.975 GiB al decoder de texto. La interfaz entre encoder y decoder usa el token de empalme de audio en ID 151676 (splice-token), pasando los embeddings de audio al decoder durante el prefill.

No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO), ni el proceso de cuantizacion INT8 mas alla de la referencia a la herramienta tensix-bfp-gptq en los enlaces del autor. La validacion de calidad reportada es un coseno de 0.993 del encoder de audio frente a FP32 y un WER de 0.00% (36/36 tokens exactos) en una muestra de LibriSpeech test-clean.

## Capacidades

- Reconocimiento automatico del habla (ASR) con transcripcion de audio a texto.
- Procesamiento de entrada como espectrograma mel de 128 bins con mascara de atencion.
- Transcripcion con prefill de contexto de 512 tokens y generacion de hasta 96 tokens nuevos en el ejemplo del runtime.
- Ejecucion de bajo nivel en NPU DEEPX DX-M1 mediante API C++ (dx-open-runtime, dxm1-open 3.0.0).
- Empalme de embeddings de audio en el decoder de texto mediante token identificador 151676.
- No se documentan capacidades de tool calling, agentes, vision ni modo thinking en la informacion proporcionada.

## Casos de uso

- Transcripcion en dispositivos de borde: ejecutar ASR en una placa NPU DX-M1 M.2 (PCIe Gen3 x4) sin GPU, con 1.156 GiB residentes y latencia extremo a extremo de 1.891 ms para una muestra de 11.065 s (RTF 0.171).
- Subtitulado offline en sectores sin conectividad: procesar audio localmente con un factor de tiempo real de 0.171 en el hardware de referencia, permitiendo subtitulos sobre el audio en tiempo real.
- Integracion en sistemas embebidos de bajo consumo: usar el paquete DXNN con dx-open-runtime en dispositivos con NPU DX-M1 cuando la memoria y el consumo termico impiden una GPU.
- Validacion de pipelines de cuantizacion: emplear los grafos INT8 y las metricas de fidelidad (coseno 0.993 en audio, WER 0.00% en la muestra) como referencia para comparar cuantizaciones propias sobre el mismo modelo base.
- Pruebas de rendimiento ASR en NPU: usar los scripts C++ de ejemplo y los benchmarks proporcionados para medir TTFT y throughput en el propio hardware (35.47 tokens/s en decoder en la referencia).
- Investigacion en despliegue de transformers sobre NPU: reutilizar el esquema de 319 grafos y el flujo de empalme de embeddings para portar otros modelos ASR o decoders Qwen3.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en una tarjeta DEEPX DX-M1 M.2 (PCIe Gen3 x4, firmware 2.7.6, host Ryzen 5 9600X, dxm1-open 3.0.0), mediana de 10 ejecuciones sobre una muestra de LibriSpeech test-clean de 11.065 s (144 tokens de audio, 36 tokens de salida):

| Metrica | Valor |
| --- | ---: |
| Memoria residente DX-M1 | 1.156 GiB (0.181 audio + 0.975 texto) |
| Latencia encoder de audio (11.065 s) | 351.85 ms (RTF 0.0318) |
| TTFT decoder de texto | 522.61 ms |
| Velocidad de decodificacion | 35.47 tokens/s |
| Latencia extremo a extremo | 1,891.62 ms (RTF 0.1710) |
| Coseno del encoder de audio vs FP32 | 0.993000 |
| WER frente a FP32 y transcripcion de referencia | 0.00% (36/36 tokens exactos) |

No se han publicado resultados de benchmarks comparativos frente a otros modelos en la informacion disponible.

## Requisitos de hardware

- NPU DEEPX DX-M1 en tarjeta M.2 con PCIe Gen3 x4 y firmware 2.7.6 como plataforma objetivo.
- Memoria residente en NPU: 1.156 GiB (dentro de los recursos de la tarjeta DX-M1).
- Host de prueba: Ryzen 5 9600X con runtime dxm1-open 3.0.0 y dx-open-runtime (etiqueta cpp-runtime-3.2.2).
- No es compatible con GPU consumer (RTX 4090, etc.) ni con CUDA; el formato DXNN v9 es especifico de la NPU DX-M1.
- Despliegue mediante compilacion de qwen3_asr_enc.cpp y dxm1_new_rt.cpp con g++ -O3 -std=c++20 -march=native -fopenmp contra dx-open-runtime.
- No se dispone de datos de vLLM, llama.cpp u Ollama para este paquete; no aplica al formato DXNN.
- Latencia y throughput estimados: encoder 351.85 ms para 11.065 s de audio; decoder 35.47 tokens/s y TTFT 522.61 ms; total 1,891.62 ms en la muestra de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Licencia | Plataforma | Datos de rendimiento |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-ASR-0.6B-DX-M1 | 0.6B | DXNN v9 INT8 | Apache 2.0 | NPU DX-M1 | RTF 0.171 en 11.065 s |
| Qwen/Qwen3-ASR-0.6B (base FP32) | 0.6B | safetensors (base) | Apache 2.0 | GPU/CPU | no disponible en la informacion |
| Otros ASR de 0.6B-1B comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El paquete esta acoplado al hardware DEEPX DX-M1 y al runtime dx-open-runtime; no se puede ejecutar en GPU ni en CPU de proposito general sin recompilar ni reconvertir.
- La evaluacion publicada se reduce a una muestra de 11.065 s y 36 tokens; el WER de 0.00% no es representativo del rendimiento general en dominios ruidosos o acentos.
- No se especifican idiomas soportados en la informacion proporcionada; la validacion se hizo con LibriSpeech en ingles, por lo que el comportamiento en castellano no esta verificado.
- El modelo base presenta riesgo de alucinacion tipico en ASR sobre audio ruidoso o fuera de distribucion; no se documentan mecanismos de mitigacion en el paquete cuantizado.
- La cuantizacion INT8 a 1.156 GiB puede degradar casos límite no representados en la prueba (muestra corta, tokens exactos).
- La ventana de contexto en los ejemplos es de 512 tokens de prefill; audios mas largos deben segmentarse.
- La licencia Apache 2.0 del modelo base se mantiene en el paquete; el proyecto es independiente y no esta afiliado ni respaldado por DEEPX Co., Ltd.
- Las marcas DEEPX y DX-M1 pertenecen a sus titulares; el paquete no debe presentarse como producto oficial de DEEPX.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-ASR-0.6B-DX-M1
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B/tree/5eb144179a02acc5e5ba31e748d22b0cf3e303b0
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-asr-0.6b-deepx/
- Repositorio dx-open-suite: https://github.com/XylolabsInc/dx-open-suite
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Benchmarks entre NPU: https://github.com/XylolabsInc/npu-benchmarks
