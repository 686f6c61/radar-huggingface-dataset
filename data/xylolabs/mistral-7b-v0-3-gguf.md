# Xylolabs/Mistral-7B-v0.3-GGUF

## Resumen

Mistral-7B-v0.3-GGUF es una cuantizacion en formato GGUF del modelo base Mistral-7B-v0.3, publicada por el usuario Xylolabs en Hugging Face. No se trata de un modelo nuevo ni de un fine-tuning: es una conversion de los pesos originales de Mistral AI a formato GGUF para su uso con llama.cpp, con una unica variante publicada, Q4_K_M, de 4,373 GB. El modelo base es un transformer decoder-only denso de 7.248.023.552 parametros (aproximadamente 7,25 mil millones), con licencia Apache 2.0 y ventana de contexto de 32 000 tokens.

La relevancia de esta publicacion es practica: permite ejecutar Mistral-7B-v0.3 en hardware de consumo mediante llama.cpp, con una tabla de precision frente a BF16 publicada por el autor que cuantifica la degradacion introducida por la cuantizacion (KL divergence y top-1 accuracy sobre WikiText-2 y un conjunto held-out). Es, por tanto, una ficha de interes para desarrolladores que quieran desplegar localmente el modelo base de Mistral en lugar de depender de APIs.

Conviene subrayar que Mistral-7B-v0.3 es un modelo base, no instruction-tuned: no sigue instrucciones ni tiene formato de chat incorporado. La model card lo etiqueta explicitamente como `base-model` y el ejemplo de uso emplea `llama-completion` con un prefijo de texto, no un chat template. Cualquier uso conversacional requerira tecnicas de prompting few-shot o un fine-tuning posterior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (modelo base Mistral-7B-v0.3) |
| Parametros totales | 7.248.023.552 (7,25 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32 000 tokens (32K) |
| Tipos de cuantizacion | Q4_K_M (unico archivo publicado); la model card incluye metricas comparativas para Q8_0, Q6_K, Q5_K_M, Q4_K_M y Q3_K_M de llama.cpp |
| Idiomas soportados | en, ko (segun tags de Hugging Face) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base original en safetensors |
| Tamano del repo | 4,4 GB |
| Tamano del archivo Q4_K_M | 4,373 GB |
| Libreria | gguf (llama.cpp) |
| Pipeline | text-generation |
| Fecha de creacion | 2026-11-15 |
| Ultima actualizacion | 2026-11-30 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Mistral-7B-v0.3: un transformer decoder-only denso con atencion de ventana deslizante (sliding window attention) y 32 000 tokens de contexto, disenado por Mistral AI. Esta publicacion no aporta entrenamiento adicional: es una conversion y cuantizacion de los pesos originales. El autor declara explicitamente "We converted the weights to GGUF and quantized them" y remite a la release original para la citation.

La unica innovacion tecnica propia de esta publicacion es la cuantizacion Q4_K_M mediante llama.cpp, con evaluacion de fidelidad frente a BF16 publicada en la model card. Segun esos datos, Q4_K_M presenta una KL divergence de 0,010896 sobre WikiText-2 y 0,013479 sobre held-out, con top-1 de 94,877 % y 94,078 % respectivamente. Para comparar, Q8_0 alcanza KL de 0,000309 y top-1 de 99,132 % sobre WikiText-2. No se documentan en la informacion disponible los detalles del dataset de entrenamiento original de Mistral-7B-v0.3 (numero de tokens, composicion, RLHF/DPO), por lo que se consideran no disponibles en esta ficha.

## Capacidades

- Generacion de texto autoregresiva en modo continuacion de prefijo (modelo base, sin chat template).
- Razonamiento y conocimiento general heredados de Mistral-7B-v0.3.
- Generacion de codigo y matematicas a nivel de modelo base (sin garantias de instruction following).
- Soporte multilingue limitado a los idiomas declarados: ingles y coreano.
- Compatible con llama.cpp, lo que habilita despliegue local en CPU y GPU.
- No dispone de tool calling ni function calling nativo (es un modelo base).
- No dispone de modo thinking, vision ni audio.
- No soporta agentes ni razonamiento multi-paso de forma nativa; requeriria scaffolding externo.

## Casos de uso

- Continuacion de texto y autocompletado local: el modelo puede ejecutarse con `llama-completion -f prompt.txt -no-cnv` para tareas de continuacion de prefijo en entornos sin conectividad, gracias a su formato GGUF y su tamano de 4,4 GB.
- Prototipado e investigacion en maquinas de consumo: con 4,4 GB en Q4_K_M cabe en GPUs de 24 GB (RTX 4090, RTX 3090) con contexto completo de 32K, lo que permite experimentar con el modelo base de Mistral sin infraestructura dedicada.
- Generacion de texto por lotes en CPU: al ser GGUF y caber en memoria de sistemas con 16-32 GB de RAM, es adecuado para pipelines offline de generacion masiva de texto donde la latencia no es critica.
- Base para fine-tuning posterior: al ser un modelo base Apache 2.0, sirve como punto de partida para adaptaciones con LoRA o fine-tuning completo orientadas a tareas concretas (clasificacion, extraccion, resumen).
- Evaluacion comparativa de cuantizaciones: la model card publica metricas KL y top-1 para varias cuantizaciones, lo que permite usar este repo como referencia para medir el impacto de Q4_K_M frente a Q8_0 o Q6_K en un pipeline propio.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse integramente en local mediante llama.cpp, los datos no salen del equipo, lo que encaja en escenarios con datos sensibles donde no se permite el envio a APIs externas.
- Educacion y docencia: su tamano manejable y su condicion de modelo base lo hacen util para explicar tecnicas de cuantizacion y evaluacion de fidelidad (KL divergence, top-1) con datos publicados.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks estandar (MMLU, HumanEval, GSM8K). En su lugar, publica metricas de fidelidad de cuantizacion frente a BF16 sobre WikiText-2 y un conjunto held-out:

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out |
|---|---:|---:|---:|---:|---:|
| llama.cpp Q8_0 | 7,703 GB | 0,000309 | 99,132 % | 0,000491 | 99,010 % |
| llama.cpp Q6_K | 5,947 GB | 0,001637 | 98,186 % | 0,002647 | 97,412 % |
| llama.cpp Q5_K_M | 5,136 GB | 0,003555 | 97,309 % | 0,004722 | 96,529 % |
| Q4_K_M (publicado) | 4,373 GB | 0,010896 | 94,877 % | 0,013479 | 94,078 % |
| llama.cpp Q3_K_M | 3,523 GB | 0,036458 | 90,975 % | 0,049412 | 89,000 % |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,4 GB para los pesos Q4_K_M, mas overhead de contexto KV. Con 32K de contexto el consumo adicional de KV cache es significativo y debe presupuestarse aparte.
- GPU recomendadas segun la model card: RTX 4090 / RTX 3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada o 2 x 24 GB (48 GB), H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), H200 (141 GB), B200 (192 GB), B300 (288 GB).
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y RTX 5090 con contexto de 32K segun la tabla del autor.
- Sistemas unificados: DGX Spark (128 GB), Mac Studio M5 Max (128 GB), Mac Studio M5 Ultra (256 GB y 512 GB).
- Opciones de despliegue: llama.cpp (build enlazado en la model card, commit `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o superior) mediante `llama-completion`; el tag `endpoints_compatible` sugiere compatibilidad con endpoints de Hugging Face. No se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---:|---|---|---|
| Xylolabs/Mistral-7B-v0.3-GGUF (este) | 7,25 B | 32K | GGUF Q4_K_M (4,4 GB) | Apache 2.0 | Cuantizacion del modelo base, sin instruction tuning |
| mistralai/Mistral-7B-v0.3 (original) | 7,25 B | 32K | safetensors (BF16) | Apache 2.0 | Modelo base de referencia; mayor calidad, mayor huella de memoria |
| mistralai/Mistral-7B-Instruct-v0.3 | 7,25 B | 32K | safetensors | Apache 2.0 | Variante instruction-tuned, adecuada para chat y tool calling |
| Otras cuantizaciones GGUF del mismo base (QuantFactory, mradermacher) | 7,25 B | 32K | GGUF | Apache 2.0 | Mencionadas en el changelog del repo; ofrecen mas variantes de cuantizacion |

La comparativa con modelos de otros fabricantes del mismo tamano (por ejemplo, Llama 3.1 8B o Qwen2.5 7B) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones ni mantiene conversaciones de forma fiable sin scaffolding o fine-tuning.
- La model card solo declara ingles y coreano; el rendimiento en castellano no esta garantizado ni documentado.
- La cuantizacion Q4_K_M introduce una degradacion medible: top-1 de 94,877 % frente a BF16 sobre WikiText-2, con KL de 0,010896. Para tareas sensibles a la fidelidad, considerar Q6_K o Q8_0.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan mitigaciones especificas en esta publicacion.
- Sesgos conocidos del modelo base no documentados en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre los pesos convertidos; la responsabilidad de validacion recae en el usuario.
- Solo se publica un archivo (Q4_K_M); no hay variantes Q2, Q3, Q5, Q6 ni Q8 en este repo, aunque la model card incluye metricas de esas cuantizaciones calculadas por el autor.
- El tag de idiomas incluye coreano, lo que sugiere un interes particular del autor, pero no hay evaluacion multilingue publicada.
- Fecha de creacion y actualizacion en 2026: verificar la vigencia del build de llama.cpp enlazado antes de desplegar en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-GGUF
- Modelo base original: https://huggingface.co/mistralai/Mistral-7B-v0.3
- Build de llama.cpp referenciado: https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia Apache 2.0 del repo: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-GGUF/blob/main/LICENSE
- Grafica de KL divergence: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-GGUF/resolve/main/accuracy-mean-kl-dark.png
- Grafica de top-1 accuracy: https://huggingface.co/Xylolabs/Mistral-7B-v0.3-GGUF/resolve/main/accuracy-top1-dark.png
