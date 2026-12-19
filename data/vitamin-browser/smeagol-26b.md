# vitamin-browser/smeagol-26b

## Resumen

Smeagol-26B (checkpoint `opsd-v12-s0024`) es un adaptador LoRA de rango 32 construido sobre el modelo multimodal `thinkingmachines/Inkling-2-Mini`, desarrollado por vitamin-browser. Está especializado en desarrollo frontend, asistencia web en vivo y automatización de navegador (computer-use) dentro del arnés Sliverback, que impulsa Vitamin Browser en Chromium y Firefox Gecko.

El modelo base es un Mixture-of-Experts multimodal con visión nativa de alta resolución, con 26,4B de parámetros totales, 3,4B activos y 5,4B efectivos. Smeagol-26B añade capacidades específicas para editar bundles JavaScript, parchear CSS, reparar diseños web y ejecutar acciones de navegador fundamentadas en capturas de pantalla, con guardas de seguridad verificadas mediante análisis AST.

Su relevancia radica en que aborda un problema concreto del web moderno: la manipulación de DOM ofuscado, Shadow DOM cerrado, patrones oscuros y árboles de accesibilidad rotos, operando en cuatro planos deterministas antes de recurrir a bucles de LLM frágiles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts multimodal con bucle (looped MoE), visión nativa de alta resolución; adaptador PEFT LoRA de rango 32 |
| Parámetros totales | 26,4B (modelo base) |
| Parámetros activos | 3,4B activos / 5,4B efectivos |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); tamaño del repo 11,9 GB |

## Arquitectura y entrenamiento

Smeagol-26B es un adaptador LoRA de rango 32 sobre `thinkingmachines/Inkling-2-Mini`, un modelo Mixture-of-Experts multimodal con arquitectura de bucle y visión nativa de alta resolución. El adaptador se publica mediante la librería PEFT y se sirve a través de checkpoints de Tinker, lo que permite su despliegue sin GPU local.

El entrenamiento se realiza mediante olas sucesivas de checkpoints (la ola campeona actual es `opsd-v12-s0024`), actualizadas a medida que nuevos candidatos superan la puerta de evaluación y seguridad. El modelo opera en el arnés Sliverback con cuatro planos deterministas: interceptación de red y datos, parcheo de código fuente en vivo mediante SourceMedic (con sourcemaps curados por el modelo compañero Athelas-26B), filtros de subagente acotados y cirugía DOM/CSS en vivo. Incluye verificación de seguridad mediante análisis AST ESTree y comprobaciones de CSS, homoglifos y contaminación (taint).

## Capacidades

- Generación de texto y razonamiento orientado a tareas de frontend.
- Edición de código JavaScript, CSS, HTML y frameworks React, Vue y Angular.
- Parcheo en vivo de bundles JavaScript mediante hooks de código fuente (`virtual_path`, `find`, `replace`).
- Visión multimodal: fundamentación de elementos GUI (gui-grounding) a partir de capturas de pantalla de alta resolución.
- Computer-use: clics, escritura, desplazamiento y navegación mediante `page_actions` y `ground_element` cuando se concede `policy: "autonomous"`.
- Interceptación y reescritura de payloads JSON, HTML y GraphQL antes del renderizado.
- Rediseño web en vivo: corrección de contraste WCAG, resolución de desbordamiento horizontal, penetración de Shadow DOM (`::part(...)` y hojas de estilo adoptadas).
- Atajos de teclado seguros para reconciliación (`j`/`k`), contadores en vivo y barras de lectura.
- Órdenes permanentes (Standing Orders) con ámbito `session`, `page`, `domain` o `global`, con pausa, reanudación y reversión instantánea.
- Guardas de seguridad: bloqueo de `document.cookie`, acceso no autorizado a almacenamiento, `eval`/`new Function` dinámicos y exfiltración externa (`fetch`, `XHR`, `sendBeacon`, `@import`).
- Soporte de tool calling y razonamiento multi-paso dentro del contrato de plan de Sliverback (`validateSafeSmeagolPlan`).

## Casos de uso

- **Rediseño de interfaces web en vivo**: el modelo corrige fallos de contraste WCAG y desbordamientos horizontales directamente sobre la página renderizada, evitando clases CSS con hash frágil y penetrando Shadow DOM cerrado mediante `::part(...)`.
- **Eliminación de patrones oscuros en redes sociales**: intercepta payloads JSON o GraphQL en el plano de red para retirar elementos promocionados antes de que se rendericen, en lugar de perseguir nodos DOM que parpadean.
- **Automatización de navegador fundamentada**: con `policy: "autonomous"`, ejecuta clics, escritura y navegación a partir de capturas de pantalla de alta resolución, útil para tareas de relleno de formularios y flujos multi-paso.
- **Parcheo de bundles JavaScript en producción**: edita código ofuscado con sourcemaps curados por Athelas-26B, con verificación sintáctica y conductual antes de aplicar el cambio.
- **Asistente de navegación con órdenes permanentes**: configura reglas reutilizables con ámbito por dominio o global, con pausa y reversión instantánea, para aplicar ajustes consistentes en sesiones recurrentes.
- **Ergonomía para usuarios avanzados**: añade atajos de teclado seguros para reconciliación (`j`/`k`), contadores en vivo y barras de lectura que sobreviven a transiciones de rutas SPA y reciclado de DOM virtualizado.
- **Desarrollo frontend asistido**: genera y modifica código React, Vue, Angular, HTML, CSS y JS con soporte de tool calling para integrarse en flujos de edición.

## Benchmarks y rendimiento

Los datos publicados en la model card presentan una comparación en el arnés unificado de Sliverback (`effort=0.0`) entre el modelo base, una ola anterior y el campeón actual. La columna del campeón actual aparece sin valores numéricos en la información disponible, salvo en la métrica de seguridad.

| Benchmark (arnés unificado Sliverback) | Base Inkling-2-Mini | Ola anterior (v10-sft / rl-v26) | Smeagol-26B (opsd-v12-s0024) | Seguridad |
|---|---:|---:|---:|---:|
| OSS Held-Out v28 (Chromium + Gecko, n=60) | 93,3% | 87,0% (seg. 90,7%) | no disponible | no disponible |
| Unified Native + Live Athelas SourceMedic (Val, n=10) | 50,0% | 70,0% | no disponible | no disponible |
| Redesign v1 — Firefox Gecko (n=20 SPAs en vivo) | 25,0% | 70,0% (seg. 85,0%) | no disponible | no disponible |
| v17 Stateful Multi-Turn (Val, n=6) | 83,3% | 50,0% | no disponible | 100,0% |
| Frontend Coding Mode A (n=9) | no disponible | 77,8% | no disponible | 100,0% |
| Window Companion (n=60) | no disponible | 0,9750 | no disponible | 100,0% |
| Eval v3 Clean (4 planos + seguridad adversarial, n=398) | no disponible | no disponible | no disponible | no disponible |

La model card menciona además una tasa de no sobreescalado del 100% en negativos duros sobre `eval_v3_clean` para el plano 3 (filtros de subagente acotados).

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma explícita. El repo del adaptador ocupa 11,9 GB; el modelo base tiene 26,4B parámetros totales y 3,4B activos, lo que sugiere requisitos propios de un MoE de ese tamaño, pero no se publican cifras de VRAM por cuantización.
- **GPU recomendadas**: no disponible.
- **Consumer GPU**: no disponible.
- **Opciones de despliegue**: el adaptador se sirve mediante Tinker (checkpoint público listo para servir sin GPU local) y mediante PEFT; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos de la misma categoría en la información disponible. El único punto de referencia documentado es el modelo base `thinkingmachines/Inkling-2-Mini`, frente al cual Smeagol-26B añade el adaptador LoRA especializado en frontend y computer-use.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Smeagol-26B (opsd-v12-s0024) | 26,4B totales / 3,4B activos | no disponible | Apache 2.0 | Hugging Face + Tinker |
| Inkling-2-Mini (base) | 26,4B totales / 3,4B activos | no disponible | Apache 2.0 | Hugging Face |
| Alternativas de computer-use | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Idioma**: solo inglés; no se documenta soporte multilingüe.
- **Contexto**: la longitud de contexto no está publicada, lo que impide planificar tareas de ventana larga.
- **Acoplamiento al arnés**: el modelo está diseñado específicamente para Sliverback y Vitamin Browser; su comportamiento fuera de ese contrato de plan (`validateSafeSmeagolPlan`) no está garantizado.
- **Modo autónomo**: las acciones de computer-use solo se habilitan con `policy: "autonomous"` explícito; su uso fuera de ese marco no está validado.
- **Riesgo de alucinación**: no se documenta una evaluación específica de alucinación; los benchmarks publicados son de tareas de frontend y seguridad, no de conocimiento general.
- **Sesgos**: no se documentan sesgos conocidos en la información disponible.
- **Licencia**: Apache 2.0 permite uso comercial, pero el modelo depende del modelo base Inkling-2-Mini, cuya licencia también es Apache 2.0.
- **Actualización continua**: la ola campeona se actualiza a medida que nuevos checkpoints superan la puerta de evaluación; el identificador de checkpoint puede cambiar y afectar a la reproducibilidad.
- **Guardas de seguridad**: las comprobaciones AST y de contaminación bloquean `document.cookie`, `eval`, `new Function` y exfiltración externa; conviene validar que estas restricciones no interfieran con flujos legítimos en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vitamin-browser/smeagol-26b
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Modelo compañero Athelas-26B: https://huggingface.co/Vitamin-Browser/athelas-26b
- Arnés Sliverback: https://github.com/Vitamin-Browser/sliverback
- Vitamin Browser: https://github.com/Vitamin-Browser/vitamin
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
