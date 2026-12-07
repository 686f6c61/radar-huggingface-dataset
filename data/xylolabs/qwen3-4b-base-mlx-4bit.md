# Xylolabs/Qwen3-4B-Base-MLX-4bit

## Resumen

Xylolabs/Qwen3-4B-Base-MLX-4bit es una cuantizacion de 4 bits del modelo base Qwen/Qwen3-4B-Base, publicada por Xylolabs y empaquetada en formato MLX para su ejecucion nativa en Apple Silicon. No se trata de un modelo nuevo, sino de una conversion de pesos orientada a inferencia eficiente en memoria unificada de Mac, manteniendo la licencia Apache-2.0 del modelo original. El repositorio ocupa 2,5 GB y contiene 4.022.468.096 parametros en safetensors.

La relevancia de esta ficha radica en que permite ejecutar un transformer denso de 4 mil millones de parametros en equipos Apple con memoria unificada, con una perdida de fidelidad respecto al BF16 de referencia cuantificada de forma explicita por el autor (KL de 0,024561 en WikiText-2 y 0,019352 en held-out). Es una opcion practica para prototipado local, generacion de texto y experimentacion con `mlx-lm` sin necesidad de GPU dedicada.

Al ser una cuantizacion de un modelo base (no instruct), no incorpora alineamiento conversacional ni modo de razonamiento explicito; su utilidad esta en el ajuste fino posterior o en tareas de continuacion de texto. La model card no detalla la composicion del dataset original ni los idiomas soportados, por lo que esos datos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen3-4B-Base; detalles no disponibles en la informacion proporcionada) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32K (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 4-bit (MLX); existe variante 8-bit del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), libreria `mlx` |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento a 4 bits de Qwen/Qwen3-4B-Base, un transformer denso de 4.022 millones de parametros. La model card no describe la arquitectura interna del modelo original (numero de capas, dimensiones de atencion, tipo de atencion, etc.), por lo que esos detalles se consideran no disponibles en la informacion proporcionada. Tampoco se documenta el proceso de entrenamiento original: numero de tokens, composicion del dataset, uso de RLHF o DPO.

La innovacion tecnica de esta publicacion es el pipeline de cuantizacion de Xylolabs, que reporta metricas de fidelidad frente a la referencia BF16. La version 4-bit actual (2,48 GB) mejora sustancialmente a la primera release (2,26 GB): la KL en WikiText-2 bajo de 0,068647 a 0,024561 y la KL en held-out de 0,058214 a 0,019352, segun el registro de actualizaciones de la model card. El autor publica tambien una variante 8-bit (4,27 GB) con KL de 0,001638 y 0,001325 respectivamente, lo que permite calibrar el coste de la cuantizacion agresiva.

## Capacidades

- Generacion de texto y continuacion de prompts, al ser un modelo base sin alineamiento instruct.
- Razonamiento y codigo: capacidades heredadas de Qwen3-4B-Base, aunque no se documentan evaluaciones especificas en la informacion disponible.
- Soporte de tool calling / function calling: no disponible (modelo base, sin post-entrenamiento para herramientas).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma nativa; requeriria ajuste fino.
- Capacidades multilingues: no documentadas en la model card.
- Capacidad especial: inferencia nativa en Apple Silicon mediante MLX, con contexto de 32K segun la tabla de hardware del autor.
- No se menciona modo thinking, vision ni audio en la informacion proporcionada.

## Casos de uso

- Prototipado local en Mac: ejecutar `mlx_lm.generate` con el modelo en equipos Apple Silicon con memoria unificada, aprovechando el formato MLX nativo y los 2,5 GB de pesos para iterar rapidamente sin GPU dedicada.
- Continuacion de texto y generacion de borradores: usar el modelo base para completar prompts tecnicos o creativos, con contexto de hasta 32K tokens para documentos largos.
- Base para ajuste fino (fine-tuning): al ser un modelo base Apache-2.0, sirve como punto de partida para adaptaciones con LoRA o QLoRA en tareas especificas antes de desplegar en produccion.
- Experimentacion con cuantizacion: comparar la fidelidad de la version 4-bit frente a la 8-bit del mismo autor usando las metricas KL y top-1 publicadas, para decidir el equilibrio memoria/calidad en un despliegue.
- Generacion de codigo en entornos de desarrollo locales: integrar el modelo en asistentes de editor que corran sobre Apple Silicon, aceptando la perdida de calidad de la cuantizacion 4-bit.
- Investigacion sobre degradacion por cuantizacion: emplear el par 4-bit/8-bit como caso de estudio reproducible con las metricas de WikiText-2 y held-out reportadas.
- Educacion y demos: desplegar el modelo en talleres o demos sobre portatiles Mac sin infraestructura cloud, gracias a su tamano reducido y licencia permisiva.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de cuantizacion frente a la referencia BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 2,48 GB | 0,024561 | 91,70% | 0,019352 | 93,04% |
| Xylolabs MLX 8-bit | 4,274 GB | 0,001638 | 97,18% | 0,001325 | 97,52% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 2,5 GB de pesos en 4-bit; con overhead de inferencia y cache KV para 32K de contexto, el consumo real sera mayor y dependera de la implementacion.
- GPU recomendadas: el formato es MLX, por lo que el hardware objetivo es Apple Silicon con memoria unificada (la model card lista configuraciones de 128 GB, 256 GB y 512 GB).
- Cabe en consumer GPU: no en el sentido tradicional; esta pensado para Mac con memoria unificada. Para GPU NVIDIA seria necesario reconvertir los pesos a otro formato (por ejemplo GGUF), lo cual no se documenta en la informacion disponible.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate`); no se documentan vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| Xylolabs/Qwen3-4B-Base-MLX-4bit | 4,02B | 32K | 4-bit MLX | Apache-2.0 | Hugging Face (130 descargas) |
| Xylolabs/Qwen3-4B-Base-MLX-8bit | 4,02B | 32K | 8-bit MLX | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-4B-Base | 4,02B | no disponible en la informacion | BF16 | Apache-2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo autor y al modelo base original, ya que la informacion proporcionada no incluye datos de rendimiento de terceros que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Perdida de fidelidad por cuantizacion: el 4-bit presenta una KL de 0,024561 frente a BF16, muy superior a la del 8-bit (0,001638); en tareas sensibles a la precision puede degradarse la calidad.
- Modelo base sin alineamiento: no esta entrenado para seguir instrucciones ni para conversacion; puede generar contenido inapropiado o divagar si se usa directamente como asistente.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se documentan mitigaciones especificas.
- Sesgos conocidos: no documentados en la model card; se heredan los del modelo original Qwen3-4B-Base.
- Limitaciones de idioma: no se especifican los idiomas soportados, por lo que no se puede garantizar un rendimiento multilingue.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se deben respetar las condiciones del modelo original y revisar el fichero `NOTICE` con los cambios introducidos por el cuantizador.
- Dependencia de plataforma: el formato MLX limita el despliegue a Apple Silicon salvo reconversion manual de pesos.
- Madurez: el repositorio tiene pocas descargas (130) y una sola actualizacion relevante de pesos, lo que sugiere menor validacion comunitaria que el modelo original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Base-MLX-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Variante 8-bit del mismo autor: https://huggingface.co/Xylolabs/Qwen3-4B-Base-MLX-8bit
- MLX: https://github.com/ml-explore/mlx
- Repositorio del pipeline de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- CSV de precision por tamano: https://huggingface.co/Xylolabs/Qwen3-4B-Base-MLX-4bit/blob/main/accuracy-by-size.csv
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen3-4B-Base-MLX-4bit/blob/main/BENCHMARKS.md
