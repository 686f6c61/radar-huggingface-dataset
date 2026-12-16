# tdson/bksafe-comment-filter-e5-small-4l

## Resumen

bksafe-comment-filter-e5-small-4l es un modelo de clasificación de texto para moderación de comentarios y detección de toxicidad y discurso de odio, desarrollado por el usuario tdson y distribuido a través de Hugging Face con acceso restringido. Está construido sobre el modelo base intfloat/multilingual-e5-small, un encoder de la familia BERT/E5 multilingüe, y se presenta en una variante recortada a 4 capas (de ahí el sufijo "4l") con aproximadamente 103,5 millones de parámetros totales según los metadatos del Hub.

Su propósito es filtrar contenido tóxico en entornos de navegador (la etiqueta "browser" y el formato ONNX apuntan a inferencia en cliente) y en pipelines de moderación de contenido multilingüe. Cubre 20 idiomas declarados, entre ellos español, inglés, vietnamita, chino, japonés, coreano, indonesio, francés, alemán, italiano, ruso, árabe, portugués, hindi, turco, polaco, neerlandés y tailandés.

Es relevante porque combina un backbone multilingüe compacto con exportación a ONNX y safetensors, lo que facilita el despliegue en entornos con recursos limitados. No obstante, la licencia es propietaria (bksafe-proprietary) y el acceso está restringido, lo que condiciona su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT/E5 (base: intfloat/multilingual-e5-small), variante de 4 capas |
| Parametros totales | 103.458.433 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (se distribuye en safetensors y ONNX; el modelo base está etiquetado como quantized) |
| Idiomas soportados | Multilingüe: vi, en, zh, ja, ko, id, es, fr, de, it, ru, ar, pt, hi, tr, pl, nl, th (20 idiomas) |
| Licencia | bksafe-proprietary (etiqueta license: other) |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder transformer derivado de intfloat/multilingual-e5-small, un modelo de embeddings multilingüe basado en la arquitectura BERT/XLM-R. La variante "4l" indica que se ha reducido la profundidad a 4 capas, lo que explica que los parámetros totales (unos 103,5 millones) sean inferiores a los del E5-small completo. La tarea es clasificación de texto (pipeline text-classification) orientada a toxicidad, hate speech y moderación de contenido.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens utilizados, la composición de los datos ni si se aplicaron técnicas de ajuste como RLHF, DPO o fine-tuning supervisado. Tampoco se documentan innovaciones técnicas específicas más allá de la reducción de capas y la exportación a ONNX para inferencia en navegador.

## Capacidades

- Clasificación de texto para detección de toxicidad y discurso de odio en comentarios.
- Moderación de contenido multilingüe en 20 idiomas.
- Inferencia en navegador mediante el formato ONNX exportado.
- Integración en pipelines de text-classification de Hugging Face.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Moderación de comentarios en foros y redes sociales: el modelo clasifica cada comentario entrante y permite filtrar automáticamente contenido tóxico antes de su publicación, gracias a su cobertura de 20 idiomas y su tamaño compacto.
- Filtrado en cliente dentro del navegador: al distribuirse en ONNX, puede ejecutarse localmente en la extensión o aplicación web del usuario, reduciendo la latencia y evitando enviar el texto a un servidor.
- Pre-moderación en plataformas de contenido generado por usuarios (UGC): se usa como primera capa de filtrado para priorizar la revisión humana de los casos dudosos.
- Protección de comunidades multilingües: al soportar español, inglés, vietnamita, chino, árabe y otros, permite aplicar una única política de moderación en comunidades con usuarios de distintos idiomas.
- Detección de hate speech en sistemas de comentarios de medios de comunicación: el modelo actúa como clasificador binario o multiclase para marcar comentarios antes de la revisión editorial.
- Integración en pipelines de confianza y seguridad (Trust & Safety): puede combinarse con otros clasificadores para construir un sistema de puntuación de riesgo de contenido.
- Filtrado de entradas en asistentes conversacionales: se emplea para descartar mensajes abusivos antes de que lleguen al modelo generativo principal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~103,5 millones de parámetros, la inferencia en fp32 requiere aproximadamente 0,4 GB de pesos; en fp16 o int8 el consumo es aún menor (por debajo de 0,3 GB).
- GPU recomendadas: no requiere GPU dedicada; puede ejecutarse en CPU. En GPU, cualquier tarjeta consumer (RTX 3060, RTX 4090) es más que suficiente.
- Cabe en cualquier GPU consumer y también en entornos de navegador mediante ONNX.
- Opciones de despliegue: inferencia con ONNX Runtime (incluido en navegador), Transformers de Hugging Face, y potencialmente llama.cpp u Ollama si se convierte a GGUF (no documentado).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| bksafe-comment-filter-e5-small-4l | ~103,5 M | No disponible | bksafe-proprietary | Gated en Hugging Face |
| intfloat/multilingual-e5-small (base) | ~118 M | 512 tokens (típico en E5) | MIT | Público |
| Modelos de toxicidad multilingües tipo unitary/toxic-bert | ~110 M | 512 tokens | Apache 2.0 / CC | Público |

No se dispone de datos de rendimiento comparativo para el modelo objeto de esta ficha.

## Limitaciones y advertencias

- Licencia propietaria (bksafe-proprietary): el uso comercial está sujeto a las condiciones del titular y requiere aceptar el acceso restringido en Hugging Face.
- Acceso gated: no es de descarga libre; es necesario solicitar acceso y aceptar las condiciones.
- Riesgo de alucinación y falsos positivos/negativos: como clasificador, puede marcar como tóxicos comentarios legítimos o dejar pasar contenido dañino; no se han publicado métricas de precisión o recall.
- Sesgos conocidos: no documentados; al derivar de un modelo multilingüe, puede heredar sesgos del corpus de entrenamiento del backbone.
- Limitaciones de contexto e idioma: la longitud de contexto no está documentada; aunque declara 20 idiomas, el rendimiento puede variar entre ellos.
- Caveat para producción: al no haber benchmarks publicados ni documentación del entrenamiento, se recomienda validar el modelo con un conjunto propio antes de desplegarlo en un sistema de moderación real.

## Enlaces

- Hugging Face: https://huggingface.co/tdson/bksafe-comment-filter-e5-small-4l
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
