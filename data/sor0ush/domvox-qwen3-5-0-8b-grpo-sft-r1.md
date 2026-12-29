# Sor0ush/domvox-qwen3.5-0.8b-grpo-sft-r1

## Resumen
domvox Qwen3.5-0.8B GRPO (`Sor0ush/domvox-qwen3.5-0.8b-grpo-sft-r1`) es un ajuste fino del modelo base Qwen/Qwen3.5-0.8B orientado a la narracion automatica con conciencia de diseno (layout-aware Read-Aloud). Su tarea principal es transformar tablas HTML y expresiones matematicas KaTeX/MathML en prosa hablada natural, un problema tipico de accesibilidad web que los modelos de proposito general resuelven con baja fidelidad numerica y peor claridad de lectura.

El modelo combina un ajuste supervisado (SFT) inicial con un refinamiento por GRPO (Group Relative Policy Optimization via TRL) sobre un conjunto de recompensas balanceadas (`spoken_clarity` y `numeric_parity`). Como viene de un base de ~873 millones de parametros, es ligero. El autor publica una distribucion dual: pesos completos en BF16 (`model.safetensors`, ~1,75 GB) compatibles con `transformers` y `vllm`, y una version cuantizada en ONNX q4 (~667 MB) pensada para ejecucion 100% en navegador via transformers.js con WebGPU o WASM.

Es relevante porque ejemplifica un caso de exito de RL sobre tareas verificables (paridad numerica deterministica y juicio calibrado) en un modelo sub-1B, reduciendo la brecha con un modelo maestro de frontera (GLM-5.4) en la tarea especifica. No obstante, el repositorio tiene 0 descargas y 0 likes en el momento de esta ficha, y la informacion publicada se limita casi por completo al benchmark interno del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3.5); multimodal segun tag `image-text-to-text` |
| Parametros totales | 873.438.784 (~873M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (safetensors), q4 (ONNX-OPT) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16, ~1,75 GB), ONNX (q4, ~667 MB) |

Informacion adicional del repositorio: tamano del repo 9,1 GB, libreria `transformers`, pipeline `text-generation`, tags de despliegue `transformers.js`, `onnx`, `webgpu`, `wasm`, `endpoints_compatible`.

## Arquitectura y entrenamiento
El modelo es un decoder-only transformer denso heredado de Qwen/Qwen3.5-0.8B. El ajuste sigue dos fases: primero SFT (configuracion `init=sft`), y despues GRPO con LoRA de rango 16 y alpha 32, learning rate 1,5e-5, coeficiente beta 0,04, temperatura 0,8 y G=8 muestras por prompt. El entrenamiento se detuvo en el paso 195 de un maximo de 220 (1,77 epocas) por un limite de tiempo de 115 minutos, no por degradacion, segun la model card. La semilla aleatoria registrada es 20370152, tomada con `secrets.randbelow`, y el run se identifica como `grpo-sft-r1` (`silver-signal`).

La rama `main` promovida corresponde a `stopped-s195`; se conservan las ramas incrementales `epoch-1` y `stopped-s195`. La recompensa es balanceada entre dos componentes: `spoken_clarity`, evaluada por un juez calibrado (DeepSeek-V4.1-Flash), y `numeric_parity`, un verificador determinista que comprueba la correspondencia numerica entre la entrada (tabla/matematicas) y la salida hablada. El benchmarking de evaluacion usa el dataset `Sor0ush/domvox-grpo-benchmark` (n=185). Para continuar el entrenamiento, el autor recomienda partir del BF16 fusionado, con nuevo LoRA (r=16, a=32), LR 5e-6 a 8e-6 y beta 0,04 a 0,06.

La publicacion se ofrece en dos variantes: ONNX q4 Optimizado (grafo dividido, apto para WebGPU sin necesidad de `shader-f16`) orientado a navegador, y los pesos BF16 completos para servidor.

## Capacidades
- Generacion de texto orientada a narracion: conversion de tablas HTML a prosa hablada natural (`table-to-speech`).
- Conversion de matematicas KaTeX/MathML a lectura hablada (`math-to-speech`).
- Fidelidad numerica verificada: el entrenamiento refuerza la conservacion exacta de cifras y unidades durante la verbalizacion.
- Conciencia de diseno: el modelo lee el DOM/layout de tablas para respetar filas, columnas y encabezados.
- Soporte de despliegue en navegador (transformers.js v4, WebGPU/WASM, ONNX q4) y en servidor (`transformers`, `vllm`).
- Tag `image-text-to-text` en el repositorio, aunque la model card no describe capacidades multimodales concretas ni su calidad.
- Tag `conversational`: capacidad conversacional declarada, sin detalle de rendimiento.
- No se documentan capacidades de tool calling, agentes, vision operativa ni audio en la informacion disponible.

## Casos de uso
- Lectura automatica de tablas web para accesibilidad: el modelo convierte una tabla HTML de precios, horarios o resultados en una frase natural ("la fila de lunes indica 9:00 a 14:00"), manteniendo cifras y encabezados. Es adecuado porque la recompensa `numeric_parity` evita distorsiones de datos.
- Narracion de expresiones matematicas en plataformas educativas: convertir KaTeX en una locucion comprensible ("fraccion uno sobre dos") para lectores de pantalla, aprovechando el ajuste especifico `math-to-speech`.
- Extension de navegador con inferencia local: gracias al ONNX q4 de ~667 MB y WebGPU/WASM, se puede integrar en una extension que lea contenido en voz alta sin enviar datos a un servidor.
- Generacion de scripts de audio para articulos tecnicos: preprocesamiento por lotes en servidor (`vllm`) que convierte tablas largas en guiones narrables antes de sintetizar TTS.
- Resumen hablado de informes financieros o de laboratorio: el modelo expresa series numéricas de tablas como descripcion prosa y se puede validar la paridad de cada cifra automaticamente.
- Asistente docente con bajos recursos de computo: ejecutable en portatiles o navegadores, util en centros educativos sin GPU dedicada.
- Evaluacion comparativa de modelos pequeños en tareas verificables: reproduccion del benchmark T-19 y de las metricas del autor para experimentos de RL.

## Benchmarks y rendimiento
El autor publica un benchmark held-out T-19 (n=185) evaluado por un juez calibrado (`DeepSeek-V4.1-Flash`). Las metricas son `spoken_clarity` (J), `numeric_parity` (NP), ambos aprobados y el subconjunto `starter_holdout`.

| Modelo | Judge `spoken_clarity` | `numeric_parity` | Ambos aprobados | `starter_holdout` Judge |
|---|---:|---:|---:|---:|
| `base_qwen3.5_0.8b` | 18,38 % | 47,03 % | 16,22 % | 12,5 % |
| `finetuned_onnx` (SFT base) | 68,65 % | 89,73 % | 65,95 % | 37,5 % |
| **`grpo-sft-r1-stopped-s195`** | **76,22 %** | **96,22 %** | **74,05 %** | **53,1 %** |
| `grpo-sft-r1-ep1` | 68,65 % | 93,51 % | 66,49 % | 46,9 % |
| `teacher_frontier` (`GLM-5.4`) | 92,43 % | 99,46 % | 91,89 % | 81,2 % |

Notas: la curva de recompensa en `stopped-s195` seguia mejorando (0,8814 -> 0,9091 -> 0,9268, con KL=0,0273) cuando se detuvo por limite temporal. No se han publicado resultados en MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible. Los datos provienen del propio autor y requieren replicacion independiente.

## Requisitos de hardware
- Inferencia en BF16: ~1,75 GB de pesos; con KV cache y overhead de runtime, se recomienda al menos ~3-4 GB de VRAM. Cabe en cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090, A100/H100 lo ejecutan sobradamente).
- Inferencia ONNX q4: ~667 MB de pesos; los benchmarks del autor se generaron con esta variante y con ello cabe en memoria de portatiles y en navegadores via WebGPU o WASM CPU.
- No se indica cuantizacion de 8 bits ni GGUF en el repositorio; tecnicamente podria convertirse con herramientas estandar, pero no esta soportado ni validado por el autor.
- Vectores de despliegue: `transformers` y `vllm` en Python; `transformers.js` v4 en navegador (`dtype: "q4"`, `device: "webgpu"` o WASM).
- Latencia y throughput no están publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Sor0ush/domvox-qwen3.5-0.8b-grpo-sft-r1` | ~873M | No disponible | 76,22 % J / 96,22 % NP (bench propio) | Apache-2.0 | HF, ONNX q4 y BF16 |
| `Qwen/Qwen3.5-0.8B` (base) | ~873M | No disponible | 18,38 % J / 47,03 % NP en la misma tarea | Apache-2.0 (segun el ajuste) | HF |
| `GLM-5.4` (juez/maestro) | No disponible | No disponible | 92,43 % J / 99,46 % NP | No disponible | No aplica como modelo local |
| SFT baseline (`finetuned_onnx`) | ~873M | No disponible | 68,65 % J / 89,73 % NP | Apache-2.0 | HF |

La unica comparativa publicada es la del propio autor con el modelo base y su baseline SFT. No hay comparaciones con otros modelos de accesibilidad o de narracion de tablas en la informacion disponible.

## Limitaciones y advertencias
- Repositorio muy reciente y sin traccion: 0 descargas y 0 likes en la fecha de la ficha; sin revision por pares ni replicacion independiente.
- Todas las cifras del benchmark provienen del autor y usan un juez calibrado (`DeepSeek-V4.1-Flash`) que puede introducir sesgos de evaluacion.
- El entrenamiento se interrumpio por limite temporal; el autor recomienda continuacion, por lo que el modelo no esta completamente convergido.
- No se documentan idiomas soportados ni longitud de contexto; la tarea parece orientada a contenido en ingles (segun los otros datos), pero no esta confirmado.
- El contexto maximo es desconocido: tablas muy grandes o documentos largos pueden exceder la ventana y provocar truncamientos.
- Riesgo de alucinacion numerica persistente: aunque `numeric_parity` llega al 96,22 %, un 3,78 % de fallos numericos es significativo en contextos financieros o medicos; requiere validacion automatica adicional.
- Riesgo de alucinacion general en entradas fuera de dominio (conversacion abierta, razonamiento general) por el foco muy estrecho del ajuste.
- Capacidad `image-text-to-text` declarada en tags pero sin documentacion, demos ni benchmarks; no debe asumirse en produccion.
- Licencia Apache-2.0 heredada del modelo base: permite uso comercial, pero se recomienda revisar la licencia del modelo base y del dataset de entrenamiento.
- En navegador, el rendimiento depende del soporte de WebGPU (`shader-f16` no requerido); en equipos sin WebGPU se recurre a WASM CPU con latencia mayor no cuantificada.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Sor0ush/domvox-qwen3.5-0.8b-grpo-sft-r1
- Dataset de benchmark: https://huggingface.co/datasets/Sor0ush/domvox-grpo-benchmark
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio de `transformers.js` (mencionado en la model card, sin enlace):
https://github.com/huggingface/transformers.js
- No se han publicado enlaces a papers, articulos de blog ni demos en la informacion disponible.
