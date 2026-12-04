# Xylolabs/Qwen3.5-9B-Base-MLX-4bit

## Resumen

Qwen3.5-9B-Base-MLX-4bit es una cuantizacion de 4 bits del modelo base Qwen3.5-9B-Base de Alibaba Qwen, publicada por Xylolabs y empaquetada en formato MLX para su ejecucion en Apple Silicon. El modelo original es un transformer denso de aproximadamente 8.950 millones de parametros (8,95 B), orientado a generacion de texto y preentrenado como modelo base, sin ajuste de instrucciones. Esta version reduce el peso de 9,51 GB (8 bits) a 5,04 GB, lo que permite ejecutarlo en equipos Mac con memoria unificada moderada.

La relevancia de esta ficha radica en que es una cuantizacion optimizada, no un simple redondeo: emplea cuantizacion afin de 4 bits con grupo de 64 sobre todas las proyecciones lineales, embeddings y cabeza de salida, con escalas y normas en bfloat16, y aplica un procedimiento de optimizacion OBS de Hessiano completo en dos pasadas con reajuste de escala y sesgo. Segun la model card, esto reduce la divergencia KL frente a BF16 en un 51,9 % en WikiText-2 y un 54,0 % en un conjunto held-out respecto al redondeo directo a 4 bits del mismo tamano.

Al tratarse de un modelo base (no instruct), su uso principal es la experimentacion, el ajuste fino y la generacion de texto sin plantilla conversacional. La licencia Apache-2.0 facilita el uso comercial, aunque los datos de idiomas y de rendimiento en benchmarks no estan disponibles en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5), segun modelo base |
| Parametros totales | 8.953.803.264 (8,95 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4 bits afin, grupo 64, escalas y normas en bfloat16; existe variante 8 bits del mismo autor |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX (safetensors), libreria mlx-lm |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base Qwen3.5-9B-Base, un transformer denso de 8,95 B de parametros. La model card de esta cuantizacion no detalla la composicion del dataset de preentrenamiento, el numero de tokens, ni si hubo fases de RLHF o DPO; esos datos pertenecen a la model card del modelo original y no se incluyen en la informacion proporcionada.

La innovacion tecnica de esta publicacion es el proceso de cuantizacion: cuantizacion afin de 4 bits con tamano de grupo 64 aplicada a todas las proyecciones lineales del modelo de lenguaje, embeddings y cabeza de salida, manteniendo escalas y normas en bfloat16. El autor indica que optimizo los pesos con un metodo OBS (Optimal Brain Surgeon) de Hessiano completo en dos pasadas, seguido de un reajuste de escala y sesgo. El resultado es un artefacto de 5,04 GB que, segun la tabla de precision incluida, mantiene un 91,32 % de acuerdo top-1 con BF16 en WikiText-2 y un 91,36 % en el conjunto held-out.

## Capacidades

- Generacion de texto autoregresiva a partir de un prompt, en modo completado (modelo base, sin formato de instrucciones).
- Razonamiento y conocimiento general heredados del preentrenamiento de Qwen3.5-9B-Base; no se documentan capacidades especificas en la model card de la cuantizacion.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada (al ser modelo base, no se garantiza).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; los idiomas no estan declarados.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.
- Ejecucion nativa en Apple Silicon mediante MLX y mlx-lm.

## Casos de uso

- Experimentacion en Mac con Apple Silicon: cargar el modelo con `mlx_lm.generate` permite probar un modelo de 9 B en memoria unificada sin GPU dedicada, gracias a los 5,04 GB de pesos cuantizados.
- Ajuste fino y destilacion: al ser un modelo base Apache-2.0, sirve como punto de partida para fine-tuning supervisado o LoRA en tareas especificas antes de desplegar una version instruct.
- Generacion de texto y completado de documentos: el modelo puede continuar parrafos tecnicos o narrativos; su naturaleza base lo hace adecuado para tareas de completado mas que de dialogo.
- Evaluacion de cuantizaciones: investigadores pueden reproducir la comparativa KL/top-1 frente a BF16 y a la variante 8 bits para estudiar el impacto de la cuantizacion en modelos de ~9 B.
- Prototipado offline en portatiles: al no requerir conexion ni servidores, permite iterar en local sobre prompts y pipelines de generacion en entornos con recursos limitados.
- Base para aplicaciones de retrieval-augmented generation en local: combinado con un indice vectorial, puede generar respuestas sobre documentacion propia en un Mac, siempre que se valide la calidad del modelo base para el dominio.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de la cuantizacion frente a BF16 (no benchmarks de tareas como MMLU o HumanEval):

| Cuantizacion | Tamano | WikiText-2 KL | Top-1 WikiText-2 | Held-out KL | Top-1 held-out |
|---|---:|---:|---:|---:|---:|
| MLX 8-bit | 9,51 GB | 0,000773 | 97,85 % | 0,000771 | 98,15 % |
| MLX 4-bit | 5,04 GB | 0,024769 | 91,32 % | 0,030472 | 91,36 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: los pesos ocupan 5,04 GB en 4 bits; con overhead de ejecucion (KV cache, buffers) se recomienda al menos 8 GB de memoria unificada, y 16 GB para contextos largos o lotes mayores.
- GPU recomendadas: no aplica GPU dedicada; el formato MLX esta pensado para Apple Silicon (series M1, M2, M3, M4 y superiores). Para CUDA seria necesario convertir a otro formato (por ejemplo GGUF o safetensors de PyTorch), no incluido en este repo.
- Cabe en GPU de consumo: si, en equipos Apple con memoria unificada de 8-16 GB; no esta empaquetado para GPU NVIDIA de consumo.
- Opciones de despliegue: `mlx-lm` (libreria oficial del repo). No se documentan vLLM, llama.cpp, Ollama ni TGI para este artefacto concreto.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-9B-Base-MLX-4bit | 8,95 B | No disponible | MLX 4 bits | Apache-2.0 | Hugging Face (34 descargas) |
| Xylolabs/Qwen3.5-9B-Base-MLX-8bit | 8,95 B | No disponible | MLX 8 bits | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-9B-Base | 8,95 B | No disponible | Safetensors BF16 | Apache-2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base, ya que la informacion proporcionada no incluye datos de modelos alternativos de otros autores con los que contrastar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Modelo base, no instruct: no sigue instrucciones de forma fiable ni mantiene un formato conversacional; para dialogo requiere ajuste o prompting cuidadoso.
- Perdida de fidelidad por cuantizacion: el 4 bits reduce el acuerdo top-1 con BF16 al 91,32 %, con una divergencia KL de 0,024769 en WikiText-2; tareas sensibles a la precision pueden degradarse.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se documentan mitigaciones especificas en esta cuantizacion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas: no declarados; no se puede garantizar un rendimiento multilingue equilibrado.
- Contexto: la longitud de contexto no esta indicada en la model card de la cuantizacion.
- Licencia: Apache-2.0 permite uso comercial, pero el autor remite a la licencia del modelo base y a las modificaciones listadas en `NOTICE`; conviene revisar ese fichero antes de redistribuir.
- Ecosistema limitado: solo se documenta MLX; no hay pesos GGUF ni soporte oficial para vLLM o TGI en este repositorio.
- Madurez: publicacion reciente (diciembre de 2026) con 34 descargas y 0 likes; sin validacion comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Variante 8 bits: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-MLX-8bit
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio de la herramienta de cuantizacion del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- CSV de precision: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-MLX-4bit/blob/main/accuracy-by-size.csv
