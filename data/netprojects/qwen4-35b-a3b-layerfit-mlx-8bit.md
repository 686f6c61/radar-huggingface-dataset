# netprojects/Qwen4-35B-A3B-LayerFit-MLX-8bit

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje y vision con arquitectura de mezcla de expertos (MoE) desarrollado por el equipo Qwen de Alibaba Group. Esta ficha concreta documenta la build cuantizada a 8 bits realizada por NetProjects para Apple Silicon mediante MLX, publicada el 4 de diciembre de 2026. El modelo base combina 35.000 millones de parametros totales con 3.000 millones activos por token, e incorpora ademas una tabla de embeddings n-gram de 20.000 millones de parametros y una cabeza MTP (multi-token prediction) nativa.

La relevancia de esta build radica en que permite ejecutar un modelo MoE vision-lenguaje de gran tamano en hardware Apple Silicon con una fidelidad alta respecto al original en BF16: un 92,9% de acuerdo top-1 en texto y codigo y un 94,9% en respuestas de chat, con una KL media de 0,020 y 0,037 respectivamente. El repositorio ocupa 62,1 GB distribuidos en 13 shards y conserva intactas las capacidades multimodales, el tool calling y la cabeza MTP del modelo original.

El pipeline declarado es image-text-to-text y la licencia es Apache 2.0, heredada del modelo base. Esta build esta pensada para Macs con memoria suficiente para alojar los pesos completos a 8 bits, y ofrece mecanismos de offload a SSD para equipos con menos RAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion lineal hibrida, hyper-connections, tabla de embeddings n-gram y cabeza MTP; vision-lenguaje |
| Parametros totales | 56.823.261.843 (segun safetensors); 35B en el modelo base mas 20B de embeddings n-gram |
| Parametros activos | 3B (MoE, segun model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (LayerFit); tabla n-gram en affine 8-bit grupo 32; resto de pesos en 8-bit grupo 64 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 13 shards, 62,1 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35.000 millones de parametros totales y 3.000 millones activos por token. Incorpora proyecciones de atencion estandar y de atencion lineal, modulos de hyper-connection, expertos compartidos y expertos enrutados, ademas de una tabla de embeddings n-gram de 20.000 millones de parametros y una cabeza de prediccion multi-token (MTP) nativa. El pipeline es multimodal (image-text-to-text), por lo que integra codificacion de imagen ademas del procesamiento de texto.

Esta build concreta no reentrena el modelo: aplica cuantizacion LayerFit de 8 bits sobre los pesos BF16 originales (revision upstream `849378c8db0d4537b7c6731738147378729d8920`). El proceso utiliza redondeo con matriz de importancia, calibrado con 1.024 muestras de 512 tokens recogidas capa a capa sobre los pesos BF16. La tabla n-gram de 23,0 GB se cuantiza en affine 8-bit con grupo 32 y puede mapearse en memoria. La herramienta empleada es oMLX 0.8.5 en modo enhanced con calibracion en streaming. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en lenguaje natural.
- Generacion y comprension de codigo.
- Entrada de imagen (pipeline image-text-to-text): respuesta a preguntas visuales, como identificar formas o atributos en una imagen.
- Tool calling y function calling estructurado; la model card confirma que la build paso una prueba de llamada estructurada a herramienta y uso del resultado devuelto.
- Razonamiento multi-paso y uso de agentes, heredado del modelo base.
- Prediccion multi-token (cabeza MTP) para decodificacion acelerada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de codigo en local para desarrolladores en Mac: la build permite autocompletado y generacion de funciones con el modelo completo en memoria, manteniendo el 92,9% de acuerdo top-1 con el BF16 en texto y codigo.
- Analisis de imagenes en flujos de trabajo de escritorio: preguntas sobre capturas, diagramas o documentos escaneados usando el pipeline image-text-to-text, con el procesador upstream incluido en `processor/`.
- Agentes automatizados con tool calling: integracion en pipelines que requieren llamadas estructuradas a funciones externas, verificado en la build con una llamada real y consumo de su resultado.
- Prototipado de asistentes conversacionales multi-turno: el 94,9% de acuerdo top-1 en respuestas de chat indica que la cuantizacion preserva el comportamiento conversacional del original.
- Investigacion en Apple Silicon: base para experimentar con tecnicas de offload (tabla n-gram en SSD y expertos MoE parcialmente residentes) sin cambiar el enrutamiento ni degradar la calidad mas alla del redondeo.
- Evaluacion comparativa de cuantizaciones: el ecosistema de builds LayerFit (2.5, 3, 4, 5, 6 y 8 bits) permite medir el compromiso entre memoria y fidelidad sobre el mismo modelo base.
- Despliegue offline en entornos sin conectividad: el runner `run_qwen4.py` funciona con `HF_HUB_OFFLINE=1` y decodificacion greedy, adecuado para entornos aislados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card unicamente reporta metricas de fidelidad frente a los pesos BF16 originales:

| Conjunto de prueba | Posiciones | Acuerdo top-1 | KL media (top-64) |
|---|---|---|---|
| Texto plano y codigo (24 ventanas) | 7.488 | 92,9% | 0,020 |
| Respuestas de chat (12 prompts) | 451 | 94,9% | 0,037 |

## Requisitos de hardware

- VRAM/RAM unificada: los pesos ocupan 62,1 GB en disco; se necesita memoria unificada suficiente para alojarlos completos a 8 bits (la model card indica "Macs con memoria para spare").
- GPU: exclusivamente Apple Silicon (MLX). No es compatible con CUDA.
- Cabe en GPU de consumo: si, en Macs con memoria unificada amplia; no aplica a GPU discretas NVIDIA o AMD.
- Opciones de despliegue: oMLX 0.8.5 (runtime Qwen4 incluido en la instalacion Homebrew) o el runner offline `run_qwen4.py` incluido en el repositorio. `mlx-lm` y `mlx-vlm` estandar no soportan Qwen4 todavia.
- Offload para equipos con menos memoria: `qwen4_ple_ssd_offload: true` mantiene la tabla n-gram de 23,0 GB en SSD; `moe_expert_offload_enabled: true` con `moe_expert_offload_resident_fraction: 0.25` mantiene solo el 25% de los expertos enrutados en memoria. Medido sobre la build de 3 bits en un M5 Max con limite de memoria MLX de 10 GB: 6,8 GB en pico con calidad intacta. La build de 8 bits requiere mas memoria.
- Latencia y throughput: no disponibles para esta build de 8 bits.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-LayerFit-MLX-8bit (esta build) | 56,8B totales / 3B activos | no disponible | Apache 2.0 | MLX, Apple Silicon | Fidelidad top-1 92,9% texto / 94,9% chat vs BF16 |
| Qwen4-35B-A3B-LayerFit-MLX-6bit | mismo base | no disponible | Apache 2.0 | MLX, Apple Silicon | Menor huella, mayor perdida de fidelidad (no cuantificada en la informacion) |
| Qwen4-35B-A3B-LayerFit-MLX-4bit | mismo base | no disponible | Apache 2.0 | MLX, Apple Silicon | Opcion para Macs con menos memoria |
| Qwen4-35B-A3B (BF16 original) | 35B totales / 3B activos | no disponible | Apache 2.0 | Pesos completos | Referencia de fidelidad; no ejecutable en Apple Silicon de consumo |

No se dispone de datos de benchmarks comparativos con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; hereda los del modelo base Qwen4-35B-A3B, no evaluados aqui.
- Riesgo de alucinacion: presente como en cualquier LLM; la cuantizacion introduce ademas una divergencia del 7,1% en texto y del 5,1% en chat respecto al BF16.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no se especifican en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la build no esta afiliada a Alibaba Group ni al equipo Qwen; se debe conservar la atribucion y el archivo `LICENSE`.
- Dependencia de runtime: requiere oMLX 0.8.5 (runtime Qwen4 no incluido en `mlx-lm`/`mlx-vlm` estandar) y versiones concretas de `transformers` (5.25.1), `xgrammar` (0.2.9), `torch` (2.15.0) y `torchvision` (0.29.2).
- Solo Apple Silicon: no hay soporte CUDA ni ROCm en esta build.
- Rendimiento: el modo offline `run_qwen4.py` usa decodificacion greedy y procesa una peticion a la vez; el offload a SSD reduce la velocidad de forma significativa.
- Repositorio sin adopcion: 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build 4-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-4bit
- Build 5-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-5bit
- Build 6-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-6bit
- Build 3-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-3bit
- Build 2.5-bit: https://huggingface.co/netprojects/Qwen4-35B-A3B-LayerFit-MLX-2.5bit
- Perfil del autor: https://huggingface.co/netprojects
- Web del autor: https://netprojects.com
