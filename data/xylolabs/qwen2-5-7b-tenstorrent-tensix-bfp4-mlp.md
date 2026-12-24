# Xylolabs/Qwen2.5-7B-Tenstorrent-Tensix-BFP4-MLP

## Resumen

Qwen2.5-7B-Tenstorrent-Tensix-BFP4-MLP es una cuantizacion de los pesos de Qwen/Qwen2.5-7B empaquetada como tiles Tensix nativos para los aceleradores NPU de Tenstorrent (Wormhole y Blackhole). La desarrolla Xylolabs, un proyecto comunitario no afiliado a Tenstorrent Inc., y su proposito es ejecutar un modelo de 7B parametros en hardware que no es GPU ni CPU sino aceleradores Tensix, con un formato de punto flotante por bloques (block-floating-point) propio de esa arquitectura.

El modelo mantiene la arquitectura y el conocimiento del base Qwen2.5-7B, pero redistribuye la precision: el bloque MLP se cuantiza a `bfloat4_b` (4 bits por bloque), la atencion a `bfloat8_b` (8 bits) y el resto de capas permanecen en `bf16`. Esto reduce el paquete a 6,269 GB empaquetados frente a los 9,121 GB de la variante BFP8 completa, con un coste medido de 0,05152 de KL media frente a BF16 en 8.184 posiciones de WikiText-2 y Wikipedia en coreano.

Su relevancia ahora es doble: por un lado demuestra un flujo de cuantizacion post-entrenamiento adaptado a un formato de hardware especifico (Tensix tiles, `tt-metal`, `ttnn`, `tt-forge`); por otro, publica cifras de rendimiento y consumo energetico reales sobre TT-QuietBox 2 con Blackhole p300c, incluyendo vatios y julios por token, lo que permite evaluar coste por token en inferencia de 7B fuera del ecosistema CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-7B), pesos empaquetados como Tensix tiles |
| Parametros totales | 7B (modelo base Qwen/Qwen2.5-7B); recuento no verificado en la ficha |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (`bfloat4_b` en MLP, `bfloat8_b` en atencion, `bf16` en el resto) y BFP8 (`bfloat8_b` en atencion y MLP, `bf16` en el resto) |
| Idiomas soportados | en (ingles declarado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como Tensix tiles (`bfp4-packed/`, `bfp8-packed/`); conversion a BF16 con `tensix-bfp-gptq` |
| Tamano del repositorio | 13,2 GB |
| Pipeline | text-generation |
| Libreria | transformers (metadatos); ejecucion via `tensix-runner` |
| Hardware objetivo | Tenstorrent Tensix NPU: Wormhole y Blackhole |
| Tamanos de paquete | BFP4: 6,269 GB; BFP8: 9,121 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-7B, un transformer decoder-only con atencion por query/key/value agrupadas y matrices de proyeccion SwiGLU en el MLP. Sobre esa base, Xylolabs no reentrena el modelo: aplica una cuantizacion post-entrenamiento orientada a los formatos de bloque nativos de Tensix, donde los valores se agrupan en bloques que comparten exponente (`bfloat4_b` y `bfloat8_b`). En la variante BFP4-MLP la precision se concentra donde mas impacta la fidelidad numerica (atencion y capas residuales en 8 y 16 bits) y se sacrifica en el MLP, que concentra la mayor parte de los parametros.

No hay datos publicados sobre volumen de tokens de entrenamiento, composicion del dataset ni fases de RLHF o DPO en la informacion proporcionada; esos detalles corresponden al modelo base Qwen2.5-7B y no se reproducen aqui. Como innovacion tecnica destacable, la ficha publica una validacion de fidelidad: la decodificacion greedy de 32 tokens coincide con `transformers` en 32/32 casos con 1 chip y con TP4, y en 31+1/32 con TP2, con un PCC minimo por capa de al menos 0,999806. Tambien se reporta la degradacion de calidad en KL media (0,05152 para BFP4 frente a 0,00133 para BFP8) medida sobre 8.184 posiciones repartidas entre WikiText-2 test y Wikipedia en coreano.

## Capacidades

- Generacion de texto autoregresiva en ingles, con la calidad derivada del modelo base Qwen2.5-7B.
- Razonamiento y resolucion de problemas de proposito general, heredados del base no cuantizado.
- Generacion de codigo y matematicas, en la medida en que las soporte el base Qwen2.5-7B; no hay benchmarks propios publicados.
- Inferencia con prefill y decode trazados sobre Tensix mediante `tensix-runner` y TT-NN.
- Ejecucion paralela con tensor parallel de 1, 2 y 4 chips en Blackhole mediante `FABRIC_1D_RING`.
- Dos niveles de precision seleccionables por carpeta: BFP4 (menor huella y mayor throughput) y BFP8 (mayor fidelidad numerica).
- Desempaquetado a BF16 para ejecucion o inspeccion con `tensix-bfp-gptq`.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes multi-paso, vision ni audio.

## Casos de uso

- Servicio de generacion de texto en ingles sobre aceleradores Tenstorrent: con un Blackhole p300c y el paquete BFP4 se obtienen 57,82 tok/s de decode en batch 1 (prefill de 4.296,26 tok/s) con 70,3 W de consumo, lo que permite desplegar un 7B en un nodo de bajo consumo sin GPU.
- Escalado horizontal con tensor parallel: la configuracion TP4 sobre TT-QuietBox 2 eleva el decode a 98,56 tok/s en 4 chips y el prefill a 9.194,18 tok/s, util para servir varios usuarios concurrentes en un mismo chasis.
- Procesado por lotes con restriccion energetica: los 1,206 J/token de la variante BFP4 con un chip son relevantes para centros con tarifas electricas altas o limites de refrigeracion, donde se prioriza energia por token sobre latencia.
- Evaluacion comparativa de cuantizacion en produccion: el par BFP4/BFP8 con KL medido permite escoger precision segun tolerancia de error, por ejemplo BFP8 para tareas de extraccion estructurada sensible a fidelidad y BFP4 para generacion abierta.
- Integracion en pipelines de inferencia con `tensix-runner` y kernels propios: el flujo `hf download` mas `tensix-runner run` reproduces el modelo con kernels externos, adecuado para equipos que despliegan sobre Wormhole o Blackhole en entornos propios.
- Reproducibilidad y auditoria de pesos: el paquete puede descomprimirse a BF16 y compararse contra el modelo original, lo que sirve para validar que la cuantizacion no introduce derivas en capas criticas (PCC minimo por capa de 0,999806).
- Investigacion sobre formatos de bloque en hardware no CUDA: el modelo ilustra una ruta de cuantizacion especifica de arquitectura, util como referencia para trasladar modelos 7B a NPUs Tensix.

## Benchmarks y rendimiento

Calidad de cuantizacion (KL media frente a BF16 sobre 8.184 posiciones de WikiText-2 test y Wikipedia en coreano):

| Variante | Precision | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---:|---:|
| BFP4-MLP | MLP `bfloat4_b`, atencion `bfloat8_b`, resto `bf16` | 6,269 | 0,05152 |
| BFP8 | Atencion y MLP `bfloat8_b`, resto `bf16` | 9,121 | 0,00133 |

Renderimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c con limite de placa de 180 W, batch 1, decode trazado sin MTP, TT-NN 0.83.0):

| Variante | Chips | Prefill pp512 (tok/s) | Decode tg128 (tok/s) | Decode d4096 (tok/s) | Decode sostenido (tok/s) | Potencia (W) | Energia (J/token) |
|---|---:|---:|---:|---:|---:|---:|---:|
| BFP4 | 1 | 4.296,26 | 57,82 | 53,67 | 58,27 | 70,3 | 1,206 |
| BFP4 | 2 | 6.756,73 | 77,41 | 71,04 | 79,36 | 120,3 | 1,516 |
| BFP4 | 4 | 9.194,18 | 98,56 | 87,61 | 100,76 | 214,7 | 2,131 |
| BFP8 | 1 | 3.811,71 | 43,33 | 41,24 | 44,02 | 74,2 | 1,686 |
| BFP8 | 2 | 6.195,61 | 59,71 | 57,11 | 64,23 | 133,3 | 2,076 |
| BFP8 | 4 | 7.443,09 | 86,39 | 76,51 | 89,24 | 229,8 | 2,575 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. Los unicos datos de fidelidad son los KL anteriores y la coincidencia greedy: 32/32 con 1 chip y TP4, 31+1/32 con TP2.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Wormhole o Blackhole; no es un checkout para GPU CUDA.
- VRAM: no aplica; la variante BFP4 ocupa 6,269 GB empaquetados y la BFP8 9,121 GB antes de cargar en los chips Tensix.
- Configuraciones medidas: 1, 2 y 4 chips Blackhole en TT-QuietBox 2, con consumo de placa entre 70,3 W y 229,8 W segun variante y numero de chips.
- No cabe en GPU de consumo: el formato de pesos es specifico de Tensix y requiere desempatado a un formato estandar para otro hardware.
- Despliegue: `tensix-runner` con kernels Tensix (`--kernels`), descarga con `hf download`; ejecucion y trazas via TT-NN 0.83.0, con soporte de tensor parallel `FABRIC_1D_RING` en TP2 y TP4.
- vLLM, llama.cpp, Ollama o TGI: no se documentan como soportados en la informacion disponible.
- Latencia y throughput: prefill pp512 de 4.296,26 a 9.194,18 tok/s y decode sostenido de 58,27 a 100,76 tok/s en BFP4; en BFP8, de 3.811,71 a 7.443,09 tok/s de prefill y de 44,02 a 89,24 tok/s de decode.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Calidad (KL a BF16) | Licencia |
|---|---|---:|---|---:|---|
| Xylolabs Qwen2.5-7B-Tenstorrent-Tensix BFP4-MLP | 7B (base) | no disponible | Tensix tiles, `bfloat4_b` + `bfloat8_b` | 0,05152 | Apache 2.0 |
| Xylolabs Qwen2.5-7B-Tenstorrent-Tensix BFP8 | 7B (base) | no disponible | Tensix tiles, `bfloat8_b` | 0,00133 | Apache 2.0 |
| Qwen/Qwen2.5-7B (base) | 7B | no disponible en la informacion | BF16, safetensors estandar | referencia (0) | Apache 2.0 |

No se dispone en la informacion proporcionada de comparativas con otras cuantizaciones 4/8 bits para Qwen2.5-7B en GPU (GPTQ, AWQ, GGUF) ni con modelos ejecutados en NPUs de otros fabricantes; por tanto, esa parte de la comparativa queda como no disponible.

## Limitaciones y advertencias

- Dependencia total del ecosistema Tenstorrent: los pesos son tiles Tensix; fuera de Wormhole o Blackhole solo se pueden usar tras desempaquetar a BF16, lo que elimina la ventaja de tamano.
- La variante BFP4-MLP multiplica por casi 40 el error KL respecto a BFP8 (0,05152 frente a 0,00133), por lo que puede degradar tareas sensibles a fidelidad numerica.
- El parametro `language` declarado es solo `en`, aunque la KL se midio tambien sobre Wikipedia en coreano; no hay garantia documentada de calidad multilingue.
- El rendimiento publicado usa batch 1 y decode trazado sin MTP; con lotes grandes o decodificacion especulativa las cifras pueden variar de forma significativa.
- Los resultados de coincidencia greedy (32/32, 31+1/32) son una comprobacion de 32 tokens, no una validacion exhaustiva de calidad; el modelo base no esta evaluado con benchmarks de tareas en la informacion disponible.
- Riesgo de alucinacion y sesgos propios de un 7B en ingles cuantizado, sin evaluacion especifica publicada para esta variante.
- Licencia Apache 2.0 heredada del base, con modificaciones anotadas en `NOTICE`; no se registran restricciones comerciales adicionales en la informacion disponible.
- Proyecto comunitario independiente: no esta afiliado, avalado ni patrocinado por Tenstorrent Inc.; Wormhole, Blackhole y Tensix son marcas de Tenstorrent Inc.
- Adopcion muy baja (28 descargas, 0 likes) y publicacion reciente: el soporte, los kernels y las herramientas asociadas no tienen el respaldo de un proyecto consolidado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Tenstorrent-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/qwen2.5-7b-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Herramientas de cuantizacion y desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Archivo de benchmarks del repositorio: https://huggingface.co/Xylolabs/Qwen2.5-7B-Tenstorrent-Tensix-BFP4-MLP/blob/main/BENCHMARKS.md
