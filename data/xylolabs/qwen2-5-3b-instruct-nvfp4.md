# Xylolabs/Qwen2.5-3B-Instruct-NVFP4

## Resumen
Xylolabs/Qwen2.5-3B-Instruct-NVFP4 es una cuantizacion NVFP4 (W4A16, 4 bits en pesos y activaciones en BF16) del modelo Qwen/Qwen2.5-3B-Instruct, publicada por Xylolabs. El modelo base es un transformer de 3B parametros desarrollado por el equipo Qwen (Alibaba), orientado a generacion de texto conversacional y ajustado con instrucciones. Esta version cuantizada reduce el peso a 2.184 GB en un unico shard en formato safetensors, manteniendo las capas de normalizacion y los embeddings atados (embed_tokens/lm_head) en BF16.

La relevancia de esta publicacion radica en que permite ejecutar un modelo de 3B parametros en GPUs con soporte NVFP4 (Blackwell, como la NVIDIA DGX Spark) dentro de vLLM con cuantizacion modelopt_fp4, manteniendo una divergencia KL media de 0.05021 frente a BF16 y un 90.98% de acuerdo top-1. Esto la hace adecuada para despliegues en produccion con restricciones de memoria y latencia, sin renunciar a una fidelidad numerica cercana al modelo original.

El checkpoint fue generado con ModelOpt (W4A16_NVFP4), una herramienta de cuantizacion de NVIDIA, y esta pensado para servirse con vLLM. No se dispone de informacion sobre los idiomas soportados en la model card de esta version cuantizada, aunque hereda las capacidades multilingues del modelo base Qwen2.5.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5), cuantizacion NVFP4 W4A16 |
| Parametros totales | no disponible (el recuento del repo es 2.184 GB en pesos cuantizados; el modelo base Qwen2.5-3B-Instruct tiene ~3B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (segun el ejemplo de lanzamiento con --max-model-len 32768) |
| Tipos de cuantizacion | NVFP4 (W4A16, pesos a 4 bits con escalas FP4, activaciones BF16); layer norms y embeddings en BF16 |
| Idiomas soportados | no disponibles en la model card de la version cuantizada |
| Licencia | other (ver LICENSE y NOTICE del repositorio) |
| Formato de pesos | safetensors (1 shard, 2.184 GB) |

## Arquitectura y entrenamiento
El modelo base Qwen/Qwen2.5-3B-Instruct es un transformer denso de la familia Qwen2.5, ajustado con instrucciones para tareas conversacionales y de generacion de texto. La version publicada por Xylolabs no reentrena el modelo: aplica cuantizacion de pesos NVFP4 con ModelOpt (W4A16_NVFP4), fijando las capas de normalizacion y los tensores embed_tokens/lm_head atados en BF16 para preservar la fidelidad numerica. La revision fuente del modelo base citada en la model card es aa8e72537993ba99e69dfaafa59ed015b17504d1.

La cuantizacion comparte una unica escala entre las capas que vLLM fusiona, segun la actualizacion del 2026-12-23, lo que facilita la carga y ejecucion en el servidor de inferencia. No se dispone de informacion en la model card sobre el dataset de entrenamiento original del modelo base (numero de tokens, composicion, uso de RLHF o DPO), por lo que se remite a la model card upstream de Qwen/Qwen2.5-3B-Instruct.

## Capacidades
- Generacion de texto y conversacion multi-turno con etiquetas think del modelo base (Qwen2.5-3B-Instruct).
- Razonamiento, codigo y matematicas propias del modelo base Qwen2.5 de 3B.
- Soporte de tool calling / function calling heredado del ajuste instructivo de Qwen2.5.
- Capacidades multilingues inheritadas del modelo base (no detalladas en la model card cuantizada).
- Ejecucion en vLLM con cuantizacion modelopt_fp4 para servidores compatibles con NVFP4.
- Comprension de ventanas de contexto de hasta 32.768 tokens segun la configuracion de lanzamiento indicada.

## Casos de uso
- Atencion al cliente automatizada: con 32.768 tokens de contexto puede gestionar conversaciones multi-turno extensas y records de interacciones previas, reduciendo la necesidad de resumir el historial.
- Generacion de codigo asistida: el modelo base Qwen2.5-3B-Instruct tiene buen rendimiento en tareas de codigo y puede integrarse en IDE o pipelines de revision gracias al soporte de tool calling.
- Agentes de automatizacion de tareas: fase de razonamiento y descomposicion de tareas con llamadas a herramientas mediante function calling, con consumo de memoria reducido al estar cuantizado en NVFP4.
- Servicio de inferencia de bajo coste: 2.184 GB de pesos permiten desplegar el modelo en una unica GPU DGX Spark con vLLM, reduciendo el footprint de VRAM frente a BF16.
- Prototipado rapido en investigacion: permite evaluar capacidades conversacionales de Qwen2.5-3B con una fidelidad numerica cercana a BF16 (KL media de 0.05021, top-1 del 90.98%).
- Chatbot interno para documentacion tecnica: con contexto de 32K tokens puede recibir fragmentos largos de manuales o guias y responder preguntas basadas en ellos.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye BENCHMARKS.md y accuracy-by-size.csv, lo que facilita estudiar el impacto de la cuantizacion en tareas propias.

## Benchmarks y rendimiento
Resultados publicados por Xylolabs comparando NVFP4 (W4A16) frente a BF16 sobre ventanas de 512 tokens (80 de WikiText-2, 39 de chat y 40 held-out):

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | KL media | Top-1 | Respuestas |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 2.18 GB | 0.03435 | 0.08575 | 0.03055 | 0.05021 | 90,98 % | 5/7 (BF16 6/7) |

| Servido en vLLM | Redondeo | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---|---:|---:|
| Xylolabs NVFP4, NVIDIA DGX Spark | solo pesos | 13,4 | 11,3 |
| BF16, NVIDIA DGX Spark | - | 13,1 | 11,2 |

La model card indica tambien que el lanzamiento de vLLM arranca en vLLM 0.35.0rc1.dev499 sobre una NVIDIA DGX Spark. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: los pesos ocupan 2.184 GB; sumando cache KV para 32.768 tokens y overhead de vLLM, se recomienda al menos 8-12 GB de VRAM segun configuracion (estimacion no publicada).
- GPU recomendadas: NVIDIA DGX Spark (Blackwell, con soporte NVFP4) es la plataforma validada en la model card; se requiere hardware con soporte NVFP4 para la cuantizacion modelopt_fp4.
- Cabe en GPU de consumo: no disponible explicitamente; las GPUs de consumo actuales (RTX 4090) no soportan NVFP4 de forma nativa, por lo que no es la via recomendada.
- Opciones de despliegue: vLLM (comando `vllm serve Xylolabs/Qwen2.5-3B-Instruct-NVFP4 --quantization modelopt_fp4 --max-model-len 32768`), con compatibilidad de endpoints TGI segun las etiquetas del repositorio.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Peso | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-3B-Instruct-NVFP4 | ~3B (base Qwen2.5-3B) | 32.768 | 2.184 GB | other | NVFP4 W4A16, pensado para vLLM y Blackwell |
| Qwen/Qwen2.5-3B-Instruct (BF16) | ~3B | 32.768 (base) | ~6-7 GB aprox. | Qwen license | Modelo base de referencia; mayor footprint |
| Otras cuantizaciones de Qwen2.5-3B (GGUF, AWQ, GPTQ) | ~3B | 32.768 | variable (2-4 GB) | segun el autor | Compatibles con llama.cpp/GPU consumer; no NVFP4 |

Los datos de rendimiento de las alternativas no se han publicado en la informacion proporcionada.

## Limitaciones y advertencias
- La cuantizacion NVFP4 introduce divergencia numerica frente a BF16 (KL media 0.05021, top-1 del 90.98%, 5/7 respuestas correctas frente a 6/7 en BF16), lo que puede degradar tareas sensibles a precision.
- La licencia es "other"; debe revisarse el fichero LICENSE y NOTICE del repositorio para conocer las restricciones de uso comercial y las obligaciones de atribucion, ademas de la licencia del modelo base Qwen2.5.
- La model card cuantizada no declara idiomas soportados ni sesgos; se heredan las limitaciones del modelo base Qwen2.5-3B-Instruct.
- Riesgo de alucinacion propio de un modelo de 3B parametros, especialmente en preguntas abiertas o contextos ambiguos.
- El soporte de NVFP4 esta limitado a hardware Blackwell (por ejemplo, NVIDIA DGX Spark) y a versiones de vLLM con la cuantizacion modelopt_fp4 integrada; no es portable a GPUs sin soporte FP4.
- La longitud de contexto maxima practica depende de la memoria de la cache KV en la GPU; 32.768 tokens es el valor de lanzamiento documentado, no un limite absoluto verificado.
- No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible, lo que limita la comparacion objetiva con otras alternativas.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-3B-Instruct-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/qwen2.5-3b-instruct-nvfp4/
- Repositorio de referencia Xylolabs tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- vLLM: https://github.com/vllm-project/vllm
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen2.5-3B-Instruct-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/Qwen2.5-3B-Instruct-NVFP4/blob/main/accuracy-by-size.csv
- LICENSE: https://huggingface.co/Xylolabs/Qwen2.5-3B-Instruct-NVFP4/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/Qwen2.5-3B-Instruct-NVFP4/blob/main/NOTICE
