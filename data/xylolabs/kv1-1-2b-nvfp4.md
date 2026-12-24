# Xylolabs/KV1-1.2B-NVFP4

## Resumen

KV1-1.2B-NVFP4 es una cuantizacion en formato NVFP4 (4 bits, pesos con escalas FP8 de bloque) del modelo klein-ml/KV1-1.2B, publicada por Xylolabs. El modelo original es un transformer de 1.2B de parametros de la familia de arquitecturas LFM2, orientado a generacion de texto conversacional. Esta version reduce el peso total del checkpoint a 0,85 GB en disco, lo que permite desplegarlo en GPUs con muy poca memoria.

La cuantizacion se ha realizado con OBS/GPTQ de NVIDIA ModelOpt en grupos de 16 pesos, con escalas FP4 globales compartidas entre las proyecciones que vLLM fusiona. El formato requiere kernels NVFP4, disponibles en vLLM 0.35.0 o superior sobre GPUs NVIDIA Blackwell (H200, DGX Spark). Es relevante porque demuestra que un modelo de 1.2B puede servirse con precision 4 bits manteniendo solo un 0,2 puntos de aumento de perplejidad en WikiText-2 frente a BF16.

La ficha describe esta variante cuantizada; el modelo base klein-ml/KV1-1.2B, su entrenamiento y su licencia se documentan en la model card upstream enlazada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia LFM2, segun los tags del repositorio) |
| Parametros totales | 1.2B (segun el nombre del checkpoint; el recuento del Hub no es sobre el checkpoint cuantizado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A16, 4 bits con escalas FP8 de bloque de 16 pesos), generada con ModelOpt OBS/GPTQ |
| Idiomas soportados | no disponible |
| Licencia | other (heredada de la revision upstream fijada, 56695c436711) |
| Formato de pesos | safetensors (transformers, custom_code, modelopt) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base: un transformer de 1.2B de parametros etiquetado como `lfm2`, preparado para generacion de texto conversacional. El entrenamiento, el dataset y los metodos de alineacion del modelo original no se detallan en la informacion disponible; estan documentados en la model card upstream de klein-ml/KV1-1.2B, fijada en la revision 56695c436711.

La innovacion de esta variante es la cuantizacion. Se cuantizo a NVFP4 con OBS/GPTQ en grupos de 16 pesos, fusionando las proyecciones que vLLM combina para que compartan escalas FP4 globales. Los archivos solo cuantizan pesos (sin escalas de activacion), de modo que las activaciones permanecen en 16 bits (W4A16). Se ofrecen comparativas frente a la configuracion con activaciones de 4 bits, que empeora la perplejidad (34,3 frente a 32,4 en WikiText-2 en DGX Spark).

## Capacidades

- Generacion de texto conversacional multi-turno (pipeline `text-generation`, tag `conversational`).
- Ejecucion en vLLM mediante `--quantization modelopt_fp4` con kernels NVFP4.
- Razonamiento y codigo: no se detallan capacidades especificas en la informacion disponible.
- Tool calling / function calling: no disponible.
- Agentes y razonamiento de multiples pasos: no disponible.
- Capacidades multilingues: no disponibles (el Hub no indica idiomas).
- Capacidades especiales (thinking mode, vision, audio): no disponibles.

## Casos de uso

- Despliegue en GPU de muy baja memoria: con 0,85 GB de pesos, el modelo puede servirse en GPUs workstation o consumer Blackwell o en nodos DGX Spark, lo que facilita entornos de desarrollo sin acceso a H100/H200.
- Servicio conversacional de baja latencia: el formato W4A16 reduce el ancho de banda de memoria frente a BF16, adecuado para chat de bajo coste con carga baja o media.
- Experimentacion e investigacion sobre cuantizacion NVFP4: el repo publica KL, perplejidad y acuerdos top-1 por tamano de archivo (BENCHMARKS.md, accuracy-by-size.csv), lo que sirve como referencia para validar pipelines de cuantizacion propios.
- Evaluacion de despliegue con vLLM: el comando oficial `vllm serve Xylolabs/KV1-1.2B-NVFP4 --quantization modelopt_fp4` permite integrar el modelo en infraestructura vLLM ya existente (endpoint compatible).
- Generacion de respuestas cortas y clasificacion ligera en entornos con presupuesto de VRAM minimo (menos de 2 GB), gracias a que el checkpoint pesa menos de 1 GB.
- Comparativa de calidad de cuantizacion en produccion: la tabla de KL frente a BF16 (0,03932 de media, 89,87% de acuerdo top-1) permite fijar umbrales de aceptacion antes de sustituir un modelo BF16 por esta version.

## Benchmarks y rendimiento

Metricas publicadas en la model card: divergencia KL y acuerdo top-1 frente a BF16 sobre 80 ventanas de WikiText-2 de 512 tokens, 39 de chat y 40 held-out, con las escalas aplicadas por vLLM.

| Metrica | Valor |
|---|---|
| Tamano del checkpoint | 0,85 GB |
| WikiText-2 KL | 0,03725 |
| Chat KL | 0,03810 |
| Held-out KL | 0,04261 |
| KL media | 0,03932 |
| Acuerdo top-1 | 89,87% |
| Respuestas correctas (test de 7) | 6/7 (BF16: 7/7) |

| Servido en vLLM | Redondeo | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---|---:|---:|
| Xylolabs NVFP4, NVIDIA H200 | solo pesos | 32,4 | 16,6 |
| BF16, NVIDIA H200 | - | 30,9 | 16,3 |
| Xylolabs NVFP4, NVIDIA DGX Spark | solo pesos | 32,4 | 16,6 |
| BF16, NVIDIA DGX Spark | - | 30,9 | 16,3 |

Con activaciones de 4 bits adicionales, la perplejidad en DGX Spark sube a 34,3 y 17,6.

## Requisitos de hardware

- Peso del checkpoint: 0,85 GB, por debajo de 1 GB en disco (repo de 0,9 GB).
- VRAM estimada: aproximadamente 1-2 GB para los pesos cuantizados; no se disponen datos sobre memoria de KV cache ni contexto maximo para estimar el total en servicio.
- GPUs recomendadas: NVIDIA H200 y NVIDIA DGX Spark, segun las pruebas publicadas, por requerir soporte de kernels NVFP4.
- GPU consumer: no confirmado. El soporte NVFP4 en consumer depende de GPU Blackwell con kernels compatibles; no hay datos de pruebas en RTX 4090 (Ada Lovelace, sin NVFP4 nativo).
- Opciones de despliegue: vLLM 0.35.0 o superior con `--quantization modelopt_fp4`; no se menciona soporte en llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Estado |
|---|---|---|---|---|---|
| Xylolabs/KV1-1.2B-NVFP4 | 1.2B | no disponible | NVFP4 (safetensors, ModelOpt) | other | Cuantizacion de KV1-1.2B |
| klein-ml/KV1-1.2B | 1.2B | no disponible | BF16 (safetensors) | other | Modelo base upstream |
| Quantizaciones alternativas del mismo base | 1.2B | no disponible | no disponible | other | Referenciadas en BENCHMARKS.md del repo |

No se dispone de modelos comparables de terceros con datos de rendimiento verificables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo funciona con kernels NVFP4 (vLLM 0.35.0 o superior), lo que restringe el despliegue a GPUs NVIDIA con soporte FP4 (H200, DGX Spark).
- La cuantizacion introduce degradacion: perplejidad WikiText-2 de 32,4 frente a 30,9 en BF16 (un 4,8% superior) y acuerdo top-1 del 89,87%.
- Con activaciones de 4 bits adicionales la degradacion es mayor: perplejidad de 34,3 frente a 32,4.
- Los archivos no incluyen escalas de activacion; no serviran para configuraciones que requieran cuantizar activaciones en el mismo formato.
- Las proyecciones fusionadas por vLLM comparten escalas FP4 globales; versiones de vLLM con fusion distinta pueden afectar a la calidad.
- Licencia `other` heredada del modelo upstream: revisar las condiciones antes de uso comercial.
- Idiomas soportados no declarados; riesgo de comportamiento deficiente fuera del idioma principal del modelo base.
- Riesgo de alusionaciones y sesgos: no documentado en la informacion disponible.
- Longitud de contexto no disponible, lo que impide planificar aplicaciones que requieran ventanas largas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/KV1-1.2B-NVFP4
- Modelo base: https://huggingface.co/klein-ml/KV1-1.2B
- Revision upstream fijada: https://huggingface.co/klein-ml/KV1-1.2B/tree/56695c436711cd6af059b84aa9d63cf0cc80866c
- Model card upstream: https://huggingface.co/klein-ml/KV1-1.2B/blob/56695c436711cd6af059b84aa9d63cf0cc80866c/README.md
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/kv1-1.2b-nvfp4/
- vLLM: https://github.com/vllm-project/vllm
- Repositorio de utilidades de cuantizacion (imagenes de marca): https://github.com/XylolabsInc/tensix-bfp-gptq
