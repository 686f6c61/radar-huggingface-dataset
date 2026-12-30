# Xylolabs/clairic-MLX-4bit

## Resumen
Clairic MLX 4-bit es una cuantización en 4 bits del modelo multimodal Cloudflare/clairic, realizada por Xylolabs y orientada a ejecución en Apple Silicon mediante la librería MLX. El modelo base es un modelo de 27B de parámetros construido sobre Qwen3.8-27B, capaz de convertir un estado (texto o JSON) y un esquema de campos tipados en respuestas estructuradas. Esta conversión concreta conserva únicamente la parte de texto: según la model card, elimina la torre de visión y la cabeza de scoring del modelo original.

La relevancia de esta ficha radica en que permite ejecutar localmente, en hardware Apple, un modelo de 27B diseñado para extracción de datos estructurados, estimación numérica y forecasting, reduciendo el peso del repositorio a 17,9 GB. El modelo está publicado bajo licencia Apache-2.0, con 452 descargas en el momento de la consulta.

El aviso importante es que el pipeline declarado en Hugging Face es image-text-to-text, pero la propia model card de la cuantización indica que el paquete distribuido es solo texto, sin la torre de visión. Cualquier uso que requiera entrada de imágenes debe realizarse sobre el modelo base, no sobre esta conversión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.8-27B (la model card del base la describe como multimodal; la cuantizada conserva solo el componente de texto) |
| Parámetros totales | 27B según la model card del modelo base Cloudflare/clairic (el recuento publicado en Hugging Face está marcado como no verificado) |
| Parámetros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la información proporcionada (las métricas de precisión se evalúan a 512 tokens) |
| Tipos de cuantización | 4 bits en formato MIxed/MLX; existe también una variante 8 bits de Xylolabs (28,58 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors en formato MLX, consumible por mlx-lm |

## Arquitectura y entrenamiento
El modelo original Cloudflare/clairic tiene como base Qwen3.8-27B y está diseñado de forma general para un modo de uso muy concreto: además de generar texto, convierte un conjunto de entradas y un esquema de campos tipados en salida estructurada, con valores, listas, nulos, estimaciones numéricas y trayectorias de forecast. Según la model card, el modelo genera información de scoring por campo (confianza de extracción y probabilidad de nulo, además de cuantiles opcionales para estimaciones) y reporta truncamiento de entrada y uso de tokens. Para imponer el esquema en inferencia, la implementación de referencia utiliza xgrammar como procesador de logits en Transformers.

Sobre el entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no se han publicado datos en la información proporcionada. El modelo original integra una torre de visión que procesa imágenes PIL o base64, pero esta cuantización MLX la elimina, así como la cabeza de scoring. La cuantización fue realizada por Xylolabs a partir del checkpoint Cloudflare/clairic (`2c161be5cc`) y redistribuida como pesos de 4 bits optimizados para MLX; la model card menciona que los pesos de 4 bits se reemplazaron el 2026-12-02.

## Capacidades
- Generación de texto y conversación.
- Extracción de información estructurada a partir de un estado textual o JSON y un esquema de campos tipados (texto, número, fecha, listas).
- Estimación numérica con rangos declarados (min/max) y probabilidad de nulo y de confianza por campo.
- Forecasting de series con horizonte e intervalo definidos, con cuantiles opcionales.
- Procesamiento de documentos embebidos en PDF (la model card del base menciona documentos con data URI o base64 y objetos con content_type).
- Salida guiada por esquema mediante xgrammar (procesador de logits en la implementación de referencia de Transformers).
- Nota: en esta cuantización de Xylolabs no hay soporte de imagen ni cabeza de scoring, porque la model card afirma expresamente que se ha convertido solo texto.
- Capacidades multilingües: no disponibles.

## Casos de uso
- Extracción de facturas en macOS local: el modelo recibe el texto de una factura y un esquema de campos (proveedor, total, fecha, artículos) y devuelve valores tipados. Es adecuado porque está entrenado para salida estructurada por esquema, y la cuantización 4-bit permite ejecutarlo en un portátil Apple.
- Procesamiento de documentos PDF: la model card del base menciona entrada de documentos en PDF; en esta variante de solo texto se usaría el texto extraído del PDF y el esquema de campos para extraer importes, fechas y partes.
- Estimación de magnitudes con incertidumbre: para valores numéricos dentro de un rango, el modelo devuelve estimación y cuantiles opcionales, útil en previsiones de demanda o presupuestos.
- Forecasting de series temporales cortas: con un histórico de valores y un horizonte declarado (por ejemplo, tres días), el modelo produce una trayectoria de previsión con intervalo.
- Enriquecimiento de registros en pipelines internos: dado un estado JSON y un esquema de campos, se usa como paso de normalización dentro de un flujo que ya tiene el texto plano.
- Prototipado y evaluación rápida en Apple Silicon: gracias a mlx-lm (versión 0.32.2 en el ejemplo), se puede evaluar un modelo de 27B en un Mac sin depender de GPU NVIDIA ni de servidores en la nube.
- Atención al cliente o clasificación de tickets: convertir el texto de un ticket en campos tipados (categoría, prioridad, importe) con un esquema rígido, aprovechando la generación guiada.

## Benchmarks y rendimiento
La model card de Xylolabs publica métricas de fidelidad de la cuantización: divergencia KL media y concordancia top-1 contra el modelo de texto BF16 a 512 tokens de contexto.

| Cuantización | Tamaño | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit mixta | 17,83 GB | 0,01214 | 94,77% | 0,07919 | 91,51% | 0,02863 | 94,41% |
| Xylolabs MLX 8-bit | 28,58 GB | 0,00100 | 98,23% | 0,00946 | 97,86% | 0,00105 | 98,45% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos numéricos son las métricas de fidelidad anteriores. Los autores remiten a BENCHMARKS.md del repositorio para las comparativas completas.

## Requisitos de hardware
- VRAM/unified memory estimada: el repositorio ocupa 17,9 GB, por lo que se necesita al menos esa cantidad de memoria más el espacio de activaciones y KV cache; con una ventana de 512 tokens el sobrecoste es modesto, pero la longitud máxima de contexto no está publicada.
- GPU recomendadas: Apple Silicon con memoria unificada suficiente (la librería MLX está orientada a chips de Apple); no se proporcionan referencias a A100, H100 o RTX 4090 en la información.
- Cabe en consumer GPU: sí, en Mac con al menos 24 GB de memoria unificada, con margen limitado en 16-18 GB. En GPUs NVIDIA consumer no aplica directamente porque el formato es MLX.
- Opciones de despliegue: mlx-lm (0.32.2 en el ejemplo de la model card); el modelo base Cloudflare/clairic se sirve con PyTorch y Transformers más xgrammar en CUDA, pero esta cuantización es para MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs clairic-MLX-4bit (este) | 27B (base, sin verificar) | No disponible | MLX 4-bit, safetensors, 17,9 GB, solo texto | Apache-2.0 | Hugging Face, 452 descargas |
| Xylolabs clairic-MLX-8bit | 27B (base) | No disponible | MLX 8-bit, 28,58 GB | Apache-2.0 | Hugging Face (enlazado en la model card) |
| Cloudflare/clairic (base) | 27B | No disponible | PyTorch/Transformers, multimodal con torre de visión y cabeza de scoring | Apache-2.0 | Hugging Face |
| Cloudflare/clairic-flash | No disponible | No disponible | No disponible | No disponible | Hugging Face (enlazado en la model card) |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada. La única comparación numérica disponible es la de fidelidad entre la cuantización 4-bit y la 8-bit de Xylolabs mostrada en la sección de benchmarks.

## Limitaciones y advertencias
- Esta cuantización elimina la torre de visión y la cabeza de scoring; las entradas de imagen y los campos de confianza/probabilidad de nulo no están disponibles en este paquete, aun cuando el pipeline declarado aparece como image-text-to-text.
- La fidelidad frente al BF16 se degrada de forma medible en el tramo de chat: KL de 0,07919 y top-1 de 91,51% frente a 0,01214 y 94,77% en WikiText-2. Para casos sensibles puede ser preferible la variante de 8 bits.
- Riesgo de alucinación en extracción de campos: aunque el esquema restringe la forma, la corrección del valor no está garantizada sin validación posterior; en esta variante además no hay scoring de confianza para filtrar.
- Sesgos: no se han publicado análisis de sesgos en la información disponible.
- Idiomas soportados: no disponible, por lo que no se puede asegurar calidad en castellano u otros idiomas.
- Contexto máximo: no disponible; las métricas se han medido a 512 tokens, de modo que el comportamiento a ventanas más largas no está documentado.
- Licencia Apache-2.0: permite uso comercial con atribución y cumplimiento de NOTICE, sin restricciones adicionales conocidas.
- En producción: el formato MLX limita el despliegue a hardware y pilas MLX/Apple; si se requiere servir en GPU NVIDIA hay que usar el modelo base en PyTorch.
- El recuento de parámetros del repositorio en Hugging Face está marcado como sin verificar y no debe usarse para inferir tamaño de pesos ni memoria.

## Enlaces
- https://huggingface.co/Xylolabs/clairic-MLX-4bit
- https://huggingface.co/Cloudflare/clairic
- https://huggingface.co/Cloudflare/clairic-flash
- https://huggingface.co/Xylolabs/clairic-MLX-8bit
- https://huggingface.co/Qwen/Qwen3.8-27B
- https://modelzoo.xylolabs.com/m/clairic-mlx-4bit/
- https://github.com/ml-explore/mlx-lm
- https://github.com/XylolabsInc/tensix-bfp-gptq
