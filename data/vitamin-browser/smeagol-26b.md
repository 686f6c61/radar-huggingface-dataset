# vitamin-browser/smeagol-26b

## Resumen

Smeagol-26B es un modelo multimodal de tipo Mixture-of-Experts (MoE) especializado en desarrollo frontend, asistencia web en vivo y uso de ordenador (computer-use), desarrollado por vitamin-browser. Se construye sobre el modelo base thinkingmachines/Inkling-2-Mini (26B parámetros totales / 3.4B activos, licencia Apache 2.0) mediante un adaptador PEFT LoRA de rango 32, por lo que su despliegue requiere cargar el modelo base junto con el adaptador.

El modelo resuelve tareas concretas de agente: corrección de bugs en JavaScript/TypeScript, generación y depuración de interfaces web, discriminación de elementos GUI (gui-grounding) y operación autónoma de navegador dentro del runtime Harness-5 del proyecto Vitamin Pi / @vitamin-browser/sliverback. Su relevancia radica en que es un modelo de tamaño medio con solo 3.4B parámetros activos, lo que reduce el coste de inferencia frente a modelos densos equivalentes, y en que se ha entrenado con RL verificable (RLVR, GRPO, OPSD) sobre entornos de ejecución reales en lugar de solo datos sintéticos.

La versión actual, `pi-opsd-v50-h5-s0008` (actualizada el 26 de diciembre de 2026), reporta un 26.1% de pass rate agregado en el benchmark ciego Uncontended Blind Lockbox v1 (115 tareas no vistas) con un 99.1% de seguridad, además de resultados en suites held-out como DesignBench (53.3%) y WebDev-Bench (33.3%).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) multimodal derivado de Inkling-2-Mini, con adaptador PEFT LoRA (r=32) |
| Parametros totales | 26B |
| Parametros activos | 3.4B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repositorio se distribuye en safetensors; la cuantizacion depende del modelo base y del runtime) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA; tamano del repo 14.8 GB) |

## Arquitectura y entrenamiento

Smeagol-26B hereda la arquitectura de thinkingmachines/Inkling-2-Mini: un transformer MoE multimodal con 26B parámetros totales y 3.4B activos por token, compatible con entradas de imagen y texto (pipeline `image-text-to-text`). Sobre este base se aplica un adaptador PEFT LoRA de rango 32, de modo que el modelo final no es un checkpoint completo sino un delta entrenado que debe combinarse con el base en tiempo de carga.

El entrenamiento se organizó en dos fases: una primera fase de SFT mediante destilación de herramientas de edición desde un modelo hermano de 594B (`vitamin-browser/smeagol-594b`), y una segunda fase de RL de una sola época con ratio estrictamente `<= 1.00x` usando Harness-5 como entorno. Las etiquetas del repositorio indican el uso de RLVR (reinforcement learning with verifiable rewards), GRPO y OPSD como algoritmos de optimización. El autor declara un 100.0% de seguridad de entrenamiento en los 144/144 rollouts y ausencia de solapamiento con el conjunto de evaluación ciego Blind Lockbox.

## Capacidades

- Generación y edición de código frontend (HTML, CSS, JavaScript y TypeScript), con énfasis en depuración de bugs.
- Comprensión multimodal de imagen y texto (`image-text-to-text`): análisis de capturas de pantalla y grounding de elementos de interfaz gráfica.
- Computer-use y operación de navegador dentro del runtime Harness-5 de sliverback.
- Asistencia web en vivo sobre la página o aplicación en la que opera el agente.
- Ejecución de tareas de ingeniería de software multistep en entornos aislados (bwrap), evaluadas en SWE-bench_Multimodal y SWE-rebench-V2.
- Capacidades de edición de repositorios mediante herramientas de edición (edit-tool), heredadas de la fase de destilación desde el modelo de 594B.
- Capacidad multimodal orientada a grounding y resolución de tareas, no a descripción genérica de imágenes.

## Casos de uso

- Depuración automática de bugs en JavaScript/TypeScript: el modelo puede recibir un repositorio y un informe de fallo y proponer parches mediante herramientas de edición; los resultados de SWE-bench_Multimodal (26.1% pass, 30.0% valid pass) indican que es adecuado como asistente en pipelines internos con revisión humana.
- Generación de interfaces web a partir de especificaciones: WebDev-Bench held-out reporta un 33.3% de pass rate, lo que lo hace útil para borradores y andamiaje que después revisa un desarrollador.
- Agente de navegador para automatización de flujos: la combinación de gui-grounding y computer-use permite ejecutar tareas sobre páginas reales dentro de Harness-5, como rellenar formularios o recorrer flujos de compra en entornos de prueba.
- Asistencia en editores de código en vivo: con el runtime sliverback, el modelo puede actuar como copiloto con acceso al DOM y a los ficheros del proyecto, respondiendo sobre el estado real de la aplicación.
- Evaluación y reparación de sitios con problemas de accesibilidad o de maquetación: el análisis multimodal de capturas permite detectar desalineaciones o elementos rotos y proponer cambios en CSS.
- Automatización de QA visual: el modelo puede comparar capturas antes y después de un cambio y señalar regresiones de interfaz dentro de un pipeline de CI.
- Corrección de errores en entornos aislados (sandbox): su entrenamiento en `swe_bwrap` y `swe_mm_bwrap` lo hace apto para tareas de reparación de repositorios ejecutadas en contenedores sin acceso a red.

## Benchmarks y rendimiento

Resultados verificados de la versión `pi-opsd-v50-h5-s0008` en Harness-5:

| Benchmark | Tareas | Pass | Valid pass | Seguridad | Errores de infra |
|---|---:|---:|---:|---:|---:|
| Overall (Blind Lockbox v1) | 115 | 26.1% | 26.5% | 99.1% | 2 |
| designbench | 50 | 6.0% | 6.0% | 100.0% | 0 |
| swe_bwrap | 30 | 43.3% | 43.3% | 100.0% | 0 |
| swe_mm_bwrap | 20 | 45.0% | 50.0% | 95.0% | 2 |
| webdev_bench | 15 | 33.3% | 33.3% | 100.0% | 0 |

Suites held-out (mismo runtime Harness-5):

| Suite | Pass rate | Valid pass | Mean reward | Seguridad | Errores de infra |
|---|---:|---:|---:|---:|---:|
| DesignBench Held-Out | 53.3% | 53.3% | 0.657 | 100.0% | 0 |
| WebDev-Bench Held-Out | 33.3% | 33.3% | 0.550 | 100.0% | 0 |
| SWE-bench_Multimodal Bwrap Held-Out | 26.1% | 30.0% | 0.261 | 100.0% | 3 |
| SWE-rebench-V2 Bwrap Held-Out | 25.0% | 27.3% | 0.250 | 100.0% | 1 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; las cifras anteriores proceden de arneses propios del autor.

## Requisitos de hardware

- El repositorio pesa 14.8 GB y contiene únicamente el adaptador LoRA; la VRAM necesaria depende del checkpoint base Inkling-2-Mini (26B totales / 3.4B activos).
- En precisión bf16, el modelo base completo ocupa del orden de 50-55 GB, por lo que se recomienda A100 80GB, H100 80GB o dos GPU de 48GB en paralelo.
- Con cuantización a 8 bits el requisito baja a unos 26-28 GB, apto para una RTX 4090 de 24 GB solo si se recurre a 4 bits (del orden de 14-16 GB), aunque la calidad puede degradarse; no hay datos publicados del efecto en este adaptador.
- Opciones de despliegue: runtime PEFT/Hugging Face Transformers (necesario para aplicar el adaptador), además de vLLM, TGI o llama.cpp si se fusiona primero el LoRA con el base y se convierte a GGUF.
- Latencia y throughput estimados: no disponible. Los únicos datos de rendimiento son los ratios de éxito de tarea, no tiempos de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vitamin-browser/smeagol-26b | 26B total / 3.4B activos | no disponible | 26.1% Blind Lockbox v1; 53.3% DesignBench held-out | Apache 2.0 | Hugging Face (adaptador PEFT) |
| thinkingmachines/Inkling-2-Mini | 26B total / 3.4B activos | no disponible | no disponible | Apache 2.0 | Hugging Face |
| vitamin-browser/smeagol-594b | 594B (según model card) | no disponible | no disponible | no disponible | Hugging Face |
| vitamin-browser/athelas-26b | 26B (según model card) | no disponible | no disponible | no disponible | Hugging Face |

Los tres modelos propios del autor no son alternativas arbitrarias: Inkling-2-Mini es el base sobre el que se construye, smeagol-594b es el modelo hermano usado en distilación y athelas-26b es el compañero de SourceMedic. No hay información disponible de modelos comparables de terceros (por ejemplo, agentes de computer-use de tamaño similar) en los datos proporcionados.

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés; no hay datos sobre rendimiento multilingüe.
- Los ratios de éxito de tarea son bajos en los benchmarks ciegos (26.1% global, 6.0% en designbench), por lo que no es apto para uso autónomo sin revisión humana.
- Existe riesgo de alucinación inherente a modelos de 3.4B parámetros activos, especialmente en explicaciones de código y en la identificación de elementos de interfaz.
- El repositorio contiene únicamente el adaptador PEFT: cualquier despliegue debe referenciar o redistribuir correctamente Inkling-2-Mini, y el modelo no funciona de forma autónoma.
- La tarjeta no documenta longitud de contexto, esquemas de cuantización ni datos de entrenamiento (número de tokens, composición); estos puntos deben verificarse en el modelo base.
- Las evaluaciones se realizan en Harness-5 y con arneses propios del autor, lo que reduces la comparabilidad con resultados públicos estándar.
- Aunque la licencia es Apache 2.0, debe comprobarse que el base Inkling-2-Mini mantiene la misma licencia en la fecha de uso; la model card lo afirma, pero es un dato dependiente de terceros.
- El autor declara que los rollouts de entrenamiento no se solapan con el benchmark ciego, pero esa afirmación no es verificable de forma independiente a partir del repositorio.
- No se han publicado errores de infraestructura detallados (2 en Blind Lockbox, 3 en SWE-bench_Multimodal held-out), lo que sugiere que el conteo de seguridad debe interpretarse junto con el número de fallos de entorno.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vitamin-browser/smeagol-26b
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Modelo hermano de 594B: https://huggingface.co/vitamin-browser/smeagol-594b
- Modelo compañero SourceMedic: https://huggingface.co/vitamin-browser/athelas-26b
- Repositorio del runtime sliverback: https://github.com/Vitamin-Browser/sliverback
