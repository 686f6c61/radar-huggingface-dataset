# tadiecool29/STL-Tadesse-AfroXLMR-Social-stance-UnNorm

## Resumen

STL-Tadesse-AfroXLMR-Social-stance-UnNorm es un modelo de clasificación de postura (stance detection) obtenido mediante fine-tuning supervisado del modelo base Tadesse/AfroXLMR-Social, un encoder multilingüe de la familia XLM-R orientado a lenguas africanas y contenido de redes sociales. Lo desarrolla el usuario tadiecool29 y se publica bajo licencia MIT, con pesos en formato safetensors y compatibilidad con la librería transformers.

El modelo resuelve una tarea concreta: determinar la postura (a favor, en contra o neutral) que un texto expresa respecto a un tema o entidad, en el contexto de discurso social. Con 559.894.532 parámetros, se enmarca en la categoría de encoders de tamaño medio (base-large), adecuado para inferencia en producción con requisitos de hardware moderados.

Su relevancia es acotada pero específica: cubre el nicho de análisis de opinión y postura en lenguas africanas y registros informales de redes sociales, un ámbito con menos recursos que el inglés. La model card es escasa y generada automáticamente, sin información sobre el dataset de entrenamiento ni sobre los idiomas exactos cubiertos, lo que limita la evaluación independiente. El sufijo "UnNorm" sugiere un preprocesado sin normalización del texto de entrada, aunque esto no se documenta explícitamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-R, base model AfroXLMR-Social) |
| Parametros totales | 559.894.532 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (limitada por XLM-R, típicamente 512 tokens) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32/fp16) |
| Idiomas soportados | no disponible (heredados del modelo base AfroXLMR-Social; probable cobertura de lenguas africanas y multilingüe) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Tadesse/AfroXLMR-Social, un encoder basado en la arquitectura XLM-R (transformer bidireccional) adaptado a contenido de redes sociales y lenguas africanas. Sobre esta base se aplica un fine-tuning supervisado de tipo single-task learning (STL) para la tarea de clasificación de postura, con una cabeza de clasificación sobre la representación del token de clasificación.

Los hiperparámetros de entrenamiento documentados son: learning rate 1e-5, batch size de 16 en entrenamiento y 32 en evaluación, optimizador AdamW fused con betas (0.9, 0.999) y epsilon 1e-8, scheduler coseno con 300 pasos de warmup, 10 épocas, semilla 42 y precisión mixta nativa (AMP). El conjunto de entrenamiento no se especifica ("unknown dataset"). No se documenta el número de tokens, la composición del dataset ni si hubo RLHF o DPO (no aplicable a un encoder de clasificación). El modelo alcanza su mejor F1 en la época 3 (0.7902) y sufre sobreajuste a partir de la época 4, con la loss de validación subiendo de 0.7435 a 1.7466 en la época 6.

## Capacidades

- Clasificación de postura (stance detection): predice la postura expresada en un texto respecto a un tema o entidad.
- Procesamiento de texto en registros informales de redes sociales (heredado del modelo base).
- Capacidad multilingüe potencial, derivada de AfroXLMR-Social, aunque no se documentan los idiomas exactos.
- Extracción de representaciones contextuales (embeddings) para tareas downstream.
- No soporta generación de texto: es un encoder discriminativo, no un modelo causal.
- No se documenta soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Análisis de opinión en redes sociales: clasificar la postura de publicaciones respecto a temas políticos o sociales en lenguas africanas, aprovechando el fine-tuning sobre AfroXLMR-Social para registros informales.
- Moderación de contenido: detectar automáticamente posturas hostiles o polarizadas en comentarios, como paso previo a la revisión humana.
- Monitorización de reputación de marca: procesar menciones en redes sociales y agregar la postura de los usuarios hacia una marca o producto.
- Investigación en ciencias sociales: etiquetar corpus de discurso público para estudios de polarización, con un F1 de 0.7658 en validación como referencia de calidad.
- Análisis de sentimiento a nivel de entidad: en pipelines de NLP donde se requiere postura respecto a una entidad concreta, no solo sentimiento genérico.
- Enriquecimiento de datasets: generar etiquetas de postura a escala sobre grandes volúmenes de texto social, con revisión humana posterior dada la precisión de 0.7752.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (conjunto de evaluación no especificado):

| Metrica | Valor |
|---|---|
| Loss (validacion) | 1.7466 |
| Stance Precision | 0.7752 |
| Stance Recall | 0.7595 |
| F1 | 0.7658 |
| Stance Accuracy | 0.7556 |

El model-index oficial no incluye resultados adicionales (lista vacía). No se han publicado resultados de benchmarks en la informacion disponible más allá de los anteriores, ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,2 GB en fp32 (559,9 M de parámetros), alrededor de 1,1 GB en fp16 y menos de 0,6 GB en int8.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; una RTX 3060, RTX 4060 o superior es suficiente.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna e incluso en CPU para lotes pequeños.
- Opciones de despliegue: transformers con PyTorch, ONNX Runtime, TGI (Text Generation Inference no aplica a encoders), o exportación a GGUF para llama.cpp si se convierte el encoder.
- Latencia y throughput: no disponibles; al ser un encoder de ~560 M de parámetros, se espera un throughput alto en GPU (miles de textos por segundo en lote), pero no se documentan mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| STL-Tadesse-AfroXLMR-Social-stance-UnNorm | 559,9 M | no disponible | Stance detection | MIT | Hugging Face |
| Tadesse/AfroXLMR-Social (modelo base) | no disponible | no disponible | Encoder multilingüe social | no disponible | Hugging Face |
| XLM-RoBERTa-large | 559,9 M | 512 tokens | Encoder multilingüe general | MIT | Hugging Face |

La comparación con XLM-RoBERTa-large se justifica por el tamaño idéntico de parámetros (559,9 M), ya que AfroXLMR-Social deriva de la familia XLM-R. No se dispone de datos de rendimiento comparativos publicados para este modelo frente a alternativas.

## Limitaciones y advertencias

- La model card está generada automáticamente y no documenta el dataset de entrenamiento, los idiomas ni los usos previstos.
- Sobreajuste evidente: la loss de validación sube a partir de la época 4 y el mejor F1 se obtiene en la época 3; el checkpoint publicado (época 6) no es el óptimo en validación.
- El conjunto de evaluación no está descrito, por lo que las métricas no son verificables de forma independiente.
- Riesgo de alucinación no aplicable (modelo discriminativo), pero sí de clasificaciones erróneas en textos fuera de la distribución de entrenamiento.
- Cobertura idiomática incierta: los idiomas no se declaran y dependen del modelo base.
- Licencia MIT permite uso comercial, pero al derivar de AfroXLMR-Social conviene verificar la licencia del modelo base antes de explotación comercial.
- Sin soporte de generación, tool calling ni agentes; no debe emplearse como modelo conversacional.
- El sufijo "UnNorm" sugiere que el preprocesado no normaliza el texto, lo que puede afectar a la robustez ante variaciones ortográficas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tadiecool29/STL-Tadesse-AfroXLMR-Social-stance-UnNorm
- Modelo base: https://huggingface.co/Tadesse/AfroXLMR-Social
