# Xylolabs/Qwen3-8B-NVFP4

## Resumen
Xylolabs/Qwen3-8B-NVFP4 es una version cuantizada en NVFP4 (formato de punto flotante de 4 bits de NVIDIA) del modelo Qwen3-8B de Alibaba, publicada por Xylolabs. La cuantizacion se ha realizado con ModelOpt mediante OBS/GPTQ en grupos de 16 pesos, y las proyecciones que vLLM fusiona comparten sus escalas FP4 globales. El repositorio ocupa 6.4 GB.

El modelo hereda todas las capacidades del Qwen3-8B original (generacion de texto, razonamiento con modo de etiquetas think, generacion de codigo y soporte multilingue) y mantiene la licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales. La ficha se limita a substantiva la ganancia practica en memoria: reduce el peso a 6.4 GB frente a los ~16 GB en BF16, con una divergencia KL media frente a BF16 de 0.03028 en modo W4A16 y una concordancia top-1 del 93.73%.

Es relevante porque permite servir el modelo con 32K de contexto en una GPU de 16 GB, y porque el formato NVFP4 esta soportado por vLLM a traves del backend modelopt_fp4, lo que facilita despliegues en hardware Blackwell y en plataformas como DGX Spark.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (family Qwen3); el modelo base es Qwen/Qwen3-8B |
| Parametros totales | No disponible de forma verificada; el nombre indica 8B y el cuantizado ocupa 6.4 GB en NVFP4 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 32K servido en vLLM segun la configuracion recomendada (--max-model-len 32768); la ventana nativa del Qwen3-8B base puede ser mayor, pero no se documenta en esta ficha |
| Tipos de cuantizacion | NVFP4 (4 bits en punto flotante) con ModelOpt; modos W4A16 y W4A4; escalas globales compartidas en proyecciones fusionadas y grupos de 16 pesos |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (heredada de la revision fijada de Qwen/Qwen3-8B en el commit b968826d9c46) |
| Formato de pesos | safetensors, cuantizacion ModelOpt NVFP4, compatible con transformers y vLLM |

## Arquitectura y entrenamiento
El modelo es una cuantizacion del checkpoint Qwen/Qwen3-8B fijado al commit b968826d9c46dd6066d109eabc6255188de91218. La cuantizacion aplica OBS/GPTQ con NVFP4 en grupos de 16 pesos y comparte escalas FP4 globales entre las proyecciones que vLLM fusula en tiempo de ejecucion. No se ha realizado un reentrenamiento: los pesos se derivan del modelo base ya entrenado, por lo que la calidad se mide frente a la referencia BF16 del checkpoint.

Los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO, etc.) no se detallan en la informacion disponible; se remite a la model card upstream de Qwen3-8B. La innovacion tecnica especifica de esta version es el formato NVFP4 con escalas por grupo de 16 y la integracion con modelopt_fp4 en vLLM, que permite ejecutar inferencia con pesos de 4 bits en hardware Blackwell, con opciones W4A16 (solo pesos) o W4A4 (pesos y activaciones).

## Capacidades
- Generacion de texto conversacional y de proposito general.
- Razonamiento y resolucion de problemas con modo de etiquetas think (heredado de Qwen3).
- Generacion de codigo y soporte de tool calling / function calling (heredado de Qwen3-8B).
- Soporte de flujos agenticos multi-paso mediante function calling.
- Capacidades multilingues (heredadas del modelo base; este modelo no restringe idiomas de forma explicita).
- Compatible con text-generation-inference (tag text-generation-inference) y endpoints compatibles segun tags del repositorio.
- Ejecucion optimizada en vLLM con cuantizacion modelopt_fp4 (W4A16 y W4A4).

## Casos de uso
- Servicio de chat en produccion con contexto de 32K: el peso cuantizado (6.4 GB) y una cache de 4.8 GB para 32K permiten desplegar el modelo en una GPU de 16 GB, manteniendo la semantica conversacional de Qwen3-8B.
- Asistente de codigo en IDE o integrado en un flujo de desarrollo: el modelo soporta generacion de codigo y function calling, y su tamano reducido permite servirlo en estaciones con una RTX 4090 o en nodos de borde con 16 GB.
- Agentes multi-paso (RAG, consulta de herramientas): la ventana de 32K y el soporte de tool calling de Qwen3 permiten ejecutar cadenas de razonamiento con varias llamadas a funciones manteniendo el contexto en una sola GPU.
- Inferencia de bajo coste en DGX Spark: la cuantizacion NVFP4 esta pensada para el hardware Blackwell de esta plataforma, y el autor confirma el arranque en vLLM 0.35.0rc1.dev499 en una DGX Spark con --gpu-memory-utilization 0.8.
- Despliegue de TGI o endpoints compatibles: los tags del repositorio indican compatibilidad con text-generation-inference y endpoints, lo que facilita integrarlo en servicios gestionados con ese eco-sistema.
- Experimentacion academica con cuantizacion NVFP4: al incluir metricas KL y top-1 frente al modelo BF16 en WikiText-2, chat y conjunto held-out, sirve como referencia reproducible para estudiar el impacto de la cuantizacion en LLM de 8B.
- Escenarios con presupuesto de memoria limitado en cloud: los 6.4 GB de pesos permiten servir Qwen3-8B en instancias de 16 GB de VRAM (por ejemplo, GPU L4 o compactas) en lugar de requerir ~24 GB en BF16.

## Benchmarks y rendimiento
El autor publica metricas de fidelidad frente al modelo BF16 sobre 80 bloques de WikiText-2, 40 de chat y 40 de held-out, cada uno de 512 tokens (posiciones 256-510):

| Cuantizacion | Tamano | KL WikiText-2 | KL chat | KL held-out | KL media | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 6.40 GB | 0.02869 | 0.02914 | 0.03302 | 0.03028 | 93.73% |
| Xylolabs NVFP4 (W4A4) | 6.40 GB | 0.07970 | 0.08170 | 0.08897 | 0.08345 | 89.36% |

Perplejidad servida en vLLM:

| Configuracion | Modo | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---|---:|---:|
| Xylolabs NVFP4, NVIDIA H200 | solo pesos (W4A16) | 14.7 | 11.8 |
| BF16, NVIDIA H200 | referencia | 14.5 | 11.7 |
| Xylolabs NVFP4, DGX Spark | pesos y activaciones (W4A4) | 15.0 | 12.0 |
| BF16, DGX Spark | referencia | 14.5 | 11.7 |

No se han publicado en la informacion disponible resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K, etc.) especificos para esta cuantizacion; solo se proporcionan las metricas de fidelidad frente al BF16.

## Requisitos de hardware
- VRAM de inferencia: los pesos ocupan 6.4 GB y la cache para un contexto de 32K ocupa 4.8 GB; sumando buffers de vLLM, el autor recomienda planificar una GPU de 16 GB.
- GPU recomendadas: NVIDIA H200 (validado en benchmark de perplejidad) y NVIDIA DGX Spark (validado en el arranque con vLLM 0.35.0rc1.dev499 y en modo W4A4). Por capacidad, deberia caber en cualquier GPU con 16 GB o mas que soporte NVFP4 en vLLM; no se documentan otras validaciones.
- Cabe en GPU de consumo: si se dispone de una GPU con 16 GB de VRAM y soporte de NVFP4 en vLLM (la cuantizacion NVFP4 esta orientada a generaciones Blackwell). El autor no confirma explicitamente RTX 4090; no disponible.
- Opciones de despliegue: vLLM con --quantization modelopt_fp4 (comando documentado). El repositorio tambien incluye el tag text-generation-inference, pero no se documenta un comando TGI especifico.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Rendimiento |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-8B-NVFP4 | 8B (base Qwen3-8B) | 32K servido en vLLM | NVFP4 (W4A16/W4A4) | Apache 2.0 | KL media 0.03028 / top-1 93.73% (W4A16) |
| Qwen/Qwen3-8B (BF16) | 8B | superior a 32K (no documentado aqui) | BF16 | Apache 2.0 | Referencia BF16; perplejidad WikiText-2 14.5 en H200 |
| Otras cuantizaciones de Qwen3-8B (AWQ, GPTQ, GGUF) | 8B | segun implementacion | 4-8 bits enteros o mixtos | segun autor | No disponible en la informacion proporcionada |
| Modelos comparables de 8B (p. ej. Llama 3.1 8B, Mistral 7B) | 7-8B | 8K-128K segun modelo | BF16 o cuantizados | licencias variables | No disponible en la informacion proporcionada |

La comparativa se limita al eje de cuantizacion y licencia, ya que no se han aportado datos de rendimiento de los modelos alternativos en la informacion disponible.

## Limitaciones y advertencias
- Sesgos: no se documentan sesgos especificos para esta cuantizacion; los sesgos heredados del Qwen3-8B base no se evaluan en la model card.
- Riesgo de alucinacion: al ser una cuantizacion de 4 bits, existe una perdida de fidelidad medida (KL media 0.03028 en W4A16 y 0.08345 en W4A4 frente a BF16); en modo W4A4 la concordancia top-1 baja al 89.36%, lo que puede aumentar errores en tareas sensibles.
- Limitaciones de contexto e idioma: la ventana servida documentada es de 32K en vLLM; no se detalla la composicion linguistica y se indica "no disponible" para idiomas soportados en esta ficha.
- Restricciones de licencia: Apache 2.0 heredada de la revision fijada de Qwen3-8B (commit b968826d9c46); se permite uso comercial sin restricciones adicionales, pero conviene revisar el aviso de licencia del modelo base.
- Caveat de produccion: la cuantizacion NVFP4 requiere hardware compatible (Blackwell; validado en H200 y DGX Spark) y el backend modelopt_fp4 de vLLM; no es portable a runtimes que no soporten NVFP4.
- Advertencia sobre el recuento de parametros: el alcance del recuento de parametros del repositorio no esta verificado; no se debe inferir tamano de pesos ni VRAM a partir de este dato.
- La ficha no documenta latencia, throughput ni comportamiento en contextos distintos de los evaluados (WikiText-2, chat y held-out de 512 tokens).

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-NVFP4
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/qwen3-8b-nvfp4/
- Modelo base Qwen/Qwen3-8B (revision fijada): https://huggingface.co/Qwen/Qwen3-8B/tree/b968826d9c46dd6066d109eabc6255188de91218
- Model card upstream: https://huggingface.co/Qwen/Qwen3-8B/blob/b968826d9c46dd6066d109eabc6255188de91218/README.md
- vLLM: https://github.com/vllm-project/vllm
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3-8B-NVFP4/resolve/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen3-8B-NVFP4/resolve/main/accuracy-by-size.csv
