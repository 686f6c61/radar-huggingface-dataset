# umianta/DocPdf-4B

## Resumen

DocPdf-4B es un modelo de 4.400 millones de parámetros desarrollado por umianta (Umesh Khandelwal) y publicado en Hugging Face, especializado en responder preguntas sobre documentos PDF digitales sin necesidad de rasterizar las páginas en imágenes. Se construye como un fine-tuning de Qwen/Qwen3-4B-Instruct-2507 mediante LoRA (rango 32, fusionado en los pesos) más 236 filas nuevas de embeddings de entrada, que codifican posición y layout.

La innovación central es leer la capa de texto nativa del PDF con una herramienta propia, `pdfnative`, que convierte cada página en una línea por línea impresa con tokens posicionales (`<x0>`..`<x99>`, `<y0>`..`<y99>` y 36 marcadores de layout), separando tablas contiguas y traduciendo gráficos vectoriales a pequeñas tablas de valores. Esto permite ejecutar preguntas sobre tablas, formularios, facturas y páginas a dos columnas sin OCR ni modelos de visión, con un coste por página de menos de 0,05 MB frente a los aproximadamente 0,38 MB de una imagen.

Su relevancia actual radica en el equilibrio entre precisión y eficiencia: en el conjunto de pruebas propio del autor (939 preguntas sobre PDF digitales) alcanza un 86,7 %, frente al 87,4 % de Gemma-4-12B con imágenes y el 76,5 % del modelo base sin ajustar, pero entrega el primer token en 250 ms y la respuesta completa en 0,72 s, frente a 536 ms y 5,10 s respectivamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, 36 capas, hidden size 2.560, 32 cabezas de consulta y 8 de clave-valor (GQA, head size 128) |
| Parametros totales | 4.411.424.256 (4,4 B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens de arquitectura heredada del base (RoPE theta 5.000.000, sin escalado); entrenado en secuencias de hasta 8.000 tokens y probado hasta 40.000 tokens |
| Tipos de cuantizacion | No disponible (el autor indica que solo se ha probado BF16) |
| Idiomas soportados | Ingles (ingles de EE. UU.); no se han probado otros idiomas |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo de 17,7 GB; fichero BF16 de 8,8 GB) |

Datos adicionales: vocabulario de 151.936 tokens, incluidos los 236 tokens nuevos de posición y layout; caché KV de aproximadamente 144 KB por token en BF16 (40.000 tokens = 5,9 GB; 262.144 tokens = 38,7 GB). Entornos probados: transformers 5.x y vLLM 0.35 (nightly), únicamente en BF16. La configuración de generación recomendada es temperatura 0 (greedy); `generation_config.json` conserva los valores por defecto del modelo base (temperatura 0,7, top-p 0,8, top-k 20), que hay que sobrescribir.

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only idéntico en estructura a Qwen3-4B-Instruct-2507: 36 capas, 2.560 de dimensión oculta, 32 cabezas de consulta y 8 de clave-valor con attention de consulta agrupada, y head size de 128. El ajuste se realizó con LoRA de rango 32 sobre todas las capas lineales de atención y MLP, fusionado posteriormente en los pesos, más la ampliación del vocabulario en 236 filas de embeddings de entrada dedicadas a posiciones horizontales y verticales y marcadores de layout. La capa de salida no está atada a la de entrada y se mantiene igual a la del modelo base.

La entrada no son imágenes: `pdfnative` extrae la capa de texto del PDF, la emite como una línea por línea impresa, fragmenta tablas contiguas y convierte gráficos vectoriales en tablas de valores. El entrenamiento se apoyó en los datasets `next-tat/TAT-DQA` y `openai/gsm8k` (el segundo para preservar habilidades generales de razonamiento matemático). La salida son respuestas breves terminadas con una línea `Answer: ...`. El autor indica que también existen un adaptador LoRA de este modelo y un Qwen3-8B ajustado con dos semillas (ligeramente más preciso y más lento), aunque no están publicados.

## Capacidades

- Respuesta a preguntas sobre PDF digitales (document question answering) basada exclusivamente en la capa de texto, sin OCR ni imágenes de página.
- Extracción de información clave y de valores concretos en tablas, formularios rellenos, facturas, informes y artículos.
- Comprensión de layout mediante tokens posicionales y marcadores estructurales, incluyendo páginas a dos columnas.
- Lectura de gráficos vectoriales convertidos a tablas de valores de pequeño tamaño.
- Razonamiento matemático general preservado (GSM8K 94,5).
- Seguimiento de instrucciones preservado (IFEval 82,1), en línea con el modelo base (93,8 / 82,6).
- Comportamiento conversacional: el modelo está ajustado para responder en formato breve con línea final `Answer: ...` y admite temperatura 0.
- Capacidad de abstención: ante preguntas cuya respuesta no está en el documento responde `Not stated in the document` (83 % de los casos en el conjunto de prueba con respuestas eliminadas, con solo un 1,4 % de falsos positivos en preguntas contestables).
- Resistencia a texto oculto: instrucciones plantadas de forma invisible se siguieron en 0 de 60 casos.
- Integración con tooling estándar: transformers y vLLM sin código personalizado; compatible con text-generation-inference y con endpoints compatibles.

No se mencionan capacidades de visión, audio, tool calling o función de agente en la información disponible.

## Casos de uso

- **Automatización de back office de facturas y formularios**: el modelo extrae importes, fechas, NIF o campos de formulario rellenos a partir de PDFs digitales, sin coste de OCR ni una etapa de visión, lo que reduce el coste por documento y la latencia de primer token a 250 ms.
- **Preguntas y respuestas sobre informes financieros**: sobre tablas de contabilidad y estados financieros digitales, el modelo devuelve valores concretos y, si el dato no está presente, responde `Not stated in the document` en el 83 % de los casos, lo que reduce respuestas inventadas en un flujo automatizado.
- **RAG sobre corpus documental propio**: cada página consume menos de 0,05 MB de texto frente a 0,38 MB de imagen, de modo que un pipeline de recuperación y lectura a 40.000 tokens de contexto ocupa aproximadamente 5,9 GB de caché KV en BF16 y cabe junto a otros servicios en una sola GPU.
- **Servicio local o privado con documentos por página**: para volúmenes altos de PDF con gráficos vectoriales, `pdfnative` genera tablas de valores que el modelo consulta; el autor cifra 3,8 veces más páginas por segundo bajo carga que Gemma-4-12B con imágenes en la misma GPU.
- **Extracción de datos de artículos académicos en dos columnas**: el formato de tokens posicionales y marcadores de layout permite interpretar el orden de lectura y aislar tablas contiguas sin segmentación previa de imagen.
- **Clasificación y triaje de documentación**: para decidir si un PDF responde a una cuestión regulatoria o contractual y para localizar la cifra relevante, con la opción de reenviar a un modelo de visión únicamente las páginas marcadas como escaneadas o con imágenes (`doc.image_pages`).
- **Verificación de robustez frente a inyección de texto**: útil en entornos donde terceros puedan incrustar texto invisible; en la evaluación del autor el modelo no siguió ninguna de las 60 instrucciones plantadas.

## Benchmarks y rendimiento

| Benchmark | DocPdf-4B | Gemma-4-12B (imagenes) | Gemma-4-31B (imagenes) | Qwen3-4B-Instruct-2507 |
|---|---|---|---|---|
| Preguntas de test sobre PDF digitales (939) | 86,7 % | 87,4 % | No disponible | 76,5 % |
| Primer token, PDF de 1 pagina | 250 ms | 536 ms | No disponible | No disponible |
| Respuesta completa, PDF de 1 pagina | 0,72 s | 5,10 s | No disponible | No disponible |
| Conjunto mixto dificil (19 preguntas): correctas / tiempo | 17/19 · 0,38 s | No disponible | 17/19 · 4,04 s | No disponible |
| Abstención correcta (182 preguntas sin respuesta) | 83 % | No disponible | No disponible | No disponible |
| Instrucciones ocultas seguidas | 0 de 60 | No disponible | No disponible | No disponible |
| GSM8K | 94,5 | No disponible | No disponible | 93,8 |
| IFEval | 82,1 | No disponible | No disponible | 82,6 |

## Requisitos de hardware

- **Peso del modelo**: BF16 de 8,8 GB; repositorio de 17,7 GB. Solo se ha probado en BF16, no hay datos de cuantización.
- **VRAM para contexto**: 5,9 GB adicionales de caché KV a 40.000 tokens; hasta 38,7 GB si se usa la ventana completa de 262.144 tokens.
- **GPU recomendadas**: por tamaño de pesos, cabe en una sola GPU de 16 GB (por ejemplo RTX 4090 en BF16 con contexto moderado), en L40S o A100 40/80 GB; el autor indica que el uso previsto es una única GPU que conviva con otros modelos.
- **Despliegue**: `transformers` 5.x y `vLLM` 0.35 (nightly) probados, con `--max-model-len 40000`; el modelo declara compatibilidad con text-generation-inference y con endpoints compatibles. No se ha probado llama.cpp, Ollama ni TGI sobre este artefacto.
- **Preprocesado**: requiere `pdfnative` 0.3.0 (wheel incluido en el repositorio, todavía no publicado en PyPI), instalado con `pip install "pdfnative[dex] @ https://huggingface.co/umianta/DocPdf-4B/resolve/main/pdfnative/pdfnative-0.3.0-py3-none-any.whl"`.
- **Latencia y throughput**: 250 ms al primer token y 0,72 s para la respuesta completa en un PDF de una página; 0,38 s por pregunta en el conjunto mixto de 19 preguntas; 3,8 veces más páginas por segundo que Gemma-4-12B con imágenes bajo carga (mediciones del autor).
- **Ajuste de generación**: usar `temperature=0`; la configuración por defecto heredada está pensada para muestreo y degrada la evaluación. Con 300 tokens nuevos es suficiente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en PDF digitales | Entrada | Licencia |
|---|---|---|---|---|---|
| DocPdf-4B | 4,4 B | 262.144 (probado hasta 40k) | 86,7 % en 939 preguntas; 0,38 s/pregunta | Texto con tokens de posición | Apache-2.0 |
| Qwen3-4B-Instruct-2507 (base) | 4,4 B | 262.144 | 76,5 % en el mismo test | Texto plano | Apache-2.0 |
| Gemma-4-12B | No disponible | No disponible | 87,4 % en el mismo test; 5,10 s/respuesta | Imagen de página | No disponible |
| Gemma-4-31B | No disponible | No disponible | 17/19 en el conjunto mixto; 4,04 s/pregunta | Imagen de página | No disponible |

La ventaja de DocPdf-4B no es la precisión máxima, sino la relación entre precisión y coste: se sitúa 0,7 puntos por debajo de Gemma-4-12B con imágenes (dentro del ruido, según el autor) con menos de un tercio de los parámetros y una latencia de respuesta aproximadamente siete veces menor en una página, además de cumplir con Apache-2.0.

## Limitaciones y advertencias

- **Solo PDF digitales**: no procesa páginas escaneadas, fotografías de página ni imágenes rasterizadas, porque no existe capa de texto que leer; para esas páginas hay que enrutar a un modelo de visión. Tampoco está entrenado para lectura de texto manuscrito.
- **Solo inglés**: los idiomas distintos del inglés no se han probado; cualquier despliegue en castellano debe considerarse sin garantías.
- **Degradación en documentos largos**: mediciones internas indican que la precisión cae entre 32.000 y 128.000 tokens; para PDFs extensos hay que seleccionar páginas relevantes con `pdfnative.select_pages` y respetar el corte de 90.000 caracteres de texto.
- **Sesgos**: no se han publicado análisis de sesgos en la información disponible.
- **Alucinación**: aunque la tasa de abstención es del 83 % cuando la respuesta se ha eliminado del documento, el 1,4 % de las preguntas contestables recibe la respuesta de abstención, y no se documentan otras tasas de error por campo.
- **Dimensionado real de la ventana**: la ventana útil es menor de lo que sugiere el valor de 262.144 tokens de la arquitectura; 50 páginas ya superan los 40.000 tokens y la memoria de caché KV crece a aproximadamente 144 KB por token.
- **Entrenamiento y ajustes limitados**: entrenado en secuencias de hasta 8.000 tokens, solo probado en BF16, sin cuantizaciones evaluadas, y con la configuración de generación por defecto del modelo base en el repositorio, lo que obliga a sobrescribir temperatura y top-p en producción.
- **Dependencia de software no publicada**: `pdfnative` no está aún en PyPI; hay que instalar el wheel alojado en el propio repositorio y asegurar los dos parámetros de lectura (`mode="tok"`, `split_tables=True`, `charts=True`) que corresponden al régimen de entrenamiento.
- **Dominios sensibles**: el autor desaconseja expresamente su uso para decisiones legales, médicas o financieras sin revisión humana.
- **Repositorio nuevo y poco contrastado**: 2 descargas y 0 likes en el momento de la consulta; las cifras de rendimiento proceden de un único evaluador y no han sido replicadas de forma independiente.
- **Restricciones de licencia**: Apache-2.0, con uso comercial permitido; no se detalla si el modelo base Qwen3-4B-Instruct-2507 impone obligaciones adicionales más allá de la misma licencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/umianta/DocPdf-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Wheel de `pdfnative` en el repositorio: https://huggingface.co/umianta/DocPdf-4B/resolve/main/pdfnative/pdfnative-0.3.0-py3-none-any.whl
- Carpeta de `pdfnative` en el repositorio: https://huggingface.co/umianta/DocPdf-4B/tree/main/pdfnative
- Dataset TAT-DQA: https://huggingface.co/datasets/next-tat/TAT-DQA
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Paper arXiv referenciado en los metadatos: https://arxiv.org/abs/2207.11871
