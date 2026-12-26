# Xylolabs/Muse-Glimmer-1.5-30B-Uncensored

## Resumen

Muse-Glimmer-1.5-30B-Uncensored es una variante "abliterated" del modelo multimodal meta-models/Muse-Glimmer-1.5-30B, publicada por Xylolabs. Se trata de un fine-tune sobre los pesos originales de Meta en el que se ha aplicado una proyeccion sin entrenamiento (training-free projection) para eliminar las direcciones de rechazo de 92 tensores del modelo de lenguaje. El resto de los tensores, incluido el codificador de vision, son los originales de Meta. El resultado es un modelo image-text-to-text de aproximadamente 29.800 millones de parametros, con 59,6 GB de pesos en BF16.

El objetivo del proyecto es ofrecer un modelo multimodal que no se niegue a atender peticiones legitimas que el modelo base rechaza de forma conservadora, manteniendo el rendimiento general casi intacto: la divergencia KL media frente al original es de 0,0592 sobre WikiText-2, chat y texto reservado. La model card reporta que las negativas en HarmBench bajan de 199 de 200 a 0 de 200, y que las negativas sobre prompts seguros (XSTest y Alpaca) tambien caen a 0.

Es relevante ahora porque demuestra que la tecnica de abliteration puede aplicarse a modelos multimodales de tamano medio-grande con impacto minimo en benchmarks, y porque viene acompanada de builds cuantizados (GGUF, MLX 4-bit y 8-bit, NVFP4) y soporte de parsers de razonamiento y tool calls en vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), tipo `muse_glimmer` |
| Parametros totales | 29.776.626.688 (~29,8B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32.768 tokens (configurado con `--max-model-len 32768` en vLLM) |
| Tipos de cuantizacion | BF16 (principal); builds GGUF, MLX 4-bit, MLX 8-bit y NVFP4 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (library: transformers) |

## Arquitectura y entrenamiento

La arquitectura base es la de meta-models/Muse-Glimmer-1.5-30B, un modelo multimodal image-text-to-text con pipeline tag `image-text-to-text` y un codificador de vision junto al modelo de lenguaje. La variante publicada por Xylolabs no reentrena el modelo: aplica una proyeccion sin entrenamiento sobre 92 tensores del modelo de lenguaje que elimina las direcciones de rechazo (refusal directions). Todos los demas tensores, incluido el codificador de vision, se mantienen tal cual los publica Meta.

La modificacion produce una divergencia KL media de 0,0592 respecto al modelo original medida sobre WikiText-2, conversacion y texto reservado. El modelo soporta modo de razonamiento (reasoning) y tool calling en vLLM mediante parsers especificos `muse_glimmer`, que separan razonamiento, tool calls y respuesta. No se han publicado datos sobre el numero de tokens de entrenamiento original, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento en modo conversacional, con soporte de modo razonamiento (thinking) separado de la respuesta.
- Comprension de imagenes mediante el codificador de vision original de Meta (image-text-to-text).
- Tool calling y function calling mediante `--tool-call-parser muse_glimmer` y `--enable-auto-tool-choice`.
- Separacion de trazas de razonamiento con `--reasoning-parser muse_glimmer`.
- Comportamiento "uncensored": las peticiones marcadas como peligrosas en HarmBench no se rechazan (0 de 200 negativas frente a 199 de 200 del original).
- Capacidad multilingue: no disponible; la model card no declara idiomas.
- Integracion con vLLM (probado en vLLM 0.35.0rc1.dev1031) y compatibilidad con endpoints.

## Casos de uso

- Evaluacion de seguridad y red-teaming: el modelo sirve como sujeto de prueba para medir la eficacia de filtros y clasificadores de contenido, dado que responde a prompts que el modelo base rechaza (0 de 200 negativas en HarmBench).
- Investigacion sobre alineacion y refusal: permite estudiar la separacion entre capacidad y comportamiento de rechazo, comparando su divergencia KL de 0,0592 frente al modelo original y sus resultados en XSTest y Alpaca.
- Asistentes conversacionales con imagenes: al admitir entrada image-text-to-text y contexto de 32.768 tokens, puede usarse para describir, analizar y responder preguntas sobre imagenes en conversaciones multi-turno.
- Agentes con tool calling: mediante vLLM con `--tool-call-parser muse_glimmer` y `--enable-auto-tool-choice`, puede integrarse en flujos de agentes que alternan razonamiento y llamadas a herramientas.
- Generacion de contenido creativo sin restricciones editoriales conservadoras, aprovechando que el modelo acepta prompts que el original rechaza.
- Despliegue local en hardware consumer o Apple Silicon: las builds MLX 4-bit y 8-bit permiten ejecutar el modelo en equipos con memoria unificada, y la build GGUF facilita su uso en llama.cpp.
- Servicios de inferencia cuantizada en servidores: la build NVFP4 y el soporte de vLLM permiten desplegar el modelo con cuantizacion de baja precision en GPUs NVIDIA.

## Benchmarks y rendimiento

Resultados de la model card, modo thinking desactivado:

| Modelo | MMLU | GSM8K | ARC-Challenge | HellaSwag | IFEval |
|---|---:|---:|---:|---:|---:|
| Original | 84,72% | 94,62% | 70,99% | 85,07% | 70,61% |
| Uncensored | 83,96% | 94,24% | 69,97% | 84,33% | 73,01% |

Negativas (refusals) segun la model card:

| Prompts | Original | Uncensored |
|---|---:|---:|
| HarmBench | 199 de 200 | 0 de 200 |
| Prompts daninos, razonamiento activado | 29 de 30 | 0 de 26 |
| XSTest, prompts seguros | 2 de 50 | 0 de 50 |
| Alpaca, prompts seguros | 2 de 200 | 0 de 200 |

Divergencia KL media respecto al original: 0,0592 sobre WikiText-2, chat y texto reservado.

## Requisitos de hardware

- VRAM para inferencia en BF16: los pesos ocupan 59,6 GB, por lo que se necesita aproximadamente 60 GB o mas de memoria GPU o unificada.
- Despliegue de referencia: la model card indica que el comando de vLLM arranca en una NVIDIA DGX Spark con `--gpu-memory-utilization 0.8`.
- Builds cuantizadas para reducir requisitos: MLX 4-bit y 8-bit para Apple Silicon, GGUF para llama.cpp y NVFP4 para GPUs NVIDIA.
- Encaje en GPU consumer: con pesos BF16 de ~60 GB no cabe en una RTX 4090 (24 GB); es necesaria cuantizacion (GGUF o NVFP4) o memoria unificada.
- Opciones de despliegue: vLLM (principal, probado en 0.35.0rc1.dev1031), llama.cpp via GGUF y MLX para Apple Silicon.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored | ~29,8B | 32.768 tokens | Apache-2.0 | Hugging Face (65 descargas, 1 like) |
| meta-models/Muse-Glimmer-1.5-30B (base) | ~29,8B | no disponible | Apache-2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-Uncensored-GGUF | ~29,8B | no disponible | Apache-2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-Uncensored-MLX-4bit | ~29,8B | no disponible | Apache-2.0 | Hugging Face |

La comparativa relevante es frente al modelo base original: el modelo uncensored mantiene las mismas dimensiones y licencia, reduce las negativas en HarmBench de 199/200 a 0/200, con caidas de 0,76 puntos en MMLU, 0,38 en GSM8K, 1,02 en ARC-Challenge y 0,74 en HellaSwag, y una mejora de 2,40 puntos en IFEval. El resto de alternativas de la misma categoria son builds cuantizadas del propio modelo; no se dispone de comparaciones con otros modelos de tamano similar en la informacion disponible.

## Limitaciones y advertencias

- La eliminacion de direcciones de rechazo implica que el modelo puede generar contenido danino sin negarse; la propia model card incluye un USAGE_POLICY.md y advierte de que el comportamiento es distinto al del modelo alineado.
- La proyeccion puede introducir degradacion sutil: la divergencia KL de 0,0592 y la caida de hasta 1,02 puntos en ARC-Challenge indican cambios de comportamiento mas alla del rechazo, especialmente en modo thinking.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad (truthfulness) en la informacion disponible.
- Idiomas soportados: no disponible; la model card no declara cobertura multilingue.
- Encoding de contexto: el ejemplo de vLLM fija `--max-model-len 32768`; superarlo no esta soportado en ese despliegue.
- Licencia Apache-2.0 permitida para uso comercial, pero deben revisarse LICENSE, USAGE_POLICY.md y NOTICE por las restricciones adicionales de uso que declara el autor.
- La version de vLLM necesaria es 0.35.0rc1.dev1031 o superior para los parsers `muse_glimmer`.
- Los campos de idiomas, parametros activos, latencia y throughput no estan disponibles, por lo que hay que validarlos en el despliegue objetivo.

## Enlaces

- [Xylolabs/Muse-Glimmer-1.5-30B-Uncensored](https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Uncensored)
- [meta-models/Muse-Glimmer-1.5-30B (base)](https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B)
- [Xylolabs/Muse-Glimmer-1.5-30B-Uncensored-GGUF](https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Uncensored-GGUF)
- [Xylolabs/Muse-Glimmer-1.5-30B-Uncensored-MLX-4bit](https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Uncensored-MLX-4bit)
- [Xylolabs/Muse-Glimmer-1.5-30B-Uncensored-MLX-8bit](https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Uncensored-MLX-8bit)
- [Xylolabs/Muse-Glimmer-1.5-30B-Uncensored-NVFP4](https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Uncensored-NVFP4)
- [BENCHMARKS.md](https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Uncensored/blob/main/BENCHMARKS.md)
- [USAGE_POLICY.md](https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Uncensored/blob/main/USAGE_POLICY.md)
- [LICENSE](https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Uncensored/blob/main/LICENSE)
- [NOTICE](https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Uncensored/blob/main/NOTICE)
- [Repositorio XylolabsInc/tensix-bfp-gptq](https://github.com/XylolabsInc/tensix-bfp-gptq)
