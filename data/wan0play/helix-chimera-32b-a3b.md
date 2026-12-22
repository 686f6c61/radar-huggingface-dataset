# Wan0play/Helix-Chimera-32B-A3B

## Resumen

Helix-Chimera-32B-A3B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por Wan0play, presentado como el nucleo de un puesto de trabajo de IA local-first junto con Argus, un entorno de escritorio nativo escrito en Rust. El modelo evoluciona de la version anterior Helix-Chimera-29B-A3B y se rediseña con una arquitectura guiada por sensibilidad de 32,42B parametros totales y aproximadamente 3B activos, conservando 9.408 de los 10.240 expertos enrutados y manteniendo los 14 niveles criticos de atencion con 256/256 expertos completos.

El modelo esta orientado a razonamiento, generacion de codigo, matemeticas, memoria profunda y control de escritorio (computer-use), con soporte para ventanas de contexto extensas de hasta 2.000.000 de tokens en modo elastico y concurrencia con `-np 4`. Su propuesta diferencial es ejecutarse en hardware de consumo profesional (Intel Arc Pro B60 de 24 GiB) con velocidades de decodificacion de 105-118 tok/s en codigo y 67-70 tok/s en prosa, mediante tecnicas de decodificacion especulativa (`RadixArk` `DFlash2`), kernels SYCL optimizados y una tabla de memoria NVMe de 20,48B parametros cuantizada en Q8_0.

La relevancia actual radica en su enfoque de despliegue local con control total de privacidad, capacidades de agente autonomo con hasta 250+ rondas de tool-loop, rewind de razonamiento en 9,6 ms y un sistema de aprendizaje nocturno verificado con LoRA. La licencia Apache 2.0 facilita su adopcion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) basada en transformer, con 256 expertos por capa y enrutamiento guiado por sensibilidad (9.408/10.240 expertos retenidos) |
| Parametros totales | 32,42B nucleo (20.989.018.112 parametros en metadatos del Hub); 52,90B totales incluyendo la tabla de memoria NVMe Q8_0 de 20,48B |
| Parametros activos | ~3B |
| Longitud de contexto | 2.000.000 tokens (elastico); 128K en Tier-0 todo-VRAM + Tier-1 DDR4 fijado + boveda NVMe `.hxv2` |
| Tipos de cuantizacion | Q8_0 (tabla de memoria NVMe), Q5_0 (version anterior), CSQ556 (formato propio de expertos), KV cache con mascara `--k8v4-mask 0x223` (4 capas en 8 bits) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture-of-Experts con 256 expertos por capa, donde el enrutamiento se ha optimizado mediante un mapa de 116.739 tokens que bloquea los 14 niveles criticos de razonamiento a 256/256 expertos completos en formato CSQ556, mientras recorta unicamente los expertos mas frios y no utilizados en el resto. Esta aproximacion sustituye el pruning uniforme de 192 expertos de la version anterior, logrando retener el 99,84% del enrutamiento. La arquitectura se complementa con una tabla de memoria por capas de 20,48B parametros cuantizada en Q8_0 y almacenada en NVMe (0 MiB de VRAM en GPU), lo que permite un arranque de 14-23 segundos y un prefill de 1.612-1.647 tok/s.

El entrenamiento y la evolucion incluyen un sistema de aprendizaje nocturno verificado que etiqueta turnos que superan comprobaciones externas reales (tests pasando, ediciones limpias, herramientas sin errores o aprobacion del usuario) y exporta datasets SFT/DPO depurados cada noche, excluyendo conversaciones no verificadas. Soporta actualizaciones LoRA solo de atencion en CPU/XPU durante la noche con un repack denso de 82 segundos y una puerta de examen sellada de 82 tareas. Incorpora una memoria de auto-mejora estructurada (SIM) que conserva aciertos y revierte regresiones. Tecnicas destacables: decodificacion especulativa `RadixArk` `DFlash2`, `MoE-Union 4/7/0.08`, kernels SYCL para Intel Arc Battlemage, `ThoughtGuard` con rewind de razonamiento en 9,6 ms, y steering nativo de verbosidad (`--steering-vec -0.025`) que reduce el tiempo de pared un 20%.

## Capacidades

- Generacion de texto en ingles con modo conversacional y razonamiento multi-paso.
- Razonamiento avanzado: 23/24 en Hard Fluid-IQ (`v3_24hard`), incluyendo 4/4 en ARC Spatial, 4/4 en codigo dificil, 4/4 en tareas no vistas, 4/4 en matematicas, 4/4 en interactivas y 3/4 en memoria profunda.
- Generacion de codigo con auto-asistencia acoplada al compilador (`TypeMask` + `ShadowMonitor`) y verificadores deterministas exactos.
- Anti-alucinacion y edicion exacta: 13/14 en suite de 14 tareas (6/6 alucinacion, 3/3 codigo, 2/2 bucles).
- Soporte de tool calling / function calling, incluyendo llamadas directas a MCP y reutilizacion de KV cache de herramientas del 97-99%.
- Agentes autonomos con tool-loops de hasta 250+ rondas.
- Control de escritorio completo (computer-use): `screen_control`, `screen_action`, `screen_annotate` con HUD transparente no capturable, takeover fisico en menos de 10 ms y grounding visual en cascada de 3 niveles (parches en cache, OCR local, `GroundGUI-8B` / `Qwen4-VL`).
- Vision en vivo segura con comprobaciones NOCA de seguridad ligadas a observacion y bloqueos duros de ventanas protegidas.
- Edicion de video Cinema v2/v4 y produccion dual-PC.
- Rewind de razonamiento en vivo (`ThoughtGuard`) con checkpoints en RAM fijada por DMA, deteccion de espirales de hedging y razonamiento circular, y rebobinado en 9,6 ms.
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 2.000.000 de tokens, manteniendo coherencia en hilos largos y reutilizando el 97-99% de la KV cache de herramientas entre turnos, lo que reduce coste computacional en dialogos extensos.
- Generacion de codigo en produccion: soporta tool calling y llamadas directas a MCP, con auto-asistencia acoplada al compilador (`TypeMask` + `ShadowMonitor`) que verifica tipos y ediciones exactas, adecuado para integrarse en pipelines de CI/CD y entornos de edicion asistida.
- Agentes autonomos de larga duracion: con tool-loops de hasta 250+ rondas y rewind de razonamiento en 9,6 ms, es adecuado para tareas de automatizacion que requieren exploracion, deteccion de callejones sin salida y recuperacion automatica sin intervencion humana.
- Control de escritorio y computer-use: mediante `screen_control`, `screen_action` y `screen_annotate`, puede operar aplicaciones no protegidas en un escritorio completo, con HUD transparente invisible a capturas y takeover fisico en menos de 10 ms, util para automatizacion de tareas GUI y soporte remoto.
- Asistente de investigacion y analisis con memoria profunda: la arquitectura con 14 niveles criticos a 256/256 expertos y tabla de memoria Q8_0 en NVMe permite recordar y razonar sobre informacion extensa sin consumir VRAM de GPU, adecuado para analisis de documentos largos y sintesis.
- Edicion de video y produccion dual-PC: las capacidades Cinema v2/v4 y la coordinacion entre dos equipos permiten flujos de postproduccion asistidos por IA con control de escritorio en el PC de edicion emparejado.
- Despliegue local-first con privacidad: al ejecutarse en Intel Arc Pro B60 de 24 GiB con 0 MiB de VRAM para la tabla de memoria, es adecuado para entornos donde los datos no pueden salir de la infraestructura local, como salud, legal o desarrollo interno.

## Benchmarks y rendimiento

| Benchmark | Helix-Chimera-32B-A3B | Helix-Chimera-29B-A3B (anterior) |
|---|---|---|
| Hard Fluid-IQ (`v3_24hard`) | 23/24 (95,83%) | 20/24 (83,33%) |
| Standard Workstation (`v2_44tasks`) | 41/44 (93,18%) | 43/44 (97,73%) |
| Anti-Hallucination & Exact-Edit (14 tareas) | 13/14 (92,9%) | no disponible |
| ARC Spatial | 4/4 | no disponible |
| Hard Coding | 4/4 | no disponible |
| Unseen | 4/4 | no disponible |
| Math | 4/4 | no disponible |
| Interactive | 4/4 | no disponible |
| Deep Memory | 3/4 | no disponible |
| Decode speed coding | 105-118 tok/s | 126 tok/s |
| Decode speed prose | 67-70 tok/s | 63 tok/s |
| Decode speed 28K prose | 77,6 tok/s | no disponible |
| Prefill | 1.612-1.647 tok/s | 348 tok/s |
| Tool KV reuse | 97-99% | no disponible |
| VRAM footprint (total con KV) | 22,12-22,58 GiB | 21,59 GiB |

Nota: las mediciones se realizaron en Intel Arc Pro B60 de 24 GiB con `RadixArk` `DFlash2` y `MoE-Union 4/7/0.08`. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 22,12-22,58 GiB totales incluyendo KV cache, con 128K en Tier-0 y mascara `--k8v4-mask 0x223` (4 capas), sin spill. La tabla de memoria NVMe Q8_0 de 20,48B ocupa 0 MiB de VRAM en GPU.
- GPU recomendadas: Intel Arc Pro B60 de 24 GiB (hardware de referencia, con kernels SYCL Battlemage). No se especifican otras GPU en la informacion disponible.
- Cabe en consumer GPU: si, en Intel Arc Pro B60 de 24 GiB con margen bajo el limite de 22,92 GiB. No se confirma compatibilidad con otras GPU de consumo.
- Opciones de despliegue: motor propietario `helix-engine.exe` con kernels SYCL; soporte de GGUF (formato presente en el repo); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: decodificacion de 105-118 tok/s en codigo, 67-70 tok/s en prosa, 77,6 tok/s en prosa de 28K, 83,8 tok/s en codigo de 28K; prefill de 1.612-1.647 tok/s; arranque NVMe de 14-23 segundos; rewind de razonamiento en 9,6 ms; reutilizacion de KV cache de herramientas del 97-99%.
- Almacenamiento: el repo ocupa 96,1 GB; se requiere NVMe para la tabla de memoria Q8_0 de 20,48B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Helix-Chimera-32B-A3B | 32,42B nucleo / ~3B activos (52,90B con tabla NVMe) | 2.000.000 tokens | 23/24 Hard Fluid-IQ; 105-118 tok/s codigo | Apache 2.0 | Hugging Face (Wan0play/Helix-Chimera-32B-A3B) |
| Helix-Chimera-29B-A3B | 29B / ~3B activos | 2M tokens | 20/24 Hard Fluid-IQ; 126 tok/s codigo | no disponible | Version anterior del mismo autor |
| Qwen4 (referenciado en tags) | no disponible | no disponible | no disponible | no disponible | no disponible |
| GroundGUI-8B (componente de grounding) | 8B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas de la misma categoria (MoE de ~30B con contexto extenso) en terminos de MMLU, HumanEval o GSM8K. La comparativa se limita a la version anterior del mismo autor y a componentes referenciados en la model card.

## Limitaciones y advertencias

- Idiomas: solo soporta ingles (en); no se declara soporte multilingue, lo que limita su uso en castellano u otros idiomas.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: el autor reporta 6/6 en la suite anti-alucinacion, pero no se detallan tasas de alucinacion en dominios abiertos ni en produccion.
- Limitaciones de contexto: aunque declara 2.000.000 de tokens elasticos, el Tier-0 en VRAM es de 128K; el resto depende de DDR4 fijado y NVMe, con latencias no detalladas para contextos muy largos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el motor `helix-engine.exe` y `Argus.exe` son componentes propietarios del autor cuya licencia no se especifica en la informacion disponible.
- Caveats para produccion: el despliegue esta optimizado para Intel Arc Pro B60 con SYCL; no se confirma funcionamiento en otras GPU. El modelo depende de un ecosistema propietario (Argus, helix-engine) para sus capacidades de agente y computer-use. El repo ocupa 96,1 GB y requiere NVMe para la tabla de memoria. Las cifras de rendimiento son mediciones del autor en hardware especifico y no han sido verificadas de forma independiente. El modelo tiene 1 like y 1.397 descargas en el Hub, lo que indica adopcion limitada.
- Riesgo de seguridad en computer-use: el control de escritorio completo requiere las comprobaciones NOCA y los bloqueos de ventanas protegidas; su omision podria exponer el sistema a acciones no deseadas.

## Enlaces

- Hugging Face: https://huggingface.co/Wan0play/Helix-Chimera-32B-A3B
- Release Notes (21 Dec 2026): ./RELEASE_NOTES.md (relativo al repo)
- Visual PDF Guide: ./docs/Qwen_4_Helix_35B_Visual_Guide.pdf (relativo al repo)
- Full Technical Reference: ./argus/ARGUS_TECHNICAL_REFERENCE.md (relativo al repo)
- Benchmark Suite: ./benchmarks/Benchmarks.md (relativo al repo)
- UnbiasedByDefault (YouTube): https://www.youtube.com/@UnbiasedByDefault
