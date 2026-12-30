# Sor0ush/domvox-qwen3.5-0.8b-grpo-s2-r1-cont

## Resumen

`domvox-qwen3.5-0.8b-grpo-s2-r1-cont` es un ajuste fino del modelo Qwen/Qwen3.5-0.8B publicado por Sor0ush, cuya finalidad es la narracion "Read-Aloud" de contenido estructurado: convertir tablas HTML y formulas KaTeX/MathML en prosa hablada natural, tarea que el autor denomina table-to-speech y math-to-speech. El modelo se entrena con GRPO (Group Relative Policy Optimization) sobre una base ya sometida a SFT, con recompensas compuestas de claridad hablada y paridad numerica. Se distribuye en dos formatos: un grafo ONNX cuantizado en q4 (~667 MB) ejecutable en navegador via Transformers.js v4 con WebGPU o WASM, y los pesos completos en BF16 en `model.safetensors` (~1,75 GB) compatibles con `transformers` y `vllm`. La relevancia practica reside en que es un modelo pequeno (873.438.784 parametros) orientado a un caso de uso muy especifico y ejecutable integramente en cliente, sin backend GPU. Segun la model card, en el benchmark held-out T-19 (n = 185) alcanza un 74,59% en el juez de claridad hablada y un 95,14% en paridad numerica, frente al 18,38% y 47,03% del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5), ajustado con LoRA + GRPO; no se especifica mas detalle en la informacion disponible |
| Parametros totales | 873.438.784 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | ONNX q4 (grafo optimizado, ~667 MB); BF16 completo (~1,75 GB en `model.safetensors`) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `safetensors` (BF16) y ONNX (q4, ONNX-OPT) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer decoder-only de 873.438.784 parametros. Sobre esa base se aplica un ajuste fino supervisado (el "SFT baseline" citado en la model card) y posteriormente un entrenamiento con GRPO gestionado con TRL. La configuracion del run `grpo-s2-r1-cont` (alias `cedar-aria`) usa LoRA con r = 16 y alpha = 32, learning rate de 6e-6, beta = 0.05, temperatura 0.75, G = 8 muestras por prompt y 90 pasos (1 epoca) sobre la rama `main` promovida desde `epoch-1`. La semilla aleatoria fue 42904751, generada con `secrets.randbelow`.

La recompensa es `v2_balanced`, que combina un juez calibrado (DeepSeek-V4.1-Flash) para medir `spoken_clarity` con un verificador determinista de `numeric_parity` que comprueba que las cifras de la tabla o formula se preservan al verbalizarlas. El run anterior (`grpo-sft-r1-stopped-s195`) se detuvo por un limite de tiempo de 115 minutos mientras seguia mejorando (0,8814 -> 0,9091 -> 0,9268, KL = 0,0273), no por degradacion. El conjunto de evaluacion es el dataset publico `Sor0ush/domvox-grpo-benchmark`.

## Capacidades

- Generacion de texto conversacional orientada a narracion en voz alta de contenido estructurado.
- Table-to-speech: conversion de tablas HTML en prosa natural con preservacion de cifras.
- Math-to-speech: verbalizacion de formulas KaTeX/MathML manteniendo paridad numerica.
- Razonamiento de layout (layout-aware): interpreta la estructura de tablas y formulas antes de verbalizar.
- Capacidad de recibir entrada de imagen y texto segun el tag `image-text-to-text`, aunque el pipeline declarado es `text-generation`; no se detalla el alcance multimodal en la informacion disponible.
- Ejecucion en navegador mediante Transformers.js v4 con WebGPU (sin requerir `shader-f16`) y WASM CPU.
- Compatibilidad con `transformers` y `vllm` en el formato safetensors.
- Soporte de tool calling, agentes y modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Accesibilidad web en cliente: un lector de articulos tecnicos con tablas y formulas puede verbalizar el contenido integramente en el navegador del usuario usando el ONNX q4 con WebGPU, sin enviar datos a un servidor.
- Extension de navegador o widget de lectura: integracion via Transformers.js v4 (667 MB descargados una vez y cacheados) para leer en voz alta paginas con tablas comparativas y formulas matematicas.
- Verbalizacion de informes financieros: dada una tabla HTML de resultados trimestrales, el modelo genera una narracion con cifras exactas (95,14% de paridad numerica en el benchmark T-19).
- Contenido educativo de matematicas: conversion de formulas KaTeX/MathML en explicaciones habladas, util para materiales didacticos o lectura asistida.
- Pipelines offline o edge: los pesos BF16 (1,75 GB) pueden servirse con vLLM en una GPU de consumo para generar audio-friendly transcripts en lote de documentos estructurados.
- Evaluacion de tecnicas de RL con TRL: el repositorio y el dataset `domvox-grpo-benchmark` sirven como caso reproducible de GRPO con recompensa compuesta (juez + verificador) en modelos de menos de 1.000 millones de parametros.
- Prototipado rapido en frontend: ejemplos de uso de Transformers.js para demostraciones de narracion de datos sin infraestructura de inferencia.

## Benchmarks y rendimiento

Resultados publicados en el benchmark held-out T-19 (n = 185), con juez calibrado DeepSeek-V4.1-Flash:

| Arm | Judge `spoken_clarity` | `numeric_parity` | Both Passed | `starter_holdout` Judge |
|---|---:|---:|---:|---:|
| `base_qwen3.5_0.8b` | 18,38% | 47,03% | 16,22% | 12,5% |
| `finetuned_onnx` (SFT baseline) | 68,65% | 89,73% | 65,95% | 37,5% |
| `grpo-s2-r1-cont-ep1` | 74,59% | 95,14% | 73,51% | 46,9% |
| `teacher_frontier` (GLM-5.4) | 92,43% | 99,46% | 91,89% | 81,2% |

Métricas: `J` es la tasa de aprobacion del juez calibrado en claridad hablada; `NP` es la tasa de aprobacion del verificador determinista de paridad numerica. No hay otras cifras (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Inferencia en navegador: ONNX q4 de ~667 MB; WebGPU o WASM CPU, sin requisito de `shader-f16`.
- Inferencia con safetensors BF16: ~1,75 GB de pesos en disco; la VRAM necesaria ronda los 2 GB en BF16 (no se publica medicion concreta, estimacion a partir del tamaño de pesos).
- GPU de consumo: cabe en GPUs consumer con 4 GB o mas de VRAM (por ejemplo, RTX 3050 8 GB, RTX 4060, RTX 4090) en BF16; en CPU es viable en WASM con el formato q4.
- Despliegue: Transformers.js v4 (navegador), `transformers` en Python, `vllm` segun la model card. No se menciona soporte GGUF, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| `domvox-qwen3.5-0.8b-grpo-s2-r1-cont` | 873.438.784 | No disponible | Apache-2.0 | HF (safetensors + ONNX q4) | 74,59% claridad / 95,14% paridad en T-19 |
| `Qwen/Qwen3.5-0.8B` (base) | 873.438.784 | No disponible | No disponible en la informacion | HF | 18,38% claridad / 47,03% paridad en T-19 |
| `finetuned_onnx` (SFT baseline del mismo autor) | 873.438.784 | No disponible | Apache-2.0 | Rama del repo del autor | 68,65% claridad / 89,73% paridad en T-19 |
| `GLM-5.4` (teacher frontier) | No disponible | No disponible | No disponible | No disponible | 92,43% claridad / 99,46% paridad en T-19 |

No se dispone de comparativa con otros modelos especializados en table-to-speech o math-to-speech en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de 0,8B de parametros: la brecha frente al juez frontera es notable (46,9% frente a 81,2% en `starter_holdout`), lo que indica margen de mejora en casos fuera de distribucion.
- El juez de evaluacion es el mismo DeepSeek-V4.1-Flash utilizado para calibrar la recompensa, con el riesgo de sesgo de juez compartido que ello implica.
- No hay datos publicados de sesgos demograficos ni de robustez frente a tablas mal formadas o HTML fuera de distribucion.
- Riesgo de alucinacion en cifras: aunque el verificador determinista de paridad numerica alcanza un 95,14%, un 4,86% de los casos no la supera.
- Idiomas soportados no disponibles; la model card esta en ingles y no documenta comportamiento multilingue.
- Longitud de contexto no disponible; inadecuado para documentos completos sin control externo.
- Licencia Apache-2.0 permite uso comercial, pero el modelo deriva de Qwen/Qwen3.5-0.8B; conviene verificar los terminos de la base.
- Repo de 9,1 GB: conviene seleccionar solo las ramas o ficheros necesarios (ONNX q4 o safetensors) para evitar descargas innecesarias.
- Documentacion del repo sin datos de idiomas, contexto y latencias; requiere validacion propia antes de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sor0ush/domvox-qwen3.5-0.8b-grpo-s2-r1-cont
- Dataset de benchmark: https://huggingface.co/datasets/Sor0ush/domvox-grpo-benchmark
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
