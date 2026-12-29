# smolnikov/ameli

## Resumen
Ameli es una familia de modelos multimodales de tipo agente con prioridad para el ruso, desarrollada por el Centro de Investigacion Smolnikov (Kirill Smolnikov / CapyAgent). El repositorio `smolnikov/ameli` actua como punto de entrada de la coleccion, que abarca variantes desde 2B hasta 35B-A3B MoE, pasando por 4B, 9B, 27B y versiones Omni (texto, vision y audio). El problema que aborda es disponer de modelos agenticos capaces de ejecutar herramientas, procesar imagenes y audio y mantener identidad linguistica rusa, con despliegue local en servidor, portatil o movil.

La arquitectura combina transformers con mezcla de expertos (MoE) en las variantes 35B-A3B y Qwen4-35B-A3B, con 3B parametros activos, decodificacion especulativa nativa mediante MTP (Multi-Token Prediction) y DFlash2, y soporte de proyeccion multimodal (`mmproj`). La relevancia actual reside en que colecciona multiples tamanos con licencias permisivas (Apache-2.0, OpenMDW-1.1) y cuantizaciones GGUF listas para `llama-server`, ademas de modelos especializados para auditoria de trayectorias, turco/tartaro y decisiones.

El repositorio `smolnikov/ameli` en si tiene 0 descargas y 1 like, por lo que las cifras de rendimiento provienen de las fichas enlazadas de la coleccion. La informacion disponible no detalla la longitud de contexto ni los datos de entrenamiento exactos de cada variante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con MoE (3B activos) en las variantes 35B-A3B y Qwen4-35B-A3B; modelos densos en 2B, 4B, 9B y 27B |
| Parametros totales | Desde 2B hasta 35B (35B-A3B); variantes Omni de E4B y densas de 4B, 9B y 27B |
| Parametros activos | 3B (variantes MoE 35B-A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (Q4_K_M, IQ4_XS, Q4_0, Q8_0, PLE-Q4_0) |
| Idiomas soportados | RU, EN (y TT/RU/EN en Ameli-Tatar; KK en Ameli-Decision) |
| Licencia | Apache-2.0 (OpenMDW-1.1 en Ameli-Omni-E4B y Tatar-Omni-E4B) |
| Formato de pesos | GGUF (con proyector `mmproj` para vision/audio) |

## Arquitectura y entrenamiento
La familia combina transformers densos (2B, 4B, 9B, 27B) y arquitecturas Mixture-of-Experts con 3B parametros activos en las variantes 35B-A3B y Qwen4-35B-A3B. Las versiones MoE emplean `PLE-Q4_0` como proyeccion de expertos cuantizada compartida (`11.52 GB` en Qwen4-35B-A3B) para reducir el peso total. Las variantes Omni (E4B, Tatar-Omni-E4B, 4B, etc.) incluyen soporte de vision via `mmproj` y audio en las Omni.

Segun la model card, todos los modelos se entrenaron sobre datasets abiertos comercialmente compatibles (`Apache-2.0`, `CC-BY-4.0`, `MIT`, `ODC-By`, `OpenMDW-1.1`) y se validaron en `llama-server` / `Betelgeuse bel-server`. No se proporcionan el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF/DPO. Innovaciones destacadas: decodificacion especulativa nativa (MTP con 15 tokens) y DFlash2 (Betelgeuse), que alcanzan hasta `287-296 tok/s` en Qwen4-35B-A3B.

## Capacidades
- Generacion de texto, razonamiento y codigo (la variante v1.4-soup enfatiza coding e IFEval).
- Capacidades de agente con tool calling y razonamiento multi-paso (test Agent80 hasta 80/80).
- Vision via `mmproj` e identidad visual (5/5 en las variantes principales).
- Audio en las variantes Omni (Ameli-Omni-E4B, Tatar-Omni-E4B).
- Multilingue: ruso e ingles como base, con tartaro (Ameli-Tatar), kazajo (Decision-0.6B) y parametros especificos.
- Decodificacion especulativa nativa (MTP) y DFlash2 en variantes MoE.
- Modelos especializados: auditoria de trayectorias de agentes (`Ameli-Trajectory-4B`), auditoria de compras publicas (Tender-4B) y calidad de ventas B2B (ROP-4B).
- Identidad robusta (20/20 en pruebas de identidad).

## Casos de uso
- Atencion al cliente automatizada en ruso: con tool calling y conversacion multi-turno, adecuado para entornos donde el idioma principal es el ruso y se requiere ejecucion de acciones (consultar pedidos, abrir tickets).
- Generacion de codigo en produccion: la variante v1.4-soup integra coding e IFEval y puede desplegarse detras de `llama-server` para pipelines de CI/CD.
- Agentes autonomos locales con herramientas: el test Agent80 (hasta 80/80) indica fiabilidad en cadenas de pasos con ejecucion de herramientas, util para asistentes de escritorio y automatizacion.
- Analisis multimodal en el borde: `Ameli-Omni-E4B` (5.33 GB en Q4_K_M) procesa imagen y audio en un portatil, sirviendo para transcripcion y comprension de capturas o grabaciones.
- Auditoria de trayectorias de agentes: `Ameli-Trajectory-4B` genera JSON con marcas `[S#]` para evaluar el comportamiento de agentes en produccion.
- Auditoria de compras publicas y ventas B2B: las variantes Tender-4B y ROP-4B actuan como auditores especializados en normativa rusa (44-FZ/223-FZ).
- Despliegue en movil: la variante 2B v0.7-mobile (`IQ4_XS` 1.27 GB) permite inferencia local en smartphones con velocidad de hasta 149 tok/s.
- Traduccion y atencion en tartaro: `Ameli-Tatar-4B` con `TUMLU 62.52%` y `tt_cyr 100%` para servicios en lengua tartara.

## Benchmarks y rendimiento
Resultados de la model card para las variantes principales (Agent80 = test agentico, max 80):

| Modelo | Version | Quant | Agent80 | Velocidad / Spec |
|---|---|---|---|---|
| Ameli-Qwen4-35B-A3B | v1.1 | Q4_K_M | 79/80 (98.75%) | 287-296 tok/s (G4), DFlash2 |
| Ameli-Qwen4-35B-A3B | v1.4-soup | IQ4_XS | 78/80 (97.5%) | DFlash2 |
| Ameli-Omni-E4B | v1.0 | Q4_K_M | 71/80 | 60.8-63.8 tok/s (L4) |
| Ameli-Tatar-Omni-E4B | v1.0 | Q4_K_M | 77/80 (96.2%) | L4, SIB-200 76.96%, TUMLU 47.67% |
| Ameli-Tatar-4B | v1.0 | Q8_0 | 76/80 + Agent-TT 38/40 | TUMLU 62.52%, SIB-200 65.20% |
| Ameli-35B-A3B | v0.9 | Q4_K_M | 76/80 (95.0%) | 371.1 tok/s |
| Ameli-27B | v0.8 | Q4_K_M | 77/80 (96.2%) | 162.1 tok/s |
| Ameli-9B | v0.7-balanced | Q4_K_M | 76/80 (95.0%) | 65.8 tok/s |
| Ameli-4B | v1.1 | Q4_K_M | 80/80 (100.0%) | MTP (15) |
| Ameli-2B | v0.7-mobile | IQ4_XS | 59/80 (Q8_0: 66/80) | 149 tok/s |
| Ameli-Decision-0.6B | v1.1 | — | macro 90.88%, ROC 0.99849 | 31.11 ms |

No se han publicado resultados de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware
- VRAM estimada (Q4_K_M): 35B-A3B ~22 GB; 27B ~17.7 GB; 9B ~6.2 GB; 4B ~2.9 GB; Omni-E4B ~5.3 GB; 2B ~1.3 GB.
- GPU recomendadas: A100 y H100 para los 35B-A3B y 27B a plena velocidad; L4 para las variantes E4B (60-64 tok/s); G4 para Qwen4-35B-A3B (287-296 tok/s con DFlash2).
- Consumer GPU: 4B (2.88 GB), 2B (1.27 GB) y Omni-E4B (5.33 GB) caben en GPUs de consumo (RTX 3060/4060/4090); el 9B en Q4_K_M (6.2 GB) cabe en RTX 4090 y similares.
- Despliegue: `llama-server` (llama.cpp) validado; cuantizaciones GGUF y `mmproj` para multimodal; el proyecto Betelgeuse (`bel-server`) soporta DFlash2.
- Latencia: hasta 371.1 tok/s en 35B-A3B (v0.9), 162.1 tok/s en 27B, 149 tok/s en 2B; en `Ameli-Decision-0.6B` 31.11 ms por pasada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Agentico | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ameli-Qwen4-35B-A3B | 35B (3B activos) | No disponible | 79/80 | Apache-2.0 | GGUF en HF |
| Ameli-4B v1.1 | 4B | No disponible | 80/80 | Apache-2.0 | GGUF en HF |
| Qwen 2.5 / Qwen3 (familia base) | ~0.6B-72B | No disponible en esta ficha | No disponible | Apache-2.0 (segun variante) | GGUF en HF |
| Llama 3.x 8B / 70B | 8B / 70B | No disponible en esta ficha | No disponible | Llama Community License | GGUF en HF |

La comparativa con modelos ajenos no puede establecerse con datos exactos porque la informacion disponible no incluye sus mediciones; solo se dispone de los resultados Agent80 de la propia familia Ameli.

## Limitaciones y advertencias
- Contexto maximo y datos de entrenamiento no declarados; puede haber limitaciones de ventana no documentadas.
- Enfoque principal en ruso y ingles; otros idiomas (tartaro, kazajo) solo en variantes especificas, con cobertura limitada.
- Riesgo de alucinacion: los modelos agente pueden ejecutar acciones erroneas en produccion; los benchmarks internos (Agent80) no sustituyen validacion externa.
- `Ameli-2B` muestra un Agent80 bajo (59/80 en IQ4_XS), por lo que no es recomendable para agentes autonomos criticos.
- Sesgos no documentados y ausencia de evaluacion en taxonomias publicas (MMLU, HumanEval, GSM8K).
- `OpenMDW-1.1` en variantes Omni: revisar la licencia antes de uso comercial; el resto es Apache-2.0.
- El repositorio `smolnikov/ameli` tiene 0 descargas y 1 like, lo que indica baja validacion comunitaria; los modelos estan alojados en repositorios separados.

## Enlaces
- Hugging Face: https://huggingface.co/smolnikov/ameli
- Coleccion Ameli: https://huggingface.co/collections/smolnikov/ameli-russian-multimodal-agentic-models-6b16ce3c5dc8a72960567fc1
- Codigo y documentacion: https://github.com/smolnikov-k/ameli
- Web del autor: https://smolnikovresearch.ru/models/ameli/
- Demo: https://ameliai.ru
- Ameli-Qwen4-35B-A3B-GGUF: https://huggingface.co/smolnikov/Ameli-Qwen4-35B-A3B-GGUF
- Ameli-Omni-E4B-GGUF: https://huggingface.co/smolnikov/Ameli-Omni-E4B-GGUF
- Ameli-Tatar-Omni-E4B-GGUF: https://huggingface.co/smolnikov/Ameli-Tatar-Omni-E4B-GGUF
- Ameli-Tatar-4B-GGUF: https://huggingface.co/smolnikov/Ameli-Tatar-4B-GGUF
- Ameli-Tender-4B-GGUF: https://huggingface.co/smolnikov/Ameli-Tender-4B-GGUF
- Ameli-ROP-4B-GGUF: https://huggingface.co/smolnikov/Ameli-ROP-4B-GGUF
- Ameli-Trajectory-4B-GGUF: https://huggingface.co/smolnikov/Ameli-Trajectory-4B-GGUF
- Ameli-Decision-0.6B: https://huggingface.co/smolnikov/Ameli-Decision-0.6B
- Ameli-35B-A3B-GGUF: https://huggingface.co/smolnikov/Ameli-35B-A3B-GGUF
- Ameli-27B-GGUF: https://huggingface.co/smolnikov/Ameli-27B-GGUF
- Ameli-9B-GGUF: https://huggingface.co/smolnikov/Ameli-9B-GGUF
- Ameli-4B-GGUF: https://huggingface.co/smolnikov/Ameli-4B-GGUF
- Ameli-2B-GGUF: https://huggingface.co/smolnikov/Ameli-2B-GGUF
- Kivok 0.3B: https://huggingface.co/smolnikov/kivok-0.3b
- Migom 2B: https://huggingface.co/smolnikov/migom-2b
