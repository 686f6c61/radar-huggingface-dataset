# Xylolabs/DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw

## Resumen

DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw es un empaquetado cuantizado del modelo multimodal DeepSeek-V4.1-Flash-1214 (deepseek-ai), publicado por Xylolabs el 15 de diciembre de 2026. Utiliza el formato propietario Sushi STQ con cuantización trellis a 2,7 bits por peso (por debajo de 4,5 bpw), pensado específicamente para Macs Apple Silicon de 256 GB de memoria unificada, donde el pack queda residente en RAM con 183,1 GiB y los pesos FP8 de Engram se transmiten en streaming desde el SSD.

El modelo base es un modelo de imagen-texto-a-texto conversacional de última generación de DeepSeek, con visión en BF16 y un mecanismo DSpark de 3 etapas. El pack ocupa 399,68 GB en total (196,6 GB en el repositorio, más dos shards Engram de 203,07 GB que se descargan del upstream). La relevancia práctica es que permite ejecutar localmente un modelo de esta escala en hardware de consumo de gama alta (Apple Silicon) con una degradación medida frente al FP8/MXFP4 de referencia.

Su interés para desarrolladores e investigadores radica en la combinación de licencia MIT, disponibilidad de múltiples formatos (GGUF, NVFP4, MLX-4bit, MLX-3bit, Basalt) y métricas publicadas de fidelidad KL frente al modelo original.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con cuantización trellis; incluye 3-stage DSpark y visión BF16; pesos Engram en FP8 con streaming |
| Parametros totales | No disponible (recuento sin verificar; no se debe inferir del tamaño del repo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | STQ 2,7 bits por peso (trellis); el ecosistema ofrece además GGUF, NVFP4, MLX-4bit, MLX-3bit, Sushi-STQ-1.75bpw y Basalt |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato trellis/Sushi); pack de 399,68 GB incluyendo 203,07 GB de shards Engram del upstream |

## Arquitectura y entrenamiento

El modelo base DeepSeek-V4.1-Flash-1214 es una revisión sobre DeepSeek-V4.1-Flash y DeepSeek-V4.1-Flash-1017. La información disponible indica una arquitectura transformer multimodal, con visión en precisión BF16 y un componente "Engram" almacenado en FP8 que este empaquetado mantiene en streaming desde SSD en lugar de residente en memoria. No se detalla el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF/DPO en la información proporcionada.

La innovación técnica específica de este pack es la cuantización trellis STQ a 2,7 bpw (nota indicando "Below 4.5 bits per weight"), que reduce drásticamente el peso en disco y memoria a costa de una ligera pérdida de fidelidad. El despliegue se realiza mediante la herramienta Sushi sobre Apple Silicon, con la opción de empaquetar 3-stage DSpark y mantener el encoder de visión en BF16.

## Capacidades

- Generación de texto conversacional multi-turno.
- Comprensión de imágenes (pipeline image-text-to-text) con encoder de visión BF16.
- Razonamiento y procesos de múltiples pasos (heredados del modelo base DeepSeek-V4.1-Flash-1214).
- Soporte de contexto conversacional (longitud no disponible).
- Ejecución local en Apple Silicon de 256 GB de RAM con pesos parcialmente en streaming desde SSD.
- Compatibilidad con la librería trellis y el runner Sushi.
- Idiomas admitidos: no disponible.

## Casos de uso

- Inferencia local en Mac Studio de 256 GB: el pack está diseñado para quedar residente con 183,1 GiB y streaming de pesos Engram FP8, permitiendo ejecutar un modelo multimodal de gran escala sin GPU dedicada.
- Automatización de escritorio asistida por visión: dado el pipeline image-text-to-text con encoder BF16, se puede integrar en asistentes que describen pantallas, capturas o gráficos en flujos locales.
- Investigación sobre cuantización extrema: el pack sirve como caso de estudio reproducible de cuantización trellis a 2,7 bpw con métricas KL publicadas frente al FP8/MXFP4 de referencia.
- Evaluación de despliegues sin conectividad: al ejecutarse localmente con licencia MIT, encaja en entornos con requisitos de privacidad o air-gap.
- Comparación de formatos: al disponer de GGUF, NVFP4, MLX y Basalt, permite benchmarkear en el mismo host la trade-off tamaño/fidelidad.
- Servido mediante el runner Sushi: el comando `sushi serve --model "$PWD"` expone el modelo como servicio local para agentes de código o scripts.

## Benchmarks y rendimiento

Medido en 2 GPU NVIDIA H200 contra la referencia upstream FP8/MXFP4, con 8.176 tokens predichos por split y 40 prompts greedy.

| Pack | Tamaño | Resident | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs STQ-2.7bpw | 399,68 GB | 183,1 GiB | 0,095238 | 90,80 % | 0,053625 | 90,94 % | 0,075499 | 89,15 % | 40/40 |

\*Por debajo de 4,5 bits por peso. Comparaciones entre formatos y competidores en BENCHMARKS.md y accuracy-by-size.csv (enlaces abajo). No se han publicado resultados de benchmarks estándar tipo MMLU/HumanEval/GSM8K en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 183,1 GiB residentes en memoria unificada para el pack completo, más streaming desde SSD de los shards Engram FP8 (203,07 GB).
- GPU recomendadas: Apple Silicon con 256 GB de memoria unificada (Mac Studio/equipos equivalentes); los benchmarks de fidelidad se midieron en 2 × NVIDIA H200 contra el reference FP8/MXFP4, no son requisito de ejecución.
- ¿Cabe en consumer GPU? Sí, en Apple Silicon de 256 GB; no se indica compatibilidad con GPUs NVIDIA/AMD de consumo para este pack concreto (para esas plataformas hay formatos GGUF/NVFP4).
- Opciones de despliegue: runner Sushi (`sushi serve`), librería trellis, descarga con `hf download`; variantes GGUF, NVFP4 y MLX disponibles para otros entornos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (upstream FP8/MXFP4) | ~399 GB (referencia) | no disponible | Referencia base; KL 0 en tablas | MIT | Hugging Face (deepseek-ai) |
| Xylolabs STQ-2.7bpw | 399,68 GB / 183,1 GiB resident | no disponible | WikiText-2 KL 0,0952, top-1 90,80 % | MIT | HF (librería trellis) |
| Xylolabs Sushi-STQ-1.75bpw | Menor que 2,7bpw | no disponible | Comparativa en BENCHMARKS.md | MIT | HF (librería trellis) |
| Xylolabs GGUF / NVFP4 / MLX / Basalt | Variados | no disponible | Comparativa en BENCHMARKS.md | MIT | HF (librería trellis / estándar) |

No disponible comparación con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 2,7 bpw introduce pérdida de fidelidad frente al FP8/MXFP4 de referencia (KL WikiText-2 0,095), lo que puede afectar a tareas sensibles a precisión numérica.
- Los parámetros activos y totales no están verificados; no se debe inferir el tamaño de pesos ni la VRAM a partir del recuento de parámetros del repositorio.
- El streaming de Engram desde SSD requiere una unidad de almacenamiento rápida y puede ser un cuello de botella en latencia.
- Licencia MIT: sin restricciones de uso comercial, pero hereda las condiciones del modelo base.
- No hay datos sobre sesgos, riesgo de alucinación ni idiomas soportados en la información disponible.
- Compatibilidad acotada: este pack está pensado específicamente para Apple Silicon 256 GB; el uso en otras plataformas requiere los formatos alternativos.
- El proceso de descarga requiere obtener manualmente dos shards Engram del upstream y verificar SHA-256.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/DeepSeek-V4.1-Flash-1214-Sushi-STQ-2.7bpw
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214 (revisión 8108c1f477ea)
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/deepseek-v4.1-flash-1214-sushi-stq-2.7bpw/
- Repositorio Sushi: https://github.com/beamivalice/sushi
- Otros formatos: GGUF, NVFP4, MLX-4bit, MLX-3bit, Sushi-STQ-1.75bpw y Basalt (enlaces en la model card del repositorio)
- Repositorio Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Referencias de fidelidad: BENCHMARKS.md y accuracy-by-size.csv dentro del repositorio del pack
