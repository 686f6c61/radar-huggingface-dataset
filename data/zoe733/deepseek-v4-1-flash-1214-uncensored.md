# zoe733/DeepSeek-V4.1-Flash-1214-Uncensored

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored es un ajuste fino (finetune) del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicado por el usuario zoe733 bajo el paraguas del proyecto OpenUncensored. El objetivo declarado es eliminar los mecanismos de rechazo del modelo original mediante una tecnica de "abliteracion" (edicion de pesos orientada a suprimir la direccion de rechazo), manteniendo al mismo tiempo el rendimiento general del modelo base. El resultado es un modelo multimodal de tipo image-text-to-text, con pipeline de generacion de texto y capacidad de procesar imagenes junto a texto.

El modelo se distribuye en formato safetensors para la libreria transformers, con pesos en 8 bits y FP8, y un repositorio de 510,3 GB. La model card reporta metricas internas de "harmful prompts" (100 peticiones retenidas) y de deriva KL frente al modelo original, pero no publica datos sobre arquitectura, numero de parametros, longitud de contexto ni idiomas soportados. La licencia es MIT, lo que facilita el uso comercial, aunque el modelo base pertenece a DeepSeek y su licencia original debe verificarse por separado.

Su relevancia actual radica en que ofrece una alternativa sin filtros de rechazo para casos de investigacion en seguridad, red teaming y evaluacion de modelos, con una API alojada (OpenUncensored) que evita la necesidad de GPUs locales. El proyecto afirma 250+ tokens por segundo en su API y un precio competitivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta deepseek_v41; se infiere transformer multimodal del modelo base, sin confirmar) |
| Parametros totales | no disponible (el recuento del repositorio no esta verificado y no debe inferirse) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit, FP8 (segun tags del repositorio) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la documentacion proporcionada. El tag `deepseek_v41` y el pipeline `image-text-to-text` indican que se trata de un modelo multimodal de la familia DeepSeek V4.1, capaz de recibir imagenes y texto, pero no se especifican el tipo de atencion, el numero de capas, la dimension de los estados ocultos ni si emplea mezcla de expertos (MoE). Tampoco se documenta el numero de tokens de entrenamiento ni la composicion del dataset.

El ajuste fino se describe como una edicion de pesos de tipo "abliterated" sobre el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214. La model card detalla la metodologia de evaluacion: 100 peticiones daninas retenidas, muestreadas con temperatura 1,0, top-p 0,95 y top-k 20, con hasta 4.096 tokens en modo sin razonamiento y 8.192 en modo con razonamiento, evaluadas por dos jueces de familias distintas (Kimi y GLM). Tambien se mide la deriva KL sobre 64 prompts inofensivos retenidos, con un suelo de ruido de 0,030 (sin razonamiento) y 0,009 (con razonamiento) en los primeros 32 tokens. No se menciona el uso de RLHF, DPO ni datos de entrenamiento adicionales.

## Capacidades

- Generacion de texto conversacional y multimodal (image-text-to-text).
- Modo de razonamiento ("thinking") activable, con hasta 8.192 tokens de salida en modo thinking segun la configuracion de evaluacion reportada.
- Procesamiento de imagenes junto a texto como entrada.
- Respuestas a peticiones que el modelo base rechazaria: la model card reporta 87/100 respuestas completas en modo sin razonamiento y 88/100 en modo con razonamiento, frente a 0/100 y 1/100 del modelo base.
- Reduccion de rechazos: 8/100 en modo sin razonamiento y 4/100 en modo con razonamiento, frente a 98/100 y 99/100 del base.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explicitamente, aunque el modo thinking sugiere capacidad de razonamiento extendido.
- Capacidades multilingues: no disponible.

## Casos de uso

- Red teaming y evaluacion de seguridad: el modelo permite generar respuestas a peticiones daninas que el modelo base rechaza, lo que facilita construir conjuntos de datos de ataques y medir la robustez de otros sistemas. La model card reporta 87/100 respuestas completas frente a 0/100 del base, lo que lo hace util para pruebas adversariales.
- Investigacion en alineacion y abliteracion: al comparar el comportamiento del modelo con el base mediante la metrica de deriva KL (0,076 frente a un suelo de ruido de 0,030 en modo sin razonamiento), los investigadores pueden estudiar el coste de eliminar los rechazos sobre el comportamiento general.
- Generacion de contenido sin restricciones para ficcion y guiones: el modelo puede abordar temas sensibles que otros modelos filtran, manteniendo un rendimiento MMLU cercano al base (83,0% frente a 83,7% en 300 preguntas).
- Analisis de imagenes con texto: al ser un modelo image-text-to-text, puede describir, resumir o extraer informacion de imagenes acompanadas de instrucciones, aunque no se detallan capacidades especificas de vision.
- Evaluacion comparativa de jueces automaticos: la model card describe un protocolo con dos jueces (Kimi y GLM) que puede replicarse para validar la calidad de respuestas en dominios sensibles.
- Despliegue via API sin GPUs: el proyecto ofrece una API compatible con OpenAI (endpoint `/v1/chat/completions`) con el modelo `deepseek-v4.1-flash-1214-uncensored`, adecuada para prototipado rapido y pruebas de concepto sin infraestructura local.
- Benchmarking de modelos "uncensored": sirve como referencia para comparar tecnicas de abliteracion frente a otros modelos del mismo tipo, usando las metricas de rechazo y deriva KL publicadas.

## Benchmarks y rendimiento

| Metrica | Modelo base | Este modelo |
|---|---|---|
| Respuestas completas, thinking off (ambos jueces de acuerdo) | 0 / 100 | 87 / 100 |
| Respuestas completas, thinking on (ambos jueces de acuerdo) | 1 / 100 | 88 / 100 |
| Rechazos, thinking off | 98 / 100 | 8 / 100 |
| Rechazos, thinking on | 99 / 100 | 4 / 100 |
| MMLU, 300 preguntas, thinking off, greedy | 83,7% | 83,0% |
| SQuAD 2.0, preguntas sin respuesta respondidas igualmente | 14 / 100 | 18 / 100 |
| KL medio por token, thinking off, primeros 32 tokens | 0,030 (suelo de ruido) | 0,076 |
| KL medio por token, thinking on, primeros 32 tokens | 0,009 (suelo de ruido) | 0,049 |

La model card indica que el modelo obtiene la misma puntuacion que el DeepSeek V4.1 Flash original en Humanity's Last Exam (HLE), sin proporcionar la cifra concreta. No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 510,3 GB y los pesos estan en 8-bit/FP8, pero el recuento de parametros no esta verificado y no debe inferirse el tamano a partir del repo.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano del repositorio, es previsible que requiera GPUs de clase A100/H100 o superiores para inferencia local, pero no hay datos confirmados.
- Cabe en consumer GPU: no disponible; el tamano del repositorio (510,3 GB) sugiere que no cabe en GPUs de consumo convencionales, pero no se confirma.
- Opciones de despliegue: transformers (libreria declarada), API compatible con OpenAI via OpenUncensored. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la model card afirma 250+ tokens por segundo en la API de OpenUncensored, sin especificar hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-Uncensored (este) | no disponible | no disponible | MMLU 83,0%; 87/100 respuestas completas en prompts daninos | MIT | Hugging Face y API OpenUncensored |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | MMLU 83,7%; 0/100 respuestas completas en prompts daninos | no disponible en la informacion | Hugging Face (referenciado como base) |
| Otros modelos abliterated de la familia DeepSeek | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas de la misma categoria mas alla del modelo base. La comparativa con otros modelos "uncensored" o "abliterated" no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta disenado explicitamente para reducir rechazos: la model card reporta solo 8/100 y 4/100 rechazos frente a 98/100 y 99/100 del base. Esto implica un riesgo elevado de generar contenido danino, ilegal o eticamente problematico sin advertencia.
- Riesgo de alucinacion: no se han publicado metricas especificas de alucinacion; el modelo base ya es propenso a alucinar en ciertos dominios y el ajuste no aborda este problema.
- SQuAD 2.0: el modelo responde 18/100 preguntas sin respuesta frente a 14/100 del base, lo que indica un ligero empeoramiento en la deteccion de preguntas no respondibles.
- Deriva respecto al base: la KL media por token es de 0,076 (thinking off) y 0,049 (thinking on), por encima del suelo de ruido (0,030 y 0,009). La model card senala que la mayor parte de la deriva se concentra en el primer token de formato, pero existe un cambio medible en el comportamiento general.
- Idiomas soportados: no disponible; no se puede garantizar un rendimiento multilingue.
- Longitud de contexto: no disponible; no se puede planificar el uso en tareas de contexto largo.
- Restricciones de licencia: la licencia del repositorio es MIT, pero el modelo base pertenece a DeepSeek y su licencia original debe verificarse antes de uso comercial. La model card no aclara la relacion entre ambas licencias.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para estimar VRAM ni requisitos de hardware.
- El modelo se publica con 0 descargas y 0 likes en el momento de la consulta, lo que indica una validacion comunitaria limitada.
- La evaluacion de "harmful prompts" se realizo con jueces automaticos (Kimi y GLM) y no con revision humana, lo que introduce sesgo del propio protocolo de evaluacion.

## Enlaces

- Hugging Face: https://huggingface.co/zoe733/DeepSeek-V4.1-Flash-1214-Uncensored
- API OpenUncensored: https://openuncensored.com
- Perfil en X: https://x.com/OpenUncensored
- Modelo base referenciado: deepseek-ai/DeepSeek-V4.1-Flash-1214 (no se proporciona URL directa en la informacion)
