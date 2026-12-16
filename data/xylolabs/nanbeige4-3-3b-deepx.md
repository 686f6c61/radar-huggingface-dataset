# Xylolabs/Nanbeige4.3-3B-DEEPX

## Resumen

Nanbeige4.3-3B-DEEPX es un empaquetado en formato DXNN v9, cuantizado a INT8, del modelo base Nanbeige/Nanbeige4.3-3B, publicado por Xylolabs. Su objetivo es ejecutar el modelo integramente sobre aceleradores NPU DEEPX DX-M1 (tarjetas M.2) mediante el runtime abierto dx-open-runtime, sin depender de GPU ni de CPU para las capas del transformer. El pack ocupa 4,7 GB en el repositorio y reside en 3,421 GiB de memoria del NPU durante la inferencia.

El modelo subyacente es un transformer con arquitectura "looped": dispone de 22 capas unicas que se ejecutan dos veces, dando 44 capas efectivas, y una cabeza LM no atada (untied) dividida en 21 shards. Todo ello, incluidas las 21 particiones de la cabeza LM, se ejecuta en el NPU. La cuantizacion a INT8 se valida frente a FP32 con metricas de fidelidad (KL y top-1) y con una comprobacion de respuestas greedy.

Es relevante porque demuestra que un modelo de 3B de parametros con arquitectura no convencional (looped transformer) puede desplegarse en hardware de borde especializado (NPU DX-M1) con calidad cercana a la referencia en BF16 (31/33 frente a 32/33 en la prueba de 33 items). El proyecto es una iniciativa comunitaria independiente, no afiliada a DEEPX Co., Ltd.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer: 22 capas unicas ejecutadas 2 veces (44 capas efectivas), cabeza LM no atada en 21 shards |
| Parametros totales | 3B (modelo base Nanbeige4.3-3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | No especificada en la model card; el ejemplo de uso emplea --ctx 1024 |
| Tipos de cuantizacion | INT8 (formato DXNN v9) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | DXNN v9 (pack + graphs) para runtime dx-open-runtime; tokenizer en pack/tokenizer.json |

## Arquitectura y entrenamiento

La arquitectura es un transformer con pesos compartidos entre iteraciones ("looped transformer"): 22 capas unicas que se aplican dos veces para producir 44 capas efectivas, lo que reduce el numero de parametros unicos sin reducir la profundidad computacional. La cabeza LM no esta atada a los embeddings y se particiona en 21 shards, todos ellos ejecutados en el NPU DX-M1. El pack se genera como grafo DXNN v9 y se ejecuta con el runtime dx-open-runtime (version dxm1-open 3.0.0).

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO en el modelo base. La cuantizacion a INT8 se valida mediante metricas de fidelidad frente a FP32: KL de 0,01291 y top-1 del 95,30% en WikiText-2 (4.088 filas), y KL de 0,00674 y top-1 del 94,94% en un conjunto de 8 prompts de chat (494 filas). La prueba de 33 items greedy con modo thinking activado obtiene 31/33 aciertos (frente a 32/33 en BF16).

## Capacidades

- Generacion de texto autoregresiva con decodificacion greedy (la benchmark usa 128 tokens de prompt y 128 tokens de salida greedy).
- Modo "thinking" (razonamiento extendido) disponible, segun la prueba de 33 items con thinking on.
- Ejecucion integra en NPU DX-M1: capas del transformer y cabeza LM (21 shards) residen y se ejecutan en el acelerador.
- Soporte de contexto configurable en tiempo de ejecucion (el ejemplo usa --ctx 1024 y --max-new 512).
- Inferencia por token IDs codificados con pack/tokenizer.json, lo que permite integrar el tokenizador en pipelines propios.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes multi-paso, vision ni audio.

## Casos de uso

- Despliegue en dispositivos de borde con NPU DEEPX DX-M1: el pack permite ejecutar un modelo de 3B en una tarjeta M.2 sin GPU, con 3,421 GiB de memoria residente en el NPU, adecuado para cajas industriales, kioscos o equipos embebidos con restricciones termicas y de consumo.
- Asistente local de texto en entornos sin conectividad: al ejecutarse integramente en el NPU y con un pack autocontenido (tokenizer incluido), permite generar respuestas en local sin depender de servicios en la nube.
- Evaluacion de arquitecturas looped transformer en hardware especializado: el pack sirve como referencia para medir el impacto de la cuantizacion INT8 frente a FP32/BF16 con metricas KL y top-1, util para investigadores que estudian compresion en NPUs.
- Prototipado de pipelines de inferencia C++: el repositorio incluye src/dxm1_new_rt.cpp y enlaza con dx-open-runtime, lo que facilita integrar el modelo en aplicaciones C++20 con OpenMP.
- Clasificacion y generacion de texto en flujos offline de documentacion tecnica: con contexto de 1024 tokens y modo thinking, puede resumir o responder preguntas sobre fragmentos cortos en entornos aislados.
- Benchmarking comparativo entre NPUs: el proyecto publica datos cruzados en npu-benchmarks, por lo que el pack sirve como carga de trabajo reproducible para comparar DX-M1 con otras NPUs.

## Benchmarks y rendimiento

Medidos en una tarjeta DEEPX DX-M1 M.2 (PCIe Gen3 x4, firmware 2.7.6, host Ryzen 5 9600X) con dxm1_new_rt sobre dxm1-open 3.0.0, prompt de 128 tokens y 128 tokens de salida greedy (mediana de 10 ejecuciones):

| Metrica | Valor |
|---|---:|
| Memoria residente en DX-M1 | 3,421 GiB |
| Velocidad de decodificacion (44 capas efectivas) | 4,28 tokens/s (233,49 ms TPOT) |
| WikiText-2 KL / top-1 vs FP32 (4.088 filas) | 0,01291 / 95,30% |
| Chat 8 prompts KL / top-1 vs FP32 (494 filas) | 0,00674 / 94,94% |
| Comprobacion greedy de 33 items (thinking on) | 31/33 (BF16: 32/33) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria residente en NPU: 3,421 GiB en DX-M1 (medido).
- Acelerador objetivo: DEEPX DX-M1 en formato M.2, con PCIe Gen3 x4 y firmware 2.7.6.
- Host de referencia: Ryzen 5 9600X; no se especifican requisitos minimos de CPU ni RAM del host.
- No cabe en GPU consumer: el pack es DXNN v9 y depende de dx-open-runtime, no de CUDA/ROCm.
- Opciones de despliegue: dx-open-runtime (dxm1-open 3.0.0) compilando src/dxm1_new_rt.cpp con g++ -O3 -std=c++20 -march=native -fopenmp. No se documentan soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 233,49 ms por token (TPOT) y 4,28 tokens/s en decodificacion sobre DX-M1.
- Tamano del repositorio: 4,7 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-DEEPX | 3B (22 capas unicas x2) | no especificado (ejemplo --ctx 1024) | 4,28 tokens/s en DX-M1; top-1 95,30% vs FP32 en WikiText-2 | Apache 2.0 | Hugging Face, runtime dx-open-runtime |
| Nanbeige/Nanbeige4.3-3B (base) | 3B | no disponible | Referencia BF16: 32/33 en prueba greedy de 33 items | Apache 2.0 | Hugging Face |
| Modelos de 3B en formato GGUF para CPU/GPU | ~3B | variable | no disponible en esta ficha | variable | llama.cpp, Ollama |

No se dispone de datos de otros modelos comparables en la informacion proporcionada; la comparativa con alternativas de la misma categoria (NPUs de borde) no esta disponible.

## Limitaciones y advertencias

- El pack es especifico para DEEPX DX-M1 y el runtime dx-open-runtime; no es portable a GPU ni a otros NPUs sin reconversion.
- La cuantizacion INT8 introduce una perdida medible: top-1 del 95,30% frente a FP32 en WikiText-2 y 31/33 frente a 32/33 en BF16 en la prueba greedy.
- Throughput bajo en decodificacion: 4,28 tokens/s, lo que limita su uso en aplicaciones interactivas de baja latencia.
- El contexto de ejemplo es de 1024 tokens; no se documenta la longitud maxima soportada, por lo que no debe asumirse un contexto largo.
- No se documentan idiomas soportados ni sesgos conocidos en la informacion disponible.
- Riesgo de alucinacion no cuantificado en la model card; al ser un modelo de 3B, debe validarse en produccion.
- La licencia Apache 2.0 proviene del modelo base; el pack incluye NOTICE con atribuciones que deben respetarse.
- Proyecto comunitario independiente, no afiliado ni respaldado por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas de DEEPX Co., Ltd.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Nanbeige4.3-3B-DEEPX
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B/tree/2840e39d4ab71e0b7fc34c9ee2b3acfcae134a12
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime
- Benchmarks del pack: BENCHMARKS.md (referenciado en la model card)
- Datos cruzados de NPUs: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio tensix-bfp-gptq (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
