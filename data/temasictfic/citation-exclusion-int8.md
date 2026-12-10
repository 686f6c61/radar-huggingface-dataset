# temasictfic/citation-exclusion-int8

## Resumen

`citation-exclusion-int8` es un clasificador ligero de tipos de referencia bibliográfica desarrollado por el usuario de Hugging Face `temasictfic` como parte del proyecto Atf-ı Memnu (Kaynakça Kontrol Sistemi), un sistema de control de bibliografías. Su función es identificar automáticamente si una referencia citada en un documento académico es un artículo de revista revisado por pares o, por el contrario, pertenece a alguna de las otras siete categorías no-periodísticas (tesis, actas de congreso, libro, capítulo de libro, preprint, patente y otros informes). El modelo se presenta como una alternativa a las listas manuales de palabras clave, que resultan frágiles y difíciles de mantener.

Técnicamente es un fine-tuning del modelo denso `intfloat/multilingual-e5-small` de Intfloat, exportado a ONNX y cuantizado dinámicamente a INT8 por canal. El autor aplica además una poda de vocabulario que reduce el tokenizador original de 250 000 a 32 000 tokens (latinos, turcos e ingleses). El resultado es un artefacto de 35,35 MB (33,12 MB de pesos ONNX más 2,23 MB de tokenizador) pensado para ejecutarse en CPU de escritorio con una latencia declarada de aproximadamente 7,8 ms por cita.

Su relevancia actual es acotada pero concreta: cubre un nicho (verificación de bibliografías académicas en turco e inglés) con un coste computacional mínimo, lo que permite integrarlo en herramientas de revisión documental sin GPU. La licencia MIT y la compatibilidad con ONNX Runtime facilitan su incorporación en pipelines existentes. No obstante, se trata de un modelo con cero descargas y cero likes en el momento de redactar esta ficha, sin validación externa publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-like) basado en `intfloat/multilingual-e5-small`, exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 dinámica por canal (ONNX); paridad top-1 del 100 % con FP32 según el autor |
| Idiomas soportados | Inglés (en) y turco (tr) |
| Licencia | MIT |
| Formato de pesos | ONNX (`model_quantized.onnx`, 33,12 MB) + tokenizador JSON (2,23 MB) |

## Arquitectura y entrenamiento

El modelo parte de `intfloat/multilingual-e5-small`, un encoder transformer de la familia E5 orientado a embeddings multilingües, y se reutiliza aquí como cabecera de clasificación de secuencias con ocho etiquetas. La innovación principal no está en la arquitectura, sino en la compresión: el autor aplica una poda de vocabulario del tokenizador Unigram original (250 000 tokens) a 32 000 tokens seleccionados por cobertura latina, turca e inglesa, y posteriormente cuantiza los pesos a INT8 mediante cuantización dinámica por canal en ONNX Runtime.

La model card no detalla el volumen de datos de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. Sí menciona un proceso de calibración de temperatura (T = 0,575) y un umbral de exclusión por defecto de 0,70, parámetros que se almacenan en `config.json` junto con el mapeo `id2label`. El archivo `exclusion_meta.json` contiene metadatos de entrenamiento, pero su contenido no se reproduce en la información disponible. No se documenta el número de tokens de entrenamiento ni la estrategia de muestreo de negativos duros, más allá de la mención a un conjunto de pruebas con artículos de revista que contienen palabras como *OECD*, *Conference*, *Patent* o *TÜİK* en el título.

## Capacidades

- Clasificación de referencias bibliográficas en ocho categorías: `journal_article`, `conference`, `book`, `book_chapter`, `thesis`, `preprint`, `patent` y `report_other`.
- Decisión binaria de exclusión (referencia periodística frente a no periodística) mediante un umbral de confianza configurable (por defecto 0,70) y una temperatura de calibración (0,575).
- Procesamiento bilingüe inglés-turco, con vocabulario podado específicamente para ambos idiomas y caracteres latinos.
- Inferencia en CPU sin GPU, con latencia declarada de ~7,8 ms por cita en un proceso único de ONNX Runtime.
- Compatibilidad con la librería `tokenizers` de forma independiente, sin necesidad de cargar el modelo completo.
- No se documentan capacidades de generación de texto, razonamiento multi-paso, tool calling, agentes, visión ni audio; es un clasificador puro.

## Casos de uso

- Verificación de bibliografías en revistas académicas: el modelo permite a un editor o revisor detectar automáticamente referencias que no son artículos de revista (tesis, preprints, patentes) y aplicar políticas editoriales que exijan un porcentaje mínimo de citas a revistas revisadas por pares, con una tasa de falsa exclusión declarada del 2,15 % sobre PDFs reales.
- Gestión de repositorios institucionales: al ingerir un PDF, el sistema puede clasificar cada referencia y enrutarla al repositorio adecuado (tesis al repositorio de tesis, preprints a un servidor de preprints), usando el umbral de exclusión configurable para decidir si requiere revisión humana.
- Herramientas de integridad científica: integrado en un pipeline de ONNX Runtime, permite auditar bibliografías de manuscritos enviados y marcar citas sospechosas de ser preprints o páginas web disfrazadas de artículos, con latencia de milisegundos por referencia en CPU de escritorio.
- Enriquecimiento de bases de datos bibliográficas: dado un listado de referencias en formato texto, el clasificador asigna una etiqueta de tipo documental que puede usarse para normalizar metadatos en sistemas como Zotero o gestores bibliográficos internos, sin depender de listas manuales de palabras clave.
- Filtrado previo en revisiones sistemáticas: en un flujo de cribado de literatura, el modelo puede separar rápidamente las referencias no periodísticas para que el revisor humano se concentre en los artículos de revista, reduciendo el volumen de lectura manual.
- Sistemas de control de tesis y trabajos fin de máster: una universidad puede integrar el clasificador en su plataforma de depósito para verificar que la bibliografía cumple los criterios de su normativa (por ejemplo, exigir un mínimo de artículos de revista y limitar preprints), con un umbral de exclusión ajustable por política.
- Moderación de contenido académico en plataformas de preprints: el modelo puede etiquetar automáticamente las referencias de un manuscrito enviado y alertar si predominan preprints o páginas web, ayudando a los moderadores a priorizar revisiones.

## Benchmarks y rendimiento

Los datos siguientes provienen exclusivamente de la model card del autor; no se han verificado de forma independiente.

| Conjunto de evaluacion | Referencias | Precision | Recall | F1 | Notas |
|---|---|---|---|---|---|
| PDFs academicos reales (held-out, sin solapamiento) | 158 | 96,7 % | 90,8 % | 0,937 | Tasa de falsa exclusion de revistas: 2,15 % |
| Instituciones, estandares y software no vistos (turco e internacional) | 177 | 100,0 % | 99,4 % | 0,997 | — |
| Negativos duros de revistas (titulos con OECD, Conference, Patent, TÜİK) | 120 | — | — | — | Tasa de falsa exclusion: 0,0 % |
| Test estratificado combinado (8 clases) | 1 417 | — | — | 0,983 Macro-F1 (8 clases); 0,993 F1 binario | — |

Latencia declarada: ~7,8 ms por cita en CPU de escritorio (391 ms para un PDF de 50 referencias, proceso único de ONNX Runtime). No se han publicado comparaciones con otros clasificadores de referencias en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo está diseñado para inferencia en CPU. El artefacto ONNX pesa 33,12 MB y el tokenizador 2,23 MB, por lo que la huella en memoria es mínima (del orden de decenas de MB).
- GPU recomendadas: no son necesarias. Cualquier GPU con soporte de ONNX Runtime (por ejemplo, T4, RTX 3060 o superiores) podría ejecutarlo, pero no aporta ventaja significativa frente a CPU para este tamaño.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU; el autor lo posiciona explícitamente para CPU de escritorio.
- Opciones de despliegue: ONNX Runtime (single-process, tal como se evaluó), con compatibilidad con la librería `tokenizers` de forma independiente. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador ONNX de este tipo.
- Latencia y throughput: ~7,8 ms por cita y ~391 ms para un PDF de 50 referencias en CPU de escritorio según el autor; el throughput exacto en citas por segundo no se detalla.

## Comparativa con modelos similares

No se dispone de información sobre clasificadores de referencias bibliográficas comparables en la documentación proporcionada. Como referencia estructural, el modelo base `intfloat/multilingual-e5-small` es un encoder multilingüe de propósito general que puede fine-tunearse para tareas de clasificación, pero no es un clasificador de referencias por sí mismo. La comparativa con alternativas específicas de clasificación de tipos documentales queda como no disponible.

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `temasictfic/citation-exclusion-int8` | no disponible | no disponible | Clasificacion de 8 tipos de referencia (en/tr) | MIT | Hugging Face (0 descargas) |
| `intfloat/multilingual-e5-small` (base) | no disponible | no disponible | Embeddings multilingues de proposito general | MIT | Hugging Face |
| Alternativas especificas de clasificacion de referencias | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo cubre inglés y turco; no se ha validado en otros idiomas, y el vocabulario podado a 32 000 tokens puede degradar el rendimiento en textos con caracteres no latinos.
- La evaluación se basa en conjuntos descritos por el propio autor (158, 177, 120 y 1 417 referencias); no hay validación independiente ni comparación con clasificadores alternativos.
- El modelo tiene cero descargas y cero likes en Hugging Face en el momento de la ficha, lo que sugiere ausencia de uso en producción y de retroalimentación de la comunidad.
- El umbral de exclusión por defecto (0,70) y la temperatura (0,575) están calibrados sobre los datos del autor; en dominios distintos (por ejemplo, bibliografías de humanidades o de normativa local) puede requerir recalibración.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificación errónea: una referencia ambigua (por ejemplo, un capítulo de libro con aspecto de artículo) puede etiquetarse incorrectamente, y la tasa de falsa exclusión del 2,15 % en PDFs reales implica que algunos artículos de revista podrían excluirse por error.
- La licencia MIT permite uso comercial sin restricciones adicionales, pero el autor no ofrece garantías ni soporte; el proyecto Atf-ı Memnu es el único contexto de uso documentado.
- La model card no especifica la longitud máxima de secuencia soportada ni el número de parámetros del modelo, lo que dificulta estimar su comportamiento con referencias muy largas o con entradas truncadas.
- No se documentan sesgos conocidos; sin embargo, al entrenarse sobre referencias académicas en turco e inglés, puede reflejar sesgos de composición de ese corpus (predominio de ciertos editores, instituciones o tipos documentales).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/temasictfic/citation-exclusion-int8
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Repositorio del proyecto Atf-ı Memnu: https://github.com/temasictfic/ATF-I-MEMNU-NEV
