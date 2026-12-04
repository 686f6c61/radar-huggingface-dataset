# raitakawakami/et002-bge

## Resumen

et002-bge es un modelo de embeddings densos para recuperación de información (retrieval) en japonés, obtenido mediante un ajuste fino con LoRA sobre BAAI/bge-m3 y la posterior fusión de los pesos delta en el modelo base. Lo publica el usuario raitakawakami como entrega del trabajo final de un curso de LLM (LLM講座2 2026), con el objetivo concreto de mejorar la búsqueda semántica en pipelines de RAG sobre documentación en japonés. La arquitectura subyacente es XLM-RoBERTa, la del propio bge-m3, con 567.754.752 parámetros en formato safetensors.

El modelo no genera texto: es un extractor de características que produce vectores densos normalizados. Su relevancia es acotada y muy específica: se trata de un ajuste de dominio sobre un corpus japonés compuesto por JSQuAD, auto-wiki-qa y chunks de Wikipedia en japonés, lo que lo hace útil para tareas de recuperación en ese idioma y ese tipo de datos, pero no como sustituto generalista de bge-m3. Se publica bajo licencia MIT y con un volumen de descargas mínimo (9 en el momento de la consulta), lo que indica que es un artefacto académico más que un modelo de producción consolidado.

La ficha describe sus especificaciones reales a partir de los metadatos y la model card disponibles; cualquier dato no documentado por el autor se marca explícitamente como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (encoder transformer denso, base de BAAI/bge-m3) |
| Parametros totales | 567.754.752 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (el modelo base bge-m3 soporta hasta 8192 tokens, pero el autor no documenta el contexto efectivo tras el ajuste) |
| Tipos de cuantizacion | no disponible (el autor no publica variantes cuantizadas; al ser safetensors, admite cuantización a FP16, INT8 e INT4 con herramientas estándar) |
| Idiomas soportados | japonés (ja) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimension de embedding | no disponible (no documentada en la model card; bge-m3 usa 1024 dimensiones) |
| Pooling | CLS pooling con normalización L2 |
| Prefijos de entrada | ninguno (ni para consultas ni para documentos) |
| Modelo base | BAAI/bge-m3 (revisión 5617a9f61b028005a4858fdac845db406aefb181) |
| Metodo de ajuste | LoRA con fusión de delta en los pesos base |
| Tamano del repo | 2,3 GB |

## Arquitectura y entrenamiento

El modelo parte de BAAI/bge-m3, un encoder XLM-RoBERTa multilingüe diseñado para retrieval denso, multivecorial y disperso. Sobre esa base se aplicó un ajuste fino con LoRA y, a continuación, se fusionaron los pesos delta en los pesos originales, de modo que el artefacto publicado es un modelo denso estándar sin adaptadores separados. El pipeline declarado es feature-extraction y la librería transformers, con compatibilidad con text-embeddings-inference y endpoints.

El entrenamiento se realizó sobre tres fuentes en japonés: JSQuAD (JGLUE), cl-nagoya/auto-wiki-qa y los chunks distribuidos para el trabajo final del curso, derivados de Wikipedia en japonés. En todos los casos el autor indica que se seleccionaron y formatearon pares pregunta-documento para entrenar un encoder de recuperación, generando pares positivos y negativos. Las tres fuentes se distribuyen bajo CC BY-SA 4.0. No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset, hiperparámetros de LoRA (rango, alpha, tasa de aprendizaje) ni si hubo etapas de entrenamiento adicionales como destilación o hard negative mining más allá de la generación de negativos mencionada. La convención de uso es explícita: sin prefijos, documentos formados por nombre del artículo y cuerpo unidos por salto de línea, y CLS pooling con normalización L2 idéntica en indexación y búsqueda.

## Capacidades

- Generación de embeddings densos para búsqueda semántica y recuperación de pasajes en japonés.
- Codificación de consultas y documentos sin prefijos, con pooling CLS y normalización L2, lo que permite similitud coseno directa.
- Recuperación de pasajes sobre documentación tipo Wikipedia en japonés, alineada con el formato de entrenamiento (título y cuerpo concatenados por salto de línea).
- Compatibilidad con text-embeddings-inference y con el ecosistema transformers, lo que facilita su despliegue como servicio de embeddings.
- No soporta generación de texto, tool calling, razonamiento multi-paso ni capacidades de agente: es exclusivamente un encoder de recuperación.
- No documenta capacidades multimodales (visión o audio) ni modo de razonamiento.
- Capacidad multilingüe no garantizada: aunque el modelo base es multilingüe, el ajuste se declara solo para japonés y el autor no documenta rendimiento en otros idiomas.

## Casos de uso

- RAG sobre Wikipedia en japonés: indexar los chunks con el mismo formato de entrenamiento (título y cuerpo separados por salto de línea) y recuperar los pasajes más similares a la consulta mediante similitud coseno sobre los embeddings normalizados. Es el escenario para el que fue entrenado explícitamente.
- Búsqueda semántica en bases de conocimiento internas en japonés: usar el modelo como encoder único para consultas y documentos, sin prefijos asimétricos, lo que simplifica el pipeline de indexación y consulta.
- Preguntas y respuestas extractivas sobre JSQuAD u otros datasets de comprensión lectora en japonés: recuperar el pasaje relevante y pasarlo a un LLM generador como contexto, aprovechando que el ajuste incluyó pares pregunta-documento de ese corpus.
- Deduplicación y agrupación de documentos japoneses: calcular embeddings de cada documento y agrupar por similitud para detectar contenido duplicado o casi duplicado en corpus de noticias o wikis.
- Enrutamiento y clasificación semántica de consultas: usar los embeddings como entrada a un clasificador ligero que dirija consultas a distintos flujos o departamentos según su temática.
- Evaluación comparativa de pipelines de retrieval en japonés: servir como baseline ajustado frente a bge-m3 sin ajustar para medir la ganancia del fine-tuning de dominio en tareas de recuperación.
- Búsqueda en motores documentales con text-embeddings-inference: desplegar el modelo como servicio de embeddings compatible con endpoints y conectarlo a un motor vectorial para búsqueda en tiempo real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de recuperación (Recall@k, nDCG, MRR) ni comparaciones con el modelo base, por lo que no es posible cuantificar la mejora obtenida con el ajuste LoRA.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 2,3 GB solo para pesos, más overhead de activaciones; en la práctica, unos 3-4 GB.
- VRAM estimada en FP16: aproximadamente 1,2 GB de pesos, con un total práctico de 2-3 GB.
- VRAM estimada en INT8: aproximadamente 0,6 GB de pesos; en INT4, unos 0,3 GB.
- Cabe holgadamente en cualquier GPU de consumo con 4 GB o más de VRAM (RTX 3050, RTX 4060, GTX 1660 Super, etc.).
- GPU recomendadas para servicio de alto throughput: A100, H100 o L4 para lotes grandes; para uso individual, RTX 4090 o RTX 3090 son más que suficientes.
- Opciones de despliegue: transformers con sentence-transformers o el pipeline de feature-extraction, text-embeddings-inference (soportado según los tags), y exportación a ONNX para inferencia en CPU.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| raitakawakami/et002-bge | 567.754.752 | no disponible | japonés | MIT | Ajuste LoRA de dominio sobre bge-m3; sin benchmarks publicados |
| BAAI/bge-m3 | 567.754.752 | 8192 tokens | multilingüe (más de 100 idiomas) | MIT | Modelo base; retrieval denso, multivecorial y disperso; benchmarks públicos extensos |
| cl-nagoya/ruri-v3-310m | aproximadamente 310 M | no disponible en la información de esta ficha | japonés | no disponible en esta ficha | Alternativa japonesa de tamaño similar; requiere verificación de specs y licencia en su model card |

La comparación directa con bge-m3 es la más informativa: et002-bge comparte arquitectura, número de parámetros y licencia, pero restringe el ajuste a japonés y carece de métricas publicadas, mientras que bge-m3 ofrece cobertura multilingüe y resultados de referencia verificables. Para producción en japonés, la elección entre ambos debería basarse en una evaluación propia de Recall@k sobre el corpus objetivo.

## Limitaciones y advertencias

- No hay benchmarks publicados: no se puede afirmar que supere a bge-m3 sin ajustar en ninguna tarea concreta; la mejora es una hipótesis del autor, no un resultado verificado.
- El ajuste está declarado solo para japonés; el uso en otros idiomas no está validado y puede degradar el rendimiento respecto al modelo base multilingüe.
- Riesgo de alucinación no aplica directamente (no genera texto), pero un retrieval deficiente puede provocar que un LLM generador posterior alucine al recibir contexto irrelevante.
- Sesgos: no documentados por el autor; al entrenarse sobre Wikipedia y JSQuAD en japonés, puede heredar los sesgos de cobertura y representación de esas fuentes.
- La licencia MIT del modelo no exime del cumplimiento de las licencias de los datos de entrenamiento (CC BY-SA 4.0 en las tres fuentes), lo que puede imponer obligaciones de atribución y compartir-al-igual sobre derivados en determinados usos.
- El formato de entrada es sensible: el autor exige concatenar título y cuerpo con salto de línea y no usar prefijos; desviarse de esa convención puede degradar la recuperación.
- Volumen de descargas muy bajo (9) y ausencia de validación comunitaria: no hay evidencia de uso en producción ni informes independientes de calidad.
- No se documentan hiperparámetros de entrenamiento ni el contexto efectivo tras el ajuste, lo que dificulta reproducir o auditar el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/raitakawakami/et002-bge
- Modelo base BAAI/bge-m3: https://huggingface.co/BAAI/bge-m3
- Revisión concreta del modelo base usada: https://huggingface.co/BAAI/bge-m3/tree/5617a9f61b028005a4858fdac845db406aefb181
- Licencia MIT: https://opensource.org/license/mit
- Dataset JSQuAD (JGLUE): https://github.com/yahoojapan/JGLUE
- Dataset cl-nagoya/auto-wiki-qa: https://huggingface.co/datasets/cl-nagoya/auto-wiki-qa
- Dataset del trabajo final del curso: https://huggingface.co/datasets/bumbuboon/llm-course-final-2026
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
