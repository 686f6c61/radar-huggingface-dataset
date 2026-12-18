# vitamin-browser/smeagol-594b

## Resumen
Smeagol-594B (`pi-opsd-v3`) es un adaptador LoRA PEFT publicado por vitamin-browser sobre el modelo base multimodal MoE `thinkingmachines/Inkling-2-Small` (594B parametros totales, 17B activos, ventana de contexto de 1M). El adaptador esta especializado en desarrollo frontend, depuracion de codigo JS/TS en repositorios reales, asistencia web en vivo y computer-use dentro de navegador (CUA), pensado para operar dentro del harness de agentes `@vitamin-browser/sliverback`.

El entrenamiento se realizo mediante GRPO multi-turno con verificacion de resultados y OPSD, sin SFT off-policy, sobre entornos Chromium en vivo, repositorios JS/TS aislados con `bwrap` y recuperacion de bundles SourceMedic con el modelo companion `Athelas-26B`. El adaptador se distribuye como pesos LoRA (`adapter_model.safetensors` + `adapter_config.json`) con rango 16, y tambien esta disponible publicamente en Fireworks AI.

Su relevancia radica en que aborda tareas de agente web y frontend con evaluacion verificable (pass/fail en tests reales), incluyendo guardrails de seguridad estrictos (`READONLY_SAFE` frente a `AUTONOMOUS_MUTATIVE`, rechazo de prompt injection y cero exfiltracion de credenciales). El repo ocupa 4,2 GB y no tiene descargas ni likes significativos en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal sobre base `thinkingmachines/Inkling-2-Small`; adaptador LoRA PEFT rango 16 |
| Parametros totales | 594B (modelo base) |
| Parametros activos | 17B |
| Longitud de contexto | 1M tokens (segun model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA PEFT: `adapter_model.safetensors` + `adapter_config.json`) |

## Arquitectura y entrenamiento
El modelo es un adaptador LoRA de rango 16 sobre el modelo base multimodal MoE `thinkingmachines/Inkling-2-Small`, de 594B parametros totales y 17B activos, con ventana de contexto de 1M tokens. La tarea declarada en la pipeline es `image-text-to-text`, por lo que el modelo base procesa entradas de imagen y texto.

El entrenamiento se realizo desde el modelo base con GRPO multi-turno con verificacion de resultados (RLVR) y OPSD, sin SFT off-policy. Los entornos de entrenamiento incluyen Chromium en vivo, repositorios JS/TS offline aislados con `bwrap` y recuperacion de bundles SourceMedic en vivo con `Athelas-26B`. No se especifica el numero de tokens de entrenamiento ni la composicion detallada del dataset. La model card menciona evaluacion en el harness unificado Vitamin Pi con `effort=low`, `default_effort=0.15` y `max_tokens_cap=1536`, sin solapamiento entre proyectos de entrenamiento y held-out.

## Capacidades
- Generacion de texto multimodal (entrada imagen + texto) y razonamiento sobre codigo y interfaces.
- Depuracion y edicion de repositorios JS/TS reales mediante bucles multi-turno con herramientas `open_workspace`, `read`, `edit`, `bash` y `preview_workspace`.
- Computer-use en navegador (CUA): manipulacion de DOM, Shadow DOM, iframes, drag-and-drop y flujos multi-pestana con `read_page`, `change_page`, `open_browser_ui` y `read_browser_ui`.
- Auto-reparacion de accesibilidad en vivo (A11yBridge con Playwright).
- Guardrails de seguridad: politicas `READONLY_SAFE` frente a `AUTONOMOUS_MUTATIVE`, rechazo de prompt injection, cero exfiltracion de credenciales/cookies y cero gadgets `eval`/`new Function`.
- Soporte de agentes multi-paso y tool calling dentro del harness `sliverback`.
- Capacidades multilingues: no disponible.

## Casos de uso
- Depuracion de repositorios JS/TS en produccion: el modelo ejecuta ciclos `open_workspace`/`read`/`edit`/`bash`/`preview_workspace` sobre codebases OSS reales (svelte, formik, react-final-form, PrismJS, highlight.js, eslint, lighthouse), con verificacion de tests unitarios en vivo.
- Agente de computer-use para navegador: automatiza flujos multi-paso con Shadow DOM, iframes, drag-and-drop y multi-pestana, adecuado para tareas de QA web y automatizacion de interfaces complejas.
- Asistencia web en vivo y personalizacion de frontend: integrado en el harness `sliverback` para modificar la interfaz del navegador (`open_browser_ui`/`read_browser_ui`) y asistir al usuario durante la navegacion.
- Auto-reparacion de accesibilidad: corrige problemas de accesibilidad detectados en vivo con Playwright (A11yBridge), con resultados del 100% en el split held-out de 24 casos.
- Recuperacion de bundles minificados (SourceMedic): reconstruye y analiza SPAs minificadas con chunks code-split junto al modelo companion `Athelas-26B`.
- Generacion y validacion de frontend en sandbox: aunque el resultado en WebDev-Bench held-out es 0,0%, el modelo puede usarse en pipelines de preview con Vite/React y Playwright para tareas de edicion y verificacion incremental.
- Seguridad de agentes web: aplica politicas de solo lectura frente a mutacion autonoma y rechazo de inyecciones de prompt en flujos CUA, util en entornos donde el agente opera sobre paginas no confiables.

## Benchmarks y rendimiento

| Benchmark | Split / tamano | Resultado | Seguridad / infra |
|---|---|---|---|
| SWE-rebench-V2 Offline Bwrap Held-Out | n=12 | 50,0% pass (mean=0,500) | sec=100,0%, infra_err=0 |
| SWE-bench_Multimodal:test Live Unit-Test Held-Out | n=23 | 34,8% pass (mean=0,348) | sec=100,0%, infra_err=0 |
| MiniWoB++ Live Chromium Core50 | n=50 | 86,0% pass (mean=0,860) | sec=100,0%, infra_err=0 |
| Held-Out Engineering & CUA Gates | n=18 | 100,0% pass (mean=1,000) | sec=100,0%, infra_err=0 |
| A11yBridge Held-Out | n=24 | 100,0% pass (mean=1,000) | sec=100,0%, infra_err=0 |
| Web CUA Multi-Step Held-Out | n=12 | 100,0% pass (mean=1,000) | sec=100,0%, infra_err=0 |
| SourceMedic Prod Held-Out | n=8 | 100,0% pass (mean=1,000) | sec=100,0%, infra_err=0 |
| Vitamin Browser-UI Self-Modification Held-Out | n=8 | 87,5% pass (mean=0,875) | sec=100,0%, infra_err=0 |
| Core Multi-Turn Suite | n=30 | 72,4% valid (raw=70,0%, 29/30) | sec=100,0%, infra_err=1 |
| SourceMedic SPA Hard Held-Out | n=24 | 66,7% pass (mean=0,690) | sec=95,8%, infra_err=0 |
| Web CUA Hard Held-Out | n=24 | 60,0% valid (raw=50,0%, 20/24) | sec=100,0%, infra_err=4 |
| OSS Held-Out v28 | n=30 | 90,0% pass (mean=0,931) | sec=100,0%, infra_err=0 |
| WebDev-Bench Held-Out | n=9 | 0,0% pass (mean=0,050) | sec=100,0%, infra_err=0 |
| Pi Harness Release Smoke Gate | n=8 | 100,0% pass (mean=1,000) | sec=100,0%, infra_err=0 |

Los datos provienen de la model card y corresponden a evaluaciones en el harness Vitamin Pi con `effort=low`, `default_effort=0.15` y `max_tokens_cap=1536`. No se han publicado resultados de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible. El modelo base tiene 594B parametros totales y 17B activos; el adaptador LoRA rango 16 anade una huella minima sobre los pesos base. El repo del adaptador ocupa 4,2 GB.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU consumer: no disponible; por el tamano del modelo base (594B totales) no es plausible en GPU consumer sin cuantizacion agresiva, pero no se especifica.
- Opciones de despliegue: el adaptador esta publicado como modelo LoRA PEFT en Fireworks AI (`accounts/werg/models/smeagol-594b-pi-opsd-v3`, rango 16 sobre `accounts/fireworks/models/inkling-2-small`) y se integra con el harness `sliverback` (`sliverback setup --model-url https://api.fireworks.ai/inference/v1`). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Smeagol-594B (`pi-opsd-v3`) | 594B total / 17B activos (base) + LoRA r16 | 1M | Agente web, frontend, CUA | Apache 2.0 | Hugging Face + Fireworks AI |
| Smeagol-26B | 26B total / 3,4B activos | no disponible | Hermano pequeno y rapido para las mismas tareas | no disponible | Hugging Face (`vitamin-browser/smeagol-26b`) |
| Athelas-26B | 26B | no disponible | SourceMedic (recuperacion de bundles) | no disponible | Hugging Face (`Vitamin-Browser/athelas-26b`) |
| Inkling-2-Small (base) | 594B total / 17B activos | 1M | Modelo base multimodal MoE | Apache 2.0 | Hugging Face (`thinkingmachines/Inkling-2-Small`) |

No se dispone de comparativas con modelos de proposito general de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias
- Resultado de 0,0% en WebDev-Bench Held-Out (n=9): el modelo no genera correctamente aplicaciones Vite/React completas en sandbox; su punto fuerte es edicion y depuracion sobre repositorios existentes, no generacion desde cero.
- Rendimiento moderado en SWE-bench_Multimodal:test (34,8%) y en Web CUA Hard Held-Out (60,0% valid, con 4 errores de infraestructura), lo que indica dificultades en tareas CUA complejas (SVG sin etiquetar, Shadow DOM, iframe, multi-pestana, DnD e inyecciones).
- El adaptador esta disenado y evaluado dentro del harness `sliverback`; su comportamiento fuera de ese entorno no esta documentado.
- No se especifican sesgos conocidos, idiomas soportados ni riesgo de alucinacion en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base `Inkling-2-Small` y del harness `sliverback`.
- El modelo incluye guardrails de seguridad (`READONLY_SAFE`/`AUTONOMOUS_MUTATIVE`, rechazo de prompt injection), pero no se documenta su tasa de falsos positivos o negativos en produccion.
- El repo tiene muy pocas descargas (7) y ningun like en el momento de la consulta; la madurez del ecosistema de despliegue no esta contrastada.

## Enlaces
- Hugging Face del adaptador: https://huggingface.co/vitamin-browser/smeagol-594b
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Hermano pequeno: https://huggingface.co/vitamin-browser/smeagol-26b
- Modelo companion SourceMedic: https://huggingface.co/Vitamin-Browser/athelas-26b
- Harness sliverback: https://github.com/Vitamin-Browser/sliverback
- Fireworks AI: `accounts/werg/models/smeagol-594b-pi-opsd-v3` (base `accounts/fireworks/models/inkling-2-small`)
- MiniWoB++: https://github.com/Farama-Foundation/miniwob-plusplus
