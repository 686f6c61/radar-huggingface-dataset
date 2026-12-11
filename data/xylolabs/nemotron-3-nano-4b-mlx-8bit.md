# Xylolabs/Nemotron-3-Nano-4B-MLX-8bit

## Resumen

Nemotron-3-Nano-4B-MLX-8bit es una cuantizacion de 8 bits del modelo NVIDIA-Nemotron-3-Nano-4B-BF16 de NVIDIA, publicada por Xylolabs para su uso con la libreria MLX en hardware Apple Silicon. El modelo base pertenece a la familia Nemotron 3 en su variante "Nano" de aproximadamente 4.000 millones de parametros (3.973.556.832 exactos segun los pesos safetensors), y emplea la arquitectura propietaria `nemotron_h`, que requiere codigo personalizado (`custom_code`) para su carga.

El problema que resuelve esta publicacion concreta es el de permitir ejecutar un modelo de 4B en Macs con memoria unificada sin recurrir a BF16, manteniendo una fidelidad muy alta respecto al modelo original. Segun la model card, la cuantizacion se ha realizado con una tecnica de "Full-Hessian Block-OBS + Intra-Block GPTQ" que incluye refit de `lm_head`, y reporta divergencias KL muy bajas frente a la referencia BF16 en GPU.

Es relevante ahora porque la cuantizacion MLX de 8 bits ofrece un equilibrio entre tamano (4,22 GB) y fidelidad (top-1 del 98,51% en WikiText-2, 99,02% en chat) que la hace practica para inferencia local en equipos de consumo. No obstante, se trata de una conversion de terceros: la informacion disponible sobre arquitectura interna, datos de entrenamiento y capacidades proviene del modelo base de NVIDIA, no de esta publicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `nemotron_h` (requiere `custom_code`; transformer segun la familia Nemotron 3, detalles no disponibles) |
| Parametros totales | 3.973.556.832 (~4B) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 8 bits (MLX); el autor publica tambien variantes de 4 y 6 bits |
| Idiomas soportados | no disponible |
| Licencia | NVIDIA Nemotron Open Model License (codigo `configuration_nemotron_h.py` y `modeling_nemotron_h.py` bajo Apache-2.0) |
| Formato de pesos | MLX con safetensors; repo de 4,2 GB; tamano de la variante 8-bit 4,22 GB |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla del identificador `nemotron_h`, que implica el uso de codigo de modelado personalizado (los ficheros `configuration_nemotron_h.py` y `modeling_nemotron_h.py`, bajo Apache-2.0). No se especifican en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO. Tampoco se confirma si se trata de un transformer denso, un MoE o una arquitectura hibrida.

Lo que si documenta esta publicacion es el proceso de cuantizacion: una conversion a 8 bits mediante "Full-Hessian Block-OBS + Intra-Block GPTQ", con refit de la capa `lm_head`, realizada a partir del checkpoint BF16 `nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16` (revision `dfaf35de`). El autor reporta metricas de fidelidad frente a la referencia BF16 en GPU completa, incluyendo un control de auto-KL de `0.000000`.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`, tag `conversational`).
- Las capacidades especificas del modelo base (razonamiento, codigo, matematicas, tool calling, agentes, vision, modo thinking) no estan documentadas en la informacion proporcionada; deben consultarse en la model card de `nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16`.
- Soporte multilingue: no disponible.
- Capacidades especiales (vision, audio, decodificacion especulativa): no disponibles en la informacion proporcionada.

## Casos de uso

- Inferencia local en Mac con Apple Silicon: el formato MLX y el tamano de 4,22 GB permiten cargar el modelo en equipos con memoria unificada de 8-16 GB, usando la libreria MLX como runtime.
- Prototipado de chatbots en escritorio: al estar etiquetado como `conversational`, puede emplearse para asistentes locales de conversacion sin conexion, manteniendo los datos en el dispositivo.
- Evaluacion comparativa de cuantizaciones: la publicacion incluye metricas KL y top-1 frente a BF16, lo que la hace util para estudiar el impacto de la cuantizacion de 8 bits en un modelo de 4B.
- Desarrollo de aplicaciones offline en macOS: integrable en apps nativas que usen MLX, sin depender de servicios en la nube ni de GPU dedicadas.
- Pruebas de pipelines de generacion de texto: sirve como modelo de referencia ligero para validar flujos de inferencia antes de escalar a modelos mayores.
- Educacion e investigacion: modelo pequeno y de licencia abierta (con condiciones) para experimentar con tecnicas de cuantizacion y evaluar fidelidad respecto al original.

## Benchmarks y rendimiento

Metricas de fidelidad de la cuantizacion reportadas por el autor, medidas frente a la referencia BF16 en GPU completa:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 4,22 GB | 0,000684 | 98,51% | 0,000598 | 99,02% | 0,000621 | 98,77% | 7/7 |
| Xylolabs MLX 6-bit | 3,23 GB | 0,001836 | 97,63% | 0,001770 | 98,28% | 0,001746 | 97,82% | 7/7 |
| Xylolabs MLX 4-bit | 2,24 GB | 0,019778 | 92,65% | 0,020367 | 93,30% | 0,018886 | 92,78% | 7/7 |

No se han publicado en la informacion disponible resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K u otros) para el modelo base ni para esta cuantizacion.

## Requisitos de hardware

- VRAM/memoria estimada: 4,22 GB de pesos en 8 bits; en Apple Silicon se usa memoria unificada, por lo que se recomienda un minimo de 8 GB y preferiblemente 16 GB para dejar margen al contexto y al runtime.
- GPU recomendadas: el formato MLX esta pensado para Apple Silicon (series M1, M2, M3, M4). Para GPU NVIDIA seria necesario convertir a otro formato (por ejemplo, GGUF o safetensors nativos), no incluido en esta publicacion.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con memoria unificada suficiente; en GPU dedicadas no aplica directamente por el formato MLX.
- Opciones de despliegue: runtime MLX (libreria `mlx`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Nemotron-3-Nano-4B-MLX-8bit | ~4B | no disponible | MLX safetensors 8-bit | NVIDIA Nemotron Open Model License | Hugging Face (34 descargas) |
| Xylolabs/Nemotron-3-Nano-4B-MLX-6bit | ~4B | no disponible | MLX safetensors 6-bit | NVIDIA Nemotron Open Model License | Hugging Face |
| Xylolabs/Nemotron-3-Nano-4B-MLX-4bit | ~4B | no disponible | MLX safetensors 4-bit | NVIDIA Nemotron Open Model License | Hugging Face |
| nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16 | ~4B | no disponible | safetensors BF16 | NVIDIA Nemotron Open Model License | Hugging Face |

No se dispone en la informacion proporcionada de comparaciones con modelos de otros fabricantes (por ejemplo, Llama, Qwen o Gemma de tamano similar); por tanto, esa comparativa se considera no disponible.

## Limitaciones y advertencias

- Conversion de terceros: el modelo lo publica Xylolabs, no NVIDIA; la calidad del modelo base no queda garantizada por esta publicacion mas alla de las metricas de fidelidad de cuantizacion reportadas.
- Requiere `custom_code` (`nemotron_h`): no funcionara en runtimes genericos sin los ficheros de modelado incluidos; esto limita su portabilidad fuera de MLX.
- Formato MLX: orientado a Apple Silicon; no es directamente usable en GPU NVIDIA ni en servidores x86 convencionales sin conversion adicional.
- Licencia: NVIDIA Nemotron Open Model License, con condiciones especificas para uso comercial; es necesario revisar el texto completo antes de desplegar en produccion. El codigo de modelado es Apache-2.0.
- Idiomas soportados no documentados: no se puede asumir un rendimiento multilingue sin evaluacion previa.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; se recomienda evaluacion propia antes de uso en produccion.
- Longitud de contexto no disponible: limita la planificacion de casos de uso con documentos largos.
- Baja traccion: 34 descargas y 0 likes en el momento de la consulta, lo que reduce la validacion comunitaria de la conversion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-8bit
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Variante 4-bit: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-4bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-6bit
- Repositorio de la tecnica de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia NVIDIA Nemotron Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-nemotron-open-model-license/
- BENCHMARKS.md del autor: https://huggingface.co/Xylolabs/Nemotron-3-Nano-4B-MLX-8bit/blob/main/BENCHMARKS.md
