# stanford-med-hdr/tide2-sentry-clinical-ner

## Resumen

Tide2-sentry-clinical-ner es un modelo de clasificación de tokens especializado en la detección de información de salud protegida (PHI) y datos personales identificables (PII) en textos clínicos. Lo desarrolla el grupo stanford-med-hdr y se distribuye a través de Hugging Face con acceso restringido. Su función es actuar como capa de de-identificación en pipelines de datos sanitarios, marcando entidades sensibles (nombres de pacientes, fechas, identificadores, localizaciones) antes de que el texto se almacene, comparta o se use para entrenamiento.

El modelo parte de microsoft/deberta-v3-large, un transformer encoder de 434 millones de parámetros, afinado para token classification. Se publica en formato safetensors y ONNX, lo que facilita su integración tanto en entornos de investigación con PyTorch como en despliegues de inferencia optimizada. Está pensado para combinarse con herramientas como Presidio en flujos de anonimización.

Su relevancia actual reside en la presión regulatoria sobre el tratamiento de datos clínicos y en la necesidad de herramientas auditables de de-identificación. Al estar restringido y sujeto a un acuerdo de uso específico, está orientado a equipos de investigación y organizaciones sanitarias que puedan asumir sus condiciones, no a uso comercial general sin acuerdo previo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-large, atención desacoplada y embedding de posición mejorado) |
| Parametros totales | 434.033.685 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuyen pesos safetensors y ONNX; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | inglés (tag `en`); otros idiomas no disponibles |
| Licencia | sentry-model-research-use-agreement (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

El modelo se basa en DeBERTa-v3-large, un encoder transformer que sustituye la atención estándar por atención desacoplada, donde el contenido y las posiciones relativas se modelan por separado, y utiliza una variante de embedding de posiciones relativas más eficiente que las versiones anteriores. Sobre esta base se aplica un cabezal de clasificación de tokens para etiquetar secuencias a nivel de token (entidades PHI/PII).

La información disponible indica que el modelo se ha afinado sobre microsoft/deberta-v3-large e incluye la etiqueta `distillation` y referencias a `tide2` y `shield`, lo que sugiere un proceso de destilación o entrenamiento guiado dentro de una familia de modelos Sentry orientada a de-identificación clínica. No se detallan en la información proporcionada el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO; estos datos deben considerarse no disponibles.

## Capacidades

- Clasificación de tokens para detección de entidades PHI/PII en texto clínico: nombres, fechas, identificadores, localizaciones y otros datos sensibles.
- Etiquetado orientado a de-identificación, pensado para integrarse en pipelines de anonimización previos a almacenamiento o compartición.
- Integración con Presidio como motor de reconocimiento de entidades en flujos de redacción automática.
- Exportación ONNX para inferencia optimizada fuera de PyTorch.
- Capacidad multilingüe limitada: el modelo está etiquetado para inglés; no se documentan otros idiomas.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes; es un modelo exclusivamente extractivo de clasificación de tokens.

## Casos de uso

- De-identificación de historiales clínicos antes de almacenarlos en repositorios de investigación: el modelo marca entidades PHI en cada nota para que un paso posterior las sustituya o enmascare, reduciendo el riesgo de reidentificación.
- Anonimización de datasets para entrenamiento de modelos: se aplica como filtro previo sobre corpus clínicos, de modo que los datos que llegan al entrenamiento no contengan identificadores directos.
- Cumplimiento normativo en entornos sanitarios: integrado en un pipeline con Presidio, permite generar registros auditables de qué entidades se han detectado y redactado en cada documento.
- Compartición de datos entre instituciones: antes de transferir notas clínicas a un socio externo, el modelo actúa como capa de verificación que detecta PHI residual.
- Enmascarado en sistemas de mensajería clínica o portales de paciente: se ejecuta sobre el texto introducido por profesionales para evitar que identificadores se filtren a logs o bases de datos secundarias.
- Investigación en NLP clínico: sirve como componente de referencia para comparar estrategias de de-identificación y para construir corpus anonimizados reproducibles.
- Despliegue en entornos con requisitos de latencia moderada: al ser un encoder de 434 millones de parámetros con exportación ONNX, puede ejecutarse en CPU o GPU de gama media para lotes de documentos, aunque no se documentan cifras de throughput.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: en torno a 0,9-1,0 GB para los pesos (434 millones de parámetros), más memoria para activaciones y secuencias largas; en FP32, aproximadamente 1,7 GB solo para pesos.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM para lotes pequeños en FP16; A100, H100 o L40S para procesamiento por lotes a gran escala.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y superiores, siempre que se ajuste el tamaño de lote a la longitud de secuencia.
- Opciones de despliegue: transformers con PyTorch, ONNX Runtime para la exportación ONNX, y servidores de inferencia compatibles con modelos de token classification; no se documenta soporte específico de vLLM, llama.cpp, Ollama o TGI para este modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tide2-sentry-clinical-ner | 434 M | no disponible | NER clínico / PHI | sentry-model-research-use-agreement (restringida) | Hugging Face, acceso con aceptación |
| microsoft/deberta-v3-large | 435 M | 512 tokens (modelo base) | Clasificación de tokens genérica | MIT | Hugging Face, abierto |
| Modelos NER clínicos basados en BERT (por ejemplo, variantes de BioBERT/ClinicalBERT) | 110-340 M | 512 tokens típicamente | NER biomédico | variable según modelo | Hugging Face, abierto en muchos casos |

La comparación con alternativas concretas de de-identificación clínica no está disponible en la información proporcionada; los modelos citados son referencias de la misma familia o categoría, no equivalentes funcionales verificados.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar el acuerdo de uso en Hugging Face; no es un modelo de descarga libre.
- Licencia de investigación: el acuerdo sentry-model-research-use-agreement puede impedir o condicionar el uso comercial; es necesario revisar sus términos antes de cualquier despliegue en producción.
- Modelo exclusivamente extractivo: no genera texto ni razona; cualquier expectativa de uso generativo es incorrecta.
- Idioma: etiquetado para inglés; el rendimiento en castellano u otros idiomas no está documentado y probablemente sea deficiente.
- Riesgo de falsos negativos en PHI: como cualquier modelo NER, puede no detectar entidades poco frecuentes o con formatos atípicos, lo que en de-identificación implica riesgo de reidentificación; se recomienda combinarlo con reglas y revisión humana.
- Riesgo de falsos positivos: puede marcar términos clínicos como identificadores, degradando la utilidad del texto anonimizado.
- Sesgos: no se documentan evaluaciones de sesgo por subgrupo demográfico, especialidad clínica o tipo de institución; el rendimiento puede variar entre dominios.
- Longitud de contexto no documentada: no se especifica la ventana máxima; conviene verificar el límite del modelo base (512 tokens en DeBERTa-v3) antes de procesar documentos largos.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento en la información disponible, lo que dificulta la comparación objetiva con alternativas.
- Advertencia de producción: para uso clínico real, la salida del modelo debe tratarse como señal de apoyo, no como garantía de anonimización completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stanford-med-hdr/tide2-sentry-clinical-ner
- Modelo base: https://huggingface.co/microsoft/deberta-v3-large
- Referencia arXiv citada en las etiquetas: arxiv:2605.03301 (no verificable en la información disponible)
- DOI asociado: doi:10.57967/hf/10124
- Presidio (herramienta de anonimización mencionada en las etiquetas): https://github.com/microsoft/presidio
