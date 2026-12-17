# NhanSoHocCode/xlmr-base-jd-ner-4labels

## Resumen

`xlmr-base-jd-ner-4labels` es un modelo de reconocimiento de entidades nombradas (NER) basado en XLM-RoBERTa base, publicado por el usuario NhanSoHocCode en Hugging Face. Su tarea es la clasificación de tokens sobre descripciones de puestos de trabajo (job descriptions) del sector de tecnologías de la información, extrayendo cuatro tipos de entidades: `HARD_SKILL`, `SOFT_SKILL`, `EDUCATION` y `MAJOR`.

El modelo parte del checkpoint `FacebookAI/xlm-roberta-base` y se ha afinado para un dominio muy concreto: ofertas de empleo técnicas, con foco en vietnamita e inglés. Con 277 millones de parámetros y un repositorio de 1,1 GB en formato safetensors, es un modelo pequeño que puede ejecutarse en hardware modesto.

Su relevancia es limitada pero práctica: cubre un caso de uso de extracción estructurada de información (skills, formación y titulaciones) en un nicho lingüístico poco cubierto, como es el vietnamita, donde los modelos NER genéricos suelen rendir peor. El autor reporta Micro-F1 de 0,7715 y Macro-F1 de 0,7844 en test, con un rendimiento desigual entre entidades: muy bueno en `MAJOR` (0,8857) y `EDUCATION` (0,8328), y notablemente más flojo en `SOFT_SKILL` (0,6230).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) |
| Parametros totales | 277.459.977 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el checkpoint base XLM-RoBERTa soporta hasta 512 tokens, dato no confirmado en la ficha) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | vietnamita (vi), ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre `FacebookAI/xlm-roberta-base`, un encoder transformer multilingüe con 277 millones de parámetros. La cabeza de clasificación es de token classification con cuatro etiquetas de entidad (`HARD_SKILL`, `SOFT_SKILL`, `EDUCATION`, `MAJOR`), lo que implica un esquema de etiquetado tipo BIO o similar, aunque la model card no detalla el esquema exacto.

No se dispone de información sobre el dataset de entrenamiento (número de tokens, composición, fuente de las descripciones de puestos), ni sobre si se aplicó algún tipo de regularización, aumento de datos o ajuste fino en dos fases. La model card únicamente indica que el mejor epoch fue el 3.0, lo que sugiere un entrenamiento corto y posible sobreajuste temprano. Tampoco se documenta ninguna innovación técnica destacable más allá del ajuste fino estándar del checkpoint base.

## Capacidades

- Clasificación de tokens para extracción de entidades nombradas en textos de descripciones de puestos de trabajo.
- Detección de cuatro categorías de entidad: habilidades técnicas (`HARD_SKILL`), habilidades blandas (`SOFT_SKILL`), formación académica (`EDUCATION`) y titulaciones o carreras (`MAJOR`).
- Soporte bilingüe vietnamita-inglés, heredado del checkpoint multilingüe XLM-RoBERTa.
- No dispone de soporte de tool calling, function calling, agentes, razonamiento multi-paso ni modos de pensamiento: es un modelo discriminativo de clasificación, no generativo.
- No tiene capacidades de visión, audio ni generación de texto libre.

## Casos de uso

- Extracción de habilidades técnicas en ofertas de empleo: el modelo etiqueta tokens como `HARD_SKILL`, lo que permite construir un pipeline de parsing de job descriptions para alimentar bases de datos de skills o motores de búsqueda de candidatos.
- Clasificación de formación académica en currículums y ofertas: la entidad `EDUCATION` (F1 0,8328) permite identificar niveles formativos y titulaciones requeridas en procesos de selección automatizados.
- Normalización de titulaciones (`MAJOR`, F1 0,8857): es la entidad con mejor rendimiento, adecuada para mapear carreras mencionadas en texto libre a taxonomías estandarizadas.
- Análisis de mercado laboral en vietnamita: al estar afinado sobre un dominio IT y soportar vietnamita, sirve para estudios agregados de demanda de perfiles técnicos en el mercado local.
- Enriquecimiento de bases de datos de ofertas: integrar el modelo en un pipeline batch que procese descripciones de puestos y extraiga entidades estructuradas para indexación.
- Filtrado previo en sistemas de recomendación de empleo: detectar habilidades blandas y técnicas mencionadas para mejorar el matching entre candidatos y vacantes, con la cautela de que `SOFT_SKILL` tiene un F1 bajo (0,6230).
- Preetiquetado asistido para anotadores humanos: el modelo puede generar propuestas iniciales de etiquetas que un revisor humano corrige, acelerando la creación de datasets NER en el dominio.

## Benchmarks y rendimiento

| Conjunto | Metrica | Valor |
|---|---|---|
| Validacion | Micro-F1 | 0,7704 |
| Validacion | Macro-F1 | 0,7756 |
| Test | Micro-F1 | 0,7715 |
| Test | Macro-F1 | 0,7844 |
| Test | F1 `HARD_SKILL` | 0,7959 |
| Test | F1 `SOFT_SKILL` | 0,6230 |
| Test | F1 `EDUCATION` | 0,8328 |
| Test | F1 `MAJOR` | 0,8857 |

Mejor epoch reportado: 3.0. No se han publicado resultados de benchmarks en la información disponible más allá de los anteriores.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,1 GB de pesos, más overhead de activaciones y tokenizador; en la práctica, entre 1,5 y 2 GB según el tamaño de batch y la longitud de secuencia.
- VRAM estimada en fp16/bf16: alrededor de 0,6 GB de pesos, con overhead total en torno a 1 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; también funciona en CPU para cargas por lotes moderadas.
- Cabe en GPU consumer sin problema: sí, en cualquier tarjeta con 4 GB o más de VRAM.
- Opciones de despliegue: `transformers` con pipeline `token-classification`, `onnxruntime` para exportación ONNX, y servidores de inferencia como TGI o vLLM (aunque el modelo es pequeño y no aprovecha las optimizaciones de vLLM para modelos generativos). Para CPU, `onnxruntime` o `optimum` son las opciones más razonables.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento NER | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `NhanSoHocCode/xlmr-base-jd-ner-4labels` | 277 M | no disponible | Micro-F1 test 0,7715 | no disponible | Hugging Face |
| `FacebookAI/xlm-roberta-base` (base sin afinar) | 277 M | 512 tokens | no aplica sin cabeza NER | MIT (según el checkpoint original) | Hugging Face |
| `xlm-roberta-large` afinado a NER genérico | 560 M | 512 tokens | depende del dataset | MIT (según el checkpoint original) | Hugging Face |

La comparativa con alternativas concretas de NER en vietnamita no está disponible en la información proporcionada. El modelo se distingue de un XLM-RoBERTa base genérico por estar especializado en el dominio de descripciones de puestos IT, pero no hay datos públicos que permitan comparar su rendimiento frente a otros modelos NER afinados en vietnamita.

## Limitaciones y advertencias

- Rendimiento desigual entre entidades: `SOFT_SKILL` obtiene un F1 de 0,6230, muy por debajo del resto, lo que limita su uso en producción para esa categoría sin revisión humana.
- Licencia no disponible: no se especifica la licencia del modelo, lo que impide confirmar si el uso comercial está permitido. Es un riesgo legal relevante para cualquier despliegue en producción.
- Sesgos y dominio: el modelo está afinado sobre descripciones de puestos IT en vietnamita e inglés; su rendimiento fuera de ese dominio o en otros idiomas no está documentado y probablemente sea pobre.
- Riesgo de alucinación: al ser un modelo discriminativo de etiquetado, no genera texto, pero puede etiquetar incorrectamente tokens ambiguos o fuera de vocabulario, especialmente en entidades poco representadas en el conjunto de entrenamiento.
- Entrenamiento corto (mejor epoch 3.0): sugiere posible sobreajuste o infraentrenamiento; no hay información sobre el tamaño del dataset ni sobre validación cruzada.
- Longitud de contexto no confirmada: aunque el checkpoint base XLM-RoBERTa soporta 512 tokens, la ficha no lo documenta explícitamente, por lo que debe verificarse antes de procesar documentos largos.
- Sin documentación de cuantización ni de formatos alternativos (GGUF, ONNX): el despliegue en entornos con restricciones de memoria requiere conversión manual.
- Cero descargas y cero likes en el momento de la consulta: no hay evidencia de uso comunitario ni de validación externa del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NhanSoHocCode/xlmr-base-jd-ner-4labels
- Checkpoint base: https://huggingface.co/FacebookAI/xlm-roberta-base
