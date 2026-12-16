# Xylolabs/Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix-BFP4-MLP

## Resumen

Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix-BFP4-MLP es una versión cuantizada del modelo Mistral AI Ministral-3-14B-Instruct-2512-BF16, publicada por Xylolabs y empaquetada específicamente para las NPU Tenstorrent Tensix (arquitecturas Wormhole y Blackhole). El modelo conserva únicamente la torre de texto: la torre de visión y su proyector han sido eliminados del export. La cuantización emplea formatos de coma flotante en bloques (block floating point) propios de Tensix: `bfloat4_b` para las capas MLP y `bfloat8_b` para las capas de atención, mientras que el resto de pesos permanece en bf16.

La relevancia de esta ficha radica en que no es un modelo nuevo, sino un artefacto de despliegue optimizado para hardware no-GPU. El repositorio incluye dos variantes empaquetadas (BFP4, de 10,593 GB, y BFP8, de 15,627 GB), cada una en su propia carpeta, junto con métricas de divergencia KL frente al modelo BF16 de referencia y datos de rendimiento medidos sobre un Blackhole p300c. Es un proyecto comunitario independiente, sin afiliación con Tenstorrent Inc., distribuido bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Ministral-3-14B-Instruct-2512); export de solo texto, sin torre de visión ni proyector |
| Parametros totales | 14B (según el nombre del modelo base; el recuento de parámetros del repo no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | BFP4: MLP en `bfloat4_b`, atención en `bfloat8_b`, resto en bf16. BFP8: atención y MLP en `bfloat8_b`, resto en bf16 |
| Idiomas soportados | en, fr, es, de, it, pt, nl, zh, ja, ko, ar |
| Licencia | Apache 2.0 (con la cláusula adicional del modelo base sobre no infringir derechos de terceros) |
| Formato de pesos | safetensors empaquetado en tiles (tile-packed) para Tensix; se puede desempaquetar a rejilla BF16 safetensors para Transformers |

## Arquitectura y entrenamiento

El modelo subyacente es Ministral-3-14B-Instruct-2512 de Mistral AI, un transformer de 14.000 millones de parámetros ajustado para instrucciones. Xylolabs no ha entrenado el modelo desde cero: ha aplicado un proceso de cuantización block floating point (etiquetado como GPTQ en el nombre del repositorio `tensix-bfp-gptq`) y ha reempaquetado los tensores en el diseño de tiles que esperan las NPU Tensix mediante las herramientas `tt-metal`, `ttnn` y `tt-forge`. La torre de visión y su proyector se han descartado, por lo que el artefacto es estrictamente de generación de texto.

La innovación técnica principal es el uso de `bfloat4_b` y `bfloat8_b`, formatos de bloque propios de Tensix que reducen el ancho de bit de las matrices sin salir del dominio de coma flotante. El autor reporta la divergencia KL media frente al BF16 sobre 12.104 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano y con plantilla de chat: 0,01849 para BFP4 y 0,00046 para BFP8, con un límite de KL media fijado en 1,5 veces la referencia Q4_K_M. El proceso de cuantización se documenta en el repositorio `XylolabsInc/tensix-bfp-gptq` y los cambios respecto al modelo base en el fichero `NOTICE`. No se dispone de datos sobre el corpus de entrenamiento original, el número de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto en once idiomas: inglés, francés, español, alemán, italiano, portugués, neerlandés, chino, japonés, coreano y árabe.
- Razonamiento y seguimiento de instrucciones, heredados del ajuste instruct del modelo base.
- Generación de código y matemáticas (capacidad del modelo base; no se aportan benchmarks específicos en esta ficha).
- Capacidades multilingües amplias, con cobertura verificada en la evaluación KL para inglés y coreano.
- Sin capacidades de visión: la torre de visión y el proyector fueron eliminados en el export.
- Soporte de tool calling, agentes y modo de razonamiento extendido: no disponible en la información proporcionada para este artefacto concreto.
- Ejecución nativa en NPU Tenstorrent Wormhole y Blackhole mediante `tt-metal` y `tt-transformers`.

## Casos de uso

- Inferencia de texto en servidores con NPU Tenstorrent: el modelo está empaquetado en tiles para Wormhole y Blackhole, de modo que se puede desplegar en plataformas TT-QuietBox sin GPU, usando `tt-metal` v0.81.1 con `--use_hf_rope`.
- Asistentes multilingües en entornos europeos: la cobertura de once idiomas, incluidos los cinco principales de la UE más neerlandés, permite atender consultas en español, francés, alemán, italiano y portugués con un único modelo.
- Generación de texto en el borde o en clústeres de bajo consumo: la variante BFP4 ocupa 10,593 GB empaquetada y el autor reporta 76,1 W de consumo en decodificación sobre Blackhole p300c, lo que la hace adecuada para despliegues con restricciones energéticas.
- Evaluación y desarrollo de pipelines de cuantización: el repositorio sirve como referencia para validar la pérdida de calidad de BFP4 y BFP8 frente a BF16 midiendo KL sobre WikiText-2 y Wikipedia coreana.
- Integración en aplicaciones de chat con plantilla de conversación: el modelo se ha evaluado tanto en texto plano como con plantilla de chat, por lo que es apto para asistentes conversacionales multi-turno.
- Prototipado en Transformers: el comando `python -m tensix_bfp.packed unpack` permite desempaquetar la carpeta tile-packed a una rejilla BF16 safetensors y cargarla en Transformers para pruebas fuera de la NPU.
- Procesamiento de documentos en árabe y lenguas asiáticas (chino, japonés, coreano): la evaluación KL incluye coreano y el modelo base declara soporte para esos idiomas.

## Benchmarks y rendimiento

Rendimiento medido en Tenstorrent Blackhole (TT-QuietBox 2, p300c, batch 1, decodificación trazada simple, MTP desactivado, `tensix-runner` commit `5fd3503` sobre TT-NN 0.83.0):

| Metrica | Valor (variante BFP8) |
|---|---|
| Prefill pp512 | 2.937 tok/s |
| Primer token con prompt de 512 tokens | 174,3 ms |
| Decodificación tg128 | 20,4 tok/s |
| Decodificación a profundidad 4096 | 19,6 tok/s |
| Potencia en decodificación | 76,1 W |

Calidad de cuantización (KL media frente a BF16 sobre 12.104 posiciones de inglés y coreano):

| Variante | Tamano empaquetado (GB) | KL media a BF16 |
|---|---:|---:|
| Xylolabs text-BFP4 | 10,593 | 0,01849 |
| Xylolabs text-BFP8 | 15,627 | 0,00046 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor indica que la salida greedy-32 coincide con Transformers.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix, concretamente Wormhole y Blackhole. No es un artefacto pensado para GPU.
- VRAM: no aplica en el sentido habitual; el modelo consume memoria de la NPU Tensix. El tamaño empaquetado es de 10,593 GB (BFP4) y 15,627 GB (BFP8).
- GPU recomendadas: no disponible. El repositorio no documenta despliegue en GPU; para Transformers sería necesario desempaquetar a BF16, lo que implica aproximadamente el tamaño del modelo base de 14B en bf16.
- Cabe en GPU de consumo: no disponible para el formato empaquetado; la versión desempaquetada a BF16 requeriría memoria de GPU acorde a un modelo de 14B en bf16.
- Opciones de despliegue: `tt-metal` v0.81.1 con `models/tt_transformers/demo/simple_text_demo.py --use_hf_rope` y variable `HF_MODEL`; `tt-transformers` (requiere `--use_hf_rope`); `tensix-runner`; y Transformers tras desempaquetar con `tensix_bfp.packed unpack`.
- Latencia y throughput: 174,3 ms hasta el primer token con prompt de 512 tokens, 2.937 tok/s de prefill y 20,4 tok/s de decodificación en Blackhole p300c con batch 1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs Ministral-3-14B Tensix BFP4 (este) | 14B | no disponible | safetensors tile-packed, NPU Tensix | Apache 2.0 | Solo texto, KL 0,01849 frente a BF16 |
| Xylolabs Ministral-3-14B Tensix BFP8 | 14B | no disponible | safetensors tile-packed, NPU Tensix | Apache 2.0 | Solo texto, KL 0,00046 frente a BF16, 15,627 GB |
| mistralai/Ministral-3-14B-Instruct-2512-BF16 | 14B | no disponible | safetensors BF16, GPU/CPU | Apache 2.0 | Modelo base, incluye torre de visión |
| Referencia Q4_K_M mencionada por el autor | no disponible | no disponible | cuantización de 4 bits | no disponible | Usada como umbral de KL (1,5x) |

## Limitaciones y advertencias

- Sin capacidades de visión: la torre de visión y el proyector se han eliminado, por lo que no se puede usar para tareas multimodal.
- Dependencia fuerte de hardware Tenstorrent: los pesos están empaquetados en tiles para Tensix y no se cargan directamente en GPU ni en llama.cpp sin desempaquetar.
- Versiones concretas requeridas: `tt-metal` v0.81.1 y `--use_hf_rope`; `tt-transformers` también exige `--use_hf_rope`. Otras versiones pueden no funcionar.
- La variante BFP4 introduce una divergencia KL media de 0,01849 frente a BF16, órdenes de magnitud mayor que BFP8 (0,00046); para tareas sensibles a la precisión conviene usar BFP8.
- La evaluación de calidad KL solo cubre inglés y coreano; no hay verificación publicada para el resto de idiomas declarados.
- Licencia Apache 2.0 con la cláusula adicional del modelo base: no se puede usar de forma que infrinja, se apropie indebidamente o vulnere derechos de terceros, incluidos derechos de propiedad intelectual.
- Proyecto comunitario independiente: no está afiliado, respaldado ni patrocinado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- No se han publicado datos sobre sesgos, riesgo de alucinación ni límites de contexto en la información disponible.
- El recuento de parámetros del repositorio no está verificado; el tamaño de 14B procede del nombre del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runner de inferencia: https://github.com/XylolabsInc/tensix-runner
- Benchmarks completos: fichero `BENCHMARKS.md` dentro del repositorio de Hugging Face
