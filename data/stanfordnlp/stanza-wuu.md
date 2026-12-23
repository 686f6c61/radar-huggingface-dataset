# stanfordnlp/stanza-wuu

## Resumen

Stanza-wuu es el paquete de modelos lingüísticos de la suite Stanza de Stanford NLP para el shanghainés (código ISO `wuu`), una variedad del chino wu hablada en la región de Shanghái. No es un modelo generativo de lenguaje, sino un conjunto de modelos de etiquetado de tokens y análisis sintáctico que cubren el pipeline clásico de procesamiento lingüístico: segmentación de palabras, etiquetado POS, lematización, análisis de dependencias y reconocimiento de entidades nombradas.

Lo desarrolla el grupo Stanford NLP y se distribuye bajo licencia Apache 2.0 con el repositorio en formato nativo de la librería Stanza. La versión empaquetada es la 1.16.0, con un tamaño de repositorio de 0,4 GB, lo que refleja la inclusión de varios modelos neuronales especializados para una lengua de bajos recursos.

Su relevancia radica en que el shanghainés cuenta con muy pocos recursos NLP de calidad; Stanza ofrece un pipeline preentrenado y listo para usar que permite integrar análisis lingüístico del wuu en aplicaciones de investigación y procesamiento de texto sin necesidad de entrenar modelos desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelos neuronales de la suite Stanza (token-classification y parsing); arquitectura interna no detallada en la model card |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | wuu (shanghainés) |
| Licencia | Apache 2.0 |
| Formato de pesos | formato nativo de Stanza (repositorio de 0,4 GB); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura concreta de los modelos incluidos en el paquete. Stanza emplea habitualmente redes neuronales recurrentes y modelos basados en transformers para sus componentes de tokenización, POS, lematización, dependencias y NER, entrenados de forma supervisada sobre treebanks y corpus anotados. Para el shanghainés, los datos de entrenamiento provienen de los recursos anotados disponibles en el proyecto Stanza, aunque la card no especifica el número de tokens, la composición del dataset ni si se aplicaron técnicas de ajuste como RLHF o DPO (no aplicables a este tipo de modelos discriminativos).

No se documentan innovaciones técnicas específicas en la card. El paquete se genera automáticamente mediante el script `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`, lo que indica que es una exportación estandarizada del modelo oficial de Stanza para esta lengua.

## Capacidades

- Segmentación de texto en tokens y palabras para shanghainés.
- Etiquetado de partes de la oración (POS tagging).
- Lematización.
- Análisis de dependencias sintácticas.
- Reconocimiento de entidades nombradas (NER).
- Procesamiento de texto en escritura china para la variedad wuu.
- Integración con la librería Stanza y su pipeline multilingüe.
- No es un modelo generativo: no produce texto libre ni mantiene conversaciones.
- No dispone de tool calling, capacidades de agente ni modo de razonamiento.

## Casos de uso

- Análisis lingüístico de corpus en shanghainés: investigadores pueden procesar textos en wuu para obtener POS, dependencias y entidades, facilitando estudios sociolingüísticos y dialectológicos sobre una variedad con pocos recursos.
- Construcción de treebanks y datasets anotados: el pipeline permite preanotar texto en wuu que luego se revisa manualmente, acelerando la creación de recursos para entrenar otros modelos.
- Normalización y preprocesado en aplicaciones de NLP para dialectos chinos: la segmentación y el etiquetado POS sirven como paso previo a tareas como búsqueda, indexación o clasificación de documentos en wuu.
- Extracción de entidades en documentos históricos o literarios en shanghainés: el componente NER permite identificar personas, lugares y organizaciones en corpus de esta variedad.
- Investigación en procesamiento de lenguas de bajos recursos: el modelo sirve como línea base para comparar enfoques de transferencia desde chino mandarín u otras variedades wu.
- Integración en herramientas educativas o de documentación lingüística: permite mostrar análisis gramatical automático de frases en shanghainés en interfaces de aprendizaje o archivo lingüístico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el repositorio ocupa 0,4 GB, por lo que la inferencia en CPU es viable para uso puntual.
- GPU recomendadas: no se especifican; al tratarse de modelos de tamaño moderado, cualquier GPU consumer reciente (por ejemplo, RTX 3060 o superior) es suficiente, y también funciona en CPU.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con unos pocos GB de VRAM, aunque no hay cifras oficiales.
- Opciones de despliegue: librería Stanza (Python) y su pipeline oficial; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo en formato GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Idioma | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|
| stanfordnlp/stanza-wuu | wuu (shanghainés) | Pipeline lingüístico (token-classification, parsing) | Apache 2.0 | Hugging Face / Stanza |
| stanfordnlp/stanza-zh-hans | chino mandarín simplificado | Pipeline lingüístico | Apache 2.0 | Hugging Face / Stanza |
| spaCy models (multilingüe) | varios | Pipeline lingüístico | MIT / según modelo | GitHub / spaCy |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada. La comparativa se limita a idioma, tipo de tarea, licencia y disponibilidad.

## Limitaciones y advertencias

- No es un modelo generativo: no puede usarse para generación de texto, chat ni razonamiento.
- El rendimiento depende de la calidad y cobertura de los datos anotados disponibles para el shanghainés, una lengua de bajos recursos; es probable que sea inferior al de variedades con más corpus.
- Posibles sesgos derivados de la procedencia de los corpus de entrenamiento (dominio, registro y variante dialectal concreta).
- Riesgo de errores en segmentación y etiquetado en texto ruidoso, informal o con mezcla de códigos.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar las condiciones de los datos de entrenamiento subyacentes si los hubiera.
- La model card no documenta limitaciones específicas ni evaluación de robustez; conviene validar el modelo en el dominio concreto de aplicación antes de usarlo en producción.
- El repositorio se actualiza automáticamente; fijar la versión (v1.16.0) es recomendable para reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-wuu
- Web oficial de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
