# scienceverse/bibr-paper-classifier

## Resumen

`scienceverse/bibr-paper-classifier` es un clasificador jerárquico multitarea de documentos académicos desarrollado por scienceverse, distribuido bajo el identificador `paper-classifier-v2-mmbert-hierarchical`. Se construye sobre el encoder multilingüe `jhu-clsp/mmBERT-small` (140,5 M de parámetros, 22 capas, dimensión oculta 384, cobertura declarada de más de 1.800 idiomas) y predice simultáneamente tres etiquetas: dominio de nivel 1 de la taxonomía OECD Frascati (2015) (6 clases), subdominio de nivel 2 (36 clases, restringidas a los hijos del dominio predicho) y tipo de artículo académico (8 tipos canónicos, incluidos `corrigendum`, `erratum` y `retraction`).

El modelo resuelve un problema concreto de los pipelines de indexación y análisis bibliométrico: asignar taxonomía OCDE y tipología documental a metadatos extraídos de PDF, con entradas que pueden ser tan pobres como título y resumen. Frente a la revisión anterior (`600ef07f`, basada en `all-MiniLM-L6-v2`, con 32 de 36 clases L2 y 7 de 8 tipos de artículo), la v2 pasa de 49,36 % a 81,94 % de exactitud en L2 y elimina por completo las violaciones jerárquicas (de 125 a 0) mediante decodificación restringida.

Es relevante ahora porque combina un encoder pequeño (inferencia en CPU viable), exportación ONNX con embeddings cuantizados a INT8, calibración por cabeza (temperature scaling) y un contrato de entrada estructurado (`doc_context_v2`, `max_length=512`) que degrada con elegancia cuando solo hay título y resumen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (mmBERT-small) con cabezas de clasificación jerárquica multitarea (`PaperClassifierV2Model`) |
| Parametros totales | 141.405.024 (metadatos del Hub); encoder 140,5 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (`max_length=512`, contrato `doc_context_v2`) |
| Tipos de cuantizacion | ONNX opset 17 con embeddings de tokens en INT8 por filas y bloques transformer en FP32 (`max_deq_err=1,28e-3`); pesos PyTorch en `safetensors` sin cuantizar |
| Idiomas soportados | Multilingüe (etiqueta `multilingual`); el modelo base declara más de 1.800 idiomas; el entrenamiento incluye 12 idiomas no ingleses (es, pt, de, fr, ru, zh, ja, it, nl, id, pl, tr) |
| Licencia | apache-2.0 |
| Formato de pesos | `model.safetensors` (565.636.688 bytes), `onnx/model.onnx` (272.334.703 bytes), `onnx/tokenizer.json` (34.363.188 bytes), `bibr_model.json`, `onnx/bibr_onnx.json`, `checksums.json` |

## Arquitectura y entrenamiento

El modelo es un encoder `jhu-clsp/mmBERT-small` de 22 capas y dimensión oculta 384 al que se añade la clase `PaperClassifierV2Model`. Para cada tarea se aplica una mezcla ponderada aprendida de 4 capas seguida de pooling por atención enmascarada y pooling por media; las representaciones de OCDE y de tipo de artículo son separadas. La cabeza de L2 está condicionada por `[oecd_vec, l1_logits]` y se entrena con NLL condicional dentro del padre más NLL jerárquica conjunta de 36 vías. En inferencia, con `constrain_l2=true`, los logits de L2 se enmascaran a los hijos del dominio L1 predicho, de modo que la probabilidad conjunta es `P(L1, L2) = P(L1) * P(L2 | L1)`. Cada cabeza tiene temperature scaling ajustado sobre una partición de validación disjunta por revista (`oecd_l1_temperature=1,1445`, `oecd_l2_temperature=2,3588`, `paper_type_temperature=1,0637`).

El entrenamiento usa 54.820 documentos académicos deduplicados (51.173 de entrenamiento, 3.647 de desarrollo disjuntos por revista), con verificación de no fuga frente a los conjuntos de evaluación y registros de exclusión. La cobertura incluye extracciones de PDF a texto completo (PMC, arXiv, OpenAlex con encabezados, banners, estadísticas estructurales y extractos iniciales), OpenAlex equilibrado en los 6 dominios L1 y cosechas dirigidas para los 36 subdominios L2 —incluidas las 4 clases de biotecnología y nanotecnología antes vacías—, artículos DOAJ en 12 idiomas no ingleses y avisos de Crossref (`corrigendum`, `erratum`, `retraction`). El etiquetado masivo de las tres cabezas se hizo con Claude Haiku 5.5 vía Batch API, seguido de un pulido de frontera con Claude Sonnet 5.5 sobre 6.202 ejemplos de alta confusión (Ciencias de la Computación frente a Ingeniería Eléctrica/Electrónica/Información, nanotecnología y biotecnología industrial/ambiental). El contrato de entrada prioriza `Title`, `Banner` de la página 1, `Journal`, `Keywords`, `Structure` por bloques, `Headings`, `Abstract` y `Excerpt` inicial (si no hay resumen o tiene menos de 120 caracteres); se entrenó con dropout de campos estructurados para que las entradas mínimas `(title, abstract)` sigan siendo precisas.

## Capacidades

- Clasificación de dominio OECD Frascati (2015) de nivel 1, cubriendo las 6 categorías.
- Clasificación de subdominio de nivel 2, cubriendo los 36 subdominios, siempre subordinada al padre L1 predicho (0 violaciones jerárquicas).
- Clasificación de tipo de artículo en 8 clases: `empirical`, `review`, `meta-analysis`, `case-study`, `commentary`, `corrigendum`, `erratum`, `retraction`.
- Detección de avisos editoriales y retractaciones con F1 de 0,993 / 1,000 / 1,000 en `corrigendum` / `erratum` / `retraction`.
- Manejo de entradas pobres: funciona con solo título y resumen e incluso sin resumen (94,64 % de exactitud en tipo de artículo con n=168 sin resumen).
- Multilingüe: 90,56 % de exactitud en L1 sobre el subconjunto no inglés de `gold_v2` (n=180).
- Entrada estructurada con contexto documental jerarquizado (`doc_context_v2`) hasta 512 tokens.
- Probabilidades calibradas por cabeza (ECE de 0,0173 en tipo de artículo; 0,0364 en L1 sobre panel externo).
- No dispone de generación de texto, tool calling, razonamiento multi-paso ni capacidades de visión o audio: es un modelo discriminativo de clasificación.

## Casos de uso

- Indexación bibliométrica automatizada: clasificar cada registro de OpenAlex, Crossref o PMC en dominio y subdominio OCDE para construir paneles de política científica; la decodificación jerárquica restringida garantiza que ningún subdominio quede fuera de su dominio padre, algo crítico en agregaciones estadísticas.
- Curación de repositorios institucionales: enrutar PDF recién depositados a las colecciones temáticas correctas usando solo título y resumen, con la opción de pasar el contexto estructurado completo cuando el extractor de PDF esté disponible.
- Detección de retractaciones y correcciones: filtrar flujos de ingesta con las clases `corrigendum`, `erratum` y `retraction` (F1 de 0,993 a 1,000) para marcar registros que requieren revisión editorial antes de su publicación en catálogos.
- Filtrado de revisiones sistemáticas y meta-análisis: separar `review`, `meta-analysis` y `empirical` en corpus multilingües para construir conjuntos de evidencia secundaria sin revisión manual completa.
- Análisis de producción científica no anglófona: clasificar artículos en español, portugués, alemán, francés, ruso, chino, japonés, italiano, neerlandés, indonesio, polaco y turco con el mismo esquema taxonómico, útil en informes nacionales de I+D.
- Enriquecimiento de pipelines de descubrimiento académico: añadir etiquetas OCDE y tipo documental a resultados de búsqueda o recomendadores, ejecutando el ONNX en CPU dentro del propio servicio de búsqueda sin GPU dedicada.
- Auditoría de carteras de financiación: comprobar la distribución por subdominio L2 de los proyectos financiados por una agencia y detectar desviaciones frente a los objetivos del plan, con etiquetas calibradas para estimar incertidumbre por documento.

## Benchmarks y rendimiento

Evaluación con `OnnxPaperClassifierModel` (CPU) frente a la revisión previa `600ef07f`.

Conjunto `gold_v2` multilingüe y multidominio (n = 1.249 artículos adjudicados, 6 clases L1 / 36 L2 / 8 tipos):

| Metrica | Anterior (`600ef07f`) | v2 (solo titulo+resumen) | v2 (`doc_context_v2` completo) |
|---|---:|---:|---:|
| Exactitud OECD L1 | 78,81 % | 90,21 % | 91,41 % |
| Macro-F1 OECD L1 | 0,7733 | 0,8992 | 0,9126 |
| Exactitud OECD L1 no ingles (n=180) | 75,56 % | 88,89 % | 90,56 % |
| Exactitud OECD L2 (36 clases) | 49,36 % | 78,89 % | 81,94 % |
| Macro-F1 OECD L2 (36 clases) | 0,3843 | 0,7546 | 0,7915 |
| Violaciones jerarquicas L2 | 125 (10,0 %) | 0 (0,0 %) | 0 (0,0 %) |
| Exactitud en las 4 clases L2 biotec/nano | 0,00 % | 78,30 % | 75,47 % |
| Exactitud tipo de articulo (8 clases) | 75,82 % | 88,79 % | 90,71 % |
| Macro-F1 tipo de articulo (8 clases) | 0,5996 | 0,9015 | 0,9176 |
| ECE tipo de articulo | 0,1071 | 0,0375 | 0,0173 |
| Macro-F1 tipo no PMC | 0,5135 | 0,8614 | 0,8538 |
| Exactitud tipo sin resumen (n=168) | 50,60 % | 91,07 % | 94,64 % |
| F1 `corrigendum` / `erratum` / `retraction` | 0,000 / 0,444 / 0,539 | 0,993 / 1,000 / 0,987 | 0,993 / 1,000 / 1,000 |

Panel externo OECD L1 (n = 1.500 artículos, solo título y resumen):

| Metrica | Anterior (`600ef07f`) | v2 (solo titulo+resumen) |
|---|---:|---:|
| Exactitud OECD L1 | 81,60 % | 87,87 % |
| Macro-F1 OECD L1 | 0,8133 | 0,8774 |
| ECE OECD L1 | no disponible | 0,0364 |

## Requisitos de hardware

- VRAM estimada: el ONNX ocupa 272,3 MB en disco (embeddings INT8, bloques FP32); la inferencia en CPU está soportada explícitamente por el autor. En GPU el consumo de memoria es del orden de 0,3-0,6 GB para una sola secuencia de 512 tokens, sin datos de pico publicados.
- GPU recomendadas: no disponible; no se publican requisitos de GPU. Por tamaño, cualquier GPU con al menos 1 GB de VRAM libre es suficiente en la práctica; el modelo está pensado para ejecución en CPU.
- Cabe en GPU de consumo: sí, por tamaño de pesos (272 MB en ONNX, 565 MB en safetensors), en cualquier RTX o integrada con soporte de ONNX Runtime; no hay mediciones publicadas.
- Opciones de despliegue: ONNX Runtime (vía `bibr`'s `OnnxPaperClassifierModel`), y PyTorch con los pesos `model.safetensors`. No se mencionan soporte de vLLM, llama.cpp, Ollama ni TGI (no aplican a un encoder de clasificación).
- Latencia y throughput estimados: no disponible; la evaluación se realizó en CPU con ONNX Runtime pero sin cifras de latencia publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Rendimiento | Licencia |
|---|---:|---|---|---|---|
| `scienceverse/bibr-paper-classifier` (v2) | 141,4 M | 512 tokens | Clasificación OCDE L1/L2 + tipo de artículo, jerárquica | L1 91,41 % acc / macro-F1 0,9126; L2 81,94 % acc; tipo 90,71 % acc (gold_v2) | apache-2.0 |
| Revisión previa `600ef07f` (`all-MiniLM-L6-v2`) | no disponible | no disponible | Clasificación OCDE L1/L2 + tipo (32/36 L2, 7/8 tipos) | L1 78,81 % acc; L2 49,36 % acc; 125 violaciones jerárquicas | no disponible |
| `jhu-clsp/mmBERT-small` | 140,5 M | no disponible | Encoder multilingüe de propósito general | no aplica (sin cabezas de clasificación) | no disponible |

No se dispone de datos publicados para comparar con otros clasificadores de artículos académicos de terceros; la única comparación disponible en la información proporcionada es con la revisión anterior del propio modelo.

## Limitaciones y advertencias

- Sesgos: el etiquetado se generó con modelos de lenguaje (Claude Haiku 5.5 y Sonnet 5.5), por lo que los sesgos de anotación de esos modelos pueden propagarse a las etiquetas; no se documenta una auditoría de sesgo demográfica o temática.
- Alucinación: al ser un clasificador discriminativo no genera texto, pero puede asignar etiquetas erróneas con alta confianza; el ECE de 0,0173-0,0364 indica buena calibración media, no ausencia de errores. La exactitud en L2 (81,94 %) implica aproximadamente una de cada cinco asignaciones de subdominio incorrecta.
- Limitaciones de contexto e idioma: ventana máxima de 512 tokens, insuficiente para artículos completos; el rendimiento fuera de los 12 idiomas de entrenamiento no está evaluado (la métrica no inglesa se apoya en n=180, muestra pequeña).
- Rendimiento desigual por clase: las 4 clases de biotecnología y nanotecnología siguen siendo el punto débil (75,47 % de exactitud con contexto completo, ligeramente inferior a la entrada de solo título y resumen, 78,30 %).
- Restricciones de licencia: apache-2.0 permite uso comercial, modificación y redistribución con atribución; no se documentan cláusulas adicionales de uso responsable.
- Caveats para producción: el contrato de entrada espera campos estructurados concretos (`Title`, `Banner`, `Journal`, `Keywords`, `Structure`, `Headings`, `Abstract`, `Excerpt`); cambios en el formato de extracción de PDF pueden degradar la precisión. Los archivos ONNX y safetensors deben verificarse con `checksums.json`. El modelo no sustituye la validación humana en decisiones editoriales (retractaciones, correcciones).
- Adopción: 0 descargas y 0 likes en el Hub, sin pipeline declarado; no hay evidencia de despliegue en producción por terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/scienceverse/bibr-paper-classifier
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Repositorio y documentación de `bibr` (referenciado en la model card, sin URL explícita): no disponible
- Paper, blog o demo adicionales: no disponible
