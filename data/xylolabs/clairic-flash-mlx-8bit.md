# Xylolabs/clairic-flash-MLX-8bit

## Resumen

Clairic Flash MLX 8-bit es una cuantización en 8 bits para el framework MLX del modelo Cloudflare/clairic-flash, publicada por Xylolabs. Se trata de una conversión orientada a ejecución local en hardware Apple Silicon (unified memory), distribuida en formato MLX safetensors y pensada para usarse con la librería `mlx-lm`. La model card indica explícitamente que la conversión incluye únicamente los pesos del modelo de lenguaje en modo texto, sin la torre de visión ni la cabeza de scoring del modelo original.

El modelo base pertenece a la familia Qwen 3.5 (según los tags del repositorio) y está etiquetado en Hugging Face con el pipeline `image-text-to-text`, aunque esta variante concreta solo conserva la parte textual. El repositorio ocupa 9,5 GB y declara una ventana de contexto de 256K tokens en las recomendaciones de ejecución por hardware. La licencia es Apache 2.0, lo que permite uso comercial y redistribución con atribución.

Su relevancia actual radica en que ofrece una alternativa cuantizada de alta fidelidad (KL muy bajo frente a BF16) para ejecutar un modelo de contexto largo en equipos Mac con memoria unificada, sin necesidad de GPUs dedicadas. La model card reporta métricas de degradación frente a BF16 en tres conjuntos de evaluación, lo que facilita decidir si la pérdida de precisión es aceptable para un caso de uso concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen 3.5, segun tags); variante solo texto, sin torre de vision ni scoring head |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 256K tokens (segun tabla de recomendaciones por hardware de la model card) |
| Tipos de cuantizacion | 8-bit (MLX); el repo solo publica la variante de 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (libreria `mlx-lm`), 9,5 GB |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base ni los datos de entrenamiento. Lo que sí se indica es que el modelo base es Cloudflare/clairic-flash, etiquetado con la familia Qwen 3.5, y que esta conversión aplica cuantización de 8 bits para MLX. La conversión elimina la torre de visión y la cabeza de scoring del modelo original, de modo que el artefacto resultante es un modelo de lenguaje de solo texto.

No hay información disponible sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones técnicas específicas como decodificación especulativa o atención lineal. Tampoco se detalla el método exacto de cuantización (por ejemplo, si es GPTQ, AWQ o una cuantización directa de pesos en MLX), más allá de la referencia al repositorio `tensix-bfp-gptq` en los enlaces de la model card.

## Capacidades

- Generación de texto en modo conversacional (`mlx_lm.chat`) y generación directa (`mlx_lm.generate`).
- Razonamiento y resumen de documentos, con el ejemplo de la model card sobre resumir una factura.
- Ventana de contexto de 256K tokens, adecuada para documentos largos y conversaciones multi-turno extensas.
- Capacidad multilingüe: no disponible en la información proporcionada.
- Soporte de tool calling / function calling: no disponible.
- Capacidad de visión: no incluida en esta conversión (la torre de visión fue eliminada).
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.
- Capacidad de agentes y razonamiento multi-paso: no disponible.

## Casos de uso

- Resumen de documentos financieros y facturas: la model card incluye un ejemplo explícito de resumen de una factura con importes y fechas. La ventana de 256K permite procesar extractos y contratos completos en una sola pasada.
- Asistentes conversacionales locales en Mac: mediante `mlx_lm.chat` se puede desplegar un chatbot multi-turno en un Mac Studio con memoria unificada, sin depender de servicios en la nube.
- Procesamiento de documentación técnica extensa: con 256K tokens de contexto se pueden analizar manuales, especificaciones o bases de código completas en una única inferencia.
- Generación de resúmenes y extracción de entidades en pipelines internos: el modelo puede integrarse en scripts de Python que usen `mlx-lm` para procesar lotes de textos y extraer información estructurada.
- Prototipado de aplicaciones de IA en Apple Silicon: al ser una cuantización de 8 bits con KL muy bajo frente a BF16, sirve para validar aplicaciones localmente antes de escalar a infraestructura con GPU.
- Evaluación comparativa de cuantizaciones: las métricas de KL y top-1 agreement publicadas permiten usar este artefacto como referencia para medir el impacto de otras cuantizaciones sobre el mismo modelo base.
- Inferencia privada en equipos de escritorio: al ejecutarse completamente en local con MLX, es adecuado para escenarios donde los datos no pueden salir del dispositivo.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad frente a BF16 (no benchmarks de tareas como MMLU o HumanEval):

| Metrica | Valor |
|---|---|
| Tamano | 9,51 GB |
| WikiText-2 KL | 0,001655 |
| WikiText-2 top-1 | 98,848% |
| Chat KL | 0,004075 |
| Chat top-1 | 98,461% |
| Held-out KL | 0,000569 |
| Held-out top-1 | 99,039% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el archivo de 8 bits ocupa 9,5 GB; la model card recomienda configuraciones desde 36 GB de memoria unificada en adelante.
- Hardware recomendado por la model card: Mac Studio M5 Max (32 o 40 núcleos de GPU) con 36, 48, 64 o 128 GB; Mac Studio M5 Ultra con 96, 256 o 512 GB.
- GPU dedicadas (A100, H100, RTX 4090): no disponible; el formato MLX está orientado a Apple Silicon.
- Cabe en GPU de consumo: no aplica en el sentido habitual; está pensado para memoria unificada de Mac.
- Opciones de despliegue: `mlx-lm` (versión 0.32.2 según la model card), con los comandos `mlx_lm.generate` y `mlx_lm.chat`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/clairic-flash-MLX-8bit | no disponible | 256K | MLX safetensors 8-bit | Apache 2.0 | Solo texto; sin torre de visión |
| Cloudflare/clairic-flash (base) | no disponible | no disponible | no disponible | no disponible | Modelo original con visión y scoring head |
| Otras cuantizaciones MLX de la misma familia | no disponible | no disponible | MLX | no disponible | No se listan en la información disponible |

No se dispone de datos suficientes para comparar con alternativas de otros autores en parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Esta conversión elimina la torre de visión y la cabeza de scoring: no sirve para tareas de imagen-texto aunque el pipeline de Hugging Face esté etiquetado como `image-text-to-text`.
- Solo se publica la variante de 8 bits; no hay versiones de 4 bits ni de mayor precisión en este repositorio.
- El formato MLX está restringido a hardware Apple Silicon; no es directamente ejecutable en GPUs NVIDIA o AMD sin conversión adicional.
- Los datos de idiomas soportados no están disponibles, por lo que no se puede garantizar el rendimiento en castellano sin evaluación propia.
- No hay información sobre sesgos, riesgo de alucinación ni restricciones adicionales más allá de la licencia Apache 2.0.
- La cuantización introduce una degradación medible frente a BF16 (KL de hasta 0,004 en el conjunto Chat), que puede ser relevante en tareas de alta precisión.
- El contexto de 256K está indicado en la tabla de hardware, pero no se detalla si requiere configuración adicional de RoPE o atención para alcanzarlo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/clairic-flash-MLX-8bit
- Modelo base: https://huggingface.co/Cloudflare/clairic-flash
- Guía de ejecución (Model Zoo): https://modelzoo.xylolabs.com/m/clairic-flash-mlx-8bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Framework MLX: https://github.com/ml-explore/mlx
