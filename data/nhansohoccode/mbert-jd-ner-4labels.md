# NhanSoHocCode/mbert-jd-ner-4labels

## Resumen

`mbert-jd-ner-4labels` es un modelo de reconocimiento de entidades nombradas (NER) para descripciones de puestos de trabajo (job descriptions, JD) del sector de tecnologías de la información en vietnamita, con soporte secundario de inglés. Lo publica el usuario `NhanSoHocCode` en Hugging Face como un checkpoint de tipo `token-classification` afinado sobre `google-bert/bert-base-multilingual-cased` (mBERT), lo que le aporta una base multilingüe con tokenizador cased y 177.269.769 parámetros totales.

El modelo etiqueta cuatro tipos de entidad: `HARD_SKILL`, `SOFT_SKILL`, `EDUCATION` y `MAJOR`. Resuelve el problema de extraer de forma estructurada requisitos y competencias a partir de texto libre de ofertas de empleo, algo útil para sistemas de matching de candidatos, normalización de ofertas y construcción de taxonomías de habilidades. Su relevancia es acotada: se trata de un modelo de nicho, con cero descargas y cero likes en el momento de la consulta, sin licencia declarada y con métricas publicadas únicamente por el autor.

La información disponible es escasa: no hay detalles sobre el dataset de entrenamiento, hiperparámetros, proceso de anotación ni restricciones de uso. Las cifras de rendimiento proceden exclusivamente de la model card y no están verificadas de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base multilingual cased, `google-bert/bert-base-multilingual-cased`) |
| Parametros totales | 177.269.769 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la base mBERT soporta típicamente 512 tokens, no confirmado en la ficha) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Vietnamita (vi) e inglés (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Pipeline | token-classification |
| Tarea | NER con 4 etiquetas: `HARD_SKILL`, `SOFT_SKILL`, `EDUCATION`, `MAJOR` |
| Tamano del repositorio | 0,7 GB |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-multilingual-cased`, un encoder Transformer bidireccional preentrenado de forma multilingüe con vocabulario cased. Sobre ese checkpoint se ha realizado un ajuste fino supervisado para clasificación de tokens (token classification) con cuatro etiquetas de entidad orientadas a ofertas de empleo. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el esquema de anotación (BIO, BIOES u otro), la presencia de entrenamiento con refuerzo o preferencias, ni innovaciones técnicas adicionales.

La model card indica que el mejor checkpoint corresponde a la época 10 (`Best Epoch: 10.0`), lo que sugiere un entrenamiento relativamente corto sobre el conjunto de datos empleado. No se documentan técnicas de decodificación especulativa, atención lineal ni modificaciones arquitectónicas respecto a la base.

## Capacidades

- Extracción de entidades nombradas de tipo `HARD_SKILL` (habilidades técnicas duras) en descripciones de puestos.
- Extracción de `SOFT_SKILL` (competencias transversales).
- Extracción de `EDUCATION` (nivel o titulación académica requerida).
- Extracción de `MAJOR` (especialidad o carrera).
- Clasificación a nivel de token con tokenizador cased, sensible a mayúsculas y minúsculas.
- Cobertura multilingüe limitada a vietnamita e inglés, heredada de mBERT.
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso, modo de pensamiento, visión ni audio.

## Casos de uso

- Matching de candidatos con ofertas: extraer `HARD_SKILL`, `EDUCATION` y `MAJOR` de las descripciones de puesto para construir vectores estructurados y compararlos con los perfiles de los candidatos en un sistema de recomendación de empleo.
- Normalización de ofertas de empleo: convertir texto libre de portales de empleo en registros estructurados (habilidades, formación, especialidad) para alimentar bases de datos o taxonomías internas.
- Búsqueda semántica sobre ofertas: indexar las entidades extraídas como filtros facetados (por ejemplo, filtrar ofertas que requieran una especialidad concreta) en un motor de búsqueda.
- Analítica de mercado laboral: agregar las habilidades duras más demandadas en un conjunto de ofertas vietnamitas para informes de tendencias o estudios de brecha de talento.
- Enriquecimiento de currículos y perfiles: aplicar el modelo a descripciones de candidatos para extraer habilidades y formación y completar perfiles incompletos en un ATS.
- Filtrado previo en pipelines de selección: descartar o priorizar ofertas y candidatos según la presencia de entidades obligatorias antes de un análisis más costoso con un LLM.
- Anotación asistida: preetiquetar corpus de ofertas de empleo para acelerar la revisión humana en la construcción de nuevos datasets de NER.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (no verificados de forma independiente):

| Conjunto | Metrica | Valor |
|---|---|---|
| Validacion | Micro-F1 | 0,7712 |
| Validacion | Macro-F1 | 0,7794 |
| Test | Micro-F1 | 0,7706 |
| Test | Macro-F1 | 0,7876 |
| Test | F1 `HARD_SKILL` | 0,7943 |
| Test | F1 `SOFT_SKILL` | 0,6143 |
| Test | F1 `EDUCATION` | 0,8323 |
| Test | F1 `MAJOR` | 0,9097 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. El rendimiento por entidad muestra una brecha notable: `MAJOR` (0,9097) y `EDUCATION` (0,8323) son las clases mejor resueltas, mientras que `SOFT_SKILL` (0,6143) queda claramente por debajo, lo que sugiere menor cantidad o menor consistencia de ejemplos anotados para esa categoría.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,7 GB para los pesos (177 millones de parámetros), más overhead de activaciones y tokenizador; en la práctica, menos de 2 GB para secuencias cortas.
- En fp16/bf16: alrededor de 0,35 GB de pesos, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060, RTX 4090 o incluso una GPU integrada moderna son suficientes. Para procesamiento por lotes a gran escala, A100 o H100 aportan margen de throughput, aunque el modelo es pequeño y no las aprovecha especialmente.
- Cabe en GPU consumer: sí, en prácticamente todas las disponibles comercialmente.
- Opciones de despliegue: `transformers` (pipeline `token-classification`), servidores de inferencia compatibles con modelos BERT como TorchServe o FastAPI, y exportación a ONNX para ejecución en CPU. No se documenta soporte de llama.cpp ni Ollama, al no ser un modelo generativo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mbert-jd-ner-4labels` | 177,3 M | No disponible | F1 test 0,7706 (micro) según autor | No disponible | Hugging Face (0 descargas) |
| `google-bert/bert-base-multilingual-cased` (base sin ajustar) | 177,9 M | 512 tokens (típico) | No aplica a esta tarea sin ajuste | Apache 2.0 | Hugging Face |
| `xlm-roberta-base` (base sin ajustar) | 278 M | 512 tokens (típico) | No aplica a esta tarea sin ajuste | MIT | Hugging Face |
| `Davlan/bert-base-multilingual-cased-ner-hrl` | 177,9 M | 512 tokens (típico) | NER general (PER, LOC, ORG), no específico de JD | Apache 2.0 | Hugging Face |

La comparativa es aproximada: no se dispone de resultados de benchmarks de modelos alternativos específicos para NER de descripciones de puestos en vietnamita. Los modelos base se incluyen como referencia de arquitectura y licencia, no como alternativas directas de rendimiento en esta tarea.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse sobre ofertas de empleo, puede heredar sesgos de género, edad o nacionalidad presentes en ese tipo de texto.
- Riesgo de alucinación: bajo en sentido estricto, al ser un modelo extractivo de etiquetado de tokens; el riesgo real es de falsos positivos y falsos negativos en la detección de entidades.
- Rendimiento desigual por clase: `SOFT_SKILL` obtiene F1 de 0,6143, notablemente inferior al resto; conviene revisar manualmente o con umbrales esa categoría en producción.
- Limitaciones de idioma: solo vietnamita e inglés según la ficha; no hay evidencia de buen rendimiento en castellano.
- Restricciones de licencia: la licencia no está declarada, por lo que no se puede asumir uso comercial permitido sin contactar con el autor.
- Caveat de producción: el modelo tiene cero descargas y cero likes, sin validación externa; las métricas proceden solo del autor y no se especifica el conjunto de test.
- No se documenta la longitud máxima de secuencia ni el esquema de etiquetado, datos necesarios para integrarlo correctamente en un pipeline.
- El checkpoint se creó y actualizó en diciembre de 2026 según los metadatos del Hub, sin historial de mantenimiento posterior.

## Enlaces

- Hugging Face: https://huggingface.co/NhanSoHocCode/mbert-jd-ner-4labels
- Checkpoint base: https://huggingface.co/google-bert/bert-base-multilingual-cased
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
