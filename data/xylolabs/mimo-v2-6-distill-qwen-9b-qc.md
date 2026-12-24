# Xylolabs/MiMo-V2.6-Distill-Qwen-9B-QC

## Resumen

MiMo-V2.6-Distill-Qwen-9B-QC es una version cuantizada para NPU de Qualcomm del modelo MiMo-V2.6-Distill-Qwen-9B, desarrollado por Xiaomi MiMo mediante ajuste fino supervisado de Qwen3.5-9B sobre datos generados internamente. El modelo original es un modelo agentico de 9.000 millones de parametros orientado a programacion, tareas generales de agente, programacion visual y ciberseguridad. Esta variante concreta ha sido producida por Xylolabs y empaqueta los pesos en binarios de contexto QNN para la NPU Hexagon de Qualcomm.

La relevancia de esta ficha reside en que permite ejecutar un modelo de 9B con capacidades agenticas sobre hardware integrado de Qualcomm (por ejemplo, la placa DragonWing QCS6490), fuera de GPUs convencionales. El autor reporta un rendimiento de 2,67 tokens por segundo en prefill y 2,31 tokens por segundo en decodificacion con una ventana de contexto de 1.024 tokens y un consumo de memoria RSS de 574 MB.

El modelo combina una arquitectura hibrida de 32 capas: 24 capas de Gated DeltaNet y 8 capas de atencion GQA con RoPE parcial. Se distribuye en 8 binarios de contexto con pesos compartidos (AR=8 y AR=1) mas una cabeza LM en dos partes, todo bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: 32 capas totales, 24 de Gated DeltaNet y 8 de GQA con Partial-RoPE |
| Parametros totales | 9.000 millones (modelo base MiMo-V2.6-Distill-Qwen-9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens en los binarios QNN publicados (ctx_len=1024) |
| Tipos de cuantizacion | GPTQ W4A16 con proteccion W8 por canal en proyecciones sensibles; cabeza LM en W8A16 |
| Idiomas soportados | Ingles, chino, coreano y multilingue |
| Licencia | MIT |
| Formato de pesos | Binarios de contexto QNN (ONNX Runtime QNN / FastRPC); estado recurrente y cache KV en UINT16 |

## Arquitectura y entrenamiento

El modelo base MiMo-V2.6-Distill-Qwen-9B parte de Qwen3.5-9B y aplica un ajuste fino supervisado con datos generados por la familia MiMo. La mezcla de datos SFT ponderada suma 77.400 millones de tokens totales, de los cuales 27.200 millones son tokens con perdida. Por dominio: codigo 23.200 millones (29,9 %), ciberseguridad 11.000 millones (14,2 %), general 22.000 millones (28,5 %) y visual 21.200 millones (27,4 %). El checkpoint publicado por Xiaomi se presenta como punto de partida para investigacion abierta en aprendizaje por refuerzo agentico.

La arquitectura del decodificador es hibrida: 24 de las 32 capas usan Gated DeltaNet (un mecanismo de estado recurrente lineal) y las 8 restantes usan atencion de grupo de consultas (GQA) con RoPE parcial. Esta combinacion reduce el coste de memoria del cache KV frente a una atencion completa. La version QC aplica cuantizacion GPTQ W4A16 en las proyecciones lineales, con proteccion W8 por canal en las proyecciones mas sensibles, y coloca la cabeza LM en W8A16. El empaquetado final consta de 8 binarios de contexto con pesos compartidos (relacion AR=8 y AR=1) mas una cabeza LM en dos partes, repartidos en 4 dominios de proteccion FastRPC.

## Capacidades

- Generacion de texto y razonamiento con modo de pensamiento explicito, activable mediante la plantilla de chat (campo `enable_thinking`).
- Programacion y tareas de ingenieria de software, incluyendo resolucion de incidencias en repositorios reales (evaluado en SWE Verified y SWE Pro).
- Tareas agenticas generales: uso de herramientas, ejecucion en terminal y automatizacion de flujos (Terminal Bench 2.1, Toolathlon-Verified, AutomationBench).
- Ciberseguridad ofensiva y defensiva dentro del conjunto de evaluacion MiMo Cyber.
- Programacion visual (generacion y edicion asistida de codigo con componente visual).
- Soporte multilingue en ingles, chino y coreano, con capacidades multilingues adicionales.
- Integracion con servidores compatibles con la API de OpenAI via SGLang y parser de razonamiento `mimo`.

## Casos de uso

- Automatizacion de tareas de ingenieria de software en repositorios: el modelo puede resolver incidencias y proponer parches, con resultados reportados de 61,1 en SWE Verified y 44,6 en SWE Pro, lo que lo hace apto para pipelines de triaje y generacion de PRs asistidos.
- Agentes de terminal y automatizacion de sistemas: con 37,1 en Terminal Bench 2.1 y 30,3 en AutomationBench, encaja en tareas de ejecucion de comandos y gestion de entornos controlados.
- Asistentes de ciberseguridad en entornos de formacion o laboratorio: la evaluacion MiMo Cyber (31,3 frente a 5,7 del base) indica mejoras sustanciales en analisis de vulnerabilidades y tareas de seguridad, siempre dentro de un uso legal y autorizado.
- Ejecucion en dispositivos integrados con NPU Hexagon: la cuantizacion W4A16 y el empaquetado QNN permiten desplegar generacion de texto en placas como QCS6490 DragonWing con 574 MB de RSS, util para asistentes locales sin GPU dedicada.
- Prototipado de agentes de atencion al cliente multilingues: el soporte de ingles, chino, coreano y multilingue cubre escenarios de soporte en regiones asiaticas, aunque limitado a una ventana de 1.024 tokens en la version QNN.
- Investigacion en aprendizaje por refuerzo agentico: el checkpoint SFT se publica como base para experimentos de RL, y la version QC sirve para validar inferencia en hardware de bajo consumo.
- Generacion de codigo asistida con componente visual: con 64,0 en MiMo Visual Coding, puede emplearse en herramientas de edicion de interfaz o generacion de codigo a partir de capturas.

## Benchmarks y rendimiento

Rendimiento de la version cuantizada QC sobre QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, 4 dominios de proteccion con pesos compartidos AR=8/AR=1, ctx_len=1024):

| Hardware | Precision | Binarios (shards+cabeza) | Prefill (pp128, AR=1) | Decode (tg32) | RSS / Temperatura |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + cabeza W8 | 4.543,3 MB | 2,67 tok/s | 2,31 tok/s | 574 MB / 52,0 °C |

Resultados del modelo base MiMo-V2.6-Distill-Qwen-9B (SFT) frente a Qwen3.5-9B, segun el informe tecnico de MiMo-V2.6:

| Dominio | Benchmark | Metrica | Qwen3.5-9B | MiMo-V2.6-Distill-Qwen-9B (SFT) |
|---|---|---|---|---|
| Codigo | SWE Verified | avg@3 | 60,0 | 61,1 |
| Codigo | SWE Pro | avg@3 | 32,0 | 44,6 |
| Codigo | MiMo Code (mini) | avg@3 | 19,5 | 51,6 |
| Ciberseguridad | MiMo Cyber (mini) | avg@3 | 5,7 | 31,3 |
| General | AutomationBench v1.0.6 | avg@1 | 5,0 | 30,3 |
| General | Terminal Bench 2.1 | avg@1 | 27,0 | 37,1 |
| General | Toolathlon-Verified | avg@1 | 25,9 | 35,2 |
| General | OfficeQA | avg@1 | 9,0 | 19,5 |
| General | JobBench | avg@1 | 2,6 | 18,3 |
| General | MiMo General (mini) | avg@1 | 28,5 | 62,2 |
| Visual | MiMo Visual Coding (mini) | avg@1 | 61,7 | 64,0 |

Los conjuntos marcados como (mini) son evaluaciones internas del equipo MiMo.

## Requisitos de hardware

- Hardware objetivo de esta ficha: NPU Qualcomm Hexagon (se ha probado en QCS6490 DragonWing, HTP v68), con 4 dominios de proteccion FastRPC y pesos compartidos.
- Memoria: el paquete de binarios ocupa 4.543,3 MB; el proceso consume 574 MB de RSS durante la inferencia con ctx_len=1024.
- GPU convencionales: no se han publicado resultados para A100, H100, RTX 4090 u otras GPU en la informacion disponible; los binarios QNN estan orientados a NPU, no a CUDA.
- Despliegue: `onnxruntime` y `onnxruntime-qnn` junto con `numpy` y `tokenizers<1`; el script de arranque es `run_qwen3_5_qcs6490.py`, incluido en el repositorio, con opcion `--bench`.
- Latencia y rendimiento medidos: 2,67 tok/s en prefill (pp128, AR=1) y 2,31 tok/s en decodificacion (tg32) con ctx_len=1024.
- Para el modelo base sin cuantizar, la model card recomienda SGLang con soporte de Qwen3.5, parser de razonamiento `mimo` y servidor compatible con API OpenAI; no se indican requisitos de VRAM concretos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Licencia | Notas |
|---|---|---|---|---|---|---|
| MiMo-V2.6-Distill-Qwen-9B-QC (este) | 9B, W4A16 GPTQ | 1.024 tokens en QNN | MIT | Hugging Face (Xylolabs) | NPU Qualcomm Hexagon | Binarios QNN, 2,31 tok/s en QCS6490 |
| MiMo-V2.6-Distill-Qwen-9B (base) | 9B | No disponible en la informacion proporcionada | MIT | Hugging Face (XiaomiMiMo) | GPU via SGLang | Checkpoint SFT sin cuantizar |
| Qwen3.5-9B | 9B | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Hugging Face (Qwen) | GPU via SGLang | Modelo de partida antes del SFT de MiMo; resultados inferiores en los benchmarks agenticos y de ciberseguridad |

No se dispone de datos sobre otros modelos cuantizados para NPU Hexagon comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La ventana de contexto efectiva en la version QNN se limita a 1.024 tokens, muy por debajo de lo habitual en modelos de 9B, lo que restringe conversaciones largas y tareas agenticas con mucho historial.
- El rendimiento en NPU es bajo (2,31 tok/s en decodificacion), apto para escenarios locales de bajo consumo pero no para interaccion fluida en tiempo real.
- Los benchmarks propios del modelo (MiMo Code, MiMo Cyber, MiMo General, MiMo Visual Coding) corresponden a evaluaciones internas del equipo MiMo y no son directamente comparables con evaluaciones publicas.
- No se reportan resultados de benchmarks del checkpoint cuantizado frente al modelo original en tareas de calidad, por lo que la perdida por cuantizacion GPTQ W4A16 no esta cuantificada.
- Riesgo de alucinacion no evaluado en la informacion proporcionada; en tareas de ciberseguridad (MiMo Cyber) y automatizacion de sistemas debe emplearse con supervision humana y en entornos controlados.
- Las restricciones de uso del modelo original prohiben fines ilicitos, fraudulentos o maliciosos, y exigen el cumplimiento de la legislacion aplicable; el texto de la restriccion aparece truncado en la informacion disponible.
- Sesgos conocidos no detallados en la informacion proporcionada.
- Proyecto comunitario independiente de Xylolabs; no esta afiliado, respaldado ni patrocinado por Qualcomm. Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm Incorporated.
- El soporte multilingue se declara para ingles, chino, coreano y multilingue, pero no hay evaluaciones cuantitativas por idioma en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/MiMo-V2.6-Distill-Qwen-9B-QC
- Modelo base: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Distill-Qwen-9B/tree/4ebd5043501b
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/mimo-v2-6-distill-qwen-9b-qc/
- Repositorio de benchmarks de NPU: https://github.com/XylolabsInc/npu-benchmarks
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de SGLang: https://docs.sglang.io/get_started/install.html
- Checkpoint RL de referencia (citacion): https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Pro-RL
