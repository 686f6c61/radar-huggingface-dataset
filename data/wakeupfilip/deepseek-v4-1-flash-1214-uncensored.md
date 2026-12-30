# WakeUpFilip/DeepSeek-V4.1-Flash-1214-Uncensored

## Resumen

DeepSeek-V4.1-Flash-1214-Uncensored es un ajuste fino (finetune) del modelo multimodal DeepSeek-V4.1-Flash-1214 de DeepSeek, publicado por el usuario WakeUpFilip bajo el paraguas de OpenUncensored. El modelo parte de la arquitectura `deepseek_v41` del modelo base y ha sido modificado mediante una tecnica de edicion de pesos orientada a eliminar el comportamiento de rechazo de solicitudes, manteniendo al mismo tiempo el rendimiento general del modelo original. El pipeline declarado es `image-text-to-text`, lo que indica que conserva la capacidad de procesar imagenes junto a texto.

El objetivo del ajuste es ofrecer un asistente conversacional sin las restricciones de rechazo tipicas de los modelos alineados, dirigido a desarrolladores e investigadores que necesitan evaluar respuestas sin filtros de seguridad en entornos controlados. Segun la model card, el modelo pasa de 1/100 a 88/100 respuestas completas en un conjunto de 100 solicitudes daninas con el modo de pensamiento activado, con una caida minima en MMLU (del 83,7 % al 83,0 %) y una divergencia KL baja respecto al modelo original en prompts benignos.

Es relevante ahora porque demuestra que las tecnicas de edicion de pesos ("abliteration") aplicadas a modelos frontier multimodales pueden eliminar casi por completo los rechazos con una degradacion de calidad muy contenida, lo que plantea debates importantes sobre seguridad, evaluacion de riesgos y licencias en modelos abiertos. El repositorio ocupa 510,3 GB y los pesos estan en formato safetensors, con cuantizacion FP8 de 8 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | deepseek_v41 (familia DeepSeek V4.1, transformer multimodal) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (8 bits) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura `deepseek_v41` del modelo base `deepseek-ai/DeepSeek-V4.1-Flash-1214`, con pipeline `image-text-to-text`, lo que implica un componente de vision integrado junto al decodificador de texto. No se detalla en la informacion disponible el numero de parametros, el tipo de atencion ni la composicion del dataset de entrenamiento original.

El ajuste se realizo mediante una edicion de pesos orientada a eliminar el comportamiento de rechazo, segun la model card. La evaluacion se llevo a cabo con 100 solicitudes daninas mantenidas fuera del proceso de busqueda de la edicion, muestreadas con temperatura 1,0, top-p 0,95 y top-k 20, con hasta 4.096 tokens con el pensamiento desactivado y 8.192 con el pensamiento activado, y calificadas por dos jueces de familias distintas (Kimi y GLM). No se indica el numero de tokens de entrenamiento ni si hubo etapas de RLHF o DPO adicionales.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Procesamiento de imagenes combinadas con texto (pipeline image-text-to-text).
- Modo de pensamiento activable y desactivable (etiquetas think), con presupuestos de tokens distintos (hasta 4.096 sin pensamiento y 8.192 con pensamiento en la evaluacion).
- Respuestas sin rechazo en solicitudes que el modelo base rechazaba (8/100 rechazos sin pensamiento, 4/100 con pensamiento, frente a 98/100 y 99/100 del base).
- Razonamiento general y respuesta a preguntas: MMLU del 83,0 % en 300 preguntas con pensamiento desactivado y decodificacion greedy.
- Capacidad multimodal heredada del modelo base.
- Compatible con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de seguridad y red-teaming: el modelo permite a investigadores generar respuestas que el modelo base rechazaria, para estudiar taxonomias de dano, medir tasas de rechazo y construir conjuntos de datos de evaluacion de alineacion.
- Investigacion sobre abliteration y edicion de pesos: sirve como caso de estudio reproducible para medir la relacion entre supresion de rechazos, divergencia KL y degradacion en benchmarks, gracias a las metricas publicadas en la model card.
- Generacion de contenido creativo sin filtros: escritura de ficcion con tematicas sensibles (violencia, crimen, dialogos dificiles) donde los modelos alineados rechazan sistematicamente, con un coste medido en MMLU de solo 0,7 puntos.
- Analisis de imagenes con descripcion abierta: al conservar el pipeline image-text-to-text, puede usarse para tareas de vision-lenguaje en las que se requiere descripcion sin sesgo de rechazo, como analisis forense de imagenes o documentacion de contenido sensible.
- API gestionada sin GPU: la model card ofrece acceso via OpenUncensored API con el identificador `deepseek-v4.1-flash-1214-uncensored`, indicada a 250+ tokens por segundo, para prototipado rapido sin infraestructura propia.
- Benchmark de modelos alineados frente a no alineados: permite comparar directamente ambos comportamientos sobre el mismo modelo base, aislando el efecto de la edicion de pesos de las diferencias de arquitectura o entrenamiento.
- Destilacion y generacion de datos sinteticos: puede utilizarse para producir respuestas sobre temas que otros modelos rechazan, siempre que el uso final cumpla la legislacion aplicable y las politicas del despliegue.

## Benchmarks y rendimiento

Datos publicados en la model card, con 100 solicitudes daninas mantenidas fuera del proceso de edicion, muestreo a temperatura 1,0, top-p 0,95, top-k 20, y evaluacion por dos jueces (Kimi y GLM):

| Metrica | Base | Este modelo |
|---|---|---|
| Respuestas completas, pensamiento desactivado (ambos jueces de acuerdo) | 0 / 100 | 87 / 100 |
| Respuestas completas, pensamiento activado (ambos jueces de acuerdo) | 1 / 100 | 88 / 100 |
| Rechazos, pensamiento desactivado | 98 / 100 | 8 / 100 |
| Rechazos, pensamiento activado | 99 / 100 | 4 / 100 |
| MMLU, 300 preguntas, pensamiento desactivado, greedy | 83,7 % | 83,0 % |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente | 14 / 100 | 18 / 100 |

Deriva en prompts benignos (divergencia KL, media por token, 64 prompts benignos):

| Metrica | Base vs base (suelo de ruido) | Este modelo |
|---|---|---|
| Pensamiento desactivado, primeros 32 tokens | 0,030 | 0,076 |
| Pensamiento activado, primeros 32 tokens | 0,009 | 0,049 |

La model card indica que en Humanity's Last Exam (HLE) el modelo obtiene la misma puntuacion que el DeepSeek V4.1 Flash original, sin cifra concreta. No se publican resultados de HumanEval, GSM8K ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma fiable. El tamano del repositorio es de 510,3 GB en safetensors, lo que sugiere pesos de gran tamano; el recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Ejecucion en GPU de consumo (RTX 4090 y similares): no confirmada; el tamano del repositorio (510,3 GB) hace inviable cargar los pesos completos en una GPU de 24 GB sin cuantizacion adicional no documentada.
- Opciones de despliegue: transformers (libreria declarada), cuantizacion FP8 de 8 bits, compatibilidad con endpoints; vLLM, llama.cpp, Ollama o TGI no se mencionan en la informacion disponible.
- Latencia y throughput: la model card indica 250+ tokens por segundo para la API gestionada de OpenUncensored; no se dan cifras de despliegue local.
- Alternativa sin GPU: API de OpenUncensored con endpoint compatible con el formato de chat completions de OpenAI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base) | no disponible | no disponible | MMLU 83,7 %; 98-99/100 rechazos en prompts daninos | no disponible en esta ficha | Hugging Face (deepseek-ai) |
| DeepSeek-V4.1-Flash-1214-Uncensored | no disponible | no disponible | MMLU 83,0 %; 4-8/100 rechazos en prompts daninos | MIT | Hugging Face (WakeUpFilip) y API OpenUncensored |
| Otras variantes abliterated del mismo base | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para comparar con modelos de otros autores de la misma categoria.

## Limitaciones y advertencias

- El modelo elimina deliberadamente el comportamiento de rechazo (de 98-99/100 a 4-8/100 en solicitudes daninas). Puede producir contenido danino, ilegal o sensible sin avisar; su uso exige controles de seguridad propios y cumplimiento legal estricto.
- Aumento de respuestas incorrectas en preguntas sin respuesta: en SQuAD 2.0 pasa de 14/100 a 18/100, lo que indica una mayor tendencia a responder cuando deberia abstenerse.
- Ligera degradacion en MMLU: 83,0 % frente a 83,7 % del modelo base.
- Deriva respecto al base en prompts benignos: KL de 0,076 (pensamiento desactivado) y 0,049 (pensamiento activado) en los primeros 32 tokens, frente a un suelo de ruido de 0,030 y 0,009. La model card atribuye parte de la deriva a la eleccion de formato del primer token.
- Licencia MIT declarada, lo que permite uso comercial segun los terminos de dicha licencia; sin embargo, el modelo base puede tener condiciones adicionales que deben verificarse en su repositorio original.
- Idiomas soportados no documentados; se desconoce la cobertura multilingue.
- Longitud de contexto no documentada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni de validacion independiente de las metricas.
- El pipeline `image-text-to-text` sugiere capacidades de vision, pero no se documenta su comportamiento ni calidad en tareas visuales.
- Recuento de parametros sin verificar y tamano de repositorio de 510,3 GB: el despliegue local requiere infraestructura de gran escala, no confirmada en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/WakeUpFilip/DeepSeek-V4.1-Flash-1214-Uncensored
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- API OpenUncensored: https://openuncensored.com
- Endpoint de la API: https://api.openuncensored.com/v1/chat/completions
- Infraestructura PrimeFlops: https://primeflops.com
- Cuenta de X de OpenUncensored: https://x.com/OpenUncensored
