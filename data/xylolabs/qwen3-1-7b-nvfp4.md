# Xylolabs/Qwen3-1.7B-NVFP4

## Resumen

Xylolabs/Qwen3-1.7B-NVFP4 es una version cuantizada en formato NVFP4 (4 bits) del modelo Qwen3-1.7B de Alibaba, publicada por Xylolabs. Se trata de un modelo de generacion de texto conversacional de 1.700 millones de parametros, derivado del checkpoint de Qwen/Qwen3-1.7B fijado en la revision `70d244cc86cc`, y pensado para ejecutarse en infraestructura NVIDIA con soporte de FP4.

El modelo resuelve el problema de servir Qwen3-1.7B con un consumo de memoria reducido: los pesos ocupan 2,04 GB y, con una cache para 32K de contexto (3,8 GB) mas los buffers de vLLM, es viable en una GPU de 12 GB. La cuantizacion se realiza con OBS/GPTQ en grupos de 16 pesos mediante ModelOpt, y se sirve en vLLM con el backend `modelopt_fp4`.

Es relevante ahora porque demuestra que un modelo de 1,7B puede desplegarse en hardware de consumo o en aceleradores de baja memoria con una degradacion de calidad medida (KL media de 0,06597 frente a BF16 y 89,61 % de acuerdo top-1), facilitando casos de uso locales y de borde sin renunciar a la familia Qwen3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (transformer denso) |
| Parametros totales | 1.700 millones (Qwen3-1.7B base) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32K (segun la model card, cache de 3,8 GB) |
| Tipos de cuantizacion | NVFP4 (W4A16) con ModelOpt; grupos de 16 pesos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 2,0 GB; pesos de 2,04 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer densa de Qwen3-1.7B, con atencion causal estandar y ventana de contexto de 32K. No se ha reentrenado: es una cuantizacion post-entrenamiento del checkpoint `70d244cc86cc` de Qwen/Qwen3-1.7B, realizada con OBS/GPTQ mediante ModelOpt de NVIDIA en grupos de 16 pesos.

La cuantizacion se limita a los pesos (W4A16): las activaciones se mantienen en 16 bits. En la revision del 22 de diciembre de 2026 se reemplazo `model.safetensors` para que las capas que vLLM fusiona compartan una escala y para eliminar escalas de activacion. La model card indica que el fichero redondea solo los pesos y que, con activaciones de 4 bits, la perplejidad en DGX Spark subia a 25,9 y 18,9 frente a 24,5 y 17,7 respectivamente.

## Capacidades

- Generacion de texto conversacional multi-turno en la familia Qwen3.
- Razonamiento y matematicas basicas, heredados del modelo base.
- Generacion de codigo (capacidad propia de Qwen3, no re-medida en esta cuantizacion).
- Soporte de etiquetas think del modelo base Qwen3 (modo de razonamiento), segun la model card upstream.
- Compatibilidad con text-generation-inference y endpoints compatibles, segun los tags.
- Servido en vLLM mediante el backend `modelopt_fp4`.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en GPU de consumo: el modelo cabe en GPUs de 12 GB gracias a sus pesos de 2,04 GB y cache de 32K de 3,8 GB, permitiendo asistencia conversacional en estaciones de trabajo.
- Despliegue en DGX Spark: la model card valida explicitamente el servido en DGX Spark con perplejidad nearly identica a H200 (24,49 vs 24,51 en WikiText-2).
- Chatbot de atencion al cliente con contexto largo: la ventana de 32K soporta conversaciones multi-turno extensas sin truncar historial.
- Generacion de codigo asistida en entornos con presupuesto de memoria: al ser un modelo de 1,7B cuantizado, puede integrarse en plugins de editor o pipelines de CI sin reservar VRAM elevada.
- Prototipado y evaluacion de pipelines NVFP4: sirve como referencia para validar el stacking `quantization=modelopt_fp4` en vLLM antes de migrar a modelos mayores.
- Generacion de resumenes y clasificacion de documentos cortos en produccion: el bajo coste de inferencia permite alto throughput en lotes.
- Investigacion en cuantizacion: la model card publica curvas de KL y acuerdo top-1 por tamano, util como baseline para nuevos esquemas de cuantizacion.

## Benchmarks y rendimiento

Metricas de calidad frente a BF16 (perplejidad y divergencia KL):

| Medicion | Valor |
|---|---|
| Tamano de pesos | 2,04 GB |
| KL WikiText-2 | 0,06006 |
| KL Chat | 0,06523 |
| KL Held-out | 0,07262 |
| KL media | 0,06597 |
| Acuerdo top-1 con BF16 | 89,61 % |

| Servido en vLLM | Redondeo | Perplejidad WikiText-2 | Perplejidad Held-out |
|---|---:|---:|---:|
| Xylolabs NVFP4 (H200) | solo pesos | 24,51 | 17,76 |
| BF16 (H200) | - | 24,28 | 17,30 |
| Xylolabs NVFP4 (DGX Spark) | solo pesos | 24,49 | 17,75 |
| BF16 (DGX Spark) | - | 24,27 | 17,30 |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 2,04 GB de pesos + 3,8 GB de cache para 32K de contexto + buffers de vLLM; la model card recomienda planificar una GPU de 12 GB.
- GPU recomendadas: NVIDIA H200 o DGX Spark segun la model card; requiere soporte de NVFP4/FP4 en el backend `modelopt_fp4` de vLLM.
- GPU de consumo: si cabe en GPUs de 12 GB siempre que el backend soporte NVFP4; no se especifican modelos concretos de consumo.
- Opciones de despliegue: vLLM 0.35.0 con `--quantization modelopt_fp4`; TGI (tag `text-generation-inference`); no se menciona soporte de llama.cpp, Ollama ni GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-1.7B-NVFP4 | 1.700 M | 32K | NVFP4 (W4A16) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-1.7B (BF16 upstream) | 1.700 M | 32K (segun upstream) | ninguna | Apache 2.0 | Hugging Face |

No se dispone de informacion sobre otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion NVFP4 introduce degradacion medida: KL media 0,06597 y 89,61 % de acuerdo top-1, con perplejidad ligeramente superior a BF16 (24,51 vs 24,28 en WikiText-2).
- Si se usan activaciones de 4 bits en lugar de solo pesos, la perplejidad empeora notablemente (25,9 y 18,9 en DGX Spark).
- Requiere backend con soporte NVFP4 (`modelopt_fp4` en vLLM 0.35.0 o superior); no es directamente desplegable en llama.cpp u Ollama segun la informacion disponible.
- El fichero de pesos se reemplazo el 22 de diciembre de 2026; descargas antiguas pueden ser incompatibles con el comportamiento documentado.
- Riesgo de alucinacion y sesgos propios del modelo base Qwen3-1.7B; no se han publicado evaluaciones especificas de esta cuantizacion.
- Idiomas soportados no especificados en la model card; la licencia Apache 2.0 proviene del checkpoint upstream fijado.
- El recuento de parametros en Hugging Face no esta verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-1.7B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Revision fijada del upstream: https://huggingface.co/Qwen/Qwen3-1.7B/tree/70d244cc86ccca08cf5af4e1e306ecf908b1ad5e
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/qwen3-1.7b-nvfp4/
- Repositorio vLLM: https://github.com/vllm-project/vllm
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3-1.7B-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen3-1.7B-NVFP4/blob/main/accuracy-by-size.csv
