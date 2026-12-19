# Xylolabs/kanana-1.5-2.1b-instruct-2505-DEEPX

## Resumen

kanana-1.5-2.1b-instruct-2505-DEEPX es un paquete de grafos DXNN v9 de 8 bits preparado por Xylolabs para ejecutar el modelo kakaocorp/kanana-1.5-2.1b-instruct-2505 sobre la NPU DEEPX DX-M1. No es un modelo nuevo: es una cuantizacion y compilacion del modelo instruct de Kakao Corp (2.100 millones de parametros, familia Kanana 1.5) orientada a inferencia en hardware de borde con el runtime dx-open-runtime.

El interes practico esta en el despliegue: los 49 grafos (l00_qkv, 32 bloques transformer fusionados y 16 shards de LM-head) permanecen residentes en 1,96 GiB de DRAM de la NPU sin intercambio de bancos, con una carga de 1,34-1,40 s. Sobre una tarjeta DX-M1 M.2 (PCIe 3.0 x4) mide 16,59 tok/s en decodificacion con KV en FP32.

El modelo base esta especializado en coreano e ingles, con mejoras en codigo, matematicas y function calling respecto a la version anterior, y soporte nativo de 32K tokens ampliable a 128K con YaRN. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (32 bloques, segun los grafos compilados); detalles internos del modelo base no disponibles |
| Parametros totales | 2.1B |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 32K nativo; hasta 128K con YaRN |
| Tipos de cuantizacion | 8 bits DXNN v9 (grafos compilados para NPU); KV cache en FP32 o int8 |
| Idiomas soportados | Coreano e ingles (segun los tags y los benchmarks EN/KO) |
| Licencia | Apache 2.0 |
| Formato de pesos | Grafos DXNN v9 (libreria dxrt) + pack/tokenizer.json; no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base kanana-1.5-2.1b-instruct-2505 pertenece a la familia Kanana 1.5 de Kakao Corp, publicada en mayo de 2025 junto con un informe tecnico (arXiv:2502.18934). La version 1.5 introduce mejoras sustanciales en codigo, matematicas y function calling sobre la generacion anterior, y un proceso de post-entrenamiento refinado para conversacion. La model card del modelo base indica que ni los datos de pre-entrenamiento ni los de post-entrenamiento incluyen datos de usuarios de Kakao. No se dispone del numero de tokens de entrenamiento ni de la composicion del dataset en la informacion proporcionada.

La variante DEEPX no reentrena el modelo: lo cuantiza a 8 bits y lo compila a grafos DXNN v9 ejecutables en la NPU DX-M1. La compilacion divide el modelo en 49 grafos (l00_qkv, 32 bloques transformer fusionados y 16 shards de LM-head) que caben simultaneamente en 1,96 GiB de DRAM de la NPU, evitando swaps de bancos. El runtime dx-open-runtime ofrece tres modos de decodificacion: `--fast --spin-us 2000` con KV en FP32, `--async-reap` bit-exacto frente a KV FP32, y `--kv-dtype int8`.

## Capacidades

- Generacion de texto conversacional en coreano e ingles con plantilla de chat propia (pack/tokenizer.json).
- Razonamiento, codigo y matematicas mejorados respecto a Kanana 1.0, segun la model card del modelo base.
- Function calling / tool calling, destacado como una de las mejoras principales de Kanana 1.5.
- Contexto largo: 32K tokens nativos y hasta 128K con YaRN, adecuado para documentos extensos y conversaciones multi-turno largas.
- Ejecucion en NPU de borde (DEEPX DX-M1) con todos los grafos residentes en memoria, sin intercambio de bancos.
- No se mencionan capacidades de vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion disponible.

## Casos de uso

- Asistentes conversacionales en coreano en dispositivos de borde: el modelo puede gestionar conversaciones multi-turno con hasta 32K tokens de contexto ejecutandose integramente en una NPU DX-M1, sin GPU ni conexion a la nube.
- Procesamiento de documentos largos en local: con la extension YaRN hasta 128K tokens, es adecuado para resumir o extraer informacion de contratos, informes o expedientes en entornos con requisitos de privacidad.
- Automatizacion con function calling en sistemas embebidos: la mejora en tool calling de Kanana 1.5 permite integrar el modelo en flujos de automatizacion (consulta de APIs, control de dispositivos) donde la latencia de red no es aceptable.
- Generacion y asistencia de codigo en estaciones de trabajo sin GPU: con 16,59 tok/s en DX-M1, puede usarse para autocompletado o explicacion de fragmentos en entornos con restricciones de hardware.
- Tutoria o resolucion de problemas matematicos en aplicaciones educativas coreanas, aprovechando el entrenamiento reforzado en matematicas de la version 1.5.
- Clasificacion y extraccion de informacion en pipelines de borde: el modelo cabe en 1,96 GiB de DRAM de NPU y se carga en 1,34-1,40 s, lo que permite arranques frecuentes en dispositivos con ciclos de encendido.
- Evaluacion de calidad de cuantizacion en produccion: los modos KV FP32, async-reap e int8 permiten comparar precision y velocidad en el mismo hardware (16,50-16,77 tok/s).

## Benchmarks y rendimiento

Rendimiento del paquete DEEPX medido en una tarjeta DX-M1 M.2 (PCIe 3.0 x4) con host Ryzen 5 9600X, prompt de 128 tokens de WikiText-2 y 128 tokens greedy, mediana de 3 ejecuciones en placa fria a 59-70 C. La precision se mide frente a PyTorch FP32.

| Metrica | Valor |
|---|---|
| Decodificacion (`--fast --spin-us 2000`, KV FP32) | 16,59 tok/s (60,3 ms/tok) |
| Decodificacion (`--async-reap`, bit-exacto vs KV FP32) | 16,50 tok/s (60,6 ms/tok) |
| Decodificacion (`--kv-dtype int8`) | 16,77 tok/s (59,6 ms/tok) |
| Huella en NPU | 1,96 GiB (49 grafos, carga de 1,34-1,40 s) |
| KL / coseno / top-1 en silicio real (8 prompts) | 0,0041 / 0,9983 / 8/8 |
| Comprobacion de respuestas en silicio real (33 items, EN/KO) | 27/33 (FP32: 28/33; 1 mejora, 2 cambios de margen estrecho) |
| KL en WikiText-2 fuera de dispositivo (512 tokens) | 0,0169 (top-1 94,9 %, top-5 100,0 %) |

La model card del modelo base incluye una tabla de evaluacion (MMLU, KMMLU, HAERAE, HumanEval, MBPP) que aparece truncada en la informacion disponible, por lo que no se recogen sus cifras.

## Requisitos de hardware

- NPU DEEPX DX-M1: requisito principal; el paquete ocupa 1,96 GiB de DRAM de la NPU con los 49 grafos residentes.
- Host Linux con driver dxm1-open y runtime dx-open-runtime (commit d4af7ab3 o posterior), compilado con Cargo.
- Interfaz PCIe 3.0 x4 en el caso medido (tarjeta M.2); no se especifican otros formatos de placa.
- No es ejecutable en GPU consumer (RTX 4090, etc.) ni mediante vLLM, llama.cpp, Ollama o TGI: el formato es de grafos DXNN v9 para dxrt, no safetensors ni GGUF.
- Latencia y throughput medidos: 60,3 ms/token (16,59 tok/s) en decodificacion; carga de grafos en 1,34-1,40 s.
- Consumo y temperatura: ejecuciones medidas a 59-70 C en placa; no se publica consumo energetico.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kanana-1.5-2.1b-instruct-2505-DEEPX | 2.1B | 32K (128K con YaRN) | Grafos DXNN v9 para NPU DX-M1 | Apache 2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| kakaocorp/kanana-1.5-2.1b-instruct-2505 | 2.1B | 32K (128K con YaRN) | Pesos originales del modelo base | Apache 2.0 | Hugging Face (modelo base oficial) |
| kanana-nano-2.1b (generacion anterior) | 2.1B | no disponible | Pesos originales | Apache 2.0 | Hugging Face (coleccion kakaocorp) |

La comparativa con alternativas de otros fabricantes en el mismo rango de 2B no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Es un artefacto de despliegue, no un modelo autonomo: requiere el runtime dx-open-runtime, el driver dxm1-open y hardware DEEPX DX-M1; no funciona en GPU ni CPU convencionales.
- La cuantizacion a 8 bits introduce degradacion menor pero medible: 27/33 frente a 28/33 en la comprobacion de respuestas en silicio real, con 2 cambios de margen estrecho.
- El soporte linguistico se limita a coreano e ingles segun la informacion disponible; el rendimiento en castellano no esta evaluado.
- Riesgo de alucinacion propio de un modelo de 2.1B: no se han publicado tasas de alucinacion especificas.
- El contexto maximo de 128K requiere activar YaRN; el contexto nativo es de 32K.
- La licencia Apache 2.0 permite uso comercial, pero el proyecto es una iniciativa comunitaria independiente no afiliada ni respaldada por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas registradas de DEEPX.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado en diciembre de 2026; se recomienda validar la reproducibilidad de los benchmarks antes de adoptarlo en produccion.
- La tabla de benchmarks del modelo base en la model card aparece truncada en la informacion disponible; no se pueden verificar sus cifras desde esta ficha.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/kanana-1.5-2.1b-instruct-2505-DEEPX
- Modelo base: https://huggingface.co/kakaocorp/kanana-1.5-2.1b-instruct-2505 (revision 7df4bc35ccd610e451809d7106e1c3cf82bfd44c)
- Runtime dx-open-runtime: https://github.com/XylolabsInc/dx-open-runtime (commit d4af7ab3)
- Driver dxm1-open: https://github.com/XylolabsInc/dx-open-driver
- Repositorio tensix-bfp-gptq (assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- Informe tecnico Kanana 1.5: https://arxiv.org/abs/2502.18934
- Blog de Kanana 1.5: https://tech.kakao.com/posts/707
- Blog Kanana Nano: https://tech.kakao.com/posts/682
- Blog de pre-entrenamiento de Kanana: https://tech.kakao.com/posts/661
- Blog de post-entrenamiento de Kanana: https://tech.kakao.com/posts/662
- Presentacion en video: https://youtu.be/HTBl142x9GI
- Coleccion de modelos Kanana 1.5: https://kko.kakao.com/kananallm
- Coleccion Kanana Nano 2.1B: https://huggingface.co/collections/kakaocorp/kanana-nano-21b-67a326cda1c449c8d4172259
