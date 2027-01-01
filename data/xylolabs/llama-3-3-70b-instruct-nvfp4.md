# Xylolabs/Llama-3.3-70B-Instruct-NVFP4

## Resumen

Llama-3.3-70B-Instruct-NVFP4 es una version cuantizada en formato NVFP4 (4 bits en pesos, W4A16) del modelo meta-llama/Llama-3.3-70B-Instruct, publicada por Xylolabs. El objetivo es reducir el peso en disco y en memoria del modelo de 70.000 millones de parametros hasta unos 42,7 GB, manteniendo las activaciones en 16 bits, de modo que el modelo pueda servirse en una unica GPU de 80 GB (H100) o en un NVIDIA DGX Spark sin sacrificar demasiada calidad respecto al original en BF16.

La cuantizacion se aplica a las 560 capas de atencion y MLP, mientras que los embeddings, la capa de salida y las normalizaciones permanecen en BF16. Segun la model card, la divergencia KL media frente al modelo BF16 es de 0,039 con una concordancia top-1 del 93,13 % sobre ventanas de 512 tokens. El repositorio se actualizo el 29 de diciembre de 2026 con pesos mas precisos, que redujeron la KL media de 0,127 a 0,039.

Es relevante ahora porque permite ejecutar un modelo de 70B en hardware de inferencia moderno con soporte de FP4 (vLLM y GPUs con aceleracion FP4), y porque incluye instrucciones concretas de despliegue con `vllm serve` y una variante W4A4 para prompts largos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Llama 3.3), cuantizacion NVFP4 W4A16 |
| Parametros totales | 70.000 millones (heredados del modelo base; recuento no verificado en el repo) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | Hasta la del modelo base; en el ejemplo de despliegue se usa `--max-model-len 8192` (KV cache de 8.192 tokens = 2,7 GB). El maximo del modelo base no se detalla en la informacion disponible |
| Tipos de cuantizacion | NVFP4 W4A16 (4 bits en pesos, 16 bits en activaciones); existe variante W4A4 |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Llama 3.3 Community License (con Acceptable Use Policy) |
| Formato de pesos | Safetensors (formato NVFP4/ModelOpt), compatible con vLLM |
| Tamano del repositorio | 42,7 GB |
| Libreria | transformers, vLLM |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento (PTQ) del modelo denso Llama-3.3-70B-Instruct de Meta. No se reentrena el modelo: se parte de los pesos del modelo base y se aplica cuantizacion NVFP4 con las herramientas de ModelOpt de NVIDIA, asignando 4 bits a los pesos de las 560 capas de atencion y MLP y manteniendo en BF16 los embeddings, la capa de salida y las normalizaciones. El esquema es W4A16, es decir, pesos en 4 bits y activaciones en 16 bits.

La model card reporta la fidelidad frente al modelo BF16 mediante divergencia KL y concordancia top-1 sobre 80 ventanas de WikiText-2, 41 ventanas de chat y 46 ventanas reservadas (held-out) de 512 tokens, en PyTorch y aplicando las escalas de peso que usa vLLM. No se detallan datos de entrenamiento, composicion del dataset ni procesos de RLHF o DPO, ya que corresponden al modelo base original y no se describen en esta ficha.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, modelo Instruct).
- Razonamiento y uso general de lenguaje heredados de Llama-3.3-70B-Instruct.
- Generacion de codigo y matematicas (capacidades del modelo base, no verificadas de forma especifica en esta informacion).
- Compatibilidad con vLLM y con endpoints compatibles (tag `endpoints_compatible`).
- Soporte de prompts largos con la variante W4A4 (hasta 1.701 tokens/s de lectura de prompt en DGX Spark con `--linear-backend humming`).
- No se documentan capacidades de vision, audio, tool calling ni modo de pensamiento en la informacion disponible.

## Casos de uso

- Servicio de chat en produccion con vLLM: desplegar el modelo con `vllm serve Xylolabs/Llama-3.3-70B-Instruct-NVFP4 --max-model-len 8192` en una H100 de 80 GB permite servir un 70B con pesos de 42,7 GB y KV cache de 2,7 GB para 8.192 tokens.
- Inferencia en un unico nodo DGX Spark: la model card indica que el modelo cabe en un DGX Spark con `--gpu-memory-utilization 0.6`, lo que facilita entornos de desarrollo y prototipado en escritorio.
- Evaluacion de la calidad de cuantizacion frente a BF16: los datos de KL (0,039 media), top-1 (93,13 %) y perplejidad (5,90 frente a 5,50 en BF16) permiten a un equipo decidir si la perdida de precision es aceptable para su caso.
- Procesamiento de prompts largos: la variante W4A4, indicada para prompts de 2.048 tokens o mas, alcanza 1.701 tokens/s de lectura de prompt frente a 655 tokens/s de la version W4A16, util para tareas de resumen o analisis de documentos largos.
- Rellenado de texto y aplicaciones conversacionales multi-turno: el modelo hereda la naturaleza Instruct del base, por lo que puede sostener conversaciones con contexto de hasta 8.192 tokens (configuracion documentada).
- Integracion en pipelines de inferencia con endpoints compatibles: la etiqueta `endpoints_compatible` y el soporte de text-generation-inference permiten conectar el modelo a infraestructura existente de servidores de modelos.
- Punto de partida para experimentos de investigacion en cuantizacion: el repositorio incluye `accuracy-by-size.csv`, `BENCHMARKS.md` y graficas de KL y top-1 por tamano de fichero, utiles para estudiar el impacto de la cuantizacion NVFP4.

## Benchmarks y rendimiento

Tabla de fidelidad frente al modelo BF16 (segun la model card, en PyTorch):

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | KL media | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 42,71 GB | 0,06839 | 0,01990 | 0,02979 | 0,03936 | 93,13 % |

Tabla de velocidad y perplejidad en vLLM 0.34.0 sobre un DGX Spark (con `--linear-backend humming` para la version W4A16):

| Version | Prompt de 2.048 tokens | Un usuario | KL media | Perplejidad |
|---|---:|---:|---:|---:|
| Solo pesos, este fichero (W4A16) | 655 tokens/s | 5,8 tokens/s | 0,039 | 5,90 |
| W4A4 (4 bits tambien en activaciones) | 1.701 tokens/s | 5,4 tokens/s | 0,088 | 6,37 |

La perplejidad en BF16 en PyTorch es 5,50, segun la model card. No se han documentado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: pesos de 42,7 GB y KV cache de 2,7 GB para 8.192 tokens. La model card recomienda planificar para una GPU de 80 GB como la H100 o un DGX Spark.
- GPUs recomendadas: H100 de 80 GB y NVIDIA DGX Spark, segun la model card; requiere soporte de NVFP4 en vLLM.
- Compatibilidad con GPU consumer: el modelo con 42,7 GB de pesos y 2,7 GB de KV cache supera la VRAM de las GPUs consumer tipicas (24 GB en RTX 4090); no viene documentada su ejecucion en consumer GPU en la informacion disponible.
- Opciones de despliegue: vLLM (comando `vllm serve` indicado en la model card), text-generation-inference (etiqueta en el repo), endpoints compatibles.
- Ajuste recomendado en DGX Spark: `--gpu-memory-utilization 0.6`.
- Lectura de prompt: 655 tokens/s para prompts de 2.048 tokens en W4A16 y 1.701 tokens/s en W4A4 sobre DGX Spark.
- Generacion por usuario: 5,8 tokens/s (W4A16) y 5,4 tokens/s (W4A4) en el mismo hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Licencia | Contexto | Rendimiento documentado | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/Llama-3.3-70B-Instruct-NVFP4 (W4A16) | ~70B | NVFP4 W4A16, 42,7 GB | Llama 3.3 Community | Configuracion documentada hasta 8.192 tokens | KL media 0,039; top-1 93,13 % | Hugging Face, vLLM |
| Xylolabs/Llama-3.3-70B-Instruct-NVFP4-W4A4 | ~70B | NVFP4 W4A4 | Llama 3.3 Community | Pensado para prompts largos | KL media 0,088; top-1 no disponible | Hugging Face |
| meta-llama/Llama-3.3-70B-Instruct (BF16) | ~70B | BF16 | Llama 3.3 Community | Contexto completo del base | Perplejidad 5,50 en PyTorch (referencia) | Hugging Face |

No se dispone de datos sobre otras cuantizaciones (GGUF, AWQ, GPTQ) en la informacion proporcionada para completar la comparativa.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de calidad: KL media de 0,039 frente a BF16 y perplejidad de 5,90 frente a 5,50; la variante W4A4 tiene una KL media mayor (0,088).
- Requiere hardware con soporte de NVFP4 y una version de vLLM compatible (los datos de velocidad proceden de vLLM 0.34.0).
- El KV cache para 8.192 tokens ocupa 2,7 GB; contexto mayor en la configuracion documentada no esta cuantificado.
- Licencia Llama 3.3 Community con Acceptable Use Policy: revisar las restricciones antes de uso comercial.
- No se documentan los idiomas soportados en la informacion disponible.
- Los pesos se reemplazaron el 29 de diciembre de 2026 (KL media de 0,127 a 0,039): descargar de nuevo el repositorio si se tiene una copia anterior.
- Los parametros totales no estan verificados en el recuento del repositorio; no inferir tamano de VRAM a partir de ese recuento.
- No hay informacion sobre sesgos, alucinacion o comportamiento multilingue especificos de esta cuantizacion.
- Riesgo de alucinacion inherente al modelo base; la cuantizacion puede amplificarlo en tareas de recuperacion precisa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Llama-3.3-70B-Instruct-NVFP4
- Modelo base: https://huggingface.co/meta-llama/Llama-3.3-70B-Instruct
- Variante W4A4: https://huggingface.co/Xylolabs/Llama-3.3-70B-Instruct-NVFP4-W4A4
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/llama-3.3-70b-instruct-nvfp4/
- vLLM: https://github.com/vllm-project/vllm
- Repositorio de Xylolabs (activos y codigo): https://github.com/XylolabsInc/tensix-bfp-gptq
- Ficheros de benchmark incluidos en el repositorio: `BENCHMARKS.md` y `accuracy-by-size.csv`
