# smmahia/fake-news-bert

## Resumen

`fake-news-bert` es un clasificador de texto en inglés desarrollado por el usuario smmahia como proyecto de curso (CSE466, Grupo 02). Se trata de un fine-tuning de `google-bert/bert-base-uncased` para la tarea de clasificación binaria de titulares: etiqueta 0 para noticias reales y etiqueta 1 para noticias falsas. El modelo forma parte de un sistema multimodal más amplio que combina la puntuación del clasificador BERT con señales de CLIP (`openai/clip-vit-base-patch32`) mediante una regresión logística cuyos pesos se distribuyen en un fichero `fusion.json` independiente.

El modelo resuelve un problema acotado: la detección de desinformación en titulares de Reddit extraídos del conjunto de datos Fakeddit (Nakamura, Levy y Wang, 2020). Con 109,5 millones de parámetros y una arquitectura transformer encoder estándar (BERT base), el modelo está pensado como herramienta de cribado, no como verificador de hechos. Su relevancia es limitada y fundamentalmente académica: el repositorio no registra descargas ni interacciones, y la model card lo presenta explícitamente como un proyecto de curso.

La arquitectura es la de BERT base sin modificar (12 capas, 768 dimensiones ocultas, 12 cabezas de atención), con una cabeza de clasificación secuencial de dos etiquetas. El contexto máximo es de 512 tokens, suficiente para titulares pero no para artículos completos. El modelo solo soporta inglés y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base), 12 capas, 768 dimensiones ocultas, 12 cabezas de atencion |
| Parametros totales | 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (limite estandar de BERT base) |
| Tipos de cuantizacion | no disponible (el autor no publica variantes cuantizadas; al ser un modelo de 109 M de parametros es convertible a GGUF/ONNX con herramientas externas) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers); repo de 0,4 GB |
| Tarea | Clasificacion de texto binaria (real = 0, fake = 1) |
| Modelo base | google-bert/bert-base-uncased |
| Vocabulario | 30.522 tokens (WordPiece, sin distincion de mayusculas) |
| Fichero auxiliar | `fusion.json` con pesos de regresion logistica para la fusion multimodal |

## Arquitectura y entrenamiento

El modelo es un fine-tuning completo de `bert-base-uncased`, un transformer encoder bidireccional con 12 capas, 768 dimensiones ocultas, 12 cabezas de atencion y aproximadamente 110 millones de parametros. Sobre la representacion del token `[CLS]` se aplica una cabeza de clasificacion lineal con dos salidas (real/fake). No se emplean innovaciones arquitectonicas adicionales: no hay decodificacion especulativa, atencion lineal ni mecanismos de mezcla de expertos, ya que se trata de un modelo discriminativo y no generativo.

El entrenamiento se realizo sobre una muestra balanceada del dataset Fakeddit, dividida en 70 % entrenamiento, 15 % validacion y 15 % test. BERT se ajusto unicamente con las particiones de entrenamiento; los pesos de fusion (`fusion.json`) se ajustaron exclusivamente sobre la particion de validacion, y el pequeno clasificador sobre embeddings de CLIP que usa la Fusion B se entreno con los posts de entrenamiento. CLIP no se entrena en ningun momento. La evaluacion final se hizo una sola vez sobre 5.582 posts de test cuya imagen pudo descargarse. No se documentan en la model card el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a un clasificador de este tipo).

## Capacidades

- Clasificacion binaria de titulares en ingles: devuelve una puntuacion de probabilidad para las clases real (0) y fake (1).
- Deteccion de desinformacion en titulares de Reddit, incluyendo satira y fotos editadas dentro de la categoria "fake" segun la taxonomia de Fakeddit.
- Integracion multimodal mediante el fichero `fusion.json`: combina la puntuacion de BERT con la similitud imagen-texto de CLIP y con embeddings de CLIP para producir un veredicto final (Fusion B).
- Extraccion de embeddings de texto a traves de la representacion `[CLS]` o de las representaciones por token, utilizable para otras tareas de clasificacion o similitud.
- No soporta generacion de texto, razonamiento multi-paso, tool calling, function calling ni comportamiento agentico.
- No dispone de modo thinking, vision nativa ni procesamiento de audio. La componente visual del sistema reside en CLIP, no en este modelo.
- Capacidad multilingue nula: solo ingles.

## Casos de uso

- Cribado previo de titulares en agregadores de noticias: el modelo puede puntuar titulares en ingles y marcar aquellos con alta probabilidad de ser falsos para revision humana posterior. Es adecuado por su bajo coste computacional (109 M de parametros) y su latencia reducida en CPU.
- Moderacion de contenido en foros y comunidades tipo Reddit: dado que se entreno sobre Fakeddit, se ajusta bien al registro y la estructura de titulares de Reddit, y puede integrarse en pipelines de moderacion asistida.
- Sistema multimodal de verificacion con imagenes: combinado con CLIP y los pesos de `fusion.json`, permite construir un clasificador que evalua conjuntamente titular e imagen, alcanzando un F1 de 0,9063 en el conjunto de test del autor.
- Investigacion academica sobre desinformacion: sirve como linea base reproducible para experimentos de deteccion de fake news en ingles, con metricas documentadas y dataset publico de referencia.
- Etiquetado asistido de corpus: puede preetiquetar grandes volumenes de titulares para acelerar la anotacion manual en proyectos de construccion de datasets.
- Filtro en herramientas de monitorizacion de medios: integrado en un pipeline de ingesta, puede priorizar titulares sospechosos antes de un analisis mas profundo por parte de verificadores.
- Extraccion de embeddings para clustering de noticias: las representaciones del encoder permiten agrupar titulares por tematica o similitud semantica en tareas de analisis editorial.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 5.582 posts de test de Fakeddit (clase positiva: fake):

| Modelo | Accuracy | Precision | Recall | F1 | ROC-AUC |
|---|---|---|---|---|---|
| TF-IDF + LogReg (linea base texto) | 0,8174 | 0,8304 | 0,7973 | 0,8135 | 0,8998 |
| BERT (solo texto) | 0,8796 | 0,8954 | 0,8594 | 0,8770 | 0,9492 |
| CLIP similitud (solo emparejamiento imagen-texto) | 0,6646 | 0,6695 | 0,6489 | 0,6590 | 0,7084 |
| CLIP embeddings (imagen + titular) | 0,8948 | 0,8971 | 0,8917 | 0,8944 | 0,9613 |
| Fusion A: BERT + similitud CLIP | 0,8839 | 0,8972 | 0,8669 | 0,8818 | 0,9372 |
| Fusion B: BERT + similitud CLIP + embeddings CLIP | 0,9063 | 0,9055 | 0,9071 | 0,9063 | 0,9666 |

El modelo BERT por si solo alcanza un F1 de 0,8770 y un ROC-AUC de 0,9492, superando claramente a la linea base TF-IDF. La fusion multimodal (Fusion B) mejora el F1 hasta 0,9063. No se han publicado resultados en benchmarks estandar como MMLU, HumanEval o GSM8K, que no aplican a un clasificador discriminativo.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,45 GB (109 M de parametros x 4 bytes), mas el overhead de activaciones y del tokenizador.
- VRAM estimada en FP16: aproximadamente 0,22 GB. En INT8: aproximadamente 0,11 GB.
- Cabe holgadamente en cualquier GPU consumer, incluidas GTX 1050 Ti, RTX 2060, RTX 3060, RTX 4090, e incluso en CPU para cargas moderadas.
- GPU recomendadas para alto throughput: A100, H100 o L4 para servir lotes grandes; para uso individual, cualquier GPU con al menos 2 GB de VRAM es suficiente.
- Opciones de despliegue: `transformers` con `pipeline("text-classification")`, Text Embeddings Inference (TEI) del ecosistema Hugging Face, ONNX Runtime, o conversion a GGUF para llama.cpp aunque el soporte de BERT en llama.cpp es limitado. Tambien es compatible con endpoints de Hugging Face (`endpoints_compatible`).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano del modelo, se espera una latencia de milisegundos por titular en GPU moderna y decenas de milisegundos en CPU, pero el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| smmahia/fake-news-bert | 109,5 M | 512 tokens | Clasificacion fake/real en ingles | Apache 2.0 | Hugging Face, 0 descargas |
| google-bert/bert-base-uncased | 110 M | 512 tokens | Modelo base generico (MLM) | Apache 2.0 | Hugging Face, ampliamente usado |
| roberta-base (fine-tunes de fake news) | ~125 M | 512 tokens | Clasificacion de texto | MIT / Apache 2.0 segun variante | Multiples fine-tunes comunitarios |
| DeBERTa-v3-base (fine-tunes de fake news) | ~184 M | 512 tokens | Clasificacion de texto | MIT | Multiples fine-tunes comunitarios |

La comparativa con alternativas especificas de deteccion de fake news no esta disponible en la informacion proporcionada, ya que no se han localizado modelos directamente comparables con metricas publicadas sobre Fakeddit en la busqueda realizada. Frente al BERT base original, este modelo anade la cabeza de clasificacion y el sistema de fusion multimodal; frente a variantes como RoBERTa o DeBERTa, no hay datos que permitan establecer una comparacion de rendimiento.

## Limitaciones y advertencias

- Herramienta de cribado, no verificador de hechos: la propia model card advierte que es "una ayuda para el cribado, no un verificador de hechos".
- Sesgo de dominio: entrenado sobre titulares de Reddit en ingles, donde "fake" incluye satira y fotos editadas; puede fallar en titulares de prensa convencional.
- Solo ingles: no soporta otros idiomas.
- Ventana de contexto de 512 tokens: adecuada para titulares, insuficiente para cuerpos de articulo completos.
- Riesgo de falsos positivos y falsos negativos en titulares ordinarios que no pertenecen a la distribucion de Fakeddit.
- El sistema completo requiere CLIP y el fichero `fusion.json`; el modelo BERT por si solo no reproduce los resultados de Fusion B.
- La evaluacion se realizo una unica vez sobre 5.582 posts de test con imagen descargable, lo que introduce un sesgo de seleccion respecto al dataset original.
- Sin uso comercial verificado: aunque la licencia es Apache 2.0, el modelo es un proyecto de curso sin mantenimiento ni validacion en produccion.
- Cero descargas y cero interacciones en Hugging Face: no hay evidencia de uso real ni de validacion independiente.
- No apto para generacion de texto, agentes, tool calling ni tareas multimodales directas (la vision reside en CLIP, no en este modelo).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/smmahia/fake-news-bert
- Modelo base BERT: https://huggingface.co/google-bert/bert-base-uncased
- Modelo CLIP utilizado en la fusion: https://huggingface.co/openai/clip-vit-base-patch32
- Dataset Fakeddit (repositorio): https://github.com/entitize/Fakeddit
- Paper Fakeddit (Nakamura, Levy y Wang, 2020, LREC): no disponible como enlace directo en la informacion proporcionada
- Paper BERT (Devlin et al., 2019): no disponible como enlace directo en la informacion proporcionada
- Paper CLIP (Radford et al., 2021): no disponible como enlace directo en la informacion proporcionada
