# qikp/kite-10.1-13m-base

## Resumen
Kite 10.1 (13M) es un modelo de lenguaje de 13,7 millones de parametros desarrollado por el usuario qikp y publicado en Hugging Face bajo la arquitectura Qwen3. Se trata de un modelo base (no instruct) muy pequeno, entrenado desde cero sobre el primer shard del dataset nvidia/Nemotron-ClimbMix con un unico epoch, con el objetivo de servir como experimento de entrenamiento de bajo coste y como base para tareas de generacion de texto en ingles.

Su relevancia es principalmente educativa y de investigacion: permite estudiar el comportamiento de la arquitectura Qwen3 a escala minima, validar pipelines de fine-tuning y servir de referencia para comparar tokenizadores y recetas de entrenamiento. No esta pensado para cargas de produccion, tal como senala el propio autor en la model card.

El modelo usa el tokenizador pika 6, esta disponible en formato safetensors con libreria transformers y se distribuye con licencia CC0-1.0, lo que lo hace completamente libre para cualquier uso, incluido el comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (tag `qwen3`) |
| Parametros totales | 13.707.920 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible de forma oficial (compatible con cuantizacion estandar al ser transformers/safetensors) |
| Idiomas soportados | ingles (en) |
| Licencia | CC0-1.0 |
| Formato de pesos | safetensors |
| Tokenizador | pika 6 (https://huggingface.co/qikp/pika-6) |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento
Kite 10.1 sigue la arquitectura Qwen3, una familia de transformers decoder-only. Con 13,7 millones de parametros totales, se trata de una version muy reducida de dicha arquitectura, orientada a experimentacion. La informacion disponible no detalla el numero de capas, dimensiones ocultas, cabezas de atencion ni la longitud maxima de contexto.

El entrenamiento se realizo sobre el primer shard del shuffle de nvidia/Nemotron-ClimbMix que preparo Andrej Karpathy, durante 1 epoch, con batch size 10 y learning rate 0,001, empleando el tokenizador pika 6. No se indica en la informacion disponible si hubo fases de RLHF, DPO u otras tecnicas de alineacion, ni el numero total de tokens procesados. La model card menciona "beefier hyperparameters" en la version 10.1 respecto a versiones anteriores, sin especificar cuales.

## Capacidades
- Generacion de texto autoregresiva en ingles.
- Modelo base: no dispone de modo instruct, system prompts ni formato de chat preentrenado.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso especifico.
- Capacidad multilingue limitada al ingles (unico idioma declarado).
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.
- Adecuado para experimentacion con fine-tuning y como punto de partida para tareas sencillas de modelado de lenguaje.

## Casos de uso
- Investigacion educativa sobre arquitecturas transformer: util para estudiar el comportamiento de la arquitectura Qwen3 a escala minima y validar implementaciones propias frente a una referencia pequena.
- Experimentos de tokenizacion: al publicarse junto al tokenizador pika 6, permite comparar metricas de compresion y perplejidad frente a otros tokenizadores como GPT-2 o Llama.
- Fine-tuning de bajo coste: su tamano de 13M permite realizar ajustes fino en una sola GPU de consumo en minutos, ideal para ensenar pipelines de entrenamiento (LoRA, full fine-tuning) sin grandes recursos.
- Pruebas de infraestructura de despliegue: sirve como modelo de humo (smoke test) para validar despliegues con transformers, Text Generation Inference o endpoints compatibles antes de pasar a modelos grandes.
- Generacion de texto basica en ingles en entornos con recursos muy limitados (por ejemplo, microcontroladores o entornos CPU-only), siempre que no se exija calidad alta.
- Generacion de datos sinteticos para filtrado o aumento de datasets de entrenamiento en tareas simples, aprovechando su licencia CC0-1.0.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en FP32: aproximadamente 55 MB solo para pesos (13,7M parametros x 4 bytes), mas overhead de activaciones y cache KV (no disponible).
- En FP16/BF16: unos 27 MB de pesos, facil de ejecutar en CPU.
- Cabe en cualquier GPU de consumo, incluso integradas, y es viable en CPU sin aceleracion.
- Opciones de despliegue: transformers (libreria oficial), Text Generation Inference (el repo declara `text-generation-inference`), y potencialmente llama.cpp u Ollama tras conversion a GGUF (no disponible de forma oficial).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Kite 10.1 (13M) | 13,7M | no disponible | CC0-1.0 | Hugging Face, transformers | Base en ingles, arquitectura Qwen3 |
| GPT-2 small | 124M | 1024 tokens | MIT | Hugging Face, transformers | Base en ingles, referencia clasica |
| TinyStories (modelos ~1M-33M) | variable | variable | variable | Hugging Face | Enfocados a generacion narrativa |
| SmolLM2-135M | 135M | 8192 tokens | Apache 2.0 | Hugging Face | Base/instruct moderno, mayor escala |

La comparativa es aproximada, ya que no hay benchmarks publicados de Kite 10.1 ni datos de contexto. Frente a GPT-2 small es 9 veces menor en parametros; frente a SmolLM2-135M es 10 veces menor.

## Limitaciones y advertencias
- Tamano muy reducido (13,7M parametros): la model card advierte explicitamente que no es adecuado para cargas de produccion.
- Solo entrenado en ingles; no soporta castellano ni otros idiomas de forma fiable.
- Modelo base sin instrucciones: no sigue ordenes de chat ni responde a prompts instruct sin fine-tuning previo.
- Alto riesgo de alucinacion y de generar texto incoherente o repetitivo por su escala y entrenamiento de un solo epoch.
- Sin informacion sobre sesgos: al entrenarse sobre Nemotron-ClimbMix (dataset web), puede heredar sesgos del corpus no documentados.
- Longitud de contexto no documentada: precaucion al usar prompts largos.
- Licencia CC0-1.0: sin restricciones para uso comercial, pero tambien sin garantias de ningun tipo.
- No se han publicado benchmarks que permitan estimar su calidad real frente a modelos de tamano similar.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/qikp/kite-10.1-13m-base
- Tokenizador pika 6: https://huggingface.co/qikp/pika-6
- Dataset de entrenamiento: https://huggingface.co/datasets/nvidia/Nemotron-ClimbMix
