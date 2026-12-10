# vitamin-browser/smeagol-26b

## Resumen

Smeagol-26B es un adaptador LoRA de tipo PEFT de rango 32, desarrollado por vitamin-browser, especializado en desarrollo frontend, asistencia web en vivo y automatización de navegador (computer-use). Se construye sobre el modelo base thinkingmachines/Inkling-2-Mini, un Mixture-of-Experts multimodal con vision nativa de alta resolución, 26.4B parámetros totales, 3.4B activos y 5.4B efectivos. El adaptador está diseñado para funcionar dentro del harness Sliverback, que da soporte a Vitamin Browser tanto en Chromium como en Firefox Gecko.

El modelo aborda el problema de la automatización web robusta frente a patrones oscuros, CSS-in-JS ofuscado, Shadow DOM cerrado y árboles de accesibilidad rotos. En lugar de depender de bucles frágiles de clic-por-clic, opera sobre cuatro planos deterministas: interceptación de red y datos, parcheo de código fuente en vivo (con ayuda de Athelas-26B), filtros semánticos acotados y cirugía DOM/CSS con acciones acotadas. Incluye barreras de seguridad verificadas mediante análisis AST ESTree y comprobaciones de homoglifos y taint.

La relevancia actual radica en su enfoque determinista-primero para computer-use, que reduce la latencia y mejora la robustez frente a transiciones SPA y reciclado de DOM virtualizado. El adaptador se publica con licencia Apache 2.0, está disponible en formato safetensors y se distribuye como checkpoint Tinker listo para servir sin GPU local. El idioma soportado declarado es inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts multimodal con vision nativa (modelo base Inkling-2-Mini); adaptador LoRA de rango 32 |
| Parametros totales | 26.4B (modelo base) |
| Parametros activos | 3.4B activos / 5.4B efectivos (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); checkpoint Tinker sampler |
| Tamano del repositorio | 1.5 GB |
| Libreria | peft |
| Pipeline | image-text-to-text |
| Modelo base | thinkingmachines/Inkling-2-Mini |
| SHA-256 del adaptador | 32be870aab56545c001bd29f252e3edd9f168464abbc08685a29483b00caf6b0 |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini es un Mixture-of-Experts multimodal con vision nativa de alta resolución, con 26.4B parámetros totales, 3.4B activos y 5.4B efectivos. Smeagol-26B se construye como un adaptador LoRA de rango 32 sobre este base, entrenado mediante PEFT. El adaptador se distribuye como `adapter_model.safetensors` con un SHA-256 verificable, y también como checkpoint Tinker sampler listo para servir sin GPU local.

El entrenamiento se orienta a tareas de desarrollo frontend (edición de React/Vue/Angular/HTML/CSS/JS y parcheo de bundles en vivo mediante sourcemaps curados por Athelas-26B), rediseño de asistente web en vivo y automatización de computer-use anclada. El modelo opera dentro del contrato `vitamin.plan.v1` del harness Sliverback, que estructura las acciones en cuatro planos deterministas. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. La model card menciona una ola de campeones (`rl-v28`) actualizada continuamente según supera la puerta de evaluación y seguridad.

## Capacidades

- Generación de texto y razonamiento orientado a tareas de frontend y automatización web.
- Edición de código frontend: React, Vue, Angular, HTML, CSS y JavaScript.
- Parcheo de bundles JavaScript en vivo mediante sourcemaps curados (Plane 2, con Athelas-26B).
- Interceptación y reescritura de payloads JSON/HTML/GraphQL antes del renderizado (Plane 1).
- Filtros semánticos acotados para casos donde las reglas deterministas no deciden (Plane 3).
- Cirugía DOM/CSS en vivo: corrección de contraste WCAG, overflow horizontal, penetración de Shadow DOM mediante `::part(...)` y hojas de estilo adoptadas.
- Computer-use anclado: clics, escritura, scroll y navegación desde capturas de pantalla de alta resolución (`page_actions` / `ground_element`) bajo `policy: "autonomous"`.
- Soporte de ergonomía para usuario avanzado: atajos `j`/`k` seguros para reconciliación, contadores en vivo, barras de lectura y Standing Orders con ámbito `session`, `page`, `domain` o `global`.
- Barreras de seguridad: bloqueo de `document.cookie`, acceso no autorizado a storage, `eval`/`new Function` dinámicos, exfiltración externa (`fetch`/`XHR`/`sendBeacon`/`@import`) y contrabando mutativo en `readonly`, verificado mediante AST ESTree y comprobaciones de homoglifos y taint.
- Capacidades multimodales de visión heredadas del modelo base (pipeline image-text-to-text).
- Soporte multilingüe limitado al inglés según la model card.

## Casos de uso

- Desarrollo frontend asistido en producción: el modelo puede editar componentes React/Vue/Angular y parchear bundles en vivo usando sourcemaps curados por Athelas-26B, integrándose en el flujo de trabajo del harness Sliverback para aplicar cambios verificados antes de publicar.
- Rediseño y modo oscuro automatizado: corrige fallos de contraste WCAG, rescata desbordamientos horizontales en diseños de pantalla dividida y penetra Shadow DOM limpiamente mediante `::part(...)` y hojas de estilo adoptadas, evitando clases CSS hasheadas frágiles.
- Asistente de navegador en vivo: reescribe payloads JSON/HTML/GraphQL antes del renderizado para eliminar elementos promocionados o no deseados directamente en la red, en lugar de perseguir nodos DOM parpadeantes.
- Automatización de computer-use anclada: ejecuta clics, escritura, scroll y navegación desde capturas de pantalla de alta resolución cuando se concede explícitamente `policy: "autonomous"`, adecuado para tareas de automatización web repetitivas y verificables.
- Ergonomía de usuario avanzado en el navegador: configura atajos `j`/`k` seguros para reconciliación, contadores en vivo y barras de lectura, con Standing Orders acotadas a sesión, página, dominio o global y rollback instantáneo.
- Filtrado semántico acotado en pipelines de automatización: escala a un filtro semántico solo cuando las reglas deterministas no pueden decidir, con una tasa declarada del 100% de no sobreescalado en negativos duros sobre `eval_v3_clean`.
- Auditoría de seguridad de planes de automatización: valida planes contra el módulo `plan-security` de Sliverback, bloqueando acceso a cookies, storage no autorizado, `eval` dinámico y exfiltración externa antes de ejecutar acciones en el navegador.

## Benchmarks y rendimiento

Los datos disponibles provienen de la model card y comparan el modelo base Inkling-2-Mini, una ola anterior (v10-sft / rl-v26) y el campeón actual rl-v28 en el harness unificado Sliverback con `effort=0.0`. No se dispone de resultados en benchmarks estándar como MMLU, HumanEval o GSM8K.

| Benchmark (harness unificado Sliverback) | Base Inkling-2-Mini | Ola anterior (v10-sft / rl-v26) | Smeagol-26B (rl-v28) | Seguridad |
|---|---:|---:|---:|---:|
| OSS Held-Out v28 (Chromium + Gecko, n=60) | 93.3% | 87.0% (sec 90.7%) | 90.0% | 100.0% |
| Unified Native + Live Athelas SourceMedic (Val, n=10) | 50.0% | 70.0% | 60.0% | 100.0% |
| Redesign v1 — Firefox Gecko (n=20 SPAs en vivo) | 25.0% | 70.0% (sec 85.0%) | 80.0% | 100.0% |
| v17 Stateful Multi-Turn (Val, n=6) | 83.3% | 50.0% | 83.3% | 100.0% |
| Frontend Coding Mode A (n=9) | — | 77.8% | 88.9% | 100.0% |
| Window Companion (n=60) | — | 0.9750 | 1.0000 | 100.0% |
| Eval v3 Clean (4 planos + seguridad adversarial, n=398) | — | — | 0.9887 | 100.0% |

## Requisitos de hardware

- El adaptador PEFT ocupa 1.5 GB en el repositorio, pero requiere el modelo base Inkling-2-Mini (26.4B parámetros totales) para inferencia.
- VRAM estimada para inferencia: no disponible en la información proporcionada.
- GPU recomendadas: no disponible. Por el tamaño del modelo base (26.4B totales, 3.4B activos), se requerirían GPUs de datacenter como A100 o H100 para servir el modelo completo; no se confirma compatibilidad con GPU de consumo.
- Disponible un checkpoint Tinker sampler (`tinker://983d67b8-3248-5256-b874-c9d10e18b9a2:train:0/sampler_weights/smeagol-26b-rl-v28-sampler`) listo para servir sin GPU local.
- Opciones de despliegue: el adaptador es compatible con PEFT; el harness Sliverback es el entorno de ejecución previsto. No se detallan opciones como vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (asistentes de navegador o computer-use especializados en frontend). La model card solo ofrece comparación interna entre el modelo base Inkling-2-Mini y olas anteriores del propio Smeagol-26B, presentada en la sección de benchmarks.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Smeagol-26B (rl-v28) | 26.4B totales / 3.4B activos | no disponible | Apache 2.0 | Hugging Face + Tinker |
| Inkling-2-Mini (base) | 26.4B totales / 3.4B activos | no disponible | Apache 2.0 | Hugging Face |
| Alternativas de la categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; no se garantiza un rendimiento adecuado en otros idiomas.
- No se dispone de información sobre sesgos conocidos, riesgo de alucinación ni limitaciones de contexto más allá de lo indicado.
- El adaptador está diseñado específicamente para el harness Sliverback y el contrato `vitamin.plan.v1`; su uso fuera de ese entorno puede no funcionar según lo previsto.
- La automatización de computer-use con `policy: "autonomous"` debe concederse explícitamente; las barreras de seguridad bloquean cookies, storage no autorizado, `eval` dinámico y exfiltración externa, pero se recomienda validar los planes contra `plan-security` antes de ejecutar acciones en producción.
- El modelo depende de Athelas-26B para el parcheo de bundles en vivo (Plane 2); sin ese componente, esa capacidad puede verse degradada.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los términos del modelo base Inkling-2-Mini y de los componentes auxiliares.
- El checkpoint publicado (`rl-v28`) se actualiza continuamente; conviene fijar una versión concreta y verificar el SHA-256 del adaptador en producción.
- Los benchmarks presentados son internos del harness Sliverback y no son directamente comparables con evaluaciones estándar de la comunidad.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/vitamin-browser/smeagol-26b
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Companion deobfuscator Athelas-26B: https://huggingface.co/Vitamin-Browser/athelas-26b
- Harness Sliverback: https://github.com/Vitamin-Browser/sliverback
- Vitamin Browser: https://github.com/Vitamin-Browser/vitamin
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
