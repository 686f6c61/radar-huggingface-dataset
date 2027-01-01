# turkerberkdonmez/TUSGPT-Decide-GGUF

## Resumen

TUSGPT-Decide-GGUF es un modelo especializado en codificación clínica ICD-10 para turco, publicado por el usuario turkerberkdonmez y construido sobre el modelo base BILGEM-AI/Bilge-embedding-1B. Su tarea principal es leer una descripción clínica en turco (anamnesis, exploración, pruebas) y devolver una lista ordenada de cinco candidatos ICD-10 con sus nombres en turco. Está distribuido en formato GGUF para su uso local con llama.cpp, sin conexión a internet.

El modelo se entrenó con 165.072 casos clínicos sintéticos en turco, seleccionados de un archivo de 315.980 casos generados para el proyecto: 16 ejemplos de entrenamiento por cada uno de los 8.933 códigos de diagnóstico y 1.384 códigos de lesión. El entrenamiento consistió en aprender a ordenar el código de referencia en primera posición, seguido de cuatro alternativas seleccionadas con un reranker. Los metadatos del Hub indican 7.349.472.032 parámetros totales y un tamaño de repositorio de 42,9 GB.

Su relevancia radica en cubrir una necesidad muy concreta: asignación asistida de códigos ICD-10 en turco ejecutada íntegramente en local, con privacidad de datos clínicos, y con un formato de salida orientado a ranking de candidatos en lugar de generación libre de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: BILGEM-AI/Bilge-embedding-1B) |
| Parametros totales | 7.349.472.032 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (el repo incluye cuantizaciones; se cita Q4_K_M en los ejemplos de la model card) |
| Idiomas soportados | turco (tr) |
| Licencia | bilge-community-1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (para llama.cpp) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo. Se indica que está construido sobre BILGEM-AI/Bilge-embedding-1B, un modelo de la familia Bilge, y que se distribuye como GGUF para ejecución con llama.cpp. Los metadatos del Hub informan de 7.349.472.032 parámetros de pesos completos, aunque no se especifica si el modelo base es un transformer denso, un MoE o una variante híbrida.

El entrenamiento se realizó con 165.072 casos clínicos sintéticos en turco extraídos de un archivo de 315.980 casos generados para el proyecto. Se seleccionaron 16 ejemplos de entrenamiento por cada uno de los 8.933 códigos de diagnóstico y 1.384 códigos de lesión, presentando el mismo código en distintos formatos (relato del paciente o familiar, historia clínica detallada). La tarea de aprendizaje fue de ranking: en cada caso, el código de referencia se colocó en primera posición y se añadieron cuatro alternativas seleccionadas con un reranker. No se menciona el uso de RLHF, DPO ni datos de entrenamiento adicionales.

## Capacidades

- Clasificación y ranking de códigos ICD-10 a partir de texto clínico en turco.
- Devuelve cinco candidatos ICD-10 con sus nombres en turco, ordenados por relevancia.
- Acepta comandos en el prompt para ajustar el número de candidatos: anteponer `/10` y un espacio al caso cambia el número de resultados.
- Soporte de morfología oncológica mediante el catálogo local SKRS en la aplicación de escritorio (añade códigos de morfología como `M9762/3`).
- Ejecución local y sin conexión con llama.cpp; la aplicación de escritorio no envía los datos a servidores.
- Interfaz conversacional (tag "conversational") y compatibilidad con endpoints.
- Capacidades multilingües: únicamente turco.

## Casos de uso

- Asignación asistida de códigos ICD-10 en consulta: el clínico introduce la anamnesis y los hallazgos en turco y el modelo devuelve los cinco candidatos más probables, lo que acelera la codificación manual y reduce errores de transcripción.
- Codificación en entornos con requisitos de privacidad: al ejecutarse en local con llama.cpp y no enviar datos a servidores, es adecuado para hospitales o consultas que no pueden externalizar información clínica.
- Investigación clínica y epidemiológica: permite codificar grandes volúmenes de historias clínicas sintéticas o anonimizadas para construir cohortes por diagnóstico.
- Formación y evaluación de codificadores: sirve como referencia para comparar las codificaciones manuales de estudiantes o profesionales con los candidatos del modelo.
- Integración en pipelines de facturación y reembolso: los candidatos ICD-10 pueden alimentar sistemas de gestión que requieran códigos estandarizados, con revisión humana posterior.
- Aplicación de escritorio para uso offline: el proyecto ofrece una app de escritorio (GitHub releases) que abre el archivo GGUF y mantiene los casos y resultados en el dispositivo.
- Procesamiento por lotes vía API local: la model card menciona una API local, lo que permite automatizar la codificación de conjuntos de casos desde scripts.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye ejemplos cualitativos de resultados (tres casos ficticios ejecutados con Q4_K_M en CPU, con listas de candidatos como C88.1, M9762/3, C88.3, R60, etc.), pero no tablas comparativas con métricas cuantitativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 7.349.472.032 parámetros, las cuantizaciones GGUF típicas (Q4_K_M, Q5_K_M, Q8_0) ocuparían aproximadamente entre 4 y 8 GB, aunque el dato exacto no figura en la información proporcionada.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible de forma explícita; la model card indica que los ejemplos se ejecutaron en la CPU del equipo, lo que sugiere viabilidad en CPU.
- Opciones de despliegue: llama.cpp (mencionado explícitamente), aplicación de escritorio del proyecto, API local del proyecto, demos en Hugging Face Spaces (TUSGPT-Decide-GGUF-Demo y TUSGPT-Labs/TUSGPT-Decide).
- Latencia y throughput: no disponible. La model card advierte de que la primera respuesta del demo puede tardar.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card menciona un modelo relacionado, TUSGPT-Decide-Reranker, y el modelo base BILGEM-AI/Bilge-embedding-1B, pero no ofrece comparativas de rendimiento.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TUSGPT-Decide-GGUF | 7.349.472.032 | no disponible | no disponible | bilge-community-1.0 | Hugging Face (GGUF) |
| TUSGPT-Decide-Reranker | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| BILGEM-AI/Bilge-embedding-1B | no disponible | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente con datos sintéticos en turco; su comportamiento con casos reales o en otros idiomas no está documentado.
- La model card advierte de que es un modelo de investigación y que el ranking no indica probabilidad de enfermedad.
- Los demos de Hugging Face envían el texto a servidores; solo deben usarse casos ficticios. La privacidad solo se garantiza en la aplicación de escritorio.
- Riesgo de alucinación: no se documenta, pero al ser un modelo generativo de ranking de códigos, puede producir códigos ICD-10 incorrectos o inapropiados para el caso.
- La licencia bilge-community-1.0 es de tipo "other"; no se detallan en la información disponible las restricciones para uso comercial, por lo que debe revisarse el enlace de licencia antes de un despliegue en producción.
- La longitud de contexto no está especificada, lo que limita saber cuánto texto clínico puede procesar en una sola pasada.
- No se especifican sesgos conocidos ni limitaciones de idioma más allá del soporte exclusivo de turco.
- El repositorio ocupa 42,9 GB, lo que implica un coste de descarga y almacenamiento considerable si se quieren todas las cuantizaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/turkerberkdonmez/TUSGPT-Decide-GGUF
- Licencia: https://huggingface.co/turkerberkdonmez/TUSGPT-Decide-GGUF/blob/main/LICENSE
- Demo GGUF: https://huggingface.co/spaces/turkerberkdonmez/TUSGPT-Decide-GGUF-Demo
- Comparador de modelos: https://huggingface.co/spaces/TUSGPT-Labs/TUSGPT-Decide
- Aplicación de escritorio (GitHub releases): https://github.com/turkerbdonmez/TUSGPT-Decide/releases/latest
- Reranker: https://huggingface.co/turkerberkdonmez/TUSGPT-Decide-Reranker
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Licencia Bilge: https://bilge.gov.tr/license
- Clasificación ICD para oncología (OMS): https://www.who.int/standards/classifications/other-classifications/international-classification-of-diseases-for-oncology/
