# Swisscoding-Technologies/pii-IT-name-filter-149M

## Resumen

Swisscoding Name Filter (modelo italiano `pii-IT-name-filter-149M`) es un clasificador de tokens basado en ModernBERT-base, desarrollado por Swisscoding Technologies, especializado en la detección de nombres personales en textos en italiano. Forma parte de una familia de modelos monolingües (EN, DE, FR, IT) y multilingüe, todos derivados de `answerdotai/ModernBERT-base` y afinados para una única tarea: identificar entidades de tipo nombre de persona con fines de anonimización y protección de datos.

El modelo resuelve un problema concreto de cumplimiento normativo y privacidad: la desidentificación de documentos clínicos, historiales médicos y textos sensibles donde los nombres de pacientes y profesionales deben enmascararse antes de su tratamiento o publicación. Al estar especializado exclusivamente en nombres (en lugar de cubrir todas las categorías PII), concentra su capacidad en una tarea acotada, lo que según la documentación del autor permite maximizar la precisión en ese dominio.

Con 149,6 millones de parámetros, licencia Apache 2.0 y formato safetensors compatible con la librería `transformers`, es un modelo ligero y desplegable en hardware modesto, orientado a pipelines de preprocesado y anonimización en entornos sanitarios y de investigación con datos personales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer con atención de contexto largo) |
| Parametros totales | 149.606.402 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ModernBERT-base soporta hasta 8.192 tokens; no confirmado en la ficha) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización no documentada por el autor) |
| Idiomas soportados | italiano (`it`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino (fine-tuning) de `answerdotai/ModernBERT-base`, un encoder transformer de la familia ModernBERT diseñado para clasificación de tokens y tareas de comprensión con soporte de contexto largo. La cabeza de clasificación produce etiquetas a nivel de token para la tarea de named entity recognition (NER), concretamente para la categoría de nombres de persona. El pipeline declarado en el Hub es `token-classification`.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (poco habituales en modelos encoder de clasificación). La model card menciona evaluación sobre MultiGraSCCo (corpus clínico multilingüe derivado de un corpus alemán anonimizado manualmente, preparado por TU Berlin y DFKI) y sobre Nemotron PII (dataset sintético de NVIDIA con 100.000 registros de test), pero no describe el proceso de entrenamiento ni los datos utilizados para el ajuste fino.

## Capacidades

- Detección de nombres personales (named entity recognition) en texto en italiano a nivel de token.
- Clasificación de tokens mediante pipeline `token-classification` de `transformers`.
- Orientado a desidentificación y anonimización de documentos (PII / de-identification).
- Casos de uso clínicos y médicos: la model card incluye un ejemplo con texto clínico en italiano ("La paziente Alice Rossi è stata inviata dal Dr Marco Weber per un controllo").
- Compatible con endpoints de inferencia del Hub (`endpoints_compatible`).
- No dispone de generación de texto, razonamiento, código, visión, tool calling ni capacidades de agente: es un modelo discriminativo de clasificación.

## Casos de uso

- Anonimización de historiales clínicos: el modelo etiqueta nombres de pacientes y profesionales en informes médicos en italiano para sustituirlos por marcadores antes de compartir los documentos con investigadores o publicarlos en repositorios abiertos.
- Cumplimiento del RGPD en entornos sanitarios: integrado en un pipeline de preprocesado, permite enmascarar nombres personales en bases de datos clínicas antes de su tratamiento analítico o de su exportación a terceros.
- Preparación de corpus de investigación: los equipos que construyen datasets clínicos o lingüísticos en italiano pueden aplicar el modelo para eliminar nombres identificativos y reducir el riesgo de reidentificación.
- Filtrado previo en sistemas de gestión documental: en un DMS hospitalario, el clasificador puede marcar automáticamente documentos que contienen nombres antes de que se indexen o se envíen a sistemas externos.
- Auditoría de privacidad: ejecutado sobre muestras de texto ya procesado, sirve para verificar que las herramientas de anonimización existentes no han dejado nombres sin enmascarar.
- Preprocesado para entrenamiento de modelos: antes de usar textos clínicos o legales en italiano para entrenar otros modelos, el filtro elimina nombres personales y reduce la exposición de datos sensibles.
- Enmascarado en formularios y correos: en aplicaciones de atención al paciente, puede detectar nombres en comunicaciones de texto libre para aplicar políticas de privacidad antes del almacenamiento.

## Benchmarks y rendimiento

La model card incluye resultados de evaluación sobre MultiGraSCCo (63 textos clínicos por idioma) y sobre Nemotron PII (100.000 registros de test). Para el modelo italiano `pii-IT-name-filter-149M` no se muestran cifras específicas en la información disponible; los resultados publicados corresponden al modelo multilingüe `pii-name-filter-149M` y al inglés `pii-EN-name-filter-149M`.

| Modelo | Conjunto | Precision | Recall | F1 |
|---|---|---|---|---|
| `pii-name-filter-149M` (multilingüe) | MultiGraSCCo multilingüe | 97,92 | 98,76 | 98,34 |
| `OpenMed/OpenMed-PII-SuperClinical-Large-434M-v1` | MultiGraSCCo multilingüe | 93,85 | 84,36 | 88,85 |
| `openai/privacy-filter` | MultiGraSCCo multilingüe | 79,47 | 71,19 | 75,10 |
| `pii-EN-name-filter-149M` | MultiGraSCCo inglés | 100,00 | 99,72 | 99,86 |
| `pii-name-filter-149M` (multilingüe) | MultiGraSCCo inglés | 100,00 | 99,16 | 99,58 |

No se han publicado en la información disponible resultados específicos del modelo italiano ni resultados sobre Nemotron PII desglosados por modelo.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,6 GB de pesos (149,6 M de parámetros), más overhead de activaciones y tokenizador; en la práctica cabe holgadamente en cualquier GPU con 2 GB o más.
- En fp16/bf16: alrededor de 0,3 GB de pesos; cuantización a int8 o int4 no está documentada por el autor, pero reduciría aún más el consumo.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) es más que suficiente; también funciona en CPU para volúmenes moderados.
- Despliegue: compatible con `transformers` (pipeline `token-classification`), y con servidores de inferencia estándar como TGI o vLLM; no se documentan integraciones específicas con llama.cpp u Ollama (el formato es safetensors, no GGUF).
- Latencia y throughput: no disponibles en la información proporcionada; al tratarse de un encoder de 149 M de parámetros, se espera un throughput alto en GPU y aceptable en CPU para lotes pequeños, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Idioma | Contexto | F1 (MultiGraSCCo multilingüe) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `pii-IT-name-filter-149M` | 149,6 M | Italiano | no disponible | no disponible (específico IT) | Apache 2.0 | Hugging Face |
| `pii-name-filter-149M` (multilingüe) | 149,6 M | Multilingüe (DE, FR, IT, EN) | no disponible | 98,34 | Apache 2.0 | Hugging Face |
| `OpenMed/OpenMed-PII-SuperClinical-Large-434M-v1` | 434 M | Multilingüe | no disponible | 88,85 | no disponible | Hugging Face |
| `openai/privacy-filter` | no disponible | Multilingüe | no disponible | 75,10 | no disponible | no disponible |

La comparativa se basa en los datos de la model card; el modelo italiano no tiene cifras propias publicadas en la información disponible, por lo que la comparación directa con alternativas específicas para italiano no es posible.

## Limitaciones y advertencias

- Especialización estrecha: el modelo solo detecta nombres personales; no cubre otras categorías PII (direcciones, teléfonos, identificadores, fechas) que sí suelen abordar los modelos generalistas de privacidad.
- Idioma único: está entrenado y evaluado para italiano; su uso en otros idiomas no está respaldado por la documentación.
- Riesgo de falsos negativos y positivos: como todo NER, puede fallar en nombres poco frecuentes, transliteraciones, abreviaturas o nombres integrados en estructuras gramaticales atípicas; la model card no publica métricas específicas para italiano.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea de tokens que podrían ser nombres o no serlo según el contexto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios; no hay restricciones adicionales documentadas.
- Caveat para producción: al ser un modelo de 149 M con 49 descargas y 0 likes en el Hub, su adopción y validación externa son limitadas; conviene validarlo con datos propios antes de usarlo en pipelines críticos de cumplimiento normativo.
- No se documentan sesgos específicos ni evaluaciones de robustez ante adversarial examples o variaciones ortográficas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Swisscoding-Technologies/pii-IT-name-filter-149M
- Modelo multilingüe: https://huggingface.co/Swisscoding-Technologies/pii-name-filter-149M
- Modelo inglés: https://huggingface.co/Swisscoding-Technologies/pii-EN-name-filter-149M
- Modelo alemán: https://huggingface.co/Swisscoding-Technologies/pii-DE-name-filter-149M
- Modelo francés: https://huggingface.co/Swisscoding-Technologies/pii-FR-name-filter-149M
- Modelo base: https://huggingface.co/answerdotai/ModernBERT-base
- Repositorio del proyecto: https://github.com/swisscoding-labs/swisscoding-name-filter/
- Web de Swisscoding Technologies: https://www.swisscoding.com/technologies/
- Dataset Nemotron PII: https://huggingface.co/datasets/nvidia/Nemotron-PII
- MultiGraSCCo (DOI): https://doi.org/10.5281/zenodo.18847835
