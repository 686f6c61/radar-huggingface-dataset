# palli23/nordic-pii-gliner

## Resumen

Nordic PII GLiNER es un modelo de reconocimiento de entidades nombradas (NER) especializado en la detección de información personal identificable (PII) en lenguas nórdicas. Lo desarrolla el usuario palli23 como un ajuste fino (fine-tune) del modelo multilingüe urchade/gliner_multi_pii-v1, y está diseñado para tareas de desidentificación y anonimización de textos en islandés, danés, noruego (bokmål), sueco, finés y feroés.

La arquitectura subyacente es GLiNER (Generalist and Lightweight model for Named Entity Recognition), un enfoque de NER de tipo zero-shot que permite especificar las etiquetas de entidad en tiempo de inferencia mediante prompts en lenguaje natural, en lugar de depender de un conjunto fijo de clases entrenadas. Esto lo hace especialmente útil para flujos de cumplimiento normativo (RGPD) donde las categorías de PII pueden variar entre organizaciones.

El modelo se distribuye bajo licencia CC-BY-4.0 con acceso restringido (gated) en Hugging Face, con un tamaño de repositorio de 1,2 GB. Es relevante para equipos que necesitan anonimizar datos en lenguas nórdicas, un nicho poco cubierto por los modelos de PII dominantes, centrados en inglés y en las principales lenguas europeas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLiNER (encoder transformer con cabeza de clasificación de spans para NER zero-shot) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos PyTorch; compatible potencialmente con cuantización estándar del encoder) |
| Idiomas soportados | is, da, no, nb, sv, fi, fo |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (safetensors/bin según repositorio; no confirmado en la información disponible) |

## Arquitectura y entrenamiento

El modelo parte de urchade/gliner_multi_pii-v1, un GLiNER multilingüe orientado a PII, y se ajusta para mejorar el rendimiento en lenguas nórdicas. GLiNER combina un encoder tipo transformer (habitualmente un modelo BERT-like) con una cabeza que puntúa spans candidatos condicionados por las etiquetas de entidad proporcionadas como texto en la entrada. Esto permite formular la detección de PII como una tarea de matching entre representaciones de spans y representaciones de etiquetas.

No se dispone en la información proporcionada de detalles sobre el volumen de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas adicionales más allá de las propias del enfoque GLiNER. Tampoco se especifican hiperparámetros del ajuste fino ni la estrategia de aumento de datos para las siete lenguas cubiertas.

## Capacidades

- Detección de entidades de PII en texto mediante etiquetas definidas en tiempo de inferencia (zero-shot NER).
- Reconocimiento de entidades en islandés, danés, noruego (bokmål), sueco, finés y feroés.
- Clasificación a nivel de token/span (pipeline token-classification).
- Adaptabilidad a esquemas de etiquetas personalizados (nombres, direcciones, identificadores nacionales, teléfonos, correos, etc.) sin reentrenamiento.
- Integración con la librería gliner para inferencia en Python.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Anonimización de historiales clínicos en lenguas nórdicas: el modelo permite etiquetar nombres, identificadores personales y direcciones en textos sanitarios antes de compartirlos con equipos de investigación, aprovechando su cobertura multilingüe nórdica.
- Cumplimiento del RGPD en pipelines de datos: se puede integrar como paso previo al almacenamiento o al envío de textos a servicios externos, detectando PII y aplicando redacción automática.
- Preparación de corpus para entrenamiento de modelos: permite eliminar información personal de datasets en danés, sueco o finés antes de publicarlos o reutilizarlos.
- Redacción de documentos legales y administrativos: detección de identificadores personales en expedientes antes de su publicación o archivo.
- Enmascaramiento en registros de atención al cliente: procesamiento de transcripciones de chat o correo en lenguas nórdicas para sustituir datos personales por tokens genéricos.
- Investigación en humanidades y ciencias sociales: desidentificación de entrevistas y textos históricos en islandés o feroés, lenguas con pocos recursos disponibles en NER comercial.
- Evaluación de privacidad en entornos de desarrollo: uso como componente de pruebas para verificar que los sistemas de anonimización existentes detectan correctamente PII en textos nórdicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión al no conocerse el número de parámetros; el tamaño del repositorio es de 1,2 GB, lo que sugiere que la inferencia en precisión completa puede caber en GPUs de consumo con suficiente memoria (por ejemplo, 8-16 GB), aunque no se confirma.
- GPU recomendadas: no disponible. Por el tamaño del repositorio, es plausible su ejecución en GPUs consumer (RTX 3060, RTX 4090) y en GPUs de datacenter (A100, H100) para procesamiento por lotes, sin datos confirmados.
- Cabe en GPU consumer: probablemente sí, dado el tamaño del repositorio, pero no confirmado.
- Opciones de despliegue: librería gliner (PyTorch); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Contexto | Licencia | Acceso |
|---|---|---|---|---|---|
| palli23/nordic-pii-gliner | GLiNER (NER zero-shot) | Nórdicas (is, da, no, nb, sv, fi, fo) | no disponible | CC-BY-4.0 | Gated |
| urchade/gliner_multi_pii-v1 | GLiNER (NER zero-shot) | Multilingüe | no disponible | no disponible en esta ficha | Público |
| Modelos NER PII centrados en inglés (p. ej. familias spaCy/Stanza) | Pipeline NER supervisado | Principalmente inglés | no disponible | Varía | Público |

La comparación cuantitativa de rendimiento no está disponible al no haberse publicado benchmarks en la información proporcionada.

## Limitaciones y advertencias

- No se han publicado métricas de evaluación en la información disponible; el rendimiento real en cada lengua y tipo de entidad no está verificado.
- El acceso es restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos, lo que puede complicar la automatización en CI/CD.
- Al ser un ajuste fino sobre un modelo multilingüe, el rendimiento puede degradarse en variedades dialectales o registros muy específicos de las lenguas nórdicas.
- Riesgo de falsos negativos en PII poco representada en el corpus de entrenamiento (por ejemplo, identificadores nacionales poco frecuentes o formatos locales).
- Riesgo de alucinación de entidades: como todo modelo NER, puede marcar spans que no son PII, lo que exige revisión humana en flujos de cumplimiento.
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero conviene verificar las condiciones del modelo base y de los datos de entrenamiento originales.
- No se documentan limitaciones específicas de contexto, sesgos ni robustez frente a adversarios en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/palli23/nordic-pii-gliner
- Modelo base: https://huggingface.co/urchade/gliner_multi_pii-v1
