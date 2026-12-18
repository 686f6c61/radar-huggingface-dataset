# punalmanalan/MiniCPM5-15B-A2.5B-Jetson-Looped-Adapters

## Resumen

Repositorio de adaptadores binarios en formato sidecar (unos 24 MB en total) desarrollados por el usuario `punalmanalan` para transformar, en tiempo de carga, el modelo base `openbmb/MiniCPM5-15B-A2.5B` (MoE de 15B parámetros totales y 2.5B activos) en un transformer con bucles de 34 capas efectivas. Los artefactos no modifican los pesos GGUF oficiales en disco: se aplican como parches de motor (adaptadores Looped, overlays de precisión FP16 y deltas de espacio de pesos) sobre checkpoints cuantizados `Q4_K_M` o `Q4_K_M-LCO`.

El objetivo declarado es habilitar inferencia con contexto de hasta 512K tokens en hardware de borde con 8 GB de memoria, incluyendo NVIDIA Jetson Orin Nano Super, iPhone 17 Pro Max, MacBook Air M1, RTX 3060 Ti y Tesla T4, sin reentrenamiento por dispositivo. El repositorio se marca como archivo de investigación heredado (`v1.1`, licencia `CC-BY-NC-4.0`) y redirige a un hub principal con licencia Apache-2.0 para uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con adaptadores Looped (34 capas efectivas en tiempo de carga) |
| Parámetros totales | 15B (modelo base MiniCPM5-15B-A2.5B) |
| Parámetros activos | 2.5B (MoE) |
| Longitud de contexto | Hasta 512K tokens (según etiquetas del repositorio) |
| Tipos de cuantización | Q4_K_M, Q4_K_M-LCO, Q8_0-LCO (checkpoints GGUF del modelo base) |
| Idiomas soportados | Inglés (en) |
| Licencia | Mixta Apache-2.0 y CC-BY-NC-4.0 (`mixed-apache-2.0-and-cc-by-nc-4.0`) |
| Formato de pesos | GGUF (modelo base) + artefactos binarios sidecar `.loopbin`, `.f16ovl`, `.wspbin` |

Tamaño del repositorio: 0.0 GB según Hugging Face; los artefactos incluidos suman aproximadamente 24 MB.

## Arquitectura y entrenamiento

El modelo base `MiniCPM5-15B-A2.5B` es un transformer de mezcla de expertos (MoE) con 15B parámetros totales y 2.5B activos. Sobre él, este repositorio aplica adaptadores de rango 16 que convierten la red en un transformer con bucles de 34 capas efectivas, junto con compresión de KV-cache y un overlay de precisión de 16 bits para los expertos compartidos en las capas 20 a 27 (`ovl_set1_shexp20_27_bf16.f16ovl`, 17 MB, con un coste adicional de 16 MiB de RAM).

El adaptador principal `minicpm5_loop_rc1_opsd_r16_s400.loopbin` (5.46 MiB, SHA-256 `a817a2ea...`) fue entrenado con refuerzo (RLVR) y autodestilación on-policy. Según la model card, supera al modelo base de 4 bits en el barrido `11–0–1` con límite de 700 tokens y gana en 4 de 7 pruebas con límite de 4K. Existen otros dos adaptadores Looped de 421 KB: uno de investigación (`stageb_v1`, `CC-BY-NC-4.0`) y otro comercialmente seguro (`spsa_v1`, Apache-2.0) que obtiene 37/42 sin presupuesto y 40/42 con overlay FP16 y límite de 700 tokens. También se incluye un delta de espacio de pesos anti-repetición (`wsp_03_shexp65.wspbin`, 1.5 KB) para checkpoints `Q8_0-LCO` y una lista de expertos calientes para precalentamiento en arranque en frío (`hot_experts_minicpm5.txt`, +55.8% de velocidad en el primer turno en Jetson).

## Capacidades

- Generación de texto en inglés con razonamiento matemático y de código (el modelo base reporta resultados en AIME, HMMT, LiveCodeBench y GPQA).
- Modo de pensamiento sin restricciones (unconstrained thinking) en el modelo base.
- Contexto extendido de hasta 512K tokens mediante compresión de KV-cache.
- Ejecución en hardware de borde con 8 GB de memoria mediante cuantización de 4 bits y adaptadores Looped.
- Compatibilidad con `llama.cpp` (etiqueta `llama-cpp`).
- No se documenta soporte explícito de tool calling, function calling, agentes o multimodalidad en la información disponible.

## Casos de uso

- Inferencia en dispositivos de borde con 8 GB: desplegar el modelo cuantizado en Jetson Orin Nano Super, iPhone 17 Pro Max o MacBook Air M1 aplicando los adaptadores Looped en tiempo de carga, sin necesidad de reentrenar por dispositivo.
- Procesamiento de documentos largos: aprovechar la ventana de 512K tokens con compresión de KV-cache para tareas de resumen o extracción sobre textos extensos en equipos con memoria limitada.
- Investigación en arquitecturas Looped: reproducir los experimentos de la receta de entrenamiento (`docs/PHASE11_TRAINING_RECIPE.md`) para estudiar el efecto de los bucles de capas y la autodestilación on-policy.
- Arranque en frío optimizado en Jetson: usar la lista de expertos calientes (`hot_experts_minicpm5.txt`) para precalentar el modelo y reducir la latencia del primer turno en un 55.8%.
- Evaluación comparativa de cuantizaciones: medir el impacto de los overlays FP16 en capas 20-27 y del delta anti-repetición sobre checkpoints Q8_0-LCO frente a Q4_K_M-LCO.
- Prototipado no comercial: emplear el adaptador `v1.1` (`CC-BY-NC-4.0`) para validar ideas de investigación antes de migrar al hub principal con licencia Apache-2.0.

## Benchmarks y rendimiento

La model card incluye una tabla comparativa del modelo base `MiniCPM5-15B-A2.5B` en BF16 con pensamiento sin restricciones, frente a modelos de tamaño similar y el doble de grandes:

| Modelo | Params (Total / Activos) | BF16 (Est. 4-bit) | Cabe en 8 GB | AIME '25 / '26 | HMMT Feb '26 | LiveCodeBench v6 | GPQA Diamond | MMLU-Pro | Media 36-Bench |
|---|---|---|---|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B (base) | 15B / 2.5B MoE | 28.0 GiB (8.5 GiB) | Sí (6.7 GiB) | 97.3 / 95.8 | 90.0 | 82.1 | 84.4 | 83.5 | 64.4 |
| Qwen3.5-9B | 9B Dense | ~18 GiB (~5.5 GiB) | Sí | 86.3 / 87.9 | 71.6 | 65.1 | 80.6 | 81.6 | 53.7 |
| Gemma 4 12B | 12B Dense | ~24 GiB (~7.5 GiB) | Ajustado | 81.9 / 82.1 | 63.8 | 72.0 | 75.3 | 77.2 | 51.9 |
| Gemma 4 26B-A4B | 26B / 3.8B MoE | 48.1 GiB (~15 GiB) | No (16+ GB) | 88.3 / 87.5 | 76.0 | 76.0 | 79.2 | 83.9 | 55.1 |
| Qwen3-30B-A3B (Thinking-2507) | 30B / 3B MoE | ~60 GiB (~18 GiB) | No (24+ GB) | 85.0 / — | — | 66.0 | 73.4 | 80.9 | — |
| Qwen3.5-35B-A3B | 35B / 3B MoE | ~70 GiB (~20 GiB) | No (24+ GB) | 91.9 / 91.7 | 78.0 | 74.5 | 84.5 | 85.0 | 58.7 |
| Qwen3.6-35B-A3B | 35B / 3B MoE | ~70 GiB (~20 GiB) | No (24+ GB) | 92.3 / 89.2 | 80.9 | 73.0 | 84.1 | 84.7 | — |

No se han publicado resultados de benchmarks específicos de los adaptadores Looped en la información disponible; la model card solo indica tasas de acierto agregadas (por ejemplo, 41/42 y 37/42) sin detallar el conjunto de evaluación.

## Requisitos de hardware

- Memoria estimada: aproximadamente 6.7 GiB en cuantización de 4 bits para el modelo base, más 16 MiB adicionales de RAM al aplicar el overlay FP16 de expertos compartidos.
- Hardware verificado según la model card: NVIDIA Jetson Orin Nano Super (8 GB), Apple iPhone 17 Pro Max (12 GB), Apple MacBook Air M1 (8 GB), AMD Ryzen 3400GE + Vega 11 (16 GB), NVIDIA RTX 3060 Ti (8 GB), NVIDIA Tesla T4 (16 GB) y NVIDIA RTX 3090 Ti (24 GB).
- Cabe en GPU de consumo con 8 GB de VRAM en cuantización Q4_K_M.
- Opciones de despliegue: `llama.cpp` (etiqueta oficial del repositorio); no se documentan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles, salvo la mejora del 55.8% en la velocidad del primer turno en Jetson al usar la lista de expertos calientes.

## Comparativa con modelos similares

| Aspecto | MiniCPM5-15B-A2.5B + adaptadores Looped | Qwen3.5-9B | Gemma 4 12B | Qwen3.5-35B-A3B |
|---|---|---|---|---|
| Parámetros | 15B / 2.5B activos | 9B denso | 12B denso | 35B / 3B activos |
| Contexto | Hasta 512K (con compresión KV) | No disponible | No disponible | No disponible |
| Media 36-Bench (base, BF16) | 64.4 | 53.7 | 51.9 | 58.7 |
| Licencia | Mixta Apache-2.0 / CC-BY-NC-4.0 | No disponible | No disponible | No disponible |
| Cabe en 8 GB (4 bits) | Sí (6.7 GiB) | Sí (~5.5 GiB) | Ajustado (~7.5 GiB) | No (24+ GB) |

Los datos de rendimiento de la tabla corresponden al modelo base sin adaptadores; no hay métricas publicadas de los adaptadores Looped frente a estos competidores.

## Limitaciones y advertencias

- El adaptador principal `minicpm5_loop_rc1_opsd_r16_s400.loopbin` y el adaptador `stageb_v1` están bajo `CC-BY-NC-4.0`, por lo que no permiten uso comercial. Solo el adaptador `spsa_v1`, el overlay FP16, el delta WSP y la lista de expertos calientes son Apache-2.0.
- El repositorio se declara archivo de investigación heredado; para despliegues nuevos se recomienda el hub principal `punalmanalan/MiniCPM5-Looped-15B-A2.5B` con licencia Apache-2.0.
- El modelo solo soporta inglés según la etiqueta de idioma.
- El repositorio tiene 0 descargas y 4 likes, y fue creado en diciembre de 2026; no hay evidencia de validación independiente más allá de lo reportado por el autor.
- Los benchmarks de la tabla comparativa corresponden al modelo base en BF16 con pensamiento sin restricciones, no a los adaptadores Looped ni a las versiones cuantizadas de 4 bits.
- Algunas cifras de la model card (por ejemplo, 41/42 o 37/42) no especifican el conjunto de evaluación ni la metodología, lo que dificulta su verificación.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/punalmanalan/MiniCPM5-15B-A2.5B-Jetson-Looped-Adapters
- Hub principal Apache-2.0: https://huggingface.co/punalmanalan/MiniCPM5-Looped-15B-A2.5B
- Repositorio GitHub principal: https://github.com/punal100/MiniCPM5-Looped-512K
- Repositorio de despliegue en Jetson: https://github.com/punal100/MiniCPM5-Jetson-Orin-Looped-512K
- Pesos base oficiales: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B-Q4_K_M-LCO-GGUF
- Receta de entrenamiento y evaluación: https://github.com/punal100/MiniCPM5-Looped-512K/blob/main/docs/PHASE11_TRAINING_RECIPE.md
