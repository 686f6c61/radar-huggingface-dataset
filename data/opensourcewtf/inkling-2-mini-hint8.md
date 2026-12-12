# OpensourceWTF/Inkling-2-Mini-HINT8

## Resumen

Inkling-2-Mini-HINT8 es un empaquetado cuantizado del modelo base Inkling-2-Mini, desarrollado por Thinking Machines Lab, publicado por el usuario OpensourceWTF. Se trata de una versión en formato HINT8v0, el prototipo original del formato HINT8, que consiste en int8 con rotación de Hadamard y escalas de fila en f32, diseñado específicamente para las unidades matriciales int8 de las GPU Apple de clase M5. El pack incluye el tronco del modelo, su cabeza LM y 11 de sus 24 capas de expertos en este formato.

El modelo base Inkling-2-Mini es un transformer con arquitectura de mezcla de expertos (MoE), según se deduce de la referencia a "capas de expertos" en la model card. El pack cuantizado tiene 38.716.136.104 parámetros totales según los safetensors, y el repositorio ocupa 22,2 GB, lo que corresponde a una cuantización int8 con un peso efectivo de aproximadamente 6,5 bits por parámetro. La ventana de contexto es de al menos 1M tokens, según los datos de rendimiento publicados.

La relevancia de este pack es doble: por un lado, demuestra el rendimiento de la cuantización int8 con rotación de Hadamard en hardware Apple M5, con mejoras de hasta 2,87× en prefill y 1,57× en decodificación frente al release original en 5,9 bpw; por otro, sirve como referencia para el despliegue de modelos MoE de gran tamaño en entornos con memoria unificada. El pack es con pérdida (lossy) respecto al release original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), según referencia a capas de expertos |
| Parámetros totales | 38.716.136.104 |
| Parámetros activos | no disponible |
| Longitud de contexto | hasta 1M tokens (probado en benchmarks) |
| Tipos de cuantización | HINT8v0 (int8 con rotación de Hadamard y escalas de fila f32); peso efectivo ~6,5 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (pack HINT8v0) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea una arquitectura transformer con mezcla de expertos (MoE), ya que la model card menciona explícitamente "24 capas de expertos" de las cuales 11 están cuantizadas en este pack. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación técnica destacable de este pack es el formato HINT8v0: int8 con rotación de Hadamard aplicada antes de la cuantización y escalas de fila en f32, orientado a las unidades matriciales int8 de las GPU Apple M5. El pack fue generado por el plugin de CommunityServe `inkling2_hint8` y se sirve mediante mlx-serve con el preset `int8` y el drafter DFlash2 (con proyecciones de 4 bits), lo que sugiere decodificación especulativa.

## Capacidades

- Generación de texto y razonamiento: el modelo base es un modelo de lenguaje de propósito general; el pack conserva estas capacidades con pérdida respecto al release.
- Procesamiento de contexto largo: soporta y ha sido probado hasta 1M tokens, con degradación progresiva del rendimiento.
- Entrada de imagen: la model card indica que la entrada de imagen requiere el PR #1602 de mlx-serve, lo que implica capacidades multimodales (visión) en el modelo base.
- Decodificación especulativa: integra el drafter DFlash2 para acelerar la generación.
- Servicio concurrente: soporta múltiples peticiones simultáneas con el flag `--prefill-decode-share 0`.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de pensamiento (thinking): el release original incluía razonamiento por defecto en aproximadamente el 40% de sus salidas; el pack no documenta un modo thinking explícito.

## Casos de uso

- Despliegue en hardware Apple M5: el pack está optimizado para las unidades matriciales int8 de las GPU M5, con un rendimiento medido de 235,8 tok/s en decodificación y 13.921 tok/s en prefill a 16K tokens en un M5 Ultra de 512 GB. Es adecuado para servir el modelo en estaciones de trabajo Mac con memoria unificada grande.
- Procesamiento de documentos largos: con contexto de hasta 1M tokens, permite analizar libros completos, bases de código extensas o expedientes jurídicos en una sola pasada, aunque con latencia elevada (580 s de TTFT a 1M tokens).
- Servicio concurrente de múltiples usuarios: con 8 streams simultáneos alcanza 415,39 tok/s agregados en decodificación int8, lo que lo hace viable para equipos pequeños que comparten una estación Mac.
- Asistencia de código en local: el modelo base está orientado a tareas de codificación (los benchmarks usan una "escalera de contexto de código"), y el pack permite ejecutarlo localmente sin depender de la nube.
- Investigación en cuantización: sirve como referencia reproducible para estudiar el impacto de HINT8v0 frente al release en 5,9 bpw, con métricas de KLD contra una referencia BF16.
- Prototipado de aplicaciones multimodales: con el PR de mlx-serve para entrada de imagen, permite experimentar con visión y lenguaje en un entorno local Apple.
- Evaluación de decodificación especulativa: el drafter DFlash2 integrado permite medir el impacto de la decodificación especulativa en un MoE cuantizado.

## Benchmarks y rendimiento

Los datos publicados miden rendimiento de inferencia, no calidad en benchmarks académicos. Se presentan a continuación los resultados de rendimiento en un M5 Ultra de 512 GB, una petición a la vez, greedy, comparando este pack (HINT8v0) con el release en 5,9 bpw sobre mlx-serve estándar:

| Tamaño contexto | Prefill HINT8v0 (tok/s) | Prefill release (tok/s) | Decode greedy HINT8v0 (tok/s) | Decode greedy release (tok/s) | TTFT HINT8v0 (s) | Pico memoria HINT8v0 (GB) |
|---|---:|---:|---:|---:|---:|---:|
| 1K | 7.695 | 3.575 | 245,5 | 163,5 | 0,20 | 37,4 |
| 2K | 11.612 | 4.538 | 228,5 | 179,1 | 0,22 | 38,1 |
| 4K | 13.644 | 5.091 | 229,4 | 186,8 | 0,34 | 39,5 |
| 8K | 14.602 | 5.231 | 240,9 | 178,3 | 0,60 | 41,9 |
| 16K | 13.921 | 4.858 | 235,8 | 150,3 | 1,22 | 42,0 |
| 32K | 12.617 | 4.186 | 249,2 | 145,7 | 2,65 | 42,7 |
| 64K | 10.761 | 3.252 | 240,1 | 128,1 | 6,18 | 43,7 |
| 128K | 8.227 | 2.235 | 220,6 | 74,8 | 16,00 | 46,0 |
| 256K | 5.474 | 1.364 | 193,6 | 56,3 | 48,00 | 50,5 |
| 512K | 3.229 | 763,9 | 153,3 | 30,6 | 162,60 | 59,3 |
| 1M | 1.780 | 412,4 | 84,8 | 19,1 | 580,20 | 76,5 |

Rendimiento con múltiples peticiones simultáneas (prompts de 21–23K tokens, greedy, 2.048 tokens de salida):

| Streams | Decode agregado int8 (tok/s) | Decode agregado exacto (tok/s) | Total span int8 / exacto (tok/s) | Prefill agregado int8 / exacto (tok/s) |
|---|---:|---:|---:|---:|
| 1 | 184,97 | 182,19 | 185,2 / 182,4 | 12.538 / 7.875 |
| 2 | 231,63 | 239,97 | 184,9 / 183,1 | 6.428 / 5.211 |
| 4 | 311,19 | 305,53 | 209,4 / 200,2 | 5.344 / 4.607 |
| 8 | 415,39 | 409,29 | 244,7 / 225,6 | 5.295 / 4.235 |

Pico de memoria en concurrencia: 52,1 GB para int8 y 40,4 GB para el release exacto. No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el pack ocupa 22,2 GB en disco; en inferencia el pico medido es de 37,4 GB a 1K tokens, 42,0 GB a 16K, 46,0 GB a 128K, 59,3 GB a 512K y 76,5 GB a 1M tokens. En concurrencia de 8 streams, 52,1 GB.
- GPU recomendadas: Apple M5 Ultra de 512 GB es el hardware de referencia. El formato HINT8v0 está diseñado para las unidades matriciales int8 de las GPU Apple de clase M5.
- Cabe en GPU de consumo: no se dispone de datos para GPU NVIDIA de consumo; el formato está orientado a Apple Silicon. En un Mac con memoria unificada de 64 GB o superior podría caber para contextos moderados, aunque no está verificado en la información disponible.
- Opciones de despliegue: mlx-serve con el plugin `inkling2_hint8` de CommunityServe (PR #76, fusionado) y el preset `int8` con drafter DFlash2. Para entrada de imagen se requiere mlx-serve PR #1602. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 0,20 s a 1K tokens y 580,20 s a 1M; decodificación de 245,5 tok/s a 1K y 84,8 tok/s a 1M; prefill de 7.695 tok/s a 1K y 1.780 tok/s a 1M. En concurrencia de 8 streams, 415,39 tok/s agregados.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato/cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-HINT8 (este pack) | 38,7B | hasta 1M | HINT8v0 int8, ~6,5 bpw | Apache 2.0 | Hugging Face |
| Inkling-2-Mini (release original) | no disponible | hasta 1M | 5,9 bpw | Apache 2.0 | Hugging Face (thinkingmachines/Inkling-2-Mini) |
| oMLX 0.8.5 con release 5,9 bpw | no disponible | hasta 1M | 5,9 bpw | no disponible | software de inferencia |

La comparativa se limita al release original y a la pila oMLX, ya que no se dispone de información sobre otros modelos de la misma categoría. El pack HINT8v0 ofrece 2,87× el prefill y 1,57× el decode del release a 16K tokens, a costa de ser con pérdida y requerir más memoria en contextos largos (76,5 GB frente a los 40,4 GB del release exacto en concurrencia).

## Limitaciones y advertencias

- El pack es con pérdida (lossy) respecto al release original; la model card lo indica explícitamente y publica métricas de KLD contra una referencia BF16.
- Solo 11 de las 24 capas de expertos están en HINT8v0; el resto del modelo conserva otro formato, lo que puede introducir inconsistencias numéricas.
- El formato HINT8v0 está diseñado para las unidades matriciales int8 de las GPU Apple de clase M5; no es portable a otras arquitecturas sin conversión.
- El consumo de memoria crece notablemente con el contexto: 76,5 GB a 1M tokens, lo que limita su uso a equipos con memoria unificada muy grande.
- La latencia a contextos muy largos es elevada: 580 s de TTFT a 1M tokens y 162,6 s a 512K.
- La entrada de imagen requiere un PR no fusionado de mlx-serve (#1602), por lo que la funcionalidad multimodal puede no estar disponible de forma estable.
- El release original razonaba en aproximadamente el 40% de sus salidas incluso con thinking desactivado; el pack no documenta comportamiento de razonamiento.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos.
- Licencia Apache 2.0: permite uso comercial, pero el pack deriva de un modelo base cuya licencia también es Apache 2.0 según los metadatos.
- El número de descargas (24) y likes (0) es muy bajo, lo que sugiere poca validación comunitaria del pack.

## Enlaces

- Hugging Face: https://huggingface.co/OpensourceWTF/Inkling-2-Mini-HINT8
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Plugin CommunityServe (PR #76): https://github.com/CommunityServe/plugins/pull/76
- mlx-serve PR #1602 (entrada de imagen): https://github.com/ddalcu/mlx-serve/pull/1602
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Imagen de rendimiento 16K: https://huggingface.co/OpensourceWTF/Inkling-2-Mini-HINT8/resolve/main/assets/hint8v0-16k-card.png
- Gráfico de barrido de contexto (greedy): https://huggingface.co/OpensourceWTF/Inkling-2-Mini-HINT8/resolve/main/assets/hint8v0-sweep-greedy.png
- Gráfico de barrido de contexto (card sampling): https://huggingface.co/OpensourceWTF/Inkling-2-Mini-HINT8/resolve/main/assets/hint8v0-sweep-card.png
- Demo de 8 streams: https://huggingface.co/OpensourceWTF/Inkling-2-Mini-HINT8/resolve/main/assets/hint8v0-8-streams-live.png
- Resultado de 8 streams: https://huggingface.co/OpensourceWTF/Inkling-2-Mini-HINT8/resolve/main/assets/hint8v0-8-streams-result.png
