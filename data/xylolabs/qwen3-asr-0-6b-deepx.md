# Xylolabs/Qwen3-ASR-0.6B-DEEPX

## Resumen

Xylolabs/Qwen3-ASR-0.6B-DEEPX es un paquete de pesos cuantizados en INT8 del modelo de reconocimiento automático del habla Qwen/Qwen3-ASR-0.6B, empaquetado en formato DXNN v9 para ejecutarse sobre la NPU DEEPX DX-M1 mediante dx-open-runtime. Lo publica Xylolabs, un proyecto comunitario independiente no afiliado a DEEPX Co., Ltd. El modelo resuelve la transcripcion de audio a texto en el borde (edge), con una huella de 1.156 GiB residentes en la NPU y un factor de tiempo real de 0.1710 en la transcripcion extremo a extremo.

El paquete cubre tanto el codificador de audio (Conv2d/Transformer) como el decodificador de texto Qwen3, repartidos en 319 grafos de NPU. Es relevante ahora porque demuestra que un modelo ASR de 0.6B parametros puede ejecutarse cuantizado a INT8 en hardware de borde con WER del 0.00% frente a la referencia FP32 en la muestra medida, manteniendo cotas de latencia sub-2 s para audios de 11 segundos.

El modelo esta pensado para despliegues en dispositivos con NPU DX-M1 (tarjetas M.2 PCIe Gen3 x4) y no para inferencia generica en GPU; la libreria asociada es dxrt y la licencia heredada del modelo base es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de audio Conv2d/Transformer + decodificador de texto Qwen3, empaquetado en 319 grafos NPU DXNN v9 |
| Parametros totales | 0.6B (segun nombre del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 512 tokens (ctx usado en el ejemplo de ejecucion prefill); audios de hasta 30 s; no disponible el maximo oficial |
| Tipos de cuantizacion | INT8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | DXNN v9 (packs audio_pack y text_pack, con audio_graphs y text_graphs) para dx-open-runtime |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base Qwen/Qwen3-ASR-0.6B: un codificador de audio con capas Conv2d y bloques Transformer que consume log-mel de 16 kHz mono hasta 30 s, seguido de un decodificador de texto Qwen3. El paquete DEEPX no cambia la arquitectura, solo la cuantiza a INT8 y la compila en 319 grafos DXNN v9 para la NPU DX-M1. El ejemplo de ejecucion usa prefill con contexto 512 y hasta 96 tokens nuevos; la entrada al decodificador se realiza mediante embeddings de audio con un token de empalme (151676).

No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO, ya que la model card solo documenta la conversion y el rendimiento en la NPU. La innovacion tecnica destacable es el particionado completo (codificador y decodificador) en grafos de NPU con una residencia de 1.156 GiB (0.181 GiB audio + 0.975 GiB texto) y una precision INT8 verificada con coseno 0.993 frente a FP32 en el codificador de audio.

## Capacidades

- Reconocimiento automatico del habla (ASR): transcripcion de audio mono de 16 kHz y hasta 30 s.
- Ejecucion de extremo a extremo en NPU DX-M1, incluyendo preprocesado de log-mel y prompt mediante prep.py.
- Decodificacion generativa de la transcripcion con el decodificador Qwen3 (hasta 96 tokens nuevos en el ejemplo).
- Control de tokens de audio y tokens de salida: en la prueba de 11.065 s se generan 144 tokens de audio y 36 tokens de texto.
- No se documentan capacidades de vision, tool calling, agentes ni modo thinking en la informacion disponible.
- Capacidades multilingues: no disponible.

## Casos de uso

- Transcripcion en dispositivos de borde con NPU DX-M1: el modelo procesa audios de hasta 30 s con un factor de tiempo real de 0.1710, adecuado para dispositivos de bajo consumo que graban clips cortos y necesitan transcripcion local sin nube.
- Subtitulado de clips cortos en sistemas embebidos: la latencia de 1,891.62 ms para 11.065 s de audio permite generar subtitulos casi en tiempo real sobre hardware dedicado.
- Asistentes de voz locales: el codificador de audio tarda 351.85 ms para un audio de 11 s (RTF 0.0318), lo que deja margen para ejecutar deteccion de intencion o comandos tras la transcripcion con el mismo decodificador Qwen3.
- Procesado por lotes en kioscos o terminales industriales: el pipeline en C++ con dx_open_rt y los packs DXNN permiten desplegar transcripcion sin dependencia de GPU ni servicios externos.
- Filtrado y archivado de audio en camaras o sensores industriales: la transcripcion se puede ejecutar en el propio nodo con 1.156 GiB de memoria residente en NPU, evitando enviar audio a un servidor.
- Integracion en aplicaciones de accesibilidad: reconocimiento de voz para personas con movilidad reducida en dispositivos con DX-M1, con la garantia de una precision verificada frente a FP32 (WER 0.00% en la muestra medida).

## Benchmarks y rendimiento

Medidos en una tarjeta DEEPX DX-M1 M.2 (PCIe Gen3 x4, firmware 2.7.6, host Ryzen 5 9600X) con dxm1-open 3.0.0, mediana de 10 ejecuciones sobre una locucion de LibriSpeech test-clean de 11.065 s (144 tokens de audio, 36 tokens de salida):

| Metrica | Valor |
|---|---:|
| Memoria residente en DX-M1 | 1.156 GiB (0.181 GiB audio + 0.975 GiB texto) |
| Latencia del codificador de audio (11.065 s) | 351.85 ms (RTF 0.0318) |
| TTFT / velocidad de decodificacion de texto | 522.61 ms / 35.47 tokens por segundo |
| Latencia de transcripcion extremo a extremo | 1,891.62 ms (RTF 0.1710) |
| Coseno del codificador de audio frente a FP32 | 0.993000 |
| WER frente a FP32 y transcripcion de referencia | 0.00% (36/36 tokens exactos) |

Los datos completos de tiempos y WER sobre 5 clips estan en el archivo BENCHMARKS.md del repositorio, y los datos cruzados entre NPU en el repositorio npu-benchmarks de Xylolabs.

## Requisitos de hardware

- NPU objetivo: DEEPX DX-M1 (tarjeta M.2, PCIe Gen3 x4), firmware 2.7.6 probado; memoria residente 1.156 GiB.
- No esta disenado para inferencia en GPU; los requisitos de VRAM no disponibles.
- Cabida en GPU de consumo: no disponible; el paquete es especifico de DXNN v9/DX-M1.
- Opciones de despliegue: dx-open-runtime (checkout cpp-runtime-3.2.2), binarios qwen3_asr_enc y dxm1_new_rt compilados con g++ -O3 -std=c++20 -march=native -fopenmp, y prep.py con transformers 5.22.2 y soundfile.
- Latencia y throughput medidos en DX-M1: 35.47 tokens/s de decodificacion de texto y RTF extremo a extremo 0.1710 en audio de 11.065 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Formato / hardware | Licencia |
|---|---|---|---|---|
| Qwen3-ASR-0.6B-DEEPX (este) | 0.6B | Audio hasta 30 s; ctx de ejemplo 512 | DXNN v9 INT8 para DX-M1 | Apache 2.0 |
| Qwen/Qwen3-ASR-0.6B (base) | 0.6B | no disponible | Pesos Transformers (formato no detallado) | Apache 2.0 |
| Otras alternativas ASR de 0.6B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de alternativas comparables en la informacion proporcionada; la unica comparativa disponible es frente al modelo base en FP32, con coseno 0.993 y WER 0.00% en el clip medido.

## Limitaciones y advertencias

- Solo ejecuta sobre DEEPX DX-M1 mediante dx-open-runtime y DXNN v9; no es portable a vLLM, llama.cpp, Ollama, TGI ni GPU estandar sin reconversion.
- La cuantizacion INT8 introduce una perdida de fidelidad en el codificador de audio (coseno 0.993 frente a FP32); no se documenta el impacto en audios mas largos o con ruido.
- La model card no documenta idiomas soportados, sesgos ni riesgo de alucinacion; estos extremos no disponibles.
- El ejemplo de ejecucion fija contexto de 512 tokens y hasta 96 tokens nuevos, lo que limita transcripciones o prompts mas largos sin ajuste.
- El preprocesado prep.py procesa audios mono de 16 kHz de hasta 30 s; audios mas largos requieren troceado manual.
- Es un proyecto comunitario independiente no afiliado ni patrocinado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas de DEEPX.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el fichero NOTICE del repositorio debe respetarse.
- No se han publicado datos de benchmarks en escenarios distintos a la muestra de LibriSpeech test-clean descrita.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-ASR-0.6B-DEEPX
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B/tree/5eb144179a02acc5e5ba31e748d22b0cf3e303b0
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-asr-0.6b-deepx/
- Suite y runtime: https://github.com/XylolabsInc/dx-open-suite
- Runtime: https://github.com/XylolabsInc/dx-open-runtime
- Repositorio de benchmarks cruzados de NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio de tensix-bfp-gptq (assets e iconos): https://github.com/XylolabsInc/tensix-bfp-gptq
