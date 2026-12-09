# nif0/Qwen3-VL-8B-W4A8-GPTQ-ConvRot

## Resumen

Este repositorio contiene una cuantizacion GPTQ W4A8 del codificador de texto Qwen3-VL-8B, derivada del modelo base Qwen/Qwen3-VL-8B-Instruct y preparada especificamente para su uso como text encoder en ComfyUI dentro del pipeline Qwen-Image 2.1. El autor es nif0, un publicador independiente, y la pieza de referencia es el fichero `qwen3vl_8b_bf16.safetensors` distribuido por Comfy-Org. No se trata de un modelo de proposito general nuevo, sino de una version comprimida y calibrada de un componente concreto de un pipeline de generacion de imagenes.

El problema que resuelve es el coste de memoria del codificador de texto: el original en bf16 ocupa aproximadamente el doble que esta version, y la alternativa W4A8 publicada por Comfy-Org degrada notablemente la fidelidad. Esta cuantizacion mantiene el mismo tamano de fichero que la W4A8 de Comfy-Org (6,31 GB) pero reduce el KL divergence frente al bf16 en un factor de 13,4, acercandose a la variante INT8 de Comfy-Org (9,35 GB) con dos tercios del tamano.

Es relevante porque es un reemplazo directo (drop-in): mismos nombres de tensor, dtypes, formas y configuracion `comfy_quant` por capa, misma velocidad, y se coloca en `models/text_encoders`. Para desarrolladores que despliegan Qwen-Image en ComfyUI con VRAM ajustada, ofrece una relacion tamano-fidelidad mejor que las opciones previas del ecosistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-VL, codificador de texto con torre de vision) |
| Parametros totales | 8B (heredados del modelo base Qwen3-VL-8B-Instruct) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A8 GPTQ en base ConvRot (Hadamard de grupo, tamano 256) en 252 lineales de atencion y MLP; `lm_head` y embeddings en int8 ConvRot; torre de vision en bf16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (6,31 GB) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-VL-8B-Instruct, un transformer multimodal con torre de vision y codificador de texto. Esta publicacion no reentrena el modelo: aplica cuantizacion GPTQ en la base ConvRot (transformada de Hadamard por grupos de tamano 256) sobre las 252 capas lineales de atencion y MLP, con pesos de 4 bits y tamano de grupo 16. El error ponderado por la Hessiana es 0,15 veces el de un redondeo simple (round-to-nearest), lo que indica una calibracion efectiva.

La calibracion se realizo con 476 prompts de estilo Stable Diffusion, prompts largos, captioning, algo de texto wiki y codigo, envueltos en la plantilla texto-a-imagen de Qwen-Image. Se mantienen en mayor precision el `lm_head` y los embeddings (int8 ConvRot) y la torre de vision (bf16), igual que en el fichero de Comfy-Org. No se documentan datos sobre el entrenamiento original del modelo base (tokens, composicion del dataset, RLHF/DPO) en la informacion disponible.

## Capacidades

- Generacion de texto y representaciones de codificador de texto para condicionamiento en pipelines de generacion de imagenes.
- Capacidades multimodales heredadas del modelo base Qwen3-VL-8B-Instruct (vision y lenguaje), aunque en este contexto se emplea como text encoder.
- Razonamiento y comprension de prompts largos y descriptivos, segun la calibracion con prompts de estilo SD y captioning.
- Integracion directa en ComfyUI mediante comfy-kitchen, con la misma configuracion por capa que el fichero oficial.
- Compatibilidad de reemplazo directo con `qwen3vl_8b_w4a8.safetensors` de Comfy-Org.
- Soporte de tool calling, agentes o modo thinking: no disponible en la informacion proporcionada (el modelo base los soporta, pero esta ficha no documenta su comportamiento tras la cuantizacion).

## Casos de uso

- Generacion de imagenes en ComfyUI con VRAM limitada: sustituir el codificador bf16 o la W4A8 de Comfy-Org por este fichero en `models/text_encoders` mantiene el mismo tamano y velocidad que la W4A8 pero con mucha mayor fidelidad, permitiendo ejecutar Qwen-Image en GPUs con menos memoria.
- Pipelines de texto-a-imagen en produccion: al ser drop-in y conservar nombres y formas de tensor, se puede desplegar sin cambios en flujos existentes que ya usan la W4A8 oficial, reduciendo la degradacion de condicionamiento.
- Prototipado e investigacion en entornos de una sola GPU: el fichero de 6,31 GB cabe en GPUs de consumo con 12-16 GB de VRAM junto con otros componentes del pipeline, facilitando experimentos sin infraestructura de datacenter.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para medir el impacto de GPTQ con ConvRot frente a INT8 y W4A8 en la calidad final de imagen, aunque el autor no mide calidad a nivel de imagen.
- Despliegue de captioning y condicionamiento de prompts largos: la calibracion incluye prompts largos y captioning, por lo que es adecuado para flujos que alimentan descripciones extensas al generador.
- Integracion en flujos de Comfy-Org Qwen-Image 2.1: al compartir configuracion `comfy_quant` por capa, encaja en los nodos y scripts oficiales sin adaptaciones.

## Benchmarks y rendimiento

Metricas frente al codificador bf16 sobre 250 prompts de validacion (estilo SD, largos, captions y wiki), usando las operaciones reales de `comfy_kitchen`:

| Modelo | Tamano | KL vs bf16 | Top-1 agree | Hidden cosine | Hidden error |
|---|---|---|---|---|---|
| Este repo (GPTQ W4A8) | 6,31 GB | 0,0310 | 95,0% | 0,9957 | 8,0% |
| Comfy-Org INT8 ConvRot | 9,35 GB | 0,0225 | 95,2% | 0,9978 | 5,7% |
| Comfy-Org W4A8 | 6,31 GB | 0,4168 | 78,8% | 0,9482 | 30,2% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor indica explicitamente que no se midio la calidad a nivel de imagen.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero pesa 6,31 GB; se necesita ademas memoria para activaciones y para el resto del pipeline Qwen-Image.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: si, el fichero de 6,31 GB es compatible con GPUs de 12-16 GB de VRAM, aunque el pipeline completo requiere mas memoria.
- Opciones de despliegue: ComfyUI con comfy-kitchen (via oficial); no se documentan otros backends como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: el autor afirma misma velocidad que la W4A8 de Comfy-Org; no se publican cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Tamano fichero | KL vs bf16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este repo (GPTQ W4A8) | 8B | 6,31 GB | 0,0310 | apache-2.0 | Hugging Face |
| Comfy-Org W4A8 | 8B | 6,31 GB | 0,4168 | no disponible | Hugging Face |
| Comfy-Org INT8 ConvRot | 8B | 9,35 GB | 0,0225 | no disponible | Hugging Face |

No se dispone de datos sobre longitud de contexto ni rendimiento en benchmarks estandar para las alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- No se ha medido la calidad a nivel de imagen; las metricas cubren solo las 252 capas lineales de atencion y MLP, con `lm_head` y embeddings en bf16 en las tres ejecuciones comparadas.
- El modelo esta pensado como text encoder para ComfyUI/Qwen-Image, no como modelo de proposito general; su uso fuera de ese pipeline no esta validado.
- La cuantizacion introduce degradacion residual: KL de 0,0310 y error de estado oculto del 8,0% frente al bf16.
- Sesgos conocidos: no disponibles en la informacion proporcionada; se heredan los del modelo base Qwen3-VL-8B-Instruct.
- Riesgo de alucinacion: no evaluado en esta publicacion.
- Restricciones de licencia: apache-2.0, uso comercial permitido; conviene verificar la licencia del modelo base y de los componentes de Comfy-Org.
- El repositorio tiene 0 descargas en el momento de la consulta, por lo que no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/nif0/Qwen3-VL-8B-W4A8-GPTQ-ConvRot
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Pipeline de referencia: https://huggingface.co/Comfy-Org/Qwen-Image-2.1
