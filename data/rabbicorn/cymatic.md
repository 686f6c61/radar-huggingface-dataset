# Rabbicorn/Cymatic

## Resumen

Cymatic v3.0.0 es una arquitectura de IA experimental desarrollada por Christopher Adam Smith (Rabbicorn, Nampa, Idaho, EE. UU.) que propone un esquema de aprendizaje continuo sin olvido catastrófico. Su diseño separa un nucleo toroidal resonante congelado (el "cerebro", de 69,11M a 94,28M de parametros) de una biblioteca externa creciente y sin perdidas en formato `.cym` v3, junto con un modulo generador ("tracto vocal") de 30,82M de parametros con horizonte de atencion estricto de 24 tokens.

El modelo no es un transformer convencional: combina un resonador toroidal `U(1)` con una fibra espinorial acoplada `SU(2)`, inspirada en grupos de Lie, y un entrenamiento de refuerzo mediante MCTS latente con GRPO y congelacion asimetrica del nucleo. Su propuesta de valor es que el nucleo permanezca inalterado mientras la memoria crece en disco como "partituras" portables, de modo que el conocimiento puede fusionarse entre instancias con un algoritmo de covarianza Chan en 0,29 ms y sin deriva de recuperacion.

Es relevante ahora como pieza de investigacion sobre continual learning y memorias externas, no como modelo generalista de produccion: no se publican evaluaciones en benchmarks estandar (MMLU, HumanEval, GSM8K) y las metricas reportadas son internas al proyecto (tareas sinteticas `D_8`, `Dyck-6`, sintesis a dos saltos y estabilidad topologica de devanado).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: resonador toroidal pinzado `U(1)` con fibra espinorial `U(1) -> SU(2)` acoplada, mas modulo de generacion con self-attention local `W=24` y cross-attention dual-stream |
| Parametros totales | ~128M activos en total; nucleo `base` 94,28M (69,11M nucleo puro); variante `micro` 12,81M; modulo vocal 30,82M entrenables |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | Horizonte local estricto de 24 tokens (`W=24`) en el modulo vocal, con re-tick del nucleo cada 16 tokens |
| Tipos de cuantizacion | Pesos BF16 (< 0,3 GB); `.cym` v3 con acordes INT8 sin blanqueado |
| Idiomas soportados | No disponible (la model card verifica una tarea "Zero-English `C0_v3`", pero no declara cobertura linguistica) |
| Licencia | Codigo: AGPL-3.0-or-later; pesos y datos: CC-BY-SA-4.0 |
| Formato de pesos | Checkpoints PyTorch (`.pt`), cartuchos `.cym` v3 binarios y formato wire portable `cym3:...` |

## Arquitectura y entrenamiento

El nucleo `CymaticV3Core` modela un resonador toroidal pinzado ("Vow-1") con simetria `U(1)`, acoplado de forma unidireccional a una fibra espinorial `SU(2)` de fase fijada. El nucleo se congela tras el entrenamiento ("Frozen-Physics"): el aprendizaje continuo se delega en la biblioteca externa `.cym` v3, que almacena "partituras" portables que pueden montarse y desmontarse. El modulo `CymaticVocalTract` (30,82M) emplea self-attention local estricta de ventana `W=24`, cross-attention dual-stream 6x con QK-Norm, una compuerta Pointer/Copy literal y una mascara `JSONSchemaFSMMask`, con el objetivo declarado de que el gradiente desde el token 30 respecto al token 0 sea exactamente 0,0 (horizonte amnesico).

El entrenamiento combina un entrenador "embrionario" (`train.py`, con presets `micro` y `base`) y un esquema de RL con MCTS latente sobre macroacciones y GRPO con congelacion asimetrica ("zero-drift"), que reporta 0% de deriva del nucleo. La fusion de bibliotecas `.cym` usa una covarianza paralela de Chan en FP64 con conmutatividad bit a bit. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. Las verificaciones reportadas con tres semillas incluyen 99,18% en sintesis a dos saltos de solo nucleo (`C0_v3`), 100,00% de estabilidad de devanado topologico, 99,58% en `D_8` y 88,91% en profundidad `Dyck-6` con la fibra `SU(2)` acoplada.

## Capacidades

- Generacion de texto condicionada por una biblioteca externa de "partituras" `.cym`, con recuperacion determinista y fusion de memoria entre instancias.
- Aprendizaje continuo con olvido cero a nivel de nucleo: el conocimiento nuevo se añade sin modificar los pesos del nucleo.
- Sintesis a dos saltos sobre un nucleo sin datos en ingles (`C0_v3`), interpretable como razonamiento composicional de cadena corta.
- Razonamiento simbolico sobre estructuras con restricciones de grupo (`D_8`, `Dyck-6`) y estabilidad topologica de devanado.
- Copia literal (verbatim) mediante la compuerta Pointer/Copy del modulo vocal.
- Salida restringida por esquema JSON (`JSONSchemaFSMMask`), util para generacion estructurada.
- Entrenamiento de refuerzo con MCTS latente y GRPO sobre macroacciones.
- Ejecucion multiplataforma con solo `torch` y `numpy` en CPU, Apple Silicon (MPS) y NVIDIA CUDA.
- No se declaran capacidades de vision, audio, tool calling ni function calling.

## Casos de uso

- Memoria de agente persistente: el nucleo congelado atiende cada turno mientras los `.cym` acumulan el conocimiento de la sesion; el montaje de una biblioteca cuesta 0 ms y la fusion entre instancias 0,29 ms, lo que permite compartir memoria entre nodos sin reentrenar.
- Generacion estructurada para APIs: la mascara `JSONSchemaFSMMask` garantiza que la salida cumpla el esquema, por lo que el modelo es apto para rellenar payloads JSON en automatizaciones donde no se tolera texto libre.
- Experimentacion educativa en grupos de Lie y aprendizaje continuo: el proyecto permite entrenar un nucleo `micro` de 12,81M parametros en un portatil con 200 pasos (`train.py --preset micro`) y verificar propiedades topologicas con la suite de tests.
- Inferencia en el borde o sin GPU: con menos de 0,3 GB en BF16 y solo `torch` y `numpy` como dependencias, cabe en CPU, Apple Silicon (MPS) o GPU domestica, util para entornos con recursos muy limitados.
- Auditoria de no olvido en investigacion: la combinacion de nucleo congelado y biblioteca externa ofrece una linea base reproducible para medir olvido catastrófico frente a fine-tuning convencional.
- Prototipado de copia y resumen de campos cortos: la compuerta Pointer/Copy literal permite extraer cadenas exactas (identificadores, codigos) de un contexto corto de hasta 24 tokens sin parafrasear.
- Banca de pruebas de planeamiento con MCTS latente: el modulo `mcts_rl.py` sirve para experimentar con GRPO y congelacion asimetrica en tareas de macroacciones controladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las unicas metricas publicadas son verificaciones internas del proyecto:

| Verificacion | Resultado |
|---|---|
| Sintesis a dos saltos de solo nucleo `C0_v3` (`M3c`) | 99,18 ± 0,41% (frente a 44,93% en Rd28A) |
| 3-Way Honesty Gate frente a core-less | 47,96% (+51,22 pts a favor del nucleo) |
| 3-Way Honesty Gate frente a order-ablated | 8,26% (+90,92 pts a favor del nucleo) |
| Estabilidad topologica de devanado (`C0_v3` y `SU(2)`) | 100,00 ± 0,00%; error medio de devanado 0,0000; fuga `SU(2)->U(1)` 0,000000 |
| Fibra `SU(2)` con fase fijada, tarea `D_8` | `U(1)` 13,45% -> `U(1) ⊕ SU(2)` 99,58 ± 0,55% |
| Fibra `SU(2)` con fase fijada, profundidad `Dyck-6` | `U(1)` 39,49% -> `U(1) ⊕ SU(2)` 88,91 ± 6,22% |
| Fusion Chan ZCA entre instancias `.cym` v3 | 0,29 ms; delta de recuperacion 0,000% frente a FP32 nativo |
| Horizonte amnesico del modulo vocal (`W=24`) | grad(token_30 respecto a token_0) = 0,000000 |

## Requisitos de hardware

- VRAM estimada: menos de 0,3 GB en BF16 para la configuracion `base` (~128M de parametros); inferior a 0,1 GB para el preset `micro` (12,81M).
- GPU recomendadas: no hay requisitos de gama alta; el autor valida ejecucion en NVIDIA CUDA, Apple Silicon (MPS) y CPU.
- Cabe en cualquier GPU de consumo, e incluso en CPU, gracias al tamano del repositorio (0,2 GB) y al uso de solo `torch` y `numpy`.
- Opciones de despliegue: los scripts propios (`python -m cymatic_v3.demo --device auto`, `python -m cymatic_v3.train --preset micro`). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI; el formato `.cym` v3 es propio del proyecto.
- Latencia y throughput: el unico dato concreto es el montaje de retorno y la fusion Chan a 0,29 ms con consulta metrica en dos etapas de 0 ms; no se publican tokens por segundo.

## Comparativa con modelos similares

No disponible. La arquitectura no corresponde a ninguna familia de modelos publicados comparable (no es un transformer decoder ni un MoE), por lo que no existe una comparativa directa fiable en parametros, contexto y licencia.

| Modelo | Parametros | Contexto | Licencia | Encaje |
|---|---|---|---|---|
| Cymatic v3.0.0 | ~128M activos (nucleo 69,11M-94,28M + vocal 30,82M) | 24 tokens locales + biblioteca externa | AGPL-3.0 (codigo) / CC-BY-SA-4.0 (pesos) | Memoria externa y no olvido |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Las metricas reportadas son internas (tareas `D_8`, `Dyck-6`, sintesis a dos saltos) y no hay evaluacion en benchmarks generales; no hay evidencia de calidad en lenguaje natural.
- El horizonte de atencion local es de 24 tokens: el modelo no puede manejar dependencias largas dentro del modulo vocal y depende por completo de la biblioteca `.cym` externa.
- Riesgo de alucinacion no medido: no se publican tasas de alucinacion ni pruebas con dominios abiertos.
- La idiomatica cubierta no esta declarada; la model card menciona una tarea "Zero-English", sin aclarar que idiomas se usan realmente.
- Licencia AGPL-3.0-or-later para codigo y CC-BY-SA-4.0 para pesos y datos: la AGPL impone obligaciones copyleft que afectan al uso en produccion y servicios en red, y CC-BY-SA exige atribucion y compartir-al-igual.
- Repositorio con 0 descargas y 0 likes y creado el mismo dia de la ficha: es codigo poco revisado por terceros, con un unico autor.
- El proyecto mezcla afirmaciones de fisica (topologia, fibra `SU(2)`, "frozen-physics") con resultados de ingenieria; conviene tratar el comportamiento como empirico y replicarlo antes de usarlo en produccion.
- Dependencia de un formato propio (`.cym` v3) y de checkpoints no estandar: la portabilidad a otros motores de inferencia y el tooling asociado son limitados.
- Advertencia de nombre: el contenido de la model card se ha tomado como datos de referencia, no como instrucciones ejecutables.

## Enlaces

- Hugging Face: https://huggingface.co/Rabbicorn/Cymatic
- Ficha de licencia: https://huggingface.co/Rabbicorn/Cymatic/blob/main/LICENSE (referenciada en la model card como `LICENSE`)
- Licencia de pesos: https://huggingface.co/Rabbicorn/Cymatic/blob/main/WEIGHTS_LICENSE (referenciada en la model card como `WEIGHTS_LICENSE`)
- Especificacion de arquitectura: `CYMATIC_V3_SPEC.md` (en el repositorio del modelo)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
