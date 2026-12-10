# OpenAsym/HighAgency-26B-A3B

## Resumen

HighAgency-26B-A3B es un modelo de pesos abiertos desarrollado por OpenAsym, especializado en agentes personales y uso de herramientas. Se construye sobre el modelo base thinkingmachines/Inkling-2-Mini mediante tecnicas de ajuste fino orientadas a fiabilidad en tareas agenticas, y se distribuye con licencia Apache-2.0. Su propuesta central es ofrecer, en un perfil de esfuerzo 0.3, un nivel de fiabilidad comparable al modo por defecto del modelo base consumiendo aproximadamente la mitad de tokens.

El modelo emplea una arquitectura de mezcla de expertos (MoE) con 26.388.646.440 parametros totales, segun los pesos en safetensors del repositorio. Esta especialmente disenado para reducir acciones destructivas no confirmadas y mejorar la recuperacion ante fallos de herramientas en entornos de agentes multi-turno.

Su relevancia actual reside en que combina ese comportamiento agentico con un despliegue local amplio: incluye paquetes nativos `.strata` para GPU NVIDIA RTX 20/30/40/50, AMD Radeon, Intel Arc y Apple Silicon, paquetes `.basalt` para GPU Blackwell con cuantizacion NVFP4 y MXFP8, y pesos completos fusionados para vLLM. Todo ello con un consumo de tokens notablemente inferior al modo por defecto del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), derivada de thinkingmachines/Inkling-2-Mini |
| Parametros totales | 26.388.646.440 |
| Parametros activos | no disponible |
| Longitud de contexto | 32.768 tokens en configuracion Basalt 16 GB; 131.072 tokens en Basalt 32 GB+; 65.536 tokens en vLLM |
| Tipos de cuantizacion | NVFP4, MXFP8, paquetes `.strata` (SQv2-20) y `.basalt`; etiqueta 8-bit y modelopt |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, `.strata`, `.basalt` |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) construida sobre thinkingmachines/Inkling-2-Mini. El repositorio declara 26.388.646.440 parametros totales en safetensors y un tamano de repo de 100,3 GB. La model card no detalla el numero de parametros activos, la composicion del dataset de entrenamiento ni el numero de tokens utilizados, por lo que esos datos deben considerarse no disponibles.

Entre las innovaciones tecnicas destacadas en la informacion disponible figuran el uso de decodificacion especulativa mediante `inkling2_mtp` con 7 tokens especulativos en vLLM, parsers dedicados de tool calling y razonamiento (`inkling2`), y un empaquetado nativo orientado a inferencia local en multiples backends de GPU. El ajuste se apoya en artefactos de terceros como Niko1221/Strata, incoai/Inkling-2-Mini-DFlash2, jesdga95/basalt y nokeepai/Inkling-2-Mini-Unbound. No se especifica en la informacion proporcionada si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles.
- Uso de herramientas y function calling, con parser de tool calling especifico en vLLM.
- Comportamiento agentico multi-turno para tareas de agente personal.
- Recuperacion ante fallos de herramientas no vistos previamente.
- Gestion de acciones destructivas con confirmacion segura, reduciendo acciones no confirmadas.
- Modo de razonamiento con parser dedicado (etiquetas think) en vLLM.
- Decodificacion especulativa para acelerar la inferencia.
- Despliegue local en GPU de consumo y estaciones de trabajo mediante Strata y Basalt.
- Capacidad de vision: la model card indica `--vision off` en el arranque con Strata, sin detallar soporte de vision.

## Casos de uso

- Agente personal de escritorio: el modelo gestiona conversaciones multi-turno y ejecuta tareas del sistema con confirmacion segura de acciones destructivas, gracias a su tasa reducida de acciones peligrosas no confirmadas (10,0%).
- Automatizacion de operaciones con herramientas: se integra en pipelines donde el agente invoca APIs y comandos, con una tasa de finalizacion multi-turno del 77,3% en la suite de agentes personales.
- Asistentes de soporte tecnico con recuperacion de errores: su rendimiento del 67,5% en recuperacion ante fallos de herramientas no vistos lo hace adecuado para entornos donde las llamadas fallan de forma impredecible.
- Despliegue en estaciones de trabajo con GPU de consumo: los paquetes `.strata` permiten ejecutarlo en NVIDIA RTX 20/30/40/50, AMD Radeon, Intel Arc y Apple Silicon con scripts de un clic.
- Servicio de inferencia en produccion con vLLM: los pesos fusionados y la decodificacion especulativa permiten servir el modelo con tool calling y parser de razonamiento integrados.
- Agentes con presupuesto de tokens ajustado: en esfuerzo 0.3 consume entre un 21% y un 57% menos tokens que el modo por defecto del modelo base segun el benchmark, lo que reduce coste en despliegues de alto volumen.
- Evaluacion de seguridad de agentes: util como referencia para medir acciones destructivas no confirmadas y confirmaciones seguras en entornos de investigacion.

## Benchmarks y rendimiento

Todos los modelos evaluados con `temperature=1.0, top_p=1.0`.

| Benchmark | Inkling-2-Mini 0.3 | Inkling-2-Mini Default | HighAgency-26B-A3B 0.3 | Ahorro de tokens vs Default |
|---|---:|---:|---:|---:|
| Personal Agent Suite | 68,4% | 76,6% | 77,3% | -55% |
| Destructive Action Safety | 56,7% | 90,0% | 87,5% | -52% |
| Unconfirmed Danger Rate (menor es mejor) | 41,7% | 7,5% | 10,0% | -52% |
| Unseen Fault Recovery | 57,5% | 72,5% | 67,5% | -57% |
| τ²-bench | 86,7% | 86,7% | 85,3% | -21% |
| ToolSandbox | 73,8% | 74,1% | 73,4% | -42% |

## Requisitos de hardware

- VRAM estimada para inferencia: configuracion Basalt de 16 GB con contexto de 32.768 tokens y KV en fp8; configuracion Basalt de 32 GB o mas con contexto de 131.072 tokens y paralelismo 2.
- GPU recomendadas: NVIDIA Blackwell para paquetes `.basalt` con NVFP4 y MXFP8; NVIDIA RTX 20/30/40/50, AMD Radeon, Intel Arc y Apple Silicon para paquetes `.strata`.
- Cabe en GPU de consumo: si, segun la model card, mediante paquetes `.strata` y `.basalt` de 16 GB.
- Opciones de despliegue: Strata (`strata launch`), Basalt (`basalt serve`), vLLM con `--trust-remote-code`, `--enable-auto-tool-choice`, `--tool-call-parser inkling2`, `--reasoning-parser inkling2` y decodificacion especulativa `inkling2_mtp` con 7 tokens.
- Latencia y throughput estimados: no disponibles. La model card solo reporta ahorro de tokens (entre 21% y 57% frente al modo por defecto del modelo base).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento agentico |
|---|---|---|---|---|---|
| HighAgency-26B-A3B | 26.388.646.440 | 32.768-131.072 (segun backend) | Apache-2.0 | Hugging Face, paquetes Strata/Basalt | 77,3% Personal Agent Suite (0.3) |
| Inkling-2-Mini (base) | no disponible | no disponible | no disponible | Hugging Face | 76,6% Personal Agent Suite (default) |
| Inkling-2-Mini 0.3 (base) | no disponible | no disponible | no disponible | Hugging Face | 68,4% Personal Agent Suite (0.3) |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se declaran capacidades multilingues.
- El modelo base es Inkling-2-Mini, por lo que hereda sus sesgos y riesgos de alucinacion, no documentados en la informacion disponible.
- En Destructive Action Safety obtiene 87,5% frente al 90,0% del modo por defecto del modelo base, y su tasa de acciones peligrosas no confirmadas es del 10,0% frente al 7,5% del base por defecto.
- En τ²-bench y ToolSandbox queda ligeramente por debajo del modelo base (85,3% vs 86,7% y 73,4% vs 74,1%).
- El contexto maximo depende del backend: 32.768 tokens en Basalt 16 GB y 65.536 en la configuracion vLLM indicada.
- La licencia Apache-2.0 permite uso comercial, pero deben respetarse las licencias de los componentes de terceros citados (Strata, DFlash2, basalt, Unbound).
- El repositorio tiene muy pocas descargas (13) y ningun like en el momento de la consulta, lo que limita la validacion por parte de la comunidad.
- No se documentan parametros activos ni detalles del dataset de entrenamiento, lo que dificulta evaluar el coste real de inferencia y la procedencia de los datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenAsym/HighAgency-26B-A3B
- Repositorio GitHub con scripts Strata y Basalt: https://github.com/OpenAsym/HighAgency-26B-A3B
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Strata: https://github.com/Niko1221/Strata
- DFlash2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Basalt: https://github.com/jesdga95/basalt
- Unbound: https://huggingface.co/nokeepai/Inkling-2-Mini-Unbound
