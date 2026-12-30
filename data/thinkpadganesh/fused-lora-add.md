# thinkpadganesh/fused-lora-add

## Resumen

`thinkpadganesh/fused-lora-add` no es un modelo de lenguaje, sino un kernel de Triton publicado en Hugging Face bajo la librería `kernels`. Implementa la suma residual fusionada que aplican las capas LoRA en los ecosistemas PEFT, TRL y Diffusers, es decir, la operación `y = x + (alpha/r) · B(A(x))` ejecutada en una sola pasada sobre memoria. Su autor es el usuario `thinkpadganesh` y el kernel se ha construido con la herramienta `kernel-factory`, un proyecto de código abierto del mismo autor.

El interés de esta pieza reside en que reduce el cuello de botella de memoria típico de LoRA: en lugar de materializar la salida de la proyección LoRA y sumarla después a la activación residual, se fusionan ambas operaciones en un único kernel de Triton con tres modos de ejecución (inferencia, entrenamiento con forward y backward, y captura mediante `torch.compile(fullgraph=True)`). Los benchmarks publicados en la model card, medidos en una NVIDIA L4 con HBM en frío y purga de L2 de 256 MB, muestran aceleraciones de entre 5,5x y 8,7x respecto a la ejecución eager en cargas de `bfloat16`.

La ficha se publicó el 30 de diciembre de 2026 y, en el momento de la consulta, no registra descargas ni likes. No es un modelo entrenado: no tiene pesos, vocabulario, ventana de contexto ni capacidades generativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: kernel de Triton, no es un modelo neuronal |
| Parametros totales | No disponible (no hay pesos) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No disponible; los benchmarks se publican en `bfloat16` |
| Idiomas soportados | No aplica |
| Licencia | No disponible |
| Formato de pesos | No disponible; se distribuye como código de kernel, no como safetensors ni GGUF |

## Arquitectura y entrenamiento

El artefacto es un kernel escrito en Triton y generado con `kernel-factory`, orientado a fusionar la suma residual de las capas LoRA. Expone tres modos: un modo de inferencia, un modo de entrenamiento que cubre forward y backward, y un modo compatible con `torch.compile` en configuración `fullgraph=True`. La fusión evita las escrituras y lecturas intermedias en HBM propias de la ejecución eager de PEFT, lo que explica las aceleraciones comunicadas.

Los benchmarks se han medido en una NVIDIA L4 con HBM en frío y purga de L2 de 256 MB, en `bfloat16`, sobre dos configuraciones de LoRA: una de 4096x4096 con rango 32 y otra de 4096x14336 con rango 64. No se ha publicado información sobre el número de tokens de entrenamiento, la composición de datasets ni procesos de RLHF o DPO, porque el elemento no entrena ni ajusta ningún modelo.

## Capacidades

- Fusión de la operación `y = x + (alpha/r) · B(A(x))` para capas LoRA de PEFT, TRL y Diffusers.
- Tres modos de ejecución: inferencia, entrenamiento con forward y backward, y captura con `torch.compile(fullgraph=True)`.
- Compatibilidad declarada con capas LoRA de rango configurable (r=32 y r=64 en los benchmarks publicados).
- Ejecución en `bfloat16` y orientación a GPU NVIDIA (los benchmarks son en L4).
- Generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes y capacidades multilingües: no disponibles, al no tratarse de un modelo de lenguaje.

## Casos de uso

- Entrenamiento de modelos con LoRA: sustituir la suma residual eager de PEFT por el kernel en modo entrenamiento reduce el coste de forward y backward en cada capa adaptada, con una mejora de 5,5x a 5,7x medida en L4.
- Ajuste fino de modelos de difusión con Diffusers: las capas LoRA sobre atención y proyecciones se benefician de la fusión en el bucle de entrenamiento del UNet o del DiT.
- Inferencia con adaptadores LoRA conmutables: el modo de inferencia reduce el coste de aplicar el adaptador por token, con factores de 8,6x a 8,7x frente a eager en los casos medidos.
- Integración en pipelines compilados: el modo `fullgraph=True` evita rupturas de grafo en `torch.compile` y mantiene la fusión sin caer a implementaciones eager.
- Porción específica de RLHF con TRL: los backends de PEFT que alimentan los loops de TRL pueden sustituir sus sumas residuales por el kernel para reducir el tiempo de paso en entrenamiento supervisado y preferencias.
- Benchmarking interno de kernels: útil como referencia de comparación al medir la consecución de ancho de banda en memoria (75,0-75,1% de pico en los casos publicados) en GPUs como la L4.

## Benchmarks y rendimiento

| Carga (`bfloat16`, Cold-HBM L4) | Eager | Inference | Compile (`fullgraph`) | Training (fwd+bwd) | Ancho de banda pico |
|---|---:|---:|---:|---:|---:|
| `peft_lora_4096x4096_r32` | 2.601 ms | 0.300 ms (8,7x) | 0.300 ms (8,7x) | 0.780 ms (5,7x) | 75,1% |
| `peft_lora_4096x14336_r64` | 9.087 ms | 1.055 ms (8,6x) | 1.047 ms (8,7x) | 2.981 ms (5,5x) | 75,0% |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible; este artefacto no es un modelo evaluable con esas pruebas.

## Requisitos de hardware

- GPU NVIDIA con soporte de Triton y BF16; los benchmarks se han medido en una NVIDIA L4.
- VRAM: no disponible de forma explícita; la carga depende de las dimensiones de la capa LoRA, no de pesos propios del artefacto.
- Compatibilidad con GPUs de consumo (RTX 4090, RTX 3090) no está confirmada en la model card.
- Despliegue: como kernel de PyTorch/Triton dentro de PEFT, TRL o Diffusers; no aplica a vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: disponibles solo para los dos casos de benchmark anteriores (ver tabla).

## Comparativa con modelos similares

| Kernels comparables | Función | Licencia | Disponibilidad |
|---|---|---|---|
| `fused-lora-add` (este artefacto) | Suma residual de LoRA con tres modos | no disponible | Hugging Face, librería `kernels` |
| Implementaciones eager de PEFT | Suma residual sin fusión | Apache-2.0 en PEFT, no confirmado en este artefacto | Hugging Face, GitHub |
| Otros kernels fusionados de LoRA | no disponible | no disponible | no disponible |

No se dispone de una comparativa con kernels equivalentes publicados en la model card.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto ni ofrece capacidades de razonamiento o multilingües.
- La licencia no está declarada; no puede asumirse uso comercial sin confirmación con el autor.
- Los datos de rendimiento proceden de una sola GPU (NVIDIA L4) y de dos configuraciones específicas; su extrapolación a otras GPUs o a otros rangos y dimensiones de LoRA no está verificada.
- No se detallan requisitos mínimos de versión de Triton, PyTorch ni CUDA.
- Ni el repositorio de `kernel-factory` ni el propio artefacto registran descargas o validación de terceros en el momento de la consulta.
- Al integrarse en pipelines de entrenamiento hay que revisar la compatibilidad del modo `fullgraph=True` con el resto del grafo compilado.

## Enlaces

- Hugging Face: https://huggingface.co/thinkpadganesh/fused-lora-add
- Repositorio de la herramienta de generación: https://github.com/gan3sh500/kernel-factory
- PEFT, TRL y Diffusers (ecosistemas mencionados en la model card): no se proporcionan enlaces directos en la información disponible.
