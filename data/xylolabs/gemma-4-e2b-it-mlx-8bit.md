# Xylolabs/gemma-4-E2B-it-MLX-8bit

## Resumen

Xylolabs/gemma-4-E2B-it-MLX-8bit es una cuantizacion de 8 bits de los pesos de google/gemma-4-E2B-it, el modelo instructivo de la familia Gemma 4 de Google, publicada por Xylolabs para su uso con la libreria mlx-lm en Apple Silicon. Resuelve el problema de ejecutar un modelo multimodal de la familia Gemma 4 en hardware con memoria unificada de Apple, reduciendo el peso a 4,918 GB frente al BF16 original. Segun la model card, reproduce el 97,0 % de las decisiones de token (top-1) del modelo en BF16, con una divergencia KL media de 0,0088 en WikiText-2, chat y textos reservados.

El modelo conserva la modalidad image-text-to-text del modelo base —generacion de texto conversacional con entrada de imagenes— y la arquitectura original de Gemma 4 E2B. La ficha se centra en los datos publicados por el cuantizador; no hay datos de arquitectura, contexto ni entrenamiento en la informacion disponible, por lo que esos campos se marcan como no disponibles. Es relevante ahora porque permite probar y desplegar el modelo base en portatiles Mac con menos de 5 GB dedicados a pesos, algo imposible con el BF16.

La licencia es Apache 2.0, igual que la del modelo original, con los cambios del cuantizador documentados en el fichero NOTICE del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la del modelo base google/gemma-4-E2B-it) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K (mencionado en la model card como contexto de referencia para el calculo de memoria) |
| Tipos de cuantizacion | 8-bit (MLX); el repositorio publica tambien variantes de 3-bit y 4-bit de referencia |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX, libreria mlx) |

Otros datos relevantes: tamano del repo 5,0 GB; peso de los pesos 4,918 GB; pipeline image-text-to-text; creado el 2026-12-01 y actualizado el 2026-12-26; 338 descargas y 0 likes en el momento de la consulta.

## Arquitectura y entrenamiento

La arquitectura concreta del modelo base no esta detallada en la informacion disponible. Lo que si se conoce es el proceso de cuantizacion aplicado: Xylolabs genera pesos MLX de 8 bits a partir del checkpoint BF16 de google/gemma-4-E2B-it. La model card reporta dos metricas de fidelidad frente al BF16: la divergencia KL media (0,0088) y la coincidencia top-1 media de decisiones de token (97,0 %), evaluadas sobre WikiText-2, un conjunto de chat y un conjunto reservado. Por conjunto, las KL son 0,0087 en WikiText-2, 0,0107 en chat y 0,0070 en reservado.

La model card incluye una tabla comparativa con otras cuantizaciones del mismo modelo, que sirve como evidencia del metodo:

| Pesos | Tamano (GB) | KL media | KL WikiText-2 | KL chat | KL reservado | Top-1 media |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 3-bit | 2,017 | 0,4550 | 0,4900 | 0,4240 | 0,4511 | 76,6 % |
| mlx-lm 3-bit RTN (2b PLE) | 2,017 | 0,8476 | 0,8988 | 0,7763 | 0,8678 | 68,9 % |
| Xylolabs MLX 4-bit | 3,160 | 0,0615 | 0,0649 | 0,0568 | 0,0628 | 91,4 % |
| Xylolabs MLX 8-bit | 4,918 | 0,0088 | 0,0087 | 0,0107 | 0,0070 | 97,0 % |

Los ficheros de 3 y 4 bits estan por debajo de 4,5 bits por peso (bpw) para ahorrar memoria. La metodologia detallada y la comparacion con artefactos de otros publicadores se remite a BENCHMARKS.md en el repositorio.

## Capacidades

- Generacion de texto conversacional en modo instruct (la variante comunica que es un modelo "it"), segun el tag conversational.
- Procesamiento de imagenes como entrada junto a texto (pipeline image-text-to-text), lo que habilita preguntas y descripciones sobre imagenes combinadas con instrucciones en lenguaje natural.
- Inferencia compatible con llama.cpp no aplica: el formato es MLX y se ejecuta con mlx-lm.
- Soporte de tool calling / function calling: no disponible en la informacion publicada.
- Soporte de agentes y razonamiento multi-paso: no disponible; la model card solo propone invocar el modelo etiquetas think desde un agente de codigo.
- Capacidades multilingues: no disponible.
- Capacidades adicionales (thinking mode, audio, vision nativa): no disponible; la unica modalidad confirmada por el pipeline es image-text-to-text.

## Casos de uso

- Analisis de imagenes en local en un Mac: cargar el modelo con mlx-lm y pasar imagenes junto a preguntas concretas para descripcion, extraccion de informacion o resumenes; es adecuado porque el peso ocupa 4,918 GB, cabe en la memoria unificada de cualquier Apple Silicon moderno y no envia datos fuera del equipo.
- Asistente de escritorio con privacidad para entornos juridicos, medicos o de auditoria: al ejecutarse integramente en local, permite procesar documentos y capturas sensibles cumpliendo politicas que proscriben el uso de APIs externas; el contexto de 32K permite conversaciones largas con historial.
- Prototipado rapido de prototipos conversacionales sobre texto e imagen: con dos comandos de mlx-lm (generate y chat) el equipo obtiene una linea base funcional en minutos, sin necesidad de montar una infraestructura de inferencia GPU.
- Validacion de pipelines de agentes de codigo: la model card sugiere lanzar el modelo siguiendo un prompt que remite a la propia card; util como modelo local barato para ejecutar tareas auxiliares (resumir salidas compilador, explicar diffs) en herramientas de desarrollo que hablan con un endpoint local.
- Evaluacion de imagenes en flujos de control de calidad: combinado con scripts de Python sobre mlx-lm, permite pasar lotes de imagenes con instrucciones y registrar respuestas, util para preetiquetado o revisiones preliminares en pequeno volumen.
- Pruebas de ladrillo cuantizador en investigacion de cuantizacion: los datos de fidelidad (97,0 % top-1, KL 0,0088) y las variantes de 3 y 4 bits publicadas por el mismo autor lo convierten en una referencia reproducible para comparar esquemas de cuantizacion en Apple Silicon.
- Inferencia offline en portatil: al no requerir red, sirve como demostracion de modelos Gemma 4 en demostraciones o formaciones donde no hay acceso a internet.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de la cuantizacion frente al BF16 del modelo base, no benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.). Esas metricas se recogen en la tabla anterior: KL media 0,0088 y top-1 media 97,0 % para la variante de 8 bits.

No se han publicado resultados de benchmarks de tarea en la informacion disponible.

## Requisitos de hardware

- Memoria para los pesos: 4,918 GB en 8 bits, segun la model card. La propia card indica anadir memoria para un contexto de 32K.
- VRAM/unified memory estimada para inferencia: el modelo no usa VRAM CUDA sino memoria unificada de Apple Silicon; con 4,9 GB de pesos, 8 GB de memoria unificada es el minimo funcional con contexto corto, y 16 GB o mas se recomienda para contexto 32K.
- GPU recomendadas (Apple): cualquier Mac con Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). En modelos con menos de 16 GB conviene limitar la longitud de contexto por debajo de 32K.
- GPU CUDA (A100, H100, RTX 4090): no aplica directamente, el formato MLX no se ejecuta en CUDA; para usar el modelo original en GPU NVIDIA habria que recurrir al checkpoint BF16 de google/gemma-4-E2B-it o a cuantizaciones GGUF compatibles con llama.cpp, no disponibles en este repositorio.
- Opciones de despliegue: mlx-lm (generate y chat), y bibliotecas compatibles con MLX. No se indica compatibilidad con vLLM, TGI, Ollama ni llama.cpp.
- Latencia y throughput: no disponible; la model card no publica tiempos.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano de pesos | Contexto | Fidelidad frente a BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs/gemma-4-E2B-it-MLX-8bit | Cuantizacion 8-bit MLX de Gemma 4 E2B-it | 4,918 GB | 32K | KL 0,0088; top-1 97,0 % | Apache 2.0 | Hugging Face, 338 descargas |
| Xylolabs MLX 4-bit (misma ficha) | Cuantizacion 4-bit MLX del mismo modelo | 3,160 GB | 32K | KL 0,0615; top-1 91,4 % | Apache 2.0 | Publicado en el mismo repositorio |
| Xylolabs MLX 3-bit (misma ficha) | Cuantizacion 3-bit MLX del mismo modelo | 2,017 GB | 32K | KL 0,4550; top-1 76,6 % | Apache 2.0 | Publicado en el mismo repositorio |
| mlx-lm 3-bit RTN (2b PLE) | Cuantizacion de referencia de mlx-lm | 2,017 GB | no disponible | KL 0,8476; top-1 68,9 % | Apache 2.0 (el del modelo base) | Referencia citada en la ficha |
| google/gemma-4-E2B-it | Modelo base BF16 | no disponible | 32K | Referencia | Apache 2.0 | Hugging Face |

No se dispone de datos sobre otros modelos comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en esta ficha; el comportamiento etico y los sesgos del modelo base google/gemma-4-E2B-it no estan detallados en la informacion disponible.
- Riesgo de alucinacion: no cuantificado en la ficha; ademas, la cuantizacion introduce divergencia frente al BF16: aproximadamente un 3 % de decisiones de token distintas con la variante de 8 bits, y porcentajes muchisimo mayores en 4 y 3 bits.
- Limitaciones de contexto e idioma: la model card menciona 32K como referencia para el calculo de memoria, pero no documenta el limite exacto de contexto en la configuracion MLX; los idiomas soportados no se especifican.
- Restricciones de licencia: Apache 2.0, compatible con uso comercial, igual que el modelo original. La ficha indica que los cambios del cuantizador se documentan en NOTICE, por lo que conviene leer ese fichero si se redistribuye.
- Caveat de portabilidad: los pesos MLX no funcionan en CUDA; si se necesita ejecutar en GPUs NVIDIA, hay que usar el checkpoint original o cuantizaciones GGUF de terceros, y estas ultimas no estan publicadas en este repositorio.
- Verificacion de rendimiento: las unicas metricas disponibles proceden del propio autor Xylolabs; no hay evaluaciones independientes ni resultados de tareas en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-it-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- mlx-lm: https://github.com/ml-explore/mlx-lm
- Guia de ejecucion en el model zoo de Xylolabs: https://modelzoo.xylolabs.com/m/gemma-4-e2b-it-mlx-8bit/
- Repositorio de Xylolabs con utilidades de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalle de benchmarks del publicador: https://huggingface.co/Xylolabs/gemma-4-E2B-it-MLX-8bit/blob/main/BENCHMARKS.md
