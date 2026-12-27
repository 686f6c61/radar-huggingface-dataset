# Xylolabs/Qwen3-8B-Base-MLX-8bit

## Resumen
Xylolabs/Qwen3-8B-Base-MLX-8bit es una cuantizacion a 8 bits en formato MLX del modelo base Qwen/Qwen3-8B-Base, publicada por Xylolabs. El modelo original procede de la familia Qwen3 de Alibaba y esta pensado como modelo base de generacion de texto, sin ajuste instructivo, por lo que su uso directo se orienta a continuacion de texto y como punto de partida para ajuste fino. La cuantizacion reduce el peso del repositorio a 8,7 GB y permite ejecutarlo en Apple silicon mediante mlx-lm sobre el framework MLX. Es relevante para desarrolladores que trabajan en Mac con memoria unificada y necesitan un modelo de 8.000 millones de parametros con precision cercana a BF16 sin depender de CUDA.

La model card reporta una divergencia KL en WikiText-2 de 0,002972 y una coincidencia top-1 del 95,69 % frente a la referencia BF16, lo que indica una perdida muy pequena respecto al modelo original. El modelo cuantizado en 4 bits de la misma serie reduce el tamano a 5,0 GB pero empeora la KL a 0,024076 y la coincidencia top-1 al 92,373 %.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only del modelo Qwen3-8B-Base (no se detalla la arquitectura interna en la card); pesos cuantizados a 8 bits en formato MLX |
| Parametros totales | 8.000 millones segun el nombre del modelo base Qwen3-8B-Base; el recuento del repo no esta verificado |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32K segun la tabla de hardware de la model card |
| Tipos de cuantizacion | 8 bits (MLX); la serie incluye tambien una variante de 4 bits |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors en formato MLX (peso total del repo: 8,7 GB) |

## Arquitectura y entrenamiento
El modelo es una cuantizacion post-entrenamiento a 8 bits del modelo base Qwen/Qwen3-8B-Base, generada por Xylolabs con su pipeline de cuantizacion Tensix (referenciado como `tensix-bfp-gptq` en el repositorio). La model card no describe la arquitectura interna del Qwen3-8B-Base ni detalla el metodo exacto de cuantizacion (por ejemplo, calibracion o composicion del conjunto de calibracion), por lo que estos datos no estan disponibles en la informacion proporcionada. Se indica que la cuantizacion se compara contra una referencia BF16 y que los cambios respecto al modelo original se listan en el fichero `NOTICE`. No se informa de datos de entrenamiento, numero de tokens, composicion del dataset ni fases de RLHF/DPO, porque se trata de una cuantizacion de un modelo base ya existente.

## Capacidades
- Generacion de texto en modo de continuacion, propio de un modelo base sin ajuste instructivo.
- No incluye capacidades de chat o instrucciones por defecto: al ser modelo base, el formato conversacional no esta garantizado.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; no es una capacidad esperable en un modelo base.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponibles; es un modelo de texto.
- Inferencia local en Apple silicon mediante la libreria mlx-lm y el framework MLX.

## Casos de uso
- Continuacion de texto y generacion libre en Mac: ejecutariamos el modelo con `mlx_lm.generate` sobre Apple silicon para tareas de completado de texto, escritura asistida o generacion de borradores, aprovechando que los pesos ocupan 8,7 GB en memoria unificada.
- Punto de partida para ajuste fino: el modelo base con licencia Apache-2.0 y pesos en MLX sirve como base para LoRA o QLoRA en dominios especificos (tecnico, legal, codigo) antes de desplegar el modelo ajustado.
- Evaluacion comparativa de cuantizaciones: la model card publica metricas KL y top-1 frente a BF16 y frente a la variante de 4 bits, lo que permite usar el modelo para estudiar el impacto de la cuantizacion en calidad.
- Prototipado de pipelines de generacion de texto en entornos sin GPU: al ejecutarse en MLX sobre Apple silicon con 32K de contexto, es util para pruebas locales de aplicaciones que luego se portaran a CUDA.
- Generacion de datos sinteticos de preentrenamiento o ajuste: como modelo base de 8B y 32K de contexto, puede usarse para producir corpus de texto en lotes en equipos Apple de alta memoria (128-512 GB unificada segun la tabla de la card).
- Experimentacion academica en NLP: permite reproducir experimentos de lenguaje con un modelo de 8.000 millones de parametros en hardware de consumo Apple, con una perdida de calidad minima respecto a BF16 (KL de 0,002972 en WikiText-2).

## Benchmarks y rendimiento
La model card solo publica metricas de fidelidad de cuantizacion frente a la referencia BF16, no benchmarks estandar de tareas (MMLU, HumanEval, GSM8K, etc.). No se han publicado resultados de benchmarks de tareas en la informacion disponible.

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 8,70 GB | 0,002972 | 95,69 % | 0,001163 | 97,73 % |
| Xylolabs MLX 4-bit | 4,996857 GB | 0,024076 | 92,373 % | 0,015168 | 94,294 % |

## Requisitos de hardware
- VRAM/memoria unificada: los pesos ocupan 8,7 GB en 8 bits; a ello hay que sumar la cache KV para el contexto de hasta 32K tokens, que no se cuantifica y aumenta el consumo segun la longitud de la secuencia.
- GPU recomendadas: la model card solo contempla Apple silicon con 128 GB, 256 GB o 512 GB de memoria unificada. No se indican requisitos para GPU NVIDIA.
- GPU de consumo: cabe en equipos Apple con memoria unificada suficiente (la tabla de la card parte de 128 GB); no hay datos sobre compatibilidad con RTX 4090 u otras GPU consumer, ya que los pesos estan en formato MLX y no GGUF.
- Opciones de despliegue: mlx-lm sobre MLX (unico backend documentado). No se mencionan vLLM, llama.cpp, Ollama ni TGI para estos pesos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-8B-Base-MLX-8bit | 8B (segun modelo base) | 32K | 8 bits | Apache-2.0 | Apple silicon (MLX) |
| Xylolabs/Qwen3-8B-Base-MLX-4bit | 8B (segun modelo base) | 32K (no confirmado) | 4 bits | Apache-2.0 | Apple silicon (MLX) |
| Qwen/Qwen3-8B-Base (original) | 8B | no disponible en esta ficha | BF16 | Apache-2.0 | Multiplataforma (referencia) |

La variante de 4 bits ocupa 5,0 GB frente a 8,7 GB de la de 8 bits, a cambio de un aumento de la KL en WikiText-2 de 0,002972 a 0,024076 y una caida de la coincidencia top-1 de 95,69 % a 92,373 %. El modelo original Qwen3-8B-Base es la referencia de calidad BF16 y sirve como comparacion para medir la perdida introducida por la cuantizacion.

## Limitaciones y advertencias
- Modelo base: no esta ajustado para seguir instrucciones ni mantener formato de chat; su uso directo en aplicaciones conversacionales sin ajuste puede producir resultados pobres.
- Sesgos: no se documentan sesgos conocidos en la informacion proporcionada, pero al heredar el comportamiento del Qwen3-8B-Base, aplican los sesgos del corpus de entrenamiento original.
- Riesgo de alucinacion: propio de un modelo de lenguaje base; no se han publicado evaluaciones especificas para esta cuantizacion.
- Idiomas: no se especifican idiomas soportados en la informacion proporcionada.
- Rendimiento dependiente del backend: los pesos MLX solo son utilizables con MLX/mlx-lm; no son directamente compatibles con llama.cpp, vLLM u otros motores.
- Licencia Apache-2.0: permite uso comercial, pero deben respetarse las condiciones del modelo base y los cambios documentados en `NOTICE`.
- El recuento de parametros del repositorio aparece marcado como no verificado; el tamano de 8B procede del nombre del modelo base y no de un recuento comprobado en la card.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-Base-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Variante de 4 bits: https://huggingface.co/Xylolabs/Qwen3-8B-Base-MLX-4bit
- Guia del Model Zoo de Xylolabs: https://modelzoo.xylolabs.com/m/qwen3-8b-base-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Framework MLX: https://github.com/ml-explore/mlx
- Repositorio tensix-bfp-gptq (pipeline de cuantizacion de Xylolabs): https://github.com/XylolabsInc/tensix-bfp-gptq
- CSV de precision: https://huggingface.co/Xylolabs/Qwen3-8B-Base-MLX-8bit/blob/main/accuracy-by-size.csv
- Documento de benchmarks: https://huggingface.co/Xylolabs/Qwen3-8B-Base-MLX-8bit/blob/main/BENCHMARKS.md
