# QYQAI/WhiteHorse-0.8B

## Resumen

WhiteHorse-0.8B (v2) es un ajuste fino completo de Qwen/Qwen3.5-0.8B, desarrollado por QYQAI, orientado a la investigacion en reconocimiento de intencion en chino, extraccion estructurada de informacion y decisiones de uso de herramientas. El modelo aborda un problema concreto: distinguir entre los casos en que los parametros estan completos y procede invocar una herramienta, cuando falta un parametro obligatorio y debe pedirse al usuario, y cuando el usuario solo consulta o ha retirado su peticion y no debe ejecutarse ninguna accion.

Se distribuye como checkpoint completo en BF16 (no requiere adaptador separado), con un backbone de lenguaje de aproximadamente 873 millones de parametros totales y 752.393.024 parametros entrenables durante el SFT, manteniendo congelados los modulos de vision y de prediccion de multiples tokens. El modelo es de proposito investigador y sus propios autores lo etiquetan como "research preview", con resultados medidos solo sobre casos internos propios y no sobre benchmarks publicos amplios.

Su relevancia actual reside en que, con un tamano de menos de 1.000 millones de parametros, muestra mejoras muy marcadas frente al modelo base en tareas de intencion, extraccion y llamada exacta de herramientas sobre su conjunto de evaluacion interno, lo que lo hace util como pieza pequena para prototipado de agentes de booking o de extraccion JSON, siempre que se aplique validacion externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basado en Qwen3.5, con modulos de vision y de prediccion de multiples tokens congelados durante el SFT |
| Parametros totales | 873.438.784 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 publicado; no se documentan cuantizaciones oficiales (GGUF/4-bit no disponible) |
| Idiomas soportados | Chino (zh), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 1,8 GB; SHA-256 de model.safetensors: db6062993ffa3b2471fd8e894be0e690c18aa3c2839081f4156c24c6f3f3476b) |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura multimodal de Qwen3.5-0.8B y aplica un SFT sobre el backbone de lenguaje con 752.393.024 parametros entrenables, dejando congelados los modulos de vision y de prediccion de multiples tokens. La revision del modelo base empleada es 2fc06364715b967f1860aea9cf38778875588b17. No se documenta uso de RLHF, DPO ni otras fases de alineacion preferencial; el entrenamiento descrito es de tipo supervisado (supervised fine-tuning) con una segunda etapa de aprendizaje continuo (continual learning).

El entrenamiento se estructuro en dos etapas. La primera empleo 48.800 ejemplos construidos localmente mas 1.200 ejemplos filtrados del dataset OpenCSG Fineweb-Edu-Chinese-V2.2, durante 16.620 pasos. La segunda etapa incorporo 5.000 ejemplos nuevos y 2.500 ejemplos de replay, durante 3.255 pasos. El entrenamiento se realizo en MLX. La model card indica que los pesos originales de Qwen fueron modificados por este proyecto.

## Capacidades

- Generacion de texto conversacional y seguimiento de instrucciones en chino e ingles.
- Decisiones de uso de herramientas: distinguir entre invocar con parametros completos, pedir informacion faltante y no actuar.
- Llamada a funciones (tool calling) orientada a seleccion de herramienta y parametrizacion.
- Extraccion estructurada de informacion, incluida salida en JSON y extraccion de entidades como ciudad y fecha.
- Razonamiento temporal sobre resultados de herramientas (por ejemplo, inferir una fecha relativa a partir de la salida de una herramienta).
- Ajuste de comportamiento para evitar marcadores de llamada cuando la operacion esta prohibida o el usuario ha cancelado la peticion.
- Capacidad multimodal heredada del base (tag image-text-to-text), aunque solo se evaluo comportamiento de texto.
- Compatible con la libreria transformers y con endpoints; uso local documentado mediante MLX-LM 0.32.2 en Apple Silicon con trust_remote_code=False.
- Ejecucion con modo de razonamiento desactivado (enable_thinking=False) tal y como se documenta en el ejemplo de la model card.

## Casos de uso

- Asistente de reservas conversacional: como muestra el ejemplo de la model card (reservar un tren a Hangzhou manana), el modelo detecta que falta la ciudad de origen y formula una pregunta de aclaracion en lugar de invocar la herramienta, algo util para asistentes de viajes en produccion que necesitan degradacion segura ante parametros incompletos.
- Extraccion de entidades a JSON: para frases como "manana voy a Hangzhou", el modelo extrae ciudad y fecha en formato estructurado; encaja en pipelines de ingesta de pedidos o formularios donde se debe convertir texto libre a campos tipados.
- Enrutamiento de intenciones en agentes: el modelo sirve para clasificar si una solicitud debe convertirse en llamada a herramienta, en pregunta de aclaracion o en respuesta informativa, reduciendo invocaciones erroneas en agentes de bajo coste.
- Pre-procesador de agentes principales: puede colocarse delante de un modelo mayor para filtrar peticiones fuera de alcance o incompletas gracias a su comportamiento conservador ante operaciones prohibidas o peticiones canceladas.
- Busqueda y seleccion de herramienta en catalogos: con las instrucciones adecuadas, el modelo produce llamadas exactas a la herramienta correcta con parametros normalizados, segun los casos internos de la model card (158/160 exact tool call frente a 110/160 del base).
- Prototipado de razonamiento temporal: para herramientas que devuelven marcas temporales, el modelo puede traducir "manana" o fechas relativas a fechas concretas, con una mejora medida de 10/20 en el base a 13/20 en v2 sobre casos internos.
- Evaluacion y regresion en investigacion: con 1.000 casos de regresion y 600 casos adicionales propios, el modelo puede usarse como referencia para estudiar olvido catastrophic en aprendizaje continuo en modelos pequenos.

## Benchmarks y rendimiento

Los resultados publicados corresponden a casos internos del autor (1.000 de regresion y 600 adicionales, con razonamiento desactivado y decodificacion greedy), no a benchmarks publicos estandar.

| Tarea (casos internos) | Qwen3.5-0.8B | WhiteHorse v1 | WhiteHorse v2 |
|---|---:|---:|---:|
| Intencion | 125/160 | 160/160 | 160/160 |
| Extraccion | 44/120 | 104/120 | 105/120 |
| Coincidencia exacta de llamada | 110/160 | 158/160 | 158/160 |
| Heuristica de aclaracion de parametros faltantes | 0/100 | 100/100 | 100/100 |
| Marcadores de llamada no deseados (menor es mejor) | 76/100 | 0/100 | 4/100 |
| Razonamiento temporal en resultados de herramientas | 10/20 | 2/20 | 13/20 |

Ademas, en 100 preguntas antiguas en dos formatos, la coincidencia estricta paso de 134/200 a 138/200, con 16 casos que pasaron de correctos a incorrectos. Tras normalizar numeros, 87/100 de las preguntas de Python coincidieron con la plantilla de entrenamiento. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: alrededor de 1,8 GB solo para pesos, mas la memoria de activaciones y contexto (el tamano del repo es de aproximadamente 1,8 GB). En FP16/BF16 el modelo cabe en GPUs de consumo de 6-8 GB de VRAM con contextos moderados.
- GPUs recomendadas: para investigacion de bajo coste, cualquier GPU consumer con 6 GB o mas (por ejemplo, RTX 3060, RTX 4060, RTX 4090) es suficiente en BF16 o cuantizacion; en entornos de servidor no requiere A100 ni H100.
- Cabe en GPU de consumo: si, dado que los pesos completos ocupan menos de 2 GB en BF16; el margen para KV cache y activaciones crece al usar contextos cortos.
- Despliegue: el autor documenta inferencia local con MLX-LM 0.32.2 en Apple Silicon, con trust_remote_code=False. Al usar formato transformers/safetensors, tambien es desplegable con transformers y backends compatibles con safetensors; cuantizaciones GGUF/Ollama no estan documentadas oficialmente, por lo que se requeriria conversion manual.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento relevante | Disponibilidad |
|---|---:|---|---|---|---|
| WhiteHorse-0.8B v2 | 873.438.784 | No disponible | Apache 2.0 | Casos internos: intencion 160/160, extraccion 105/120, exact call 158/160 | Hugging Face (QYQAI/WhiteHorse-0.8B) |
| Qwen3.5-0.8B (base) | ~0,8B | No disponible | No disponible en esta ficha | Casos internos: intencion 125/160, extraccion 44/120, exact call 110/160 | Hugging Face (Qwen/Qwen3.5-0.8B) |
| WhiteHorse-0.8B v1 | ~0,8B | No disponible | Apache 2.0 (segun la serie) | Casos internos: intencion 160/160, extraccion 104/120, exact call 158/160, tiempo 2/20 | Version anterior de la misma serie |

No se dispone en la informacion proporcionada de comparativas con otros modelos de menos de 1.000 millones de parametros especializados en tool calling o extraccion estructurada.

## Limitaciones y advertencias

- Resultados medidos solo en casos internos propios (1.000 de regresion y 600 adicionales) con evaluacion en parte basada en formato o palabras clave; no constituyen una prueba de generalizacion ni de fiabilidad en entorno real.
- El modelo es de investigacion ("research preview"); no se han publicado benchmarks publicos como MMLU o HumanEval.
- Riesgo de llamadas erroneas, argumentos inventados o respuestas incorrectas; los autores advierten de que nunca se debe ejecutar directamente codigo generado y que un uso real requiere validacion independiente de parametros, autorizacion y confirmacion del usuario.
- Solo se evaluo el comportamiento de chat; las capacidades visuales derivadas del base no han sido validadas.
- No se ha demostrado ausencia de olvido: en las preguntas antiguas en dos formatos, 16 de 200 empeoraron al actualizar a v2.
- Idiomas: aunque la ficha declara zh y en, el modelo es "Chinese-first"; no hay evidencia publicada de calidad en espanol ni en otros idiomas.
- Longitud de contexto no documentada: debe verificarse en la configuracion del modelo antes de disenar aplicaciones con conversaciones largas.
- Compromiso observado en v2: los marcadores de llamada no deseados pasaron de 0/100 a 4/100 respecto a v1, una pequena regresion en seguro ante operaciones prohibidas.
- Licencia Apache 2.0 permite uso comercial, pero la condicion de research preview y la falta de verificacion externa recomiendan cautela en produccion.

## Enlaces

- [QYQAI/WhiteHorse-0.8B en Hugging Face](https://huggingface.co/QYQAI/WhiteHorse-0.8B)
- [Modelo base Qwen/Qwen3.5-0.8B](https://huggingface.co/Qwen/Qwen3.5-0.8B)
- [Dataset OpenCSG Fineweb-Edu-Chinese-V2.2](https://huggingface.co/datasets/opencsg/Fineweb-Edu-Chinese-V2.2)
- [Licencia Apache 2.0 (archivo LICENSE del repo)](https://huggingface.co/QYQAI/WhiteHorse-0.8B/blob/main/LICENSE)
