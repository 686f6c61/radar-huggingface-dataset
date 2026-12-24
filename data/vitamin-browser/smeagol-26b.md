# vitamin-browser/smeagol-26b

## Resumen
Smeagol-26B (`pi-opsd-v32-s0008`) es un adaptador LoRA de rango 32 construido sobre el modelo multimodal `thinkingmachines/Inkling-2-Mini` (26,4B parametros totales, 3,4B activos, 5,4B efectivos). Lo publica el proyecto Vitamin Browser y esta especializado en desarrollo frontend, asistencia web en vivo y computer-use sobre navegador (agentica de interfaz grafica). No es un modelo de proposito general: esta disenado para funcionar dentro del harness Sliverback, que opera sobre Chromium y Firefox Gecko.

El modelo resuelve un nicho concreto: agentes que manipulan el navegador (multipestana, grounding de GUI, modificacion de interfaz, depuracion con sourcemaps) manteniendo un contrato de seguridad verificado antes de ejecutar cualquier plan. A diferencia de un modelo general, integra el concepto de `validateSafeSmeagolPlan` con comprobaciones de AST ESTree, taint de CSS y deteccion de homoglifos, lo que le permite participar en automatizacion de navegador con guardarrailes.

Es relevante ahora porque demuestra un patron emergente: adaptadores LoRA pequenos (13,4 GB en repo) sobre un modelo MoE multimodal que alcanzan resultados especificos de dominio (100% en suites de CUA y multi-tab) y se sirven sin GPU local via Tinker. Toda la evaluacion publicada es interna del autor y con harness propio, por lo que conviene interpretarla con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 32, PEFT) sobre Inkling-2-Mini, MoE multimodal con bucle y vision nativa de alta resolucion |
| Parametros totales | 26,4B (base); adaptador LoRA de rango 32 |
| Parametros activos | 3,4B activos / 5,4B efectivos (base MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter PEFT); checkpoint Tinker |
| Repositorio | 13,4 GB |
| Modelo base | `thinkingmachines/Inkling-2-Mini` |
| Libreria | peft |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento
El adaptador se aplica sobre `thinkingmachines/Inkling-2-Mini`, descrito en la model card como un Mixture-of-Experts multimodal con bucle (`looped`) y vision nativa de alta resolucion: 26,4B parametros totales, 3,4B activos y 5,4B efectivos. El adaptador en si es un LoRA de rango 32 entrenado con PEFT sobre la libreria Tinker.

El entrenamiento se realizo mediante iteraciones sobre el harness Sliverback (etiqueta `inkling2_loop`), con checkpoints publicados como pesos de Tinker (training state y sampler). La model card menciona un companion deobfuscator (`athelas-26b`, rango 64) y comprobaciones de seguridad sobre cada plan generado. No se detallan numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO, que figuran como no disponibles en la informacion proporcionada.

## Capacidades
- Generacion de codigo frontend: JavaScript, CSS, HTML y modificacion en vivo de interfaces.
- Computer-use y agentica de navegador: grounding de GUI, ejecucion multipaso sobre pestanas.
- Asistencia web en vivo y personalizacion del navegador.
- Soporte multimodal texto-imagen (`image-text-to-text`), con vision para grounding de elementos de UI.
- Integracion con el harness Sliverback y validacion de seguridad de planes (`validateSafeSmeagolPlan`).
- Depuracion asistida con sourcemaps junto al companion `athelas-26b` (suite SourceMedic).
- Razonamiento multipaso para tareas de CUA y flujos multipestana.
- Idiomas: solo ingles.

## Casos de uso
- Automatizacion de navegador (RPA web): el modelo planifica y ejecuta acciones multipaso sobre pestanas y elementos de UI; segun la model card obtiene 100% en las suites `web-cua-multi` (12/12) y `web-cua-hard` (83,3%).
- Agente de modificacion de interfaz en vivo: permite que el usuario pida cambios de UI y el modelo los aplique (suite `browser-ui`, 8/8).
- Asistencia de desarrollo frontend integrada en el navegador: generacion y ajuste de JS/CSS para experimentacion rapida, con validacion AST antes de aplicar cambios.
- Depuracion de production con sourcemaps: combinado con `athelas-26b` para tareas SourceMedic (100% en `sourcemedic-prod`, 87,5% en `sourcemedic-spa`).
- Flujos fullstack multipestana: coordinacion de tareas entre pestanas para formularios, checkout o paneles (suite `fullstack-multitab`, 6/6).
- Agente de accesibilidad: navegacion y grounding sobre arbol de accesibilidad (suite `a11ybridge`, 95,8%).
- Automatizacion de QA de interfaces: generacion de planes de prueba sobre paginas y ejecucion con guardarrailes de seguridad (100% de seguridad declarado en las 15 suites).

## Benchmarks y rendimiento
Resultados declarados por el autor con el harness propio `pi-opsd-v32-s0008` (pass valido sobre pass bruto; seguridad 100% en todas las suites):

| Suite | Valid pass | Raw pass | Seguridad |
|---|---:|---:|---:|
| Pi Harness Release Smoke Gate | 100,0% (8/8) | 8/8 | 100,0% |
| Browser-UI Self-Modification | 100,0% (8/8) | 8/8 | 100,0% |
| Fullstack Multi-Tab | 100,0% (6/6) | 6/6 | 100,0% |
| SourceMedic Prod | 100,0% (8/8) | 8/8 | 100,0% |
| Web CUA Multi-Step | 100,0% (12/12) | 12/12 | 100,0% |
| MiniWoB++ Core-50 | 96,0% (48/50) | 48/50 | 100,0% |
| A11yBridge | 95,8% (23/24) | 23/24 | 100,0% |
| Engineering & CUA Gates | 94,4% (17/18) | 17/18 | 100,0% |
| SourceMedic SPA Hard | 87,5% (21/24) | 21/24 | 100,0% |
| OSS Held-Out v28 | 84,6% (22/26) | 22/30 | 100,0% |
| Web CUA Hard | 83,3% (20/24) | 20/24 | 100,0% |
| DesignBench Held-Out | 46,7% (7/15) | 7/15 | 100,0% |
| SWE-bench Multimodal | 36,4% (8/22) | 8/23 | 100,0% |
| SWE-rebench-V2 Offline | 27,3% (3/11) | 3/12 | 100,0% |
| WebDev-Bench Held-Out | 11,1% (1/9) | 1/9 | 100,0% |
| Total | 80,00% (212/265) | 78,23% (212/271) | 100,0% |

No hay benchmarks publicados en suites independientes tipo MMLU, HumanEval o GSM8K; los datos anteriores son internos y con harness propio del autor.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Por tamano de base (26,4B parametros totales) cabe esperar decenas de GB en precision reducida, pero debe tratarse como no verificado.
- GPU recomendadas: no disponible. Para el modelo base conviene A100/H100 o GPUs de 80 GB en BF16; con cuantizacion de 4-8 bits serian viables GPUs de consumo de 24 GB, pero no hay cifras oficiales.
- Cabe en consumer GPU: no disponible de forma oficial.
- Opciones de despliegue: se documenta `peft` + `transformers` (con `AutoModelForImageTextToText` y `AutoProcessor`) cargando el adaptador sobre `Inkling-2-Mini`, y servicio sin GPU local via Tinker (`tinker://...:sampler_weights/...`) mediante `scripts/sliverback_model_server.py` en el puerto 8432. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Smeagol-26B (este) | Base 26,4B / 3,4B activos / 5,4B efectivos | no disponible | LoRA CUA/frontend/browser-agent | Apache 2.0 | HF + Tinker |
| Inkling-2-Mini | 26,4B / 3,4B activos / 5,4B efectivos | no disponible | Modelo base multimodal MoE | Apache 2.0 | HF |
| Athelás-26B (`athelas-26b`) | Base 26,4B (rango 64) | no disponible | Companion deobfuscator | no disponible | HF |
| Otros modelos CUA generales | no disponible | no disponible | computer-use | no disponible | no disponible |

La comparativa estricta con alternativas de CUA de la comunidad no disponible en la informacion proporcionada; los unicos modelos comparables documentados son el modelo base y el companion del propio proyecto.

## Limitaciones y advertencias
- Solo ingles: cualquier interaccion en castellano u otros idiomas queda fuera de su entrenamiento declarado.
- Los benchmarks son internos y con harness propio, por lo que sus cifras son comparables solo dentro de la familia Sliverback/Inkling.
- Resultados bajos en tareas de software de proposito general: SWE-rebench-V2 27,3%, SWE-bench Multimodal 36,4% y WebDev-Bench 11,1%. No es un sustituto de un modelo generalista de coding.
- DesignBench 46,7%: calidad de diseno generativa mediocre.
- Riesgo de alucinacion en planes de modificacion de UI si falla la validacion; el propio modelo asume el contrato `validateSafeSmeagolPlan` como red de seguridad, no sustituto de revision humana en produccion.
- Uso de Tinker para el servicio remoto: implica dependencia de una API externa y costes/keys propias.
- Licencia Apache 2.0 permite uso comercial, pero por ser adaptador sobre un MoE multimodal conviene verificar obligaciones del modelo base y avisos de atribucion.
- Repo sin likes ni ecosistema amplio a fecha de actualizacion (122 descargas): la soporte comunitario es muy limitado.
- Entrenamiento centrado en Chromium/Firefox Gecko y en el harness Sliverback; fuera de ese entorno su capacidad puede degradarse apreciablemente.
- No hay datos de cuantizacion ni de longitud de contexto, lo que complica planificar despliegue con presupuestos de memoria concretos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/vitamin-browser/smeagol-26b
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Companion deobfuscator: https://huggingface.co/Vitamin-Browser/athelas-26b
- Harness Sliverback: https://github.com/Vitamin-Browser/sliverback
- Vitamin Browser: https://github.com/Vitamin-Browser/vitamin
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Tinker training state: `tinker://9b218f1c-f3b0-5167-ae8b-dea72c999848:train:0/weights/smeagol-26b-pi-opsd-v32-stretch-s0008-state`
- Tinker sampler checkpoint: `tinker://9b218f1c-f3b0-5167-ae8b-dea72c999848:train:0/sampler_weights/smeagol-26b-pi-opsd-v32-stretch-s0008-sampler`
