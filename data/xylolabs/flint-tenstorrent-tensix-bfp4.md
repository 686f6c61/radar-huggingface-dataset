# Xylolabs/flint-Tenstorrent-Tensix-BFP4

## Resumen

`Xylolabs/flint-Tenstorrent-Tensix-BFP4` es una version cuantizada del modelo base `RecursiveSI/flint`, publicada por Xylolabs para ejecutarse en aceleradores NPU de Tenstorrent (arquitecturas Wormhole y Blackhole, nucleos Tensix). El modelo mantiene la tarea de generacion de texto del original y se distribuye empaquetado en formato tile-packed (`bfp4-packed/`) compatible con el stack `tt-metal`/`ttnn`/`tt-forge`.

La cuantizacion emplea formato de bloque en coma flotante (`bfloat4_b`, BFP4) aplicado a las proyecciones de atencion, las capas MLP y los expertos enrutados y compartidos, mientras que el resto de tensores permanece en `bfloat16`. El repositorio ocupa 23,330 GB empaquetado y reporta una divergencia media de KL de 0,374 frente a la referencia BF16, medida sobre 16.320 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano).

Su relevancia radica en que permite desplegar un modelo de pesos abiertos sobre hardware NPU alternativo a GPU, con una licencia permisiva Apache 2.0 y un flujo de trabajo documentado para desempaquetar los pesos a una rejilla `safetensors` y ejecutarlos en Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla variante; el empaquetado menciona atencion, MLP y expertos enrutados/compartidos, lo que indica estructura MoE) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (`bfloat4_b`) en atencion, MLP y expertos; `bfloat16` en el resto |
| Idiomas soportados | no disponible (la evaluacion KL cubre ingles y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` empaquetado en tiles (`bfp4-packed/`), desempaquetable a rejilla BF16 `safetensors` |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura del modelo base `RecursiveSI/flint` ni sobre su proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO). La model card de esta variante solo describe el proceso de cuantizacion: los tensores de atencion, MLP y expertos (enrutados y compartidos) se convierten a `bfloat4_b` mediante un esquema de block floating point orientado a los nucleos Tensix, y el resto de pesos se conserva en `bfloat16`.

El empaquetado en tiles (`bfp4-packed/`) esta pensado para el stack de Tenstorrent (`tt-metal`, `ttnn`, `tt-forge`) y puede revertirse a una rejilla BF16 compatible con Transformers mediante la herramienta `tensix_bfp.packed unpack`. La verificacion de calidad se realiza con una metrica de KL media frente a la referencia BF16 (0,374), con un limite establecido de 1,5 veces la referencia Q4_K_M.

## Capacidades

- Generacion de texto en modo `text-generation`.
- Ejecucion sobre NPU Tenstorrent Tensix (Wormhole y Blackhole) mediante `tt-metal`/`ttnn`/`tt-forge`.
- Compatibilidad con Transformers 5.22.2 o superior tras desempaquetar los pesos a rejilla BF16.
- Soporte de plantilla de chat (la evaluacion KL incluye texto plano y con plantilla de chat).
- Capacidades multilingues: no disponibles; la evaluacion cubre ingles y coreano.
- Tool calling, agentes, modo thinking, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue en hardware Tenstorrent: ejecutar generacion de texto sobre NPUs Wormhole o Blackhole usando el runner `XylolabsInc/tensix-runner`, aprovechando el empaquetado tile-native para evitar conversiones en tiempo de ejecucion.
- Evaluacion de cuantizacion BFP4: usar el modelo como referencia para medir el impacto de `bfloat4_b` en tareas de generacion, comparando la KL de 0,374 frente a BF16 y frente a Q4_K_M.
- Investigacion en formatos block floating point: analizar como afecta la cuantizacion selectiva (solo atencion, MLP y expertos) a la calidad del modelo base `RecursiveSI/flint`.
- Integracion en pipelines de Transformers: desempaquetar `bfp4-packed/` a rejilla BF16 y cargar el modelo con Transformers 5.22.2+ para prototipado en GPU o CPU.
- Servicio de generacion de texto en entornos con NPU dedicada: reducir la dependencia de GPU en infraestructura de inferencia con licencia Apache 2.0.
- Reproduccion de benchmarks: utilizar `BENCHMARKS.md` y los scripts `pack_tensix.py` y `verify_grid.py` para validar la fidelidad de la cuantizacion en nuevos conjuntos de datos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tamano empaquetado | 23,330 GB |
| KL media frente a BF16 | 0,374 |
| Conjunto de evaluacion KL | 16.320 posiciones (WikiText-2 test y Wikipedia en coreano, texto plano y con plantilla de chat) |
| Limite de referencia | 1,5 veces la KL de Q4_K_M |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del repositorio es de 23,3 GB empaquetado, pero no se especifica el consumo en ejecucion.
- GPU recomendadas: no aplica como destino principal; el modelo esta orientado a NPU Tenstorrent Tensix (Wormhole y Blackhole).
- Compatibilidad con GPU consumer: no disponible; tras desempaquetar a BF16 el peso en memoria seria sustancialmente mayor que el empaquetado.
- Opciones de despliegue: `tt-metal`/`ttnn`/`tt-forge` con `XylolabsInc/tensix-runner`; Transformers 5.22.2+ tras desempaquetar con `tensix_bfp.packed unpack`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Destino |
|---|---|---|---|---|---|
| Xylolabs/flint-Tenstorrent-Tensix-BFP4 | no disponible | no disponible | BFP4 + BF16 | Apache 2.0 | NPU Tenstorrent |
| RecursiveSI/flint (base) | no disponible | no disponible | BF16 | Apache 2.0 | GPU/CPU |
| Referencia Q4_K_M (mencionada en la model card) | no disponible | no disponible | Q4_K_M | no disponible | GPU/CPU |

No se dispone de datos de rendimiento de tareas para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia de KL de 0,374 frente a BF16; puede degradar la calidad en tareas sensibles a precision.
- No se documentan sesgos conocidos ni riesgos de alucinacion especificos del modelo base.
- Idiomas soportados no disponibles; la evaluacion solo cubre ingles y coreano.
- Longitud de contexto no disponible.
- El modelo esta empaquetado en formato tile-native para Tenstorrent; usarlo fuera de ese stack requiere desempaquetar a BF16, lo que aumenta el consumo de memoria.
- Requiere Transformers 5.22.2 o superior para el quickstart.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- Licencia Apache 2.0 permisiva para uso comercial, con los cambios documentados en `NOTICE`.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/flint-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/RecursiveSI/flint
- Runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/flint-tenstorrent-tensix/
- Benchmarks: ./BENCHMARKS.md (en el repositorio del modelo)
