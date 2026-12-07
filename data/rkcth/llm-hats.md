# rkcth/LLM-Hats

## Resumen

LLM-Hats es un repositorio de vectores de control (control vectors) empaquetados en ficheros `.hats` v1.0, desarrollado por el usuario rkcth. No es un modelo de lenguaje en sí, sino un conjunto de artefactos de steering de activaciones y representación (activation steering, representation engineering) que se aplican sobre modelos base existentes para modificar su comportamiento en tiempo de inferencia sin reentrenamiento. El repositorio incluye bundles específicos para distintos modelos (Qwen3.8, Qwen4, Gemma 4, Ripple-65B) y un router automático que selecciona el vector adecuado según el prompt.

La innovación principal es el formato HATS (Hidden-State Adaptive Trajectory Steering): un único fichero binario de 2-9 MB que agrupa pesos del router, vectores expertos, un subespacio OOD de rango 32 y políticas de ejecución, verificado por SHA-256. Esto elimina la necesidad de gestionar sidecars JSON/GGUF emparejados y permite aplicar el vector correcto de forma condicional, desactivándose cuando el prompt no requiere intervención. El objetivo declarado es mejorar precisión en matemáticas y código, eliminar bucles de razonamiento descontrolados y afinar la prosa, sin VRAM adicional ni pérdida de velocidad.

El repositorio tiene 1531 descargas y 1 like, con licencia compuesta apache-2.0-and-swift-open-v1. La librería indicada es MLX, orientada a Apple Silicon, aunque también se menciona un runtime Radiance Omni con soporte CUDA. El tamaño total del repo es de 0,1 GB y los pesos safetensors suman 2.334.722 parámetros, coherente con la naturaleza ligera de los vectores de control frente a un modelo completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vectores de control sobre modelos transformer (activation steering / representation engineering); no es un modelo base |
| Parametros totales | 2.334.722 (pesos safetensors del bundle) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (depende del modelo base sobre el que se aplica) |
| Tipos de cuantizacion | no disponible (los bundles son ficheros `.hats` de 2-9 MB; el modelo base admite las cuantizaciones de su runtime) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0-and-swift-open-v1 (declarada como `other` en la model card) |
| Formato de pesos | `.hats` v1.0 (binario único autoverificable SHA-256); safetensors en el repo; se mencionan sidecars GGUF opcionales |

## Arquitectura y entrenamiento

Los bundles `.hats` v1.0 empaquetan en un único binario atómico los pesos del router, los vectores expertos, un subespacio OOD de rango 32 y las políticas de ejecución en tiempo de inferencia. El router decide, por prompt, qué "sombrero" (vector de control) aplicar y se retira cuando el prompt no necesita ayuda. La técnica subyacente es steering de estados ocultos (activation steering) combinada con representación engineering, aplicada sobre modelos base como Qwen3.8-Flash-Next, Qwen3.8-27B, Gemma 4 12B/31B-IT, Ripple-65B y Qwen4-35B-A3B.

Entre las innovaciones técnicas destacadas están: `auto_refusal` condicional embebido con proyección de seguridad (baja tasa de falsos positivos), salida Zero-KV por etapa y esfuerzo (`think_exit_by_effort`) que permite abandonar el modo de razonamiento sin mutar la caché KV, y un test-time compute paralelo nativo en C++ acoplado al router (`ttc_route_n`), que activa cómputo paralelo con KV compartida (N=3, N elástico, cancelación temprana de hermanos) solo en rutas de matemáticas y razonamiento profundo. No se detallan en la información disponible los volúmenes de datos de entrenamiento ni si hubo RLHF/DPO para generar los vectores.

## Capacidades

- Mejora de precisión en matemáticas y código duro mediante steering condicional (según la model card, AIME 2024+2025 pasa de 65,00% a 90,00% en Qwen3.8-Flash-Next).
- Eliminación de bucles de razonamiento descontrolados: reducción de bucles a 16K de 133 a 26 (-80,5%) en el mismo modelo.
- Ajuste de prosa y calidad de revisión (sharpening de prosa y review quality).
- Router automático por prompt con desactivación cuando no se necesita intervención.
- `auto_refusal` condicional con proyección de seguridad integrada.
- Salida Zero-KV del modo de razonamiento por esfuerzo (`think_exit_by_effort`).
- Test-time compute paralelo acoplado al router (`ttc_route_n`) en rutas de matemáticas y razonamiento.
- Compatibilidad con tool calling del modelo base (BFCL evaluado sobre Qwen3.8-Flash-Next).
- Soporte de ejecución en Apple Silicon vía `mlx-lm` y SSD-PLE, y en Radiance Omni con rama CUDA unificada.
- Capacidades multilingües: no disponibles de forma específica (heredadas del modelo base).

## Casos de uso

- Razonamiento matemático en producción: aplicar el bundle `.hats` sobre un modelo base para elevar la precisión en problemas tipo AIME sin reentrenar ni añadir VRAM, útil en asistentes de cálculo y tutoría.
- Generación de código de alta dificultad: el bundle de Qwen3.8-Flash-Next eleva BigCodeBench-Hard de 10,14% a 29,73%, adecuado para pipelines de revisión y generación de código en CI/CD.
- Control de bucles de razonamiento: limitar el consumo de tokens y las salidas descontroladas en despliegues con ventanas de 16K, reduciendo bucles un 80,5%.
- Atención al cliente y asistentes conversacionales: el router desactiva el steering cuando el prompt no lo necesita, preservando el comportamiento base en conversaciones generales.
- Moderación y seguridad: el `auto_refusal` condicional permite filtrar peticiones sensibles con baja tasa de falsos positivos (0/80 FPR y 38/38 TPR en las pruebas citadas).
- Evaluación y benchmarking interno: usar los scorecards sealed vault para comparar configuraciones stock frente a HATS/TTC en tareas de tools, instrucciones, matemáticas y código.
- Despliegue en Apple Silicon: ejecutar los bundles vía `mlx-hats` en Macs con chip Apple para prototipado local sin GPU dedicada.
- Extracción estructurada de datos: la model card reporta 100,0% en Structured Extraction sobre el modelo base con el bundle aplicado.

## Benchmarks y rendimiento

Datos reportados en la model card para Qwen3.8-Flash-Next (protocolo IQ4R, reasoning_effort=xhigh, temperature=0.6, top_p=0.95, top_k=20, 16K cap, 1.149 items):

| Benchmark | Items | Stock (off) | HATS (auto) | Delta rel | Bucles 16K | Tokens |
|---|---:|---:|---:|---:|---:|---:|
| BFCL (Tools) | 400 | 91,75% | 92,25% | +0,54% | 0 → 0 | -2,12% |
| IFEval | 541 | 93,90% | 93,90% | +0,00% | 3 → 3 | +1,41% |
| AIME 2024+2025 | 60 | 65,00% | 90,00% | +38,46% | 21 → 4 | -4,33% |
| BigCodeBench-Hard | 148 | 10,14% | 29,73% | +193,33% | 109 → 19 | -11,12% |
| Macro total | 1.149 | 65,20% | 76,47% | +17,29% | 133 → 26 | -6,87% |

Otros datos citados: Qwen3.8-27B pasa de 65,14% a 72,56% en macro (+11,40% rel) y AIME a 80,00% (+29,73% rel); Ripple-65B reporta 95,37% CV y 0,0% OOF abstain; Qwen4-35B-A3B reporta 0,9999 OOF AUROC y 0/125 FPR en no-refusal/edgy; Gemma 4 31B-IT reporta 89,81% CV y 100% en traps (6/6). No se han publicado resultados de benchmarks independientes fuera de la model card en la información disponible.

## Requisitos de hardware

- VRAM estimada: los bundles `.hats` ocupan 2-9 MB y, según la model card, no añaden VRAM ni pérdida de velocidad; el requisito real lo marca el modelo base sobre el que se aplican.
- GPU recomendadas: no disponible de forma específica; se menciona Radiance Omni con rama `feat/blackwell-cuda-unified` (orientada a GPUs Blackwell) y R9700 en las pruebas de paridad.
- Apple Silicon: soporte nativo vía `mlx-lm` y SSD-PLE con `rkcth/mlx-hats`.
- Cabe en consumer GPU: depende del modelo base; los bundles en sí son ligeros y no condicionan el despliegue.
- Opciones de despliegue: Radiance Omni (Codeberg, rama CUDA unificada), `rkcth/mlx-hats` (`pip install git+https://github.com/rkcth/mlx-hats.git`), sidecars GGUF opcionales.
- Latencia y throughput: no disponibles de forma numérica; la model card afirma que no hay pérdida de velocidad y que el TTC paralelo solo se activa en rutas concretas.

## Comparativa con modelos similares

| Artefacto | Tipo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| LLM-Hats (rkcth) | Vectores de control `.hats` | 2-9 MB por bundle (2,33M params safetensors en repo) | Depende del modelo base | Mejoras relativas reportadas en model card (AIME +38,46%, BigCodeBench-Hard +193,33%) | apache-2.0-and-swift-open-v1 | Hugging Face, 1531 descargas |
| Fine-tune completo del modelo base | Modelo | Miles de millones de params | El del base | Requiere reentrenamiento | La del base | Depende del base |
| LoRA / adaptadores | Adaptadores de bajo rango | Decenas-cientos de MB | El del base | Requiere entrenamiento | La del base | Amplia |
| Sidecars JSON/GGUF de steering | Vectores de control | Similar | El del base | No disponible | Variable | Fragmentada (múltiples ficheros) |

No se dispone de comparativas directas con otros paquetes de control vectors en la información proporcionada; la comparación con fine-tune y LoRA es cualitativa.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere un modelo base compatible (Qwen3.8, Qwen4, Gemma 4, Ripple-65B) y un runtime específico (Radiance Omni o mlx-hats).
- Los benchmarks proceden de la propia model card del autor; no se han verificado de forma independiente en la información disponible.
- La licencia es compuesta (`apache-2.0-and-swift-open-v1`) y la model card la declara como `other`; conviene revisar los términos de la Swift Open Model License antes de uso comercial.
- Idiomas soportados no especificados; el comportamiento multilingüe depende del modelo base.
- Riesgo de alucinación: no se reportan métricas específicas de alucinación; el steering puede alterar el comportamiento del base de formas no previstas.
- Sesgos: no se documentan análisis de sesgo en la información disponible.
- Dependencia de la versión del runtime y del formato `.hats` v1.0; cambios de versión pueden romper la compatibilidad.
- El `auto_refusal` y las políticas de seguridad embebidas pueden no cubrir todos los casos de uso regulatorios.
- Ecosistema joven y de un solo autor (1 like, 1531 descargas); madurez y soporte limitados.

## Enlaces

- Hugging Face: https://huggingface.co/rkcth/LLM-Hats
- Radiance Omni (Codeberg): https://codeberg.org/rkcth/radiance-omni
- mlx-hats (GitHub): https://github.com/rkcth/mlx-hats
- Instalación mlx-hats: `pip install git+https://github.com/rkcth/mlx-hats.git`
