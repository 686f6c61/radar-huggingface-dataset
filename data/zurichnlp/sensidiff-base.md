# ZurichNLP/sensidiff-base

## Resumen

SensiDiff-base es un modelo encoder derivado de ModernBERT (concretamente, un fine-tuning de jhu-clsp/mmBERT-base) desarrollado por el grupo ZurichNLP (Universidad de Zúrich) que predice una puntuación de diferencia semántica para cada token de un par de textos. A diferencia de los modelos de similitud a nivel de oración, SensiDiff opera a nivel de token, señalando qué fragmentos concretos de un texto cambian respecto a otro: información útil para tareas como evaluación de traducción automática, detección de ediciones o alineación de paráfrasis.

El modelo se entrena mediante destilación de las anotaciones de GPT 5.6 Terra sobre pares de WikiMatrix, de ahí el nombre "SensiDiff" (distilling structured text comparison). Con 307,5 millones de parámetros y un formato de pesos safetensors de 1,3 GB, se distribuye bajo licencia MIT, lo que facilita su uso comercial. Es relevante ahora porque ofrece una alternativa ligera y de código abierto a la evaluación basada en LLM para comparar textos a nivel de token, con coste de inferencia muy inferior.

El modelo forma parte de una familia que incluye también sensidiff-small y sensidiff-xlm-r-base. Su arquitectura encoder permite procesar pares de textos de forma eficiente y devolver logits por token, que se transforman en puntuaciones de diferencia mediante una sigmoide.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (ModernBERT, fine-tuning de jhu-clsp/mmBERT-base) |
| Parametros totales | 307.531.009 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo base mmBERT es multilingüe, pero la model card no lo especifica) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

SensiDiff-base es un encoder basado en ModernBERT, inicializado desde el checkpoint multilingüe jhu-clsp/mmBERT-base y ajustado como modelo de clasificación de tokens (AutoModelForTokenClassification). El modelo recibe un par de textos (texto A y texto B) y produce, para cada token del segundo texto, un logit que tras aplicar la sigmoide se interpreta como puntuación de diferencia semántica respecto al primero. Para obtener las etiquetas del texto A es necesario un segundo pase con los textos intercambiados, tal como indica la model card.

El entrenamiento se realizó sobre el dataset ZurichNLP/sensidiff-wikimatrix, compuesto por pares de WikiMatrix anotados con GPT 5.6 Terra. La innovación técnica principal es la destilación de un comparador estructurado de textos (un LLM) en un encoder compacto, lo que permite obtener etiquetas de diferencia a nivel de token con un coste de inferencia mucho menor que el de un modelo generativo. No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron etapas de RLHF o DPO.

## Capacidades

- Predicción de puntuaciones de diferencia semántica por token en un par de textos.
- Etiquetado del segundo texto del par; para el primero se requiere un pase adicional con los textos intercambiados.
- Detección de inserciones, sustituciones y omisiones a nivel de token.
- Comparación de textos entre idiomas distintos (el ejemplo de la model card compara una frase en inglés con otra en alemán).
- Capacidad multilingüe heredada del modelo base mmBERT, aunque no se detalla en la model card.
- No soporta generación de texto, tool calling ni razonamiento multi-paso; es un encoder discriminativo.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Evaluación de traducción automática a nivel de token: dado un texto original y su traducción, el modelo señala qué fragmentos se desvían del contenido fuente, útil para sistemas de métricas de calidad (QE) ligeros.
- Detección de ediciones en control de versiones de documentos: comparar dos revisiones de un texto y localizar los cambios semánticos, integrándose en pipelines de revisión editorial.
- Alineación de paráfrasis y simplificación de textos: identificar qué palabras de la versión simplificada aportan información nueva o eliminan matices.
- Verificación de resúmenes: comparar un resumen con el documento original y detectar afirmaciones no respaldadas por el texto fuente.
- Control de calidad en localización de software: comparar cadenas de interfaz traducidas con el original para detectar omisiones o sustituciones incorrectas.
- Detección de plagio y parafraseo: puntuar qué fragmentos de un texto han sido reescritos respecto a una fuente, a nivel de token.
- Filtrado de datos de entrenamiento: comparar pares de oraciones multilingües y descartar aquellos con diferencias semánticas altas antes de usarlos en entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,3 GB de pesos más memoria de activaciones; en fp16/bf16 se reduce a unos 0,6 GB.
- GPU recomendadas: cualquier GPU moderna con al menos 2 GB de VRAM; funciona en CPU para lotes pequeños.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers (AutoModelForTokenClassification), vLLM no aplica (es encoder), ONNX Runtime, TGI limitado, llama.cpp no soporta encoders ModernBERT de forma nativa.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SensiDiff-base | 307,5 M | no disponible | Diferencia por token | MIT | Hugging Face |
| SensiDiff-small | no disponible | no disponible | Diferencia por token | MIT | Hugging Face |
| SensiDiff-xlm-r-base | no disponible | no disponible | Diferencia por token | MIT | Hugging Face |
| jhu-clsp/mmBERT-base (base) | no disponible | no disponible | Encoder multilingüe | no disponible | Hugging Face |

## Limitaciones y advertencias

- El modelo solo etiqueta el segundo texto del par; obtener las puntuaciones del primero exige un segundo pase con los textos intercambiados, duplicando el coste.
- Las etiquetas de entrenamiento provienen de GPT 5.6 Terra, por lo que el modelo hereda los sesgos y errores del anotador LLM.
- Riesgo de alucinación bajo en sentido generativo (no genera texto), pero puede producir puntuaciones de diferencia poco fiables en dominios alejados de WikiMatrix.
- No se especifican los idiomas soportados en la model card; aunque el modelo base mmBERT es multilingüe, el rendimiento por idioma no está documentado.
- La longitud de contexto no está indicada; pares de textos muy largos pueden requerir truncamiento.
- Licencia MIT: permite uso comercial sin restricciones adicionales, pero conviene revisar la licencia del modelo base jhu-clsp/mmBERT-base.
- Para producción, validar el umbral de decisión sobre las puntuaciones sigmoides, ya que la model card no proporciona una calibración recomendada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZurichNLP/sensidiff-base
- Dataset de entrenamiento: https://huggingface.co/datasets/ZurichNLP/sensidiff-wikimatrix
- Modelo relacionado sensidiff-small: https://huggingface.co/ZurichNLP/sensidiff-small
- Modelo relacionado sensidiff-xlm-r-base: https://huggingface.co/ZurichNLP/sensidiff-xlm-r-base
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Paper (arXiv): https://arxiv.org/abs/2612.05725
