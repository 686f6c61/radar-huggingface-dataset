# poltextlab/illframes-climate-binary

## Resumen

illframes-climate-binary es un modelo de clasificación de texto basado en la arquitectura XLM-RoBERTa, desarrollado por poltextlab (grupo de investigación en política textual). El modelo está diseñado para la detección binaria de framing climático en textos, es decir, clasificar si un contenido aborda o no el cambio climático desde una perspectiva de encuadre temático concreto.

Se distribuye a través de Hugging Face como un repositorio de 4,5 GB con pesos en formato PyTorch, lo que sugiere un modelo basado en XLM-RoBERTa large o una variante con cabecera de clasificación. El acceso está restringido (gated), requiriendo la aceptación de condiciones en la plataforma antes de su descarga.

Su relevancia radica en su aplicación especializada en análisis de discurso político y comunicación climática, un nicho donde los modelos multilingües de clasificación de frames resultan escasos. Al estar construido sobre XLM-RoBERTa, hereda capacidades multilingües del modelo base, aunque la información disponible no detalla los idiomas efectivamente soportados tras el fine-tuning.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (transformer encoder, fine-tuning para clasificación) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de XLM-RoBERTa, típicamente 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | PyTorch (pytorch tag); safetensors no confirmado |

## Arquitectura y entrenamiento

El modelo se basa en XLM-RoBERTa, un transformer encoder multilingüe preentrenado por Facebook AI (Meta) sobre datos de CommonCrawl en 100 idiomas. Sobre esta base, poltextlab ha realizado un fine-tuning para una tarea de clasificación binaria orientada a la detección de framing climático. La etiqueta "binary" en el nombre indica una salida de dos clases, probablemente "clima" frente a "no clima" o "frame climático" frente a "otro frame".

No se dispone de información sobre el conjunto de datos de entrenamiento, el número de ejemplos, la composición del corpus ni si se aplicaron técnicas de regularización o ajuste de hiperparámetros específicas. Tampoco se documenta si el fine-tuning se realizó con congelación de capas o ajuste completo. El tamaño del repositorio (4,5 GB) es consistente con pesos de XLM-RoBERTa large en precisión completa junto con posibles artefactos de entrenamiento.

## Capacidades

- Clasificación binaria de textos en relación con framing climático.
- Procesamiento de texto multilingüe (heredado de XLM-RoBERTa, aunque no confirmado tras el fine-tuning).
- Análisis de discurso político y comunicación sobre cambio climático.
- Inferencia sobre documentos individuales o lotes de textos.
- No se documenta soporte de tool calling, agentes, generación de texto ni capacidades multimodales.
- No se documenta modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Análisis de discurso político: clasificar automáticamente declaraciones de partidos o líderes para medir la presencia de framing climático en campañas electorales o debates parlamentarios, aprovechando la naturaleza encoder del modelo para inferencia rápida sobre grandes volúmenes de texto.
- Monitorización de medios de comunicación: procesar artículos periodísticos y determinar qué proporción aborda el cambio climático con un encuadre específico, útil para estudios de agenda-setting y análisis longitudinal de cobertura mediática.
- Investigación académica en comunicación climática: etiquetar corpus de redes sociales o prensa para estudios cuantitativos sobre representación del clima, reduciendo el coste de anotación manual en proyectos de ciencias sociales computacionales.
- Clasificación de documentos regulatorios: filtrar informes, comunicados y textos normativos para identificar aquellos con encuadre climático relevante en procesos de compliance o análisis de políticas públicas.
- Análisis de conversaciones en redes sociales: procesar hilos y publicaciones para medir polarización o prevalencia de discursos climáticos en plataformas, con la ventaja de la eficiencia de un encoder frente a modelos generativos.
- Construcción de datasets etiquetados: usar el modelo como etiquetador débil o preanotador en pipelines de anotación humana, acelerando la creación de corpus para entrenar modelos posteriores o validar hipótesis de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: si se trata de XLM-RoBERTa large (aproximadamente 560 M de parámetros), se requieren entre 2 y 3 GB en fp16 y alrededor de 1 GB en int8. Para XLM-RoBERTa base (aproximadamente 278 M), entre 1 y 1,5 GB en fp16.
- GPU recomendadas: cualquier GPU consumer con al menos 4 GB de VRAM es suficiente para inferencia en fp16 (RTX 3050, RTX 4060, GTX 1660). Para procesamiento por lotes a gran escala se recomienda RTX 4090, A100 o H100.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con 4 GB o más, dado el tamaño típico de XLM-RoBERTa.
- Opciones de despliegue: PyTorch nativo, Hugging Face Transformers, ONNX Runtime, TensorRT. No se documenta compatibilidad con vLLM, llama.cpp u Ollama (no aplica a modelos encoder de clasificación).
- Latencia y throughput estimados: no disponible. Para un encoder de este tamaño en GPU consumer se esperan latencias de decenas de milisegundos por texto corto, pero no hay datos confirmados.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| poltextlab/illframes-climate-binary | XLM-RoBERTa | no disponible | no disponible | Clasificación binaria de framing climático | no disponible | Gated en HF |
| xlm-roberta-base (base) | XLM-RoBERTa | ~278 M | 512 tokens | Representaciones multilingües | MIT | Público en HF |
| xlm-roberta-large (base) | XLM-RoBERTa | ~560 M | 512 tokens | Representaciones multilingües | MIT | Público en HF |
| ClimateBERT | BERT | ~110 M | 512 tokens | Clasificación de textos climáticos | no disponible | Público en HF |

La comparativa con ClimateBERT resulta especialmente pertinente por tratarse de otro modelo especializado en clasificación de textos sobre cambio climático, aunque con arquitectura BERT (inglés) frente a XLM-RoBERTa (multilingüe).

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated, por lo que es necesario aceptar condiciones en Hugging Face antes de descargar los pesos. Esto puede limitar la reproducibilidad y la integración en pipelines automatizados.
- Licencia no especificada: no se documenta la licencia, lo que impide confirmar si el uso comercial está permitido. Es imprescindible verificar las condiciones antes de cualquier despliegue en producción.
- Idiomas no documentados: aunque XLM-RoBERTa es multilingüe, no se confirma qué idiomas mantienen un rendimiento adecuado tras el fine-tuning específico.
- Riesgo de alucinación: al ser un modelo de clasificación, no genera texto, pero puede producir falsos positivos o negativos en textos ambiguos o con framing climático implícito.
- Sesgos del corpus de entrenamiento: no se documenta la composición del dataset, por lo que se desconocen posibles sesgos geográficos, políticos o de dominio.
- Contexto limitado: si hereda la ventana de 512 tokens de XLM-RoBERTa, los documentos largos requerirán truncamiento o segmentación, lo que puede afectar a la clasificación.
- Sin benchmarks publicados: no hay métricas de rendimiento (F1, precisión, recall) que permitan evaluar su calidad frente a alternativas.
- Documentación escasa: la model card no detalla el pipeline, los idiomas ni la licencia, lo que dificulta su evaluación rigurosa.

## Enlaces

- Hugging Face: https://huggingface.co/poltextlab/illframes-climate-binary
- XLM-RoBERTa (modelo base): https://huggingface.co/FacebookAI/xlm-roberta-base
- XLM-RoBERTa large (modelo base): https://huggingface.co/FacebookAI/xlm-roberta-large
- ClimateBERT (modelo comparable): https://huggingface.co/climatebert/distilroberta-base-climate-detector
- Paper XLM-RoBERTa: https://arxiv.org/abs/1911.02116
