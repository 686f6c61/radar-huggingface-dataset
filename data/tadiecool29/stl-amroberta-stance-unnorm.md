# tadiecool29/STL-amroberta-stance-UnNorm

## Resumen

STL-amroberta-stance-UnNorm es un modelo de clasificación de postura (stance detection) obtenido mediante ajuste fino supervisado del modelo base uhhlt/am-roberta, un RoBERTa adaptado al amhárico. Lo publica el usuario tadiecool29 en Hugging Face bajo licencia MIT y con el framework Transformers. El problema que aborda es la detección automática de la postura que adopta un texto respecto a un tema o afirmación, una tarea habitual en análisis de opinión, verificación de discursos y monitorización de redes sociales.

El modelo cuenta con 442.877.956 parámetros (dato real extraído de los pesos en safetensors) y un tamaño de repositorio de 1,8 GB. Su entrenamiento se realizó sobre un conjunto de datos no especificado por el autor, con 10 épocas, learning rate de 1e-05, batch de entrenamiento de 16 y precisión mixta nativa. La model card está generada automáticamente por el Trainer y no incluye descripción de uso previsto ni composición del dataset.

Su relevancia es limitada y muy específica: se trata de un checkpoint de investigación sin descargas ni interacciones, pensado para experimentos de clasificación de postura en amhárico. No es un modelo generativo ni un asistente conversacional; es un encoder clasificador de secuencias. Cualquier evaluación debe hacerse con cautela, dado que no hay documentación sobre los datos de entrenamiento ni sobre el rendimiento fuera del conjunto de validación declarado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo RoBERTa (base: uhhlt/am-roberta) |
| Parámetros totales | 442.877.956 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantización no documentada) |
| Idiomas soportados | no disponible (modelo base orientado al amhárico) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de uhhlt/am-roberta, un RoBERTa adaptado al amhárico, y se ajusta mediante fine-tuning supervisado con la librería Transformers (versión 5.24.0) y PyTorch 2.14.1+cu130. La arquitectura es un transformer encoder bidireccional con cabeza de clasificación de secuencias, orientada a la tarea de stance detection (clasificación de postura). No se trata de un modelo generativo ni incorpora mecanismos de atención lineal, decodificación especulativa ni arquitecturas híbridas.

El entrenamiento se realizó durante 10 épocas con un learning rate de 1e-05, batch de entrenamiento de 16, batch de evaluación de 32, optimizador AdamW fused con betas (0,9; 0,999), scheduler coseno con 300 pasos de warmup, semilla 42 y precisión mixta nativa (AMP). No se documenta el número de tokens de entrenamiento, la composición del dataset, ni si hubo RLHF o DPO (no procede en un clasificador). La pérdida de validación aumentó desde 0,8177 en la época 1 hasta 0,9531 en la época 10, mientras el F1 mejoró hasta estabilizarse, lo que sugiere cierto sobreajuste a partir de las épocas intermedias.

## Capacidades

- Clasificación de postura (stance detection): asigna una etiqueta de postura a un texto respecto a un tema o afirmación.
- Clasificación de secuencias de texto en general, heredada de la cabeza de clasificación del modelo base.
- Procesamiento de texto en amhárico (idioma del modelo base), aunque la model card no lo confirma explícitamente.
- No soporta generación de texto, razonamiento abierto, código ni matemáticas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio.
- Capacidades multilingües: no documentadas; el modelo base está orientado al amhárico.

## Casos de uso

- Análisis de opinión en redes sociales: el modelo puede clasificar la postura de publicaciones en amhárico respecto a temas de actualidad, siempre que se valide previamente su comportamiento en el dominio concreto.
- Monitorización de discurso público: útil para etiquetar grandes volúmenes de texto y detectar posturas a favor, en contra o neutrales sobre políticas o figuras públicas.
- Investigación en procesamiento de lenguaje natural de bajos recursos: sirve como punto de partida para experimentos de stance detection en amhárico, un idioma con pocos recursos anotados.
- Verificación de afirmaciones (fact-checking asistido): como componente de un pipeline que prioriza textos con postura clara para revisión humana.
- Análisis de encuestas abiertas: clasificación automática de respuestas textuales según la postura expresada, reduciendo el trabajo de codificación manual.
- Filtrado de contenido en moderación: detección de posturas potencialmente conflictivas en foros o comentarios, con revisión humana posterior.
- Baseline para comparativas académicas: referencia para evaluar modelos de stance detection más grandes o multilingües en amhárico.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de evaluación (última época):

| Métrica | Valor |
|---|---|
| Loss | 0,9531 |
| Stance precision | 0,7610 |
| Stance recall | 0,7534 |
| F1 | 0,7568 |
| Stance accuracy | 0,7481 |

Evolución del F1 por época: 0,6752 (época 1), 0,7263 (2), 0,7439 (3), 0,7502 (4), 0,7525 (5), 0,7564 (6), 0,7535 (7), 0,7605 (8), 0,7592 (9), 0,7568 (10). El mejor F1 se alcanza en la época 8 (0,7605), con un ligero descenso posterior. No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,8 GB solo para pesos, más memoria para activaciones y batch; en la práctica, entre 2 y 4 GB según el tamaño de batch y la longitud de secuencia.
- VRAM estimada en fp16: aproximadamente 0,9 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia en fp32 con batches pequeños; una RTX 3060, RTX 4060 o superior es suficiente.
- Cabe en GPU de consumo: sí, en modelos como RTX 3050, RTX 3060, RTX 4060, RTX 4090, entre otras.
- Opciones de despliegue: Transformers con PyTorch, ONNX Runtime, y potencialmente llama.cpp u Ollama si se convierte a GGUF (no documentado por el autor).
- Latencia y throughput: no disponibles; al ser un encoder de 442 millones de parámetros, la inferencia es rápida en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| STL-amroberta-stance-UnNorm | 442,9 M | no disponible | Stance detection (amhárico) | MIT | Hugging Face |
| uhhlt/am-roberta (base) | ~442 M (estimado) | no disponible | Modelo base de lenguaje (amhárico) | no disponible | Hugging Face |
| XLM-RoBERTa base | ~278 M | 512 tokens | Modelo base multilingüe | MIT | Hugging Face |
| mBERT | ~178 M | 512 tokens | Modelo base multilingüe | Apache 2.0 | Hugging Face |

La comparación directa con alternativas de stance detection en amhárico no está disponible en la información proporcionada. El modelo base uhhlt/am-roberta es el referente más cercano, y los modelos multilingües como XLM-RoBERTa o mBERT podrían servir como alternativas, aunque no se han publicado resultados comparativos.

## Limitaciones y advertencias

- La model card no documenta el dataset de entrenamiento, por lo que se desconoce la distribución, el dominio y la calidad de los datos.
- El modelo muestra signos de sobreajuste: la pérdida de validación aumenta desde la época 1 hasta la 10, mientras el F1 se estanca.
- El rendimiento declarado (F1 de 0,7568) corresponde a un conjunto de evaluación no descrito; no hay garantía de que se generalice a otros dominios.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí puede producir clasificaciones erróneas o poco calibradas en textos fuera de distribución.
- Limitaciones de idioma: el modelo base está orientado al amhárico; su comportamiento en otros idiomas no está documentado.
- Limitaciones de contexto: no se especifica la longitud máxima de secuencia; el modelo base RoBERTa suele limitarse a 512 tokens, pero no se confirma.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías ni soporte; el uso en producción requiere validación propia.
- Sin descargas ni interacciones: el modelo no ha sido validado por la comunidad; no hay evidencia externa de su calidad.
- No es un modelo generativo ni un asistente: no debe usarse para tareas de generación de texto, razonamiento o conversación.

## Enlaces

- Hugging Face: https://huggingface.co/tadiecool29/STL-amroberta-stance-UnNorm
- Modelo base: https://huggingface.co/uhhlt/am-roberta
- Repositorio de Transformers: https://github.com/huggingface/transformers
- Documentación de PyTorch: https://pytorch.org/
- No se han encontrado papers, blogs, repositorios o demos adicionales en la búsqueda web.
