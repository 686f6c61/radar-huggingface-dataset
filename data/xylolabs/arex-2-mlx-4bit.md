# Xylolabs/AREX-2-MLX-4bit

## Resumen

AREX-2-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo BAAI/AREX-2, publicada por Xylolabs para su ejecucion en Apple Silicon. El modelo base emplea la arquitectura qwen3_5 (segun los tags del repositorio) y cuenta con 26.895.993.856 parametros totales segun los pesos en safetensors. La cuantizacion utiliza una mezcla de precisiones de 4, 6 y 8 bits con calibracion Hessian OBS y grupo afin de 64, manteniendo normas, escalas y sesgos en BF16.

El interes de esta publicacion reside en que permite ejecutar un modelo de casi 27.000 millones de parametros en equipos Apple con memoria unificada desde 24 GB, un escenario inviable con los pesos en BF16 (que rondarian los 53 GB). El repositorio ocupa 15,5 GB y esta pensado para la libreria MLX, no para CUDA. Se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial.

La model card reporta metricas de fidelidad frente a la referencia BF16: una divergencia KL media de 0,023979 en WikiText-2 y una concordancia top-1 del 93,31 %, con un deterioro mayor en prosa reservada (KL 0,047571, top-1 92,84 %). Estos datos permiten evaluar la perdida de calidad introducida por la cuantizacion antes de desplegar el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (segun tags del repositorio); detalles internos no disponibles |
| Parametros totales | 26.895.993.856 |
| Parametros activos | no disponible |
| Longitud de contexto | 32K (hasta 8K en equipos de 24 GB segun la model card) |
| Tipos de cuantizacion | 4 bits con mezcla 4/6/8 bits, grupo afin g=64, calibracion Hessian OBS; normas, escalas y sesgos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base BAAI/AREX-2 mas alla de la etiqueta qwen3_5, que sugiere una familia de transformers derivada de Qwen 3.5. No se especifican el numero de capas, la dimension oculta, el tipo de atencion ni si emplea mezcla de expertos. Tampoco se documentan los datos de entrenamiento, el volumen de tokens, la composicion del corpus ni si hubo fases de RLHF o DPO.

La innovacion tecnica documentada corresponde al proceso de cuantizacion: Xylolabs aplica una calibracion Hessian OBS (Optimal Brain Surgeon) que asigna precision variable (4, 6 u 8 bits) por modulo, con grupo afin de 64 y manteniendo en BF16 las normas, escalas y sesgos. La model card acompania esta tecnica con una evaluacion de divergencia KL y concordancia top-1 frente a la referencia BF16, lo que permite cuantificar la degradacion de forma directa.

## Capacidades

- Generacion de texto y conversacion, segun el pipeline text-generation y la etiqueta conversational.
- Razonamiento y respuesta multi-turno presumiblemente heredados del modelo base, aunque no se documentan capacidades especificas en la informacion disponible.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el repositorio no declara idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.
- Ejecucion nativa en Apple Silicon mediante MLX, con soporte de contexto hasta 32K segun memoria unificada.

## Casos de uso

- Asistente conversacional local en Mac: el modelo puede gestionar dialogos multi-turno con hasta 32K tokens de contexto en equipos con 36 GB o mas de memoria unificada, sin depender de servicios en la nube.
- Prototipado y evaluacion en portatiles Apple: investigadores pueden probar un modelo de casi 27.000 millones de parametros en un MacBook Pro de 24 GB con contexto de 8K, lo que permite iterar sobre prompts y flujos sin GPU dedicada.
- Generacion de texto y redaccion asistida en local: adecuado para tareas de resumen, reescritura y generacion de borradores con privacidad de datos, al ejecutarse integramente en el dispositivo.
- Desarrollo de aplicaciones MLX: sirve como referencia para integraciones con mlx_lm y para comparar el comportamiento de la cuantizacion 4 bits frente a la variante 8 bits del mismo autor.
- Evaluacion de calidad de cuantizacion: util para equipos que necesitan medir el impacto de la cuantizacion en sus propios dominios, partiendo de las metricas KL y top-1 publicadas.
- Despliegue en estaciones de trabajo Mac Studio: con 128 o 256 GB de memoria unificada se puede mantener el contexto completo de 32K y servir peticiones concurrentes en entornos de desarrollo o demos internas.
- Investigacion sobre eficiencia en inferencia: permite estudiar el equilibrio entre tamano (15,5 GB), precision (4/6/8 bits mixtos) y fidelidad (top-1 del 93,31 % en WikiText-2) en hardware de consumo.

## Benchmarks y rendimiento

La model card no publica benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.). Si incluye metricas de fidelidad de la cuantizacion frente a la referencia BF16:

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Prosa reservada KL | Prosa reservada top-1 |
|---|---:|---:|---:|---:|---:|
| MLX 8-bit (afin g=64, normas/escalas/sesgos BF16) | 28,58 GB | 0,001616 | 98,42 % | 0,001663 | 98,80 % |
| MLX 4-bit OBS (4/6/8 bits mixtos, afin g=64, normas/escalas/sesgos BF16) | 15,49 GB | 0,023979 | 93,31 % | 0,047571 | 92,84 % |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM equivalente: 15,5 GB de pesos en 4 bits; la model card indica encaje en equipos con 24 GB de memoria unificada (contexto 8K) y 36 GB o mas (contexto 32K).
- GPU recomendadas: exclusivamente Apple Silicon (M-series). No hay soporte CUDA documentado para este repositorio.
- Cabe en GPU de consumo: si, en MacBook Pro y Mac mini con 24 GB o mas; en Mac Studio con 48, 64, 128 o 256 GB se mantiene el contexto de 32K.
- Opciones de despliegue: mlx_lm (comando `mlx_lm.generate --model Xylolabs/AREX-2-MLX-4bit --prompt "Hello"`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Plataforma |
|---|---|---|---|---|---|
| Xylolabs/AREX-2-MLX-4bit | 26,9B | 32K (8K en 24 GB) | 4/6/8 bits mixtos, MLX | Apache 2.0 | Apple Silicon |
| Xylolabs/AREX-2-MLX-8bit | 26,9B (mismo base) | 32K | 8 bits afin g=64, MLX | Apache 2.0 | Apple Silicon |
| BAAI/AREX-2 | 26,9B | no disponible | BF16 (referencia) | Apache 2.0 | GPU / Apple Silicon |

La comparativa con modelos de otras familias (Qwen, Llama, Mistral) no esta disponible en la informacion proporcionada, ya que no se documentan resultados de benchmarks que permitan una comparacion justa.

## Limitaciones y advertencias

- La cuantizacion 4 bits introduce degradacion medible: top-1 del 93,31 % en WikiText-2 y 92,84 % en prosa reservada, con divergencia KL de 0,023979 y 0,047571 respectivamente. Para tareas sensibles a la fidelidad conviene evaluar la variante 8 bits.
- No se documentan sesgos conocidos, comportamiento multilingue ni tasas de alucinacion del modelo base; deben evaluarse empiricamente antes de produccion.
- El repositorio no declara idiomas soportados, por lo que el rendimiento en castellano no esta verificado.
- Solo es compatible con MLX y Apple Silicon; no hay soporte documentado para CUDA, vLLM, llama.cpp ni Ollama.
- El contexto se reduce a 8K en equipos de 24 GB de memoria unificada, lo que limita casos de uso con documentos largos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base BAAI/AREX-2 debe verificarse por separado para confirmar compatibilidad de terminos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 2026-12-03, por lo que carece de validacion comunitaria.
- No se han publicado benchmarks de tareas (razonamiento, codigo, matematicas), lo que impide estimar su calidad frente a alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/AREX-2-MLX-4bit
- Modelo base: https://huggingface.co/BAAI/AREX-2
- Variante 8 bits del mismo autor: https://huggingface.co/Xylolabs/AREX-2-MLX-8bit
- Repositorio de la herramienta de cuantizacion (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
