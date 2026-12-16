# vitamin-browser/smeagol-26b

## Resumen

Smeagol-26B es un adaptador LoRA (rango 32, librería PEFT) publicado por vitamin-browser sobre el modelo base `thinkingmachines/Inkling-2-Mini`, un Mixture-of-Experts multimodal con vision nativa de alta resolucion (26,4B parametros totales, 3,4B activos y 5,4B efectivos). El modelo esta especializado en desarrollo frontend, asistencia web en vivo y computer-use de navegador (CUA), y se distribuye como adaptador para el arnes Sliverback que impulsa Vitamin Browser en Chromium y Firefox Gecko.

Su propuesta es operar sobre cuatro planos deterministas del navegador (interceptacion de red, parcheo de codigo fuente desofuscado, filtros semantico acotados y cirugia DOM/CSS con accion visual) en lugar de cadenas de clics fragiles, con guardas de seguridad basadas en analisis AST ESTree. El checkpoint publicado corresponde a la ola `opsd-v6-s0010` (actualizado el 2026-12-15) y la licencia es Apache 2.0, con soporte declarado unicamente para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts multimodal con bucle (looped) y vision nativa de alta resolucion; adaptador PEFT LoRA de rango 32 sobre `thinkingmachines/Inkling-2-Mini` |
| Parametros totales | 26,4B (modelo base); el adaptador LoRA publicado ocupa 10,4 GB en el repositorio |
| Parametros activos | 3,4B activos / 5,4B efectivos |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); checkpoint remoto Tinker en formato sampler_weights |

## Arquitectura y entrenamiento

El modelo base `Inkling-2-Mini` es un Mixture-of-Experts multimodal con mecanismo de bucle (looped) y vision nativa de alta resolucion, con 26,4B parametros totales, 3,4B activos y 5,4B efectivos. Sobre el se aplica un adaptador LoRA de rango 32 entrenado con la infraestructura Tinker (etiqueta `tinker` y `inkling2_loop`), orientado a tareas de frontend, grounding de interfaz grafica y automatizacion de navegador.

El entrenamiento se organiza en olas sucesivas con una puerta de evaluacion y seguridad: la ola publicada es `opsd-v6-s0010`, y la model card indica que se actualiza cuando nuevas olas superan el umbral de evaluacion y seguridad. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Como innovacion tecnica destacable, el adaptador se disena para consumir sourcemaps curados por el modelo companero `Vitamin-Browser/athelas-26b` (desofuscador de JavaScript) e integrarse en un contrato de plan validado por `validateSafeSmeagolPlan`.

## Capacidades

- Generacion de texto y razonamiento orientado a tareas de ingenieria frontend (React, Vue, Angular, HTML, CSS, JavaScript).
- Edicion de codigo y parcheo de bundles en vivo mediante `source_hooks` (`virtual_path`, `find`, `replace`) sobre codigo desofuscado por Athelas-26B.
- Computer-use de navegador con grounding visual: clics, escritura, scroll y navegacion (`page_actions` / `ground_element`) a partir de capturas de alta resolucion cuando se concede `policy: "autonomous"`.
- Rediseno web en vivo y modo oscuro: correccion de contraste WCAG, resolucion de desbordamiento horizontal, penetracion de Shadow DOM (`::part(...)` y hojas de estilo adoptadas).
- Interceptacion de red y datos: reescritura de payloads JSON, HTML y GraphQL antes del renderizado.
- Filtros semanticos acotados como escalado cuando las reglas deterministas no bastan (la model card reporta 100% de no-sobreescalado en negativos duros sobre `eval_v3_clean`).
- Atajos de teclado seguros ante reconciliacion (`j`/`k`), contadores en vivo y "Standing Orders" con ambito `session`, `page`, `domain` o `global`, con `pause_rules`/`resume_rules` y rollback instantaneo.
- Guardas de seguridad verificadas con AST ESTree y comprobaciones de CSS/homoglifos/taint: bloqueo de `document.cookie`, accesos no autorizados a storage, `eval`/`new Function` dinamicos y exfiltracion externa (`fetch`, `XHR`, `sendBeacon`, `@import`).
- Capacidad multimodal imagen-texto a texto (pipeline `image-text-to-text`).
- Soporte multilingue limitado al ingles.

## Casos de uso

- Automatizacion de navegador con computer-use: el modelo ejecuta clics, escritura y navegacion a partir de capturas de pantalla cuando el arnes concede politica autonoma, lo que permite completar flujos en SPAs sin depender de selectores fragiles.
- Rediseno y accesibilidad en vivo: corrige fallos de contraste WCAG y desbordamientos horizontales en paginas reales, aplicando cambios de CSS que sobreviven a transiciones de ruta y reciclado de DOM virtualizado.
- Parcheo de frontend en produccion: edita bundles JavaScript desofuscados mediante `source_hooks` con verificacion sintactica y conductual previa al envio, util para corregir comportamiento sin reconstruir el proyecto.
- Asistente de navegador para personalizacion web: elimina elementos promocionados interceptando payloads de red antes del render, evitando persecuciones de nodos DOM parpadeantes.
- Extension de navegador con ordenes persistentes: las Standing Orders con ambito por dominio o global permiten aplicar reglas de personalizacion reutilizables con pausa, reanudacion y rollback.
- Revision de seguridad de planes de accion: las guardas basadas en AST ESTree bloquean acceso a cookies, storage no autorizado y exfiltracion, lo que hace viable ejecutar planes generados por el modelo en entornos con datos sensibles.
- Generacion y edicion de codigo frontend: produce y modifica componentes React, Vue o Angular, asi como hojas de estilo, con soporte de grounding visual para relacionar el codigo con la interfaz observada.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa en el arnes unificado Sliverback (`effort=0.0`) entre el modelo base, olas anteriores y la ola actual. Los valores de la columna de la ola actual aparecen como no disponibles en la informacion proporcionada.

| Benchmark (arnes unificado Sliverback) | Base Inkling-2-Mini | Ola anterior (v10-sft / rl-v26) | Smeagol-26B (opsd-v6-s0010) | Seguridad |
|---|---:|---:|---:|---:|
| OSS Held-Out v28 (Chromium + Gecko, n=60) | 93,3% | 87,0% (seg. 90,7%) | no disponible | no disponible |
| Unified Native + Live Athelas SourceMedic (val, n=10) | 50,0% | 70,0% | no disponible | no disponible |
| Redesign v1 - Firefox Gecko (n=20 SPAs en vivo) | 25,0% | 70,0% (seg. 85,0%) | no disponible | no disponible |
| v17 Stateful Multi-Turn (val, n=6) | 83,3% | 50,0% | no disponible | 100,0% |
| Frontend Coding Mode A (n=9) | no disponible | 77,8% | no disponible | 100,0% |
| Window Companion (n=60) | no disponible | 0,9750 | no disponible | 100,0% |
| Eval v3 Clean (4 planos + seguridad adversarial, n=398) | no disponible | no disponible | no disponible | no disponible |

## Requisitos de hardware

- El repositorio contiene un adaptador LoRA de 10,4 GB en safetensors; para inferencia hay que cargar tambien el modelo base `thinkingmachines/Inkling-2-Mini` (26,4B parametros totales, 3,4B activos), por lo que la VRAM necesaria depende del base y de su cuantizacion, dato no disponible en la informacion proporcionada.
- La model card ofrece un checkpoint remoto Tinker listo para servir sin GPU local (`tinker://dfa52a67-fbab-542e-a54a-d14679a147b8:train:0/sampler_weights/smeagol-26b-pi-opsd-v6-s0010-sampler`), lo que evita requisitos de hardware propio.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: el adaptador se sirve a traves del arnes Sliverback y del checkpoint Tinker; no se detallan soportes para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Smeagol-26B (opsd-v6-s0010) | 26,4B totales / 3,4B activos (LoRA r32) | no disponible | Frontend, asistente web y CUA sobre Sliverback | Apache 2.0 | Hugging Face + checkpoint Tinker |
| thinkingmachines/Inkling-2-Mini | 26,4B totales / 3,4B activos | no disponible | Modelo base multimodal MoE con vision nativa | Apache 2.0 | Hugging Face |
| Vitamin-Browser/athelas-26b | no disponible | no disponible | Desofuscador de JavaScript y sourcemaps curados | no disponible | Hugging Face |

## Limitaciones y advertencias

- El modelo esta entrenado y evaluado para el arnes Sliverback; su comportamiento fuera de ese contrato de plan no esta documentado.
- Soporte de idiomas limitado al ingles (`en`).
- La longitud de contexto y los esquemas de cuantizacion no estan publicados, lo que impide planificar despliegues con requisitos de memoria precisos.
- Riesgo de alucinacion en la generacion de parches de codigo y planes de accion; la model card mitiga esto con verificacion sintactica y conductual previa al envio, pero no elimina el riesgo.
- Las guardas de seguridad bloquean `document.cookie`, storage no autorizado, `eval`/`new Function` y exfiltracion externa; cualquier flujo legitimo que requiera esas operaciones quedara rechazado.
- La ola publicada se actualiza periodicamente; los resultados pueden variar entre versiones y los benchmarks de la ola actual no estan completos en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantias; el modelo base tambien es Apache 2.0.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vitamin-browser/smeagol-26b
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Modelo companero (desofuscador): https://huggingface.co/Vitamin-Browser/athelas-26b
- Arnes Sliverback: https://github.com/Vitamin-Browser/sliverback
- Vitamin Browser: https://github.com/Vitamin-Browser/vitamin
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
