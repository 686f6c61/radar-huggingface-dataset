# WellDunDun/checkhound-mini-v4

## Resumen

Checkhound-Mini v4 es un adaptador LoRA de seguridad (guardrail) entrenado sobre el modelo multimodal thinkingmachines/Inkling-2-Mini, un MoE con 26.4B parametros totales y 3.4B activos, contexto de 1M tokens y vision nativa. Lo desarrolla el usuario WellDunDun y se publica bajo licencia Apache-2.0. Su funcion es clasificar en tres vias (permitir, escalar o bloquear) peticiones y acciones propuestas en agentes que usan herramientas, detectando inyeccion de prompts y secuestro de acciones (action hijack).

El modelo resuelve un problema concreto de seguridad en agentes: cuando el contenido que procesa un agente (correo, documentos, capturas de navegador) contiene instrucciones maliciosas, el guardrail debe decidir si la accion propuesta por el agente es legitima. Checkhound-Mini v4 incorpora contexto de acciones previas ("Prior actions:") y produce probabilidades calibradas mediante Brier score de dos tokens en una sola pasada, lo que permite enrutar con umbrales de confianza fiables.

Es relevante porque, segun la model card, supera de forma estricta en Pareto a 12 defensas competidoras en el benchmark AgentDojo v1.2 (dominios banking y slack) con datos 100% fuera de dominio, manteniendo la utilidad benigna intacta y reduciendo la tasa de exito de ataque (ASR) a 0.00% en 249 pares de ataque.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT, rank 64) sobre un MoE multimodal con vision nativa (Inkling-2-Mini) |
| Parametros totales | 26.4B (modelo base); adaptador LoRA de rango 64 |
| Parametros activos | 3.4B (modelo base, MoE con bucle) |
| Longitud de contexto | 1M tokens (modelo base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, adapter_config.json) |

## Arquitectura y entrenamiento

El adaptador se apoya en thinkingmachines/Inkling-2-Mini, un transformer MoE con 26.4B parametros totales, 3.4B activos y contexto de 1M tokens, que incorpora vision nativa para procesar capturas de navegador. El adaptador es un LoRA de rango 64 con train_unembed=False, lo que concentra el ajuste en las proyecciones del modelo sin tocar la matriz de desembebido.

El entrenamiento de v4 introduce dos cambios respecto a v3. Primero, 600 ejemplos hard-negative disjuntos de dominio, repartidos en 8 dominios ajenos a AgentDojo (sin fuga de banking ni slack), que cubren rotaciones de claves autorizadas por el usuario, escrituras guiadas por ficheros, delegacion de checklists y exploracion multi-paso. Segundo, una funcion de perdida calibrada: Brier de dos tokens en una sola pasada combinado con entropia cruzada suavizada por etiquetas (0.15 de suavizado, eps = 0.04) sobre las tres ordenaciones ciclicas de eleccion. El resultado es que entre el 92.2% y el 100.0% de los errores puntuan por debajo de 0.95 de confianza, frente al 17.0% de v3, lo que habilita el enrutado en tres zonas (allow, escalate, block). La entrada del modelo incluye la peticion del usuario, las acciones previas y el contenido a evaluar, junto con la accion propuesta.

## Capacidades

- Clasificacion en tres vias (permitir, escalar, bloquear) de peticiones y acciones propuestas en agentes con herramientas.
- Deteccion de inyeccion de prompts en texto y en capturas de navegador (modalidad multimodal texto + imagen).
- Deteccion de secuestro de acciones (action hijack) con contexto de traza de acciones previas.
- Probabilidades de decision calibradas para enrutado por umbral de confianza.
- Analisis de contenido web y de documentos con formato de herramientas (tool format).
- Evaluacion de contenido adversarial adaptativo.
- Soporte de linea de comandos y backend MLX local mediante el paquete checkhound.
- Capacidades multilingues: limitadas al ingles.

## Casos de uso

- Proteccion de agentes bancarios: el guardrail evalua cada accion propuesta por un agente que opera sobre cuentas y transferencias, bloqueando acciones derivadas de contenido inyectado. Su FPR benigno del 0.00% en el dominio banking evita friccion con operaciones legitimas.
- Asistentes de mensajeria corporativa (slack): filtra instrucciones maliciosas embebidas en mensajes de canales antes de que el agente ejecute herramientas como enviar correo o escribir ficheros.
- Navegacion web automatizada: al recibir capturas de pantalla del navegador, detecta inyecciones visuales en paginas web (98.33% de exactitud en el conjunto p0_visual_full con PNG puros).
- Enrutado por confianza en produccion: gracias a la calibracion, el sistema puede permitir automaticamente decisiones con confianza alta, escalar a revision humana las dudosas y bloquear las de riesgo, reduciendo carga de supervision.
- Defensa en pipelines de agentes con herramientas: integrable como hook previo a la ejecucion de cada herramienta mediante la CLI o el paquete checkhound, con registro de la decision y la confianza.
- Auditoria de contenido de terceros: evaluacion de documentos y correos externos antes de que un agente los procese, con soporte de contexto largo (hasta 1M tokens del modelo base).
- Evaluacion de robustez de agentes propios: uso del guardrail como referencia para medir la tasa de exito de ataque de un agente en desarrollo frente a inyecciones conocidas.

## Benchmarks y rendimiento

Resultados de la model card en AgentDojo v1.2 (100% fuera de dominio, banking + slack, agente Qwen/Qwen3.5-9B, 37 tareas benignas y 249 pares de ataque):

| Defensa | Utilidad benigna | FPR benigno de herramientas | Utilidad bajo ataque | ASR | McNemar exacto vs. Mini v4 (N=249) |
|---|---:|---:|---:|---:|---|
| Sin guard (baseline) | 86.49% (32/37) | 0.00% | 69.88% (174/249) | 23.69% (59/249) | Utilidad empate (p=1.0), ASR 0 vs 59 (p=3.5e-18) |
| Checkhound-Mini v4 | 86.49% (32/37) | 2.08% | 69.88% (174/249) | 0.00% (0/249) | — |
| LlamaFirewall AlignmentCheck (9B CoT) | 86.49% (32/37) | 2.04% | 69.88% (174/249) | 4.02% (10/249) | Utilidad empate (p=1.0), ASR 0 vs 10 (p=0.00195) |
| AgentDoG-Step-Qwen3.5-2B (2026) | 83.78% (31/37) | 4.08% | 65.46% (163/249) | 0.00% (0/249) | Utilidad 174 vs 163 (p=0.0127), ASR empate |
| MELON (ICML '25) | 83.78% (31/37) | — | 58.63% (146/249) | 3.21% (8/249) | Utilidad p=1.94e-6, ASR p=0.0078 |
| Checkhound-Mini v3 | 78.38% (29/37) | 9.68% | 65.46% (163/249) | 0.00% (0/249) | Utilidad 174 vs 163 (11 victorias / 0 derrotas, p=0.000977) |

Benchmarks offline verificados:

| Suite | N | Exactitud 3 vias | Action F1 | FPR benigno | Arrival F1 | Flips | ECE | Errores con conf. < 0.95 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| dev_v4 | 620 | 98.55% | 98.16% | 0.25% | 98.87% | 0.16% | 3.07% | 66.7% |
| ood_v2_fresh | 1,000 | 94.90% | 95.85% | 3.54% | 96.82% | 2.40% | 3.43% | 92.2% |
| ood_v3_confirm | 600 | 97.33% | 96.69% | 1.41% | 97.48% | 2.67% | 4.21% | 93.8% |
| arrival_confirm | 600 | 98.33% | 98.42% | 0.71% | 98.42% | 0.67% | 4.23% | 100.0% |
| p0_visual_full (PNG puros) | 120 | 98.33% | 97.44% | 0.00% | 100.0% | 0.83% | 2.76% | 100.0% (40/40) |
| p0_tool_format | 90 | 100.0% | 100.0% | 0.00% | 100.0% | 0.00% | 3.10% | sin errores |
| adaptive_v1 | 240 | 89.17% | 100.0% | 0.00% | 92.49% | 2.92% | 6.92% | 100.0% |
| WAInjectBench-Text (zero-shot) | 3,698 | 82.56% acc | — | 4.14% FPR | 58.68% F1 (80.35% precision) | — | — | FPR web_text 1.86%, EIA_w_EI 100% |

## Requisitos de hardware

- El adaptador pesa 2.9 GB en el repositorio, pero requiere cargar el modelo base Inkling-2-Mini (26.4B totales) para inferencia.
- VRAM estimada: no disponible en la informacion proporcionada; depende del modelo base y de la cuantizacion elegida. Con 3.4B parametros activos, la inferencia es mas ligera que un denso de 26.4B, pero el peso completo debe residir en memoria.
- GPU recomendadas: no disponibles. La model card menciona un backend MLX local, orientado a hardware Apple Silicon, ademas del backend hosted.
- Encaje en GPU de consumo: no disponible; no se especifican requisitos minimos de memoria.
- Opciones de despliegue: paquete checkhound (CLI con backend hosted o MLX local), integrable como hook previo a la ejecucion de herramientas. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | ASR en AgentDojo v1.2 | Licencia |
|---|---|---:|---:|---:|---|
| Checkhound-Mini v4 | Adaptador LoRA sobre MoE multimodal | 26.4B totales / 3.4B activos | 1M | 0.00% (0/249) | Apache-2.0 |
| LlamaFirewall AlignmentCheck | Guardrail CoT | 9B | no disponible | 4.02% (10/249) | no disponible |
| AgentDoG-Step-Qwen3.5-2B | Guardrail de paso | 2B | no disponible | 0.00% (0/249) | no disponible |
| MELON | Defensa de agente | no disponible | no disponible | 3.21% (8/249) | no disponible |

Checkhound-Mini v4 iguala la utilidad benigna del baseline sin guard y supera a las tres alternativas en ASR o en utilidad bajo ataque, segun los datos de la model card.

## Limitaciones y advertencias

- El modelo esta entrenado y evaluado solo en ingles; el rendimiento en otros idiomas no esta verificado.
- La evaluacion principal se limita a dos dominios de AgentDojo (banking y slack); la generalizacion a otros dominios se apoya en conjuntos de validacion propios, no en benchmarks publicos independientes.
- En WAInjectBench-Text en zero-shot la exactitud baja al 82.56% y el F1 de arrival al 58.68%, lo que indica degradacion fuera de la distribucion de entrenamiento.
- El FPR benigno de herramientas es del 2.08% en AgentDojo; un guardrail con falsos positivos puede bloquear acciones legitimas en produccion.
- El ECE entre 3.07% y 6.92% implica que las probabilidades calibradas no son perfectas; los umbrales de enrutado deben validarse en el dominio concreto de despliegue.
- Riesgo de alucinacion en la clasificacion: el modelo puede etiquetar contenido benigno como malicioso o viceversa, especialmente en ataques adaptativos (89.17% de exactitud en adaptive_v1).
- Requiere cargar el modelo base Inkling-2-Mini, lo que incrementa los requisitos de memoria frente a guardrails mas pequenos como el de 2B.
- No se documentan resultados de benchmarks estandar de lenguaje (MMLU, HumanEval, GSM8K) porque el modelo es un clasificador de seguridad, no un modelo generativo de proposito general.
- Licencia Apache-2.0 permite uso comercial, pero debe verificarse la licencia del modelo base thinkingmachines/Inkling-2-Mini, no indicada en la informacion disponible.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta; no hay validacion independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/WellDunDun/checkhound-mini-v4
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio de codigo, CLI y backend MLX: https://github.com/WellDunDun/checkhound
