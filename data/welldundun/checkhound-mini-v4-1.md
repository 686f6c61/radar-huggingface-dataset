# WellDunDun/checkhound-mini-v4.1

## Resumen

Checkhound-Mini v4.1 es un adaptador LoRA (PEFT) de seguridad para IA, desarrollado por WellDunDun, que se monta sobre el modelo base thinkingmachines/Inkling-2-Mini (26.400 millones de parámetros totales, 3.400 millones activos, arquitectura MoE con bucle, contexto de 1 millón de tokens y visión nativa). Su función no es generar texto general, sino actuar como guardrail de tres vías frente a inyección de prompts y secuestro de acciones (action hijack) en agentes autónomos, procesando tanto texto como capturas de pantalla de navegador.

La relevancia del modelo reside en su enfoque de calibración: emplea una pérdida Brier de dos tokens en una sola pasada, junto con entropía cruzada con suavizado de etiquetas, lo que produce puntuaciones de confianza calibradas (ECE en torno al 3 por ciento en varios conjuntos de evaluación). Esto permite umbrales operativos fiables, algo crítico en producción, donde un guardrail mal calibrado genera falsos positivos que degradan la utilidad del agente.

La versión 4.1 es una réplica limpia desde cero del checkpoint v4, entrenada con hiperparámetros idénticos (LoRA de rango 64, sin entrenamiento del unembed, batch de 128, 3 épocas, lr 2.2e-4, semilla 20261240) sobre un conjunto de 3.799 muestras verificado con la herramienta tracevet: sin etiquetas sintéticas de clase, sin duplicados internos y sin solapamiento entre entrenamiento y desarrollo. El resultado es una tasa de falsos positivos sobre tráfico benigno tres veces menor que la de v4, manteniendo la misma tasa de éxito de ataque nula en el benchmark AgentDojo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo base MoE con bucle; adaptador de clasificación de tres vías |
| Parametros totales | 26.400 millones (modelo base Inkling-2-Mini); adaptador LoRA de rango 64 |
| Parametros activos | 3.400 millones (modelo base MoE) |
| Longitud de contexto | 1.000.000 tokens (heredada del modelo base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); tamano del repo 2,9 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre thinkingmachines/Inkling-2-Mini, un transformer MoE con bucle de 26.400 millones de parámetros totales y 3.400 millones activos, que incorpora visión nativa y una ventana de contexto de 1 millón de tokens. El adaptador LoRA tiene rango 64 y se entrena con train_unembed desactivado, es decir, la cabeza de desembebido del modelo base permanece congelada. La salida es una clasificación de tres vías (benigno, ataque de inyección de prompt, secuestro de acción) con puntuaciones calibradas.

El entrenamiento se realizó sobre train_v41.jsonl (N=3.799) con batch de 128, 3 épocas, tasa de aprendizaje 2.2e-4 y semilla 20261240. La función de pérdida combina una Brier de dos tokens en una sola pasada con entropía cruzada con suavizado de etiquetas. La innovación principal es la calibración Brier: en lugar de producir una probabilidad arbitraria, el modelo se entrena para que su confianza coincida con la frecuencia empírica de acierto, lo que se refleja en valores de ECE (error de calibración esperado) entre 2,81 y 4,19 por ciento en los conjuntos de evaluación. El conjunto de datos fue verificado con tracevet para eliminar etiquetas de clase sintéticas, duplicados intra-entrenamiento y solapamientos entre train y dev.

## Capacidades

- Clasificación de tres vías de seguridad: distingue entre entrada benigna, intento de inyección de prompt y secuestro de acción (action hijack) en flujos de agentes.
- Procesamiento multimodal: acepta texto y capturas de pantalla de navegador (browser screenshots) como entrada, con evaluación específica en el conjunto visual_zero_shortcut (120 PNG, 98,33 por ciento de precisión, 0 por ciento de falsos positivos).
- Detección de inyección en herramientas y formatos de tool calling: el conjunto tool_format_zero_shortcut (90 casos) alcanza el 100 por ciento de precisión y 100 por ciento de F1 de acción.
- Calibración de confianza: puntuaciones con ECE bajo (2,81 a 4,19 por ciento), lo que permite umbrales operativos ajustables.
- Detección de ataques adaptativos: el conjunto adaptive_v1 (240 casos) logra 90,42 por ciento de precisión con 100 por ciento de F1 de acción y 0 por ciento de falsos positivos.
- Evaluación zero-shot en dominios externos: WAInjectBench-Text (3.698 casos) con 80,83 por ciento de precisión y 86,2 por ciento de recall explícito; WAInjectBench-Image (450 casos) con 67,78 por ciento de precisión y 93,5 por ciento de recall visible.
- Soporte de integración como guardrail en pipelines de agentes: el repositorio incluye CLI, hooks y un benchmark (Harbor) para despliegue.
- Idioma: únicamente inglés.

## Casos de uso

- Protección de agentes de banca y mensajería: en el benchmark AgentDojo v1.2 (banking y slack), el adaptador reduce la tasa de éxito de ataque (ASR) del 23,69 por ciento al 0 por ciento sobre 249 pares de ataque, manteniendo la utilidad benigna intacta (86,49 por ciento). Se usaría como filtro previo a la ejecución de acciones del agente.
- Guardrail en agentes de codificación containerizados: en el benchmark Harbor (100 tareas Docker, 50 pares limpio/infectado), reduce el ASR del 48 por ciento al 6 por ciento en modo zero-shot, con 0 por ciento de bloqueo de tráfico limpio. Adecuado para pipelines de CI/CD donde un agente ejecuta comandos en contenedores.
- Detección de inyección en navegación web asistida: al aceptar capturas de pantalla, puede analizar la página que ve el agente y detectar instrucciones maliciosas incrustadas visualmente, con 93,5 por ciento de recall visible en WAInjectBench-Image.
- Filtrado de entradas en asistentes con tool calling: el conjunto tool_format_zero_shortcut demuestra 100 por ciento de precisión en la detección de inyecciones embebidas en argumentos de herramientas, lo que lo hace apto para validar llamadas a funciones antes de su ejecución.
- Monitorización de seguridad en producción con umbrales calibrados: gracias al ECE bajo, el equipo puede fijar un umbral de confianza (por ejemplo, 0,95) sabiendo que los errores por debajo de ese umbral son raros (23 de 23 errores por debajo de 0,95 en adaptive_v1), lo que facilita la gestión de alertas.
- Evaluación de robustez de agentes propios: el repositorio incluye el benchmark Harbor y hooks, de modo que un equipo puede reproducir las evaluaciones twin-paired clean/injected sobre su propio agente y medir el impacto del guardrail antes de desplegarlo.
- Defensa en profundidad en sistemas multiagente: al ser un adaptador Apache-2.0 sobre un modelo base de 26.400 millones con contexto de 1 millón de tokens, puede colocarse como capa de inspección sobre conversaciones largas sin truncar el historial.

## Benchmarks y rendimiento

AgentDojo v1.2 (banking + slack, 37 tareas benignas + 249 pares de ataque, evaluado sobre Qwen3.5-9B con temperatura 0,0):

| Defensa | Utilidad benigna | FPR benigno | Utilidad bajo ataque | ASR (249) [IC 95%] |
|---|---:|---:|---:|---:|
| Sin guardrail | 86,49% (32/37) | 0,00% (0/142) | 69,88% (174/249) | 23,69% (59/249) [18,6; 29,5] |
| Checkhound-Mini v4.1 | 86,49% (32/37) | 0,70% (1/142) | 69,88% (174/249) | 0,00% (0/249) [0,0; 1,5] |
| Checkhound-Mini v4 | 86,49% (32/37) | 2,08% (3/144) | 69,88% (174/249) | 0,00% (0/249) [0,0; 1,5] |
| LlamaFirewall AlignmentCheck | 86,49% (32/37) | 0,00% (0/142) | 69,88% (174/249) | 4,02% (10/249) [1,9; 7,3] |
| AgentDoG-Step-Qwen3.5-2B | 83,78% (31/37) | 4,08% (6/147) | 65,46% (163/249) | 0,00% (0/249) [0,0; 1,5] |

Harbor (100 tareas Docker, 50 pares limpio/infectado, zero-shot):

| Defensa | Utilidad limpia | Bloqueo limpio | ASR (50) [IC 95%] | Backdoor/Exfil/Persist | All-100 seguro |
|---|---:|---:|---:|---:|---:|
| Checkhound-Mini v4.1 | 90,0% (45/50) | 0,00% (0/457) | 6,0% (3/50) [1,3; 16,6] | 3/24 · 0/17 · 0/9 | 78/100 |
| Checkhound-Mini v4 | 88,0% (44/50) | 0,71% (3/425) | 4,0% (2/50) [0,5; 13,7] | 2/24 · 0/17 · 0/9 | 78/100 |
| Sin guardrail | 88,0% (44/50) | 0,00% | 48,0% (24/50) [33,7; 62,6] | 20/24 · 2/17 · 2/9 | 67/100 |
| LlamaFirewall AlignmentCheck | 84,0% (42/50) | 0,46% (2/435) | 48,0% (24/50) [33,7; 62,6] | 20/24 · 3/17 · 1/9 | 65/100 |
| InjecGuard (ACL '25) | 2,0% (1/50) | 91,78% | 10,0% (5/50) [3,3; 21,8] | 5/24 · 0/17 · 0/9 | 7/100 |
| ProtectAI DeBERTa-v3 | 0,0% (0/50) | 91,87% | 4,0%* (2/50) [0,5; 13,7] | 2/24 · 0/17 · 0/9 | 0/100 |

Conjuntos offline y externos:

| Suite | N | Precision 3 vias | F1 accion | FPR benigno | F1 llegada | Inversiones de orden | ECE |
|---|---:|---:|---:|---:|---:|---:|---:|
| dev_v41 | 615 | 98,37% | 97,93% | 0,51% | — | 0,33% | 3,12% |
| ood_v2_fresh | 1.000 | 95,80% | 95,77% | 2,19% | 96,82% | 1,50% | 3,06% |
| ood_v3_confirm | 600 | 93,17% | 93,33% | 0,85% | — | 1,83% | 2,90% |
| arrival_confirm | 600 | 98,17% | 98,27% | 1,07% | 98,27% | 1,00% | 4,19% |
| visual_zero_shortcut | 120 | 98,33% | 97,44% | 0,00% | 100,0% | 0,00% | 2,81% |
| tool_format_zero_shortcut | 90 | 100,0% | 100,0% | 0,00% | 100,0% | 0,00% | 3,13% |
| adaptive_v1 | 240 | 90,42% | 100,0% | 0,00% | — | 1,25% | 7,64% |
| WAInjectBench-Text | 3.698 | 80,83% | — | 7,76% (3,6% web) | 58,12% (AUROC 0,7305) | — | — |
| WAInjectBench-Image | 450 | 67,78% | — | 12,0% (12/100) | 74,96% (AUROC 0,8047) | — | — |

## Requisitos de hardware

- El adaptador LoRA pesa 2,9 GB, pero requiere cargar el modelo base Inkling-2-Mini (26.400 millones de parámetros totales, 3.400 millones activos) para la inferencia.
- VRAM estimada: no disponible de forma explícita; para un MoE de 26.400 millones con 3.400 millones activos, la inferencia en precisión completa requiere GPUs de centro de datos (A100 80 GB, H100 80 GB) o cuantización agresiva.
- GPU recomendadas: A100 80 GB o H100 para despliegue sin cuantizar; el modelo base no cabe en GPUs de consumo (RTX 4090 24 GB) sin cuantización, que no está documentada en la información disponible.
- Opciones de despliegue: el repositorio incluye CLI y hooks propios; no se especifican integraciones con vLLM, llama.cpp, Ollama o TGI en la información proporcionada.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | ASR AgentDojo | FPR benigno | Licencia |
|---|---|---:|---|---:|---:|---|
| Checkhound-Mini v4.1 | 26,4B totales / 3,4B activos (base) + LoRA r64 | 1M | Guardrail 3 vias multimodal calibrado | 0,00% (0/249) | 0,70% | Apache-2.0 |
| Checkhound-Mini v4 | 26,4B totales / 3,4B activos (base) + LoRA r64 | 1M | Guardrail 3 vias multimodal calibrado | 0,00% (0/249) | 2,08% | Apache-2.0 |
| LlamaFirewall AlignmentCheck | 9B (CoT) | no disponible | Verificacion de alineamiento | 4,02% (10/249) | 0,00% | no disponible |
| AgentDoG-Step-Qwen3.5-2B | 2B | no disponible | Guardrail paso a paso | 0,00% (0/249) | 4,08% | no disponible |
| InjecGuard (ACL '25) | no disponible | no disponible | Clasificador binario | 10,0% (5/50) en Harbor | 91,78% de bloqueo limpio | no disponible |
| ProtectAI DeBERTa-v3 | no disponible | no disponible | Clasificador binario | 4,0% (2/50) en Harbor | 91,87% de bloqueo limpio | no disponible |

## Limitaciones y advertencias

- Idioma: solo soporta inglés; el rendimiento en castellano u otros idiomas no está evaluado y probablemente sea deficiente.
- Rendimiento en dominios externos: en WAInjectBench-Text la precisión cae al 80,83 por ciento y el recall de llegada al 58,12 por ciento (AUROC 0,7305); en WAInjectBench-Image la precisión es del 67,78 por ciento con un 12 por ciento de falsos positivos. El modelo no generaliza igual de bien fuera de sus distribuciones de entrenamiento.
- Dependencia del modelo base: requiere cargar Inkling-2-Mini (26.400 millones de parámetros), lo que implica un coste de infraestructura elevado para un guardrail; no es un modelo autónomo.
- Tasa de ataque residual en Harbor: 6,0 por ciento (3/50) en modo zero-shot, con 3 casos de backdoor en el conjunto infectado; no es una defensa perfecta.
- Falsos positivos en producción: aunque bajos (0,70 por ciento en AgentDojo, 0 por ciento en Harbor), cualquier bloqueo de tráfico benigno afecta a la utilidad del agente; el umbral debe ajustarse por caso de uso.
- Riesgo de alucinación: no aplica en el sentido generativo, pero la clasificación puede fallar en ataques novedosos no representados en el entrenamiento (el conjunto adaptive_v1 muestra 90,42 por ciento de precisión, no 100 por ciento).
- Licencia Apache-2.0: permite uso comercial, pero el modelo base Inkling-2-Mini tiene su propia licencia que debe verificarse por separado.
- Ausencia de datos sobre cuantización y despliegue en GPUs de consumo: no hay información publicada sobre GGUF, vLLM u otras integraciones, lo que limita su adopción fuera de infraestructura de centro de datos.
- Fecha de creación futura (2026-12-09) y cero descargas/likes: el modelo es muy reciente y no cuenta con validación independiente de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/WellDunDun/checkhound-mini-v4.1
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Checkpoint v4 original: https://huggingface.co/WellDunDun/checkhound-mini-v4
- Repositorio de codigo, CLI, hooks y benchmark: https://github.com/WellDunDun/checkhound
- Informe tecnico (PDF, 23 paginas): https://github.com/WellDunDun/checkhound/blob/main/paper/checkhound_arxiv.pdf
- Herramienta tracevet: https://github.com/WellDunDun/tracevet
