# Xylolabs/Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix-BFP4-MLP

## Resumen
Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix-BFP4-MLP es una cuantizacion del modelo Mistral Ministral-3-14B-Instruct-2512-BF16, publicada por Xylolabs y optimizada para su ejecucion en NPUs Tenstorrent de arquitectura Tensix (Wormhole y Blackhole). El modelo conserva la torre de texto del Ministral original y descarta la torre de vision y su proyector, por lo que es un modelo exclusivamente de generacion de texto. Su proposito es ofrecer una version del modelo de 13.506 millones de parametros con pesos empaquetados en formatos de bloque flotante (bfloat4_b y bfloat8_b) que las NPUs Tensix pueden consumir directamente mediante tt-metal y ttnn.

La relevancia de esta ficha radica en que no es un modelo nuevo entrenado desde cero, sino un artefacto de despliegue para hardware especifico. Frente a las cuantizaciones habituales para GPU (GGUF, AWQ, GPTQ), aqui el formato objetivo es el block-floating-point nativo de Tenstorrent, con dos variantes: una BFP4 para las capas MLP y BFP8 para atencion, y otra BFP8 para atencion y MLP. El autor reporta una divergencia KL respecto a BF16 de 0,01849 (BFP4) y 0,00046 (BFP8) sobre 12.104 posiciones de texto en ingles y coreano.

El modelo base, Ministral-3-14B-Instruct-2512, es un transformer denso de Mistral AI con licencia Apache 2.0 y soporte para once idiomas. Esta version cuantizada mantiene esa licencia y esa cobertura idiomatica, pero su utilidad practica esta ligada a disponer de hardware Tenstorrent; en GPU convencional solo puede cargarse a traves de transformers en bfloat16, lo que anula la ventaja de compresion del artefacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (hereda la del Ministral-3-14B-Instruct-2512); pesos empaquetados en block floating point para Tensix |
| Parametros totales | 13.506.073.600 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | bfloat4_b (MLP) + bfloat8_b (atencion) con resto bf16; bfloat8_b (atencion y MLP) con resto bf16 |
| Idiomas soportados | en, fr, es, de, it, pt, nl, zh, ja, ko, ar |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors con metadatos de cuantizacion (quant4.json, model.safetensors.index.json); layouts ttnn.bfloat4_b y ttnn.bfloat8_b en destino |

## Arquitectura y entrenamiento
El modelo base es un transformer denso de Mistral AI, y esta publicacion no entrena pesos nuevos: aplica una cuantizacion post-entrenamiento de tipo block floating point sobre los pesos BF16 del modelo original. El autor describe el proceso como GPTQ sobre formatos BFP de Tensix, con dos exportaciones empaquetadas en carpetas independientes (`text-bfp4/` y `text-bfp8/`). En la variante BFP4, las capas MLP usan bfloat4_b y la atencion bfloat8_b, mientras que el resto de tensores permanece en bf16; en la variante BFP8, atencion y MLP usan bfloat8_b y el resto queda en bf16. El tamano empaquetado es de 10,576 GB para BFP4 y 15,609 GB para BFP8.

La innovacion tecnica no esta en el entrenamiento sino en el empaquetado y la verificacion para el acelerador. El repositorio incluye scripts `pack_tensix.py` y `verify_grid.py`, y el autor reporta que en dispositivo 32 tokens greedy coinciden con transformers sobre los mismos pesos, y que las capas 0, 20 y 39 presentan un PCC de al menos 0,99996. La torre de vision y su proyector se excluyen explicitamente, de modo que el artefacto es solo de texto. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades
- Generacion de texto en once idiomas (en, fr, es, de, it, pt, nl, zh, ja, ko, ar).
- Razonamiento y respuesta a instrucciones, heredados del modelo Instruct base.
- Conversacion multi-turno mediante plantilla de chat (`apply_chat_template`).
- Generacion de codigo y matematicas, en la medida en que lo soporte el modelo base (no verificado en esta ficha).
- Tool calling y function calling: no disponible en la informacion proporcionada para esta version.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Vision: no soportada (la torre de vision y el proyector se han eliminado).
- Modo thinking o etiquetas think: no disponible en la informacion proporcionada.

## Casos de uso
- Despliegue en NPUs Tenstorrent Blackhole: el caso principal. El modelo esta empaquetado para ejecutarse en tt-metal y ttnn sobre Wormhole y Blackhole, con metricas reportadas en TT-QuietBox 2 (prefill pp512 de 2.937 tok/s y decodificacion tg128 de 20,4 tok/s en la variante BFP8).
- Servicio de generacion de texto en ingles y coreano con requisitos de calidad cercanos a BF16: la variante BFP8 presenta una KL media de 0,00046, lo que la hace adecuada cuando se necesita fidelidad alta respecto al modelo original.
- Evaluacion de cuantizacion BFP en hardware Tensix: util para equipos que comparan BFP4 frente a BFP8 en terminos de calidad (KL) y rendimiento antes de fijar una configuracion de produccion.
- Prototipado de asistentes multilingues en entornos con aceleradores Tenstorrent: al cubrir once idiomas, sirve para validar pipelines de chat en fr, es, de, it, pt, nl, zh, ja, ko y ar sobre esta plataforma.
- Investigacion en eficiencia energetica: el autor reporta 76,1 W de consumo en decodificacion en un chip Blackhole, dato relevante para estudios de coste por token en inferencia.
- Integracion en pipelines de transformers para validacion cruzada: los mismos pesos pueden cargarse en bfloat16 con `AutoModelForCausalLM` para comparar salidas contra la ejecucion en dispositivo.
- Generacion de codigo y tareas de instruccion en entornos de desarrollo con NPU Tenstorrent: siempre que se acepte el limite de que no hay torre de vision ni tool calling documentado.

## Benchmarks y rendimiento

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2), variante BFP8, batch 1, decodificacion trazada sin MTP, relojes de fabrica, media de 3 ejecuciones:

| Metrica | Valor |
|---|---|
| Prefill pp512 (tok/s) | 2.937 |
| Primer token con prompt de 512 tokens (ms) | 174,3 |
| Decodificacion tg128 (tok/s) | 20,4 |
| Decodificacion a profundidad 4096 (tok/s) | 19,6 |
| Consumo en decodificacion (W) | 76,1 |

Calidad de cuantizacion respecto a BF16 (KL media sobre 12.104 posiciones de WikiText-2 test y Wikipedia en coreano, texto plano y con plantilla de chat):

| Carpeta | Formatos | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|---|
| text-bfp4 | MLP bfloat4_b, atencion bfloat8_b, resto bf16 | 10,576 | 0,01849 |
| text-bfp8 | Atencion y MLP bfloat8_b, resto bf16 | 15,609 | 0,00046 |

El autor fija un limite de KL media de 1,5 veces la referencia Q4_K_M. No se han publicado en la informacion disponible resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) para esta cuantizacion.

## Requisitos de hardware
- Hardware objetivo: NPUs Tenstorrent Tensix, familias Wormhole y Blackhole. Las metricas se han medido en un chip Blackhole de una placa p300c (TT-QuietBox 2).
- Tamano de pesos empaquetados: 10,576 GB (BFP4) y 15,609 GB (BFP8), lo que condiciona la memoria DRAM disponible en el dispositivo.
- Memoria en GPU: no aplica como requisito principal; en GPU convencional el modelo se carga en bfloat16 (aproximadamente 27 GB de pesos) mediante transformers, sin aprovechar los formatos BFP.
- GPU recomendadas para la ruta transformers: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: no confirmado. En bfloat16, 13.506 millones de parametros requieren alrededor de 27 GB, por encima de las GPU de consumo con 24 GB; no se documenta una ruta GGUF ni Ollama.
- Opciones de despliegue: tt-metal (v0.81.1 para tt-transformers, con `--use_hf_rope`), tt-NN 0.83.0, tt-forge, y transformers con `AutoModelForCausalLM` en bfloat16.
- Software de referencia reportado: KMD 2.12.0, firmware 19.15.0, tensix-runner commit 5fd3503.
- Latencia y throughput: primer token en 174,3 ms con prompt de 512 tokens; decodificacion de 20,4 tok/s a 128 tokens y 19,6 tok/s a profundidad 4096 (variante BFP8).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Ministral-3-14B BFP4/BFP8 (este) | 13.506 M | no disponible | Tensix BFP4/BFP8 | apache-2.0 | Hugging Face, 157 descargas |
| mistralai/Ministral-3-14B-Instruct-2512-BF16 | 13.506 M | no disponible | safetensors BF16 | apache-2.0 | Hugging Face (modelo base) |
| Cuantizaciones GGUF/AWQ/GPTQ de Ministral-3-14B | 13.506 M | no disponible | GGUF, AWQ, GPTQ | depende del publicador | no disponible en la informacion proporcionada |

La comparacion relevante es interna: frente al modelo base BF16, esta version reduce el tamano empaquetado a 10,576 GB (BFP4) o 15,609 GB (BFP8) y anade dependencia de hardware Tenstorrent. Frente a cuantizaciones para GPU, no son intercambiables: los formatos BFP de Tensix no se ejecutan en CUDA sin conversion. No se dispone de datos de benchmarks de tareas que permitan comparar calidad con alternativas.

## Limitaciones y advertencias
- Dependencia de hardware: los formatos bfloat4_b y bfloat8_b estan pensados para NPUs Tensix; en GPU la unica ruta documentada es cargar en bfloat16, lo que elimina la ventaja de compresion.
- Sin vision: la torre de vision y su proyector se han eliminado, por lo que no admite entradas de imagen.
- Sin datos de tool calling, agentes ni modo thinking en la informacion disponible; no deben asumirse.
- Longitud de contexto no documentada en esta ficha; conviene consultar la model card del modelo base antes de usarlo con prompts largos.
- Riesgo de alucinacion: inherente al modelo base; la cuantizacion anade una divergencia medible (KL media de 0,01849 en BFP4 frente a 0,00046 en BFP8), por lo que BFP4 puede degradar mas la fidelidad.
- Cobertura de la evaluacion de calidad limitada a ingles y coreano (WikiText-2 y Wikipedia coreana); el resto de idiomas no esta cubierto por la tabla de KL.
- Licencia Apache 2.0 permite uso comercial, pero el despliegue practico exige cumplir las condiciones de tt-metal y del firmware de Tenstorrent.
- Repositorio con 157 descargas y 0 likes en el momento de la consulta; ecosistema pequeno y poca validacion externa.
- Las metricas de rendimiento provienen de una unica configuracion (un chip Blackhole, batch 1, relojes de fabrica) y no deben extrapolarse a otras placas o tamanos de batch.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Codigo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runner de referencia: https://github.com/XylolabsInc/tensix-runner
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- tt-metal: https://github.com/tenstorrent/tt-metal
- Benchmarks del autor: BENCHMARKS.md en el repositorio del modelo
- Licencia: LICENSE en el repositorio del modelo
