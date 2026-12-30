# Xylolabs/Qwen3-0.6B-NVFP4

## Resumen

Xylolabs/Qwen3-0.6B-NVFP4 es una version cuantizada en formato NVFP4 (grupo de 16, FP4 E2M1, esquema W4A16) del modelo Qwen/Qwen3-0.6B, publicado por Xylolabs. La cuantizacion se ha realizado con ModelOpt mediante OBS/GPTQ sobre las 28 capas del decodificador, manteniendo los embeddings, las normalizaciones y la lm_head en BF16. El resultado es un checkpoint de 0,56-0,6 GB destinado a servir con vLLM usando la opcion `--quantization modelopt_fp4`.

El modelo resuelve un problema muy concreto: desplegar un LLM conversacional de 0,6 B de parametros con pesos de 4 bits en GPUs Blackwell/Hopper, reduciendo la huella de memoria frente a BF16 con una perdida de calidad medida y publicada. La ficha incluye datos propios de divergencia KL, perplejidad en WikiText-2 y acuerdo top-1 frente al modelo original, lo que permite evaluar de forma cuantitativa el coste de la cuantizacion.

Su relevancia actual radica en que permite ejecutar un modelo de la familia Qwen3 con contexto de hasta 32K en un dispositivo de 8 GB, con las herramientas de inferencia de vLLM, y ofrece un checkpoint reproducible con detalles de revision del modelo base (`c1899de289`) y de las capas cuantizadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de la familia Qwen3 (el checkpoint base Qwen/Qwen3-0.6B tiene 28 capas decodificadoras, segun la model card) |
| Parametros totales | 0,6 B (modelo base Qwen/Qwen3-0.6B; el recuento de parametros del checkpoint cuantizado no se ha verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32K (mencionado en la seccion de hardware: "cache for one 32K context") |
| Tipos de cuantizacion | NVFP4 W4A16 (ModelOpt, grupo de 16, FP4 E2M1); pesos en FP4, activaciones en BF16 en esta variante |
| Idiomas soportados | No disponible (la model card no enumera idiomas; los del modelo base Qwen3 no se detallan en la informacion proporcionada) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; compatible con transformers y vLLM (`--quantization modelopt_fp4`) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion post-entrenamiento del modelo Qwen/Qwen3-0.6B (revision `c1899de289a04d12100db370d81485cdf75e47ca`). La arquitectura subyacente es un transformer decoder-only de Qwen3, con 28 capas decodificadoras segun indica la model card; el modelo base tiene aproximadamente 0,6 B de parametros. No se aportan datos sobre el dataset de preentrenamiento, numero de tokens ni si hubo fases de RLHF o DPO en el modelo original.

La innovacion del checkpoint esta en la cuantizacion: se aplica ModelOpt NVFP4 con cuantizacion de pesos en FP4 E2M1 con escalas por grupo de 16 (esquema W4A16) usando OBS/GPTQ en las 28 capas del decodificador. Los embeddings, las normas y la `lm_head` permanecen en BF16. El archivo `model.safetensors` fue reemplazado el 2026-12-22: las capas que vLLM fusiona comparten una unica escala y los archivos no incluyen escalas de activacion, de modo que esta variante usa solo pesos cuantizados y activaciones en BF16.

## Capacidades

- Generacion de texto en modo conversacional, heredada de Qwen3-0.6B.
- Razonamiento basico y respuesta a preguntas: la model card reporta 50 aciertos de 60 preguntas cortas de hechos y aritmetica, igual que el modelo BF16, con decodificacion greedy y modo think desactivado.
- Posible modo de razonamiento extendido del modelo base Qwen3 (etiquetas think en Qwen3); no se documenta explicitamente en esta ficha mas alla de la mencion "thinking off" en la evaluacion.
- Soporte de tool calling y function calling: no documentado en la model card; depende del modelo base Qwen3-0.6B, pero no se detalla aqui.
- Capacidades de agente y razonamiento multipaso: no documentadas en la informacion proporcionada.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Compatibilidad con endpoints y text-generation-inference (tags `endpoints_compatible` y `text-generation-inference`).
- Contexto de hasta 32K tokens segun la seccion de hardware.

## Casos de uso

- Servicio conversacional de bajo coste: desplegar un asistente de chat en una GPU de 8 GB con vLLM (`vllm serve ... --quantization modelopt_fp4`), aprovechando el contexto de 32K para conversaciones multi-turno sin salir del presupuesto de memoria.
- Prototipado en entornos de investigacion con GPU modestas: comparar el comportamiento de Qwen3-0.6B en formato NVFP4 frente a BF16 usando las metricas publicadas (KL, perplejidad, top-1) antes de fijar un modelo en produccion.
- Evaluacion de pipelines de cuantizacion: actuar como referencia reproducible de cuantizacion ModelOpt NVFP4 con OBS/GPTQ, util para validar herramientas propias de compresion y servido.
- Generacion de texto en lotes sobre datos tabulares o documentos cortos: el tamano de 0,56-0,6 GB y la cache de 3,8 GB para 32K permiten procesar lotes grandes en una sola GPU.
- Chat de baja latencia en entornos edge con NVIDIA DGX Spark: la model card reporta 34,5 de perplejidad en WikiText-2 y 26,7 en held-out en DGX Spark, practicamente identicos a los obtenidos en H200.
- Pruebas de integracion de endpoints compatibles con la API de text-generation-inference: el tag `endpoints_compatible` facilita su uso en orquestadores que consuman modelos servidos por vLLM.
- Base para experimentos de destilacion o fine-tuning ligero: al estar en Apache 2.0 y con la arquitectura de Qwen3-0.6B, puede usarse como punto de partida legal para adaptaciones de dominio.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad frente al modelo BF16, medidas en ventanas de 512 tokens (80 ventanas de WikiText-2, 39 de chat y 40 held-out), usando las escalas de peso que aplica vLLM:

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | Mean KL | Top-1 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 0,56 GB | 0,08205 | 0,09193 | 0,09897 | 0,09098 | 85,10 % |

Perplejidad en servido con vLLM:

| Servido en vLLM | Redondeo | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---|---:|---:|
| Xylolabs NVFP4, NVIDIA H200 | solo pesos | 34,5 | 26,8 |
| BF16, NVIDIA H200 | - | 32,8 | 25,6 |
| Xylolabs NVFP4, NVIDIA DGX Spark | solo pesos | 34,5 | 26,7 |
| BF16, NVIDIA DGX Spark | - | 32,7 | 25,6 |

Nota de la model card: si ademas se cuantizan las activaciones a 4 bits, la perplejidad en DGX Spark sube a 38,5 y 30,5 en lugar de 34,5 y 26,7. En 60 preguntas cortas de hechos y aritmetica, la variante NVFP4 acierta 50 y BF16 acierta 50 (DGX Spark, decodificacion greedy, sin modo think).

No se publican resultados de benchmarks estandar como MMLU, HumanEval o GSM8K en la informacion proporcionada.

## Requisitos de hardware

- VRAM para pesos: 0,6 GB (0,56 GB segun la tabla de accuracy).
- Cache KV para un contexto de 32K: 3,8 GB; los buffers de vLLM se suman aparte, por lo que la propia model card recomienda planificar con una GPU de 8 GB.
- GPU recomendadas segun la informacion publicada: NVIDIA H200 (vLLM 0.35.0) y NVIDIA DGX Spark; el formato NVFP4 requiere soporte de FP4 en la GPU/stack de vLLM.
- GPU de consumo: no se documenta compatibilidad con RTX 4090 ni otras GPU de consumo; el formato NVFP4 y la ruta `modelopt_fp4` de vLLM se han validado en las plataformas citadas (H200 y DGX Spark).
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4`; la model card tambien enlaza text-generation-inference y endpoints compatibles; no se mencionan llama.cpp, GGUF ni Ollama para este checkpoint.
- Latencia y throughput: no disponibles (la model card no publica cifras de latencia ni tokens por segundo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Perdida frente a BF16 | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|---|
| Xylolabs/Qwen3-0.6B-NVFP4 | ~0,6 B | 32K | NVFP4 W4A16 (ModelOpt) | Mean KL 0,09098; perplejidad W2 34,5 vs 32,8 | Apache 2.0 | Hugging Face, vLLM |
| Qwen/Qwen3-0.6B (BF16) | ~0,6 B | 32K (segun Qwen3) | Ninguna | Referencia | Apache 2.0 | Hugging Face, transformers, vLLM |
| Qwen3-0.6B con activaciones tambien en 4 bits (variante citada en la model card) | ~0,6 B | 32K | FP4 pesos y activaciones | Perplejidad W2 38,5 vs 34,5 en DGX Spark | Apache 2.0 (del base) | No disponible como archivo en esta ficha |

No se dispone en la informacion proporcionada de comparativas con otros modelos cuantizados equivalentes (por ejemplo, versiones GPTQ/AWQ de Qwen3-0.6B de terceros).

## Limitaciones y advertencias

- La cuantizacion introduce una perdida medible: perplejidad en WikiText-2 de 34,5 frente a 32,8 en BF16 (H200) y acuerdo top-1 del 85,1 %; conviene validar tareas concretas antes de sustituir al modelo original.
- Si se anaden activaciones en 4 bits, la perplejidad empeora de forma notable (38,5 y 30,5 en DGX Spark frente a 34,5 y 26,7), segun advierte la model card.
- Los archivos se actualizaron el 2026-12-22 (escalas compartidas en capas fusionadas, sin escalas de activacion): si se descargo una copia anterior, debe volver a descargarse.
- Compatibilidad limitada: `modelopt_fp4` en vLLM se ha validado en H200 y DGX Spark; no hay informacion sobre GPUs de consumo ni sobre llama.cpp/Ollama.
- El modelo base es de 0,6 B de parametros: es propenso a errores en conocimiento factual, razonamiento complejo y matematicas de varios pasos; la evaluacion publicada solo cubre 60 preguntas cortas.
- No se documentan sesgos conocidos, cobertura de idiomas ni capacidades de tool calling en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero el modelo hereda las condiciones y las limitaciones del checkpoint base Qwen/Qwen3-0.6B; debe conservarse el aviso de licencia y `NOTICE`.
- La cache KV de 3,8 GB para 32K, sumada a los buffers de vLLM, puede sorprender en despliegues con presupuesto de 8 GB; conviene medir con carga real.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-0.6B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B
- Guia de ejecucion en Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/qwen3-0.6b-nvfp4/
- Repositorio de vLLM: https://github.com/vllm-project/vllm
- Repositorio de utiles de cuantizacion de Xylolabs (referenciado en los assets): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (en el propio repositorio): https://huggingface.co/Xylolabs/Qwen3-0.6B-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv (en el propio repositorio): https://huggingface.co/Xylolabs/Qwen3-0.6B-NVFP4/blob/main/accuracy-by-size.csv
