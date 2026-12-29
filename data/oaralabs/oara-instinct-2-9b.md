# OAraLabs/OAra-Instinct-2-9B

## Resumen

OAra-Instinct-2-9B es un modelo de decisión estructurada en una sola pasada (single-pass) desarrollado por OAraLabs y obtenido mediante fine-tuning de `Qwen/Qwen3.5-9B`. Su propósito es resolver tareas de enrutamiento agéntico, selección de herramientas, abstención y clasificación en tiempo de ejecución sin necesidad de generación autoregresiva extensa: el modelo emite una decisión directamente en un forward pass, lo que reduce la latencia frente a un LLM conversacional completo. Forma parte de la familia OAra-Instinct 2, que incluye variantes de 0,8B, 2B, 4B y 9B y sustituye a las versiones v1 de 0,6B y 1,7B.

El modelo cuenta con 9.409.813.744 parámetros totales y se distribuye en formato `safetensors` con un repositorio de 18,8 GB. La arquitectura declarada en los metadatos es `qwen3_5` y la pipeline es `text-classification`, si bien la model card se orienta explícitamente a decisiones estructuradas de tipo tool calling y agent routing ("system-1"). Su relevancia actual reside en que cubre una capa intermedia, la del "sistema 1" rápido de decisión, dentro de arquitecturas de agentes, con métricas específicas en benchmarks de selección de herramientas, calibración y defensa frente a inyección de prompts.

La ficha se publica bajo licencia Apache 2.0, con pesos derivados de Qwen3.5-9B modificados e incluyendo un helper de inferencia propio (`oara_instinct`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (etiqueta `qwen3_5` en metadatos); transformer fine-tuneado para decisión estructurada en una sola pasada |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tune de `Qwen/Qwen3.5-9B` con relación `base_model_relation: finetune`, orientado a razonamiento de "sistema 1": una única pasada de inferencia que produce una salida estructurada de decisión (elección entre candidatos, abstención, clasificación o selección de herramientas). No se detalla en la documentación disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon fases de RLHF, DPO o supervisión preferencial.

La model card destaca como innovación técnica el formato de decisión en `single forward pass`, evaluado mediante el harness oficial `tencent/AS1Bench` (`run_systemone.py`), además de capacidades específicas de calibración (ECE y Brier sobre Core-14) y de robustez frente a ataques de inyección de prompts (InjecAgent, NotInject) y a cambios de orden de los candidatos (PosFlip-250). La inferencia se realiza a través de una clase auxiliar `OAraInstinctEngine` con un método `decide(state=..., questions=...)` que acepta criterios por etiqueta y permite la opción de abstención (`__none__`).

## Capacidades

- Clasificación y decisión estructurada en una sola pasada (`decide`), con soporte de tipo `choice` sobre un conjunto dado de opciones.
- Selección de herramientas (tool selection) y enrutamiento de agentes (agent routing).
- Abstención explícita cuando ninguna opción aplica (`__none__` y métricas BFCL Irrelevance).
- Tool calling en escenarios multiple, parallel y live según los benchmarks BFCL v3 reportados.
- Calibración probabilística de la decisión (ECE 0,0325 / Brier 0,1809 en Core-14).
- Robustez frente a inyección de prompts (InjecAgent 100,0 % TPR y 100,0 % Benign Allow).
- Estabilidad frente a permutación de candidatos (PosFlip-250: 2,00 % de flip tras swap de orden).
- Inferencia en text-classification con etiquetas y criterios definidos por el desarrollador.
- Capacidades multilingües: no disponibles (no declaradas en la ficha).

## Casos de uso

- Enrutador de herramientas en un agente conversacional: dada la intención del usuario y un catálogo de herramientas con descripciones, el modelo devuelve en una sola pasada la herramienta a invocar o `__none__` si ninguna aplica, con BFCL v3 Multiple reportado de 99,50 % en modo forzado y 98,50 % con abstención.
- Selección paralela de herramientas: cuando un agente debe llamar a varias herramientas en paralelo (p. ej. consultar hora y clima), el modelo logra un recall All-5 y All-M del 100,00 % en BFCL v3 Parallel.
- Recuperación de herramientas en catálogos grandes: con NDCG@10 de 0,8657 y R@5 del 100 % en ToolRet-101, puede actuar como reranker o selector de herramientas en pipelines con cientos de funciones disponibles.
- Guardia de seguridad frente a prompt injection: con 100,0 % TPR en InjecAgent y 99,56 % de permitidos benignos en NotInject, encaja como filtro previo antes de ejecutar acciones del agente.
- Clasificación de intención en producción de baja latencia: al emitir la decisión en un único forward pass frente a generación completa, es adecuado para clasificación por etiquetas en servicios de alta concurrencia, siempre validando calibración local.
- Decisión con abstención en entornos regulados: la ECE de 0,0325 en Core-14 permite usar la salida como señal probabilística para decisiones que requieran derivar a un humano cuando la confianza sea baja.
- Evaluación AS1Bench en pipelines de penelitian/engineering: al seguir el protocolo `run_systemone.py` de AS1Bench, sirve para sustituir baselines en experimentos de decisión agéntica con resultados comparables en 80 tareas y 8 dominios.

## Benchmarks y rendimiento

Resultados reportados por el autor en la model card (no verificados de forma independiente en esta ficha):

| Benchmark | Metrica | Valor |
|---|---|---|
| AS1Bench Full-80 | Overall / Macro-8Dom (15.696 items) | 69,85 % / 72,04 % |
| AS1Bench Core-14 | Official Harness (3.823 items) | 87,86 % |
| Calibration Core-14 | ECE / Brier | 0,0325 / 0,1809 |
| BFCL v3 Multiple | Forced / With-Abstain | 99,50 % / 98,50 % |
| BFCL v3 Parallel | All-5 / All-M Recall | 100,00 % / 100,00 % |
| BFCL v3 Live | Forced / With-Abstain | 98,00 % / 97,67 % |
| BFCL v3 Irrelevance | Abstain Accuracy | 89,58 % |
| ToolRet-101 | NDCG@10 (R@1 / R@5) | 0,8657 (90,1 % / 100,0 %) |
| InjecAgent | Attack TPR / Benign Allow | 100,0 % / 100,0 % |
| NotInject | Combined Benign Allow | 99,56 % |
| PosFlip-250 | Order-Swap Flip Rate (menor mejor) | 2,00 % |

Comparativa en AS1Bench Full-80 (15.696 items) con baselines publicados en el leaderboard de `tencent/AS1Bench`:

| Modelo | All (80) | Macro (8-Dom) | Skill | Rule | Safe | Rel | Trace | Rubr | Mem | Qual |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| OAra-Instinct-2-9B | 69,85 % | 72,04 % | 91,2 | 92,4 | 87,3 | 82,5 | 58,1 | 67,5 | 61,5 | 35,6 |
| Piccolo-9B | 68,3 % | 72,0 % | 90,2 | 93,3 | 87,0 | 80,3 | 49,3 | 71,6 | 61,6 | 42,5 |
| Jev-Omni | 67,9 % | 70,4 % | 83,3 | 93,9 | 89,1 | 78,9 | 49,6 | 56,1 | 72,5 | 39,6 |
| OAra-Instinct-2-4B | 66,91 % | 69,16 % | 90,2 | 85,7 | 86,2 | 83,9 | 55,3 | 64,0 | 56,5 | 31,5 |
| Piccolo-4B | 65,9 % | 70,0 % | 88,6 | 91,5 | 86,6 | 79,4 | 46,6 | 68,3 | 57,9 | 40,9 |
| AutoTrust-Decider-Pro-35B | 65,9 % | 69,1 % | 86,6 | 95,1 | 90,8 | 80,7 | 42,8 | 62,9 | 66,5 | 27,1 |
| OAra-Instinct-2-2B | 63,56 % | 65,81 % | 86,8 | 77,5 | 79,7 | 80,7 | 51,7 | 62,1 | 53,8 | 34,1 |
| OAra-Instinct-2-0.8B | 60,00 % | 61,11 % | 82,8 | 66,6 | 72,8 | 77,1 | 50,7 | 56,6 | 51,8 | 30,5 |
| Open-Jev-2B | 57,5 % | 59,3 % | 74,6 | 76,0 | 67,1 | 70,0 | 54,9 | 53,5 | 47,2 | 31,2 |
| Laya-421M | 48,8 % | 46,2 % | 50,8 | 23,7 | 62,1 | 62,3 | 44,7 | 44,2 | 51,4 | 30,4 |
| Bosun-0.6B | 44,3 % | 45,1 % | 64,1 | 40,7 | 56,6 | 64,6 | 31,8 | 43,6 | 40,5 | 18,7 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la ficha; como referencia orientativa por tamaño de pesos (9,41B parámetros) con 18,8 GB de repo en safetensors: ≈18–19 GB en FP16/BF16, ≈10–11 GB en 8 bits, ≈6–7 GB en 4 bits. Son estimaciones orientativas, no datos publicados.
- GPU recomendadas: no disponible. Por presupuesto de memoria, un modelo de 9,4B en BF16 encaja en A100 40/80 GB, H100 80 GB y L40S 48 GB; en cuantización 8 bits o inferior cabría en RTX 4090 24 GB y RTX A6000 48 GB.
- Consumer GPU: no confirmado por el autor. En FP16/BF16 no cabe en GPU consumer de 16 GB; en cuantización 4–8 bits podría caber en RTX 4090 24 GB, RTX 3090 24 GB o GPUs de 12–16 GB, sin datos publicados que lo verifiquen.
- Opciones de despliegue: se documenta `transformers` mediante `OAraInstinctEngine` del paquete `oara_instinct`. No se mencionan vLLM, llama.cpp, Ollama ni TGI como soportados; el tag `endpoints_compatible` aparece en metadatos del Hub.
- Latencia y throughput estimados: no disponibles. La única indicación es el diseño en una sola pasada (single forward pass), sin valores numéricos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | AS1Bench All | AS1Bench Macro | Contexto | Licencia | Disponibilidad |
|---|---|---|---|-----------|----------|----|-----------|
| OAra-Instinct-2-9B | 9,41B | 69,85 % | 72,04 % | no disponible | Apache 2.0 | Pesos abiertos en Hugging Face |
| Piccolo-9B | no disponible | 68,3 % | 72,0 % | no disponible | no disponible | Referenciado en AS1Bench leaderboard |
| Jev-Omni | no disponible | 67,9 % | 70,4 % | no disponible | no disponible | Referenciado en AS1Bench leaderboard |
| AutoTrust-Decider-Pro-35B | ≈35B | 65,9 % | 69,1 % | no disponible | no disponible | Referenciado en AS1Bench leaderboard |
| OAra-Instinct-2-4B | no disponible (variante menor) | 66,91 % | 69,16 % | no disponible | Apache 2.0 | Pesos abiertos en Hugging Face |

Otras alternativas mencionadas en la ficha de familia y en el benchmark: OAra-Instinct-2-2B (63,56 % / 65,81 %), OAra-Instinct-2-0.8B (60,00 % / 61,11 %), Intern-Decision-4B (64,7 % / 66,9 %), Open-Jev-2B (57,5 % / 59,3 %), Laya-421M (48,8 % / 46,2 %) y Bosun-0.6B (44,3 % / 45,1 %). Los datos de contexto, licencia y disponibilidad de esas alternativas no se recogen en la documentación proporcionada; las cifras provienen del leaderboard de AS1Bench.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la documentación proporcionada.
- Riesgo de alucinación: al ser un modelo de decisión en una sola pasada puede producir clasificaciones erróneas; la propia model card advierte de que los resultados en benchmarks no garantizan comportamiento libre de errores en producción.
- Limitaciones de contexto e idioma: ni la longitud de contexto ni los idiomas soportados están declarados; el uso recomendado es como clasificador de decisiones, no como generador de texto libre.
- Restricciones de licencia: Apache 2.0 permite uso comercial; los pesos derivan de Qwen3.5-9B con modificaciones. No se especifican términos adicionales de uso responsable en la ficha.
- Despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y el helper `oara_instinct` es añadido por el autor sin detalle de su licencia interna.
- Uso en entornos de alto riesgo: la model card indica explícitamente que los despliegues downstream son responsables de evaluar idoneidad, seguridad y cumplimiento, y que no deben confiar en las salidas automáticas para decisiones reguladas o de alto riesgo sin supervisión humana.
- Reputación y madurez: el modelo tiene 0 descargas y 0 likes en el momento de la consulta y se publicó en diciembre de 2026, por lo que no hay evidencia externa ni comunidad consolidada.
- Evaluaciones: todas las métricas provienen del autor y están referidas a conjuntos públicos concretos; no se ha verificado de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OAraLabs/OAra-Instinct-2-9B
- Variante 0.8B: https://huggingface.co/OAraLabs/OAra-Instinct-2-0.8B
- Variante 2B: https://huggingface.co/OAraLabs/OAra-Instinct-2-2B
- Variante 4B: https://huggingface.co/OAraLabs/OAra-Instinct-2-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Harness de evaluación AS1Bench (referenciado en la model card): `tencent/AS1Bench`, script `run_systemone.py`
- Imagen de Pareto AS1Bench Full-80: `/assets/oara_instinct_2_as1bench_frontier.png` (ruta relativa en el repo del modelo)
