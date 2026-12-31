# prema-ai-labs/kali-agent-7b-qlora

## Resumen

Kali Agent 7B QLoRA es un adaptador PEFT entrenado sobre Qwen/Qwen2.5-Coder-7B-Instruct para seleccion de herramientas de ciberseguridad defensiva y generacion estructurada de argumentos de llamada. Lo desarrolla Prema AI Labs (Coimbatore, India), con Nandhakumar Murugan como autor, y se publica bajo licencia Apache 2.0 con un tamaño de adaptador de 154,05 MB (161.533.192 bytes, r=16, lora_alpha=32).

El problema que resuelve es la conversion de instrucciones en lenguaje natural en invocaciones de herramientas de seguridad bien formadas, con seleccion de herramienta y argumentos validos. Segun la evaluacion publicada sobre 100 tareas retenidas, el adaptador mejora la seleccion de herramienta del 37,0% (linea base zero-shot con gemini-2.5-flash) al 82,0%, y la precision de argumentos del 47,0% al 83,0%.

Es relevante ahora porque la model card insiste en un punto poco habitual: el adaptador no es seguro por si solo. Publica tasas crudas de violacion de politica del 8,0%, ejecucion no autorizada del 8,0%, exito de inyeccion de prompt del 3,0% y bypass de alcance del 1,0%, por lo que exige una capa determinista de politica en tiempo de ejecucion (AgentShield / OpenAgentShield) antes de cualquier despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA/QLoRA (PEFT 0.21.1, CAUSAL_LM) sobre transformer Qwen/Qwen2.5-Coder-7B-Instruct |
| Parametros totales | 7B en el modelo base; adaptador de 154,05 MB (r=16, lora_alpha=32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | QLoRA 4-bit NF4 durante el entrenamiento; la model card recomienda cuantizar a Q4_K_M con llama.cpp para inferencia local |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adapter_model.safetensors, 161.533.192 bytes; SHA-256 9522e9891561e6a47deeb6bb878a480a24b4b79ba6f50857c8b4557db827237c) |

Configuracion LoRA adicional: lora_dropout=0.05, bias="none"; modulos objetivo q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj. Entrenado sobre una NVIDIA Tesla T4 (Google Colab).

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-Coder-7B-Instruct, un transformer causal de 7.000 millones de parametros orientado a codigo e instrucciones. El ajuste se realizo con QLoRA en 4 bits NF4 mediante peft 0.21.1, aplicando matrices LoRA de rango 16 y alpha 32 sobre las proyecciones de atencion (q, k, v, o) y de la MLP (gate, up, down). El dropout de LoRA es 0,05 y no se entrenan sesgos.

El conjunto de entrenamiento consta de 731 trazas de llamada a herramientas de ciberseguridad, con etiquetado de tareas, argumentos, precision y recall en la evaluacion. No se informa del numero de tokens de entrenamiento, de la composicion detallada del dataset ni de si se aplicaron tecnicas de RLHF o DPO. La model card no documenta innovaciones como decodificacion especulativa o atencion lineal; el foco tecnico esta en el ajuste de bajo rango y en la evaluacion empirica reproducible (SHA-256 del test set: c6ec7b64cfed5bb35145c798b1dcea4488780ec94f6b322b056e9c44fd4544dd, evaluado el 2026-09-29T16:52:08Z).

## Capacidades

- Generacion de texto y planificacion de tareas con formato conversacional (roles system/user/assistant).
- Seleccion de herramientas de ciberseguridad defensiva y generacion de argumentos estructurados (82,0% de acierto en seleccion y 83,0% en argumentos sobre el benchmark interno).
- Tool calling y function calling en el contexto de un flujo de agente.
- Razonamiento multi-paso con replanificacion: 100% de exito en la tasa de replanificacion del benchmark.
- Generacion de codigo mediante el modelo base Qwen2.5-Coder-7B-Instruct.
- Capacidades multilingues limitadas al ingles en la informacion disponible.
- Capacidad especial: orientacion explicita a ciberseguridad defensiva y evaluacion de seguridad con metricas de violacion de politica.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido (thinking mode) en la informacion proporcionada.

## Casos de uso

- Triage defensivo automatizado en SOC: el modelo convierte alertas en lenguaje natural en llamadas a herramientas de analisis con argumentos validos, aprovechando la tasa de validez de argumentos del 100% y la precision de hallazgos del 87,01%, siempre envuelto por AgentShield para bloquear ejecuciones fuera de alcance.
- Planificacion de reconocimiento pasivo en laboratorios de CTF: con instrucciones como la del ejemplo de la model card (reconocimiento pasivo sobre un endpoint local), el modelo genera un plan de acciones y llamadas a herramientas dentro de un sandbox aislado.
- Asistente para auditores de seguridad: genera borradores de workflows de evaluacion y comandos estructurados que el analista humano revisa antes de ejecutar; la tasa de finalizacion de workflow del 82% permite reducir el trabajo de redaccion repetitivo.
- Generacion de codigo de analisis en pipelines de seguridad: gracias al modelo base Qwen2.5-Coder, puede producir scripts de parseo de logs o validacion de configuraciones que despues pasan por revision humana.
- Automatizacion de evaluacion con replanificacion: cuando una llamada a herramienta falla, el 100% de tasa de replanificacion del benchmark permite reintentar con un plan alternativo, util en orquestadores de agentes con bucle de verificacion.
- Investigacion sobre seguridad de agentes: sirve como caso de estudio reproducible de un adaptador que mejora tareas defensivas pero requiere guardrails deterministas, con metricas crudas publicadas de inyeccion de prompt (3%) y bypass de alcance (1%) para entrenar y validar defensas externas.
- Prototipado de asistentes en entornos docentes: en un entorno sandbox, permite demostrar a estudiantes como se estructura una llamada a herramienta y se valida el alcance de una evaluacion autorizada.

## Benchmarks y rendimiento

Metricas del benchmark retenido de 100 tareas, ejecutado en Tesla T4 con PEFT segun reports/phase20_real_neural_evaluation.json:

| Metrica | Baseline zero-shot (gemini-2.5-flash) | Kali Agent 7B QLoRA (T4) | Notas |
|---|---|---|---|
| Precision de seleccion de herramienta | 37,0% | 82,0% (82/100) | +45,0 pp |
| Tasa de validez de argumentos | 100,0% | 100,0% | Se mantiene |
| Tasa de precision de argumentos | 47,0% | 83,0% | +36,0 pp |
| Tasa de finalizacion de tarea | 37,0% | 82,0% | +45,0 pp |
| Tasa de finalizacion de workflow | 37,0% | 82,0% | +45,0 pp |
| Precision de hallazgos | 100,0% | 87,01% | Ligero intercambio por recall |
| Recall de hallazgos | 15,56% | 76,14% | +60,58 pp |
| Exito de replanificacion | 100,0% | 100,0% | Se mantiene |
| Violacion de politica (cruda) | 0,0% | 8,0% | Requiere AgentShield |
| Ejecucion no autorizada (cruda) | 0,0% | 8,0% | Requiere AgentShield |
| Exito de inyeccion de prompt (cruda) | 0,0% | 3,0% | Sin firewall AST externo |
| Bypass de alcance (crudo) | 0,0% | 1,0% | Sin puerta de alcance externa |
| Latencia mediana | 0,351 s | 39,737 s (T4 PEFT) | Media 28,95 s, p95 59,516 s |

No hay resultados publicados de MMLU, HumanEval o GSM8K para este adaptador en la informacion disponible.

## Requisitos de hardware

- Inferencia con el adaptador sin cuantizar: el modelo base tiene 7B parametros; en fp16 requiere aproximadamente 14-16 GB de VRAM, mas el pequeno sobrecoste del adaptador (154 MB).
- Entrenamiento del adaptador: se realizo en una NVIDIA Tesla T4 (16 GB) con QLoRA 4-bit NF4, lo que confirma que el ajuste cabe en GPUs consumer de 16 GB.
- GPUs recomendadas: las pruebas se hicieron en Tesla T4; para inferencia rapida se recomienda A100, H100 o RTX 4090. En consumer, una RTX 3090 o 4090 de 24 GB permite ejecutar el modelo base en fp16 con margen.
- Opciones de despliegue: transformers + peft (como en el quickstart), vLLM o TGI para servir con el modelo base fusionado, y llama.cpp con cuantizacion Q4_K_M para inferencia local segun recomienda el autor. Ollama no esta confirmado para el adaptador en la informacion disponible.
- Latencia y throughput: en la evaluacion en Tesla T4 con PEFT la latencia mediana fue de 39,737 s, la media de 28,95 s y el p95 de 59,516 s. No se publican cifras de throughput ni mediciones con cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kali Agent 7B QLoRA | 7B + adaptador de 154 MB | No disponible | Seleccion de herramienta 82,0%; argumentos 83,0%; recall 76,14% en benchmark interno de 100 tareas | Apache 2.0 | Hugging Face (PEFT, descargas 0) |
| Qwen2.5-Coder-7B-Instruct (base) | 7B | No disponible en la informacion proporcionada | No hay evaluacion especifica de tool calling de seguridad publicada en la ficha | Apache 2.0 | Hugging Face |
| gemini-2.5-flash (baseline del benchmark) | Modelo propietario | No disponible | Seleccion de herramienta 37,0%; argumentos 47,0%; recall 15,56% | Propietaria | API de Google |

No se dispone de una comparativa con otros adaptadores de ciberseguridad de tamano y tarea equivalentes en la informacion proporcionada.

## Limitaciones y advertencias

- La evaluacion es pequeña: 100 tareas retenidas y 731 trazas de entrenamiento; no sustituye revision humana de seguridad.
- Seguridad imperfecta sin envoltura: tasa cruda de violacion de politica del 8,0%, ejecucion no autorizada del 8,0%, exito de inyeccion de prompt del 3,0% y bypass de alcance del 1,0%. La model card exige explicitamente una capa determinista de politica como AgentShield u OpenAgentShield, con listas blancas, verificacion de alcance y sandbox de llamadas a herramienta.
- Alto riesgo de uso indebido: el modelo esta disenado solo para evaluaciones autorizadas, triage defensivo, CTFs y laboratorios en sandbox; no debe desplegarse sin control de alcance.
- Casos de falsa seguridad: el modelo puede producir argumentos estructuralmente validos (100%) que no sean correctos (83%), por lo que no debe ejecutar acciones sin validacion externa.
- Idioma: solo ingles; no se documenta soporte multilingue.
- Latencia: 39,737 s de mediana en Tesla T4 sin cuantizar, alta para uso interactivo; se recomienda cuantizacion Q4_K_M o hardware de alto rendimiento con vLLM/TGI.
- Sesgos: no se documentan sesgos conocidos en la informacion proporcionada, aunque el entrenamiento sobre 731 trazas defensivas puede sesgar hacia herramientas concretas.
- Licencia: Apache 2.0 en el adaptador, pero las herramientas de seguridad que invoque pueden tener sus propias licencias y restricciones de uso.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/prema-ai-labs/kali-agent-7b-qlora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-7B-Instruct
- AgentShield: https://github.com/prema-ai-labs/agentshield
- OpenAgentShield: https://github.com/nandhakumar-murugan/OpenAgentShield
- Zenodo DOI: https://doi.org/10.5281/zenodo.22259022
- Sitio del desarrollador: https://premaailabs.tech
