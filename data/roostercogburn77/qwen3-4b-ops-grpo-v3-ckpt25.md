# RoosterCogburn77/qwen3-4b-ops-grpo-v3-ckpt25

## Resumen

qwen3-4b-ops-grpo-v3-ckpt25 es un ajuste fino del modelo Qwen/Qwen3-4B-Instruct-2507, desarrollado por el usuario RoosterCogburn77 en el marco de la competición White Circle Halo. El modelo está especializado en triaje de incidentes de operaciones (Linux, Docker y servicios), siguiendo un contrato estricto de "evidencia primero": debe citar las líneas de evidencia que utiliza, abstenerse cuando falta información y rechazar premisas incorrectas en lugar de aceptarlas.

El modelo resuelve un problema concreto: dado un conjunto de evidencias de un incidente, produce un JSON de análisis con entre una y cuatro líneas citadas, una evaluación de premisa, un veredicto y un código de fallo, seguido de una tripleta `VERDICT|FAULT_CODE|PREMISE_ASSESSMENT`. Se entrenó con un calentamiento SFT ligero (18 pasos) seguido de GRPO determinista en línea (25 pasos) sobre un conjunto de prompts con alta proporción de premisas erróneas (310 de 600 filas).

Con 4.022 millones de parámetros, el modelo es relevante por su enfoque en la disciplina de evidencia y la abstención controlada, capacidades poco habituales en modelos de 4B, y por publicar resultados de evaluación rigurosos con intervalos de confianza y verificadores estrictos sobre conjuntos de retención (in-distribution, OOD, capturas reales, contrafactuales y perturbados).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (la configuracion de servicio usa max-model-len 8192) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer denso de 4B parametros, y se post-entrena mediante un pipeline de dos fases. La primera fase es un calentamiento SFT ligero (`sft_qwen3_4b_ops_light.yaml`): 18 pasos con learning rate 3e-6 sobre una GPU H200, dando lugar al checkpoint-12. La segunda fase es GRPO determinista en linea (`grpo_qwen3_4b_ops_det_v3_test.yaml`): 25 pasos sobre `grpo_train_v3.jsonl`, un conjunto de prompts ponderado hacia premisas erroneas (310 de 600 filas). El entrenamiento se ejecuto con un servidor vLLM y el entrenador en 2 GPU H200 mediante HF Jobs, usando los terminos de recompensa estandar de Halo (precision 1.0 y formato 0.25), beta 0.04, perdida DAPO y recompensas escaladas por batch. El checkpoint resultante es el que se documenta.

El dataset de entrenamiento, `RoosterCogburn77/ops-evidence-v1`, es completamente procedural, sin LLM en el bucle y sin datos privados. La innovacion principal no es arquitectonica sino de contrato: el modelo aprende a citar evidencia, a abstenerse y a refutar premisas incorrectas, con una regex de formato endurecida respecto a la version v2. La evaluacion se realizo con el verificador estricto de Halo (contrato JSON exacto, evidencia citada y correccion de premisa, veredicto y codigo de fallo) en una unica ejecucion en Modal con 1 GPU H200, imagen `vllm-0.32.0-1.3.0`, semillas 42, 137 y 2026, con bootstrap emparejado por item y sha256 de cada salida registrado en el MANIFEST.

## Capacidades

- Generacion de analisis JSON estructurado para triaje de incidentes: 1-4 lineas de evidencia citadas, evaluacion de premisa, veredicto y codigo de fallo.
- Emision de una tripleta en caja `VERDICT|FAULT_CODE|PREMISE_ASSESSMENT` tras el JSON.
- Abstención ante evidencia faltante (premise-refusal): el modelo rechaza responder cuando no hay datos suficientes.
- Refutacion de premisas incorrectas en la pregunta en lugar de asentir con ellas.
- Razonamiento multi-paso sobre evidencia de sistemas (Linux, Docker, servicios).
- Capacidades generales heredadas del modelo base (matematicas simples, formato CSV, conteo de palabras), medidas en el conjunto Canary-100.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Triaje automatizado de incidentes en produccion: dado un volcado de logs y evidencias de un servicio, el modelo genera un JSON con las lineas citadas, el veredicto y el codigo de fallo, lo que permite integrarlo en pipelines de alerta y escalado con trazabilidad de la evidencia utilizada.
- Asistencia a operadores de guardia (on-call): el modelo puede preclasificar incidentes de Linux, Docker y servicios y proponer un codigo de fallo, reduciendo el tiempo de diagnostico inicial antes de la intervencion humana.
- Verificacion de hipotesis en postmortems: el modelo evalua si la premisa de un informe de incidente esta soportada por la evidencia disponible y la refuta cuando es incorrecta, lo que ayuda a evitar conclusiones erroneas en la documentacion.
- Enrutamiento de tickets de soporte tecnico: la clasificacion por codigo de fallo y la abstención ante evidencia insuficiente permiten derivar automaticamente los casos mal documentados a un humano en lugar de forzar una respuesta.
- Auditoria de evidencias en sistemas de monitorizacion: el modelo cita explicitamente las lineas que utiliza, lo que facilita la revision posterior y el cumplimiento de requisitos de trazabilidad en entornos regulados.
- Evaluacion y formacion de equipos SRE: el modelo sirve como referencia de triaje con contrato de evidencia, util para comparar decisiones humanas frente a un criterio reproducible y medible.
- Deteccion de premisas erroneas en consultas de operadores: cuando un operador pregunta asumiendo un fallo que la evidencia no respalda, el modelo refuta la premisa en lugar de confirmarla, lo que evita diagnosticos sesgados.

## Benchmarks y rendimiento

Resultados del verificador estricto (contrato JSON exacto, evidencia citada y correccion de premisa, veredicto y codigo de fallo). Base frente a este checkpoint, T=0.7, top_p 0.95, top_k 20, 3 semillas:

| Suite | Base -> este checkpoint | Delta [IC 95%] | Greedy (T=0): base -> este checkpoint |
|---|---|---|---|
| ID-120 (in-distribution) | 0.5444 -> 0.9611 | +0.417 [+0.331, +0.508] | 0.5583 -> 0.9833 |
| OOD-120 (fallos/servicios/entidades retenidos) | 0.5583 -> 0.9278 | +0.369 [+0.289, +0.456] | 0.5583 -> 0.9250 |
| Real-WSL-30 (30 capturas reales) | 0.6444 -> 0.9222 | +0.278 [+0.122, +0.422] | 0.6333 -> 0.9667 |
| Counterfactual-40 pares | 0.5208 -> 0.8958 | +0.375 [+0.275, +0.483] | 0.5000 -> 0.8875 |
| Perturbed-60 | 0.6167 -> 0.8556 | +0.239 [+0.106, +0.372] | 0.5667 -> 0.9000 |
| Canary-100 (regresion general, greedy) | - | - | 0.7500 -> 0.7400 |

Pares contrafactuales (ambas mitades correctas / misma etiqueta de premisa en ambas mitades), base / checkpoint v2-data / este checkpoint:

| Tipo de par | Base | Checkpoint v2-data | Este checkpoint | Pares |
|---|---|---|---|---|
| Premisa invertida | 0.718 / 0.000 | 0.718 / 0.282 | 0.974 / 0.026 | 39 |
| Linea eliminada | 0.024 / 0.500 | 0.833 / 0.000 | 0.786 / 0.000 | 42 |
| Servicio intercambiado | 0.000 / 1.000 | 0.590 / 0.026 | 0.667 / 0.026 | 39 |

Acuerdo de premisa en items con premisa erronea y fallo presente (etiqueta `SUPPORTED` con el fallo correcto; S1), ood120, 3 semillas, 60 filas: base 0/60, checkpoint v2-data 6/60 = 0.100, este checkpoint 1/60 = 0.017; sobre todos los items con premisa erronea (120 filas): 8/120 -> 1/120 -> 1/120.

Canary-100 por tipo (base / v2-data / este): bullets_forbidden 0.85 / 0.85 / 0.90; non_ops_json 1.00 / 1.00 / 1.00; plain_math 0.20 / 0.25 / 0.20; sorted_csv 0.70 / 0.50 / 0.60; uppercase_wordcount 1.00 / 1.00 / 1.00.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada; con 4.022 millones de parametros, en bfloat16 los pesos ocupan aproximadamente 8 GB, a lo que hay que sumar la cache KV segun la longitud de contexto.
- GPU recomendadas: el autor evalua y entrena con NVIDIA H200 (1 GPU para evaluacion, 2 GPU para GRPO). Tambien se menciona una ejecucion en Modal con 1 GPU H200.
- Cabe en GPU de consumo: no disponible en la informacion proporcionada; por tamano (4B), es plausible en GPUs de consumo con cuantizacion, pero no se documenta.
- Opciones de despliegue: vLLM (`vllm serve . --served-model-name tuned --max-model-len 8192 --dtype bfloat16 --generation-config vllm`), compatible con text-generation-inference y endpoints_compatible segun los tags; llama.cpp u Ollama no se mencionan.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-4b-ops-grpo-v3-ckpt25 | 4.022 M | no disponible (servicio a 8192) | 0.9611 en ID-120 (T=0.7, 3 semillas) | apache-2.0 | Hugging Face |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4.022 M | no disponible | 0.5444 en ID-120 (T=0.7, 3 semillas) | apache-2.0 | Hugging Face |
| Checkpoint v2-data (misma receta, datos v2) | 4.022 M | no disponible | 0.7200 en Canary-100 greedy; 0.100 en S1 | apache-2.0 | no disponible como modelo publico |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Bajo evidencia perturbada, el modelo sobre-refuta premisas correctas: en Perturbed-60, con premisa correcta y fallo presente (filas de fallos OOD distintos de INODE_EXHAUSTION: OOM_KILLED_CGROUP, DNS_RESOLVE_SERVFAIL, UPSTREAM_BAD_GATEWAY), la tasa cae a 17/21 = 0.810 (base 21/21, v2-data 21/21); en evidencia limpia la misma celda es 0.956.
- El fallo retenido INODE_EXHAUSTION se etiqueta como DISK_FULL_ENOSPC en todas las variantes, incluida la base, porque su linea de evidencia (`no space left on device`) coincide con la del fallo entrenado DISK_FULL_ENOSPC; afecta a ambas celdas de premisa (ood120: 12 de 60 filas con premisa erronea y 15 de 60 con premisa correcta).
- Se documentan nueve refutaciones falsas de una premisa correcta (el texto de la model card queda truncado en ese punto).
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada; el contrato de evidencia y la abstención mitigan parcialmente el riesgo, pero no lo eliminan.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Limitaciones de contexto o idioma: no disponible en la informacion proporcionada; los idiomas no estan declarados.
- Restricciones de licencia: apache-2.0, permite uso comercial con las condiciones de la licencia.
- Caveat para produccion: el modelo esta especializado en triaje de operaciones; el rendimiento en tareas generales es limitado (plain_math 0.20 en Canary-100) y el "ops bleed" se midio como 0 en todas las variantes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RoosterCogburn77/qwen3-4b-ops-grpo-v3-ckpt25
- Dataset de entrenamiento: https://huggingface.co/datasets/RoosterCogburn77/ops-evidence-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Script de evaluacion (referenciado en la model card): `ops_evidence_v1/pipeline/eval_model_cli.py`
- Configuraciones del pipeline (referenciadas): `ops_evidence_v1/pipeline/configs/`
