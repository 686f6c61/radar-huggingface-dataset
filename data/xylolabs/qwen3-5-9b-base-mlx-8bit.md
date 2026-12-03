# Xylolabs/Qwen3.5-9B-Base-MLX-8bit

## Resumen

Qwen3.5-9B-Base MLX 8-bit es una cuantizacion en 8 bits del modelo base Qwen3.5-9B-Base de Qwen (Alibaba), publicada por Xylolabs y optimizada para su ejecucion en Apple Silicon mediante la libreria MLX. Se trata de un modelo de generacion de texto de tipo base (sin ajuste por instrucciones ni alineamiento conversacional), con 8.953.801.728 parametros reales segun los pesos safetensors, lo que lo situa en la categoria de modelos de ~9.000 millones de parametros.

El problema que resuelve esta publicacion concreta es el de ofrecer una version del modelo base que ocupe aproximadamente 9,51 GB en disco y pueda ejecutarse en hardware de Apple con una perdida de fidelidad muy baja respecto al original en bfloat16: la model card reporta una divergencia KL de 0,000773 en WikiText-2 y un 97,85% de acuerdo top-1 frente al modelo BF16 de referencia. Esto lo hace util para desarrolladores que quieran hacer inferencia local en Mac sin renunciar practicamente a la calidad del modelo original.

Es relevante ahora porque el ecosistema MLX permite aprovechar la memoria unificada de los chips Apple (M-series) para cargar modelos de este tamano, y porque el modelo base subyacente pertenece a la familia Qwen3.5, con licencia Apache-2.0, lo que facilita su uso comercial y su integracion en pipelines de generacion de texto. No obstante, al ser un modelo base, no incorpora alineamiento ni formato conversacional de fabrica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 8.953.801.728 |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8-bit affine, group size 64, sobre proyecciones lineales, embeddings y cabeza de salida; escalas y normas en bfloat16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria mlx) |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo base Qwen3.5-9B-Base mas alla de su pertenencia a la familia Qwen3.5 y de que se trata de un transformer de aproximadamente 9.000 millones de parametros. Tampoco se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; al ser un modelo base, lo habitual seria que no incluyera alineamiento por preferencias, pero este dato no se confirma en la informacion disponible.

La innovacion tecnica documentada se refiere exclusivamente al proceso de cuantizacion: se aplica cuantizacion affine de 8 bits con tamano de grupo 64 a todas las proyecciones lineales del modelo de lenguaje, a los embeddings y a la cabeza de salida, manteniendo escalas y normas en bfloat16. La model card reporta metricas de fidelidad frente al modelo BF16 de referencia (commit 68c46c4b): divergencia KL de 0,000773 y acuerdo top-1 del 97,85% en WikiText-2, y divergencia KL de 0,000771 con acuerdo top-1 del 98,15% en un conjunto held-out. La version de 4 bits del mismo autor presenta valores notablemente peores (KL de 0,024769 y top-1 del 91,32% en WikiText-2), lo que contextualiza la ganancia de calidad del formato de 8 bits a costa de casi duplicar el tamano (9,51 GB frente a 5,04 GB).

## Capacidades

- Generacion de texto autoregresiva a partir de pesos de modelo base, sin alineamiento por instrucciones.
- Razonamiento y conocimiento general heredados del modelo Qwen3.5-9B-Base, si bien su rendimiento concreto no se documenta en la informacion disponible.
- Soporte de tool calling o function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; la model card no enumera idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles en la informacion proporcionada.
- Ejecucion optimizada en Apple Silicon mediante MLX y la libreria mlx-lm.

## Casos de uso

- Inferencia local en Mac para generacion de texto: el modelo puede cargarse con mlx-lm en equipos Apple Silicon y generar continuaciones de texto aprovechando la memoria unificada; su tamano de 9,51 GB lo hace viable en configuraciones con 16 GB o mas de memoria unificada.
- Prototipado de aplicaciones de lenguaje sin dependencia de la nube: al ejecutarse localmente con MLX, permite iterar sobre prompts y flujos de generacion sin costes de API ni envio de datos a terceros.
- Base para ajuste fino o adaptacion posterior: al ser un modelo base con licencia Apache-2.0, puede servir como punto de partida para fine-tuning supervisado orientado a una tarea concreta antes de cuantizar de nuevo.
- Evaluacion comparativa de tecnicas de cuantizacion: las metricas de KL y acuerdo top-1 publicadas frente al modelo BF16 permiten usar esta version como referencia de calidad para medir el impacto de otras tecnicas de compresion.
- Generacion de texto en pipelines offline o por lotes: la libreria mlx-lm permite invocar el modelo desde scripts para tareas de completado de texto sobre corpus, sin necesidad de infraestructura GPU.
- Educacion e investigacion sobre modelos de lenguaje: su naturaleza de modelo base y su licencia permisiva facilitan su uso en entornos academicos para estudiar comportamiento de modelos de ~9.000 millones de parametros en hardware de consumo.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros). Si se documentan metricas de fidelidad de la cuantizacion frente al modelo BF16:

| Metrica | MLX 8-bit (9,51 GB) | MLX 4-bit (5,04 GB) |
|---|---:|---:|
| WikiText-2 KL | 0,000773 | 0,024769 |
| WikiText-2 top-1 | 97,85% | 91,32% |
| Held-out KL | 0,000771 | 0,030472 |
| Held-out top-1 | 98,15% | 91,36% |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 9,51 GB de pesos en disco; en memoria unificada se requiere un margen adicional para el contexto y los estados de atencion, por lo que se recomienda al menos 16 GB de memoria unificada.
- GPU recomendadas: chips Apple Silicon (M1, M2, M3, M4 y variantes Pro, Max y Ultra) con memoria unificada suficiente; no esta pensado para GPU NVIDIA, ya que el formato es MLX.
- Cabe en hardware de consumo: si, en equipos Apple con 16 GB o mas de memoria unificada; en configuraciones de 8 GB no es viable.
- Opciones de despliegue: mlx-lm (libreria oficial para ejecutar el modelo); no se documenta soporte para vLLM, llama.cpp, Ollama o TGI en la informacion proporcionada.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-9B-Base-MLX-8bit | 8.953.801.728 | No disponible | safetensors MLX 8-bit | Apache-2.0 | Cuantizacion 8-bit para Apple Silicon; KL 0,000773 |
| Xylolabs/Qwen3.5-9B-Base-MLX-4bit | No disponible | No disponible | safetensors MLX 4-bit | Apache-2.0 | Version 4-bit del mismo autor; 5,04 GB; KL 0,024769 |
| Qwen/Qwen3.5-9B-Base | No disponible | No disponible | safetensors BF16 | Apache-2.0 | Modelo original sin cuantizar; referencia de calidad |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser un modelo base, no esta alineado por instrucciones ni por preferencias humanas; puede producir texto incoherente, repetitivo o inapropiado si se usa directamente como asistente conversacional.
- Riesgo de alucinacion inherente a los modelos de lenguaje; la cuantizacion en 8 bits introduce ademas una pequena divergencia respecto al modelo BF16 (KL de 0,000773), aunque el acuerdo top-1 superior al 97% la mantiene acotada.
- No se documentan los idiomas soportados ni el comportamiento multilingue, por lo que no puede garantizarse un rendimiento adecuado fuera del ingles sin evaluacion previa.
- La longitud de contexto no esta disponible en la informacion proporcionada, lo que impide planificar aplicaciones que dependan de ventanas largas.
- La licencia Apache-2.0 permite uso comercial, pero se debe conservar el aviso de cambios indicado en el fichero NOTICE del repositorio.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es directamente utilizable en GPU NVIDIA ni en servidores x86 convencionales sin conversion previa.
- El repositorio tiene un numero muy bajo de descargas (37) y ninguna valoracion (0 likes), por lo que la validacion por parte de la comunidad es practicamente inexistente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Version 4-bit del mismo autor: https://huggingface.co/Xylolabs/Qwen3.5-9B-Base-MLX-4bit
- Libreria MLX: https://github.com/ml-explore/mlx
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
