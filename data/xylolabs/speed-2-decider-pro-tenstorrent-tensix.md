# Xylolabs/Speed-2-Decider-Pro-Tenstorrent-Tensix

## Resumen

Speed-2-Decider-Pro-Tenstorrent-Tensix es una cuantizacion del modelo Speed-2-Decider-Pro de sKT-Ai-Labs, publicada por Xylolabs y optimizada para su ejecucion en aceleradores NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo original se ha remapeado sin perdida a la arquitectura `MixtralForCausalLM`, con 12 capas, 32 expertos y enrutamiento top-2, embeddings BF16 sin atar (`tie_word_embeddings = false`) y un fichero `calibration_params.json` para la calibracion de la cuantizacion.

El problema que resuelve es la ejecucion eficiente de un modelo MoE de tipo Mixtral sobre hardware Tensix mediante formatos de bloque en coma flotante (`bfloat8_b` y `bfloat4_b`), propios de la pila `tt-metal`/`ttnn`. Se ofrecen dos variantes empaquetadas: BFP8 (1,208 GB, KL medio de 0,0073 frente a BF16) y BFP4 (0,906 GB, KL medio de 0,0244), ambas con una tasa de acuerdo en decisiones tipadas de 20/20 sobre los cuatro esquemas de workflow del modelo original.

Su relevancia radica en que demuestra inferencia de un MoE con calidad casi identica a BF16 en un unico chip Blackhole, con un consumo sostenido de unos 40-41 W y una latencia de decodificacion de 662-742 tok/s, lo que lo convierte en una alternativa de bajo consumo para tareas de decision estructurada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE tipo Mixtral (`MixtralForCausalLM`), 12 capas, 32 expertos, top-2 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (MoE con top-2 sobre 32 expertos) |
| Longitud de contexto | no disponible (la evaluacion cubre hasta 4.096 tokens en decodificacion) |
| Tipos de cuantizacion | BFP8 (`bfloat8_b` en atencion y expertos enrutados; router, normas y embeddings en BF16) y BFP4 (`bfloat4_b` con GPTQ en expertos enrutados; atencion en `bfloat8_b`; resto en BF16) |
| Idiomas soportados | Ingles (`en`); la evaluacion de KL incluye tambien Wikipedia en coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados en carpetas `bfp8-packed/` y `bfp4-packed/`; desempaquetables a BF16 |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos (MoE) de tipo Mixtral, con 12 capas, 32 expertos por capa y enrutamiento top-2. Los pesos originales de sKT-Ai-Labs/Speed-2-Decider-Pro se han remapeado de forma sin perdida a `MixtralForCausalLM`, manteniendo los embeddings en BF16 sin atar. La cuantizacion se realiza con la herramienta `tensix-bfp-gptq` de Xylolabs, que aplica formatos de bloque en coma flotante (`bfloat8_b` y `bfloat4_b`) compatibles con la pila `tt-metal`/`ttnn` de Tenstorrent; en la variante BFP4 los expertos enrutados se cuantizan con GPTQ.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO. La validacion de la cuantizacion se ha hecho midiendo la divergencia KL frente a BF16 sobre 8.176 posiciones de WikiText-2 test y Wikipedia en coreano, y la concordancia en decisiones tipadas sobre 20 prompts repartidos en los cuatro esquemas de workflow del modelo original. La capa con peor correlacion (PCC) alcanza 0,999962 en BFP8 y 0,999963 en BFP4.

## Capacidades

- Generacion de texto en ingles con modo de decision estructurada: el modelo esta disenado para emitir decisiones tipadas (por ejemplo, opciones `true`/`false`) ante prompts de workflow.
- Razonamiento y clasificacion de decisiones sobre esquemas predefinidos (los cuatro esquemas de workflow del modelo base).
- Capacidad de mezcla de expertos con enrutamiento top-2, lo que reduce el coste computacional por token frente a un modelo denso equivalente.
- Inferencia cuantizada en formatos de bloque propios de Tenstorrent Tensix (Wormhole y Blackhole).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido (etiquetas think) en la informacion disponible.
- Capacidad multilingue limitada: el modelo esta etiquetado solo como ingles, aunque la evaluacion de cuantizacion incluye texto en coreano.

## Casos de uso

- Decisiones binarias automatizadas en pipelines de negocio: el modelo responde a prompts con opciones `true`/`false` (por ejemplo, "Should we refund?"), lo que permite integrarlo como clasificador de decision en flujos de aprobacion o triaje.
- Enrutamiento de solicitudes en atencion al cliente: dado un esquema de workflow, el modelo elige la accion o el departamento adecuado con una concordancia de 20/20 frente a BF16 en las pruebas publicadas.
- Clasificacion de tickets y solicitudes internas: su formato de prompt con opciones tipadas permite convertirlo en un componente de decision dentro de un sistema mayor, con bajo consumo energetico (0,055-0,056 J/token).
- Inferencia en el borde o en entornos con restriccion termica: con 40-41 W sostenidos en un chip Blackhole p300c y 660-740 tok/s de decodificacion, es adecuado para despliegues donde el consumo importa.
- Servicio de generacion de texto en ingles de baja latencia: la variante BFP8 ofrece la mayor fidelidad de decision (KL 0,0073) y la BFP4 reduce el espacio a 0,906 GB con un KL de 0,0244.
- Evaluacion y prototipado en hardware Tenstorrent: sirve como referencia para validar la pila `tensix-runner` y `tensix-kernels` antes de desplegar modelos mayores.
- Desempaquetado a BF16 para uso en `transformers`: la herramienta `tensix-bfp-gptq` permite recuperar los pesos en BF16 para ejecutar el modelo fuera de hardware Tensix.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c con limite de placa de 180 W, batch 1, decodificacion trazada simple, `tensix-runner` `13a8df9` con `tensix-kernels` `2dae43e` sobre TT-NN 0.83.0):

| Carpeta | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | tg sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp8-packed/` | 1 | 8.345,09 | 662,56 | 579,51 | 736,76 | 40,5 | 0,055 |
| `bfp4-packed/` | 1 | 8.554,41 | 667,32 | 560,48 | 742,06 | 41,4 | 0,056 |

Metricas de fidelidad de la cuantizacion:

| Carpeta | Tamano empaquetado (GB) | KL medio a BF16 | Acuerdo en decisiones tipadas |
|---|---:|---:|---:|
| `bfp8-packed/` | 1,208 | 0,0073 | 20/20 |
| `bfp4-packed/` | 0,906 | 0,0244 | 20/20 |

La comparacion greedy-32 frente a `transformers` da 28+2/32 en BFP8 (PCC minimo por capa de 0,999962) y 32/32 en BFP4 (PCC minimo por capa de 0,999963). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/espacio de pesos: 1,208 GB empaquetado en BFP8 y 0,906 GB en BFP4; el repositorio completo ocupa 2,1 GB.
- Hardware objetivo: NPU Tensix de Tenstorrent (Wormhole y Blackhole). Los benchmarks publicados se han ejecutado en un unico chip Blackhole p300c con limite de placa de 180 W.
- No esta pensado para GPU convencionales (A100, H100, RTX 4090) en su formato empaquetado; para ejecutarlo en GPU o CPU es necesario desempaquetar a BF16 con `tensix-bfp-gptq` y usar una pila estandar como `transformers`.
- Opciones de despliegue: `tensix-runner` (con `tensix-kernels`) sobre TT-NN 0.83.0 para hardware Tensix; `transformers` tras el desempaquetado a BF16.
- Latencia y throughput: prefill pp512 de 8.345-8.554 tok/s, decodificacion tg128 de 662-667 tok/s, decodificacion d4096 de 560-580 tok/s y tg sostenido de 737-742 tok/s, con 0,055-0,056 J/token.
- No se dispone de datos de VRAM para ejecucion en GPU tras desempaquetar a BF16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Speed-2-Decider-Pro-Tenstorrent-Tensix (BFP8/BFP4) | no disponible (MoE 12 capas, 32 expertos, top-2) | no disponible | KL 0,0073/0,0244 a BF16; 662-742 tok/s en Blackhole | Apache 2.0 | Hugging Face (Xylolabs) |
| sKT-Ai-Labs/Speed-2-Decider-Pro (modelo base) | no disponible | no disponible | referencia BF16 | Apache 2.0 | Hugging Face (sKT-Ai-Labs) |
| Mixtral estandar (referencia de arquitectura) | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar con alternativas cuantizadas para Tensix de otros autores.

## Limitaciones y advertencias

- El modelo esta etiquetado solo para ingles; su uso en otros idiomas no esta garantizado, aunque la evaluacion de cuantizacion incluya texto en coreano.
- La variante BFP4 introduce una deriva de probabilidad mayor (KL 0,0244 frente a 0,0073 en BFP8); para tareas sensibles a la fidelidad de decision se recomienda BFP8.
- No hay informacion publicada sobre sesgos, riesgo de alucinacion ni evaluaciones de seguridad del modelo base.
- La longitud de contexto no esta documentada; los benchmarks solo cubren hasta 4.096 tokens en decodificacion.
- El formato empaquetado solo es utilizable en hardware Tensix; fuera de ese hardware requiere desempaquetado a BF16 y una pila de inferencia estandar.
- La licencia Apache 2.0 permite uso comercial, pero el proyecto es una iniciativa comunitaria independiente y no cuenta con el respaldo de Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- El modelo esta orientado a decisiones estructuradas y generacion de texto; no se documentan capacidades de tool calling, agentes, vision ni audio.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Speed-2-Decider-Pro-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/sKT-Ai-Labs/Speed-2-Decider-Pro
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/speed-2-decider-pro-tenstorrent-tensix/
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Metricas completas: BENCHMARKS.md en el repositorio del modelo
