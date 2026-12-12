# olli3sftwrkzz/Qwen4-Decide-35B

## Resumen

Juxy-Decide-35B es un adaptador LoRA sobre el modelo base Qwen/Qwen4-35B-A3B, un transformer con arquitectura MoE (mixture of experts) de 35B parametros totales y 3B activos. Lo desarrolla el usuario olli3sftwrkzz y esta especializado en una tarea muy concreta: responder preguntas de decision tipadas devolviendo una distribucion de probabilidad calibrada sobre un conjunto cerrado de opciones, en lugar de generar texto libre.

El modelo resuelve el problema de la fragilidad del parseo de JSON en pipelines de decision automatizada. En lugar de generar una respuesta token a token (que puede fallar al parsear o no cubrir todas las preguntas), el adaptador combina una LoRA sobre las proyecciones q/k/v/o con veinte cabezas lineales de lectura que transforman un unico vector oculto en una distribucion sobre las opciones permitidas. Una sola pasada hacia delante, cero tokens generados.

Es relevante porque demuestra un patron de despliegue eficiente para tareas de clasificacion y decision estructurada: 0.8165 de accuracy sobre el split de test del benchmark LocalLLaMA/typed-decisions con 109 ms por caso a batch 16, frente a 1079 ms del checkpoint base en generacion zero-shot. La licencia es Apache 2.0 y los pesos se distribuyen en formato safetensors via PEFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Qwen4-35B-A3B) con adaptador LoRA r=64, alpha=128 sobre q/k/v/o y 20 cabezas lineales de lectura |
| Parametros totales | 35B en el modelo base (adaptador LoRA y cabezas adicionales de tamano reducido) |
| Parametros activos | 3B (modelo base MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors bf16; el base admite las cuantizaciones habituales de Qwen4) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors), mas bank.pt, groups.json, calibration.json y decision_bank.py |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 35B parametros totales con 3B activos por token. Sobre el se aplica un adaptador LoRA de rango 64 y alpha 128 en las proyecciones de query, key, value y output. La innovacion principal es el banco de veinte cabezas lineales (`weight[20,2048,8]`, `bias[20,8]`, `log_t[20]`): cada cabeza mapea un vector oculto de dimension 2048 a una distribucion sobre 8 opciones. El vector oculto se toma en el token marcador de respuesta de cada pregunta, renderizado con la plantilla de chat. Las cabezas estan indexadas por la clave `"workflow|question"` en `groups.json`.

El entrenamiento conjunto del adaptador y las cabezas uso la perdida `KL(gold ‖ softmax(head)) + 0.5 · CE(argmax)`, durante 429 pasos (3 epocas), batch 4 con acumulacion de gradiente 2, learning rate 1e-4 para el adaptador y 1e-3 para las cabezas, en bf16 y sin dropout en el adaptador. El dataset es LocalLLaMA/typed-decisions (1.140 casos de entrenamiento, 60 de desarrollo y 400 de test; 4 workflows x 5 preguntas = 2.000 decisiones). El checkpoint base de 113,6 GB se carga con la tabla n-gram de 20,5B parametros en RAM del host y el resto ocupa unos 71 GB de una tarjeta de 96 GB. Se ajusto una temperatura global de 1,40 sobre el split de desarrollo (60 casos, todos de `security_incidents`) y se aplica de forma uniforme.

## Capacidades

- Clasificacion y decision estructurada: devuelve una distribucion de probabilidad calibrada sobre opciones cerradas para cinco preguntas por caso en cuatro workflows (agent_trace_observability, customer_service, invoice_processing, security_incidents).
- Una sola pasada hacia delante sin generacion de tokens: elimina el riesgo de fallo de parseo y garantiza por construccion las cinco respuestas por caso.
- Calibracion de probabilidades: temperatura global ajustada (T=1,40) que reduce KL y Brier; opcion `calibrated=False` para la salida sin temperar.
- Capacidad multimodal teorica del base (cargador `AutoModelForImageTextToText` y torre de vision cargada), aunque no se entreno con datos visuales.
- No soporta tool calling, function calling ni razonamiento multi-paso mas alla de la tarea de decision para la que fue entrenado.
- Capacidades multilingues: no disponible.
- Sin modo thinking explicito ni etiquetas think en la model card.

## Casos de uso

- Triaje de incidencias de seguridad: dado el estado de una alerta, el modelo devuelve en una sola pasada la probabilidad de compromiso de credenciales, severidad, si es falso positivo y urgencia, lo que permite priorizar colas de analisis con umbrales calibrados.
- Enrutado de tickets de atencion al cliente: clasifica accion, categoria, riesgo de churn, necesidad de humano y urgencia con 0.856 de accuracy en test, adecuado para asignacion automatica de colas.
- Procesamiento de facturas: detecta discrepancias, duplicados, coincidencia con pedido y disposicion, con 0.846 de accuracy, integrable en pipelines de cuentas a pagar.
- Observabilidad de agentes: clasifica trazas de agentes (accion, necesidad de revision, resultado, riesgo, urgencia) con 0.772 de accuracy para deteccion automatica de ejecuciones anomalas.
- Sistemas de decision de baja latencia: 109 ms por caso a batch 16 permite procesar en tiempo casi real flujos de decision estructurada donde la generacion autoregresiva seria demasiado lenta.
- Investigacion en calibracion: sirve como referencia para estudiar cabezas de lectura frente a generacion, con metricas KL, Brier y ECE publicadas y comparables.
- Extension a nuevos workflows: reutilizable como plantilla para definir nuevas preguntas en el mismo esquema y entrenar cabezas adicionales con unos cientos de casos etiquetados.

## Benchmarks y rendimiento

Split oficial de test de LocalLLaMA/typed-decisions (400 casos, 2.000 decisiones):

| Sistema | Accuracy | KL(gold‖pred) | Brier | ECE | ms/caso |
|---|---|---|---|---|---|
| Checkpoint base, generacion zero-shot | 0.2967 | 0.4057 | 0.2055 | 0.0033 | 1079 |
| LoRA generacion | 0.7810 | 0.2313 | 0.0689 | 0.0854 | 890 |
| Sonda lineal con backbone congelado | 0.7080 | 0.2375 | 0.0988 | 0.0785 | 110 |
| Este adaptador, crudo | 0.8165 | 0.1013 | 0.0537 | 0.1076 | 109 |
| Este adaptador, con temperatura | 0.8165 | 0.0779 | 0.0404 | 0.1845 | 109 |

Barras publicadas en el mismo split: 0.791 mejor checkpoint zero-shot, 0.8305 mejor checkpoint ajustado en su propio train, 0.749 Liquid d3, 0.700 JEV-35B.

Accuracy por workflow en test: customer_service 0.856, invoice_processing 0.846, security_incidents 0.792, agent_trace_observability 0.772.

## Requisitos de hardware

- El checkpoint base completo ocupa 113,6 GB; con la tabla n-gram de 20,5B parametros en RAM del host, el resto ocupa unos 71 GB de VRAM en una tarjeta de 96 GB (RTX PRO 6000).
- GPU recomendadas: RTX PRO 6000 (96 GB) para el punto de operacion medido; alternativas con suficiente VRAM para el base en bf16 serian A100 80GB (justo, requiere gestion de la tabla n-gram) o H100 80GB/96GB.
- No cabe en GPU de consumo (RTX 4090 de 24 GB) sin cuantizacion agresiva del base, que no esta documentada para este adaptador.
- Despliegue: el adaptador es PEFT sobre transformers; no se documenta soporte especifico para vLLM, llama.cpp, Ollama o TGI, y la lectura de cabezas requiere `decision_bank.py` y el vector oculto en el token marcador.
- Latencia: 109 ms por caso a batch 16 y 267 ms para un caso individual en una RTX PRO 6000. La tabla n-gram se lee desde memoria del host por PCIe, adecuado para una GPU pero no para servir a escala.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Accuracy (typed-decisions) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Juxy-Decide-35B (este) | 35B MoE (3B activos) + LoRA | no disponible | 0.8165 | Apache 2.0 | Hugging Face (PEFT) |
| Qwen/Qwen4-35B-A3B zero-shot | 35B MoE (3B activos) | no disponible | 0.2967 | segun Qwen4 | Hugging Face |
| Liquid d3 | no disponible | no disponible | 0.749 | no disponible | no disponible |
| JEV-35B | 35B | no disponible | 0.700 | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado sobre el split de entrenamiento del benchmark: 0.8165 supera todas las entradas zero-shot publicadas pero queda por debajo del 0.8305 del mejor sistema ajustado sobre el mismo split.
- No es el Artificial Analysis Decision Index v2.1; esa evaluacion es privada y no reproducible localmente. Los numeros corresponden al split abierto de Typed Decisions.
- El split de desarrollo son solo 60 casos y todos de un unico workflow (`security_incidents`), por lo que la temperatura es un unico escalar ajustado ahi y aplicado uniformemente, no veinte ajustes por pregunta; la eleccion de epoca tambien se monitorizo en ese workflow.
- Solo texto en la practica: aunque el base es multimodal y la torre de vision se carga, no hay datos visuales en el benchmark ni se entreno nada visual.
- Las veinte cabezas estan ligadas a las claves de workflow y pregunta existentes; un workflow nuevo requiere definir preguntas en el mismo esquema y reentrenar con unos cientos de casos etiquetados.
- Latencia medida en una sola tarjeta con lectura de la tabla n-gram por PCIe; no apto para servir a escala sin rediseno.
- ECE sube a 0.1845 con temperatura; si prima el ECE sobre la calidad de la distribucion, usar `calibrated=False`.
- Se probaron nueve sistemas y cuatro perdieron (profundidades de sonda apiladas, lectura en capa 29, ensemble de dos semillas y cascada de generador); documentados en la implementacion de referencia, no incluidos.
- Riesgo de alucinacion: no aplica en el sentido habitual porque no genera texto, pero las probabilidades pueden estar mal calibradas fuera de la distribucion de entrenamiento.
- Sesgos conocidos: no disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/olli3sftwrkzz/Qwen4-Decide-35B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
