# Xylolabs/LingSante-3.1-air-VL-NVFP4

## Resumen

LingSante-3.1-air-VL-NVFP4 es una version cuantizada en NVFP4 del modelo multimodal inclusionAI/LingSante-3.1-air-VL, publicada por Xylolabs. Se trata de un modelo de tipo mixture-of-experts (MoE) con capacidad de vision y texto (pipeline image-text-to-text), distribuido en formato compressed-tensors con precision FP4 en los expertos enrutados y BF16 en el resto de componentes. El repositorio ocupa 76,08 GB repartidos en 16 shards.

La relevancia de esta publicacion radica en que reduce el peso del checkpoint original manteniendo una fidelidad numerica medida frente al modelo BF16 de referencia: el autor reporta un KL medio de 0,043875 en la variante W4A16 y de 0,081002 en W4A4 sobre WikiText-2, Chat y textos held-out, con una tasa de acuerdo top-1 del 91,38% y 88,28% respectivamente. El modelo se distribuye bajo licencia MIT y esta pensado para despliegue con vLLM.

La ficha se centra en la version cuantizada; los detalles de arquitectura y entrenamiento del modelo base no estan disponibles en la informacion proporcionada mas alla de lo indicado por el autor de la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (bailing_moe_v3_vl), transformer con expertos enrutados en capas 2 a 41 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (compressed-tensors nvfp4-pack-quantized); FP4 grupo-16 en expertos MoE enrutados; BF16 en encoder de vision, capas densas 0-1, atencion, expertos compartidos, routers, embeddings y lm_head |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (16 shards, 76,08 GB) |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de la familia bailing (bailing_moe_v3_vl) con encoder de vision y pipeline image-text-to-text. La cuantizacion de Xylolabs aplica FP4 con tamano de grupo 16 exclusivamente a los expertos MoE enrutados de las capas 2 a 41, dejando en BF16 el encoder de vision, las dos primeras capas densas, los mecanismos de atencion, los expertos compartidos, los routers, los embeddings y la cabeza de salida. Se ofrecen dos variantes de cuantizacion: W4A16 (pesos FP4, activaciones en mayor precision) y W4A4 (pesos y activaciones en FP4).

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO. Tampoco se detallan innovaciones tecnicas del modelo original mas alla de su naturaleza MoE multimodal. La cuantizacion se realizo sobre la revision upstream 1f398c93 de inclusionAI/LingSante-3.1-air-VL.

## Capacidades

- Generacion de texto y conversacion multi-turno (tag conversational).
- Comprension de imagenes y texto combinados (image-text-to-text): el pipeline declarado es multimodal.
- Razonamiento y generacion de codigo: no confirmado en la informacion disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (no se declaran idiomas).
- Capacidades especiales (modo thinking, audio, etc.): no disponibles.

## Casos de uso

- Analisis de documentos con imagenes: el modelo puede recibir capturas, escaneos o diagramas junto con texto y generar descripciones o respuestas, gracias a su pipeline image-text-to-text y al encoder de vision conservado en BF16.
- Asistentes conversacionales multimodales: integrable en aplicaciones de chat que combinan texto e imagen, con la ventaja de un checkpoint cuantizado de menor huella que el BF16 original.
- Clasificacion y extraccion de informacion de imagenes: util para pipelines que necesitan extraer datos estructurados de capturas o fotografias y devolverlos en texto.
- Despliegue en infraestructura con GPU Blackwell o H100: la cuantizacion NVFP4 esta orientada a aceleracion de hardware con soporte FP4, lo que permite servir el modelo con vLLM mediante `vllm serve Xylolabs/LingSante-3.1-air-VL-NVFP4 --trust-remote-code`.
- Evaluacion comparativa de cuantizacion: el repositorio incluye metricas de KL y acuerdo top-1 frente a BF16, lo que lo hace util como referencia para estudiar el impacto de NVFP4 en modelos MoE multimodales.
- Investigacion en eficiencia de inferencia: permite medir el compromiso entre precision (W4A16 frente a W4A4) y fidelidad numerica en un modelo MoE multimodal real.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad frente al checkpoint BF16 en WikiText-2, Chat y textos held-out (posiciones 256..510):

| Build | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Mean KL | Answers |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Xylolabs NVFP4 (W4A16) | 76,08 GB | 0,072730 | 91,38% | 0,023648 | 95,23% | 0,035247 | 93,47% | 0,043875 | 7/7 |
| Xylolabs NVFP4 (W4A4) | 76,08 GB | 0,136103 | 88,28% | 0,041655 | 93,42% | 0,065250 | 90,42% | 0,081002 | 7/7 |
| RTN NVFP4 mismo tamano (W4A16) | 76,08 GB | 0,086580 | 90,92% | 0,030016 | 94,08% | 0,045153 | 91,75% | 0,053916 | - |
| RTN NVFP4 mismo tamano (W4A4) | 76,08 GB | 0,147897 | 87,73% | 0,047137 | 92,84% | 0,075950 | 89,33% | 0,090328 | - |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 76,08 GB en disco; la VRAM necesaria para cargarlo en inferencia no esta confirmada en la informacion disponible, pero sera del orden del tamano del checkpoint mas el overhead de activaciones y cache KV.
- GPU recomendadas: no disponibles en la informacion proporcionada. La cuantizacion NVFP4 esta orientada a hardware con soporte nativo FP4 (generaciones recientes de GPU NVIDIA); el autor no especifica modelos concretos.
- Cabe en consumer GPU: no disponible; por el tamano del checkpoint (76,08 GB) no cabe en GPU de consumo con 24 GB o menos.
- Opciones de despliegue: vLLM, con el comando `vllm serve Xylolabs/LingSante-3.1-air-VL-NVFP4 --trust-remote-code`. No se mencionan otras opciones (llama.cpp, Ollama, TGI) en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs NVFP4 (W4A16) | MoE multimodal cuantizado | 76,08 GB | no disponible | MIT | Mean KL 0,043875; top-1 91,38% (WikiText-2) |
| Xylolabs NVFP4 (W4A4) | MoE multimodal cuantizado | 76,08 GB | no disponible | MIT | Mean KL 0,081002; top-1 88,28% (WikiText-2) |
| RTN NVFP4 mismo tamano (W4A16) | MoE multimodal cuantizado | 76,08 GB | no disponible | no disponible | Mean KL 0,053916; top-1 90,92% |
| inclusionAI/LingSante-3.1-air-VL | MoE multimodal BF16 | no disponible | no disponible | no disponible | Modelo base de referencia |

No se dispone de datos de otros modelos comparables de la misma categoria fuera de los incluidos en la model card.

## Limitaciones y advertencias

- La cuantizacion FP4 introduce degradacion numerica: el KL medio frente a BF16 es de 0,043875 en W4A16 y de 0,081002 en W4A4, con una caida de acuerdo top-1 de 91,38% a 88,28% en WikiText-2.
- La variante W4A4 presenta mayor divergencia que W4A16; para tareas sensibles a precision conviene evaluar W4A16.
- No se declaran idiomas soportados, por lo que el rendimiento multilingue es desconocido.
- No hay datos sobre sesgos, riesgo de alucinacion ni evaluaciones de seguridad en la informacion disponible.
- La licencia MIT del repositorio de cuantizacion no garantiza que el modelo base inclusionAI/LingSante-3.1-air-VL tenga las mismas condiciones; conviene revisar la licencia upstream antes de uso comercial.
- El modelo requiere `--trust-remote-code` en vLLM y codigo personalizado (custom_code), lo que implica ejecutar codigo del repositorio.
- El checkpoint de 76,08 GB exige infraestructura de GPU de alta capacidad; no es desplegable en GPU de consumo.
- La cuantizacion solo afecta a los expertos MoE enrutados; el resto permanece en BF16, por lo que el ahorro de memoria es parcial respecto al modelo original.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/LingSante-3.1-air-VL-NVFP4
- Modelo base: https://huggingface.co/inclusionAI/LingSante-3.1-air-VL
- Revision upstream: https://huggingface.co/inclusionAI/LingSante-3.1-air-VL/tree/1f398c937d6069994a156689636832c47d8c09be
- Repositorio de herramientas de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalles de benchmarks: BENCHMARKS.md (en el repositorio de Hugging Face)
- CSV de precision por tamano: accuracy-by-size.csv (en el repositorio de Hugging Face)
