# NhanSoHocCode/mdeberta-v3-jd-ner-4labels

## Resumen

`mdeberta-v3-jd-ner-4labels` es un modelo de clasificación de tokens (reconocimiento de entidades nombradas, NER) desarrollado por el usuario NhanSoHocCode a partir del checkpoint base `microsoft/mdeberta-v3-base`. Está especializado en la extracción de entidades de descripciones de puestos de trabajo (job descriptions, JD) del sector TI en vietnamita, con etiquetas para habilidades duras (`HARD_SKILL`), habilidades blandas (`SOFT_SKILL`), educación (`EDUCATION`) y titulación o especialidad (`MAJOR`).

El modelo emplea la arquitectura DeBERTa-v2 en su variante multilingüe base, con 278.225.673 parámetros y pesos en formato safetensors. El repositorio ocupa 1,1 GB. Su relevancia práctica reside en que cubre una tarea muy concreta (extracción estructurada de requisitos en ofertas de empleo tecnológicas) con métricas publicadas de validación y test, lo que permite evaluar su viabilidad en pipelines de reclutamiento o análisis de mercado laboral.

Se trata de un modelo recién publicado (creado el 17 de diciembre de 2026), sin descargas ni likes registrados en el Hub, por lo que su adopción y soporte comunitario son todavía inexistentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v2 (mDeBERTa-v3 Base) |
| Parametros totales | 278.225.673 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el checkpoint base mDeBERTa-v3-base admite hasta 512 tokens, dato no confirmado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | vietnamita (vi), inglés (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre `microsoft/mdeberta-v3-base`, un transformer encoder de la familia DeBERTa-v2 con mecanismo de atención desenredada (disentangled attention) y embeddings de posición relativa. Sobre ese checkpoint se ha realizado un ajuste fino para la tarea de clasificación de tokens con cuatro etiquetas de entidad: `HARD_SKILL`, `SOFT_SKILL`, `EDUCATION` y `MAJOR`, orientadas a descripciones de puestos de trabajo del sector TI en vietnamita.

La model card indica que el mejor epoch de validación fue el 10.5, lo que sugiere un entrenamiento con evaluación intermedia o checkpoints frecuentes. No se proporcionan detalles sobre el número de tokens de entrenamiento, la composición del dataset, el uso de técnicas de regularización, ni si hubo etapas de ajuste adicionales (RLHF, DPO u otras). Tampoco se documenta ninguna innovación técnica más allá del ajuste fino estándar del encoder.

## Capacidades

- Clasificación de tokens para reconocimiento de entidades nombradas en descripciones de puestos de trabajo.
- Extracción de cuatro tipos de entidad: habilidades duras (`HARD_SKILL`), habilidades blandas (`SOFT_SKILL`), educación (`EDUCATION`) y titulación o especialidad (`MAJOR`).
- Procesamiento de texto en vietnamita e inglés (según los idiomas declarados en la model card y los tags del Hub).
- Integración con el pipeline `token-classification` de Hugging Face Transformers.
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo de pensamiento.
- No se documenta generación de texto: es un modelo exclusivamente de clasificación de tokens.

## Casos de uso

- Extracción estructurada de requisitos en ofertas de empleo TI: el modelo puede procesar el texto de una job description en vietnamita y devolver las entidades etiquetadas (`HARD_SKILL`, `SOFT_SKILL`, `EDUCATION`, `MAJOR`), lo que permite convertir texto libre en campos estructurados para bases de datos de reclutamiento.
- Indexación y búsqueda semántica de vacantes: al extraer habilidades y requisitos como entidades, se pueden construir índices facetados que permitan filtrar ofertas por tecnología, nivel educativo o especialidad.
- Análisis de mercado laboral: agregando las entidades extraídas de miles de ofertas se pueden cuantificar tendencias de demanda de habilidades duras y blandas por región o sector.
- Sistemas de recomendación de empleo: las entidades extraídas de la descripción del puesto se pueden comparar con el perfil del candidato para calcular afinidad entre oferta y demanda.
- Automatización de pipelines de RRHH: el modelo puede alimentar procesos de cribado previo que clasifiquen candidaturas según los requisitos educativos y de especialidad detectados en la oferta.
- Enriquecimiento de datasets de recruiting: permite anotar automáticamente corpus de ofertas de empleo para entrenar o evaluar otros modelos de matching o ranking.
- Normalización de taxonomías de habilidades: las entidades `HARD_SKILL` y `SOFT_SKILL` extraídas pueden mapearse a taxonomías internas de la empresa para estandarizar descripciones de puestos.

## Benchmarks y rendimiento

| Conjunto | Metrica | Valor |
|---|---|---|
| Validacion | Micro-F1 | 0.7811 |
| Validacion | Macro-F1 | 0.7836 |
| Validacion | Best epoch | 10.5 |
| Test | Micro-F1 | 0.7897 |
| Test | Macro-F1 | 0.8039 |
| Test | F1 `HARD_SKILL` | 0.8084 |
| Test | F1 `SOFT_SKILL` | 0.6502 |
| Test | F1 `EDUCATION` | 0.8627 |
| Test | F1 `MAJOR` | 0.8941 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible. Los datos anteriores son métricas propias del autor sobre sus conjuntos de validación y test, sin que se documente el tamaño ni la procedencia de dichos conjuntos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 278 millones de parámetros en precisión completa (fp32) se requerirían aproximadamente 1,1 GB solo para pesos; en fp16 o bf16, alrededor de 0,55 GB, más el overhead de activaciones y del tokenizador.
- GPU recomendadas: no documentadas por el autor. Por tamaño, el modelo es viable en GPUs de consumo como RTX 3060, RTX 4070 o RTX 4090, así como en GPUs de datacenter (A100, H100) para despliegues por lotes.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con al menos 2-4 GB de VRAM libre, aunque el dato no está confirmado en la documentación.
- Opciones de despliegue: al ser un modelo de `token-classification` basado en Transformers, es compatible con el pipeline de Hugging Face; no se documentan integraciones específicas con vLLM, llama.cpp, Ollama ni TGI (estas herramientas están orientadas a modelos generativos y no aplican directamente a un encoder de clasificación).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia estructural, el checkpoint base `microsoft/mdeberta-v3-base` comparte arquitectura y número de parámetros (278 millones), pero no está ajustado a la tarea de NER de job descriptions. No se han identificado en la información disponible otros modelos de NER específicos para descripciones de puestos TI en vietnamita con los que comparar métricas, contexto o licencia.

## Limitaciones y advertencias

- Licencia no disponible: no se especifica la licencia del modelo, lo que impide determinar si su uso comercial está permitido. Es un riesgo relevante para producción.
- Rendimiento desigual por entidad: la F1 de `SOFT_SKILL` en test es 0.6502, notablemente inferior a la de `MAJOR` (0.8941) o `EDUCATION` (0.8627), lo que sugiere dificultades para detectar habilidades blandas.
- Sin documentación del dataset: no se describe el tamaño, la composición ni la procedencia de los datos de entrenamiento, validación o test, lo que limita la evaluación de sesgos y de generalización.
- Dominio muy restringido: el modelo está ajustado a descripciones de puestos TI en vietnamita; su uso fuera de ese dominio o en otros idiomas no está garantizado aunque los tags declaren inglés.
- Riesgo de alucinación de entidades: como todo modelo de NER, puede etiquetar incorrectamente fragmentos de texto como entidades o dejar entidades sin detectar, especialmente en textos con formatos atípicos.
- Longitud de contexto no confirmada: aunque el checkpoint base admite hasta 512 tokens, la model card no lo especifica; textos más largos requerirán truncado o segmentación.
- Sin adopción ni soporte comunitario: el repositorio tiene 0 descargas y 0 likes, y fue creado recientemente, por lo que no hay evidencia de uso en producción ni mantenimiento continuado.
- No apto para tareas generativas: al ser un encoder de clasificación de tokens, no puede generar texto, mantener conversaciones ni ejecutar agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NhanSoHocCode/mdeberta-v3-jd-ner-4labels
- Checkpoint base: https://huggingface.co/microsoft/mdeberta-v3-base
