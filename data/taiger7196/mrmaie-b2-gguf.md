# taiger7196/MrMaie-B2-GGUF

## Resumen

MrMaie B2 es un modelo de generación de texto de 4.447 millones de parámetros (aproximadamente 4,4B) publicado por el usuario taiger7196 en Hugging Face. Se distribuye en formato GGUF y está construido sobre el modelo base XHToken/Spark-X2.6-4B, del que hereda la arquitectura y los pesos mediante cuantización. La model card lo presenta como una propuesta centrada en la eficiencia: el autor afirma que está diseñado para superar los 120 tokens por segundo en GPU de consumo, incluidas generaciones anteriores, manteniendo una ventana de contexto nativa de 256k tokens.

El modelo se posiciona como una base para versiones posteriores (B2.1 y B2.2) más que como un producto final. Entre sus señas de identidad declaradas figuran el ahorro de tokens y unos guardrails de seguridad orientados a evitar acciones destructivas en entornos de ejecución de código (coding harnesses). La licencia es Apache 2.0 y el pipeline declarado es text-generation.

La información técnica disponible es limitada: la model card es breve y no documenta la composición del dataset de entrenamiento, los resultados de benchmarks ni los detalles de la arquitectura más allá de lo que se deduce del modelo base. Los datos que se ofrecen a continuación proceden de los metadatos de Hugging Face y de la propia model card; cuando un dato no aparece, se indica como no disponible.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada del modelo base XHToken/Spark-X2.6-4B; detalles no disponibles) |
| Parametros totales | 4.447.623.680 (4,4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 256k tokens (contexto nativo, según la model card) |
| Tipos de cuantizacion | GGUF (el repositorio distribuye pesos cuantizados; no se detallan los niveles concretos) |
| Idiomas soportados | inglés, italiano, chino mandarín (según la model card); los metadatos de Hugging Face solo listan inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna. El modelo se presenta como una cuantización GGUF del modelo base XHToken/Spark-X2.6-4B, por lo que su diseño subyacente corresponde al de dicho modelo base, cuyas especificaciones no se detallan en la información proporcionada. El recuento de parámetros (4.447.623.680) es coherente con un modelo denso de aproximadamente 4,4B, sin indicios de arquitectura de mezcla de expertos.

Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. La model card menciona de forma genérica "ahorro de tokens" y "guardrails de seguridad" para evitar acciones destructivas en coding harnesses, pero no especifica cómo se implementan ni qué técnica de alineación se empleó. No se describen innovaciones técnicas concretas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés, italiano y chino mandarín.
- Ventana de contexto nativa de 256k tokens, apta para documentos y conversaciones largas.
- Orientación declarada al ahorro de tokens, lo que puede reducir el coste por consulta en despliegues de producción.
- Guardrails de seguridad enfocados a prevenir acciones destructivas en entornos de ejecución de código (coding harnesses), según la model card.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.
- Modo de razonamiento explícito (thinking mode): no disponible.

## Casos de uso

- Asistentes conversacionales multilingües: el modelo cubre inglés, italiano y chino, lo que permite desplegar un único asistente para atención al usuario en esos tres mercados sin cambiar de modelo.
- Procesamiento de documentos largos: con 256k tokens de contexto nativo puede resumir contratos, informes o expedientes completos en una sola pasada, sin necesidad de trocear el texto.
- Generación de código asistida con salvaguardas: los guardrails declarados para coding harnesses lo hacen adecuado para entornos donde el modelo propone comandos o parches y se quiere limitar el riesgo de acciones destructivas.
- Despliegue en hardware de consumo: al distribuirse en GGUF y estar pensado para GPU de generaciones anteriores, encaja en estaciones de trabajo con una sola GPU de gama media para prototipado e inferencia local.
- Chat de bajo coste por token: el ahorro de tokens declarado reduce el coste operativo en aplicaciones de alto volumen, como clasificación o respuestas cortas a gran escala.
- Base para fine-tuning y experimentación: al ser una release fundacional (B2) sobre la que se construirán B2.1 y B2.2, sirve como punto de partida para ajustes específicos de dominio con licencia Apache 2.0.
- Traducción y localización entre inglés, italiano y chino en flujos editoriales o de soporte.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente declara una expectativa de rendimiento superior a 120 tokens por segundo en GPU de consumo, sin cifras verificables ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Para un modelo denso de 4,4B, las estimaciones orientativas según cuantización serían aproximadamente 2,5-3 GB en Q4, 4-5 GB en Q8 y en torno a 9 GB en FP16; estas cifras son estimaciones generales y no proceden de la información del autor.
- GPU recomendadas: no especificadas. El autor afirma que el modelo está pensado para GPU de consumo, incluidas generaciones anteriores.
- GPU de consumo: por tamaño, debería caber en tarjetas con 8 GB o más de VRAM en cuantizaciones de 4-8 bits; no confirmado por el autor.
- Opciones de despliegue: al ser GGUF, es compatible con llama.cpp y con entornos derivados como Ollama; los tags incluyen endpoints_compatible y la librería transformers.
- Latencia y throughput: el autor declara una expectativa de más de 120 tokens por segundo en GPU de consumo; no se aportan mediciones reproducibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo que permitan una comparación rigurosa. A modo de referencia estructural, se comparan parámetros, contexto y licencia con alternativas de tamaño similar; los datos de rendimiento de MrMaie B2 no están publicados.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| MrMaie B2 | 4,4B | 256k | Apache 2.0 | GGUF |
| Qwen2.5-3B / 7B | 3B / 7B | 32k-128k según variante | Apache 2.0 | safetensors, GGUF |
| Llama 3.2 3B | 3B | 128k | Llama 3.2 Community License | safetensors, GGUF |
| Phi-3.5-mini | 3,8B | 128k | MIT | safetensors, GGUF |

Los datos de rendimiento comparado no están disponibles.

## Limitaciones y advertencias

- Información técnica muy escasa: la model card no documenta dataset, método de alineación ni evaluación, lo que dificulta validar sus afirmaciones de rendimiento y seguridad.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni de tasa de alucinación.
- Idiomas: los metadatos de Hugging Face solo listan inglés, mientras que la model card añade italiano y chino; la cobertura real de estos idiomas no está verificada.
- Guardrails: los mecanismos de seguridad declarados para coding harnesses no se describen ni se cuantifican; no deben tomarse como garantía en producción.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base XHToken/Spark-X2.6-4B, de las que el autor no da detalle.
- Madurez: el propio autor indica que B2 es una base para versiones futuras, por lo que puede no ser la opción más estable para producción.
- Sesgos: no se ha publicado ningún análisis de sesgos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/taiger7196/MrMaie-B2-GGUF
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Repositorio del modelo base del autor (referenciado en la model card): https://huggingface.co/taiger7196/mrmaie-b2-base
- Paper, blog o demo oficiales: no disponibles en la información proporcionada.
