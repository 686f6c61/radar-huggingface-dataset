# Xylolabs/SmolLM2-135M-Instruct-DEEPX

## Resumen

SmolLM2-135M-Instruct-DEEPX es un empaquetado INT8 en formato DXNN v9 del modelo SmolLM2-135M-Instruct de HuggingFaceTB, publicado por Xylolabs para ejecutarse sobre la NPU DEEPX DX-M1 mediante el runtime abierto dx-open-runtime. No se trata de un modelo nuevo, sino de una cuantizacion especifica para hardware edge: los 126 grafos de proyeccion y cabeza se ejecutan en la NPU, mientras que embeddings, normalizaciones, RoPE, atencion KV y muestreo se ejecutan en el host.

El modelo base es un transformer de 135 millones de parametros con licencia Apache-2.0, pensado para generacion de texto en dispositivos con recursos limitados. Esta variante ocupa aproximadamente 131,8 MiB en memoria residente de la DX-M1 y alcanza 63,69 tokens/s con decodificacion greedy en batch 1 sobre una tarjeta M.2 con PCIe Gen3 x4, lo que la hace relevante para despliegues de inferencia local en NPUs de bajo consumo.

La ficha se centra en el empaquetado DEEPX y en el modelo base subyacente; los datos no disponibles se indican explicitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base SmolLM2-135M-Instruct) |
| Parametros totales | 135 millones (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; el ejemplo de uso emplea `--ctx 1024` y el benchmark usa cache de 2048 tokens |
| Tipos de cuantizacion | INT8 (formato DXNN v9) |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | DXNN v9 (pack para dx-open-runtime); no se indica safetensors ni GGUF |
| Tamano del repositorio | 0,2 GB |
| Libreria | dxrt |
| Modelo base | HuggingFaceTB/SmolLM2-135M-Instruct (revision 12fd25f77366) |
| Hardware objetivo | NPU DEEPX DX-M1 |

## Arquitectura y entrenamiento

El modelo base SmolLM2-135M-Instruct es un transformer decoder-only de 135 millones de parametros. La informacion proporcionada no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO sobre el modelo base.

La innovacion de esta variante es el empaquetado para NPU: 126 grafos correspondientes a proyecciones y cabeza de salida se compilan a formato DXNN v9 y se ejecutan en la DX-M1, mientras que las operaciones restantes (embeddings, normas, RoPE, atencion KV y muestreo) permanecen en el host. El benchmark reporta una similitud coseno de logits frente a FP32 de 0,995979 en 49 posiciones, con 46 de 49 aciertos top-1, lo que cuantifica la degradacion introducida por la cuantizacion INT8.

## Capacidades

- Generacion de texto autoregresiva en ingles y otros idiomas del modelo base (los idiomas concretos no estan disponibles en la informacion proporcionada).
- Instrucciones conversacionales basicas, heredadas de la variante Instruct del modelo base.
- Ejecucion de inferencia en NPU DEEPX DX-M1 con el runtime dx-open-runtime.
- Decodificacion greedy en batch 1, segun el benchmark publicado.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Asistentes locales en dispositivos edge: el modelo cabe en 131,8 MiB de memoria residente de la DX-M1 y puede ejecutar generacion de texto en equipos con NPU de bajo consumo sin depender de la nube.
- Clasificacion y etiquetado de texto en tiempo real: con 63,69 tokens/s en decodificacion greedy, es adecuado para tareas de generacion corta y repetitiva en pipelines de procesamiento local.
- Prototipado de aplicaciones sobre DEEPX DX-M1: permite validar flujos de inferencia con dx-open-runtime antes de portar modelos mayores al mismo hardware.
- Generacion de respuestas en sistemas embebidos: su tamano reducido (135M parametros) facilita integrarlo en dispositivos con restricciones de memoria y energia.
- Filtrado y resumen de textos cortos en el borde: util en escenarios donde no es viable enviar datos a servidores externos por privacidad o latencia.
- Evaluacion comparativa de cuantizacion INT8 en NPU: el benchmark de similitud coseno frente a FP32 (0,995979) sirve para medir el impacto de la cuantizacion en tareas concretas.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en una tarjeta DX-M1 M.2 (PCIe Gen3 x4, firmware 2.7.6) con `dx_open_llm` sobre `dxm1-open 3.0.0`, batch 1, decodificacion greedy en 44 pasos, cache de 2048 tokens, excluyendo carga y prefill:

| Metrica | Valor |
|---|---|
| Velocidad de decodificacion | 63,69 tokens/s (15,701 ms) |
| Tiempo de firmware NPU | 4,641 ms |
| Memoria residente DX-M1 | 131,8 MiB (126 grafos) |
| Similitud coseno de logits vs FP32 | 0,995979 (46/49 top-1) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- NPU DEEPX DX-M1 (tarjeta M.2, PCIe Gen3 x4, firmware 2.7.6 en el benchmark).
- Memoria residente en la NPU: 131,8 MiB para los 126 grafos.
- El host ejecuta embeddings, normas, RoPE, atencion KV y muestreo; no se especifican requisitos minimos de CPU o RAM del host.
- Despliegue mediante dx-open-driver y dx-open-runtime (dx_open_llm), con el paquete descargado desde Hugging Face.
- No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido: 63,69 tokens/s en batch 1 con decodificacion greedy; la latencia por token es de 15,701 ms en el benchmark.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| SmolLM2-135M-Instruct-DEEPX | 135M | No disponible (ejemplo con 1024; benchmark con cache de 2048) | DXNN v9 INT8 | Apache-2.0 | NPU DEEPX DX-M1 |
| HuggingFaceTB/SmolLM2-135M-Instruct | 135M | No disponible en la informacion proporcionada | Safetensors (modelo base) | Apache-2.0 | GPU/CPU genericos |
| Otras variantes cuantizadas de SmolLM2-135M | 135M | No disponible | GGUF, otros | Apache-2.0 | CPU/GPU genericos |

La comparativa se limita al modelo base y a variantes del mismo; no se dispone de datos de rendimiento de alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo base tiene 135M parametros, por lo que su capacidad de razonamiento, conocimiento factual y seguimiento de instrucciones complejas es limitada en comparacion con modelos de mayor tamano.
- Riesgo de alucinacion inherente a modelos pequenos; no se han publicado evaluaciones de fidelidad en la informacion disponible.
- La cuantizacion INT8 introduce degradacion medible: 46 de 49 aciertos top-1 frente a FP32 en el benchmark publicado.
- El empaquetado esta atado al hardware DEEPX DX-M1 y al runtime dx-open-runtime; no es portable a GPU o CPU sin reconversion.
- Los idiomas soportados no estan documentados en la informacion proporcionada.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar el archivo NOTICE del repositorio.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por DEEPX Co., Ltd.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/SmolLM2-135M-Instruct-DEEPX
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct/tree/12fd25f77366fa6b3b4b768ec3050bf629380bac
- Runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver: https://github.com/XylolabsInc/dx-open-driver
- Repositorio de herramientas: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks completos: BENCHMARKS.md dentro del repositorio de Hugging Face
