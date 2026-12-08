# Xylolabs/clairic-flash-MLX-8bit

## Resumen

Clairic Flash MLX 8-bit es una cuantización de 8 bits en formato MLX del modelo Cloudflare/clairic-flash, publicada por Xylolabs para su uso con la librería `mlx-lm` sobre hardware Apple Silicon. El modelo base pertenece a la familia arquitectónica `qwen3_5` según las etiquetas del repositorio, y la conversión conserva únicamente la torre de lenguaje: se han eliminado la torre de visión y la cabeza de scoring presentes en el modelo original. El resultado es un modelo de generación de texto de aproximadamente 8.950 millones de parámetros y 9,5 GB de pesos.

La relevancia de esta ficha reside en que ofrece una vía de despliegue local eficiente de un modelo de casi 9B en equipos Mac con memoria unificada, manteniendo una fidelidad muy alta respecto al original en BF16: la divergencia KL media frente a BF16 es de 0,001655 en WikiText-2 y el acuerdo top-1 es del 98,848%. Con 256K de contexto declarado en la tabla de hardware del autor, está pensado para tareas de resumen de documentos largos, extracción de información y conversación multi-turno en local.

La licencia es Apache 2.0, lo que facilita su uso comercial, aunque conviene verificar las condiciones del modelo base Cloudflare/clairic-flash antes de un despliegue en producción. El repositorio es de reciente creación (noviembre de 2026) y cuenta con 261 descargas, por lo que el ecosistema a su alrededor es todavía incipiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia qwen3_5, según etiquetas); solo torre de lenguaje |
| Parametros totales | 8.953.801.728 (8,95B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 256K (según tabla de hardware del autor) |
| Tipos de cuantizacion | 8-bit (MLX); el repositorio solo distribuye la variante de 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería `mlx-lm` 0.32.2) |

## Arquitectura y entrenamiento

El modelo es una conversión a MLX del modelo Cloudflare/clairic-flash, cuya arquitectura se etiqueta como `qwen3_5`. La conversión realizada por Xylolabs cuantiza los pesos de la torre de lenguaje a 8 bits y descarta explícitamente la torre de visión y la cabeza de scoring, de modo que el artefacto resultante es exclusivamente de generación de texto. No se proporciona en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF, DPO u otras técnicas de alineamiento.

La innovación técnica principal de esta publicación es el proceso de cuantización: el autor reporta métricas de fidelidad frente a BF16 (KL y acuerdo top-1) sobre tres conjuntos (WikiText-2, chat y held-out), lo que permite evaluar la pérdida de calidad introducida por los 8 bits. No se documentan en la información disponible detalles sobre decodificación especulativa, atención lineal ni otras optimizaciones de inferencia.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y tareas de lenguaje general, heredadas del modelo base.
- Procesamiento de contexto largo: la tabla de hardware del autor declara 256K de contexto.
- Ejecución local en Apple Silicon mediante `mlx-lm` (comandos `mlx_lm.generate` y `mlx_lm.chat`).
- Capacidades de visión: no disponibles en esta conversión (torre de visión eliminada).
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Resumen de documentos largos: con 256K de contexto declarado, el modelo puede ingerir contratos, informes o expedientes completos y generar resúmenes estructurados en una sola pasada, evitando el troceado y la pérdida de coherencia entre fragmentos.
- Extracción de información de facturas y formularios: el ejemplo de la model card (resumen de una factura con proveedor, fecha, conceptos y total) refleja un uso directo en pipelines de contabilidad y back-office, ejecutándose en local para mantener los datos dentro de la organización.
- Asistente conversacional de escritorio: mediante `mlx_lm.chat` se puede desplegar un chatbot local en un Mac Studio, adecuado para prototipado rápido y uso personal sin depender de APIs externas.
- Procesamiento por lotes en hardware Apple: la integración con `mlx-lm` permite scriptar la generación sobre lotes de documentos en un parque de equipos Mac, con un consumo de memoria de 9,5 GB de pesos más la caché KV.
- Clasificación y etiquetado de texto: el modelo puede emplearse para categorizar tickets, correos o reseñas en flujos internos, con la ventaja de que los datos no salen del equipo.
- Desarrollo y depuración de aplicaciones MLX: sirve como referencia para validar pipelines de cuantización y comparar la fidelidad de 8 bits frente a BF16 usando las métricas KL y top-1 publicadas.
- Investigación sobre cuantización: útil para estudiar el impacto de la cuantización de 8 bits en modelos de ~9B, dado que el autor publica métricas de divergencia sobre tres conjuntos de evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor únicamente reporta métricas de fidelidad de la cuantización frente a BF16:

| Metrica | WikiText-2 | Chat | Held-out |
|---|---:|---:|---:|
| KL media | 0,001655 | 0,004075 | 0,000569 |
| Acuerdo top-1 | 98,848% | 98,461% | 99,039% |

## Requisitos de hardware

- VRAM/memoria estimada: 9,5 GB para los pesos en 8 bits, más la memoria adicional para la caché KV, que crece con la longitud de contexto (hasta 256K tokens).
- Hardware objetivo: Apple Silicon con memoria unificada. La tabla del autor cubre Mac Studio M5 Max (32 y 40 núcleos de GPU, 36-128 GB) y Mac Studio M5 Ultra (80 núcleos de GPU, 96-512 GB).
- GPU consumer: no aplica de forma nativa; el formato MLX está pensado para Apple Silicon, no para CUDA. Para GPU NVIDIA habría que recurrir a otras cuantizaciones del modelo base.
- Despliegue: `mlx-lm` versión 0.32.2, con `mlx_lm.generate` y `mlx_lm.chat`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en esta conversión.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---|---|---|---|
| Xylolabs/clairic-flash-MLX-8bit | 8,95B | 256K | MLX 8-bit | Apache 2.0 | Solo texto; sin visión ni scoring head |
| Cloudflare/clairic-flash (base) | no disponible | no disponible | safetensors | no disponible en la información | Incluye torre de visión y cabeza de scoring |
| Otras cuantizaciones del mismo base | no disponible | no disponible | no disponible | Apache 2.0 (heredada) | No documentadas en la información disponible |

No se dispone de datos suficientes para comparar con alternativas de otros autores de la misma categoría (tamaño y tarea) en términos de rendimiento.

## Limitaciones y advertencias

- El modelo no incluye visión ni cabeza de scoring: cualquier caso de uso que dependa de entrada multimodal o de puntuación de respuestas no es viable con esta conversión.
- La cuantización a 8 bits introduce una divergencia medible frente a BF16 (KL de hasta 0,004075 en el conjunto de chat), por lo que en tareas muy sensibles conviene validar contra el modelo original.
- No se especifican los idiomas soportados; el soporte multilingüe debe verificarse empíricamente antes de asumirlo.
- No hay información sobre sesgos, alineamiento ni tasas de alucinación del modelo base en la documentación disponible.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es portable a CUDA sin reconversión.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones del modelo base Cloudflare/clairic-flash para confirmar que la cuantización y la redistribución son conformes.
- El contexto de 256K declarado exige memoria adicional para la caché KV; en equipos con 36 GB puede resultar restrictivo para secuencias muy largas.
- Proyecto muy reciente (noviembre de 2026) con 261 descargas y sin likes: el soporte de la comunidad y la validación independiente son limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/clairic-flash-MLX-8bit
- Modelo base: https://huggingface.co/Cloudflare/clairic-flash
- Licencia: https://huggingface.co/Xylolabs/clairic-flash-MLX-8bit/blob/main/LICENSE
- Repositorio de código del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Librería MLX-LM: https://github.com/ml-explore/mlx-lm
- MLX: https://github.com/ml-explore/mlx
