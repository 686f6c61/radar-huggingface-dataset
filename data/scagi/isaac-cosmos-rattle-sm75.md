# ScAGI/isaac-cosmos-rattle-sm75

## Resumen

isaac-cosmos-rattle-sm75 es un repositorio experimental de ScAGI que documenta y publica artefactos de dos proyectos combinados: la ejecucion local del modelo pretrenado NVIDIA Cosmos-H-Dreams (un world model de tabla quirurgica de 2.13B parametros del Johns Hopkins University para dVRK) sobre una GPU consumer de 6 GB (RTX 2060, arquitectura `sm_75`), y el desarrollo de pruebas formales verificadas por maquina con Rattle para un codec compacto de buffers asociado a NVIDIA Isaac for Healthcare.

El proposito del repositorio no es distribuir pesos de un modelo nuevo, sino demostrar que el checkpoint oficial de Cosmos-H-Dreams puede ejecutarse en FP16 con offloading de bloques DiT a CPU en hardware modesto, y que ciertas propiedades del codec compacto y del sustema de offloading quedan verificadas formalmente con cero obligaciones no probadas (`ZERO --unproved`).

Es relevante para desarrolladores e investigadores interesados en inferencia de world models en VRAM limitada, tecnicas de offloading parcial a CPU, verificacion formal aplicada a pipelines de IA y reproduccion de resultados con hashes SHA-256 verificables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) de Cosmos-H-Dreams con 28 bloques DiT; world model condicionado por trayectorias de acciones |
| Parametros totales | 2.13B (modelo Cosmos-H-Dreams referenciado); no disponible para otros componentes del repo |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (es un modelo de generacion de video por difusion, no un LLM de contexto textual) |
| Tipos de cuantizacion | no disponible; ejecucion documentada en FP16 (pesos oficiales en BF16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (README menciona checkpoints oficiales de `nvidia/Cosmos-H-Dreams` y `lightx2v/Autoencoders` verificados por SHA-256, pero el repo no aloja pesos) |

## Arquitectura y entrenamiento

El componente principal es NVIDIA Cosmos-H-Dreams, un world model de tabla quirurgica para el sistema quirurgico da Vinci Research Kit (dVRK) desarrollado en el Johns Hopkins University. Se trata de un Diffusion Transformer con 28 bloques DiT, condicionado por trayectorias de acciones de 44 dimensiones (dVRK action chunk), capaz de generar rollouts de video de hasta 45 frames a 288x512 respetando una trayectoria de acciones dada.

El repositorio no entrena un modelo nuevo: publica el pipeline de inferencia y los artefactos. La innovacion tecnica destacable es el offloading parcial de bloques DiT a CPU (`offload_compat.py`), que mantiene 28 bloques residentes en memoria RAM y libera VRAM suficiente para ejecutar el modelo en una RTX 2060 de 6 GB. Segun el README, la conservacion de VRAM es de aproximadamente `(28 - 1) * 138 MiB = 3,726 MiB`. Tambien se documenta paridad de RoPE en PyTorch puro, verificacion byte a byte de checkpoints contra `nvidia/Cosmos-H-Dreams@cd02fd05` y `lightx2v/Autoencoders@043793f3`, y un conjunto de pruebas formales con Rattle/AnTT sobre el codec compacto de buffers (`compact_codec.rt`, `compact_face.rt`, `IsaacCosmosBounds.antt`) con 11 exportaciones `extern "C"` y cero clausulas `requires` sin verificar.

## Capacidades

- Generacion condicionada de video quirurgico simulado mediante trayectorias de acciones dVRK (hasta 45 frames a 288x512).
- Rollout secuencial por pasos autorregresivos (`AR steps`) con ventana y sink KV verificados como disjuntos.
- Inferencia en hardware consumer de 6 GB mediante offloading de bloques DiT a CPU.
- Verificacion formal de propiedades del codec compacto: biyeccion `i32 <-> u16`, rechazo fail-closed de valores fuera de rango, colapso de caras cortadas a `(a, a, a)`.
- Verificacion formal de conservacion de VRAM bajo offloading y de cotas de chunks de accion dVRK-44.
- Generacion de rollouts contrafactuales controlados por entradas de acciones distintas de la trayectoria oficial.
- Salida de artefactos MP4 junto con hashes SHA-256 y pruebas `.antt`/`.rt` inspeccionables.
- No documenta capacidades de tool calling, razonamiento textual ni multilingue: es un world model de video, no un LLM.

## Casos de uso

- Investigacion sobre inferencia de world models en VRAM reducida: se puede reproducir la ejecucion completa de Cosmos-H-Dreams en una RTX 2060 siguiendo el pipeline y comparar tiempos y consumo de VRAM con los documentados (peak alloc 2.6 GiB, peak reserved 3.1 GiB, 52 s de rollout).
- Validacion de politicas quirurgicas simuladas: las trayectorias de acciones dVRK pueden variarse para generar rollouts contrafactuales y comparar visualmente con la trayectoria oficial de knot-tying (el README reporta un delta medio de pixel de 11.679/255).
- Pruebas de pipelines formales en IA aplicada: los ficheros `.antt` y `.rt` sirven como referencia para integrar Rattle/AnTT en proyectos que requieran garantias maquina-verificadas sobre codecs y esquemas de memoria.
- Evaluacion de tecnicas de offloading por bloques: el proyecto documenta paridad entre ejecucion en GPU y offloading parcial, util para quien disene estrategias similares sobre otros DiT.
- Reproducibilidad y auditoria de artefactos: el repo publica hashes SHA-256 de checkpoints, MP4 y binarios (`.elf`, `.so`) para verificar integridad de resultados en entornos controlados.
- Docencia y experimentacion en verifiсacion formal: los 8 mutantes adversariales rechazados (`rc=1`) y las pruebas de contratos exportados sirven como material de estudio sobre soundness en validaciones de bajo nivel.
- Prototipado de simulaciones quirurgicas sin acceso a hardware profesional: el setup permite generar clips de 288x512 con un coste local discreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Datos metricos documentados en el repositorio (no comparables con benchmarks estandar como MMLU o HumanEval, al tratarse de un world model de video):

| Metrica | Valor |
|---|---|
| Checkpoints oficiales verificados | 4,914,285,577 B totales |
| Resolucion maxima documentada | 288x512, 45 frames, 6 pasos AR |
| Peak alloc VRAM (288x512, 45f) | 2,608.44 MiB |
| Peak reserved VRAM (288x512, 45f) | 3,062.0 MiB |
| Tiempo de rollout (288x512, 45f) | 52.186 s |
| Tiempo de rollout (128x224, 5f) | 4.964 s |
| VRAM ahorrada por offload (28 bloques) | (28-1)*138 MiB = 3,726 MiB |
| Tiempos de verificacion Rattle | theorem 11.868 s, typing 2.488 s, verdict 3.529 s |
| Mutantes adversariales rechazados | 8/8 |

## Requisitos de hardware

- GPU probada: NVIDIA GeForce RTX 2060 con 6,143.7 MiB de VRAM (`sm_75`).
- VRAM observada: peak allocated 2.6 GiB y peak reserved ~3.1 GiB en la ejecucion de 288x512 a 45 frames; 0.98 GiB / 1.06 GiB en el smoke test 128x224 a 5 frames.
- Todos los bloques DiT (28/28) se mantienen en CPU mediante `offload_compat.py` y se intercambian por bloques durante la inferencia.
- No se documenta ejecucion en otras GPUs; el diseno apunta explicitamente a `sm_75` (Turing).
- Opciones de despliegue: pipeline PyTorch con `offload_compat.py`; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no aplica, es un modelo de difusion de video).
- Latencia y throughput documentados: ~52 s por rollout de 45 frames a 288x512; ~5 s para 5 frames a 128x224.
- Otros componentes del repo (verificador Rattle, librerias `libisaac_cosmos_rattle.so` de 135 KB y `isaac_cosmos_rattle.elf` de 63 KB) no requieren GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto / ventana | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| isaac-cosmos-rattle-sm75 (repo) | no disponible (repo) | Laboratorio e inferencia sobre Cosmos-H-Dreams | N/A | no disponible | HF repo publico, 0 descargas |
| NVIDIA Cosmos-H-Dreams (JHU) | 2.13B | DiT world model quirurgico | 45 frames x 288x512 | consultar en `nvidia/Cosmos-H-Dreams` | checkpoints oficiales |
| Cosmos (familia NVIDIA, general) | no disponible en esta informacion | World models de video | no disponible | no disponible | no disponible |
| Modelos de video generativo consumer (p. ej. familia Wan, LTX) | no disponible en esta informacion | Difusion de video | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El propio README declara explicitamente que el modelo no es apto para atencion clinica ni veterinaria de pacientes; se limita a un entorno de investigacion simulado.
- Realismo visual no equivalga a fidelidad fisica o clinica; el modelo puede generar trayectorias plausibles pero fisicamente incorrectas.
- La precision oficial BF16 se ejecuto en FP16, lo que introduce posibles diferencias numericas respecto a la referencia oficial.
- Los limites de verificacion formal son acotados: Rattle cubre el codec de indices, el colapso de caras, la conservacion de VRAM en offloading y las cotas de chunks dVRK-44, pero deja fuera el runtime de PyTorch/CUDA/FlashDreams, el silicio de GPU y la capa de sistema operativo/drivers.
- No hay informacion sobre licencia: antes de uso comercial, hay que consultar los terminos de `nvidia/Cosmos-H-Dreams`, `lightx2v/Autoencoders` y del propio repo.
- El repo ocupa 0.0 GB y tiene 0 descargas y 0 likes; es un artefacto nuevo y sin validacion por terceros.
- Los espejos HTTPS del laboratorio son dominios de terceros (`dynv6.net`, `zqx.lat`): hay que tratarlos con cautela.
- No se documentan sesgos, idiomas ni capacidades multilingues.
- El modelo no es un LLM: no esperes razonamiento textual, tool calling ni generacion de codigo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ScAGI/isaac-cosmos-rattle-sm75
- Rama GitHub con los experimentos: https://github.com/Marxist-Leninist/rattle/tree/experiments/isaac-cosmos-rattle-sm75-20261225
- Laboratorio interactivo (espejo principal): https://opentransformers.dynv6.net/isaac-cosmos-lab/
- Laboratorio interactivo (espejo 2): https://sg1.opentransformers.dynv6.net/isaac-cosmos-lab/
- Laboratorio interactivo (espejo 3): https://sg2.opentransformers.dynv6.net/isaac-cosmos-lab/
- Laboratorio interactivo (espejo 4): https://zqx.lat/isaac-cosmos-lab/
- Checkpoint de referencia (enlazado en la model card): `nvidia/Cosmos-H-Dreams@cd02fd05`
- Autoconcoders de referencia: `lightx2v/Autoencoders@043793f3`
- SHA-256 de checkpoint oficial: `df3d6754a34ada2cf16557d949dca3dc2ac6935d6a80a09c5b6eae075f170038`
- SHA-256 de MP4 oficial knot-tying: `5f7cf10f010cafa0b36b2d63a2322cb58e77860c89aa7f63bfd0a9600697e87a`
- SHA-256 de MP4 contrafactual: `b8e0cf7dcfe1adde3137e8dd7defea4bcbe8cf368a01c9fd88d1513285ed3ae3`
- SHA-256 de binario ELF: `7fbc4b028f67416b2b185d15bee46b0f4d4e9dec8fed1111ac28949bff5e4b79`
- SHA-256 de libreria compartida: `336c863f0971f0c7ba7d1d0b827439a7e22d5ad428644993d16e7ea2e3687676`
