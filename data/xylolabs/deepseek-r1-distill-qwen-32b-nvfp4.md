# Xylolabs/DeepSeek-R1-Distill-Qwen-32B-NVFP4

## Resumen

DeepSeek-R1-Distill-Qwen-32B-NVFP4 es una version cuantizada en NVFP4 del modelo DeepSeek-R1-Distill-Qwen-32B, publicada por Xylolabs. Se trata, por tanto, de un derivado de segunda mano: el modelo original es un destilado de razonamiento de DeepSeek-R1 sobre la base Qwen2.5-32B, y esta ficha corresponde exclusivamente a la variante cuantizada a 4 bits en formato NVFP4 mediante ModelOpt (esquema W4A16_NVFP4).

La cuantizacion reduce el repositorio a 20,67 GB repartidos en 5 shards, manteniendo en BF16 los tensores `embed_tokens`, `lm_head` y las normalizaciones de capa para limitar la perdida de precision. El objetivo es desplegar un modelo de razonamiento de 32B en hardware con memoria limitada, en particular una sola NVIDIA DGX Spark, con la divergencia KL frente al BF16 documentada de forma explicita (KL media de 0,01664 y 94,62 % de acuerdo top-1 sobre ventanas de 512 tokens).

Es relevante ahora porque permite ejecutar un modelo de razonamiento de 32B con decodificacion de cadenas largas de pensamiento en aceleradores Blackwell con soporte NVFP4, usando vLLM con el backend `modelopt_fp4`, y porque el autor publica metricas de degradacion por tamano que facilitan decidir entre esta cuantizacion y otras alternativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Qwen2 (modelo base Qwen2.5-32B, destilado de DeepSeek-R1); cuantizacion NVFP4 W4A16 via ModelOpt |
| Parametros totales | 32B (modelo base); recuento sin verificar en el repositorio cuantizado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32 768 tokens (segun el comando de ejemplo con `--max-model-len 32768`); maximo del modelo base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | NVFP4 (4 bits en pesos, activaciones en BF16 dentro del esquema W4A16_NVFP4); `embed_tokens`, `lm_head` y layer norms en BF16 |
| Idiomas soportados | no disponible (la model card no declara lista de idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors (5 shards, 20,67 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-32B, un transformer decoder-only con atencion causal y RoPE, sobre el que DeepSeek aplico destilacion a partir de DeepSeek-R1. El proceso de destilacion del modelo original consiste en el ajuste fino supervisado sobre trazas de razonamiento generadas por el modelo grande, lo que produce un modelo que emite cadenas de pensamiento antes de la respuesta final, delimitadas por etiquetas think. No hay informacion disponible en esta ficha sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en el modelo base.

La innovacion de esta publicacion concreta es la cuantizacion: Xylolabs aplica ModelOpt con el esquema `W4A16_NVFP4`, en el que los pesos se almacenan en punto flotante de 4 bits con escalas por bloque (formato NVFP4, nativo de Blackwell) y las activaciones se mantienen en BF16. En la actualizacion del 23 de diciembre de 2026 se sustituyeron los pesos para que las capas que vLLM fusiona compartan una unica escala, lo que hace que las escalas aplicadas en inferencia coincidan con las usadas al medir la precision. El autor documenta la degradacion frente al BF16 con divergencia KL y acuerdo top-1 sobre 512 tokens, tanto en WikiText-2 como en ventanas de chat y de validacion.

## Capacidades

- Generacion de texto en modo conversacional y de razonamiento paso a paso, con cadenas de pensamiento delimitadas por etiquetas think heredadas de DeepSeek-R1.
- Resolucion de problemas de matematicas y razonamiento logico de multiples pasos.
- Generacion y comprension de codigo fuente.
- Cuantizacion NVFP4 con pesos en 4 bits, orientada a inferencia en GPU Blackwell y aceleradores compatibles con NVFP4.
- Integracion con `transformers`, text-generation-inference y vLLM mediante el backend `modelopt_fp4`.
- Compatibilidad con endpoints estilo OpenAI al servirse con vLLM.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Vision y audio: no disponibles.

## Casos de uso

- Inferencia en un nodo NVIDIA DGX Spark: el comando documentado `vllm serve ... --quantization modelopt_fp4 --max-model-len 32768` arranca con los 20,67 GB de pesos, lo que permite disponer de un modelo de razonamiento de 32B en un unico dispositivo con memoria limitada.
- Razonamiento matematico y resolucion de problemas en lote: se usa sobre conjuntos de problemas con cadenas de pensamiento largas, aprovechando la ventana de 32K tokens para prompts con contexto extenso y salidas de razonamiento prolongadas.
- Asistencia en codigo en entornos de desarrollo locales: el modelo puede autocompletar, explicar y refactorizar codigo en un servidor local con API compatible con OpenAI, sin enviar datos a un proveedor externo.
- Generacion de explicaciones y resumenes tecnicos con trazabilidad: las etiquetas think permiten separar el razonamiento interno de la respuesta final y auditar las cadenas intermedias en tareas de analisis.
- Evaluacion comparativa de cuantizaciones: los datos de KL y perplexidad por tamano publicados por el autor permiten usar este checkpoint como referencia frente a otras cuantizaciones del mismo modelo base antes de fijar una version en produccion.
- Servicio de chat conversacional moderado: descargas bajas (459) y acuerdo top-1 del 94,62 % frente a BF16 indican que la degradacion es pequeña, por lo que es adecuado para tareas de chat informativo donde un error ocasional en el razonamiento es tolerable.
- Despliegue en pipelines de inferencia con vLLM: el backend `modelopt_fp4` y la compatibilidad con endpoints permiten integrarlo en la misma infraestructura que ya sirve otros modelos `modelopt`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor si publica metricas de fidelidad de la cuantizacion frente al modelo en BF16:

| Metrica | Xylolabs NVFP4 (W4A16) |
|---|---|
| Tamano | 20,67 GB |
| WikiText-2 KL | 0,02286 |
| Chat KL | 0,01456 |
| Held-out KL | 0,01250 |
| KL media | 0,01664 |
| Acuerdo top-1 | 94,62 % |
| Respuestas (7/7) | igual que BF16 (7/7) |

| Servido en vLLM | Escalas | Perplexidad WikiText-2 | Perplexidad held-out |
|---|---|---|---|
| Xylolabs NVFP4, NVIDIA DGX Spark | solo pesos | 7,8 | 10,9 |
| BF16, NVIDIA DGX Spark | - | 7,2 | 10,9 |

Las metricas KL se calcularon sobre 80 ventanas de WikiText-2, 39 ventanas de chat y 40 ventanas de validacion de 512 tokens, usando las escalas que aplica vLLM.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 20,67 GB; con KV cache y activaciones para 32 768 tokens se requiere por encima de esa cifra, aunque el autor no publica el total exacto.
- GPU recomendadas: NVIDIA DGX Spark (entorno donde el autor valida el arranque con vLLM 0.35.0rc1.dev1031); arquitecturas Blackwell con soporte NVFP4.
- Cabe en GPU de consumo: no disponible en la informacion proporcionada; no hay confirmacion de ejecucion en GPUs de gama alta para consumidores.
- Opciones de despliegue: vLLM con `--quantization modelopt_fp4` (opcion documentada); `transformers` y text-generation-inference aparecen en los metadatos, pero no hay instrucciones de ejecucion publicadas para ellos en esta ficha.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Nota: el recuento de parametros del repositorio es sin verificar y no se debe inferir el tamano de pesos ni la VRAM a partir del.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/cuantizacion | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| Xylolabs/DeepSeek-R1-Distill-Qwen-32B-NVFP4 | 32B (base) | 32 768 tokens (configurado) | NVFP4 W4A16, 20,67 GB | MIT | KL media 0,01664; top-1 94,62 % frente a BF16 |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-32B | 32B | no disponible en esta ficha | BF16 (original) | MIT (modelo base) | Perplexidad WikiText-2 7,2 en DGX Spark (segun esta model card) |
| Otras cuantizaciones del mismo base | 32B | segun configuracion | GGUF, AWQ, GPTQ u otras (referidas como "other quants" en BENCHMARKS.md) | segun el repositorio | comparadas en accuracy-by-size.csv, no disponibles aqui en detalle |

La unica alternativa realmente comparable con datos en la informacion proporcionada es el modelo base en BF16; el autor remite a su documentacion externa para el resto de cuantizaciones.

## Limitaciones y advertencias

- Riesgo de alucinacion: heredado del modelo base; las cadenas de razonamiento largas pueden contener pasos plausibles pero incorrectos, especialmente en matematicas y codigo.
- Degradacion por cuantizacion: aunque el acuerdo top-1 es del 94,62 %, la KL no es nula y la perplexidad en WikiText-2 sube de 7,2 a 7,8; no conviene usar esta version como referencia de calidad absoluta.
- Hardware especifico: NVFP4 esta pensado para arquitecturas Blackwell y el backend `modelopt_fp4` de vLLM; no se garantiza ejecucion en GPU anteriores.
- Longitud de contexto: el comando de ejemplo fija 32 768 tokens; el modelo base puede admitir mas, pero no esta verificado en esta cuantizacion.
- Idioma: la model card no declara idiomas soportados; no hay garantia de rendimiento fuera de los idiomas dominantes del modelo base.
- Licencia MIT declarada en el repositorio, pero el uso comercial depende tambien de los terminos del modelo base (DeepSeek-R1-Distill-Qwen-32B), que deben verificarse antes de producción.
- Repositorio recien actualizado (23 de diciembre de 2026): los pesos cambiaron y el autor indica que las capas fusionadas comparten escala; cualquier evaluacion previa puede no ser valida.
- Sin datos de tool calling ni de agentes verificados en esta ficha; no se debe asumir soporte de function calling en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/DeepSeek-R1-Distill-Qwen-32B-NVFP4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-32B
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/deepseek-r1-distill-qwen-32b-nvfp4/
- vLLM: https://github.com/vllm-project/vllm
- Repositorio del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks: https://huggingface.co/Xylolabs/DeepSeek-R1-Distill-Qwen-32B-NVFP4/blob/main/BENCHMARKS.md
- Datos de precision por tamano: https://huggingface.co/Xylolabs/DeepSeek-R1-Distill-Qwen-32B-NVFP4/blob/main/accuracy-by-size.csv
