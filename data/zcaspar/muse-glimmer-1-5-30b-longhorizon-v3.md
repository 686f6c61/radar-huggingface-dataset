# zcaspar/Muse-Glimmer-1.5-30B-LongHorizon-v3

## Resumen

Muse-Glimmer-1.5-30B-LongHorizon-v3 es un ajuste fino (fine-tune) con licencia Apache-2.0 del modelo base `meta-models/Muse-Glimmer-1.5-30B`, publicado por el usuario zcaspar en Hugging Face. Está especializado en tareas de programación agéntica de horizonte largo y uso de terminal, y se distribuye principalmente en formato GGUF cuantizado con imatrix Q4_K_M para inferencia local con `llama.cpp`, decodificación especulativa DFlash-2 y el agente `pi`.

El modelo aborda un problema concreto del modelo original: los tiempos de espera por "parálisis de planificación" en el modo de razonamiento `xhigh`, que provocaban un elevado número de timeouts del agente y monólogos excesivamente largos. El ajuste se entrenó de extremo a extremo en una única NVIDIA GB10 / DGX Spark y conserva intactas las capacidades multimodales de visión (`mmproj`) y la decodificación especulativa DFlash-2 del modelo base.

Es relevante ahora porque demuestra que un ajuste LoRA de bajo coste (209,58 M de parámetros entrenables, el 0,70 % del backbone de texto) puede reducir a la mitad el tiempo de resolución de tareas agénticas y un 31 % los tokens de salida sin degradar la tasa de éxito, un compromiso crítico para despliegues locales de agentes de código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base `meta-models/Muse-Glimmer-1.5-30B`, con logit softcapping; ajuste mediante LoRA) |
| Parametros totales | No disponible de forma verificada (el nombre del modelo indica 30B; el recuento de parámetros no está verificado) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con imatrix Q4_K_M (repo de 18,2 GB); el modelo base se referencia también en BF16 e INT4 Q4_K |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF y safetensors; incluye adaptador LoRA (r=32, alpha=64) y `mmproj` para visión |

## Arquitectura y entrenamiento

El modelo parte de los pesos BF16 de `meta-models/Muse-Glimmer-1.5-30B` y aplica un adaptador LoRA en BF16 con rango 32, alpha 64 y 209,58 M de parámetros entrenables (0,70 % del backbone de texto). La proyección multimodal de visión (`mmproj`) se mantiene congelada (`vision_trainable=0`), de modo que la visión del modelo base sigue funcionando sin cambios. El ajuste emplea el softcapping de logits característico de Muse Glimmer, con la fórmula `T * tanh(logits * mult / T)`.

El entrenamiento consta de tres fases. La etapa 1 es una destilación SFT en política de eficiencia de razonamiento: un 50 % de trayectorias multiturno nativas correctas y concisas de Muse Glimmer en Python, Go y Rust (destiladas hacia `xhigh`), y un 50 % de `nvidia/SWE-Hero-openhands-trajectories` traducidas al esquema de 4 herramientas de `pi` (`read`/`edit`/`write`/`bash`), con máscara de pérdida exclusiva en el asistente, `lr=3e-5` y 30 pasos de optimizador. La etapa 2 aplica DPO y RPO multiturno iterativos en dos rondas, contrastando ejecuciones correctas y concisas frente a trayectorias estancadas, con monólogos desbocados o sin resolver (RFT en política y pares de `nebius/SWE-rebench-openhands-trajectories`), con `beta=2.5`, `rpo=0.30 → 0.35` y `lr=6e-6 → 4e-6`. La etapa 3 fusiona el adaptador y realiza una cuantización calibrada para código (el texto de la model card queda truncado en ese punto).

## Capacidades

- Generación de texto conversacional y razonamiento de horizonte largo con modo de razonamiento `xhigh`.
- Programación agéntica en terminal: uso de las herramientas `read`, `edit`, `write` y `bash` dentro del agente `pi`.
- Soporte de tool calling / function calling mediante el esquema de 4 herramientas de `pi`.
- Multilingüe en lenguajes de programación: Python, Go, Rust, TypeScript, JavaScript, OCaml, C, Rust/C y otros polyglot.
- Capacidad multimodal de visión conservada vía `mmproj` (verificada con preguntas sobre imágenes y con la tarea `code-from-image` de Terminal-Bench).
- Decodificación especulativa DFlash-2 conservada (precisión de aceptación entre 0,461 y 0,489, con `tg` de 65,8 a 77,0 tokens/s en los benchmarks).
- Tareas científicas y de sistemas: criptoanálisis diferencial, demostraciones formales, ensamblado de proteínas, paralelismo tensorial en PyTorch, compilación de CompCert.
- Modo de razonamiento con etiquetas think (el ajuste destila trayectorias hacia `xhigh` con salidas más concisas).

## Casos de uso

- Agentes de código locales en terminal: el modelo puede ejecutar tareas multiturno de edición de repositorios con `pi` y `llama.cpp`, resolviendo el 83,3 % de las tareas de repositorio multi-archivo de la Suite A y el 100 % de las tareas polyglot de la Suite B, con un tiempo mediano de 161,8 s.
- CI/CD con agentes autónomos en máquinas sin acceso a API externa: el benchmark oficial se ejecutó con coste de API de 0 $ en una sola NVIDIA GB10, lo que lo hace apto para entornos aislados o con requisitos de privacidad.
- Reparación de errores y compilación de sistemas: tareas como `compile-compcert`, `fix-ocaml-gc` o `schemelike-metacircular-eval` demuestran capacidad para depurar cadenas de herramientas y compiladores reales.
- Análisis de imágenes para generación de código: la visión `mmproj` permite tareas del tipo `code-from-image`, útil para reconstruir código a partir de capturas o diagramas.
- Asistentes de desarrollo con presupuesto de tokens ajustado: la reducción del 30,9 % en tokens de salida (1,65 M → 1,14 M en Terminal-Bench 2.1) y del 47,8 % en tiempo mediano lo hacen adecuado para entornos con cuotas de cómputo.
- Evaluación interna de agentes: el repositorio incluye resúmenes JSON por tarea (`evals/tb21_pi_longhorizon_v3_summary.json`) que sirven de referencia reproducible para comparar configuraciones de cuantización o agentes.

## Benchmarks y rendimiento

Terminal-Bench 2.1 (89 tareas, `--agent pi`, `xhigh`, `timeout_multiplier=1.0`, `k=1`, hardware NVIDIA GB10):

| Metrica | Stock Muse-Glimmer-1.5-30B INT4-Q4_K | LongHorizon-v3 (imatrix Q4_K_M) | Delta |
|---|---:|---:|---:|
| Precision estricta (/89) | 63/89 (70,79 %) | 62/89 (69,66 %) | -1 tarea (p = 1,000, empate) |
| Tareas ejecutables (/86) | 63/86 (73,26 %) | 62/86 (72,09 %) | -1 tarea |
| Tiempo mediano por tarea | 890 s (14,8 min) | 465 s (7,8 min) | -47,8 % (1,91x más rápido) |
| Tokens de salida totales | 1,65 M | 1,14 M | -30,9 % |
| Timeouts del agente | 23 | 18 | -21,7 % |
| Tiempo total (89 tareas) | 21 h 29 m | 18 h 11 m | -3 h 18 m (-15,3 %) |

Benchmark cerrado de 30 tareas de programación de horizonte largo (Suite A: 18 tareas de repositorios multi-archivo; Suite B: 12 tareas polyglot Python/Go/Rust, `xhigh`, límite 600 s):

| Checkpoint | Suite A (/18) | Suite B (/12) | Total (/30) | Precision | Tiempo mediano | DFlash-2 acc / tg medio |
|---|---:|---:|---:|---:|---:|---:|
| Stock Muse-Glimmer-1.5-30B INT4-Q4_K | 10/18 | 12/12 | 22/30 | 73,33 % | 370,1 s | 0,473 / 77,0 t/s |
| Iter 2A SFT | 12/18 | 11/12 | 23/30 | 76,67 % | 249,2 s | 0,480 / 66,6 t/s |
| Iter 2B DPO + RPO #1 | 14/18 | 12/12 | 26/30 | 86,67 % | 161,0 s | 0,461 / 65,8 t/s |
| Iter 3 DPO + RPO #2 | 15/18 | 12/12 | 27/30 | 90,00 % | 237,1 s | 0,489 / 68,7 t/s |
| LongHorizon-v3 | 15/18 | 12/12 | 27/30 | 90,00 % | 161,8 s | 0,475 / 71,4 t/s |

Suite A mejora un +50,0 % (10/18 → 15/18) sin regresiones, con tasa de fallo reducida un 62,5 % (8 → 3) y tiempo de resolución 2,29x más rápido (370,1 s → 161,8 s). No se han publicado resultados de MMLU, HumanEval ni GSM8K en la información disponible.

## Requisitos de hardware

- El repo GGUF ocupa 18,2 GB (imatrix Q4_K_M), lo que orienta a un modelo de tamaño 30B cuantizado a 4 bits; la estimación exacta de VRAM depende del backend y del contexto, no disponible de forma verificada.
- Los benchmarks se ejecutaron en una única NVIDIA GB10 (DGX Spark), hardware local; no se aportan datos de otras GPU concretas.
- Por tamaño de archivo (18,2 GB), una cuantización Q4_K_M no cabe en GPU de consumo con 8-16 GB de VRAM sin offload o contextos muy reducidos; en GPUs de 24 GB (RTX 4090) requeriría comprobar el contexto máximo viable, dato no disponible.
- Despliegue previsto: `llama.cpp` con decodificación especulativa DFlash-2 y agente `pi`; la librería declarada en Hugging Face es `gguf`.
- Throughput observado en los benchmarks del autor: 65,8-77,0 tokens/s en generación `tg` con aceptación DFlash-2 entre 0,461 y 0,489, y tasa de acierto de caché KV del 97,1 % en Terminal-Bench 2.1.
- No se indican opciones confirmadas para vLLM, Ollama o TGI; no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (benchmark del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-LongHorizon-v3 | 30B (no verificado) | No disponible | TB 2.1: 62/89; Suite A+B: 27/30; tiempo mediano 465 s / 161,8 s | Apache-2.0 | Hugging Face, GGUF |
| meta-models/Muse-Glimmer-1.5-30B (base) | 30B (no verificado) | No disponible | TB 2.1: 63/89; Suite A+B: 22/30; tiempo mediano 890 s / 370,1 s | Apache-2.0 | Hugging Face |
| Otras alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El modelo solo declara soporte de inglés (`en`); el rendimiento en castellano u otros idiomas no está evaluado.
- No se han publicado datos de sesgo ni de tasas de alucinación; el riesgo de alucinación en código o terminal existe como en cualquier modelo generativo y debe mitigarse con pruebas ejecutables.
- La longitud de contexto no está documentada en la información disponible; las tareas de horizonte largo pueden consumir caché KV considerable.
- Los benchmarks son ejecuciones `k=1` por tarea, mientras que las filas oficiales del leaderboard de Terminal-Bench 2.1 promedian `k=5`; los resultados tienen menor poder estadístico.
- Tres tareas (`fix-git`, `qemu-alpine-ssh`, `qemu-startup`) fallaron por errores de build de Dockerfile ajenos al modelo y se contabilizaron como 0 en precisión estricta.
- La model card está truncada en la etapa 3 de entrenamiento; no se describe el proceso completo de cuantización calibrada para código.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las licencias y términos del modelo base y de los datasets de entrenamiento referenciados (SWE-Hero, SWE-rebench).
- El nombre de modelo indica 30B, pero el recuento de parámetros no está verificado; no debe inferirse tamaño de pesos ni VRAM a partir de las etiquetas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zcaspar/Muse-Glimmer-1.5-30B-LongHorizon-v3
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Dataset de trayectorias SWE-Hero (OpenHands): https://huggingface.co/datasets/nvidia/SWE-Hero-openhands-trajectories
- Dataset de trayectorias SWE-rebench (OpenHands): https://huggingface.co/datasets/nebius/SWE-rebench-openhands-trajectories
- Resumen de evaluación Terminal-Bench 2.1 (v3): `evals/tb21_pi_longhorizon_v3_summary.json` en el repositorio
- Resumen de evaluación Terminal-Bench 2.1 (stock): `evals/tb21_pi_stock_glimmer_1_5_summary.json` en el repositorio
- Terminal-Bench 2.1: https://github.com/terminal-bench/terminal-bench (referencia del benchmark citada en la model card)
