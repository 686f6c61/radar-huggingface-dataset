# Xylolabs/Ornith-1.5-35B-A3B-MLX-8bit

## Resumen

Ornith-1.5-35B-A3B-MLX-8bit es una cuantizacion en 8 bits para Apple Silicon del modelo ornith-ai/Ornith-1.5-35B-A3B, publicada por Xylolabs mediante su herramienta tensix-bfp-gptq. El modelo base emplea una arquitectura de mezcla de expertos (MoE) identificada en los metadatos como qwen3_5_moe, con 35B parametros totales y aproximadamente 3B parametros activos por token, lo que permite un equilibrio entre capacidad y coste computacional por paso de inferencia.

La cuantizacion usa un esquema afino de 8 bits con grupos de 64 elementos, manteniendo normas, escalas y sesgos en BF16, y esta empaquetada en formato MLX para ejecutarse de forma nativa en el framework MLX de Apple. El repositorio ocupa 36,8 GB, coherente con el peso del modelo cuantizado a 8 bits. Se distribuye bajo licencia MIT, lo que facilita su uso comercial sin restricciones adicionales.

Su relevancia radica en que lleva un modelo MoE de 35B parametros a equipos con memoria unificada de 64 GB, con una fidelidad respecto al modelo BF16 de referencia muy alta (93,79% de acuerdo top-1 en WikiText-2 y 95,05% en prosa reservada). Esto lo hace interesante para desarrolladores que trabajan en MacBook Pro o Mac Studio y necesitan ejecutar localmente un modelo de generacion de texto de gran tamano con contexto de 32K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), familia qwen3_5_moe |
| Parametros totales | 35B (recuento sin verificar) |
| Parametros activos | 3B (segun denominacion A3B) |
| Longitud de contexto | 32K (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 8-bit affine con grupos de 64; normas, escalas y sesgos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | MLX safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos de la familia qwen3_5_moe, con 35B parametros totales y unos 3B activos por token. Esta variante es una cuantizacion post-entrenamiento realizada por Xylolabs con su herramienta tensix-bfp-gptq, que aplica cuantizacion afino de 8 bits con tamano de grupo 64 y mantiene en BF16 las normas, escalas y sesgos para preservar la estabilidad numerica. El resultado se empaqueta en formato MLX, optimizado para el framework de Apple Silicon.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base paso por fases de RLHF o DPO. La model card de esta cuantizacion se centra en la fidelidad numerica respecto al BF16 de referencia y en las instrucciones de ejecucion, no en los detalles de entrenamiento del modelo original.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline declarado (text-generation, conversational).
- Razonamiento y generacion de codigo propios de un modelo MoE de 35B, aunque no se detallan capacidades especificas en la model card.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; la model card no declara idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de desarrollo local en Mac: ejecutar el modelo con `mlx_lm.generate` en un MacBook Pro o Mac Studio de 64 GB para autocompletar codigo, explicar fragmentos y redactar documentacion tecnica sin enviar datos a la nube.
- Procesamiento de documentos largos: con 32K tokens de contexto, el modelo puede resumir informes, contratos o articulos extensos en una sola pasada, manteniendo coherencia entre secciones.
- Generacion de texto en pipelines editoriales: redaccion de borradores, reescritura y adaptacion de tono en flujos por lotes, aprovechando la fidelidad del 8-bit respecto al BF16 para evitar degradacion perceptible.
- Prototipado de aplicaciones conversacionales: integrar el modelo en una app de escritorio macOS mediante MLX para validar prompts y flujos de dialogo antes de migrar a infraestructura de servidor.
- Investigacion en cuantizacion: usar esta variante como referencia de comparacion frente a la version 4-bit OBS del mismo autor, midiendo el impacto de la precision en tareas concretas con las metricas KL y top-1 publicadas.
- Entornos con requisitos de privacidad: al ejecutarse localmente y bajo licencia MIT, es adecuado para procesar datos sensibles en equipos de analistas sin conexion externa.
- Educacion y demos: desplegar un modelo de 35B en talleres o aulas con hardware Apple, mostrando el comportamiento de una arquitectura MoE sin necesidad de GPUs dedicadas.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad frente al modelo BF16 de referencia, no benchmarks de tareas estandar:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 36,83 GB | 0,021960 | 93,79% | 0,015390 | 95,05% |
| Xylolabs MLX 4-bit (OBS) | 21,39 GB | 0,045142 | 91,28% | 0,046868 | 91,98% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada necesaria: 64 GB para ejecutar la variante 8-bit con contexto de 32K; el repositorio ocupa 36,8 GB.
- Equipos validados en la model card: MacBook Pro y Mac Studio con 64 GB, Mac Studio con 128 GB y Mac Studio Ultra con 256 GB, todos con contexto de 32K.
- GPU dedicadas (A100, H100, RTX 4090): no aplica, el formato MLX esta pensado para Apple Silicon; no se documenta soporte en CUDA.
- Cabe en GPU de consumo: no en el sentido tradicional; requiere un Mac con memoria unificada de al menos 64 GB.
- Opciones de despliegue: `mlx_lm.generate` segun la model card; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-MLX-8bit | 35B totales / 3B activos | 32K | MLX 8-bit | MIT | Hugging Face (183 descargas) |
| Ornith-1.5-35B-A3B-MLX-4bit (mismo autor) | 35B totales / 3B activos | 32K | MLX 4-bit | MIT | Hugging Face |
| Ornith-1.5-35B-A3B (modelo base) | 35B totales / 3B activos | no disponible | BF16 | no disponible | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base, ya que no se dispone de datos de rendimiento en tareas que permitan contrastarlo con otras familias. La diferencia principal entre la variante 8-bit y la 4-bit es el tamano (36,83 GB frente a 21,39 GB) y la fidelidad: la 8-bit logra 93,79% de acuerdo top-1 en WikiText-2 frente al 91,28% de la 4-bit.

## Limitaciones y advertencias

- El recuento de parametros (35B) figura como no verificado en los metadatos; no debe usarse para inferir el tamano exacto de pesos ni la VRAM.
- No se declaran idiomas soportados; el rendimiento en castellano no esta documentado.
- No hay informacion sobre sesgos, alineacion ni riesgo de alucinacion especifica del modelo base.
- La licencia MIT del repositorio de cuantizacion no garantiza que el modelo base tenga la misma licencia; conviene verificar la del modelo original antes de uso comercial.
- El formato MLX limita el despliegue a Apple Silicon; no es portable a GPUs NVIDIA ni a servidores x86 convencionales.
- La cuantizacion introduce una divergencia respecto al BF16 de referencia (KL de 0,021960 en WikiText-2); en tareas sensibles a la precision puede ser necesario comparar con el modelo original.
- Contexto maximo documentado de 32K; no se garantiza un comportamiento correcto mas alla de esa ventana.
- Solo 183 descargas y 0 likes en el momento de la consulta; el soporte de la comunidad es limitado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-8bit
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Variante 4-bit del mismo autor: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-4bit
- Herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: https://huggingface.co/Xylolabs/Ornith-1.5-35B-A3B-MLX-8bit/blob/main/BENCHMARKS.md
