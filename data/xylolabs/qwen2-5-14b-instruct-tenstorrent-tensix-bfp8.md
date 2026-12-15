# Xylolabs/Qwen2.5-14B-Instruct-Tenstorrent-Tensix-BFP8

## Resumen

Qwen2.5-14B-Instruct-Tenstorrent-Tensix-BFP8 es una cuantizacion en bloque de punto flotante (block floating point, BFP) del modelo Qwen/Qwen2.5-14B-Instruct, empaquetada en el formato de tiles propio de los aceleradores Tensix de Tenstorrent (Wormhole y Blackhole). La publica Xylolabs, un proyecto comunitario independiente sin afiliacion con Tenstorrent Inc., y esta pensada para ejecutarse con su runtime `tensix-runner` sobre NPUs de Tenstorrent mediante tt-metal, TT-NN y tt-forge.

El repositorio distribuye dos variantes empaquetadas: `bfp8-packed`, con atencion y MLP en `bfloat8_b` y el resto en bf16 (17,161 GB, KL medio de 0,00248 frente a BF16), y `bfp4-packed`, con gate y up del MLP en `bfloat4_b`, atencion y down del MLP en `bfloat8_b` y el resto en bf16 (13,764 GB, KL medio de 0,10044). La relevancia de esta publicacion es que permite desplegar un modelo de 14B parametros en hardware de inferencia no-GPU (NPU Tensix) con pesos ya adaptados al layout de tiles y con metricas de fidelidad numerica publicadas.

El modelo base es un transformer denso de Qwen2.5-Instruct, con licencia Apache 2.0, orientado a generacion de texto en ingles y con 105 descargas en el momento de la consulta. El repo pesa 27,8 GB en total, lo que incluye ambas variantes y sus ficheros auxiliares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen2.5-14B-Instruct), pesos cuantizados en block floating point y empaquetados en tiles Tensix |
| Parametros totales | 14B (segun el nombre del modelo base; recuento no verificado en la informacion proporcionada) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-14B-Instruct) |
| Tipos de cuantizacion | `bfloat8_b` (BFP8) y `bfloat4_b` (BFP4) en bloque, con capas restantes en bf16; dos builds empaquetados (`bfp8-packed` y `bfp4-packed`) |
| Idiomas soportados | Ingles (etiqueta `language: en` en la model card); el benchmark KL incluye tambien texto en coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors empaquetados en tiles Tensix (no es un GGUF ni un safetensors estandar de Transformers; requiere desempaquetado con `tensix_bfp.packed unpack` para obtener una rejilla BF16 compatible con Transformers o tt-transformers) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del checkpoint Qwen2.5-14B-Instruct. No se ha reentrenado: los pesos originales en BF16 se transforman a formatos block floating point (`bfloat8_b` y `bfloat4_b`) y se reempaquetan en el layout de tiles que esperan los nucleos Tensix de Tenstorrent. La variante BFP8 mantiene atencion y MLP en bfloat8_b con el resto en bf16; la variante BFP4 baja gate y up del MLP a bfloat4_b, mantiene atencion y down del MLP en bfloat8_b y deja el resto en bf16. El pipeline de cuantizacion y empaquetado es la herramienta `tensix-bfp-gptq` de Xylolabs.

La fidelidad numerica se reporta como divergencia KL media frente a BF16 sobre 16.104 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano): 0,00248 para `bfp8-packed` y 0,10044 para `bfp4-packed`. En dispositivo, 32 tokens generados con decodificacion greedy coinciden con Transformers sobre los mismos pesos dentro de un paso de bfloat16, y las capas 0, 24 y 47 coinciden con PCC >= 0,99995. No se detallan en la informacion disponible los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO); esos datos corresponden a Qwen2.5-14B-Instruct y no se reproducen aqui.

## Capacidades

- Generacion de texto en ingles con el comportamiento instruct del modelo base Qwen2.5-14B-Instruct.
- Razonamiento, codigo y matematicas heredados del modelo base (no se documentan evaluaciones especificas en esta model card).
- Ejecucion en NPUs Tenstorrent Wormhole y Blackhole mediante `tensix-runner` (commit `e4361257` o posterior).
- Decodificacion trazada (traced decode) en Blackhole con TT-NN 0.83.0; la model card indica que las mediciones son con decodificacion simple, sin MTP.
- Desempaquetado a rejilla BF16 para su uso con Transformers o tt-transformers mediante `tensix_bfp.packed unpack`.
- Soporte de tool calling, agentes, vision, audio o modo de razonamiento explicito: no disponible en la informacion proporcionada para esta cuantizacion (depende del modelo base y no se documenta aqui).

## Casos de uso

- Inferencia de un LLM de 14B en hardware Tenstorrent: el caso principal es ejecutar Qwen2.5-14B-Instruct sobre una NPU Blackhole o Wormhole sin GPU, usando `tensix-runner` y los pesos ya empaquetados en tiles. Es adecuado porque evita tener que cuantizar y reempaquetar el checkpoint en cada despliegue.
- Servicio de generacion de texto en ingles con latencia controlada: en una Blackhole de una placa p300c se miden 2.624 tok/s de prefill (pp512), 195,1 ms hasta el primer token con prompt de 512 tokens y 18,0 tok/s de decode (tg128), con 16,6 tok/s a profundidad 4096 y 69,2 W de consumo en decode. Sirve para cargas interactivas de un solo usuario o batch 1 con requisitos de eficiencia energetica.
- Evaluacion de cuantizacion BFP8 frente a BFP4: el repositorio publica KL medio frente a BF16 para ambas variantes, lo que permite elegir el compromiso entre huella de memoria (17,161 GB frente a 13,764 GB) y fidelidad numerica (0,00248 frente a 0,10044 de KL).
- Integracion en pipelines de Transformers o tt-transformers: desempaquetando `bfp8-packed` o `bfp4-packed` a una rejilla BF16 con `tensix_bfp.packed unpack`, el modelo se puede cargar con las herramientas estandar para validacion, comparacion o fine-tuning posterior.
- Prototipado de aplicaciones sobre TT-Forge y TT-NN: al estar empaquetado para tt-metal, encaja en flujos de compilacion y trazado de grafos de Tenstorrent para experimentar con despliegues en NPU.
- Analisis de sensibilidad por capas en cuantizacion: la comparacion de PCC en las capas 0, 24 y 47 y la coincidencia de 32 tokens greedy con Transformers permiten usar este checkpoint como referencia para estudiar el impacto de bfloat8_b y bfloat4_b en la calidad de salida.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, un chip de placa p300c, batch 1, decodificacion simple sin MTP, decodificacion trazada, relojes de fabrica, media de 3 ejecuciones con `tensix-runner` commit `5fd3503` sobre TT-NN 0.83.0, KMD 2.12.0, firmware 19.15.0):

| Variante | Prefill pp512 (tok/s) | Primer token, prompt de 512 tokens (ms) | Decode tg128 (tok/s) | Decode a profundidad 4096 (tok/s) | Potencia en decode (W) |
|---|---:|---:|---:|---:|---:|
| Xylolabs BFP8, empaquetado (`bfp8-packed/`) | 2.624 | 195,1 | 18,0 | 16,6 | 69,2 |

Fidelidad numerica frente a BF16 (KL media sobre 16.104 posiciones de WikiText-2 test y Wikipedia en coreano):

| Variante | Tamano (GB) | KL media a BF16 |
|---|---:|---:|
| Xylolabs BFP4, empaquetado (`bfp4-packed/`) | 13,764 | 0,10044 |
| Xylolabs BFP8, empaquetado (`bfp8-packed/`) | 17,161 | 0,00248 |

No se han publicado en la informacion disponible resultados de benchmarks de calidad tipo MMLU, HumanEval o GSM8K para esta cuantizacion, ni mediciones de rendimiento para `bfp4-packed` o para Wormhole.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix (Wormhole y Blackhole). Las mediciones publicadas se han hecho en un chip Blackhole de una placa p300c (TT-QuietBox 2).
- Huella de pesos: 17,161 GB para `bfp8-packed` y 13,764 GB para `bfp4-packed` (el repo completo ocupa 27,8 GB, con ambas variantes y ficheros auxiliares).
- No cabe en GPU consumer: el formato de pesos es especifico de tiles Tensix y no se ejecuta directamente en CUDA. Para GPU seria necesario desempaquetar a BF16 y disponer de VRAM suficiente para un modelo de 14B en BF16, dato no proporcionado en la informacion disponible.
- Opciones de despliegue: `tensix-runner` (commit `e4361257` o posterior) sobre tt-metal, TT-NN y tt-forge; `tensix_bfp.packed unpack` para obtener una rejilla BF16 y cargar con Transformers o tt-transformers.
- Rendimiento medido (Blackhole, `bfp8-packed`, batch 1): 2.624 tok/s de prefill pp512, 195,1 ms de time-to-first-token con 512 tokens de prompt, 18,0 tok/s de decode tg128, 16,6 tok/s a profundidad 4096 y 69,2 W de consumo en decode.
- Plataformas de servidor GPU (vLLM, TGI, llama.cpp, Ollama): no aplicables a este formato de pesos.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / cuantizacion | Contexto | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs Qwen2.5-14B-Instruct-Tenstorrent-Tensix-BFP8 (este) | 14B | BFP8/BFP4 en tiles Tensix (17,161 GB / 13,764 GB) | No disponible | Apache 2.0 | NPU Tenstorrent Wormhole y Blackhole |
| Qwen/Qwen2.5-14B-Instruct (modelo base) | 14B | BF16 en safetensors estandar | No disponible en la informacion proporcionada | Apache 2.0 | GPU, CPU y NPUs con soporte de Transformers |
| Alternativas cuantizadas a 8 bits (por ejemplo, variantes GPTQ o AWQ de Qwen2.5-14B-Instruct) | 14B | INT8 o INT4 en safetensors estandar | No disponible en la informacion proporcionada | Apache 2.0 (segun el modelo base) | GPU CUDA principalmente |

La comparativa directa de rendimiento con otras cuantizaciones no esta disponible en la informacion proporcionada: las unicas metricas publicadas son las de Blackhole con `bfp8-packed`.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion proporcionada; los sesgos del modelo base Qwen2.5-14B-Instruct no se detallan aqui.
- Riesgo de alucinacion: no se reportan evaluaciones especificas para esta cuantizacion; el modelo base es un LLM instruct y mantiene el riesgo habitual de generar contenido incorrecto.
- Fidelidad numerica: `bfp4-packed` presenta una KL media de 0,10044 frente a BF16, muy superior a la de `bfp8-packed` (0,00248); para tareas sensibles a la precision conviene usar BFP8 o validar con BFP4.
- Cobertura de idiomas: la model card etiqueta el modelo como ingles; el benchmark KL incluye coreano, pero no se garantiza calidad en otros idiomas.
- Compatibilidad de software: requiere `tensix-runner` commit `e4361257` o posterior y TT-NN 0.83.0 (KMD 2.12.0, firmware 19.15.0 en las pruebas); no es un checkpoint cargable directamente en Transformers sin desempaquetar.
- Restricciones de licencia: Apache 2.0, igual que el modelo base; los cambios respecto al original se listan en el fichero `NOTICE`.
- Marcas registradas: proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Mediciones de rendimiento limitadas: las cifras publicadas corresponden a un solo chip Blackhole, batch 1, decodificacion simple sin MTP y relojes de fabrica; no hay datos para Wormhole ni para multiples chips o batch mayor.
- El recuento de parametros no esta verificado en la informacion proporcionada; no deben inferirse tamano de pesos ni VRAM a partir de el.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Commit de tensix-runner usado en las mediciones: https://github.com/XylolabsInc/tensix-runner/tree/5fd350392f5354d3226a7308a6cccb6106af653b
- Herramienta de cuantizacion y empaquetado tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Blog de Qwen2.5: https://qwenlm.github.io/blog/qwen2.5/
- BENCHMARKS.md del repositorio: https://huggingface.co/Xylolabs/Qwen2.5-14B-Instruct-Tenstorrent-Tensix-BFP8/blob/main/BENCHMARKS.md
