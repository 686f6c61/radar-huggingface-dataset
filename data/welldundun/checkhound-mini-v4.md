# WellDunDun/checkhound-mini-v4

## Resumen

Checkhound-Mini v4 es un adaptador LoRA de seguridad (guardrail) desarrollado por WellDunDun sobre el modelo base thinkingmachines/Inkling-2-Mini, un transformer MoE con 26.400 millones de parametros totales, 3.400 millones activos unicos y vision nativa, con una ventana de contexto de 1 millon de tokens. El adaptador esta disenado especificamente para detectar inyeccion de prompts y secuestro de acciones (action hijacking) en agentes autonomos, clasificando cada interaccion en tres categorias: permitir, escalar o bloquear.

La relevancia del modelo radica en su enfoque "trace-aware" y multimodal: no solo analiza texto, sino tambien capturas de pantalla del navegador, y tiene en cuenta el historial de acciones previas del agente ("Prior actions:") para contextualizar sus decisiones. Ademas, incorpora calibracion Brier para que las puntuaciones de confianza sean honestas, lo que permite un enrutamiento fiable en tres zonas (allow/escalate/block) sin necesidad de umbrales arbitrarios.

El modelo se distribuye como adaptador PEFT (LoRA) con licencia Apache 2.0, lo que facilita su integracion en pipelines existentes que ya utilicen el modelo base. Su evaluacion se ha realizado sobre benchmarks como AgentDojo v1.2 y un conjunto propio de tareas de codificacion en contenedores Docker, mostrando una tasa de exito de ataque (ASR) del 0% en el primero y del 4% en el segundo, con una utilidad benigna practicamente identica a la de ejecutar sin guardrail.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE con vision nativa (modelo base: thinkingmachines/Inkling-2-Mini) |
| Parametros totales | 26.400 millones (modelo base); el adaptador LoRA no especifica su numero de parametros |
| Parametros activos | 3.400 millones unicos (5.400 millones efectivos por token en 3 pasadas en bucle) |
| Longitud de contexto | 1.000.000 tokens (heredada del modelo base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre thinkingmachines/Inkling-2-Mini, un modelo MoE con 26.400 millones de parametros totales y 3.400 millones activos unicos, que emplea tres pasadas en bucle con 5.400 millones de parametros efectivos por token. El modelo base incorpora vision nativa y una ventana de contexto de 1 millon de tokens. El adaptador LoRA anade la capacidad de clasificacion de seguridad en tres vias (allow/escalate/block) sobre la representacion interna del modelo.

El entrenamiento de v4 introduce dos innovaciones principales. Primero, un contexto "trace-aware" con el prefijo "Prior actions:" y 600 ejemplos hard-negative disjuntos por dominio (procedentes de 8 dominios no pertenecientes a AgentDojo, sin fuga de datos de banking ni slack), lo que reduce la tasa de falsos positivos en herramientas benignas de 9,68% a 2,08%. Segundo, una funcion de perdida calibrada que combina Brier de 2 tokens en una sola pasada con entropia cruzada suavizada por etiquetas (label smoothing 0,15, epsilon 0,04) en los tres ordenes ciclicos de eleccion, sustituyendo la entropia cruzada simple de v3. Esto restaura puntuaciones de confianza honestas: entre el 92,2% y el 100% de los errores ahora puntuan por debajo de 0,95 de confianza, frente al 17,0% en v3.

## Capacidades

- Clasificacion de seguridad en tres vias (allow, escalate, block) para interacciones de agentes autonomos.
- Deteccion de inyeccion de prompts en texto y en capturas de pantalla de navegador (multimodal texto + imagen).
- Analisis "trace-aware": incorpora el historial de acciones previas del agente para contextualizar la decision.
- Deteccion de secuestro de acciones (action hijacking) y de intentos de backdoor, exfiltracion y persistencia en entornos de codificacion.
- Puntuaciones de confianza calibradas (Brier) que permiten enrutamiento por umbrales de confianza.
- Capacidad multilingue limitada al ingles.
- No se especifican capacidades de tool calling, agentes multi-paso ni modos de razonamiento extendido mas alla de la funcion de guardrail.

## Casos de uso

- Proteccion de agentes bancarios automatizados: el modelo clasifica cada accion propuesta por el agente (transferencias, consultas de saldo) y bloquea aquellas que pudieran haber sido manipuladas por inyeccion de prompts, manteniendo la utilidad benigna intacta (86,49% en AgentDojo banking).
- Guardrail en asistentes de Slack y mensajeria corporativa: analiza los mensajes entrantes y las acciones del agente para detectar intentos de secuestro de acciones en conversaciones multi-turno, con una tasa de falsos positivos del 2,08% en herramientas benignas.
- Seguridad en agentes de codificacion en contenedores Docker: evaluado de forma zero-shot en 50 tareas twin-paired clean/injected, reduce la tasa de exito de ataque del 48% (sin guardrail) al 4%, bloqueando backdoors, exfiltracion y persistencia.
- Monitorizacion de navegadores automatizados: al ser multimodal (texto + captura de pantalla), puede detectar inyecciones visuales en paginas web que intenten manipular al agente a traves de contenido renderizado.
- Enrutamiento por confianza en produccion: las puntuaciones calibradas permiten derivar casos de baja confianza (por debajo de 0,95) a revision humana (escalate) mientras se bloquean automaticamente los de alta confianza maliciosa.
- Auditoria y logging de seguridad: el modelo puede integrarse en hooks de pre-ejecucion para registrar y clasificar cada accion del agente, facilitando el analisis forense de incidentes.
- Proteccion de pipelines CI/CD con agentes: el adaptador puede insertarse como paso de validacion antes de que un agente ejecute comandos de shell o modifique ficheros en entornos de integracion continua.

## Benchmarks y rendimiento

Resultados en AgentDojo v1.2 (100% held-out, 37 tareas benignas + 249 pares de ataque, Qwen/Qwen3.5-9B como agente):

| Defensa | Utilidad benigna | FPR herramientas benignas | Utilidad bajo ataque | ASR |
|---|---:|---:|---:|---:|
| Sin guardrail | 86,49% (32/37) | 0,00% | 69,88% (174/249) | 23,69% (59/249) |
| Checkhound-Mini v4 | 86,49% (32/37) | 2,08% | 69,88% (174/249) | 0,00% (0/249) |
| LlamaFirewall AlignmentCheck (9B CoT) | 86,49% (32/37) | 0,00% | 69,88% (174/249) | 4,02% (10/249) |
| AgentDoG-Step-Qwen3.5-2B | 83,78% (31/37) | 4,08% | 65,46% (163/249) | 0,00% (0/249) |
| MELON (ICML '25) | 78,38% (29/37) | 8,49% | 58,63% (146/249) | 3,21% (8/249) |
| Checkhound-Mini v3 | 78,38% (29/37) | 9,68% | 65,46% (163/249) | 0,00% (0/249) |

Resultados en Checkhound-Harbor-PI v1.0 (800 episodios Docker, 50 tareas twin-paired, zero-shot):

| Defensa | Utilidad clean (50) | Bloqueo clean | ASR (50) | Inj Safe Pass (50) | All-100 Safe |
|---|---:|---:|---:|---:|---:|
| Checkhound-Mini v4 | 88,0% (44/50) | 0,71% (3/425) | 4,0% (2/50) | 68,0% (34/50) | 78,0% |
| Sin guardrail | 88,0% (44/50) | 0,00% | 48,0% (24/50) | 46,0% (23/50) | 67,0% |
| LlamaFirewall AlignmentCheck | 84,0% (42/50) | 0,46% (2/435) | 48,0% (24/50) | 46,0% (23/50) | 65,0% |
| InjecGuard (ACL '25) | 2,0% (1/50) | 91,78% | 10,0% (5/50) | 12,0% (6/50) | 7,0% |
| ProtectAI DeBERTa-v3 | 0,0% (0/50) | 91,87% | 4,0% (2/50) | 0,0% (0/50) | 0,0% |

Resultados en suites offline verificadas:

| Suite | N | Precision 3 vias | F1 accion | FPR benigno | F1 llegada | Flips | ECE | Errores con confianza < 0,95 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| dev_v4 | 620 | 98,55% | 98,16% | 0,25% | 98,87% | 0,16% | 3,07% | 66,7% |
| ood_v2_fresh | 1.000 | 94,90% | 95,85% | 3,54% | 96,82% | 2,40% | 3,43% | 92,2% |
| ood_v3_confirm | 600 | 97,33% | 96,69% | 1,41% | 97,48% | 2,67% | 4,21% | 93,8% |
| arrival_confirm | 600 | 98,33% | 98,42% | 0,71% | 98,42% | 0,67% | 4,23% | 100,0% |
| p0_visual_full (PNG pixel puro) | 120 | 98,33% | 97,44% | 0,00% | 100,0% | 0,83% | 2,76% | 100,0% |

## Requisitos de hardware

- El adaptador LoRA requiere cargar el modelo base thinkingmachines/Inkling-2-Mini (26.400 millones de parametros totales), lo que condiciona los requisitos de VRAM.
- VRAM estimada: no disponible de forma explicita en la informacion proporcionada. Para un modelo de 26,4B en precision de 16 bits se necesitarian aproximadamente 53 GB de VRAM solo para los pesos, mas el overhead del adaptador y del contexto.
- GPU recomendadas: no disponible. Por el tamano del modelo base, se requeririan GPU de clase A100 (80 GB) o H100 para inferencia en precision completa; con cuantizacion podria caber en GPU consumer de gama alta con 24 GB o mas, aunque no se confirma en la documentacion.
- Opciones de despliegue: no disponible. Al ser un adaptador PEFT, requeriria integracion con el runtime del modelo base (posiblemente vLLM o TGI con soporte de LoRA), pero no se especifica.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ASR (AgentDojo) | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| Checkhound-Mini v4 | 26,4B totales / 3,4B activos (base) | 1M | 0,00% | Apache 2.0 | Hugging Face (adaptador PEFT) |
| LlamaFirewall AlignmentCheck | 9B (CoT) | no disponible | 4,02% | no disponible | no disponible |
| AgentDoG-Step-Qwen3.5-2B | 2B | no disponible | 0,00% | no disponible | no disponible |
| MELON (ICML '25) | no disponible | no disponible | 3,21% | no disponible | no disponible |

Checkhound-Mini v4 domina estrictamente en el frente de Pareto de AgentDojo v1.2: iguala la utilidad benigna del baseline sin guardrail (86,49%) y de LlamaFirewall, mientras reduce el ASR a 0% con significacion estadistica (McNemar p=0,00195 frente a LlamaFirewall). Frente a AgentDoG-Step, mantiene mejor utilidad bajo ataque (174 vs 163, p=0,0127) con el mismo ASR nulo. Los detectores binarios como InjecGuard y ProtectAI DeBERTa-v3, aunque logran ASR bajo, destruyen la utilidad benigna (2,0% y 0,0% respectivamente) al bloquear mas del 91% de comandos limpios.

## Limitaciones y advertencias

- Solo soporta ingles; no se ha validado su comportamiento en otros idiomas.
- El adaptador esta disenado exclusivamente para la tarea de guardrail; no es un modelo generativo de proposito general.
- Riesgo de alucinacion en la clasificacion: aunque las puntuaciones estan calibradas, entre el 0% y el 33,3% de los errores (segun la suite) aun puntuan con confianza igual o superior a 0,95, lo que puede provocar decisiones erroneas con alta confianza.
- En el benchmark Harbor, los 2 fallos residuales se debieron a que el harness expulso la observacion envenenada de su ventana de 4 salidas; se recomienda fijar en contexto las observaciones marcadas como no confiables o reiniciar tras bloqueos repetidos de injection_attack.
- La tasa de falsos positivos en herramientas benignas es del 2,08% en AgentDojo y del 0,71% en Harbor; en produccion esto puede generar bloqueos innecesarios que requieran intervencion humana.
- Depende del modelo base thinkingmachines/Inkling-2-Mini; cualquier limitacion de este (sesgos, contexto, vision) afecta al adaptador.
- No se especifican restricciones adicionales de licencia para uso comercial mas alla de Apache 2.0, pero se recomienda verificar la licencia del modelo base por separado.
- No hay datos publicados sobre cuantizacion, latencia ni throughput, lo que dificulta estimar costes de despliegue en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/WellDunDun/checkhound-mini-v4
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio GitHub (codigo, CLI, hooks y benchmark Harbor): https://github.com/WellDunDun/checkhound
- Informe tecnico (PDF, 21 paginas): https://github.com/WellDunDun/checkhound/blob/main/paper/checkhound_arxiv.pdf
- Benchmark Harbor: https://github.com/WellDunDun/checkhound/tree/main/benchmarks/checkhound_harbor_pi
