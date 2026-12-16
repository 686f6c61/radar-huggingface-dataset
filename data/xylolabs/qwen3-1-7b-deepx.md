# Xylolabs/Qwen3-1.7B-DEEPX

## Resumen

Qwen3-1.7B-DEEPX es una cuantizacion de 6 bits del modelo Qwen/Qwen3-1.7B (commit `70d244cc86cc`) empaquetada como grafos DXNN para la NPU DEEPX DX-M1. Lo publica Xylolabs, un proyecto comunitario independiente no afiliado a DEEPX Co., Ltd., y se ejecuta mediante el runtime abierto `dx-open-runtime`. El modelo no es una ficha de pesos en safetensors ni GGUF: es un pack de grafos compilados para acelerador de borde, con 2,53 GiB de grafos en tarjeta (103 grafos de decode y 112 de prefill).

La relevancia practica esta en que demuestra inferencia de un LLM de 1.700 millones de parametros sobre una NPU de bajo consumo (DX-M1 en formato M.2, PCIe Gen3 x4), con el bloque feed-forward de cada capa compilado como un grafo y las proyecciones y la LM head ejecutadas en la NPU. La atencion sobre la KV cache, las normas, el RoPE, los embeddings y el muestreo se calculan en el host. El contexto esta limitado a 1.024 tokens y la licencia heredada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), cuantizado a 6 bits (w6) y compilado a grafos DXNN para NPU DX-M1 |
| Parametros totales | 1.700 millones (modelo base Qwen3-1.7B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens (limite impuesto por el runtime) |
| Tipos de cuantizacion | 6 bits (w6) en los grafos DXNN; grafos INT8 para el prefill por lotes de 16 tokens |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen3-1.7B) |
| Formato de pesos | Grafos DXNN (no safetensors ni GGUF); pack con `tokenizer.json`, `graphs/`, `prefill_s16/` y `balanced_prefill.f32` |
| Tamano del repo | 5,8 GB |
| Libreria | dxrt |
| Hardware objetivo | NPU DEEPX DX-M1 (tarjeta M.2, PCIe Gen3 x4) |
| Driver requerido | dxm1-open 3.2.2 |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-1.7B, un transformer decoder-only denso de 1.700 millones de parametros de la familia Qwen3. Esta publicacion no reentrena: toma el checkpoint base y lo cuantiza a 6 bits para la NPU. El reparto de computo es hibrido: la NPU DX-M1 ejecuta todas las proyecciones lineales y la LM head, con el bloque feed-forward de cada capa empaquetado como un unico grafo; el host ejecuta embeddings, normalizaciones, RoPE, atencion sobre la KV cache y muestreo.

El prefill dispone de una ruta optimizada con grafos INT8 en `prefill_s16/` que procesa el prompt en lotes de 16 tokens y lee sus escalas de `pack/balanced_prefill.f32`. Sin esa bandera, el prompt se procesa token a token con los grafos de decode. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni sobre si hubo RLHF o DPO en el modelo base dentro de la informacion proporcionada.

## Capacidades

- Generacion de texto autoregresiva con decodificacion greedy verificada en los benchmarks publicados.
- Razonamiento y respuesta a preguntas: la prueba de "answer check" obtiene 30/33, por encima del BF16 de referencia (29/33).
- Ejecucion en NPU de borde con bajo consumo, orientada a despliegue local.
- Prefill por lotes de 16 tokens mediante grafos INT8 para reducir el tiempo hasta el primer token.
- Compatibilidad con el tokenizador de Qwen3 incluido en `pack/tokenizer.json`.
- No se documenta soporte de tool calling, function calling, modo thinking, vision, audio ni capacidades de agente en la informacion disponible.

## Casos de uso

- Asistente local en dispositivos de borde: el modelo cabe en una tarjeta M.2 DX-M1 con 2,53 GiB de grafos, lo que permite ejecutar un LLM de 1.700 millones de parametros en equipos con restricciones termicas y de espacio.
- Clasificacion y extraccion de informacion en flujo cerrado: con contexto de 1.024 tokens es adecuado para resumir documentos cortos, extraer campos estructurados o etiquetar textos en pipelines locales sin conexion a la nube.
- Generacion de respuestas en sistemas embebidos industriales: al ejecutarse sobre NPU con driver `dxm1-open`, se integra en equipos donde no hay GPU y se busca un consumo electrico reducido.
- Prototipado de inferencia en NPU para investigacion: sirve para medir el impacto de la cuantizacion w6 frente a FP32 en KL y top-1 (0,0304 / 92,6% en WikiText-2) y validar el reparto host-NPU.
- Chat de corta duracion en aplicaciones de escritorio: con 23,9 tokens por segundo en decode y 634 ms hasta el primer token, es viable para interacciones conversacionales breves con prompts de hasta 128 tokens.
- Evaluacion comparativa de runtimes: el repositorio incluye comparaciones con llama.cpp `Q4_K_M` y con la build INT8, por lo que sirve como referencia para decidir entre CPU, GPU y NPU en despliegues de borde.

## Benchmarks y rendimiento

Medidos en una tarjeta DX-M1 M.2 (PCIe Gen3 x4) con host Ryzen 5 9600X, driver `dxm1-open 3.2.2`, prompt de 128 tokens de WikiText-2 seguido de 128 tokens greedy, media de 5 ejecuciones iniciadas a 70 °C o menos. La KL se calcula sobre los tokens posteriores al prompt.

| Metrica | Valor |
|---|---:|
| Decode | 23,9 tokens por segundo (41,82 ms por token) |
| Tiempo hasta el primer token | 634 ms |
| Grafos en tarjeta | 2,53 GiB (103 decode, 112 prefill) |
| WikiText-2 KL / top-1 frente a FP32 | 0,0304 / 92,6% |
| Chat KL / top-1 frente a FP32 | 0,0114 / 97,4% |
| Answer check | 30/33 (BF16: 29/33) |

No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- NPU DEEPX DX-M1 en tarjeta M.2 con enlace PCIe Gen3 x4; no se ejecuta en GPU ni en CPU sin la NPU.
- Memoria en tarjeta: 2,53 GiB de grafos (103 de decode y 112 de prefill).
- Tamano del repositorio: 5,8 GB, que incluye pack, grafos y tokenizador.
- Host Linux con el driver `dxm1-open` cargado (version de referencia 3.2.2) y `dx_open_llm` compilado desde `dx-open-runtime` (commit `c0595df`) con Cargo.
- Host de referencia para las cifras: Ryzen 5 9600X con 6 hilos (`--threads 6`).
- No cabe en GPU de consumo: el formato es especifico de DXNN y requiere la NPU.
- Opciones de despliegue: exclusivamente `dx_open_llm` de `dx-open-runtime`; no hay soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 41,82 ms por token en decode y 634 ms de tiempo hasta el primer token con prefill INT8.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| Qwen3-1.7B-DEEPX | 1.700 M | 1.024 tokens | Grafos DXNN w6 | Apache 2.0 | NPU DX-M1 |
| Qwen/Qwen3-1.7B (BF16) | 1.700 M | no disponible en la informacion | safetensors | Apache 2.0 | GPU/CPU |
| Qwen3-1.7B en llama.cpp `Q4_K_M` | 1.700 M | no disponible en la informacion | GGUF | Apache 2.0 | CPU/GPU |

La comparativa de rendimiento frente a llama.cpp `Q4_K_M`, la build INT8 y las cifras publicadas por DEEPX se encuentra en `BENCHMARKS.md` del repositorio. No se dispone de datos de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Contexto maximo de 1.024 tokens, muy inferior al contexto nativo de Qwen3-1.7B; no sirve para tareas de contexto largo.
- Dependencia total de hardware propietario: requiere una NPU DX-M1 y el driver `dxm1-open`; no hay ruta de ejecucion en GPU ni en CPU.
- La cuantizacion w6 introduce degradacion medible: KL de 0,0304 y top-1 del 92,6% frente a FP32 en WikiText-2.
- El proyecto es comunitario e independiente; no cuenta con el respaldo de DEEPX Co., Ltd. ni de Alibaba/Qwen.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.
- No se documentan idiomas soportados ni evaluaciones multilingues.
- Riesgo de alucinacion propio de un modelo de 1.700 millones de parametros; no se han publicado evaluaciones de robustez ni de sesgos.
- La licencia Apache 2.0 permite uso comercial, pero el despliegue esta condicionado por el soporte del runtime y del driver de DEEPX.
- La fecha de creacion del repositorio (2026-12-14) y la ausencia de pipeline declarado aconsejan verificar la reproducibilidad antes de usarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-1.7B-DEEPX
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver: https://github.com/XylolabsInc/dx-open-driver
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md en el repositorio del modelo
