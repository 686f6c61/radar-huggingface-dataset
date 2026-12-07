# Xylolabs/gemma-4-26B-A4B-MLX-8bit

## Resumen

Gemma-4-26B-A4B-MLX-8bit es una cuantizacion a 8 bits en formato MLX del modelo google/gemma-4-26B-A4B, publicada por Xylolabs. El modelo base es un transformer de tipo mezcla de expertos (MoE) con 25.233.053.440 parametros totales y 4.000 millones de parametros activos por token (de ahi el sufijo A4B). Esta version esta pensada para ejecutarse con la libreria mlx-lm en hardware Apple Silicon, y omite la torre de vision presente en el modelo original, por lo que solo conserva las capacidades de generacion de texto.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE de 26B parametros en equipos de consumo con memoria unificada. El repositorio ocupa 26,8 GB y, segun la model card, encaja en configuraciones de Mac Studio con 48 GB o mas de memoria unificada, manteniendo una ventana de contexto de 32K tokens. La cuantizacion a 8 bits preserva la fidelidad respecto a los pesos BF16 originales con una divergencia KL muy baja en WikiText-2 (0,004689) y una tasa de coincidencia top-1 del 97,373%.

La licencia Apache 2.0 facilita el uso comercial, aunque conviene verificar las condiciones del modelo base original de Google, ya que la model card no detalla restricciones adicionales. El modelo lleva pocas descargas (170) y ninguna valoracion, lo que sugiere que es una publicacion reciente y poco contrastada por la comunidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), pesos en MLX |
| Parametros totales | 25.233.053.440 (25,2B) |
| Parametros activos | 4.000 millones (4B) por token |
| Longitud de contexto | 32K tokens |
| Tipos de cuantizacion | 8 bits (esta version); existe variante 4 bits del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-26B-A4B es un transformer de mezcla de expertos con 25,2B parametros totales y 4B activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano. La model card de esta cuantizacion no aporta detalles sobre el dataset de entrenamiento, el numero de tokens vistos ni si hubo etapas de RLHF o DPO; esa informacion deberia consultarse en la model card del modelo base original.

La innovacion principal de esta publicacion es el proceso de cuantizacion a 8 bits desarrollado por Xylolabs, que convierte los pesos BF16 de Transformers a formato MLX y los cuantiza manteniendo una fidelidad alta. La model card reporta divergencias KL medias muy bajas frente a los pesos BF16: 0,004689 en WikiText-2, 0,004118 en chat en bruto y 0,003810 en texto reservado, con tasas de coincidencia top-1 superiores al 97% en los tres conjuntos. Ademas, se ha eliminado la torre de vision del modelo original, por lo que esta version es exclusivamente de texto.

## Capacidades

- Generacion de texto en modo chat y completado, con soporte de plantillas de conversacion.
- Razonamiento y respuesta a prompts multi-turno gracias a la ventana de contexto de 32K tokens.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Vision: no soportada en esta version (torre de vision omitida).
- Modo thinking explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de texto local en Mac: ejecutar el modelo con mlx-lm en un Mac Studio con 48 GB o mas de memoria unificada para tareas de generacion y resumen sin depender de la nube, aprovechando la cuantizacion 8 bits para mantener calidad cercana a BF16.
- Generacion de documentacion tecnica: usar la ventana de 32K tokens para procesar archivos de codigo o especificaciones largas y producir resumenes o guias, con la ventaja de que los pesos caben en memoria unificada de un solo equipo.
- Prototipado de chatbots de atencion al cliente: desplegar conversaciones multi-turno con contexto largo en un entorno de desarrollo local antes de migrar a produccion, gracias a la baja divergencia KL respecto a BF16.
- Analisis de textos extensos: resumir informes, articulos o transcripciones de hasta 32K tokens en un flujo de trabajo offline sobre Apple Silicon.
- Evaluacion comparativa de cuantizaciones: usar esta version 8 bits como referencia de alta fidelidad frente a la variante 4 bits del mismo autor para decidir el equilibrio entre tamano y calidad en un despliegue concreto.
- Educacion e investigacion: reproducir experimentos con un MoE de 26B en hardware de consumo, sin necesidad de GPUs de datacenter, para estudiar el comportamiento de modelos grandes cuantizados.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad de la cuantizacion frente a los pesos BF16 del modelo base, no benchmarks de tareas estandar como MMLU o HumanEval.

| Metrica | MLX 8-bit | MLX 4-bit |
|---|---:|---:|
| Tamano | 26,811 GB | 14,468 GB |
| WikiText-2 KL | 0,004689 | 0,030878 |
| WikiText-2 top-1 | 97,373% | 92,902% |
| Raw chat KL | 0,004118 | 0,026823 |
| Raw chat top-1 | 97,098% | 92,961% |
| Held-out KL | 0,003810 | 0,031417 |
| Held-out top-1 | 97,255% | 91,686% |
| Answer check | 6/7 | 6/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 26,8 GB; se necesita memoria unificada suficiente para cargar los pesos mas el contexto. La model card recomienda 48 GB o mas para la version 8 bits.
- Hardware recomendado segun la model card: Mac Studio M5 Max con GPU de 40 nucleos y 48 GB, 64 GB o 128 GB de memoria unificada; Mac Studio M5 Ultra con 96 GB, 256 GB o 512 GB.
- Para 36 GB de memoria unificada, la model card recomienda la variante de 4 bits (14,5 GB) en lugar de esta.
- GPUs NVIDIA (A100, H100, RTX 4090): no disponibles para este formato; los pesos son MLX y estan pensados para Apple Silicon.
- Opciones de despliegue: mlx-lm (version 0.32.2 segun la model card) mediante el comando `mlx_lm.generate`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-26B-A4B-MLX-8bit | 25,2B totales, 4B activos | 32K | MLX 8 bits | Apache 2.0 | Hugging Face |
| Xylolabs/gemma-4-26B-A4B-MLX-4bit | 25,2B totales, 4B activos | 32K | MLX 4 bits | Apache 2.0 | Hugging Face |
| google/gemma-4-26B-A4B (base) | 25,2B totales, 4B activos | no disponible | BF16 Transformers | no disponible en la informacion | Hugging Face |

No se dispone de datos de rendimiento en tareas para comparar con otras familias de modelos; la comparativa se limita a las variantes del mismo modelo base.

## Limitaciones y advertencias

- La torre de vision ha sido eliminada: esta version no procesa imagenes.
- La cuantizacion a 8 bits introduce una divergencia pequena pero no nula respecto a BF16 (KL de 0,004689 en WikiText-2); para tareas de altisima precision puede ser preferible el modelo base.
- Solo funciona con la libreria mlx-lm y hardware Apple Silicon; no es compatible con vLLM, llama.cpp, Ollama ni GPUs NVIDIA.
- La model card no documenta sesgos, riesgos de alucinacion ni limitaciones por idioma; deben evaluarse con pruebas propias.
- El modelo base es de Google; aunque esta cuantizacion se publica bajo Apache 2.0, conviene revisar los terminos del modelo original para uso comercial.
- Publicacion muy reciente y con pocas descargas (170) y ninguna valoracion, por lo que la validacion comunitaria es escasa.
- La model card no detalla el proceso de cuantizacion mas alla de las metricas de fidelidad, lo que limita la reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B
- Variante 4 bits: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-MLX-4bit
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: incluido en el repositorio del modelo (./BENCHMARKS.md)
