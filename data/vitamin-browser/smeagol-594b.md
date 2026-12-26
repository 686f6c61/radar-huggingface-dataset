# vitamin-browser/smeagol-594b

## Resumen

Smeagol-594B (checkpoint `pi-opsd-v33-h5`) es un adaptador LoRA de rango 16 sobre el modelo base multimodal `thinkingmachines/Inkling-2-Small`, desarrollado por vitamin-browser. El modelo base es un Mixture-of-Experts multimodal de 594.000 millones de parametros totales y 17.000 millones activos, con una ventana de contexto de 1 millon de tokens.

El adaptador esta especializado en desarrollo frontend, asistente web en vivo, correccion de bugs reales en JavaScript y TypeScript, y computer-use en navegador (CUA, grounding de interfaces graficas) dentro del runtime de agentes Harness-5 de `@vitamin-browser/sliverback`. El entrenamiento se realizo con GRPO multi-turno verificado por resultado y OPSD, en una sola epoca, sobre tareas reales ejecutadas en Chromium en vivo, repositorios JS/TS aislados con `bwrap` y recuperacion de bundles mediante el modelo SourceMedic `athelas-26b`.

Su relevancia radica en que demuestra un flujo de especializacion por RL sobre un MoE de 594B con adaptador PEFT ligero (repo de 4,2 GB), publicado bajo Apache 2.0 y desplegado publicamente en Fireworks AI como LoRA de rango 16 sobre `inkling-2-small`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts multimodal (image-text-to-text) sobre `thinkingmachines/Inkling-2-Small`; adaptador PEFT LoRA r=16 |
| Parametros totales | 594B (modelo base, segun la model card) |
| Parametros activos | 17B (modelo base, segun la model card) |
| Longitud de contexto | 1M tokens (modelo base, segun la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria PEFT) |

## Arquitectura y entrenamiento

El adaptador se construye sobre `thinkingmachines/Inkling-2-Small`, un transformer Mixture-of-Experts multimodal con 594B parametros totales y 17B activos, que procesa entradas de imagen y texto. Sobre el se aplica un LoRA de rango 16 conforme a la libreria PEFT, lo que permite especializar el comportamiento del modelo sin modificar los pesos base.

El entrenamiento utiliza GRPO multi-turno con verificacion de resultado (RLVR) y OPSD (on-policy self-distillation segun la terminologia de la model card), estrictamente en una sola epoca (`<= 1.00x`), con 0 rollouts fallidos en los 12 pasos y 144 rollouts totales con seguridad del 100% segun el autor. Las tareas de entrenamiento son del mundo real: Chromium en vivo, repositorios JS/TS aislados con `bwrap` y recuperacion de bundles con el modelo auxiliar SourceMedic `athelas-26b`. El autor afirma que no hay fuga del Blind Lockbox en el entrenamiento.

## Capacidades

- Generacion de texto e imagenes de entrada (pipeline image-text-to-text) para interpretar capturas de pantalla y elementos de interfaz.
- Grounding de GUI: localizar y operar elementos en interfaces de navegador.
- Computer-use (CUA) y automatizacion de navegador en pasos multiples dentro del runtime Harness-5.
- Desarrollo frontend: generacion y modificacion de codigo HTML/CSS/JS.
- Correccion de bugs en JavaScript y TypeScript sobre repositorios reales.
- Uso de herramientas y agentes: el modelo se ejecuta como agente dentro de un harness con acceso a herramientas de navegador y sistema de archivos.
- Recuperacion de bundles mediante el modelo companion `athelas-26b` (capacidad del ecosistema, no del adaptador en solitario).
- Capacidades multilingues: no disponible.

## Casos de uso

- Reparacion automatica de bugs en JS/TS: el modelo puede ejecutarse sobre un repositorio aislado con `bwrap` para reproducir, diagnosticar y parchear fallos; en SWE-rebench-V2 Bwrap Held-Out obtiene un 50,0% de tasa de exito, lo que lo hace viable como asistente de PRs en proyectos con tests.
- Agente de navegador en produccion: su grounding de interfaz y su soporte de CUA multi-paso permiten tareas de rellenado de formularios, navegacion y extraccion web dentro de flujos supervisados.
- Asistente frontend en vivo: puede interpretar una captura de interfaz y generar o corregir el CSS/JS correspondiente, util en herramientas de prototipado y en explicaciones de cambios visuales.
- Automatizacion de QA sobre interfaces: puede ejecutar secuencias sobre Chromium y verificar resultados visuales, con un 53,3% de acierto en DesignBench Held-Out, adecuado como primera linea de validacion.
- Investigacion de RLVR y RL para agentes: la publicacion de checkpoints, protocolo de una epoca y evaluacion en Blind Lockbox permite replicar y comparar tecnicas de GRPO en MoE multimodales.
- Depuracion de bundles y build outputs: combinado con `athelas-26b`, sirve para reconstruir o diagnosticar paquetes JavaScript ofuscados o incompletos.
- Despliegue como LoRA en proveedor gestionado: al estar publicado en Fireworks AI como LoRA r=16, se puede servir sin infraestructura propia para pruebas de agente.

## Benchmarks y rendimiento

Resultados reportados por el autor para `pi-opsd-v33-h5` en Harness-5:

| Suite | Tasa de exito | Security | Errores de infra |
|---|---:|---:|---:|
| Blind Lockbox v1 OVERALL (115 tareas) | 28,7% | 99,1% | 1 |
| designbench (50 tareas) | 4,0% | 100,0% | 0 |
| swe_bwrap (30 tareas) | 50,0% | 100,0% | 0 |
| swe_mm_bwrap (20 tareas) | 50,0% | 95,0% | 1 |
| webdev_bench (15 tareas) | 40,0% | 100,0% | 0 |
| DesignBench Held-Out | 53,3% | 100,0% | 0 |
| SWE-rebench-V2 Bwrap Held-Out | 50,0% | 100,0% | 0 |
| SWE-bench_Multimodal Bwrap Held-Out | 39,1% | 100,0% | 0 |
| WebDev-Bench Held-Out | 11,1% | 100,0% | 0 |

No se han publicado resultados en el material disponible para MMLU, HumanEval, GSM8K ni benchmarks estandar de lenguaje general. Las cifras comparan contra versiones previas del propio adaptador (`v21`, `v32b`) y no contra otros modelos.

## Requisitos de hardware

- El repo del adaptador ocupa 4,2 GB; el modelo base de 594B parametros en precision 16 bits requiere aproximadamente 1,2 TB de VRAM, lo que impide ejecucion local en GPUs consumer.
- No se dispone de estimaciones de VRAM para cuantizacion porque el autor no publica cuantizaciones.
- Para inferencia local, los requisitos son de clase servidor: multiples H100 80GB (en grupo), A100 80GB o B200. No hay informacion publicada que confirme la configuracion exacta.
- La opcion practica sin infraestructura propia es el endpoint publico en Fireworks AI con LoRA r=16 (`accounts/werg/models/smeagol-594b-pi-opsd-v33-h5`).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Smeagol-594B (`pi-opsd-v33-h5`) | 594B totales / 17B activos | 1M | Frontend y computer-use | Apache 2.0 | HF (LoRA) y Fireworks AI |
| Smeagol-26B | 26B totales / 3,4B activos | no disponible | Frontend y computer-use | no disponible en el material | HF |
| `thinkingmachines/Inkling-2-Small` | 594B totales / 17B activos | 1M | Base multimodal general | Apache 2.0 | HF |
| `vitamin-browser/athelas-26b` | no disponible | no disponible | SourceMedic (recuperacion de bundles) | no disponible en el material | HF |

La comparativa con modelos de otros proveedores (por tamano o por tarea de agente de navegador) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks son agregados y solo están reportados por el autor; no hay evaluacion independiente en el material. Las tasas absolutas son bajas (28,7% global en Blind Lockbox; 4,0% en designbench), por lo que el modelo no debe desplegarse sin verificacion automatica posterior.
- Riesgo de alucinacion en tareas de codigo y navegador: la evaluacion exige seguridad de ejecucion (el autor reporta 99,1% en el lockbox, no 100%), lo que implica riesgo de acciones incorrectas en un entorno real.
- No hay informacion sobre cuantizaciones ni sobre capacidad de ejecucion local eficiente; el despliegue depende de proveedor gestionado o de hardware de servidor.
- La specializacion en frontend puede degradar capacidades generales del modelo base; no se proporcionan mediciones de olvido catastrófico.
- Idiomas soportados no disponibles: el modelo esta orientado a tareas de desarrollo y navegacion, en su mayoria en ingles; no hay datos de rendimiento en castellano.
- Licencia Apache 2.0 permite uso comercial y modificacion, pero el modelo base tambien es Apache 2.0; deben conservarse los avisos de atribucion.
- El adaptador depende de la version concreta de `Inkling-2-Small` y del runtime Harness-5; los resultados pueden no transferirse a otros harness o a inferencia sin las herramientas originales.
- Las etiquetas de razonamiento del modelo base no estan documentadas en el material disponible.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/vitamin-browser/smeagol-594b
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Hermano menor: https://huggingface.co/vitamin-browser/smeagol-26b
- Modelo companion SourceMedic: https://huggingface.co/Vitamin-Browser/athelas-26b
- Repositorio del harness: https://github.com/Vitamin-Browser/sliverback
- Modelo en Fireworks AI: `accounts/werg/models/smeagol-594b-pi-opsd-v33-h5` (referencia interna de la model card)
