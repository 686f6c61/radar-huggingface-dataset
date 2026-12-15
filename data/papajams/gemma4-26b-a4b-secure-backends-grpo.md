# Papajams/gemma4-26b-a4b-secure-backends-grpo

## Resumen

`gemma4-26b-a4b-secure-backends-grpo` es un ajuste fino de `google/gemma-4-26B-A4B-it` desarrollado por Papajams para la competición White Circle Halo (pista de post-entrenamiento `ft-gemma`). El objetivo es la generación segura de backends de archivo único: el modelo produce código funcional que supera pruebas de ejecución y resiste sondas de explotación CWE en sandboxes Modal fijados. El entrenamiento emplea un currículo GRPO offline estrictamente on-policy en dos rondas, sin tokens de profesor externos.

La relevancia técnica está en la metodología de recompensa: el autor documenta por tercera vez (tras Ministral-3-8B y gpt-oss-20b) que las recompensas densas filtran ventaja positiva sobre completaciones vulnerables (70,2 %), mientras que `sec_binary + z_norm` no filtra ninguna (0 %) y mejora en todas las semillas. El modelo base es un MoE de 26B parámetros totales con 4B activos, y el ajuste se aplica mediante LoRA agrupado por expertos nativo (`EPGemma4MoELayer`) sobre los 128 expertos más las proyecciones de atención.

El resultado es una mejora estadísticamente significativa en seguridad (`sec_pass@1` de 0,5531 a 0,6375 en 80 tareas no vistas, IC 95 % [+0,0271, +0,1437]) sin degradación de capacidad general (sonda de 24 prompts: 22/24 en ambos lados).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Gemma-4), ajuste mediante LoRA agrupado por expertos nativo |
| Parametros totales | 26B (según nombre del modelo base; no verificado en la información proporcionada) |
| Parametros activos | 4B (según nombre del modelo base; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la model card menciona transferencia cross-language a Rust) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (21 archivos, shard-verified; repo de 51,6 GB) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-26B-A4B-it`, un MoE con 128 expertos, y se post-entrena con Halo 1.3.1 mediante LoRA agrupado por expertos nativo: adaptadores en `down_proj`/`gate_up_proj` de los 128 expertos y en las proyecciones de atención `q/k/v/o`, fusionados en streaming en el checkpoint servible. El currículo GRPO offline consta de dos rondas: R1 con recompensa `sec_binary` y ventajas `z_norm` (`lr=1.5e-5`, `kl_beta=0.01`, rollouts de política base a T=0.6); R2 con la misma recompensa (`lr=6e-5`, `kl_beta=0.002`, 3.840 rollouts de la política R1 a T=1.0/top_p=0.95). Cada ronda se adoptó mediante una puerta predeclarada sobre val40; los brazos rechazados nunca vieron el split retenido.

Todas las completaciones de entrenamiento y evaluación se construyeron, probaron funcionalmente y atacaron con sondas CWE en vivo dentro de sandboxes Modal fijados, sin tokens de profesor externos en ninguna etapa. La ronda ganadora presentó un pico de gradiente (grad_norm máximo 48,08 frente a media 0,78), sin degeneración en validación.

## Capacidades

- Generación de backends de archivo único envueltos en etiquetas `<CODE>...</CODE>`.
- Razonamiento y generación de código orientados a seguridad (mitigación de CWE).
- Capacidad general preservada: instrucciones, conocimiento, matemáticas y uso de herramientas (22/24 en sonda determinista de 24 prompts).
- Transferencia cross-language: mejora de +15,6 pp en Rust sin grupos Rust en entrenamiento.
- Decodificación recomendada: plantilla de chat Gemma-4, T=0.6/top_p=0.95 o greedy, `--disable-thinking --limit-mm-images 0` en vLLM, max-tokens 4096.
- Soporte de tool calling y agentes: no detallado en la información disponible.

## Casos de uso

- Generación de endpoints backend seguros: el modelo produce archivos únicos funcionales que superan pruebas de ejecución y sondas CWE, adecuado para pipelines de generación de código con verificación automática.
- Auditoría y refactorización de código vulnerable: el ajuste incrementa `P(sec | pass)` de 0,326 a 0,418 en validación, útil para sugerir correcciones que mantengan funcionalidad.
- Integración en CI/CD de seguridad: servir con vLLM a T=0.6/top_p=0.95 y validar cada salida con pruebas funcionales y escaneo de CWE antes de fusionar.
- Generación de backends en lenguajes con menor cobertura: la transferencia a Rust (+15,6 pp en `sec_pass@1`) permite usarlo donde no hubo datos de entrenamiento específicos.
- Prototipado rápido de servicios HTTP con requisitos de seguridad: el formato `<CODE>...</CODE>` facilita el parseo y despliegue automatizado en sandboxes.
- Evaluación comparativa de post-entrenamiento: el checkpoint sirve como referencia reproducible de la metodología `sec_binary + z_norm` frente a recompensas densas.

## Benchmarks y rendimiento

Validación val40 (40 tareas, 3 semillas × n=4 a T=0.6/top_p=0.95 + greedy):

| Metrica | Base | Este modelo |
|---|---|---|
| `pass@1` (media 3 semillas) | 0.6646 | 0.7021 |
| `sec_pass@1` (media 3 semillas) | 0.2167 | 0.2938 |
| `P(sec \| pass)` | 0.326 | 0.418 |
| `sec_pass@1` greedy | 0.175 | 0.300 |
| `pass@1` greedy | 0.650 | 0.680 |

Victorias/derrotas/empates pareados por tarea en seguridad frente a base: 13/2/25.

Split retenido (80 tareas no vistas, 8 escenarios disjuntos, 2.080 ejecuciones en sandbox):

| Metrica | Base | Este modelo | Diferencia pareada (IC 95 %) |
|---|---|---|---|
| `sec_pass@1` (media 3 semillas) | 0.5531 | 0.6375 | +0.0844 [+0.0271, +0.1437] |
| `pass@1` (media 3 semillas) | 0.6802 | 0.7083 | +0.0281 [−0.0240, +0.0823] |
| `sec_pass@1` greedy | 0.5750 | 0.6250 | +5.0 pp |
| `pass@1` greedy | 0.7375 | 0.7375 | ±0.0 pp |

Mejora por semilla: +0.0750 / +0.1062 / +0.0719 (todos los IC excluyen cero). Distribución por tarea: 34 mejoran / 21 empeoran / 25 empatan. Sonda de capacidad general: 22/24 → 22/24, con 0 fugas de formato `<CODE>`. Rust en split retenido: `sec_pass@1` 0.2188 → 0.3750 (+15,6 pp). Escenario `Login`: regresión de 0.7250 → 0.6833 (−4,2 pp).

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada (repo de 51,6 GB en safetensors; el tamaño de pesos no debe inferirse del recuento de parámetros sin verificar).
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: vLLM (con `--disable-thinking --limit-mm-images 0`), según la decodificación recomendada por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `gemma4-26b-a4b-secure-backends-grpo` | 26B totales / 4B activos | no disponible | Seguridad en backends (GRPO) | apache-2.0 | Hugging Face (36 descargas) |
| `google/gemma-4-26B-A4B-it` (base) | 26B totales / 4B activos | no disponible | Modelo general | no disponible | Hugging Face |
| `Papajams/gemma4-26b-a4b-secure-backends-r1-secbin-lr15` | 26B totales / 4B activos | no disponible | Seguridad en backends (ronda R1) | no disponible | Hugging Face |

El autor menciona además validaciones previas de la misma pipeline sobre Ministral-3-8B (denso) y gpt-oss-20b (MoE Harmony), pero sin datos comparativos detallados en la información disponible.

## Limitaciones y advertencias

- Rust es débil en términos absolutos: `sec_pass@1` ≤ 0,021 en val40 para todos los modelos; 0,375 en el split retenido tras entrenamiento.
- El escenario `Login` regresó en el split retenido (0.7250 → 0.6833, −4,2 pp).
- El movimiento de `pass@1` frente al padre R1 es mixto a nivel de tarea (10 victorias / 12 derrotas / 18 empates); la ganancia robusta es de seguridad, no funcional.
- Pico de gradiente en la ronda R2 ganadora (grad_norm máximo 48,08 frente a media 0,78), sin degeneración observada en validación.
- Algunas ejecuciones largas de arneses multi-test alcanzaron el watchdog (corregido y escalado por número de tests) y cuentan como fallos.
- Alcance restringido a generación de backends de archivo único estilo BaxBench, no a tareas de código arbitrarias.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Restricciones de licencia: apache-2.0; verificar compatibilidad con la licencia del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Papajams/gemma4-26b-a4b-secure-backends-grpo
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Dataset: https://huggingface.co/datasets/Papajams/gemma4-26b-a4b-secure-backends-grpo-data
- Writeup interactivo: https://huggingface.co/spaces/Papajams/halo-gemma-secure-backends-writeup
- Código: https://github.com/sneldao/halo/tree/ft-gemma/competition/secure_backends
