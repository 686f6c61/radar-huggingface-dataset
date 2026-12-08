# Xylolabs/KV1-1.2B-NVFP4

## Resumen

KV1-1.2B-NVFP4 es una version cuantizada en formato NVFP4 (FP4 de NVIDIA) del modelo base klein-ml/KV1-1.2B, publicada por Xylolabs. Se trata de un checkpoint de pesos de 1.170.340.608 parametros (aproximadamente 1,2 mil millones) orientado a generacion de texto conversacional, construido sobre la arquitectura LFM2 (segun los tags del repositorio) y empaquetado para su uso con transformers y vLLM. El repositorio ocupa 0,9 GB, lo que refleja la compresion propia de la cuantizacion a 4 bits.

El modelo resuelve el problema de desplegar un LLM de ~1,2B con huella de memoria reducida: los pesos se almacenan en FP4 con grupos de 16 pesos, y las proyecciones fusionadas por vLLM comparten escalas FP4 globales. La cuantizacion se realizo con ModelOpt y emplea tecnicas de Full-Hessian Block-OBS e intra-block GPTQ, lo que permite mantener una fidelidad alta respecto al modelo BF16 original en tareas de generacion.

Es relevante ahora porque demuestra un flujo de cuantizacion FP4 con aceleracion nativa en hardware Blackwell (W4A4) y compatibilidad con Hopper mediante kernel weight-only (W4A16). El checkpoint esta pensado para servir con vLLM 0.34.0 o superior, con `--quantization modelopt_fp4`. La licencia es "other", heredada de la revision upstream fijada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LFM2 (segun tag del repositorio); transformer con codigo personalizado (`custom_code`) |
| Parametros totales | 1.170.340.608 (~1,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de servicio usa `--max-model-len 1024` |
| Tipos de cuantizacion | NVFP4 (FP4 de 4 bits, grupos de 16 pesos); variantes W4A16 y W4A4 |
| Idiomas soportados | no disponible |
| Licencia | other (heredada de la revision upstream fijada) |
| Formato de pesos | safetensors (cuantizados, 8-bit en tags; ~0,851 GB segun tabla de precision) |

## Arquitectura y entrenamiento

El modelo base klein-ml/KV1-1.2B se describe mediante el tag `lfm2`, lo que apunta a la familia de arquitecturas LFM2. El checkpoint aqui publicado no reentrena el modelo: es una cuantizacion del revision `56695c436711` del repositorio upstream. La cuantizacion se realizo con ModelOpt y emplea Full-Hessian Block-OBS junto con GPTQ intra-bloque con grupos de 16 pesos. Las proyecciones que vLLM fusiona comparten sus escalas FP4 globales, un detalle de implementacion que evita desalineaciones al servir.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base, ya que la model card de esta cuantizacion remite a la del upstream sin detallarlo. La innovacion tecnica destacable es el propio esquema NVFP4: permite W4A4 (activaciones tambien en FP4) con aceleracion nativa en Blackwell, y W4A16 (solo pesos en FP4, activaciones en BF16) en Hopper mediante `HummingNvFp4LinearKernel`. El autor indica que el modelo genero texto coherente en dos prompts greedy, con 8 y 0 tokens coincidentes antes de divergir del BF16 respectivamente, lo que sugiere una fidelidad limitada en generacion larga.

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y generacion de codigo: no confirmado explicitamente en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (idiomas no declarados).
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Inferencia cuantizada FP4 con kernels nativos en Blackwell y weight-only en Hopper.

## Casos de uso

- Servicio conversacional de baja latencia en GPU Blackwell: el checkpoint W4A4 aprovecha la aceleracion FP4 nativa para reducir el coste por token en despliegues de atencion al cliente con turnos cortos.
- Prototipado en una sola GPU de consumo: con ~0,851 GB de pesos, cabe holgadamente en GPUs de gama media y permite iterar sobre prompts y plantillas sin infraestructura dedicada.
- Evaluacion de pipelines de cuantizacion: util como referencia para medir la degradacion KL frente a BF16 en tareas de WikiText-2, chat y texto reservado.
- Despliegue en vLLM con `--quantization modelopt_fp4`: integrable en entornos que ya sirven modelos con la API compatible de OpenAI.
- Generacion de texto en el borde o en contenedores con memoria limitada: el tamano reducido del repo (0,9 GB) facilita el empaquetado en imagenes pequenas.
- Fine-tuning o destilado sobre el modelo base: al ser una cuantizacion del upstream, sirve para comparar el comportamiento del base frente a la version FP4 antes de decidir el formato de produccion.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion (KL y top-1 frente a BF16), no benchmarks de capacidad (MMLU, HumanEval, GSM8K). Se reproducen a continuacion:

| Variante | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Mean KL | Greedy answers |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| NVFP4-W4A16 | 0,851 GB | 0,032148 | 90,55% | 0,030247 | 91,93% | 0,035745 | 90,17% | 0,032713 | 20/33 |
| NVFP4-W4A4 | 0,851 GB | 0,104894 | 83,11% | 0,076077 | 86,94% | 0,107665 | 83,61% | 0,096212 | 21/33 |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,85 GB solo de pesos; con overhead de activaciones y cache KV, un presupuesto de 2-4 GB es realista para contextos cortos.
- GPU recomendadas: NVIDIA Blackwell para W4A4 nativo; NVIDIA Hopper (H100) para W4A16 con `HummingNvFp4LinearKernel`.
- Cabe en GPU de consumo: si, por el tamano de pesos; la aceleracion FP4 nativa depende de la generacion de GPU.
- Opciones de despliegue: vLLM 0.34.0 o superior con `--quantization modelopt_fp4`; transformers con `custom_code`. No se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor solo reporta que el modelo genero texto coherente en dos prompts greedy.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de capacidad para comparar con alternativas de la misma categoria. A modo de referencia estructural:

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/KV1-1.2B-NVFP4 | ~1,2B | no disponible | NVFP4 (W4A16/W4A4) | other | Hugging Face |
| klein-ml/KV1-1.2B (base) | ~1,2B | no disponible | BF16 | other | Hugging Face |
| Alternativas de ~1B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la informacion proporcionada modelos comparables con datos verificables.

## Limitaciones y advertencias

- Fidelidad limitada en generacion larga: el autor reporta 8 y 0 tokens coincidentes antes de divergir del BF16 en dos prompts greedy, lo que indica riesgo de desviacion temprana.
- La variante W4A4 degrada mas la precision que W4A16 (Mean KL 0,096 frente a 0,033; top-1 medio 83,6% frente a 90,2%).
- Sesgos conocidos: no disponibles; no se documentan evaluaciones de sesgo.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Idiomas: no declarados, por lo que no se puede garantizar cobertura multilingue.
- Licencia "other": es necesario revisar los terminos de la revision upstream fijada antes de uso comercial.
- Dependencia de hardware: la aceleracion FP4 nativa requiere Blackwell; en otras GPU el rendimiento puede no reflejar las ventajas del formato.
- Contexto: la model card no declara longitud de contexto y el ejemplo de servicio limita a 1024 tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/KV1-1.2B-NVFP4
- Modelo base: https://huggingface.co/klein-ml/KV1-1.2B
- Revision upstream fijada: https://huggingface.co/klein-ml/KV1-1.2B/tree/56695c436711cd6af059b84aa9d63cf0cc80866c
- Model card upstream: https://huggingface.co/klein-ml/KV1-1.2B/blob/56695c436711cd6af059b84aa9d63cf0cc80866c/README.md
- Repositorio de herramientas de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
