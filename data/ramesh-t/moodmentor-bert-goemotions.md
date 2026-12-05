# ramesh-t/moodmentor-bert-goemotions

## Resumen

MoodMentor BERT (GoEmotions) es un modelo de clasificación de texto multietiqueta desarrollado por el usuario ramesh-t como parte de un proyecto académico llamado MoodMentor. Se trata de un ajuste fino de `bert-base-uncased` sobre una versión limpiada del conjunto de datos GoEmotions, compuesto por comentarios de Reddit en inglés, con el objetivo de detectar hasta 28 emociones distintas en textos cortos, asignando a cada una una puntuación de confianza independiente.

El modelo resuelve el problema de la detección granular de emociones en texto, una tarea más fina que el análisis de sentimiento binario, ya que distingue entre emociones como aprobación, decepción, realización o irritación. Con 109,5 millones de parámetros y una ventana de contexto efectiva de 64 tokens, está diseñado para fragmentos breves, no para documentos largos. Su licencia Apache 2.0 facilita su reutilización, aunque el autor advierte explícitamente de que no es una herramienta médica ni psicológica.

Es relevante ahora como ejemplo de ajuste fino accesible y reproducible sobre un encoder clásico, con resultados modestos pero honestamente reportados. No compite con modelos generativos grandes, sino que sirve como componente ligero de clasificación dentro de pipelines de análisis de opinión, moderación o investigación académica sobre emociones.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base) |
| Parámetros totales | 109.503.772 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 64 tokens (longitud máxima de entrenamiento) |
| Tipos de cuantización | No disponible (pesos en safetensors; cuantización no documentada por el autor) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder de 12 capas y 768 dimensiones ocultas, y le añade una cabeza de clasificación multietiqueta sobre 28 emociones. La función de pérdida es entropía cruzada binaria con pesos positivos por etiqueta, calculados como la raíz cuadrada de la ratio negativos/positivos y limitados a un máximo de 10, lo que compensa el fuerte desbalance entre emociones frecuentes y raras. El entrenamiento usó una longitud máxima de 64 tokens, tasa de aprendizaje 5e-5, tamaño de lote 32, 4 épocas, weight decay 0.01 y semilla 42. La mejor época se seleccionó según el macro F1 de validación y se fijó un umbral global de decisión de 0.7 calculado únicamente sobre validación.

Los datos provienen de la configuración simplificada de GoEmotions, con archivos de entrenamiento, validación y test limpiados y ejemplos ambiguos eliminados de los conjuntos de evaluación. No se documenta el número exacto de tokens de entrenamiento ni el uso de RLHF o DPO, algo esperable en un ajuste fino supervisado de clasificación. La innovación técnica es limitada: se trata de un ajuste fino estándar con ponderación de clases, sin decodificación especulativa ni atención lineal.

## Capacidades

- Clasificación multietiqueta de emociones en texto corto en inglés, con 28 etiquetas posibles y una probabilidad independiente por etiqueta.
- Detección de emociones finas como realización, decepción, irritación, aprobación, orgullo, alivio o pena, además de categorías más generales.
- Salida con umbral configurable (por defecto 0.7) que permite obtener cero, una o varias etiquetas por texto.
- Capacidad de mapear las 28 etiquetas a esquemas reducidos: Ekman de 6 emociones más neutral, o 12 emociones principales, según los resultados reportados por el autor.
- Análisis de polaridad binaria (positivo/negativo) con rendimiento moderado en un conjunto externo de tuits.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión ni audio.
- No dispone de modo de razonamiento ni de generación de texto libre; es exclusivamente un clasificador.

## Casos de uso

- Análisis de opiniones en redes sociales: el modelo puede etiquetar comentarios breves de foros o redes con emociones granulares, aprovechando que fue entrenado sobre Reddit y que su ventana de 64 tokens encaja con publicaciones cortas.
- Moderación de comunidades en línea: permite detectar irritación, decepción o aprobación en mensajes para priorizar revisiones humanas, siempre como señal auxiliar y no como decisión automatizada.
- Investigación académica sobre emociones: sirve como línea base reproducible para comparar técnicas de clasificación multietiqueta sobre GoEmotions, dado que el autor documenta hiperparámetros y semilla.
- Enriquecimiento de encuestas de satisfacción: clasificar respuestas abiertas cortas en inglés con varias emociones simultáneas para segmentar el feedback de usuarios.
- Filtrado de reseñas de productos: identificar reseñas con emociones negativas específicas como irritación o decepción para enrutarlas a atención al cliente.
- Prototipado educativo: por su tamaño reducido (0.4 GB) y licencia Apache 2.0, es adecuado para demostraciones docentes de ajuste fino de BERT y de evaluación multietiqueta.
- Análisis de polaridad en tuits: aunque no supera a VADER en el conjunto externo reportado, puede usarse como componente adicional en un ensemble de análisis de sentimiento.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el conjunto de test limpiado de GoEmotions (una ejecución, semilla 42):

| Vista | Macro F1 | Micro F1 |
|---|---|---|
| 28 etiquetas | 0.5120 | 0.5805 |
| Ekman 6 + neutral | 0.6213 | 0.6775 |
| 12 emociones principales | 0.5304 | 0.5694 |

Comprobaciones externas reportadas:

| Conjunto | Métrica | Resultado |
|---|---|---|
| SemEval-2018 V-oc (polaridad binaria, 675 tuits) | Accuracy | 0.816 |
| SemEval-2018 V-oc (polaridad binaria, 675 tuits) | Macro F1 | 0.813 |
| SemEval-2018 V-oc, línea base VADER | Accuracy | ~0.837 |
| ISEAR held-out (3.752 filas, 5 emociones mapeadas, top-1 de 28) | Accuracy | 0.313 |
| ISEAR held-out | Macro F1 | 0.444 |

El autor señala que las etiquetas débiles incluyen realization, disappointment, annoyance y approval, y que grief, relief y pride tienen muy pocos ejemplos de test, por lo que sus puntuaciones no son fiables.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0.45 GB de pesos, más activaciones; en la práctica cabe en cualquier GPU con 2 GB o más.
- En FP16: alrededor de 0.22 GB de pesos, ejecutable en GPUs consumer muy modestas.
- GPU recomendadas: cualquier GPU consumer moderna (GTX 1650, RTX 3060, RTX 4090) e incluso CPU para lotes pequeños, dado el tamaño del modelo.
- Cabe en GPU consumer sin problema; también es viable en CPU con latencias de milisegundos por muestra corta.
- Opciones de despliegue: Hugging Face Transformers (código de ejemplo incluido en la model card), y potencialmente ONNX Runtime o TorchScript; no se documenta soporte específico para vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos generativos.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Macro F1 (GoEmotions) | Licencia |
|---|---|---|---|---|---|
| MoodMentor BERT (este modelo) | 109,5 M | 64 tokens | Multietiqueta 28 emociones | 0.5120 | Apache 2.0 |
| BERT base sin ajustar | 109,5 M | 512 tokens | No aplica | No disponible | Apache 2.0 |
| RoBERTa base ajustado a GoEmotions | ~125 M | 512 tokens | Multietiqueta | No disponible en esta ficha | MIT |
| Modelos generativos grandes (p. ej. LLM de 7B+) | Miles de millones | Miles de tokens | Clasificación zero-shot | No disponible | Variable |

No se dispone de resultados comparativos directos publicados en la información proporcionada para alternativas concretas sobre el mismo conjunto limpiado; la comparación cuantitativa con otros ajustes finos de GoEmotions queda como no disponible.

## Limitaciones y advertencias

- El modelo fue entrenado sobre comentarios de Reddit; su rendimiento cae en otros dominios, como informes largos en primera persona, y el propio autor lo documenta con el desplazamiento de dominio observado en ISEAR (62% de predicciones fuera de las 5 clases mapeadas).
- Solo admite inglés; no debe usarse con texto en otros idiomas.
- Las etiquetas provienen de anotadores humanos que a menudo discrepan en emociones sutiles, lo que introduce ruido inherente en las etiquetas.
- Los usuarios de Reddit no son representativos de la población general, por lo que el modelo puede reflejar sesgos de esa comunidad.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos y negativos en la clasificación; un texto sin emoción clara puede no superar el umbral y quedar sin etiqueta.
- El autor advierte explícitamente de que no es una herramienta médica ni psicológica y no debe usarse para diagnosticar a personas ni para decisiones de alto riesgo.
- No debe emplearse para monitorizar personas sin su conocimiento o consentimiento.
- La licencia Apache 2.0 permite uso comercial, pero las advertencias éticas del autor y la baja fiabilidad en emociones con pocos ejemplos (grief, relief, pride) desaconsejan su uso en producción sin re-evaluación en el dominio objetivo.
- El umbral global de 0.7 se fijó sobre validación y puede no ser óptimo para otros dominios o para maximizar recall.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ramesh-t/moodmentor-bert-goemotions
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Conjunto de datos GoEmotions: https://huggingface.co/datasets/google-research-datasets/go_emotions
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios o demos adicionales del autor.
