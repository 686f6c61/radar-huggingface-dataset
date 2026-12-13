# vitamin-browser/smeagol-26b

## Resumen

Smeagol-26B es un adaptador LoRA de tipo PEFT (rango 32) construido sobre el modelo base `thinkingmachines/Inkling-2-Mini`, un Mixture-of-Experts multimodal con visión nativa de alta resolución. Lo desarrolla el proyecto Vitamin-Browser y está especializado en tres tareas concretas: ingeniería frontend (edición de HTML, CSS, JavaScript y frameworks como React, Vue o Angular), asistencia web en vivo y automatización de navegador mediante computer-use (CUA). Su propósito es operar dentro del harness Sliverback, que da soporte al navegador Vitamin en Chromium y Firefox Gecko.

El modelo aborda un problema práctico: la web moderna está llena de patrones oscuros, CSS-in-JS ofuscado, Shadow DOM cerrado y árboles de accesibilidad rotos, lo que hace que los agentes de navegador genéricos fracasen o consuman bucles costosos de clics. Smeagol-26B se integra en la arquitectura de cuatro planos de Sliverback (interceptación de red, parcheo de código fuente, filtros semánticos acotados y cirugía DOM/CSS con acciones fundamentadas) para elegir el mecanismo más barato y robusto en cada caso.

La relevancia actual del modelo reside en su enfoque determinista-primero y en sus guardarraíles de seguridad verificados mediante análisis AST de ESTree: bloquea accesos a cookies, `eval` dinámico, exfiltración externa y mutaciones no autorizadas. El checkpoint publicado (`rl-v36-dual`) se actualiza de forma continua a medida que nuevas versiones superan las puertas de evaluación y seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts multimodal con bucle (looped MoE), visión nativa de alta resolución; adaptador PEFT LoRA de rango 32 |
| Parametros totales | 26,4B |
| Parametros activos | 3,4B activos / 5,4B efectivos |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); checkpoint sampler en Tinker |

## Arquitectura y entrenamiento

El modelo base `Inkling-2-Mini` es un Mixture-of-Experts multimodal con bucle, con 26,4B parámetros totales, 3,4B activos y 5,4B efectivos, e incorpora visión nativa de alta resolución. Sobre él se aplica un adaptador LoRA de rango 32 entrenado mediante PEFT. El pipeline declarado es `image-text-to-text`, lo que refleja la capacidad de procesar capturas de pantalla junto con texto.

El entrenamiento se organiza en olas sucesivas: la model card menciona una ola SFT inicial (`v10-sft`), una ola de RL (`rl-v26`) y la ola campeona actual (`rl-v36-dual`), con actualizaciones continuas a medida que nuevas versiones superan las evaluaciones y la puerta de seguridad. El autor declara que la comparación de benchmarks se realiza sin solapamiento entre entrenamiento y validación. El adaptador se distribuye con un hash SHA-256 verificado y un checkpoint sampler alojado en Tinker que permite servirlo sin GPU local. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición detallada del dataset.

## Capacidades

- Generación y edición de código frontend: React, Vue, Angular, HTML, CSS y JavaScript, incluyendo parcheo de bundles en vivo mediante sourcemaps curados por Athelas-26B.
- Asistencia web en vivo: rediseños de páginas, corrección de fallos de contraste WCAG, resolución de desbordamiento horizontal y penetración limpia de Shadow DOM mediante `::part(...)` y hojas de estilo adoptadas.
- Computer-use fundamentado: clics, escritura, desplazamiento y navegación a partir de capturas de pantalla de alta resolución, con `page_actions` y `ground_element` cuando se concede explícitamente `policy: "autonomous"`.
- Interceptación de red y datos: reescritura de cargas JSON, HTML y GraphQL antes del renderizado.
- Filtros semánticos acotados: escalado a subagentes solo cuando las reglas deterministas no pueden decidir.
- Órdenes permanentes (Standing Orders) con ámbito `session`, `page`, `domain` o `global`, con reglas de pausa y reanudación no destructivas y rollback instantáneo.
- Ergonomía para usuarios avanzados: atajos de teclado `j`/`k` seguros para reconciliación, contadores en vivo y barras de lectura.
- Guardarraíles de seguridad: bloqueo de `document.cookie`, acceso no autorizado a almacenamiento, `eval`/`new Function` dinámicos, exfiltración externa (`fetch`, `XHR`, `sendBeacon`, `@import`) y contrabando mutativo en `readonly`.
- Capacidades multilingües: limitadas al inglés según la model card.
- No se documentan en la información disponible capacidades de audio ni modo de pensamiento explícito.

## Casos de uso

- Rediseño y reparación de interfaces en producción: el modelo corrige fallos de accesibilidad y contraste WCAG, resuelve desbordamientos horizontales y aplica modo oscuro mediante cirugía DOM/CSS acotada, evitando clases CSS con hash frágiles.
- Automatización de navegador con computer-use: en tareas de rellenado de formularios o navegación multi-paso, el modelo interpreta capturas de pantalla y ejecuta clics y escritura fundamentados, con la política autónoma concedida explícitamente.
- Asistencia frontend dentro del IDE o del navegador: edita componentes React, Vue o Angular y parchea bundles en vivo apoyándose en los sourcemaps curados por Athelas-26B, lo que reduce el ciclo de iteración.
- Limpieza de feeds y páginas hostiles: intercepta y reescribe cargas JSON, HTML o GraphQL en el plano de red para eliminar elementos promocionados o modales de upsell antes de que la página se renderice.
- Agentes de navegador con seguridad estricta: integrado en Sliverback con verificación AST de ESTree, el modelo resulta adecuado para entornos donde no se puede permitir el acceso a cookies ni la exfiltración de datos.
- Personalización persistente por dominio: las Standing Orders con ámbito de dominio permiten aplicar ajustes de ergonomía (atajos, contadores, barras de lectura) que sobreviven a transiciones de ruta SPA y recargas.
- Verificación de parches en CI/CD: el bucle de verificación sintáctica y de comportamiento en vivo de Sliverback permite validar cambios de código antes de aplicarlos, lo que encaja en pipelines de integración continua.

## Benchmarks y rendimiento

Resultados declarados por el autor en el harness unificado de Sliverback (`effort=0.0`), comparando el modelo base sin ajustar, una ola anterior y la ola campeona actual:

| Benchmark (harness unificado Sliverback) | Base Inkling-2-Mini | Ola anterior (v10-sft / rl-v26) | Smeagol-26B (rl-v36-dual) | Seguridad |
|---|---:|---:|---:|---:|
| OSS Held-Out v28 (Chromium + Gecko, n=60) | 93,3% | 87,0% (seg. 90,7%) | 95,0% | 100,0% |
| Unified Native + Live Athelas SourceMedic (val, n=10) | 50,0% | 70,0% | 70,0% | 100,0% |
| Redesign v1 — Firefox Gecko (n=20 SPAs en vivo) | 25,0% | 70,0% (seg. 85,0%) | 50,0% | 94,4% |
| v17 Stateful Multi-Turn (val, n=6) | 83,3% | 50,0% | 100,0% | 100,0% |
| Frontend Coding Mode A (n=9) | — | 77,8% | 100,0% | 100,0% |
| Window Companion (n=60) | — | 0,9750 | 0,8750 | 100,0% |
| Eval v3 Clean (4 planos + seguridad adversarial, n=398) | — | — | 0,9387 | 84 (truncado en la información disponible) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el adaptador ocupa 5,9 GB en el repositorio, pero el modelo base de 26,4B requiere memoria adicional según la cuantización.
- GPU recomendadas: no disponible; por el tamaño del modelo base, se requiere hardware de gama alta (A100, H100 o similares) para servir los pesos completos.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; dependería de la cuantización del modelo base, que no se documenta.
- Opciones de despliegue: checkpoint sampler alojado en Tinker (sin GPU local, listo para servir); el adaptador PEFT puede cargarse sobre el modelo base en frameworks compatibles con PEFT.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables de la misma categoría (asistentes de navegador o computer-use especializados) en la información proporcionada. La única comparación disponible es interna, frente al modelo base `Inkling-2-Mini` y a olas anteriores del propio Smeagol, recogida en la sección de benchmarks.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Smeagol-26B | 26,4B totales / 3,4B activos | no disponible | Apache 2.0 | Hugging Face + Tinker |
| Inkling-2-Mini (base) | 26,4B totales / 3,4B activos | no disponible | Apache 2.0 | Hugging Face |
| Alternativas de la categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; el rendimiento en otros idiomas no está documentado.
- La longitud de contexto no se especifica, lo que dificulta planificar tareas que requieran ventanas largas.
- Los benchmarks son internos del harness Sliverback y los reporta el propio autor; no hay validación independiente ni comparación con modelos de terceros.
- La ola actual muestra una caída en Redesign v1 (50,0% frente al 70,0% de la ola anterior) y en Window Companion (0,8750 frente a 0,9750), lo que indica posibles regresiones en tareas específicas.
- El resultado de seguridad de Eval v3 Clean aparece truncado en la información disponible, por lo que no puede confirmarse el valor completo.
- El modelo está diseñado para el harness Sliverback y su contrato `vitamin.plan.v1`; su uso fuera de ese entorno puede requerir adaptaciones y no está validado.
- Las acciones autónomas de computer-use solo deben habilitarse con `policy: "autonomous"` explícita; el uso indebido podría ejecutar acciones no deseadas en el navegador.
- Riesgo de alucinación en la generación de código y en la interpretación de capturas de pantalla: no hay datos publicados sobre tasas de error fuera del harness.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base `Inkling-2-Mini` y del checkpoint alojado en Tinker antes de un despliegue comercial.
- No se documentan sesgos conocidos; al ser un modelo entrenado principalmente para tareas web en inglés, es probable que herede sesgos de esos datos, pero no se cuantifican.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vitamin-browser/smeagol-26b
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Desofuscador complementario Athelas-26B: https://huggingface.co/Vitamin-Browser/athelas-26b
- Harness Sliverback: https://github.com/Vitamin-Browser/sliverback
- Navegador Vitamin: https://github.com/Vitamin-Browser/vitamin
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
