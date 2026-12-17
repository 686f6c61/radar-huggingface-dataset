# Rigos/nemotron-3.5-lightning-cyberdef

## Resumen

Nemotron-3.5-Lightning-CyberDef es un ajuste fino (post-entrenamiento) del modelo base `nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16` de NVIDIA, desarrollado por el equipo formado por `@Rigos0` y `@xenagarage` para la competicion White Circle Halo (track `ft-nemotron`). El modelo esta especializado en defensa ciberseguridad: investigacion de incidentes, generacion de consultas SQL de deteccion, threat hunting y analisis de cadenas de ataque (ATT&CK).

El ajuste se realizo en dos etapas sobre una unica GPU NVIDIA H200 usando Halo 1.3.0: primero un SFT con 137 turnos de asistente procedentes de 26 investigaciones completas de self-play, y despues un GRPO offline con 39 pares de preferencia verificados. El objetivo era corregir los bucles infinitos de llamadas a herramientas del modelo base y mejorar la calidad de las detecciones ejecutables.

Es relevante porque demuestra que un ajuste fino ligero (LoRA de rango 16 con reconocimiento de expertos, ~12 minutos de entrenamiento) sobre un modelo MoE de 30B puede mejorar de forma medible tareas de ciberseguridad defensiva: las detecciones SQL ejecutables pasaron de 2,67 a 7,33 sobre 25 (2,75x) en el benchmark Cisco Sec-ACE Defense, con un 15,7% menos de turnos de investigacion y un 12,7% menos de tokens de contexto procesados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Nemotron H (transformer hibrido, segun tag `nemotron_h`); MoE con 30B-A3B |
| Parametros totales | 31.577.940.288 (~31,6B) |
| Parametros activos | ~3B (denominacion A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16; repo de 63,2 GB) |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Open Model License (`nvidia-open-model-license`) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base `NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16`, etiquetada como `nemotron_h` en el Hub, con 31,6B parametros totales y ~3B activos (MoE). El post-entrenamiento se aplico con LoRA BF16 de rango 16 con reconocimiento de expertos sobre las proyecciones `q_proj, k_proj, v_proj, o_proj, in_proj, out_proj, up_proj, down_proj`, con `merge_expert_lora_on_save: true`.

El proceso tuvo dos fases. La etapa 1 (SFT de intento completo) uso 137 turnos supervisados de asistente extraidos de 26 investigaciones completas de self-play que pasaron el filtro, seleccionadas de forma determinista entre 687 cazas del base Nemotron y 12.883 turnos, con 1 epoca y `lr=3e-5`. Esta etapa elimino los bucles infinitos de herramientas en el entorno de desarrollo Windows (de 3 a 0 bucles). La etapa 2 (GRPO offline balanceado) uso 39 pares de preferencia verificados (18 de SQL en Windows, 2 de formato de tactica ATT&CK, 19 de aperturas de Splunk) con recompensas binarias 1/0 y trazas de razonamiento nativas conservadas en ganadores y perdedores, `lr=3e-5`, 2 epocas (40 actualizaciones) y `kl_beta=0.0`, con ~12 minutos de entrenamiento y ~3 minutos de fusion de checkpoints en una H200. Los datos de entrenamiento procedieron de `EchoLake Atomic Red Team` (CC0, con 50 tecnicas reservadas para desarrollo), capturas de Splunk de EchoLake, `Cisco Talos EvidenceForge` y `panw-fw-samples`, verificados de forma determinista con DuckDB, SQLite y Splunk en vivo, sin juez LLM ni destilacion de modelos cerrados.

## Capacidades

- Generacion de texto conversacional y razonamiento en el dominio de ciberseguridad defensiva.
- Investigacion de incidentes multi-turno con llamadas a herramientas (tool calling), orientada a entornos de defensa offline.
- Generacion de consultas SQL de deteccion ejecutables (25 consultas evaluadas en Sec-ACE).
- Threat hunting sobre datos OTRF y resolucion de cadenas de ataque compuestas (ATT&CK).
- Analisis de phishing y de alertas de IDS de red (evaluados como tareas no entrenadas).
- Operacion en entornos Splunk (aperturas de consulta evaluadas en Splunk BOTS).
- Razonamiento multi-paso y trazas de razonamiento nativas preservadas del modelo base.
- Capacidad general mantenida: instrucciones (IFEval 88%), conocimiento general (MMLU 60%) y matematicas (GSM8K 96%) en el spot check de 100 preguntas.
- Llamada a herramientas en paralelo: capacidad presente pero con una caida de 2 items respecto al base (60% a 52% en el spot check).

## Casos de uso

- Triaje de incidentes en SOC: el modelo gestiona investigaciones multi-turno sobre entornos Docker offline, generando consultas SQL de deteccion y reduciendo los turnos de investigacion un 15,7% frente al base, lo que acelera el cierre de alertas.
- Generacion de reglas de deteccion SQL: produce consultas ejecutables verificadas contra DuckDB y SQLite, adecuadas para pipelines de deteccion donde se requiere que la consulta corra sin errores.
- Threat hunting sobre telemetria OTRF: resuelve cadenas de ataque compuestas (mejora de +6,45 pp en Compound Chains) a partir de datos de Atomic Red Team, util para equipos que validan tecnicas ATT&CK.
- Analisis de aperturas en Splunk: genera consultas iniciales para investigaciones en Splunk BOTS, aunque con rendimiento similar al base (15,33 frente a 16,00 sobre 136 preguntas), por lo que conviene usarlo como asistente y no como sustituto.
- Automatizacion de respuesta a phishing: clasifica y analiza muestras de phishing (19,33/30 frente a 21,00 del base), util como primer filtro en bandejas de correo.
- Asistente de formacion en ciberseguridad: el modelo conserva capacidades generales (IFEval 88%, GSM8K 96%) y puede explicar tecnicas ATT&CK y procedimientos de investigacion en conversaciones multi-turno.
- Integracion en pipelines de CI/CD de seguridad: al soportar tool calling y despliegue con vLLM en BF16, puede servir como agente que ejecuta consultas de validacion contra bases de datos de telemetria.

## Benchmarks y rendimiento

Resultados en Cisco Sec-ACE Defense (34 entornos Docker offline, 189 tareas; media de 3 semillas emparejadas 42, 43 y 44; servicio vLLM BF16 en H100):

| Metrica (media de 3 semillas) | Base Lightning 30B | CyberDef 30B | Cambio |
|---|---:|---:|---:|
| Detecciones SQL ejecutables (/25) | 2,67 | 7,33 | 2,75x |
| Turnos de investigacion del agente (total 3 semillas) | 10.635 | 8.965 | -15,7% |
| Tokens de contexto procesados (total 3 semillas) | 163,5M | 142,7M | -12,7% |
| Defensa offline total (/189) | 101,33 (53,6%) | 106,33 (56,3%) | +5,00 (+2,65 pp) |
| OTRF Threat Hunting (/98) | 34,00 | 38,67 | +4,67 (+4,76 pp) |
| OTRF Compound Chains (/31) | 16,67 | 18,67 | +2,00 (+6,45 pp) |
| Phishing (/30, sin entrenar) | 21,00 | 19,33 | -1,67 |
| Network IDS (/30, sin entrenar) | 29,67 | 29,67 | 0,00 |

Total combinado con Splunk BOTS (3 entornos Splunk en vivo, 136 preguntas; 325 preguntas en total):

| Ejecucion (H100 BF16) | Total /325 | Offline /189 | Splunk BOTS /136 |
|---|---:|---:|---:|
| Base, media de 3 semillas | 117,33 (36,1%) | 101,33 (53,6%) | 16,00 (11,8%) |
| CyberDef, media de 3 semillas | 121,67 (37,4%) | 106,33 (56,3%) | 15,33 (11,3%) |

Spot check de capacidad general (100 preguntas, 25 por categoria):

| Benchmark (25 preguntas cada uno) | Base | CyberDef | Cambio |
|---|---:|---:|---:|
| Instrucciones (IFEval) | 88% (22) | 88% (22) | 0 pp |
| Conocimiento general (MMLU) | 60% (15) | 60% (15) | 0 pp |
| Matematicas (GSM8K) | 96% (24) | 96% (24) | 0 pp |
| Tool calling | 60% (15) | 52% (13) | -8 pp |
| Total (100 preguntas) | 76% | 74% | -2 pp |

Como referencia, la ejecucion publicada por Cisco via API para `nemotron-lightning` obtuvo 93/325 (78 offline + 15 BOTS).

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: ~63,2 GB de pesos, por lo que se necesita al menos una GPU de 80 GB (H100, H200 o A100 80GB) para cargar el modelo completo en BF16.
- El modelo fue entrenado y evaluado en una unica GPU NVIDIA H200 (entrenamiento) y H100 (serving con vLLM en BF16).
- No cabe en GPUs de consumo (RTX 4090 de 24 GB) en BF16; se requeriria cuantizacion, no documentada en la informacion disponible.
- Opciones de despliegue: vLLM (usado en la evaluacion), transformers. No se documentan soportes para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Si se documenta el coste de entrenamiento (~12 minutos de GRPO mas ~3 minutos de fusion en una H200) y el ahorro de inferencia en tokens de contexto (-12,7%) y turnos (-15,7%).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento Sec-ACE (3 semillas) | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| Nemotron-3.5-Lightning-CyberDef 30B | 31,6B totales / ~3B activos | no disponible | 106,33/189 offline; 121,67/325 total | NVIDIA Open Model License | Hugging Face (Rigos) |
| NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 (base) | 31,6B totales / ~3B activos | no disponible | 101,33/189 offline; 117,33/325 total | NVIDIA Open Model License | Hugging Face (NVIDIA) |
| Nemotron Lightning via API de Cisco (referencia publicada) | no disponible | no disponible | 93/325 total (78 offline + 15 BOTS) | no disponible | API de Cisco |

No se dispone de datos de otros modelos de ciberseguridad comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El spot check de capacidad general se basa en 100 preguntas, insuficiente para establecer equivalencia estadistica; el propio autor lo advierte.
- Caida de 8 pp en tool calling en paralelo: el modelo emite solo la primera de varias llamadas requeridas.
- Empeoramiento en phishing (-1,67 sobre 30) y en Splunk BOTS (-0,67 sobre 136), tareas no entrenadas o parcialmente cubiertas; no debe asumirse mejora universal.
- Riesgo de alucinacion en consultas de deteccion: aunque las SQL mejoran, solo 7,33 de 25 son ejecutables, por lo que la mayoria de consultas generadas no pasan validacion.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles; la model card no documenta cobertura multilingue.
- Restricciones de licencia: NVIDIA Open Model License, con terminos adicionales que deben revisarse antes de uso comercial.
- El modelo esta especializado en defensa ciberseguridad; su uso fuera de ese dominio puede degradar respecto al base.
- Requiere hardware de gama alta (GPU de 80 GB) para inferencia en BF16; no hay cuantizaciones publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rigos/nemotron-3.5-lightning-cyberdef
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Demo interactiva y threat hunt: https://huggingface.co/spaces/Rigos/nemotron-cyberdef
- Dataset publico de entrenamiento: https://huggingface.co/datasets/Rigos/cyberdef-sft-grpo
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
