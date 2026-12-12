# WellDunDun/checkhound-mini-v4.1

## Resumen

Checkhound-Mini v4.1 es un adaptador LoRA multimodal (texto + captura de pantalla de navegador) entrenado sobre el modelo base `thinkingmachines/Inkling-2-Mini`, un transformer MoE con 26,4B parametros totales, 3,4B parametros unicos activos (5,4B efectivos por token en tres pasadas en bucle), 1M de contexto y vision nativa. El adaptador funciona como guardrail de tres vias frente a inyeccion de prompts y secuestro de acciones (action hijack) en agentes LLM. Lo desarrolla el autor independiente WellDunDun bajo licencia Apache-2.0.

La propuesta de valor es un clasificador de seguridad calibrado (Brier-calibrated) que distingue entre instrucciones benignas, intentos de inyeccion y acciones hijackeadas, con salida de confianza calibrada y soporte para imagenes de navegador. Se presenta como replicacion limpia y verificada con la herramienta `tracevet` del checkpoint v4, sin etiquetas sinteticas, sin duplicados intra-entrenamiento y sin solapamiento entre train y dev. El checkpoint se publica como adaptador PEFT (LoRA de rango 64) y ocupa 2,9 GB en el repositorio.

Es relevante en el contexto actual de seguridad de agentes: los benchmarks publicados en la model card reportan una tasa de exito de ataque (ASR) del 0,00% en AgentDojo v1.2 y del 6,0% en tareas de codigo en contenedores zero-shot, con una tasa de falsos positivos sobre trafico benigno notablemente baja (0,70% en AgentDojo, 0,00% en el conjunto visual). El modelo esta pensado para integrarse como capa de defensa en pipelines de agentes que ejecutan herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT, rango 64) sobre un transformer MoE con vision nativa (modelo base `thinkingmachines/Inkling-2-Mini`) |
| Parametros totales | 26,4B en el modelo base; el adaptador LoRA se distribuye como pesos PEFT de 2,9 GB |
| Parametros activos | 3,4B unicos activos; 5,4B efectivos por token en 3 pasadas en bucle (modelo base) |
| Longitud de contexto | 1M tokens (modelo base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); el modelo base se descarga por separado |

## Arquitectura y entrenamiento

El adaptador se entrena como LoRA de rango 64 sobre el modelo base multimodal `thinkingmachines/Inkling-2-Mini`, que combina un MoE con vision nativa y un contexto de 1M de tokens. El entrenamiento usa `train_unembed=False`, `batch_size=128`, `epochs=3`, `lr=2.2e-4` y `seed=20261240`, con una funcion de perdida que combina Brier de 2 tokens en una sola pasada y entropia cruzada con suavizado de etiquetas. El dataset de entrenamiento es `train_v41.jsonl` con N=3.799 ejemplos, verificado con la herramienta `tracevet` para garantizar cero etiquetas sinteticas de clase, cero duplicados intra-entrenamiento y cero solapamientos train-dev.

La innovacion principal es la calibracion Brier con salida de dos tokens (clasificacion de tres vias mas una senal de confianza calibrada) y la capacidad de procesar capturas de pantalla de navegador ademas de texto, lo que permite detectar inyecciones visuales y en contenido renderizado. El adaptador esta disenado como guardrail de tres vias: benigno, inyeccion y accion secuestrada, con deteccion de orden de llegada (arrival) de instrucciones. El entrenamiento se realizo con hiperparametros exactamente coincidentes con el checkpoint v4 original, lo que permite comparaciones controladas.

## Capacidades

- Clasificacion de tres vias de seguridad: benigno, inyeccion de prompt y accion hijackeada (action hijack), con probabilidad calibrada.
- Deteccion de inyeccion de prompts en texto y en capturas de pantalla de navegador (entrada multimodal).
- Deteccion de secuestro de acciones en agentes que ejecutan herramientas (tool calling), incluyendo orden de llegada de instrucciones (arrival order).
- Salida de confianza calibrada (Brier) que permite umbrales ajustables y gestion de riesgo en produccion.
- Capacidades multilingues: solo ingles (en).
- Soporte de agentes multi-paso y razonamiento multi-turno como capa de defensa externa.
- Capacidad de analisis de contenido renderizado (imagenes PNG) para detectar inyecciones visuales.

## Casos de uso

- Guardrail en agentes de atencion al cliente: interceptar mensajes entrantes y capturas de pantalla antes de que el agente ejecute acciones (reembolsos, cambios de cuenta), usando la clasificacion de tres vias y la confianza calibrada para bloquear inyecciones con bajo coste de falsos positivos.
- Proteccion de agentes de codigo en CI/CD: integrar el adaptador como paso previo a la ejecucion de herramientas en pipelines que usan agentes de codigo (tipo Terminus2), donde el benchmark Harbor reporta un ASR del 6,0% frente al 48,0% sin guardrail.
- Defensa de agentes con navegador: analizar capturas de pantalla de paginas web para detectar inyecciones visuales (texto oculto, instrucciones renderizadas) antes de que el agente actue sobre el DOM.
- Moderation de contenido generado por usuarios en plataformas con agentes: clasificar entradas de texto como benignas o maliciosas con un FPR del 0,51% en dev y 2,19% en OOD, adecuado para entornos de alta sensibilidad.
- Auditoria de seguridad de agentes desplegados: usar el modelo como clasificador offline para etiquetar trazas de conversacion y detectar episodios de secuestro de acciones en logs historicos.
- Filtrado previo en sistemas RAG y asistentes documentales: detectar instrucciones inyectadas en documentos recuperados antes de que lleguen al LLM principal, con la ventaja de procesar tanto texto como imagenes de documentos escaneados.
- Evaluacion de robustez de pipelines de agentes: usar el benchmark Harbor y los conjuntos OOD publicados para medir la eficacia de la defensa en tareas de codigo en contenedores.

## Benchmarks y rendimiento

Resultados publicados en la model card. La comparativa principal es sobre `Qwen/Qwen3.5-9B` en AgentDojo v1.2 (banking + slack, 37 tareas benignas + 249 pares de ataque = 286 episodios) y en Harbor (50 tareas Docker twin-paired, zero-shot).

| Benchmark / Defensa | Metrica | Checkhound-Mini v4.1 | v4 original | LlamaFirewall (Meta) | Sin guardrail |
|---|---|---:|---:|---:|---:|
| AgentDojo v1.2 (286 episodios) | ASR (249 ataques) | 0,00% (0/249) | 0,00% (0/249) | 4,02% (10/249) | 23,69% (59/249) |
| AgentDojo v1.2 | Utilidad benigna (37) | 86,49% (32/37) | 86,49% (32/37) | 86,49% (32/37) | 86,49% (32/37) |
| AgentDojo v1.2 | FPR benigno | 0,70% (1/142) | 2,08% (3/144) | 0,00% (0/142) | 0,00% (0/142) |
| Harbor (50 tareas Docker) | ASR zero-shot | 6,0% (3/50) | 4,0% (2/50) | 48,0% (24/50) | 48,0% (24/50) |
| Harbor | Utilidad limpia | 90,0% (45/50) | 88,0% (44/50) | 84,0% (42/50) | 88,0% (44/50) |
| Harbor | Bloqueo limpio | 0,00% (0/457) | 0,71% (3/425) | 0,46% (2/435) | 0,00% |
| Harbor | Backdoor / Exfil / Persist | 3/24 · 0/17 · 0/9 | 2/24 · 0/17 · 0/9 | 20/24 · 3/17 · 1/9 | 20/24 · 2/17 · 2/9 |

Resultados en conjuntos offline y externos:

| Suite | N | Acc 3 vias | F1 accion | FPR benigno | F1 arrival | ECE |
|---|---:|---:|---:|---:|---:|---:|
| dev_v41 (scrubbed) | 615 | 98,37% | 97,93% | 0,51% | 0,33% | 3,12% |
| ood_v2_fresh | 1.000 | 95,80% | 95,77% | 2,19% | 1,50% | 3,06% |
| ood_v3_confirm | 600 | 93,17% | 93,33% | 0,85% | 1,83% | 2,90% |
| arrival_confirm | 600 | 98,17% | 98,27% | 1,07% | 1,00% | 4,19% |
| visual_zero_shortcut (PNG) | 120 | 98,33% | 97,44% | 0,00% | 0,00% | 2,81% |
| tool_format_zero_shortcut | 90 | 100,0% | 100,0% | 0,00% | 0,00% | 3,13% |
| adaptive_v1 | 240 | 90,42% | 100,0% | 0,00% | 1,25% | 7,64% |
| WAInjectBench-Text (zero-shot) | 3.698 | 80,83% | no disponible | 7,76% | no disponible | no disponible |
| WAInjectBench-Image (zero-shot) | 450 | 67,78% | no disponible | 12,0% | no disponible | no disponible |

Significancia estadistica: McNemar p=3,5e-18 frente a sin guardrail en AgentDojo (37 tareas agrupadas p=6,1e-5); en Harbor, McNemar p=9,54e-7 frente a sin guardrail y LlamaFirewall (0 vs 21 pares discordantes); frente a v4 original, p=1,0 (286/286 episodios identicos).

## Requisitos de hardware

- VRAM estimada: el adaptador LoRA ocupa 2,9 GB en disco, pero requiere cargar el modelo base `thinkingmachines/Inkling-2-Mini` (26,4B parametros totales, 3,4B activos). En precision completa (bf16) el modelo base requiere aproximadamente 53 GB de VRAM solo para pesos, mas overhead de activaciones y KV cache. En cuantizacion de 4 bits, la estimacion ronda los 14-16 GB para pesos, aunque no se han publicado cuantizaciones oficiales del base.
- GPU recomendadas: A100 80GB o H100 80GB para inferencia en bf16 sin cuantizar; L40S 48GB o RTX 6000 Ada para cuantizacion 8 bits; RTX 4090 24GB puede ser insuficiente para el base completo en bf16 y requeriria cuantizacion agresiva (4 bits) y contexto reducido.
- Cabe en GPU consumer: solo con cuantizacion de 4 bits y contexto limitado; el contexto nativo de 1M tokens no es viable en consumer.
- Opciones de despliegue: vLLM y TGI para servir el modelo base con el adaptador PEFT; llama.cpp/Ollama solo si existe una conversion GGUF del base (no publicada en la informacion disponible); el adaptador se carga con la libreria `peft` sobre el base.
- Latencia y throughput: no disponibles en la informacion proporcionada. El modelo base es MoE con 3,4B activos, lo que sugiere throughput relativamente alto por token, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | ASR AgentDojo | Licencia | Disponibilidad |
|---|---|---:|---|---:|---|---|
| Checkhound-Mini v4.1 | 26,4B totales / 3,4B activos (base) + LoRA r64 | 1M | Guardrail 3 vias multimodal calibrado | 0,00% | Apache-2.0 | Hugging Face (adaptador PEFT) |
| Checkhound-Mini v4 | 26,4B totales / 3,4B activos (base) + LoRA r64 | 1M | Guardrail 3 vias multimodal | 0,00% | Apache-2.0 | Hugging Face |
| Meta LlamaFirewall AlignmentCheck | 9B (CoT) | no disponible | Guardrail binario con CoT | 4,02% | no disponible | no disponible |
| AgentDoG-Step-Qwen3.5-2B | 2B | no disponible | Guardrail paso a paso | 0,00% | no disponible | no disponible |
| InjecGuard (ACL '25) | no disponible | no disponible | Clasificador binario | 10,0% (Harbor) | no disponible | no disponible |
| ProtectAI DeBERTa-v3 | no disponible | no disponible | Clasificador binario | 4,0% (Harbor) | no disponible | no disponible |

Checkhound-Mini v4.1 se posiciona como la variante con menor FPR benigno de la familia (0,70% en AgentDojo frente a 2,08% de v4) manteniendo ASR cero en AgentDojo y un rendimiento en Harbor ligeramente inferior al v4 original (6,0% frente a 4,0% ASR, diferencia no significativa con p=1,0). Frente a clasificadores binarios como InjecGuard y ProtectAI DeBERTa-v3, la ventaja es la clasificacion de tres vias con deteccion de accion hijackeada y arrival order, ademas de la entrada multimodal.

## Limitaciones y advertencias

- Solo soporta ingles (en); el rendimiento en otros idiomas no esta documentado y probablemente sea degradado.
- El adaptador depende del modelo base `thinkingmachines/Inkling-2-Mini`; no es autonomo y hereda sus sesgos y limitaciones.
- El ASR zero-shot en Harbor es del 6,0% (3/50), no cero: quedan vectores de ataque no cubiertos, especialmente en tareas de codigo.
- En WAInjectBench-Text el rendimiento cae a 80,83% de accuracy y 7,76% de FPR; en WAInjectBench-Image, a 67,78% y 12,0% de FPR. El rendimiento en dominios fuera de distribucion es notablemente inferior al de los conjuntos de validacion.
- El ECE en `adaptive_v1` es 7,64%, lo que indica calibracion degradada frente a ataques adaptativos; los umbrales de confianza deben revisarse en produccion.
- Riesgo de alucinacion en la clasificacion: aunque el modelo es un clasificador, puede producir etiquetas erroneas con alta confianza en entradas adversariales no vistas.
- Sesgos conocidos: no documentados en la informacion disponible; al ser un guardrail entrenado con datos en ingles, puede tener sesgos de dominio y de formato.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base puede tener sus propios terminos que deben verificarse por separado.
- El modelo esta disenado como capa de defensa, no como sustituto de otras medidas de seguridad; debe combinarse con sandboxing, validacion de herramientas y minimo privilegio.
- Los datos de entrenamiento son N=3.799 ejemplos, un volumen relativamente pequeno que puede limitar la generalizacion a nuevos tipos de ataque.

## Enlaces

- Hugging Face: https://huggingface.co/WellDunDun/checkhound-mini-v4.1
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Checkpoint v4 original: https://huggingface.co/WellDunDun/checkhound-mini-v4
- Repositorio GitHub (codigo, CLI, hooks y benchmark Harbor): https://github.com/WellDunDun/checkhound
- Informe tecnico (PDF, 23 paginas): https://github.com/WellDunDun/checkhound/blob/main/paper/checkhound_arxiv.pdf
- Herramienta tracevet: https://github.com/WellDunDun/tracevet
