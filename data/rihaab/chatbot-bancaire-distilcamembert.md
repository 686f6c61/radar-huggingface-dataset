# Rihaab/chatbot-bancaire-distilcamembert

## Resumen

`Rihaab/chatbot-bancaire-distilcamembert` es un modelo publicado en Hugging Face por el usuario Rihaab, cuyo nombre sugiere un chatbot orientado al dominio bancario construido sobre una variante destilada de CamemBERT. CamemBERT es un modelo de lenguaje en francés basado en la arquitectura RoBERTa, por lo que el modelo apunta a tareas de comprensión y generación de texto en francés dentro del sector financiero.

La model card pública no incluye descripción funcional, datos de entrenamiento, arquitectura detallada ni resultados de evaluación: únicamente declara la licencia Apache 2.0. El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica que se trata de un modelo sin tracción ni validación comunitaria.

Su relevancia actual es limitada: puede servir como punto de partida para experimentos de clasificación de intenciones o respuesta a consultas bancarias en francés, pero no hay evidencia publicada de calidad, cobertura de idiomas ni rendimiento que permita recomendarlo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el nombre sugiere una variante destilada de CamemBERT, basada en RoBERTa) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el nombre sugiere francés) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura en la model card. Por el identificador del repositorio, cabe inferir que se trata de una destilación de CamemBERT, un transformer encoder basado en RoBERTa entrenado originalmente sobre el corpus OSCAR en francés. Sin embargo, no hay confirmación en la documentación del autor sobre el proceso de destilación, el profesor utilizado, el número de capas ni la dimensión oculta.

Tampoco se dispone de datos sobre el conjunto de entrenamiento: número de tokens, composición del dataset bancario, técnicas de ajuste (fine-tuning supervisado, RLHF, DPO) ni método de evaluación. La ausencia de cualquier sección técnica en el README impide verificar si el modelo fue ajustado para clasificación de intenciones, generación de respuestas o recuperación de información.

## Capacidades

- No hay capacidades documentadas en la model card.
- Por el nombre del repositorio, se orienta presumiblemente a conversación en el dominio bancario en francés.
- No se indica soporte de tool calling ni function calling.
- No se indica soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe.
- No se documentan modos especiales (thinking, visión, audio).

## Casos de uso

- Clasificación de intenciones bancarias: si el modelo está ajustado para ello, podría etiquetar consultas de clientes (saldo, transferencias, tarjetas) en francés; no obstante, no hay métricas publicadas que lo respalden.
- Enrutamiento de tickets de soporte: podría usarse como clasificador previo para dirigir consultas a departamentos concretos, siempre que se valide con un conjunto propio.
- Prototipado de asistentes conversacionales en francés: útil como base experimental para equipos que quieran comparar enfoques de destilación sobre CamemBERT.
- Extracción de entidades en textos financieros: potencial aplicación si el ajuste incluyó tareas NER, aunque no está documentado.
- Filtrado de consultas fuera de dominio: como modelo pequeño podría descartar peticiones no bancarias antes de pasarlas a un LLM mayor.
- Investigación académica sobre destilación: puede servir como referencia en estudios comparativos de modelos compactos para francés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se indica el número de parámetros; si se confirma que es una destilación de CamemBERT, cabría esperar un rango de cientos de millones de parámetros y consumo inferior a 2 GB en fp16, pero es una estimación no verificada).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: probablemente sí si el tamaño es reducido, pero no confirmado.
- Opciones de despliegue: no documentadas; al ser un modelo de Hugging Face, sería desplegable con Transformers, y potencialmente con ONNX o llama.cpp si se convirtiera a GGUF, aunque no hay artefactos publicados.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rihaab/chatbot-bancaire-distilcamembert | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face (0 descargas) |
| CamemBERT (base) | ~110M | 512 tokens | Benchmark público en francés | MIT | Hugging Face |
| DistilCamemBERT | ~68M | 512 tokens | Benchmark público en francés | MIT | Hugging Face |
| No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se ofrece únicamente como referencia de la familia CamemBERT; los datos del modelo evaluado no están publicados.

## Limitaciones y advertencias

- La model card no contiene descripción, datos de entrenamiento ni evaluación: no es posible verificar su comportamiento.
- Riesgo alto de alucinación y respuestas incorrectas en un dominio sensible como el bancario sin métricas de validación.
- No se documentan sesgos ni cobertura lingüística; el nombre sugiere francés, pero no está confirmado.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de documentación dificulta evaluar riesgos de cumplimiento.
- Cero descargas y cero likes indican ausencia de revisión comunitaria.
- No se recomienda su uso en producción sin una evaluación propia exhaustiva.
- No hay información sobre el formato de pesos ni sobre si el repositorio contiene pesos reales o solo la configuración.

## Enlaces

- Hugging Face: https://huggingface.co/Rihaab/chatbot-bancaire-distilcamembert
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
