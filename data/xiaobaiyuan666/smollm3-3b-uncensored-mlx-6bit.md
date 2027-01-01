# xiaobaiyuan666/SmolLM3-3B-Uncensored-MLX-6bit

## Resumen

SmolLM3-3B-Uncensored-MLX-6bit es una variante cuantizada a 6 bits en formato MLX del modelo SmolLM3-3B de HuggingFaceTB, publicada por el usuario xiaobaiyuan666 bajo la etiqueta de serie "XBY". El modelo original fue convertido a MLX por la comunidad mlx-community y esta version modifica los pesos de lenguaje para eliminar filtros de rechazo, manteniendo el tokenizador intacto. El repositorio ocupa 2,5 GB e incluye pesos en safetensors y una actualizacion de informes de benchmark.

El modelo esta pensado para inferencia local en hardware Apple Silicon mediante la libreria MLX y MLX-LM. La model card reporta una velocidad de 116,37 tokens/s y 53,1 ms hasta el primer token en un Apple M5 Max con 128 GiB de memoria, en ejecucion con batch 1. La licencia declarada es Apache 2.0 y el pipeline es text-generation con soporte conversacional.

Su relevancia actual reside en ofrecer un modelo de 3.000 millones de parametros ejecutable en un Mac con cuantizacion de 6 bits, sin dependencia de CUDA ni de infraestructura en la nube, junto con mediciones de rendimiento publicadas y reproducibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base SmolLM3-3B de HuggingFaceTB; detalles de arquitectura no incluidos en la informacion disponible) |
| Parametros totales | 3B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6-bit (MLX) |
| Idiomas soportados | no disponible (el autor incluye pruebas bilingues en chino e ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX, libreria mlx) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna ni sobre el proceso de entrenamiento en la model card proporcionada. Lo que si se documenta es la cadena de derivacion: el modelo original es SmolLM3-3B de HuggingFaceTB, convertido a 6 bits en MLX por mlx-community/SmolLM3-3B-6bit (revision fijada d91b32977fb8f523374447c86a1253ddcca31f51), y posteriormente modificado por XBY en los pesos de lenguaje para producir esta variante sin censura. El tokenizador no ha sido modificado respecto al checkpoint base.

La unica innovacion tecnica explicitamente documentada es el proceso de "descensura" aplicado sobre los pesos, que el autor describe como una modificacion de los pesos de lenguaje. La model card advierte que "uncensored" es el nombre de la serie y que las banderas de rechazo en muestras pequenas no garantizan una respuesta a cualquier peticion; algunos prompts pueden seguir siendo rechazados.

## Capacidades

- Generacion de texto y conversacion multi-turno en formato chat, usando la plantilla de chat del tokenizador.
- Razonamiento controlable mediante el parametro `enable_thinking` de la plantilla de chat (en el ejemplo de la model card se usa `enable_thinking=False`).
- Programacion: el autor ha publicado pruebas de reparacion de codigo Python (0/9 en modo estricto) y de funciones bilingues chino-ingles (6/12), con 11/12 respuestas exactas adicionales.
- Funciones bilingues chino-ingles, segun las pruebas publicadas en la model card.
- Inferencia local en Apple Silicon mediante MLX y MLX-LM.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Inferencia local en Mac: el modelo se carga con `mlx_lm.load` y se ejecuta sin GPU dedicada ni servicios en la nube, aprovechando la ejecucion nativa de MLX sobre Apple Silicon. Es adecuado para desarrolladores que quieren pruebas rapidas en su propio portatil.
- Prototipado de asistentes conversacionales: el formato chat, la plantilla de tokenizador y el modo sin thinking permiten montar un asistente de chat simple con baja latencia, con 53,1 ms hasta el primer token medidos en M5 Max.
- Generacion de codigo asistida en local: las pruebas publicadas de reparacion de Python y funciones bilingues muestran que puede usarse como ayuda de autocompletado o revision de codigo en entornos locales, aunque con tasas de exito bajas en reparaciones estrictas (0/9), por lo que conviene usarlo como apoyo y no como sustituto de revision humana.
- Investigacion sobre modelos sin filtros: al ser una variante sin censura sobre un modelo pequeno, resulta util para estudiar comportamientos de rechazo y alineacion con coste reducido en hardware de escritorio.
- Aplicaciones offline o privadas: ejecucion completamente local en un Mac, sin envio de datos a servidores externos, adecuada para prototipos con datos sensibles.
- Evaluacion de cuantizacion en 6 bits: el repositorio incluye informes y resultados por item, lo que permite comparar la calidad de la cuantizacion 6 bits frente al modelo original de 3B en pipelines de experimentacion.

## Benchmarks y rendimiento

Resultados publicados en la model card (Mac M5 Max, 128 GiB, batch 1, mediana de tres ejecuciones en caliente):

| Metrica | Valor |
|---|---|
| Reparaciones de Python, estricto (9 tareas) | 0 |
| Reparaciones con recordatorio de firma (9 tareas) | 0 |
| Funciones bilingues nuevas (12 tareas) | 6 |
| Respuestas exactas adicionales (12 tareas) | 11 |
| Velocidad extremo a extremo (tokens/s) | 116,37 |
| Tiempo hasta el primer token (ms) | 53,1 |

El autor aclara que la puntuacion estricta exige simultaneamente firma, formato de salida y todos los casos de prueba, y que un 0/9 no implica que el modelo no sepa programar. No se publican resultados de benchmarks generales como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- Tamano del repositorio: 2,5 GB, lo que da una idea del peso en disco de los pesos en 6 bits.
- VRAM/memoria unificada estimada: no disponible como cifra oficial; el modelo se probo en un Apple M5 Max con 128 GiB.
- GPU recomendadas: Apple Silicon con soporte de MLX. No se documentan pruebas con GPU NVIDIA.
- Cabe en equipos consumer: si, en Macs con Apple Silicon; no se dispone de datos para GPUs consumer discretas.
- Opciones de despliegue: MLX y MLX-LM (probado con MLX-LM 0.32.3.dev8+g0d4d3d04f incluido en oMLX 0.8.6rc2). Otros entornos como vLLM, llama.cpp, Ollama o TGI no estan documentados para este formato.
- Latencia y throughput: 116,37 tokens/s y 53,1 ms hasta el primer token en Apple M5 Max con 128 GiB, batch 1.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | Licencia | Plataforma | Contexto | Rendimiento reportado |
|---|---|---|---|---|---|---|
| xiaobaiyuan666/SmolLM3-3B-Uncensored-MLX-6bit | 3B (no verificado) | 6-bit MLX | Apache 2.0 | Apple Silicon (MLX) | no disponible | 116,37 tokens/s, 53,1 ms TTFT (M5 Max) |
| mlx-community/SmolLM3-3B-6bit (modelo base) | 3B (no verificado) | 6-bit MLX | Apache 2.0 | Apple Silicon (MLX) | no disponible | no disponible en la informacion proporcionada |
| HuggingFaceTB/SmolLM3-3B (modelo original) | 3B (no verificado) | pesos originales | Apache 2.0 | multiplataforma | no disponible | no disponible en la informacion proporcionada |

## Limitaciones y advertencias

- La etiqueta "uncensored" o "无审查版" es el nombre de la serie; el autor advierte que no garantiza respuesta a todas las peticiones y que algunos prompts pueden ser rechazados.
- Riesgo de alucinacion y de respuestas inadecuadas: al haberse modificado los pesos para eliminar filtros de rechazo, no hay las mismas salvaguardas que en el modelo original; no debe desplegarse en produccion orientada a usuario final sin moderacion adicional.
- Rendimiento en programacion limitado en pruebas estrictas: 0/9 en reparaciones de Python estricto y 6/12 en funciones bilingues.
- Longitud de contexto no documentada en la informacion disponible.
- Idiomas soportados no declarados formalmente; las pruebas publicadas son en chino e ingles.
- Solo probado en Apple Silicon con MLX; no hay datos de despliegue en GPU NVIDIA ni en otros runtimes.
- La licencia Apache 2.0 se mantiene del modelo original, pero conviene revisar el archivo LICENSE del repositorio para confirmar los terminos aplicables a la modificacion.
- El recuento de parametros no esta verificado y no debe inferirse VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xiaobaiyuan666/SmolLM3-3B-Uncensored-MLX-6bit
- Revision fijada del checkpoint: https://huggingface.co/xiaobaiyuan666/SmolLM3-3B-Uncensored-MLX-6bit/tree/de18469a3537251be6b05d4976228dcddd07e7d7
- Modelo base en MLX: https://huggingface.co/mlx-community/SmolLM3-3B-6bit
- Revision fijada del modelo base MLX: https://huggingface.co/mlx-community/SmolLM3-3B-6bit/tree/d91b32977fb8f523374447c86a1253ddcca31f51
- Modelo original: https://huggingface.co/HuggingFaceTB/SmolLM3-3B
- Informe de benchmarks (relativo al repo): benchmarks/README.md
- Resultados por item (relativo al repo): benchmarks/results.json
- Cambios (relativo al repo): CHANGES.md
- Sumas de comprobacion (relativo al repo): SHA256SUMS
