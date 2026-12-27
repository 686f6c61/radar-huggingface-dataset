# Xylolabs/DeepSeek-R1-Distill-Qwen-32B-NVFP4

## Resumen

DeepSeek-R1-Distill-Qwen-32B-NVFP4 es una version cuantizada en NVFP4 del modelo deepseek-ai/DeepSeek-R1-Distill-Qwen-32B, un modelo de generacion de texto de 32.000 millones de parametros derivado de Qwen2.5-32B y destilado a partir de DeepSeek-R1. La cuantizacion la publica Xylolabs mediante ModelOpt en formato W4A16_NVFP4, manteniendo en BF16 las capas `embed_tokens`, `lm_head` y las normalizaciones de capa, con un peso total de 20,67 GB repartido en 5 shards. El modelo base, desarrollado por DeepSeek, esta disenado para razonamiento de varios pasos y se distribuye con contexto de hasta 32.768 tokens en la configuracion de despliegue que acompania la tarjeta.

La relevancia de esta ficha reside en que ofrece el modelo de razonamiento de 32B en un formato de 4 bits pensado para GPUs Blackwell y hardware con soporte NVFP4, reduciendo el requisito de memoria frente a los pesos BF16 sin sacrificar demasiado: segun el autor, se obtiene una KL media de 0,01664 frente a BF16 y un acuerdo top-1 del 94,62% sobre ventanas de 512 tokens. Se sirve en vLLM con el backend `modelopt_fp4` y esta bajo licencia MIT, lo que facilita su uso comercial frente a otros modelos de razonamiento con licencias mas restrictivas. El repositorio suma 657 descargas y no registra likes; fue creado el 14 de diciembre de 2026 y actualizado el 26 de diciembre del mismo ano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only basado en Qwen2 (familia Qwen2.5); pesos cuantizados en NVFP4 (W4A16) con ModelOpt |
| Parametros totales | 32B (modelo base DeepSeek-R1-Distill-Qwen-32B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 32.768 tokens segun el comando de lanzamiento de vLLM (`--max-model-len 32768`) |
| Tipos de cuantizacion | NVFP4 W4A16 (weights-only 4 bits, activaciones en 16 bits); `embed_tokens`, `lm_head` y layer norms en BF16 |
| Idiomas soportados | No disponibles en la informacion de la ficha; el modelo base esta orientado al ingles y chino segun el autor upstream |
| Licencia | MIT |
| Formato de pesos | Safetensors (5 shards, 20,67 GB); cuantizacion ModelOpt `W4A16_NVFP4`; compatible con transformers y TGI (`endpoints_compatible`) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de Qwen2.5-32B que DeepSeek destilo a partir de DeepSeek-R1. La destilacion transfiere capacidad de razonamiento (cadenas de pensamiento) al modelo mas pequeno, en lugar de entrenar desde cero con RLHF/GRPO como el R1 original. La model card de esta ficha no detalla la composicion del dataset ni el numero de tokens de entrenamiento; esa informacion debe consultarse en la tarjeta upstream de deepseek-ai/DeepSeek-R1-Distill-Qwen-32B, que no se ha incluido aqui.

La innovacion tecnica de esta publicacion concreta es la cuantizacion. Xylolabs aplica ModelOpt para generar pesos NVFP4 W4A16 a partir de la revision `711ad2ea6a` del modelo base, manteniendo en BF16 las capas sensibles (embeddings, cabeza de salida y normalizaciones). El proceso de calibracion y los criterios de seleccion no se describen en la informacion disponible. El autor publica metricas de degradacion frente a BF16: KL media de 0,01664, acuerdo top-1 del 94,62% y perplejidad WikiText-2 de 7,8 frente a 7,2 del BF16 en DGX Spark. La version del 23 de diciembre de 2026 reemplazo los cinco shards para que las capas que vLLM fusiona compartan una sola escala.

## Capacidades

- Generacion de texto y razonamiento de varios pasos: el modelo base esta entrenado para producir cadenas de pensamiento antes de la respuesta. Si la tarjeta del modelo base usa etiquetas think, el modelo las emplea para separar razonamiento y respuesta.
- Razonamiento matematico y resolucion de problemas simbolicos, heredado de la destilacion de DeepSeek-R1.
- Generacion de codigo y explicaciones tecnicas.
- Conversacion multiturno (tag `conversational` en el repo), con plantilla de chat de Qwen2.5.
- Capacidad multilingue: no se detalla en la informacion disponible; el modelo base de Qwen2.5 suele cubrir ingles y chino y un conjunto amplio de idiomas, pero no hay datos en esta ficha.
- Sin soporte confirmado de tool calling, function calling ni vision en la informacion disponible.
- Sin modo thinking explicito distinto del propio formato del modelo base.

## Casos de uso

- Razonamiento matematico asistido: el modelo puede resolver problemas de algebra, probabilidad y calculo generando una cadena de pasos verificable, adecuado para tutoria o generacion de explicaciones didacticas gracias a su capacidad de razonamiento heredada de R1.
- Generacion de codigo en produccion: puede completar funciones y explicar fragmentos; su tamano de 32B y su cuantizacion NVFP4 permiten desplegarlo en una sola GPU Blackwell con vLLM para tareas de autocompletado o revision de codigo.
- Agente de investigacion o analisis: cadenas de pensamiento para descomponer preguntas complejas en subpasos y sintetizar resultados, con hasta 32K tokens de contexto para documentos largos.
- Asistente de documentacion tecnica: resumen y respuesta sobre manuales extensos gracias a la ventana de 32.768 tokens, util en sistemas de soporte interno.
- Evaluacion y comparacion de cuantizaciones: el repo incluye BENCHMARKS.md y accuracy-by-size.csv, por lo que sirve como referencia para medir el impacto de NVFP4 frente a BF16 en tareas propias.
- Inferencia en hardware Blackwell o DGX Spark: el autor documenta el despliegue en una NVIDIA DGX Spark con `--gpu-memory-utilization 0.8`, por lo que es un candidato para prototipos en esa plataforma.
- Generacion de datos sinteticos de razonamiento: puede producir trazas de pensamiento para entrenar o ajustar modelos menores, siempre que se controle la tasa de alucinacion.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (comparacion con BF16 del mismo modelo base, sobre 80 ventanas WikiText-2, 39 de chat y 40 held-out de 512 tokens, usando las escalas que aplica vLLM):

| Cuantizacion | Tamano | WikiText-2 KL | Chat KL | Held-out KL | KL media | Top-1 | Respuestas correctas |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs NVFP4 (W4A16) | 20,67 GB | 0,02286 | 0,01456 | 0,01250 | 0,01664 | 94,62% | 7/7 (BF16: 7/7) |

| Servido en vLLM | Escalas | Perplejidad WikiText-2 | Perplejidad held-out |
|---|---|---:|---:|
| Xylolabs NVFP4, NVIDIA DGX Spark | solo pesos | 7,8 | 10,9 |
| BF16, NVIDIA DGX Spark | - | 7,2 | 10,9 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible para esta cuantizacion. Para consultar los numeros del modelo base sin cuantizar, debe acudirse a la tarjeta upstream de DeepSeek-R1-Distill-Qwen-32B.

## Requisitos de hardware

- VRAM para inferencia: el repo ocupa 20,67 GB en pesos. En vLLM, con `--gpu-memory-utilization 0.8` y `--max-model-len 32768`, se necesita al menos una GPU con 24-32 GB de memoria; en DGX Spark (memoria unificada compartida con la CPU) el autor recomienda dejar margen para la CPU.
- GPUs recomendadas: NVIDIA Blackwell (B100, B200) y DGX Spark para NVFP4 nativo; el backend `modelopt_fp4` de vLLM requiere soporte NVFP4. En GPUs sin ese soporte la cuantizacion no se ejecuta de forma eficiente.
- Consumer GPU: cabe en RTX 4090 (24 GB) con margen ajustado si se reduce la longitud de contexto o la utilizacion de memoria; en RTX 5090 (32 GB) hay mas holgura.
- Despliegue: vLLM (`--quantization modelopt_fp4`), transformers (libreria declarada), TGI (tag `text-generation-inference`). No se confirma soporte en llama.cpp, Ollama ni GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs DeepSeek-R1-Distill-Qwen-32B-NVFP4 | 32B | 32.768 tokens (configuracion vLLM) | NVFP4 (20,67 GB) | MIT | Hugging Face, 657 descargas |
| deepseek-ai/DeepSeek-R1-Distill-Qwen-32B | 32B | no disponible en esta ficha | BF16 | MIT (modelo base, segun la tarjeta upstream) | Hugging Face |
| Qwen2.5-32B (upstream base) | 32B | no disponible en esta ficha | BF16 | licencia Qwen (no MIT) | Hugging Face |
| DeepSeek-R1-Distill-Qwen-14B | 14B | no disponible en esta ficha | BF16 | MIT | Hugging Face |

La comparativa con la cuantizacion BF16 es la mas directa: la NVFP4 reduce el peso a 20,67 GB con una degradacion medida de 0,01664 de KL media y 94,62% de acuerdo top-1. Solo esta publicado en la informacion disponible; no hay datos de benchmarks estandar para comparar contra modelos de otra familia.

## Limitaciones y advertencias

- Degradacion de calidad medida: aunque el impacto es pequeno, la cuantizacion introduce un acuerdo top-1 del 94,62% frente a BF16 y un ligero aumento de perplejidad (7,8 frente a 7,2 en WikiText-2). No es equivalente exacto al modelo original.
- Riesgo de alucinacion: el modelo base genera cadenas de pensamiento y puede producir explicaciones plausibles pero incorrectas, especialmente en matematicas y codigo; debe validarse la salida en produccion.
- Sesgos: no se han documentado sesgos especificos en la informacion disponible; los hereda del modelo base Qwen2.5-32B y del proceso de destilacion desde R1.
- Idiomas: no hay informacion de cobertura multilingue en esta ficha; el modelo base se orienta principalmente a ingles y chino.
- Compatibilidad de hardware: NVFP4 requiere vLLM con `modelopt_fp4` y GPUs con soporte NVFP4; en hardware anterior no se aprovecha la cuantizacion y puede fallar el despliegue.
- Revision de pesos: los cinco shards se reemplazaron el 23 de diciembre de 2026 para que las capas fusionadas por vLLM compartan escala; descargas anteriores a esa fecha deben repetirse.
- Licencia MIT: favorable para uso comercial, pero debe revisarse el NOTICE para conocer los terminos del modelo base.
- No confirmado: soporte de tool calling, modo de razonamiento explicito y capacidades multimodales no aparecen en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/DeepSeek-R1-Distill-Qwen-32B-NVFP4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-32B
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/deepseek-r1-distill-qwen-32b-nvfp4/
- vLLM: https://github.com/vllm-project/vllm
- Repositorio de assets Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/DeepSeek-R1-Distill-Qwen-32B-NVFP4/blob/main/BENCHMARKS.md
- accuracy-by-size.csv: https://huggingface.co/Xylolabs/DeepSeek-R1-Distill-Qwen-32B-NVFP4/blob/main/accuracy-by-size.csv
- LICENSE: https://huggingface.co/Xylolabs/DeepSeek-R1-Distill-Qwen-32B-NVFP4/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/DeepSeek-R1-Distill-Qwen-32B-NVFP4/blob/main/NOTICE
