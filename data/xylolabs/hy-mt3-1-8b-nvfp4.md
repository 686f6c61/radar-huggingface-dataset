# Xylolabs/Hy-MT3-1.8B-NVFP4

## Resumen

Hy-MT3-1.8B-NVFP4 es una version cuantizada en NVFP4 (W4A16) del modelo tencent/Hy-MT3-1.8B, publicada por Xylolabs el 8 de diciembre de 2026. El modelo base pertenece a la familia Hunyuan (arquitectura `hunyuan_v1_dense`) de Tencent y esta orientado a generacion de texto conversacional. La version cuantizada reduce el peso de los pesos a 1,36 GB en FP4 (4 bits), lo que permite desplegarlo en una sola GPU consumer o en dispositivos como el NVIDIA DGX Spark.

La relevancia de esta ficha radica en que combina un modelo denso de 1.8B parametros con una cuantizacion NVFP4 realizada mediante OBS/GPTQ en grupos de 16 pesos, con escalas FP4 globales compartidas en las proyecciones fusionadas por vLLM. El resultado es un checkpoint de 1,4 GB en el repositorio que puede servirse con `vllm serve --quantization modelopt_fp4 --max-model-len 32768`, manteniendo una divergencia KL media de 0,05724 respecto al BF16 y un 88,17% de acuerdo top-1.

La licencia es Apache 2.0, heredada de la revision fijada del modelo upstream (`3e6f986e50bc`). El modelo esta pensado para entornos de produccion con restricciones de memoria y latencia, donde la fidelidad numerica respecto al BF16 es aceptable a cambio de una huella de memoria 4 veces menor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (`hunyuan_v1_dense`) |
| Parametros totales | 1.8B (segun nombre del modelo; recuento sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32768 tokens (max-model-len usado en el ejemplo de vLLM) |
| Tipos de cuantizacion | NVFP4 (W4A16, 4 bits en pesos, 16 bits en activaciones), grupos de 16 pesos, escalas FP4 globales |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con transformers y vLLM) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia Hunyuan v1 (`hunyuan_v1_dense`) con 1.8B parametros, orientado a generacion de texto y conversacion multi-turno. La cuantizacion aplicada por Xylolabs utiliza ModelOpt NVFP4 en modo W4A16: los pesos se almacenan en FP4 con escalas FP4 globales compartidas entre proyecciones fusionadas por vLLM, y las activaciones permanecen en 16 bits. El esquema de cuantizacion emplea OBS/GPTQ con grupos de 16 pesos, lo que reduce el error de cuantizacion respecto a una cuantizacion por canal ingenua.

Los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada. La model card de la version cuantizada se limita a documentar el proceso de cuantizacion y las metricas de fidelidad respecto al BF16, remitiendo a la model card upstream para detalles de entrenamiento.

## Capacidades

- Generacion de texto conversacional multi-turno, orientada a dialogos y asistencia.
- Generacion de texto general y continuacion de contexto.
- Razonamiento y respuesta a instrucciones en formato chat (tag `conversational`).
- Capacidad de procesar contextos largos (hasta 32768 tokens segun la configuracion de vLLM documentada).
- Compatibilidad con el pipeline `text-generation` de transformers.
- Despliegue en vLLM con cuantizacion `modelopt_fp4`.
- No se documentan capacidades de vision, audio, tool calling ni agentes en la informacion disponible.

## Casos de uso

- Asistente conversacional en produccion con restricciones de VRAM: el modelo cabe en 1,36 GB de pesos, lo que permite desplegar un asistente multi-turno en GPUs consumer de 8-16 GB manteniendo un contexto de hasta 32K tokens.
- Despliegue en dispositivos edge o estaciones de trabajo con NVIDIA DGX Spark: la model card documenta arranque en vLLM sobre una DGX Spark con perplexidad de 23,6 en WikiText-2, adecuado para entornos de desarrollo local o prototipado.
- Servicio de generacion de texto de bajo coste en un cluster: al ocupar ~1,4 GB por instancia, se pueden densificar multiples replicas por GPU en servidores A100/H100/H200 para aumentar el throughput agregado.
- Chatbots de atencion al cliente en idioma unico (si se confirma el idioma soportado): el modelo responde en formato conversacional y soporta contextos largos para mantener el historial de la conversacion.
- Prototipado rapido de aplicaciones de texto en transformers: al estar en safetensors y ser compatible con `pipeline("text-generation")`, se integra sin cambios en flujos existentes de Hugging Face.
- Evaluacion comparativa de cuantizacion: sirve como referencia para medir el impacto de NVFP4 frente a BF16 en tareas propias (la model card aporta KL y perplejidad de referencia para validar).
- Generacion de texto en pipelines de CI con presupuesto de memoria limitado: el checkpoint de 1,4 GB se carga rapido y permite ejecutar pruebas de regresion de generacion en runners con GPU pequena.

## Benchmarks y rendimiento

Metricas de fidelidad respecto al BF16 reportadas por el autor (KL divergence y acuerdo top-1 sobre 80 bloques de WikiText-2, 40 de chat y 40 held-out de 512 tokens, posiciones 256 a 510):

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | KL medio | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 1,36 GB | 0,04649 | 0,04612 | 0,07913 | 0,05724 | 88,17% |

Perplejidad servida en vLLM (redondeo solo de pesos):

| Configuracion | Entorno | WikiText-2 ppl | Held-out ppl |
|---|---|---:|---:|
| Xylolabs NVFP4 | NVIDIA H200 | 23,7 | 11,3 |
| BF16 | NVIDIA H200 | 22,7 | 10,8 |
| Xylolabs NVFP4 | NVIDIA DGX Spark | 23,6 | 11,2 |
| BF16 | NVIDIA DGX Spark | 22,7 | 10,8 |

Nota: con activaciones tambien en 4 bits, la perplejidad en DGX Spark sube a 25,8 (WikiText-2) y 12,5 (held-out) frente a 23,6 y 11,2 con solo pesos redondeados.

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~1,36 GB solo para pesos; con overhead de activaciones, KV cache y runtime de vLLM, el consumo real es mayor, especialmente a 32768 tokens de contexto.
- GPU recomendadas: NVIDIA H200 (documentada en benchmarks), NVIDIA DGX Spark (documentada en la model card). Cualquier GPU NVIDIA con soporte de FP4 (arquitecturas Blackwell y posteriores) es la opcion natural por el formato NVFP4.
- Cabe en GPU consumer: si, en GPUs NVIDIA con soporte de FP4; en GPUs sin soporte nativo de FP4, el runtime debe emular o descomprimir a 16 bits, con mayor coste de memoria y latencia.
- Opciones de despliegue: vLLM (recomendado por el autor con `--quantization modelopt_fp4`), transformers (carga directa del checkpoint).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Xylolabs/Hy-MT3-1.8B-NVFP4 | 1.8B | 32768 (segun ejemplo vLLM) | NVFP4 W4A16, 1,36 GB | Apache 2.0 | Hugging Face |
| tencent/Hy-MT3-1.8B (BF16) | 1.8B | No disponible | BF16 | Apache 2.0 | Hugging Face |
| Modelos densos ~1-2B en FP4 de otros autores | ~1-2B | Variable | FP4/INT4 | Variable | Variable |

La comparativa directa con alternativas concretas de la misma categoria no esta disponible en la informacion proporcionada. El principal referente es el modelo upstream en BF16, frente al cual la version NVFP4 reduce el tamano a 1,36 GB con un KL medio de 0,05724 y un acuerdo top-1 del 88,17%.

## Limitaciones y advertencias

- El recuento de 1,8B parametros no esta verificado; no se debe inferir tamano de pesos o VRAM a partir de el, sino del tamano real del repositorio (1,4 GB).
- La cuantizacion NVFP4 introduce una divergencia numerica respecto al BF16 (KL medio 0,05724, acuerdo top-1 88,17%); en tareas sensibles a precision puede degradar la calidad.
- Con activaciones tambien en 4 bits, la perplejidad empeora notablemente (25,8 frente a 23,6 en WikiText-2 en DGX Spark); se recomienda W4A16 (solo pesos redondeados) para mantener la fidelidad.
- La version NVFP4 requiere GPUs NVIDIA con soporte de FP4 y un runtime que entienda el formato (vLLM con `modelopt_fp4`); en otros backends la compatibilidad no esta garantizada.
- Los idiomas soportados no estan documentados; no se puede asumir cobertura multilingue sin verificacion.
- No se documentan capacidades de tool calling, agentes, vision ni audio; no deben asumirse.
- El modelo base puede alucinar y presentar sesgos; la model card no documenta evaluaciones de seguridad ni sesgos.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las notas de atribucion incluidas (creditos al modelo upstream y a Xylolabs).
- El despliegue a 32768 tokens de contexto requiere KV cache adicional que puede superar ampliamente el tamano de los pesos en GPUs pequenas.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Hy-MT3-1.8B-NVFP4
- Modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B
- Revision fijada del modelo base: https://huggingface.co/tencent/Hy-MT3-1.8B/tree/3e6f986e50bc409f31168973183bf653b236174d
- Model card upstream: https://huggingface.co/tencent/Hy-MT3-1.8B/blob/3e6f986e50bc409f31168973183bf653b236174d/README.md
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/hy-mt3-1.8b-nvfp4/
- vLLM: https://github.com/vllm-project/vllm
- Repositorio de cuantizacion de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/Hy-MT3-1.8B-NVFP4/blob/main/BENCHMARKS.md
- CSV de precision por tamano: https://huggingface.co/Xylolabs/Hy-MT3-1.8B-NVFP4/blob/main/accuracy-by-size.csv
