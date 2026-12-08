# Xylolabs/Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix

## Resumen

Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix es una cuantizacion del modelo Ministral-3-14B-Instruct-2512-BF16 de Mistral AI, publicada por Xylolabs y optimizada especificamente para aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole). El modelo original es un transformer denso de 14.000 millones de parametros orientado a generacion de texto e instrucciones, y esta version redistribuye sus pesos en formatos de coma flotante por bloques (block floating point, BFP) compatibles con la pila tt-metal / TTNN.

La relevancia de esta ficha reside en que no se trata de un modelo nuevo en cuanto a capacidades, sino de un artefacto de despliegue para hardware NPU alternativo a GPU. Xylolabs ofrece dos carpetas: una variante BFP4 (MLP en bfloat4_b, atencion en bfloat8_b, resto en bf16) de 10,576 GB empaquetados y una variante BFP8 (atencion y MLP en bfloat8_b, resto en bf16) de 15,609 GB. Ambas eliminan la torre de vision y su proyector, por lo que solo conservan el decodificador de texto.

La licencia es Apache 2.0, heredada del modelo base, lo que facilita el uso comercial. La cuantizacion se valida mediante divergencia KL frente a BF16 sobre 12.104 posiciones de texto en ingles y coreano, con un limite de 1,5 veces la referencia Q4_K_M. El repo completo ocupa 51,4 GB e incluye scripts de empaquetado y verificacion para Tensix.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (decodificador de texto; torre de vision eliminada en esta exportacion) |
| Parametros totales | 14.000 millones (modelo base) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | bfloat4_b, bfloat8_b y bf16 (block floating point); carpetas text-bfp4 y text-bfp8 |
| Idiomas soportados | en, fr, es, de, it, pt, nl, zh, ja, ko, ar |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con metadatos quant4.json / index.json para Tensix) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 14.000 millones de parametros del linaje Ministral de Mistral AI, disenado para seguir instrucciones y generar texto. Esta exportacion no reentrena el modelo: parte de los pesos BF16 de mistralai/Ministral-3-14B-Instruct-2512-BF16 y aplica una cuantizacion post-entrenamiento en formatos block floating point propios de Tenstorrent. La torre de vision y su proyector se descartan, de modo que el artefacto resultante es exclusivamente de texto.

La innovacion tecnica esta en el pipeline de cuantizacion (repositorio tensix-bfp-gptq) y en la integracion con tt-metal v0.81.1 y tt-transformers, que requiere el flag `--use_hf_rope`. Los pesos se empaquetan en layouts TILE y configuraciones de memoria DRAM de TTNN. La validacion de calidad se hace por divergencia KL frente a BF16 sobre 12.104 posiciones (WikiText-2 test y Wikipedia en coreano, con y sin plantilla de chat): 0,01849 para BFP4 y 0,00046 para BFP8. No se detallan en la informacion disponible los datos de entrenamiento originales, el numero de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y seguimiento de instrucciones en el decodificador del modelo base.
- Razonamiento y respuesta conversacional multi-turno mediante plantilla de chat.
- Soporte multilingue en once idiomas: ingles, frances, espanol, aleman, italiano, portugues, neerlandes, chino, japones, coreano y arabe.
- Capacidad de codigo y matematicas heredada del modelo base (no verificada con benchmarks en esta exportacion).
- Sin vision: la torre de vision y el proyector se han eliminado en esta cuantizacion.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada para esta exportacion.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en hardware Tenstorrent: el caso principal es ejecutar inferencia de texto en NPU Wormhole o Blackhole usando tt-metal y tt-transformers, sustituyendo GPU en entornos con esa infraestructura.
- Servicio de chat multilingue: al cubrir once idiomas, puede atender conversaciones en espanol, frances, aleman, arabe o coreano con un unico modelo y plantilla de chat.
- Generacion de texto en produccion con presupuesto de memoria ajustado: la variante BFP4 ocupa 10,576 GB empaquetados, lo que reduce la huella frente a BF16.
- Prototipado e investigacion en aceleradores: los scripts `pack_tensix.py` y `verify_grid.py` permiten validar el empaquetado de matrices y la fidelidad numerica en Tensix.
- Evaluacion de cuantizacion BFP: util para estudiar el impacto de bfloat4_b y bfloat8_b en calidad mediante la metrica KL publicada.
- Pipelines de generacion de texto sin vision: al eliminar la torre de vision, encaja en flujos puramente textuales donde no se necesita procesamiento de imagenes.
- Inferencia por lotes en entornos de investigacion: con `device_map="auto"` y transformers puede ejecutarse en GPU para validacion antes de portar a Tensix.

## Benchmarks y rendimiento

| Variante | Tamano empaquetado (GB) | Divergencia KL media vs BF16 |
|---|---|---|
| text-BFP4 | 10,576 | 0,01849 |
| text-BFP8 | 15,609 | 0,00046 |

La KL se mide sobre 12.104 posiciones de ingles y coreano (WikiText-2 test, Wikipedia en coreano), con y sin plantilla de chat, con limite de 1,5 veces la referencia Q4_K_M. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent Tensix (Wormhole, Blackhole) con tt-metal v0.81.1.
- Memoria: la variante BFP4 empaquetada ocupa 10,576 GB y la BFP8 15,609 GB; el repo completo 51,4 GB.
- GPU para validacion: puede cargarse con transformers usando `dtype="bfloat16"` y `device_map="auto"`; se requiere VRAM suficiente para los pesos BF16 resultantes de la carga.
- Cabe en GPU de consumo: no disponible en la informacion proporcionada (depende de la VRAM y de la precision de carga).
- Opciones de despliegue: tt-transformers sobre tt-metal, transformers para validacion, scripts propios de empaquetado en Tensix.
- Latencia y throughput: no disponibles en la informacion proporcionada; el demo de rendimiento se ejecuta con `simple_text_demo.py` en batch-1.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / hardware |
|---|---|---|---|---|
| Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix (este) | 14B | no disponible | Apache 2.0 | safetensors BFP4/BFP8 para Tensix |
| mistralai/Ministral-3-14B-Instruct-2512-BF16 (base) | 14B | no disponible | Apache 2.0 | safetensors BF16 |
| Referencia Q4_K_M (mencionada en la model card) | 14B | no disponible | no disponible | cuantizacion Q4_K_M |

No se dispone de datos de rendimiento comparativo con otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- La torre de vision y el proyector se han eliminado: no admite entradas de imagen.
- Es una cuantizacion: la variante BFP4 introduce una divergencia KL de 0,01849 frente a BF16, mayor que la BFP8 (0,00046).
- Requiere hardware Tenstorrent y tt-metal v0.81.1 con `--use_hf_rope`; no es un artefacto generico para cualquier runtime.
- La validacion de calidad solo cubre ingles y coreano; el resto de idiomas no esta verificado en la metrica KL.
- Riesgo de alucinacion y sesgos del modelo base: no documentados en la informacion disponible.
- Licencia Apache 2.0, pero el modelo base anade la restriccion de no usar el modelo de forma que infrinja derechos de terceros, incluida propiedad intelectual.
- Longitud de contexto y soporte de tool calling no confirmados en esta exportacion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Codigo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- tt-metal: https://github.com/tenstorrent/tt-metal
- Benchmarks del repo: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-Tenstorrent-Tensix/blob/main/LICENSE
