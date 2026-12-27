# Xylolabs/LFM2.5-1.2B-Instruct-DX-M1

## Resumen

LFM2.5-1.2B-Instruct-DX-M1 es un empaquetado en INT8 (formato DXNN v9) del modelo LiquidAI/LFM2.5-1.2B-Instruct, preparado por Xylolabs para ejecutarse en la NPU de borde DEEPX DX-M1 mediante el runtime dx-open-runtime. No es un modelo entrenado desde cero, sino una cuantizacion y compilacion de grafos del modelo base de Liquid AI, orientada a despliegue en hardware de bajo consumo.

El pack incluye grafos de prefill (`S = 16`), grafos de decode y el tokenizador, con un total de 3,0 GB en el repositorio. El modelo base es un transformer de 1.200 millones de parametros y ventana de contexto corta; la ficha se centra en lo que aporta el empaquetado: ejecucion en NPU con cuantizacion INT8, medidas de rendimiento reales sobre DX-M1 y una ruta de despliegue reproducible con Rust y Python.

Su relevancia es practica: demuestra inferencia de un LLM de 1,2B en una NPU M.2 con 1,10 GiB de memoria ocupada, 27,91 tok/s en decode y una fidelidad de distribucion de 0,01501 de KL en WikiText-2. Es un caso de referencia para quienes evaluan LLM en dispositivos de borde fuera del ecosistema CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base LiquidAI/LFM2.5-1.2B-Instruct); empaquetado como grafos DXNN v9 para NPU DEEPX DX-M1 |
| Parametros totales | 1.200 millones (1.2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (los ejemplos de ejecucion usan `--ctx 512`) |
| Tipos de cuantizacion | INT8 (DXNN v9) |
| Idiomas soportados | No disponibles |
| Licencia | lfm1.0 (heredada del modelo base; el empaquetado anade NOTICE propio) |
| Formato de pesos | Grafos DXNN v9 (`pack/` y `graphs/`), tokenizador `tokenizer.json`; no usa safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es un transformer de 1.200 millones de parametros desarrollado por Liquid AI. Esta publicacion no contiene entrenamiento nuevo: es una cuantizacion a INT8 y una compilacion de grafos para la NPU DEEPX DX-M1, realizada por Xylolabs con su herramienta tensix-bfp-gptq y ejecutada con dx-open-runtime v0.5.0. El pack separa grafos de prefill (con `S = 16` y pesos compartidos con el decode) y grafos de decode, mas el tokenizador.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO en el modelo base dentro de la informacion proporcionada. La innovacion tecnica destacable de esta publicacion es la propia cadena de despliegue: un binario Rust (`dx_open_llm`) que carga el pack, aplica la plantilla de chat y ejecuta prefill y decode en la NPU, con opciones de precision (`--fast-math`) e hilos de CPU configurables.

## Capacidades

- Generacion de texto autoregresiva en modo greedy (el benchmark usa 128 tokens de entrada y 128 de salida).
- Conversacion con plantilla de chat del modelo base (es necesario aplicar la plantilla antes de tokenizar).
- Ejecucion de prefill y decode sobre NPU DX-M1 con cuantizacion INT8.
- Ruta de despliegue programatica mediante dx-open-runtime y un prompt de arranque pensado para agentes de codigo.
- No se documentan en esta publicacion capacidades de vision, audio, tool calling, agentes o modo de razonamiento extendido.

## Casos de uso

- Inferencia en dispositivos de borde: ejecutar un LLM de 1,2B en una NPU DX-M1 M.2 con 1,10 GiB de memoria ocupada y 27,91 tok/s, adecuado para equipos sin GPU dedicada.
- Asistentes locales de bajo consumo: respuesta a consultas cortas y resumen de texto en un dispositivo empotrado, aprovechando el TTFT de 418,7 ms con 128 tokens de entrada.
- Evaluacion de fidelidad tras cuantizacion: usar las metricas de KL (WikiText-2 0,01501; chat 0,05048) y la comprobacion de respuestas (23/33) como criterio de aceptacion antes de desplegar el pack en produccion.
- Integracion en pipelines de CI para hardware de borde: compilar el runtime Rust y ejecutar la verificacion de prompt fija para detectar regresiones en cada actualizacion del pack.
- Prototipado de agentes locales con contexto corto: aplicar la plantilla de chat y encadenar llamadas al binario `dx_open_llm` para tareas de clasificacion, extraccion o generacion de plantillas en local.
- Comparacion de backends de inferencia: servir el mismo modelo base en NPU (este pack) frente a GPU para decidir la plataforma segun latencia, memoria y consumo.

## Benchmarks y rendimiento

Mediciones publicadas por el autor sobre DEEPX DX-M1 M.2 (`dxm1-open 3.2.2`, firmware 2.8.1, dx-open-runtime v0.5.0, 128 de entrada / 128 de salida, greedy, media de 4 ejecuciones). KL y respuestas corresponden a firmware 2.7.6.

| Metrica | Valor |
|---|---|
| Memoria NPU | 1,10 GiB (con grafos de prompt `S = 16`, compartidos con decode) |
| Tamano de grafos | 2,06 GiB |
| TTFT | 418,7 ms |
| Velocidad de decode | 27,91 tok/s (35,83 ms/tok) |
| KL en WikiText-2 | 0,01501 (93,2%) |
| KL en chat | 0,05048 (95,4%) |
| Comprobacion de respuestas | 23/33 |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) ni comparativas con modelos similares.

## Requisitos de hardware

- Hardware objetivo: NPU DEEPX DX-M1, en formato M.2; el pack esta compilado para DXNN v9 y no es portable a otras arquitecturas sin recompilacion.
- Memoria: 1,10 GiB de memoria NPU durante la inferencia; los grafos ocupan 2,06 GiB en disco. El repositorio completo pesa 3,0 GB.
- No es un modelo para GPU consumer: no se distribuyen pesos en safetensors ni GGUF, por lo que no se puede ejecutar con llama.cpp, Ollama, vLLM ni TGI tal cual.
- Runtime: dx-open-runtime v0.5.0 (binario `dx_open_llm`), compilado con Cargo en Rust; se recomienda `--threads 6`; el tokenizador requiere `pip install 'tokenizers<1'`.
- Latencia y throughput documentados: TTFT 418,7 ms con 128 tokens de entrada y 27,91 tok/s en decode para 128 tokens de salida.
- Compilacion del runtime: requiere Rust/Cargo y un directorio de build temporal (`/tmp/dx-build` en el ejemplo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Cuantizacion | Hardware objetivo | Licencia | Rendimiento |
|---|---|---|---|---|---|---|---|
| Xylolabs/LFM2.5-1.2B-Instruct-DX-M1 | 1,2B | No disponible | DXNN v9 | INT8 | NPU DEEPX DX-M1 | lfm1.0 | 27,91 tok/s decode, TTFT 418,7 ms |
| LiquidAI/LFM2.5-1.2B-Instruct (modelo base) | 1,2B | No disponible en la informacion | No disponible | No aplica (pesos sin cuantizar) | GPU/CPU generica | lfm1.0 | No disponible |
| Modelos de borde ~1B en formato GGUF | ~1B | No disponible | GGUF | Q4/Q8 | CPU y GPU consumer | Variable | No disponible |

La comparativa detallada con alternativas no esta disponible en la informacion proporcionada; las filas marcadas como no disponibles corresponden a datos no publicados en esta ficha.

## Limitaciones y advertencias

- Sesgos: no se documentan analisis de sesgo en la informacion disponible; al ser una cuantizacion del modelo base, los sesgos de este se heredan.
- Alucinacion: el pack no anade mitigaciones; la comprobacion de respuestas fue 23/33, lo que indica errores en una parte de las consultas evaluadas.
- Contexto: en los ejemplos se ejecuta con `--ctx 512`; no se documenta la longitud maxima del modelo base.
- Idiomas: no se especifica que idiomas soporta el modelo.
- Licencia: lfm1.0 (etiquetada como `other`), con restricciones que deben revisarse antes de uso comercial; el empaquetado incluye un NOTICE propio de Xylolabs.
- Portabilidad: los grafos DXNN v9 solo funcionan en NPU DEEPX DX-M1; no hay ruta documentada a CPU, GPU ni a otras NPU.
- Reputacion del repositorio: 0 descargas y 0 likes en el momento de la consulta, con fecha de actualizacion 2026-12-24; es un proyecto comunitario no afiliado a DEEPX Co., Ltd.
- La ruta de ejecucion es manual (descarga, clonado, compilacion Rust y formateo de IDs de tokens), sin integracion documentada en servidores de inferencia estandar.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/LFM2.5-1.2B-Instruct-DX-M1
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct/tree/b9d816ab510f9a28dca37cb182e9da8b0226e13c
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/lfm2.5-1.2b-instruct-deepx/
- Repositorio dx-open-suite: https://github.com/XylolabsInc/dx-open-suite
- Repositorio dx-open-runtime (tag v0.5.0): https://github.com/XylolabsInc/dx-open-runtime
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
