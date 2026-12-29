# Thox-ai/ThoxPICO-LiteRT-LM

## Resumen

ThoxPICO-LiteRT-LM es una adaptación del modelo médico google/medgemma-2-E4B-it, publicada por la organización Thox-ai en formato LiteRT-LM para ejecución en dispositivo. Está orientada a la extracción de información clínica estructurada, en particular a la generación de marcos PICO (Población, Intervención, Comparación, Outcome/resultado) a partir de evidencia biomédica, y a tareas de síntesis de evidencia. El modelo se distribuye en un repositorio de 6,8 GB bajo licencia health-ai-developer-foundations y con acceso restringido (gated), lo que obliga a aceptar las condiciones en Hugging Face antes de la descarga.

La propuesta es relevante porque combina un modelo base de la familia MedGemma (tamaño E4B, es decir, del orden de 4.000 millones de parámetros, según la nomenclatura del modelo base) con un runtime pensado para inferencia local (LiteRT-LM), lo que permite desplegar extracción estructurada de datos médicos sin depender de una API en la nube. No obstante, la ficha pública no incluye detalles sobre el proceso de ajuste, los datos utilizados ni métricas de evaluación, por lo que la información técnica disponible es limitada.

El modelo se publica para idioma inglés y su pipeline declarado es text-generation. Su utilidad principal es servir de componente de extracción de entidades y relaciones en flujos de revisión sistemática, cribado de literatura y estructurado de informes clínicos en entornos con requisitos de privacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, heredada del modelo base google/medgemma-2-E4B-it (arquitectura exacta no disponible) |
| Parametros totales | No disponible (el sufijo E4B del modelo base indica del orden de 4.000 millones) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo usa el formato LiteRT-LM; el modelo base aparece como cuantizado) |
| Idiomas soportados | Ingles (en) |
| Licencia | health-ai-developer-foundations |
| Formato de pesos | LiteRT-LM (libreria litert-lm); el modelo base es google/medgemma-2-E4B-it en formato cuantizado |

## Arquitectura y entrenamiento

La información disponible indica que ThoxPICO-LiteRT-LM es un derivado de google/medgemma-2-E4B-it, modelo médico de la familia Gemma orientado a texto e imagen médica, aquí empleado en su variante de texto y con pesos cuantizados. El tag base_model:quantized:google/medgemma-2-E4B-it confirma que la adaptación parte de una versión cuantizada del modelo base, y el formato de despliegue es LiteRT-LM, el runtime de Google para modelos en dispositivo.

No se han publicado en la información disponible detalles sobre el conjunto de datos de ajuste, el número de tokens de entrenamiento, la composición del corpus, ni si se aplicaron técnicas de RLHF, DPO o ajuste supervisado. Tampoco se documentan innovaciones técnicas propias de esta variante (por ejemplo, decodificación especulativa o atención lineal). Los tags thoxpico, thoxmd y thoxphd sugieren variantes internas del proyecto Thox-ai orientadas a extracción de evidencia, pero no hay documentación técnica que las describa.

## Capacidades

- Generación de texto en inglés con enfoque médico y biomédico, heredado del modelo base MedGemma.
- Extracción de información estructurada: el tag information-extraction y la orientación PICO indican capacidad para producir salidas estructuradas (marcos PICO) a partir de texto clínico o científico.
- Salida estructurada (structured-output): el modelo está orientado a devolver campos y esquemas definidos, apto para pipelines que consumen JSON o formatos tabulares.
- Síntesis de evidencia (evidence-synthesis): cribado y resumen de documentos para revisiones sistemáticas.
- Ejecución en dispositivo (on-device) mediante LiteRT-LM, sin necesidad de servidor remoto.
- Capacidades multilingües: limitadas al inglés según la metadata del modelo.
- Soporte de tool calling y de agentes multi-paso: no disponible en la información proporcionada.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.
- Visión y audio: no disponibles en la información proporcionada para esta variante (aunque el modelo base MedGemma es multimodal, esta adaptación se declara text-generation).

## Casos de uso

- Revisión sistemática de literatura: el modelo extrae automáticamente los componentes PICO (población, intervención, comparación y resultado) de resúmenes y artículos, reduciendo el trabajo manual de cribado en equipos de síntesis de evidencia.
- Cribado de ensayos clínicos: a partir de criterios de inclusión y exclusión, se emplea para clasificar registros y priorizar los candidatos antes de la lectura completa.
- Estructurado de informes clínicos: conversión de notas y resúmenes médicos en inglés a campos estructurados para su carga en bases de datos o historiales electrónicos.
- Procesamiento en dispositivo con datos sensibles: al ejecutarse en LiteRT-LM, permite extraer información de documentos clínicos en equipos locales sin enviar datos a la nube, lo que encaja con requisitos de privacidad y cumplimiento.
- Construcción de tablas de evidencia: generación de filas normalizadas (intervención, comparador, desenlace, tamaño de muestra) que alimentan tablas comparativas en informes de evaluación de tecnologías sanitarias.
- Pipeline de extracción en entornos con conectividad limitada: uso en hospitales, clínicas rurales o dispositivos边缘 con LiteRT-LM como runtime, sin dependencia de API externa.
- Preprocesado para minería de datos biomédicos: extracción de entidades y relaciones que después se validan con reglas o modelos adicionales en un pipeline de NLP clínico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repositorio ocupa 6,8 GB, lo que sugiere pesos en precisión reducida (probablemente int8 o int4 en formato LiteRT-LM); como referencia, un modelo de ~4.000 millones de parámetros en int8 requiere del orden de 4-5 GB de memoria y en int4 del orden de 2-3 GB, pero estos valores no están confirmados en la ficha.
- GPU recomendadas: no disponibles en la información proporcionada. LiteRT-LM está diseñado para ejecución en dispositivo (móviles, edge TPU, CPU/GPU integradas), no para clústeres de GPU de datacenter.
- Cabe en GPU de consumo: previsiblemente sí en GPUs con 8-16 GB de VRAM si se ejecuta en formatos cuantizados, aunque no hay confirmación oficial en la información disponible.
- Opciones de despliegue: LiteRT-LM (runtime declarado). No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxPICO-LiteRT-LM | No disponible (base ~4B, E4B) | No disponible | Extracción PICO / evidencia médica, on-device | health-ai-developer-foundations | Gated en Hugging Face |
| google/medgemma-2-E4B-it (modelo base) | ~4B (E4B) | No disponible | Modelo médico generalista multimodal | Health AI Developer Foundations | Gated en Hugging Face |
| Otros derivados médicos de Gemma | No disponible | No disponible | Variable | Variable | Variable |

La comparativa se limita al modelo base, ya que no se dispone de información sobre alternativas directas de extracción PICO en formato LiteRT-LM. Frente a google/medgemma-2-E4B-it, ThoxPICO-LiteRT-LM añade el empaquetado LiteRT-LM para ejecución en dispositivo y un enfoque declarado hacia extracción estructurada, pero no publica métricas que permitan comparar su rendimiento con el modelo base.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar las condiciones de Hugging Face; no es de descarga libre.
- Licencia health-ai-developer-foundations: impone condiciones específicas para uso comercial y clínico; es obligatorio revisar los términos antes de desplegar en producción sanitaria.
- Idioma: solo inglés; no se declara soporte para castellano ni otras lenguas, lo que limita su uso en entornos hispanohablantes sin traducción previa.
- Riesgo de alucinación: como todo modelo generativo médico, puede producir extracciones incorrectas o inventar componentes PICO; se recomienda validación humana en flujos clínicos y de revisión sistemática.
- Sesgos: no se documentan análisis de sesgo en la información disponible; los modelos médicos entrenados principalmente con literatura en inglés pueden infrarrepresentar poblaciones y contextos no anglosajones.
- Falta de documentación técnica: no hay model card detallada con datos de entrenamiento, evaluación ni límites de contexto, lo que dificulta la reproducibilidad.
- Sin benchmarks publicados: no es posible verificar la calidad de la extracción estructurada frente a alternativas.
- Contexto desconocido: no se indica la ventana máxima, por lo que no se puede garantizar el procesamiento de documentos largos sin truncado.
- Runtime específico: depende de LiteRT-LM; la integración con otros ecosistemas (vLLM, TGI) no está documentada.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxPICO-LiteRT-LM
- Modelo base: https://huggingface.co/google/medgemma-2-E4B-it
- LiteRT-LM (runtime): no disponible en la información proporcionada
- Paper, blog o demo: no disponible en la información proporcionada
