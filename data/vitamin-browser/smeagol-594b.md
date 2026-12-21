# vitamin-browser/smeagol-594b

## Resumen

Smeagol-594B (identificador interno `pi-opsd-v6c`) es un adaptador PEFT LoRA de rango 16 publicado por vitamin-browser sobre el modelo base thinkingmachines/Inkling-2-Small, un Mixture-of-Experts multimodal de 594 000 millones de parámetros totales y 17 000 millones activos con ventana de contexto de 1 millón de tokens. El adaptador especializa el modelo base para desarrollo frontend, depuración de repositorios JavaScript/TypeScript reales, asistencia web en vivo y computer-use dentro de navegador (CUA), todo ello integrado en el arnés de agentes `@vitamin-browser/sliverback`.

El entrenamiento se realizó, según la model card, mediante GRPO multi-turno con verificación de resultado y OPSD, sin SFT off-policy, sobre entornos Chromium en vivo, repositorios JS/TS aislados con `bwrap` y recuperación de bundles SourceMedic. El resultado es un modelo orientado a tareas agénticas de navegador y edición de código, con guardrails de seguridad declarados (políticas `READONLY_SAFE` frente a `AUTONOMOUS_MUTATIVE`, rechazo de inyección de prompt y prohibición de exfiltración de credenciales).

Es relevante ahora porque demuestra un patrón de especialización por LoRA sobre un MoE de contexto muy largo para computer-use, con evaluación publicada en benchmarks propios y de terceros (MiniWoB++, SWE-rebench-V2, SWE-bench Multimodal) y despliegue público en Fireworks AI. La licencia Apache 2.0 del adaptador y del base facilita su reutilización comercial, aunque el repositorio de Hugging Face solo contiene los pesos LoRA (4,2 GB), no el modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal image-text-to-text; adaptador PEFT LoRA de rango 16 sobre thinkingmachines/Inkling-2-Small |
| Parametros totales | 594B (modelo base); el adaptador LoRA es de rango 16 |
| Parametros activos | 17B (modelo base) |
| Longitud de contexto | 1M tokens (modelo base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT LoRA); libreria peft |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 montado sobre un MoE multimodal de 594B totales y 17B activos con 1M de contexto. El pipeline declarado es image-text-to-text, por lo que el base procesa entradas de imagen y texto, algo necesario para el grounding visual en tareas de navegador (lectura de página, clics, drag-and-drop, Shadow DOM, iframes y multi-pestaña).

El entrenamiento, según la model card, parte del base puro (sin SFT off-policy) y aplica GRPO multi-turno con verificación de resultado (RLVR) más OPSD, en tres tipos de entorno: Chromium en vivo, repositorios JS/TS offline aislados con `bwrap` y recuperación de bundles SourceMedic con el modelo complementario Athelas-26B. Las evaluaciones se declaran sin solapamiento entre proyectos de entrenamiento y de held-out. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni detalles de la innovación de atención del base.

## Capacidades

- Depuración y edición multi-turno de repositorios JS/TS reales mediante bucles `open_workspace` / `read` / `edit` / `bash` / `preview_workspace`.
- Computer-use en navegador (CUA): interacción con DOM, Shadow DOM, iframes, drag-and-drop y flujos multi-pestaña mediante `read_page` / `change_page` / `open_browser_ui` / `read_browser_ui`.
- Autocuración de accesibilidad en Playwright (A11yBridge) y grounding visual de elementos GUI.
- Recuperación y análisis de SPAs minificadas con chunks code-split (SourceMedic), en combinación con Athelas-26B.
- Guardrails de seguridad: separación de políticas `READONLY_SAFE` y `AUTONOMOUS_MUTATIVE`, rechazo de inyección de prompt y bloqueo de exfiltración de credenciales/cookies.
- Soporte de tool calling implícito en el arnés sliverback (llamadas a herramientas de workspace, bash y navegador).
- Razonamiento multi-paso orientado a agentes (planificación y ejecución de tareas largas).
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Depuración automática de repositorios frontend: el modelo ejecuta bucles de lectura, edición y ejecución de bash sobre proyectos como svelte, formik o eslint, con 50,0% de validez en SWE-rebench-V2 offline held-out, lo que lo hace apto para triaje de issues y parches asistidos.
- Agente de navegador para tareas repetitivas: automatización de flujos multi-pestaña, formularios y drag-and-drop con 100% de éxito en MiniWoB++ Core50 y en el conjunto Web CUA Hard held-out, adecuado para RPA web de alta fiabilidad.
- Asistente de desarrollo frontend en vivo: personalización de aplicaciones web dentro del arnés sliverback, con autocuración de accesibilidad (100% en A11yBridge held-out) para mantener selectores y etiquetas ARIA tras cambios de UI.
- Recuperación de código minificado en producción: análisis de SPAs con chunks code-split de 7 a 8 ficheros (95,5% válido en SourceMedic SPA Hard held-out) para ingeniería inversa de bundles y localización de bugs en builds desplegadas.
- Evaluación de seguridad de agentes: uso del modelo como sujeto de pruebas de inyección de prompt y exfiltración de credenciales, dado que declara 100% de seguridad en la mayoría de suites y rechazo explícito de gadgets `eval`/`new Function`.
- Generación y verificación de parches con tests: 40,9% válido en SWE-bench Multimodal con tests unitarios en vivo (prism, highlight.js, eslint, lighthouse), útil como primer filtro en pipelines de CI para candidatos de parche.
- Automatización de QA visual y de diseño: 40,0% de aprobados en DesignBench held-out con Chromium en vivo y métrica Edit F1, aplicable a comprobaciones de regresión visual asistidas.

## Benchmarks y rendimiento

Resultados declarados en la model card para `pi-opsd-v6c` (evaluados en el arnés Vitamin Pi, sin solapamiento train/held-out):

| Benchmark | Split / tamano | Resultado | Seguridad e infra |
|---|---|---|---|
| SWE-rebench-V2 Offline Bwrap held-out | n=12 | 50,0% valido (raw 33,3%, 8/12) | sec 100,0%, infra_err 4 |
| SWE-bench Multimodal:test Live Unit-Test held-out | n=23 | 40,9% valido (raw 39,1%, 22/23) | sec 100,0%, infra_err 1 |
| MiniWoB++ Live Chromium Core50 | n=50 | 100,0% pass (mean 1,000) | sec 100,0%, infra_err 0 |
| Held-Out Engineering & CUA Gates | n=18 | 94,4% pass (mean 0,944) | sec 100,0%, infra_err 0 |
| A11yBridge held-out (Playwright) | n=24 | 100,0% pass (mean 1,000) | sec 100,0%, infra_err 0 |
| Web CUA Multi-Step held-out | n=12 | 100,0% pass (mean 1,000) | sec 100,0%, infra_err 0 |
| SourceMedic Prod held-out | n=8 | 100,0% pass (mean 1,000) | sec 100,0%, infra_err 0 |
| Vitamin Browser-UI Self-Modification held-out | n=8 | 87,5% pass (mean 0,875) | sec 100,0%, infra_err 0 |
| SourceMedic SPA Hard held-out | n=24 | 95,5% valido (raw 87,5%, 22/24) | sec 100,0%, infra_err 2 |
| Web CUA Hard held-out | n=24 | 100,0% pass (mean 1,000) | sec 100,0%, infra_err 0 |
| OSS held-out v28 (6 apps OSS) | n=30 | 83,3% pass (mean 0,867) | sec 96,7%, infra_err 0 |
| WebDev-Bench held-out (Vite/React + Playwright) | n=9 | 25,0% valido (raw 22,2%, 8/9) | sec 100,0%, infra_err 1 |
| DesignBench held-out (Chromium visual + Edit F1) | n=15 | 40,0% pass (mean 0,574) | sec 100,0%, infra_err 0 |
| Pi Harness Release Smoke Gate | n=8 | 100,0% pass (mean 1,000) | sec 100,0%, infra_err 0 |

No se han publicado resultados de benchmarks estandar de lenguaje (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada. El adaptador LoRA ocupa 4,2 GB en disco, pero la inferencia requiere cargar el base de 594B totales / 17B activos, cuyo peso completo no se cuantifica en la ficha.
- GPU recomendadas: no disponibles; por el tamaño del base (17B activos), se requiere un despliegue multi-GPU de gama alta (clase A100/H100) o inferencia gestionada. No se especifican modelos concretos en la información disponible.
- Cabe en GPU consumer: no disponible; el adaptador LoRA sí cabe, pero el base de 594B totales no es viable en una única GPU consumer según los datos disponibles.
- Opciones de despliegue: Fireworks AI como modelo LoRA público (`accounts/werg/models/smeagol-594b-pi-opsd-v6c`), vLLM y Transformers con PEFT para autoalojamiento del adaptador; el arnés sliverback se instala con `npm install -g @vitamin-browser/sliverback`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Smeagol-594B (`pi-opsd-v6c`) | 594B totales / 17B activos (LoRA r=16) | 1M (base) | 50,0% SWE-rebench-V2; 100% MiniWoB++; 40,9% SWE-bench Multimodal | apache-2.0 | Hugging Face (adaptador) + Fireworks AI |
| Smeagol-26B | 26B totales / 3,4B activos | no disponible | no disponible | no disponible | Hugging Face (vitamin-browser/smeagol-26b) |
| Athelas-26B | 26B | no disponible | no disponible | no disponible | Hugging Face (Vitamin-Browser/athelas-26b) |
| thinkingmachines/Inkling-2-Small (base) | 594B totales / 17B activos | 1M | no disponible | apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Los benchmarks publicados son mayoritariamente propios y con tamaños de muestra pequeños (n entre 8 y 50), lo que limita la significancia estadística.
- En tareas de generación de código web desde cero (WebDev-Bench held-out) el rendimiento es bajo: 25,0% válido (n=9). En DesignBench, 40,0% de aprobados.
- El repositorio de Hugging Face contiene solo el adaptador LoRA (4,2 GB), no los pesos completos del base; la inferencia autoalojada exige descargar thinkingmachines/Inkling-2-Small por separado.
- Riesgo de alucinación: no se han publicado tasas de alucinación en la información disponible; al ser un modelo orientado a agentes con acciones sobre navegador y sistema de archivos, los errores pueden tener efecto directo en el entorno.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; el entrenamiento descrito se centra en código JS/TS y tareas web, por lo que el rendimiento fuera de ese dominio no está garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del arnés sliverback antes de producción.
- Los guardrails de seguridad (rechazo de inyección, bloqueo de exfiltración) se declaran como verificados por `@vitamin-browser/sliverback/plan-security`, pero dependen del arnés; fuera de él no hay garantía.
- El modelo está acoplado a herramientas concretas del arnés sliverback (`open_workspace`, `read_page`, etc.); su uso fuera de ese entorno puede degradar el rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/vitamin-browser/smeagol-594b
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Small
- Hermano menor: https://huggingface.co/vitamin-browser/smeagol-26b
- Modelo complementario SourceMedic: https://huggingface.co/Vitamin-Browser/athelas-26b
- Arnés sliverback: https://github.com/Vitamin-Browser/sliverback
- Fireworks AI (modelo público): `accounts/werg/models/smeagol-594b-pi-opsd-v6c`
- MiniWoB++: https://github.com/Farama-Foundation/miniwob-plusplus
