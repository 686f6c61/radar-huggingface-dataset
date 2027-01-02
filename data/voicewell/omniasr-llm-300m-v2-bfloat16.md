# voicewell/omniasr-llm-300m-v2-bfloat16

## Resumen

OmniASR-LLM-300M-v2 (bfloat16) es un modelo de reconocimiento automático del habla (ASR) multilingüe de tipo omni, publicado por el usuario voicewell en Hugging Face como una versión cuantizada a bfloat16 del modelo base hf-audio/omniasr-llm-300m-v2. Pertenece a la familia OmniASR del proyecto Omnilingual ASR y se distribuye como un checkpoint compatible con la librería transformers bajo la etiqueta de pipeline automatic-speech-recognition.

Resuelve la transcripción de voz en una cobertura masiva de idiomas: la model card lista más de 1.000 códigos ISO 639-3, desde idiomas mayoritarios como inglés (eng), español (spa), francés (fra) o chino mandarín (cmn) hasta lenguas con muy pocos recursos como el abkhazo (abk), el azerí (aze) o el zulú (zul). Su tamaño reducido lo hace atractivo para despliegues con recursos limitados y para flujos multilingües que no pueden mantener un modelo distinto por idioma.

El modelo se apoya en el dataset facebook/omnilingual-asr-corpus y en el artículo arXiv 2511.09690. El nombre indica 300M de parámetros en la configuración nominal, aunque los metadatos del Hub reportan 1.638.453.760 parámetros en los pesos almacenados y un tamaño de repositorio de 3,3 GB, lo que sugiere que la cifra de 300M corresponde a la nomenclatura del checkpoint y no al total real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta omniasr / omnilingual-asr; no se detalla en la información) |
| Parametros totales | 1.638.453.760 (según metadatos del Hub); el nombre del modelo indica 300M |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat16 (este checkpoint); existen otros formatos derivados del modelo base segun las etiquetas |
| Idiomas soportados | Más de 1.000 códigos ISO 639-3 (lista extensa en la model card; incluye spa, eng, fra, deu, cmn, arb, hin y muchas lenguas de bajos recursos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

No se dispone en la información proporcionada de una descripción detallada de la arquitectura interna. Por las etiquetas y el nombre del proyecto ("omniasr", "omnilingual-asr", sufijo "-llm-"), se trata de un modelo ASR de familia omni/omnilingual con un componente tipo LLM en su diseño, pero no se confirma ni el tipo exacto de backbone (transformer, híbrido, etc.) ni las capas o mecanismos de atención concretos.

En cuanto al entrenamiento, la model card asocia el modelo al corpus facebook/omnilingual-asr-corpus y al artículo arXiv 2511.09690. No se detallan en la información disponible el número de tokens, la composición exacta del dataset, el uso de RLHF/DPO ni innovaciones técnicas específicas como decodificación especulativa o atención lineal. El checkpoint aquí descrito es una conversión a bfloat16 del modelo base hf-audio/omniasr-llm-300m-v2.

## Capacidades

- Reconocimiento automático del habla (transcripción de voz a texto) multilingüe, con más de 1.000 códigos de idioma listados.
- Cobertura de idiomas de altos recursos (inglés, español, francés, alemán, mandarín, árabe, hindi) y de bajos recursos (por ejemplo abkhazo, zulú, yoruba).
- Integración directa con el ecosistema transformers (pipeline automatic-speech-recognition).
- Compatible con endpoints (etiqueta endpoints_compatible en el Hub).
- Soporte multilingüe amplio que permite usar un único modelo para múltiples idiomas sin cambiarlo.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio más allá de ASR, o modo de razonamiento extendido.

## Casos de uso

- Transcripción multilingüe en centros de contacto: el modelo cubre más de 1.000 idiomas con un solo checkpoint, lo que simplifica el escalado a mercados con lenguas minoritarias y reduce el coste de mantener modelos separados por idioma.
- Subtitulado y accesibilidad en vídeo: para contenidos con audio en varias lenguas, se alimenta el audio al pipeline ASR y se generan subtítulos; el tamaño reducido permite desplegarlo en infraestructura modesta.
- Gestión de reuniones y actas multiparte: la transcripción de audio de reuniones en varios idiomas evita la dependencia de servicios en la nube y facilita el cumplimiento de privacidad al ejecutarse en local.
- Investigación lingüística y preservación de lenguas: al cubrir lenguas con pocos recursos, es útil para proyectos de documentación y transcripción de grabaciones de campo.
- Asistentes de voz en local para dispositivos con recursos limitados: su tamaño y formato bfloat16 permiten ejecutar la transcripción en GPU de consumo o en entornos embebidos con cuantización adicional.
- Filtrado de contenido y moderación por audio: transcripción previa para análisis de contenido en plataformas con usuarios de múltiples idiomas.
- Preprocesado para búsqueda por voz o indexación de archivos de audio: convertir grabaciones a texto indexable en un pipeline ETL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- La información disponible no proporciona mediciones específicas de VRAM, latencia o throughput para este checkpoint.
- Por el tamaño del repositorio (3,3 GB) y el formato bfloat16, es probable que el despliegue en GPU requiera del orden de varios gigabytes de VRAM, pero no hay datos oficiales para confirmarlo.
- No se especifican GPU recomendadas (A100, H100, RTX 4090, etc.) en la información proporcionada.
- Compatible con transformers; el soporte en otros motores (vLLM, llama.cpp, Ollama, TGI) no está documentado en la información disponible.
- La etiqueta endpoints_compatible indica que puede desplegarse mediante los endpoints gestionados de Hugging Face.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos comparativos con otros modelos omni ASR (parámetros, contexto, benchmarks o licencias de alternativas). Se indica, por tanto:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| voicewell/omniasr-llm-300m-v2-bfloat16 | 1.638.453.760 (metadatos Hub); nombre indica 300M | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Alternativas omni ASR | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo en la información disponible; al ser un modelo de más de 1.000 idiomas, la calidad por idioma puede variar de forma notable y no está cuantificada.
- Riesgo de alucinación en transcripciones: sin datos de benchmarks ni de tasas de error por idioma, la fiabilidad en lenguas de bajos recursos no está verificada.
- No se especifica longitud de contexto ni la duración máxima de audio admisible; conviene validar con fragmentos reales antes de producción.
- El modelo es de transcripción (ASR), no de generación de texto general; no se le deben atribuir capacidades de razonamiento, código o agentes.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la model card original del modelo base hf-audio/omniasr-llm-300m-v2 por si hubiera condiciones adicionales.
- La discrepancia entre el nombre (300M) y los parámetros reportados en el Hub (1.638.453.760) conviene tenerla en cuenta al planificar recursos de memoria.
- No hay resultados de benchmarks publicados en la información disponible, por lo que las afirmaciones de rendimiento deben considerarse no validadas.

## Enlaces

- Hugging Face: https://huggingface.co/voicewell/omniasr-llm-300m-v2-bfloat16
- Modelo base: https://huggingface.co/hf-audio/omniasr-llm-300m-v2
- Dataset: https://huggingface.co/datasets/facebook/omnilingual-asr-corpus
- Artículo: https://arxiv.org/abs/2511.09690
