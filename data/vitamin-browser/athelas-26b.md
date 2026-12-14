# vitamin-browser/athelas-26b

## Resumen

Athelas-26B es un adaptador LoRA de rango 32 especializado en desofuscación de JavaScript y recuperación de source maps, desarrollado por vitamin-browser como componente del proyecto SourceMedic. Se construye sobre el modelo base `thinkingmachines/Inkling-2-Mini`, un Mixture-of-Experts multimodal con 26,4B parámetros totales, 3,4B activos y 5,4B efectivos, con visión nativa para capturas de pantalla. El adaptador recupera nombres idiomáticos de variables, funciones, clases y propiedades ofuscadas a partir de código JavaScript minificado, empaquetado, dividido en chunks u ofuscado, preservando equivalencia AST exacta para emitir source maps v3 verificados.

El modelo resuelve un problema concreto de ingeniería inversa y auditoría de código: reconstruir la legibilidad de aplicaciones web en producción sin alterar su comportamiento en tiempo de ejecución. Frente a alternativas genéricas, Athelas-26B está entrenado específicamente para el pipeline de SourceMedic y demuestra paridad de comportamiento en Chromium headless sobre aplicaciones reales.

Es relevante porque combina un adaptador pequeño (8,9 GB de repo) con un modelo base multimodal capaz de razonar sobre capturas y código, y porque se publica bajo licencia Apache 2.0 con un checkpoint servible en Tinker sin necesidad de GPU local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 32) sobre Mixture-of-Experts multimodal con bucle (looped MoE) |
| Parametros totales | 26,4B (modelo base); adaptador LoRA de rango 32 |
| Parametros activos | 3,4B activos; 5,4B efectivos |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `thinkingmachines/Inkling-2-Mini`, descrito por el autor como un Mixture-of-Experts multimodal con bucle («looped multimodal Mixture-of-Experts») y visión nativa para capturas de pantalla, con 26,4B parámetros totales, 3,4B activos y 5,4B efectivos. El adaptador es un LoRA de rango 32 entrenado con la infraestructura Tinker de Thinking Machines. La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset, pero sí describe que el entrenamiento se orienta a recuperar nombres idiomáticos en variables, funciones, clases y propiedades mangled, preservando la equivalencia AST para la emisión de source maps v3.

La innovación principal no está en la arquitectura del adaptador, sino en el pipeline de evaluación y verificación: SourceMedic ejecuta el modelo con `--no-default-index`, `cluster_mode="auto"` y `effort=0.0`, y valida los resultados mediante paridad de comportamiento en Chromium headless y paridad de carga en tiempo de ejecución. La model card menciona además un modo opcional de razonamiento híbrido inspeccionable activable con `--effort 0.5`. No se especifican detalles sobre RLHF, DPO ni composición del dataset de entrenamiento.

## Capacidades

- Desofuscación de JavaScript: recuperación de nombres de variables, funciones, clases y propiedades mangled en código minificado, empaquetado, code-split u ofuscado.
- Recuperación de source maps: emisión de source maps v3 válidos con equivalencia AST exacta y paridad de comportamiento en Chromium headless.
- Razonamiento sobre código y capturas: el modelo base es multimodal (image-text-to-text) con visión nativa, lo que permite analizar capturas junto al código.
- Razonamiento multi-paso: el modo `--effort 0.5` habilita una cadena de pensamiento híbrida inspeccionable.
- Soporte de tool calling: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas a inglés (`en`).
- Capacidad especial: integración directa con el pipeline SourceMedic y despliegue remoto vía Tinker sin GPU local.

## Casos de uso

- Auditoría de seguridad de aplicaciones web en producción: el modelo reconstruye nombres legibles de código minificado para facilitar la revisión manual de lógica sensible, manteniendo paridad de comportamiento verificada en Chromium headless.
- Generación de source maps para depuración en producción: a partir de bundles minificados de Vite, Rollup o Webpack 5, el modelo emite source maps v3 válidos (100% en los conjuntos evaluados) que permiten depurar stack traces reales.
- Análisis de dependencias de terceros: al recuperar nombres de propiedades mangled (propF1 de 39,6% en Wide Bench), facilita identificar APIs internas y superficies de ataque en librerías ofuscadas.
- Ingeniería inversa de SPAs con ofuscadores agresivos: perfiles como `javascript-obfuscator` y `js-confuser` se cubren en el Wide Bench con 14 perfiles de minificador, bundler y ofuscador.
- Integración en pipelines de CI/CD de auditoría: el modelo se sirve vía SourceMedic con backend Tinker, lo que permite incorporar la desofuscación como paso automatizado sin aprovisionar GPUs.
- Formación y documentación técnica: reconstruir código legible de aplicaciones educativas o demos minificadas para explicar su funcionamiento con nombres significativos.
- Análisis forense de código malicioso ofuscado: la combinación de paridad de carga en runtime y renombrado de bindings permite estudiar comportamiento sin ejecutar el código original sin control.

## Benchmarks y rendimiento

Resultados publicados en la model card (evaluación end-to-end con SourceMedic):

| Metrica | Athelas-26B | Release anterior |
|---|---:|---:|
| Source maps validos estrictos (51 assets) | 51/51 (100,0%) | 51/51 (100,0%) |
| Paridad Chromium headless | 32/32 (100,0%) | 32/32 (100,0%) |
| Paridad de carga runtime | 51/51 (100,0%) | 51/51 (100,0%) |
| Bindings renombrados | 95,1% (+6,3 pts) | 88,5% |
| vF1 verificado | 54,2% (+4,4 pts) | 46,3% |
| softF1 | 56,6% (+4,3 pts) | 48,9% |
| Coincidencia exacta de identificador | 40,5% (+2,3 pts) | 34,4% |
| propF1 (mangled) | 28,9% | 28,9% |
| SPAs de produccion reales | 53,1% vF1 (+6,2 pts) | 46,9% vF1 |

Wide Bench (42 assets, 2.589 bindings):

| Metrica | Athelas-26B | Base Inkling-2-Mini | opencode (base) | pi (base) |
|---|---:|---:|---:|---:|
| Mapa valido byte-exacto | 42/42 (100,0%) | 42/42 (100,0%) | 36/42 (85,7%) | 30/42 (71,4%) |
| vF1 | 55,8% (+9,2 pts) | 46,0% | 17,9% | 17,3% |
| Coincidencia exacta | 45,6% (+12,5 pts) | 32,3% | 10,4% | 10,8% |
| propF1 | 39,6% (+3,0 pts) | 31,3% | 0,0% | 0,0% |
| Bindings renombrados | 96,0% | 93,7% | 48,4% | 40,6% |
| Turnos de reparacion | 66 (2,5× menos) | 164 | — | — |
| Tiempo medio por asset | 22,4 s (3,1× mas rapido) | 68,8 s | 144,9 s | 71,1 s |

Splits estrictamente no vistos: `v0` (17 apps) 52,7% vF1 y 40,8% propF1; `dev-unseen` (13 apps) 31,0% vF1 y 28,1% propF1 en `closure_advanced`. Paridad end-to-end en 24 apps: 24/24 (100,0%) sin errores de runtime.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repo ocupa 8,9 GB (adaptador PEFT sobre modelo base); el modelo base de 26,4B requiere cuantización para caber en GPUs de consumo.
- GPU recomendadas: no especificadas en la información proporcionada; el modelo base MoE de 26,4B con 3,4B activos es compatible con GPUs de centro de datos tipo A100/H100 en precisión completa.
- GPU de consumo: no disponible; con cuantización de 4 bits podría caber en GPUs de 24 GB, pero no se confirma en la model card.
- Despliegue: opción recomendada Tinker (sin GPU local, requiere `TINKER_API_KEY`), o despliegue propio con el adaptador PEFT sobre el modelo base. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 22,4 s de media por asset en Wide Bench (3,1× más rápido que el base), 66 turnos de reparación frente a 164 del base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | vF1 (Wide Bench) | Licencia | Disponibilidad |
|---|---|---|---:|---|---|
| Athelas-26B | 26,4B (3,4B activos) | no disponible | 55,8% | Apache 2.0 | Hugging Face + Tinker |
| Inkling-2-Mini (base) | 26,4B (3,4B activos) | no disponible | 46,0% | Apache 2.0 | Hugging Face |
| opencode (base, tooled) | no disponible | no disponible | 17,9% | no disponible | no disponible |
| pi (base, tooled) | no disponible | no disponible | 17,3% | no disponible | no disponible |

La comparativa se limita a los sistemas evaluados en la propia model card; no se dispone de datos de otros modelos de desofuscación comparables.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de inglés (`en`); el código JavaScript es neutro, pero la documentación y los mensajes generados estarán en inglés.
- Rendimiento limitado en propiedades mangled: propF1 de 28,9% en Bench-v2 y 39,6% en Wide Bench, muy por debajo del rendimiento en bindings generales (95-96% renombrados).
- Dependencia del pipeline: los resultados publicados se obtienen con SourceMedic y su verificación AST; el uso fuera de ese pipeline no está validado.
- Riesgo de alucinación: al generar nombres de identificadores, el modelo puede producir nombres plausibles pero incorrectos; la verificación de equivalencia AST y la paridad de runtime son necesarias antes de confiar en los source maps.
- Especificaciones incompletas: no se publican longitud de contexto, cuantizaciones soportadas ni detalles del dataset de entrenamiento, lo que dificulta estimar el comportamiento fuera de los dominios evaluados.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base `Inkling-2-Mini` debe verificarse por separado (también Apache 2.0 según la model card).
- Madurez: 86 descargas y 1 like en el momento de la consulta; proyecto reciente (diciembre de 2026) con un único release previo.

## Enlaces

- Hugging Face: https://huggingface.co/vitamin-browser/athelas-26b
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio SourceMedic: https://github.com/Vitamin-Browser/sourcemedic
- Tinker (Thinking Machines): https://thinkingmachines.ai/tinker/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
