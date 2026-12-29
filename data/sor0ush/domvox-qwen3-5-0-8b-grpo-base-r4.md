# Sor0ush/domvox-qwen3.5-0.8b-grpo-base-r4

## Resumen

`domvox-qwen3.5-0.8b-grpo-base-r4` es un ajuste fino derivado de Qwen3.5-0.8B, publicado por el usuario Sor0ush, orientado a la narracion automatica (read-aloud) de contenido estructurado: convierte tablas HTML y expresiones matematicas en formato KaTeX/MathML en prosa hablada natural, tarea que el autor denomina table-to-speech y math-to-speech. El modelo se distribuye en dos formatos: un grafo ONNX cuantizado en q4 de aproximadamente 667 MB, pensado para ejecutarse integramente en navegador via Transformers.js con WebGPU o WASM, y los pesos completos en BF16 `model.safetensors` (unos 1,75 GB), compatibles con `transformers` y vLLM.

El ajuste se realizo mediante GRPO (Group Relative Policy Optimization) partiendo de la base Qwen3.5-0.8B, con LoRA de rango 32 y alpha 64, learning rate 3.0e-5, beta 0.01, temperatura 0.85 y grupo de 8, durante 93 de 110 pasos planificados. Con 873.438.784 parametros, el modelo busca ocupar un nicho muy concreto: narracion accesible en cliente sin servidor, donde la latencia, el peso del artefacto y la capacidad de ejecucion en navegador son criticos.

Su relevancia actual reside en la combinacion de tamano reducido (sub-1B), licencia Apache 2.0 y un pipeline de evaluacion reproducible publicado junto al modelo, con datos de un benchmark held-out de 185 ejemplos juzgados por un modelo calibrado. No obstante, los resultados reportados para esta version GRPO son notablemente inferiores a los de la linea base SFT en la metrica de claridad, lo que debe tenerse en cuenta antes de desplegarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5) |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX q4 (grafo dividido ONNX-OPT, ~667 MB); BF16 en safetensors |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16), ONNX (q4) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer decoder-only de la familia Qwen3.5 con 873.438.784 parametros. Sobre esa base se aplico un ajuste con GRPO usando TRL, con configuracion LoRA de rango 32 y alpha 64, learning rate 3.0e-5, coeficiente KL beta 0.01, temperatura de muestreo 0.85 y grupo G=8, ejecutado durante 93 de 110 pasos (época 0.85). La recompensa se describe como "balanced", combinando una senal de claridad oral evaluada por un juez calibrado (DeepSeek-V4.1-Flash) y un verificador determinista de paridad numerica (`numeric_parity`).

El run se identifica como `grpo-base-r4` con semilla aleatoria 4230606, generada criptograficamente. La rama `main` promovida corresponde al checkpoint `stopped-s93`. La model card menciona tambien una continuacion de etapa 2 (`stopped-s195`) que se detuvo por limite de tiempo de 115 minutos mientras seguia mejorando (0.8814 -> 0.9091 -> 0.9268, kl=0.0273), con recomendaciones de reanudacion usando LoRA r=16/a=32, learning rate 5e-6 a 8e-6 y beta 0.04 a 0.06. No se detallan la composicion del dataset de entrenamiento ni el numero de tokens utilizados.

## Capacidades

- Generacion de texto orientada a narracion hablada de contenido estructurado: tablas HTML y matematicas en KaTeX/MathML convertidas a prosa oral natural.
- Preservacion de paridad numerica: verificador determinista que comprueba que las cifras enunciadas coinciden con las de la fuente.
- Generacion de texto conversacional y de proposito general, heredada de la base Qwen3.5-0.8B.
- Ejecucion en navegador mediante Transformers.js v4 con backend WebGPU (sin requerir `shader-f16`) o WASM en CPU.
- Compatibilidad con el pipeline `text-generation` de `transformers` y con vLLM en formato safetensors.
- Capacidad multimodal declarada en metadatos del Hub: `image-text-to-text` y tag `qwen3_5`, si bien la model card no detalla el uso practico de vision.
- Soporte de tool calling, agentes y modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Narracion accesible de tablas en paginas web: un lector de pantalla o extension de navegador carga el modelo ONNX q4 (~667 MB) en WebGPU y convierte tablas HTML en frases habladas inteligibles, sin enviar datos a un servidor y cumpliendo requisitos de privacidad.
- Lectura de formulas matematicas para documentos cientificos: conversion de expresiones KaTeX/MathML a descripcion oral comprensible, util en plataformas educativas y lectores de PDF con soporte MathML.
- Asistentes de voz offline en aplicaciones de escritorio: integracion con `transformers` o llama.cpp-style runtimes para sintetizar resumenes hablados de informes con tablas de KPIs.
- Resumen hablado de paneles de datos en movilidad: el modelo transforma tablas de metricas en un parrafo oral para consumo en audio, con verificacion de paridad numerica para evitar cifras erroneas.
- Educacion inclusiva: generacion automatica de guiones de audio a partir de apuntes con tablas y formulas, desplegable en el propio navegador del estudiante.
- Prototipado rapido en el navegador con Transformers.js: base para demos de agentes conversacionales ligeros que deben correr en cliente sin backend.
- Validacion de pipelines de RL: el benchmark `Sor0ush/domvox-grpo-benchmark` y la configuracion reproducible sirven como caso de estudio para experimentar con GRPO sobre modelos sub-1B.

## Benchmarks y rendimiento

Datos del benchmark held-out T-19 (`n = 185`) con juez calibrado DeepSeek-V4.1-Flash, segun la model card:

| Brazo | Judge `spoken_clarity` | `numeric_parity` | Ambos aprobados | `starter_holdout` Judge |
|---|---:|---:|---:|---:|
| `base_qwen3.5_0.8b` | 18.38% | 47.03% | 16.22% | 12.5% |
| `finetuned_onnx` (base SFT) | 68.65% | 89.73% | 65.95% | 37.5% |
| **`grpo-base-r4-stopped-s93`** | **17.84%** | **82.16%** | **17.84%** | **6.2%** |
| `teacher_frontier` (GLM-5.4) | 92.43% | 99.46% | 91.89% | 81.2% |

Observacion: esta version GRPO obtiene peor `spoken_clarity` que la base Qwen3.5-0.8B (17.84% frente a 18.38%) y muy por debajo de la linea base SFT (68.65%), aunque mejora sensiblemente `numeric_parity` (82.16% frente a 47.03%). No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: ~0,7 GB con ONNX q4 en navegador; ~2 a 4 GB en BF16 (safetensors) segun overhead de KV cache y runtime.
- GPU recomendadas: cualquier GPU con WebGPU funcional para el formato ONNX q4 (incluidas iGPU y GPUs consumer modernas); para BF16 en servidor, A100, H100 o equivalentes.
- Cabe en GPU consumer: si, con el formato q4 ONNX es viable en GPUs integradas y portatiles recientes; en BF16 cabe en tarjetas de 8 GB o superiores (RTX 3060/4060 en adelante) con margen.
- Opciones de despliegue: Transformers.js v4 (WebGPU/WASM), `transformers` (PyTorch), vLLM.
- Latencia y throughput estimados: no disponibles. La model card no aporta mediciones especificas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Sor0ush/domvox-qwen3.5-0.8b-grpo-base-r4` | 873,4 M | no disponible | `spoken_clarity` 17,84% / `numeric_parity` 82,16% (T-19) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (base) | 873,4 M (segun el modelo derivado) | no disponible | `spoken_clarity` 18,38% / `numeric_parity` 47,03% | Apache 2.0 | Hugging Face |
| Linea base SFT `finetuned_onnx` | ~0,8 B | no disponible | `spoken_clarity` 68,65% / `numeric_parity` 89,73% | no disponible | Referenciada en la model card |
| GLM-5.4 (juez teacher de referencia) | no disponible | no disponible | `spoken_clarity` 92,43% / `numeric_parity` 99,46% | no disponible | Propietario/terceros |

Conviene destacar que la linea base SFT listada en el propio benchmark supera claramente a esta version GRPO en ambas metricas, por lo que para produccion seria preferible partir de aquella o reanudar el entrenamiento segun la guia de etapa 2.

## Limitaciones y advertencias

- La metrica principal `spoken_clarity` de esta version (17,84%) es inferior a la de la base sin ajustar (18,38%) y muy lejos del baseline SFT (68,65%); no se recomienda su despliegue directo en produccion sin reevaluacion.
- Riesgo de alucinacion en la verbalizacion de cifras: aunque `numeric_parity` alcanza 82,16%, entre un 17% y un 18% de casos fallan el verificador, lo que en contextos financieros o cientificos es inaceptable sin validacion adicional.
- Idioma y cobertura: los idiomas soportados no se han publicado; no hay garantia de calidad multilingue ni de castellano.
- Sesgos conocidos: no hay informacion publicada sobre sesgos del modelo; al derivar de Qwen3.5-0.8B hereda los de su base.
- Longitud de contexto: no especificada, lo que impide planificar escenarios con tablas o documentos extensos.
- El repositorio tiene 4,6 GB pese a los ~1,75 GB del safetensors BF16, probablemente por incluir el grafo ONNX y artefactos de entrenamiento; conviene verificar antes de descargar en entornos con limite de almacenamiento.
- La evaluacion se basa en un juez calibrado externo (DeepSeek-V4.1-Flash), no en evaluaciones humanas independientes.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero debe mantenerse la atribucion y la nota de cambios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sor0ush/domvox-qwen3.5-0.8b-grpo-base-r4
- Dataset de benchmark: https://huggingface.co/datasets/Sor0ush/domvox-grpo-benchmark
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Biblioteca de inferencia en navegador: https://www.npmjs.com/package/@huggingface/transformers
- Repositorio TRL (GRPO): no disponible en la informacion proporcionada
