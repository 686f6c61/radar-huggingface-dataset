# Xylolabs/clairic-flash-MLX-8bit

## Resumen

Clairic Flash MLX 8-bit es una conversión cuantizada a 8 bits en formato MLX del modelo Cloudflare/clairic-flash, publicada por Xylolabs. El resultado es un modelo de generación de texto de 8.953.801.728 parámetros (aproximadamente 8,95 mil millones) que puede ejecutarse de forma nativa en hardware Apple Silicon mediante la librería mlx-lm. La conversión conserva únicamente la torre lingüística: se han eliminado la torre de visión y la cabeza de scoring del modelo original, por lo que la variante es estrictamente texto a texto.

El modelo base pertenece a la familia qwen3_5, según las etiquetas del repositorio, y se distribuye bajo licencia Apache 2.0. Su interés práctico radica en que ofrece una ventana de contexto de 256K tokens en un archivo de solo 9,5 GB, lo que permite desplegar conversaciones de contexto muy largo en equipos de sobremesa con memoria unificada de 36 GB o superior, sin necesidad de GPUs dedicadas.

La cuantización a 8 bits mantiene una fidelidad muy alta respecto al modelo en BF16: la divergencia KL media en WikiText-2 es de 0,001655 con un 98,848 % de coincidencia top-1, y en un conjunto de evaluación retenido la KL baja a 0,000569 con un 99,039 % de top-1. Estas cifras sitúan la pérdida por cuantización en un rango prácticamente despreciable para la mayoría de aplicaciones de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia qwen3_5), conversión MLX; sin torre de visión ni cabeza de scoring |
| Parametros totales | 8.953.801.728 (aproximadamente 8,95 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 256K tokens |
| Tipos de cuantizacion | 8 bits (MLX 8-bit) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería mlx-lm 0.32.2) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de su pertenencia a la familia qwen3_5 y de que se trata de un transformer de aproximadamente 8,95 mil millones de parámetros. El proceso aplicado por Xylolabs es una cuantización de los pesos del modelo de lenguaje a 8 bits en el formato nativo de MLX, descartando explícitamente la torre de visión, la cabeza de scoring y el runtime en Python del modelo original. No se especifica el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La innovación técnica destacable de esta publicación es la propia cuantización: se documenta la degradación introducida frente al modelo en BF16 mediante métricas de divergencia KL y acuerdo top-1 sobre tres conjuntos (WikiText-2, chat y un conjunto retenido), lo que permite evaluar el coste de la compresión antes de desplegar. El resultado es un artefacto de 9,5 GB que preserva casi intacta la distribución de salida del modelo original.

## Capacidades

- Generación de texto y conversación multi-turno, con pipeline de text-generation y etiqueta conversational.
- Manejo de contextos muy largos de hasta 256K tokens, adecuado para documentos extensos y conversaciones prolongadas.
- Capacidades de razonamiento y generación de código heredadas del modelo base, aunque no se documentan de forma explícita en la model card.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling o function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión: eliminadas en esta conversión (la torre de visión no está incluida).
- Capacidad especial de scoring: eliminada en esta conversión (la cabeza de scoring no está incluida).
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Resumen de documentos largos: con 256K tokens de contexto, el modelo puede procesar contratos, informes o expedientes completos en una sola pasada y generar un resumen estructurado, algo inviable en modelos de contexto corto desplegados en local.
- Asistente conversacional local en Mac: gracias a su tamaño de 9,5 GB y a mlx-lm, puede ejecutarse en un Mac Studio con 36 GB de memoria unificada y mantener conversaciones multi-turno sin conexión a servicios externos.
- Procesamiento de facturas y correo: la propia model card propone tareas de resumen de facturas; el modelo puede extraer y sintetizar datos de documentos administrativos en flujos de back office.
- Análisis de código en local: al heredar las capacidades del modelo base y soportar contextos largos, puede revisar repositorios o archivos extensos y responder preguntas sobre ellos sin enviar el código a terceros.
- Prototipado rápido en investigación: su licencia Apache 2.0 y su formato MLX facilitan experimentar con ajuste fino o evaluación en entornos Apple sin coste de licencia.
- Generación de documentación técnica: puede redactar guías o resúmenes a partir de especificaciones largas, aprovechando la ventana de contexto para mantener coherencia entre secciones.
- Chat de atención al cliente en local: para organizaciones que requieren que los datos no salgan de su infraestructura, el modelo permite desplegar un asistente conversacional en hardware de sobremesa con memoria unificada.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). Sí documenta métricas de fidelidad de la cuantización frente al modelo en BF16:

| Metrica | WikiText-2 | Chat | Conjunto retenido |
|---|---:|---:|---:|
| KL media | 0,001655 | 0,004075 | 0,000569 |
| Acuerdo top-1 | 98,848 % | 98,461 % | 99,039 % |
| Tamano | 9,51 GB | 9,51 GB | 9,51 GB |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM o memoria unificada estimada: 9,5 GB para los pesos en 8 bits; se recomienda margen adicional para la caché KV, especialmente con contextos de 256K tokens.
- Hardware objetivo: Apple Silicon con memoria unificada. La model card enumera Mac Studio M5 Max (32 y 40 núcleos de GPU) con 36, 48, 64 y 128 GB, y Mac Studio M5 Ultra con 96, 256 y 512 GB.
- GPU dedicadas (A100, H100, RTX 4090): no disponibles, ya que el formato MLX está orientado a Apple Silicon.
- Cabe en equipos de consumo Apple con 36 GB o más de memoria unificada; no se documenta compatibilidad con GPUs de consumo convencionales.
- Opciones de despliegue: mlx-lm 0.32.2 mediante `mlx_lm.generate` y `mlx_lm.chat`. No se documentan vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Clairic Flash MLX 8-bit (este modelo) | 8,95 mil millones | 256K | MLX 8-bit | Apache 2.0 | Hugging Face, 219 descargas |
| Cloudflare/clairic-flash (base) | no disponible | no disponible | safetensors | Apache 2.0 | Hugging Face |
| Alternativas de 8-9B en MLX | no disponible | no disponible | MLX | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada, más allá del modelo base del que deriva esta conversión.

## Limitaciones y advertencias

- Modelo solo de texto: la torre de visión y la cabeza de scoring han sido eliminadas, por lo que no puede realizar tareas multimodales ni de scoring.
- Exclusivo para MLX: no es directamente utilizable en ecosistemas CUDA, vLLM o llama.cpp sin reconversión.
- Riesgo de alucinación: no se documenta ningún mecanismo específico de mitigación; como todo modelo generativo, puede producir información incorrecta con aparente seguridad.
- Idiomas soportados no documentados: se desconoce el grado de competencia en castellano u otras lenguas distintas del inglés.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad.
- Contexto de 256K: aunque soportado, el uso intensivo de contexto largo incrementa el consumo de memoria por la caché KV y puede degradar la latencia.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar el archivo LICENSE del repositorio y las condiciones del modelo base.
- Fecha de publicación futura (2026-11-22): conviene verificar la vigencia y el soporte del artefacto antes de integrarlo en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/clairic-flash-MLX-8bit
- Modelo base: https://huggingface.co/Cloudflare/clairic-flash
- Licencia: https://huggingface.co/Xylolabs/clairic-flash-MLX-8bit/blob/main/LICENSE
- Librería mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio de herramientas de cuantización de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
