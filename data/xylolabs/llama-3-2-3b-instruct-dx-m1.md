# Xylolabs/Llama-3.2-3B-Instruct-DX-M1

## Resumen

Llama-3.2-3B-Instruct-DX-M1 es un empaquetado cuantizado a INT8 del modelo meta-llama/Llama-3.2-3B-Instruct, preparado por Xylolabs para ejecutarse sobre la NPU DEEPX DX-M1 (formato M.2) mediante el runtime abierto dx-open-runtime y el formato de grafos DXNN v9. No es un modelo nuevo: reutiliza los pesos del Llama 3.2 3B Instruct de Meta (commit `0cb88a4f764b`) y los convierte en un paquete ejecutable para aceleración en el borde.

El interés practico reside en que permite desplegar un modelo instructivo de 3.000 millones de parametros en un acelerador de bajo consumo (NPU DX-M1) con un footprint de 3,00 GiB en decodificacion y 5,64 GiB con prefill de secuencia 16, manteniendo una fidelidad alta respecto al modelo original (KL en WikiText-2 de 0,03548, equivalente al 92,9% de la distribucion original, y KL de chat de 0,01206, 97,5%).

El modelo hereda la licencia Llama 3.2 Community License y la politica de uso aceptable de Meta. La relevancia actual esta en la tendencia a llevar LLMs de 3B a NPUs dedicadas para inferencia local en dispositivos empotrados, con latencias controladas y sin depender de GPU de escritorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), empaquetado como grafo DXNN v9 |
| Parametros totales | Aproximadamente 3.000 millones (base Llama-3.2-3B-Instruct) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de uso emplea `--ctx 512`) |
| Tipos de cuantizacion | INT8 (unica cuantizacion publicada en este repositorio) |
| Idiomas soportados | No disponibles en la informacion proporcionada (heredados del modelo base) |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | Paquete DXNN v9 (directorio `pack` y `graphs`), no safetensors ni GGUF |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only denso con atencion causal, normalizacion RMSNorm y capas MLP con activacion SwiGLU. El repositorio no incluye detalles de entrenamiento propio; los pesos provienen del checkpoint oficial de Meta (`0cb88a4f764b`) y se han transformado a un grafo DXNN v9 cuantizado a INT8 para la NPU DX-M1.

La innovacion tecnica del paquete es el pipeline de conversion y ejecucion: el modelo se distribuye como grafo compilado (`graphs`) mas un `pack` de pesos, con un directorio adicional `prefill_s16` para prefill de secuencia 16. El runtime `dx_open_llm` (Rust, compilado con Cargo) ejecuta inferencia sobre la NPU con soporte para `--fast` y `--fast-math`, y el repositorio de herramientas asociado es `tensix-bfp-gptq`, lo que sugiere un flujo de cuantizacion basado en GPTQ con representacion BFP (block floating point) antes del empaquetado final.

No se dispone en la informacion proporcionada de datos sobre numero de tokens de entrenamiento, composicion del dataset, ni si el modelo base empleo RLHF o DPO; esos detalles corresponden a la model card original de meta-llama/Llama-3.2-3B-Instruct.

## Capacidades

- Generacion de texto instructiva y conversacional, heredada del modelo base Llama 3.2 3B Instruct.
- Razonamiento de proposito general y respuesta a instrucciones en formato chat.
- Generacion de codigo y tareas de programacion basicas propias de un modelo de 3B.
- Capacidades multilingues heredadas del modelo base (no se detallan idiomas concretos en la informacion disponible).
- Inferencia en el borde sobre NPU DEEPX DX-M1 con cuantizacion INT8.
- Soporte de prefill optimizado para secuencias de 16 tokens (`prefill_s16`).
- No se documenta soporte de tool calling, function calling, agentes, vision ni modo de razonamiento extendido en la informacion proporcionada.

## Casos de uso

- Asistentes conversacionales en dispositivo: el modelo puede gestionar dialogos multi-turno en un dispositivo empotrado con NPU DX-M1, con un footprint de 3,00 GiB en decodificacion y 10,05 tok/s, adecuado para interfaces de voz o texto en local sin conexion a la nube.
- Automatizacion de atencion al cliente en el borde: despliegue en kioscos o terminales con NPU que necesitan respuestas generativas sin enviar datos a servidores externos, aprovechando la licencia Llama 3.2 para uso comercial bajo sus terminos.
- Generacion de texto en sistemas industriales o de automatizacion: resumen de registros, generacion de informes cortos y clasificacion de incidencias en entornos con restricciones de conectividad, donde una NPU de bajo consumo es preferible a una GPU.
- Prototipado de aplicaciones de IA en el borde: uso del paquete DXNN junto con `dx-open-suite` para validar pipelines de inferencia INT8 antes de portar modelos mayores a la misma plataforma.
- Educacion e investigacion en hardware de IA: el repositorio sirve como referencia reproducible de cuantizacion INT8 y empaquetado DXNN v9 para estudiar el impacto de la cuantizacion (KL de 0,03548 en WikiText-2 y 0,01206 en chat).
- Evaluacion comparativa de NPUs: el benchmark publicado (TTFT de 1080,8 ms, 99,49 ms/token, acierto 24/33) permite comparar la DX-M1 frente a otras plataformas de inferencia en el borde.
- Despliegue de chat local en hardware dedicado: con `--ctx 512` y `--max-new 128` en el ejemplo oficial, es viable para respuestas cortas en asistentes de dispositivo.

## Benchmarks y rendimiento

Datos publicados en la model card para DEEPX DX-M1 M.2 (`dx_open_llm`, `dxm1-open 3.2.2`, 128-in / 128-out greedy, mediana de 10 ejecuciones):

| Metrica | Valor |
|---|---|
| Footprint (decodificacion) | 3,00 GiB |
| Footprint con prefill S=16 | 5,64 GiB |
| TTFT | 1080,8 ms |
| Velocidad de decodificacion | 10,05 tok/s (99,49 ms/tok) |
| KL WikiText-2 | 0,03548 (92,9%) |
| KL Chat | 0,01206 (97,5%) |
| Answer check | 24/33 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/espacio de memoria: 3,00 GiB para decodificacion y 5,64 GiB con prefill S=16, segun el benchmark del autor.
- Acelerador objetivo: NPU DEEPX DX-M1 en formato M.2; no se documenta ejecucion en GPU convencional.
- GPU recomendadas: no aplica; el paquete DXNN v9 esta compilado para DX-M1.
- Compatibilidad con GPU de consumo: no disponible; el runtime `dx_open_llm` y los grafos DXNN estan orientados a la NPU DEEPX.
- Opciones de despliegue: `dx-open-runtime` (binario `dx_open_llm` compilado con Cargo) y `dx-open-suite`; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 1080,8 ms y 10,05 tok/s en decodificacion sobre DX-M1 M.2 con configuracion greedy 128-in/128-out.
- Tamano del repositorio: 8,3 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Plataforma |
|---|---|---|---|---|---|
| Llama-3.2-3B-Instruct-DX-M1 (este) | ~3B | No disponible | DXNN v9 INT8 | Llama 3.2 Community | NPU DEEPX DX-M1 |
| meta-llama/Llama-3.2-3B-Instruct | ~3B | No disponible en la informacion | safetensors (BF16) | Llama 3.2 Community | GPU/CPU generica |
| Otros empaquetados Llama 3.2 3B para edge (p. ej. GGUF INT8/INT4) | ~3B | No disponible | GGUF | Llama 3.2 Community | CPU/GPU de consumo |

La comparativa se limita al modelo base y a empaquetados genericos, ya que no se proporcionan datos de otros modelos especificos para DX-M1. La diferencia clave frente al checkpoint original es el formato y la plataforma: este paquete solo es ejecutable en DX-M1, mientras que el checkpoint de Meta es portable a GPU y CPU.

## Limitaciones y advertencias

- La cuantizacion INT8 introduce una perdida de fidelidad medible: KL de 0,03548 en WikiText-2 (92,9%) y 0,01206 en chat (97,5%); puede degradar tareas sensibles a precision.
- El answer check es 24/33, lo que indica que aproximadamente un 27% de las respuestas evaluadas no superan la comprobacion del autor.
- El paquete esta acoplado a la NPU DEEPX DX-M1 y al runtime `dx-open-runtime`; no es portable a GPU ni a otros aceleradores sin reconversion.
- El repositorio no documenta la longitud de contexto soportada; el ejemplo oficial usa `--ctx 512`, por lo que contextos largos no estan garantizados.
- No se detallan los idiomas soportados en la informacion proporcionada; conviene verificar el comportamiento multilingue del modelo base.
- La licencia Llama 3.2 Community License impone restricciones de uso (politica de uso aceptable de Meta) y requisitos de atribucion; el uso comercial esta permitido bajo esos terminos, pero debe revisarse la politica completa.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni respaldada por DEEPX Co., Ltd.; DEEPX y DX-M1 son marcas de DEEPX.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion ni validacion externa.
- Riesgo de alucinacion propio de un modelo de 3B, agravado por la cuantizacion; no se recomienda para tareas de alta precision sin verificacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-3B-Instruct-DX-M1
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct/tree/0cb88a4f764b7a12671c53f0838cd831a0843b95
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/llama-3.2-3b-instruct-deepx/
- Suite de herramientas: https://github.com/XylolabsInc/dx-open-suite
- Runtime: https://github.com/XylolabsInc/dx-open-runtime
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Politica de uso aceptable de Llama 3.2: https://www.llama.com/llama3_2/use-policy
