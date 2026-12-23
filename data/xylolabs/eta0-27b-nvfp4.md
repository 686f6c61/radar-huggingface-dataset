# Xylolabs/ETA0-27B-NVFP4

## Resumen
ETA0-27B-NVFP4 es una version cuantizada a NVFP4 del modelo OpenMOSS-Team/ETA0-27B, publicada por Xylolabs. Se trata de un modelo multimodal de tipo image-text-to-text, construido sobre la arquitectura Qwen3.5 y orientado a conversacion y procesamiento conjunto de imagen y texto. La cuantizacion reduce el pesos del checkpoint a unos 19,74 GB, lo que permite servir un modelo de 27B en GPUs con 24-48 GB de VRAM.

La ficha se centra en la variante NVFP4 (pack-quantized con compressed-tensors), que mantiene en BF16 las embeddings, el lm_head, las capas linear_attn.in_proj_a/b, las normas y el encoder de vision. El autor reporta una divergencia KL media de 0,03354 frente a BF16 con un 93,92% de acuerdo top-1 (W4A16) y de 0,06817 con un 90,42% (W4A4) sobre ventanas de 512 tokens de WikiText-2, chat y datos held-out.

Es relevante porque los modelos de la familia Qwen3.5 de 27B no caben con comodidad en GPU de consumo en BF16, mientras que esta version NVFP4 si lo hace y esta pensada para vLLM 0.35.0rc1 o superior, con arranque verificado en una NVIDIA DGX Spark.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer con atencion lineal y encoder de vision) |
| Parametros totales | 27B (segun el nombre del checkpoint; cifra no verificada) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (configurado en el ejemplo de vLLM; el limite maximo del modelo base no se detalla) |
| Tipos de cuantizacion | NVFP4 (W4A16 y W4A4), compressed-tensors pack-quantized |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento
El checkpoint deriva del modelo OpenMOSS-Team/ETA0-27B (revision 00420b36a4) y se ha cuantizado con una tecnica OBS/GPTQ sobre las 64 capas del decoder. La arquitectura subyacente es Qwen3.5, con atencion lineal en algunas capas (las proyecciones linear_attn.in_proj_a/b se mantienen en BF16) y un encoder de vision (model.visual.*) que tambien queda en BF16. Las embeddings, el lm_head y todas las normas se conservan en BF16 para preservar la precision de las partes mas sensibles.

No se dispone de informacion sobre el corpus de entrenamiento del modelo base, el numero de tokens vistos, ni si se aplico RLHF, DPO u otras tecnicas de alineacion. Tampoco se detalla en la model card si existe un modo de razonamiento extendido o etiquetas think. La innovacion principal de esta variante es la cuantizacion NVFP4 con escalas compartidas entre capas que vLLM fusiona; el autor indica que el 2026-12-23 reemplazo los pesos para corregir una perdida de precision en la version previa.

## Capacidades
- Generacion de texto y conversacion multi-turno.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text).
- Razonamiento y comprension de contexto largo hasta 32.768 tokens en la configuracion de vLLM indicada.
- Codigo y matematicas: no se documentan resultados concretos, pero son capacidades propias de la familia Qwen3.5.
- Soporte de tool calling y function calling: no se indica en la model card.
- Soporte de agentes y razonamiento multi-paso: no se detalla.
- Capacidades multilingues: no disponible.
- Capacidades especiales: cuantizacion W4A16 y W4A4, con pesos y activaciones en 4 bits en la variante W4A4.

## Casos de uso
- Asistente multimodal en produccion: el modelo acepta imagenes y texto, de modo que puede responder preguntas sobre capturas, documentos o fotos dentro de una conversacion de hasta 32.768 tokens.
- Analisis de documentos con imagenes: extraccion de informacion de facturas, formularios o graficos escaneados combinando el encoder de vision con el razonamiento textual del decoder.
- Servicio de chat en GPU de consumo: al ocupar apenas 19,74 GB en NVFP4, cabe en tarjetas de 24 GB y permite desplegar un modelo de 27B sin cuantizar a GGUF.
- Despliegue en NVIDIA DGX Spark: el autor ha verificado el arranque con vLLM 0.35.0rc1 y `--quantization compressed-tensors`, lo que encaja en estaciones de trabajo con ese hardware.
- Evaluacion de calidad de cuantizaciones: las tablas de divergencia KL y acuerdo top-1 permiten usar este checkpoint como referencia para comparar otras cuantizaciones del mismo modelo base.
- Integracion en pipelines vLLM existentes: el formato compressed-tensors lo hace compatible con endpoints OpenAI-compatibles mediante `vllm serve`, sin cambios de codigo en los clientes.
- Control de calidad de inferencia: los datos de perplejidad de WikiText-2 y held-out permiten decidir entre W4A16 (mayor fidelidad) y W4A4 (mayor ahorro) segun el margen de error aceptable.

## Benchmarks y rendimiento
| Metrica | Xylolabs NVFP4 (W4A16) | Xylolabs NVFP4 (W4A4) | BF16 |
|---|---:|---:|---:|
| Tamano | 19,74 GB | 19,74 GB | no disponible |
| KL WikiText-2 | 0,01782 | 0,04713 | 0 (referencia) |
| KL chat | 0,05266 | 0,08973 | 0 (referencia) |
| KL held-out | 0,03015 | 0,06766 | 0 (referencia) |
| KL media | 0,03354 | 0,06817 | 0 (referencia) |
| Acuerdo top-1 | 93,92% | 90,42% | 100% |
| Respuestas correctas | 7/7 | 7/7 | 7/7 |

| Servido en vLLM (DGX Spark) | Redondeo | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---|---:|---:|
| Xylolabs NVFP4 | pesos y activaciones | 10,3 | 12,8 |
| BF16 | n/a | 10,0 | 12,5 |

No se han publicado resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion disponible. Las metricas anteriores miden fidelidad de cuantizacion frente al BF16, no capacidad absoluta del modelo.

## Requisitos de hardware
- VRAM estimada: aproximadamente 20 GB de pesos en NVFP4; con overhead de vLLM y contexto de 32.768 tokens, entre 24 y 32 GB segun la carga.
- GPU recomendadas: NVIDIA DGX Spark (verificado por el autor), H100, A100 de 40/80 GB, L40S.
- GPU de consumo: cabe en tarjetas de 24 GB (RTX 4090, RTX 3090) y de 32 GB, siempre que el entorno vLLM soporte NVFP4; el soporte NVFP4 en hardware consumer puede estar limitado.
- Despliegue: vLLM >= 0.35.0rc1 con `--quantization compressed-tensors`; no se mencionan llama.cpp, Ollama ni TGI, y NVFP4 no es un formato compatible con llama.cpp.
- Latencia y throughput: no disponible. El autor solo indica que el arranque en una DGX Spark funciona con `--max-model-len 32768`.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/ETA0-27B-NVFP4 | 27B | 32.768 en config vLLM | NVFP4 compressed-tensors | Apache-2.0 | Hugging Face |
| OpenMOSS-Team/ETA0-27B | 27B | no disponible | BF16 | Apache-2.0 | Hugging Face |
| Otras cuantizaciones de ETA0-27B | 27B | no disponible | GGUF/AWQ/etc. (no listadas) | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks estandar ni de otros modelos de 27B similares en la informacion proporcionada, por lo que no se puede establecer una comparativa de rendimiento frente a alternativas como Qwen3.5 32B o modelos de la misma familia.

## Limitaciones y advertencias
- La cuantizacion implica una perdida de fidelidad medida: la variante W4A4 sube la perplejidad de 10,0 a 10,3 en WikiText-2 y reduce el acuerdo top-1 al 90,42%.
- El checkpoint se reemplazo el 2026-12-23 por un problema de escalas fusionadas en vLLM; versiones anteriores presentan una precision notablemente peor y deben rechazarse.
- No se indican los idiomas soportados, por lo que no se garantiza un rendimiento adecuado en castellano ni en lenguas minoritarias.
- El limite maximo de contexto del modelo base no se detalla; el ejemplo usa 32.768 tokens como valor configurado, pero podria no ser el maximo real.
- No hay documentacion de sesgos, alucinacion ni comportamiento de seguridad del modelo base en la informacion disponible.
- Licencia Apache-2.0: permite uso comercial con atribucion y sin restricciones sobre derivados, pero es necesario que el uso cumpla la politica de redistribucion del modelo base.
- Dependencia de la version de vLLM: NVFP4 requiere un backend con soporte compressed-tensors y, en consumer, puede necesitar hardware Blackwell o similar; no se garantiza inferencia en todas las GPUs.
- No se ha verificado el conteo real de parametros; el nombre 27B procede del modelo base.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/ETA0-27B-NVFP4
- Modelo base: https://huggingface.co/OpenMOSS-Team/ETA0-27B
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/eta0-27b-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Repositorio Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/ETA0-27B-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/ETA0-27B-NVFP4/blob/main/accuracy-by-size.csv
