# stanfordnlp/stanza-ota

## Resumen

Stanza-ota es el paquete de modelos de procesamiento lingüístico de la suite Stanza (Stanford NLP) para el idioma otomano turco (código ISO `ota`). No es un modelo generativo de lenguaje, sino un conjunto de modelos de etiquetado de tokens y análisis sintáctico orientados a tareas de análisis lingüístico: segmentación de frases y palabras, etiquetado morfosintáctico (POS), lematización, análisis de dependencias y reconocimiento de entidades nombradas (NER).

El modelo se publica bajo licencia Apache 2.0, con un repositorio de 2,1 GB que empaqueta los distintos componentes del pipeline de Stanza para `ota`, en la versión 1.16.0 del proyecto. La pipeline declarada en Hugging Face es `token-classification` y la librería asociada es `stanza`.

Su relevancia radica en que el otomano turco es un idioma histórico con escasos recursos NLP de calidad; este paquete permite procesar textos otomanos con un pipeline unificado y reproducible dentro del ecosistema Stanza, sin necesidad de modelos propietarios ni de entrenamiento propio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelos neuronales de Stanza para tokenización, POS, lematización, dependencias y NER) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Otomano turco (`ota`) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (repositorio Stanza de 2,1 GB, gestionado por la librería `stanza`) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna ni el proceso de entrenamiento. Stanza, en su documentación general, describe una colección de herramientas para el análisis lingüístico de múltiples idiomas que cubre desde texto bruto hasta análisis sintáctico y reconocimiento de entidades, con modelos de última generación para los idiomas soportados. Este repositorio corresponde a la versión 1.16.0 del proyecto y fue generado automáticamente mediante el script `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del corpus otomano utilizado, ni sobre el uso de técnicas de ajuste como RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas para este paquete.

## Capacidades

- Análisis lingüístico completo de texto en otomano turco mediante el pipeline de Stanza: segmentación de frases y palabras, etiquetado POS, lematización, análisis de dependencias y NER.
- Etiquetado de tokens (`token-classification`) como tarea principal declarada.
- Procesamiento de texto bruto a representaciones lingüísticas estructuradas.
- Capacidades multilingües: limitadas al idioma `ota` en este repositorio concreto (Stanza en su conjunto soporta muchos idiomas, pero este paquete solo cubre otomano).
- No es un modelo generativo: no produce texto libre, no razona, no genera código ni matemáticas.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo de pensamiento (etiquetas think): no disponible.

## Casos de uso

- Digitalización y análisis de archivos históricos otomanos: el pipeline permite segmentar, etiquetar y analizar sintácticamente transcripciones de documentos otomanos, facilitando la indexación y búsqueda estructurada en corpus históricos.
- Investigación filológica y lingüística histórica: investigadores pueden obtener anotaciones POS, lemas y dependencias de forma automática para estudiar la evolución del turco otomano y comparar construcciones a lo largo del tiempo.
- Construcción de corpus anotados: el modelo sirve como anotador automático para generar datasets etiquetados de otomano que alimenten estudios posteriores o entrenamiento de otros modelos.
- Reconocimiento de entidades nombradas en textos históricos: extracción de nombres de personas, lugares y organizaciones en documentos otomanos para bases de datos prosopográficas o geográficas.
- Preservación digital y acceso público: instituciones culturales pueden procesar colecciones otomanas para ofrecer búsqueda y navegación basada en anotaciones lingüísticas.
- Integración en plataformas de humanidades digitales: el paquete se integra en flujos de trabajo existentes de Stanza, permitiendo añadir otomano a pipelines de análisis ya desplegados para otros idiomas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el repositorio ocupa 2,1 GB en disco, lo que da una cota superior aproximada del espacio en memoria necesario para cargar los componentes.
- GPU recomendadas: no disponible. Los modelos de Stanza suelen ejecutarse tanto en CPU como en GPU; no se especifican modelos concretos.
- Cabe en GPU de consumo: no disponible de forma explícita; por el tamaño del paquete (2,1 GB) es plausible su ejecución en GPUs de consumo, pero no se confirma en la documentación.
- Opciones de despliegue: librería `stanza` (Python), con integración en Hugging Face. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Idioma | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| stanfordnlp/stanza-ota | Otomano (`ota`) | Pipeline lingüístico (token-classification, POS, dependencias, NER) | Apache 2.0 | Hugging Face, librería Stanza |
| Otros paquetes Stanza por idioma (p. ej. turco moderno) | Turco moderno (`tr`) | Pipeline lingüístico equivalente | Apache 2.0 | Hugging Face, librería Stanza |
| Modelos NER multilingües genéricos | Multilingüe | NER | Variable | Variable |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Idiomas soportados: exclusivamente otomano turco (`ota`); no debe esperarse buen rendimiento en turco moderno ni en otros idiomas.
- No es un modelo generativo: no puede usarse para generación de texto, razonamiento, código ni matemáticas.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no aplica en el sentido generativo, pero las anotaciones automáticas pueden contener errores, especialmente en textos históricos con ortografía variable.
- Limitaciones de contexto: no disponible; el modelo opera sobre segmentos de texto, no sobre ventanas largas documentadas.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; no se documentan restricciones adicionales.
- Caveat para producción: el repositorio se actualiza automáticamente (última actualización 2026-12-20); conviene fijar la versión 1.16.0 para reproducibilidad. El modelo está pensado para investigación lingüística; su uso en producción debe validarse con datos propios del dominio otomano.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-ota
- Web de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de modelos para Hugging Face: https://github.com/stanfordnlp/huggingface-models
