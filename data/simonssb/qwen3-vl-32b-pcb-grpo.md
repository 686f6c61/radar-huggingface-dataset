# Simonssb/qwen3-vl-32b-pcb-grpo

## Resumen

`Simonssb/qwen3-vl-32b-pcb-grpo` es un adaptador LoRA multimodal de 32B construido sobre `Qwen/Qwen3-VL-32B-Instruct`, especializado en el diseno de placas de circuito impreso (PCB) en KiCad. Lo desarrolla el usuario Simonssb y resuelve un problema muy concreto: dado un render de la geometria de una PCB junto con un resumen compacto de netlist y footprints, el modelo genera planes de layout estructurados en JSON (floorplans macro-bay, keepouts y rellenos de cobre, y estrategias de ruteo) que se ejecutan de forma determinista mediante herramientas externas de KiCad.

El adaptador se entrena en cuatro etapas que combinan SFT multimodal y GRPO online sobre mas de 1.000 disenos KiCad de codigo abierto con stackups de 2 a 16 capas. La configuracion LoRA es `r=32`, `alpha=64`, `dropout=0.05`, aplicada a los modulos de atencion y MLP del transformer de lenguaje pero excluyendo los bloques del encoder visual. El checkpoint publicado corresponde a la etapa 4, con recompensas escalonadas por severidad (`TeelV4`).

Su relevancia actual radica en que demuestra que un adaptador de 32B puede superar a modelos frontera propietarios y a un control open de 235B en la tarea acotada de completar placas en un benchmark ciego de 100 disenos, aunque con menor fiabilidad de esquema JSON y peor rendimiento en placas densas de muchas capas. Es una referencia util para quien quiera evaluar VLMs aplicados a EDA (electronic design automation).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer multimodal Qwen3-VL (vision-language) |
| Parametros totales | 32B (modelo base); adaptador LoRA de ~1,1 GB en repo |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenado y publicado en bf16) |
| Idiomas soportados | no disponible (prompts de entrenamiento en ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3-VL-32B-Instruct`, un VLM con encoder visual y transformer de lenguaje. Los modulos objetivo del LoRA son `q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj, linear_fc1, linear_fc2`, excluyendo explicitamente los bloques `.*visual\.blocks.*`, lo que implica que el encoder visual permanece congelado y solo se adapta la parte de lenguaje. El entrenamiento se hizo en bf16 sobre GPUs H200 en Modal.

El corpus son mas de 1.000 placas KiCad de codigo abierto (2L-16L) con 100 placas estratificadas reservadas como test ciego sin solapamiento. La etapa 1 es SFT multimodal con 1.852 ejemplos de entrenamiento y 191 de validacion (2.043 totales sobre 793 placas y 2.332 imagenes renderizadas), cubriendo floorplans de turno 1, DSL de colocacion seccion a seccion, keepouts y rellenos de cobre, y critica/reparacion visual de turno 2. La etapa 2 aplica GRPO sobre VLM con 160 filas de warmstart y 64 pasos (`G=4`) optimizando validez de esquema, biyeccion de partes y cobertura de keepout/fill. La etapa 3 anade 240 filas de warmstart (150 placas con zonas no triviales) y 64 pasos GRPO (6,35 h en H200). La etapa 4, que es este checkpoint, usa 280 filas de warmstart y 80 pasos GRPO (~8,3 h en H200) con recompensas `TeelV4` escalonadas por severidad. Los planes se ejecutan con `drandyhaas/KiCadRoutingTools` y se verifican con `kicad-cli pcb drc`.

## Capacidades

- Generacion de planes de layout PCB en JSON estructurado a partir de imagenes de geometria renderizada y resumen de netlist/footprints.
- Floorplans macro-bay con agrupacion funcional (`blocks`, `groups`, `intent`), clustering de una IC por grupo, restricciones de desacoplo y proximidad, separacion de dominios y simetria de canales.
- Definicion de keepouts y rellenos de cobre persistentes (`copper_keepouts`, `copper_fills`, `dsl_script`) para antenas RF, aislamiento de alta tension, agujeros de montaje, zonas bajo inductores, planos de potencia y disipadores.
- Estrategia de ruteo (`routing_strategy`, `judge_chain`) con planos de masa y split, reglas de alejamiento EMI y anchos de potencia por niveles.
- Reparacion visual multi-turno: el modelo acepta una segunda imagen y produce ediciones espaciales de reparacion en DSL.
- Razonamiento multimodal imagen-texto: interpreta renders de PCB y los relaciona con la netlist.
- No se documenta soporte de tool calling generico, agentes generales, audio ni thinking mode en la informacion disponible.

## Casos de uso

- Automatizacion de floorplanning en KiCad: dado un render y una netlist, el modelo propone la particion en macro-bays y la agrupacion funcional, reduciendo el trabajo manual inicial de un disenador antes de colocar componentes.
- Generacion de keepouts y rellenos de cobre: para placas con requisitos RF o de alta tension, el modelo emite `ADD_COPPER_KEEPOUT` y `ADD_COPPER_FILL` que se aplican de forma determinista con `KiCadRoutingTools`, evitando errores manuales en zonas criticas.
- Reparacion de layout tras DRC: el modelo procesa una segunda imagen del estado actual y propone ediciones espaciales de reparacion, integrable en un bucle de verificacion con `kicad-cli pcb drc`.
- Asistencia en diseno de placas multicapa (4L-16L): la simetria de canales y la separacion de dominios que genera el modelo son utiles como punto de partida en stackups complejos, aunque su rendimiento cae en placas densas.
- Evaluacion comparativa de VLMs en EDA: el benchmark de 100 placas y el harness publico permiten reproducir la comparacion con modelos frontera y con el control `Qwen3-VL-235B`.
- Prototipado rapido de placas de baja y media densidad (hasta 120 pines): con 23/25 y 20/25 de completado en las categorias small y medium del benchmark, es adecuado para iteraciones tempranas donde el coste de un layout humano es alto.
- Investigacion en RL para VLM: las cuatro etapas SFT+GRPO y las recompensas `TeelV4` sirven como referencia reproducible para entrenar agentes visuales con verificacion determinista.

## Benchmarks y rendimiento

Resultados del benchmark ciego de 100 placas KiCad no vistas (25 small <=50p, 25 medium 51-120p, 25 large 121-250p, 25 heavy 251+p; 2L-16L), ejecutado con el mismo harness `KiCadRoutingTools` + `kicad-cli pcb drc`:

| Modelo | Completadas (N_OK) | Small | Medium | Large | Heavy | JSON valido % | Biyeccion exacta % | Macro-Bay F1 | Tokens medios |
|---|---|---|---|---|---|---|---|---|---|
| Referencia humana | 100/100 | 25/25 | 25/25 | 25/25 | 25/25 | — | — | — | — |
| Stage-4 VLM (32B LoRA) | 61/100 | 23/25 | 20/25 | 16/25 | 2/25 | 78,0% | 32,0% | 0,220 | 4.033 |
| Gemini 4 Neon (low) | 59/100 | 24/25 | 21/25 | 13/25 | 1/25 | 100,0% | 99,0% | 0,219 | 9.705 |
| Claude Opus 5.5 (medium) | 55/100 | 21/25 | 20/25 | 13/25 | 1/25 | 84,0% | 84,0% | 0,209 | 10.725 |
| GPT-6.2 Sol (medium) | 54/100 | 24/25 | 20/25 | 9/25 | 1/25 | 100,0% | 86,0% | 0,182 | 9.222 |
| Qwen3-VL-235B (control) | 47/100 | 24/25 | 18/25 | 5/25 | 0/25 | 84,0% | 20,0% | 0,140 | 4.142 |

Comparaciones cara a cara reportadas por el autor: frente al control open de 235B, el adaptador de 32B gana el 54,5% (`23-19-2`) en placas completadas por ambos y completa 14 placas mas (61 frente a 47, incluyendo 16 frente a 5 en large). Frente a modelos frontera, en placas completadas por ambos, GPT-6.2 Sol (62,7%), Gemini 4 Neon (61,8%) y Claude Opus 5.5 (61,3%) superan al adaptador en puntuacion de layout. En placas densas (251+ partes y 6L-16L) todos los modelos de IA colapsan (0-2/25 heavy, 0-2/22 en 6L+, 0% de conectividad limpia) mientras la referencia humana logra 25/25 y 22/22.

## Requisitos de hardware

- El adaptador LoRA ocupa ~1,1 GB, pero requiere cargar el modelo base de 32B en bf16, lo que implica del orden de 64 GB de VRAM solo para pesos, mas el encoder visual y el cache KV.
- GPU recomendadas: H200 o A100 80GB para inferencia comoda en bf16; el entrenamiento se realizo en H200.
- No cabe en GPUs consumer de 24 GB en bf16; seria necesario cuantizar el modelo base (no se documentan cuantizaciones del adaptador).
- Opciones de despliegue: `transformers` + `peft` segun el quickstart del autor; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el benchmark reporta una media de 4.033 tokens de salida por placa, inferior a los modelos frontera (9.222-10.725).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Completadas (benchmark 100 placas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Simonssb/qwen3-vl-32b-pcb-grpo | 32B (LoRA) | no disponible | 61/100 | apache-2.0 | Hugging Face |
| Qwen3-VL-235B (control) | 235B | no disponible | 47/100 | no disponible | no disponible |
| Gemini 4 Neon | no disponible | no disponible | 59/100 | propietaria | API |
| Claude Opus 5.5 | no disponible | no disponible | 55/100 | propietaria | API |
| GPT-6.2 Sol | no disponible | no disponible | 54/100 | propietaria | API |

## Limitaciones y advertencias

- Fiabilidad de esquema limitada: solo el 78,0% de salidas JSON validas y el 32,0% de biyeccion exacta de partes, muy por debajo de los modelos frontera (84-100% JSON, 84-99% biyeccion). En produccion requiere validacion y reintentos.
- Rendimiento pobre en placas densas: 2/25 en heavy (251+ partes) y colapso total en stackups de 6L-16L, con 0% de conectividad limpia.
- El benchmark es interno del autor y el harness no es un estandar independiente; los resultados deben tomarse con cautela.
- El adaptador solo modifica el transformer de lenguaje; el encoder visual esta congelado, lo que puede limitar la adaptacion a dominios visuales muy distintos de los renders de entrenamiento.
- Entrenado sobre placas KiCad de codigo abierto, con posible sesgo hacia los estilos y convenciones de ese corpus; no se documentan evaluaciones de sesgo.
- Riesgo de alucinacion en la netlist y en la biyeccion de partes, con planes que pueden referenciar componentes inexistentes.
- Idiomas soportados no documentados; los prompts de entrenamiento estan en ingles.
- Licencia apache-2.0 para el adaptador, pero el uso comercial debe verificar tambien la licencia del modelo base `Qwen/Qwen3-VL-32B-Instruct`.
- Dependencia de herramientas externas (`KiCadRoutingTools`, `kicad-cli`) para ejecutar y verificar los planes; el modelo por si solo no garantiza un layout valido.

## Enlaces

- Hugging Face: https://huggingface.co/Simonssb/qwen3-vl-32b-pcb-grpo
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-32B-Instruct
- Codigo, pipeline de entrenamiento y benchmark de 100 placas: https://github.com/Ssbullock/pcb-layout-vlm
- Modelo v1 text-only (245 placas): https://huggingface.co/Simonssb/qwen2.5-coder-32b-pcb-grpo
- Herramientas de ruteo KiCad: https://github.com/drandyhaas/KiCadRoutingTools
