# osam36b/mt5-arabic-summarizer

## Resumen

mt5-arabic-summarizer es un modelo de generacion de texto especializado en resumen automatico de textos en arabe, desarrollado por el usuario osam36b. Se trata de un fine-tuning de google/mt5-small (300 millones de parametros) sobre el corpus AGS-Corpus, un conjunto de datos de articulos de noticias en arabe con pares texto-resumen. El modelo resuelve la tarea concreta de generar resumenes concisos a partir de articulos en arabe, un nicho con relativamente pocas alternativas open source de calidad.

El modelo emplea una arquitectura encoder-decoder de tipo T5 multilingue (mT5) y se distribuye bajo licencia MIT, lo que permite uso comercial sin restricciones significativas. Su relevancia radica en que cubre una tarea y un idioma poco atendidos por los modelos genericos: la mayoria de los LLM modernos tienen un rendimiento desigual en arabe, y este modelo ofrece una solucion ligera (300M de parametros, 0.6 GB en el repositorio) para resumen de noticias en ese idioma.

Con un ROUGE-1 de 0.2053 y un ROUGE-L de 0.1706 sobre una muestra de evaluacion del AGS-Corpus, el modelo se posiciona como una herramienta practica para prototipos y pipelines de resumen en arabe, aunque con margen de mejora evidente si se amplia el entrenamiento a todo el corpus.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5) |
| Parametros totales | 300.176.768 (300M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrenado con max_length=96 en la entrada) |
| Tipos de cuantizacion | No disponible (pesos en safetensors, fp32) |
| Idiomas soportados | Arabe (ar) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Modelo base | google/mt5-small |
| Parametros entrenados | 44.1 millones (embeddings y lm_head congelados) |
| Tamano del repositorio | 0.6 GB |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de google/mt5-small, un transformer encoder-decoder multilingue de la familia T5 con 300 millones de parametros. Durante el ajuste se congelaron las capas de embedding y la cabeza de lenguaje (lm_head), entrenando unicamente 44,1 millones de parametros. El entrenamiento se realizo en precision fp32 con el optimizador AdamW, tasa de aprendizaje 3e-4 y un batch efectivo de 8, durante 2 epocas (7.126 pasos de entrenamiento).

Los datos de entrenamiento provienen de AGS-Corpus (141.467 pares texto/resumen), del que se utilizaron 28.500 textos de entrenamiento y 1.500 de evaluacion aislados. La entrada se construye con el prefijo "summarize: " seguido del texto, truncado a 96 tokens, y los resumenes se generan con max_length=32 y num_beams=2. No se menciona el uso de RLHF, DPO ni tecnicas de alineacion adicionales; el ajuste es puramente supervisado sobre pares de resumen.

## Capacidades

- Generacion de resumenes de textos en arabe, especialmente articulos de noticias y prensa escrita.
- Salida en formato texto libre, con resumenes de hasta 32 tokens en la configuracion de referencia.
- Soporte de la tarea estandar de summarization en el pipeline de Hugging Face transformers.
- Compatibilidad con AutoTokenizer y AutoModelForSeq2SeqLM de la libreria transformers.
- No dispone de tool calling, function calling ni capacidades de agente.
- No dispone de modo de razonamiento explicito ni etiquetas think.
- No dispone de capacidades multimodales (vision, audio).
- Capacidad multilingue limitada al arabe en la practica, aunque el modelo base mT5 es multilingue.

## Casos de uso

- Resumen de noticias en arabe: el modelo puede condensar articulos de prensa en resumenes breves de 32 tokens, adecuado para boletines automaticos o feeds de actualidad donde se requiere una sintesis rapida de cada pieza informativa.
- Agregadores de contenido arabe: integrado en un pipeline que ingiere articulos de medios arabes y genera un resumen por articulo para listados, newsletters o notificaciones push, aprovechando su ligereza (0.6 GB) para despliegue en servidores modestos.
- Preprocesamiento para busqueda y recuperacion: generar resumenes indexables de documentos largos en arabe para mejorar la precision de motores de busqueda o sistemas RAG, usando el resumen como representacion compacta del documento.
- Moderacion y clasificacion de contenido: producir resúmenes de articulos o comentarios largos en arabe para que un clasificador posterior (o un revisor humano) evalue el contenido con menos texto que leer.
- Prototipado academico y de investigacion: servir como baseline reproducible para experimentos de resumen en arabe, dado que el modelo, los datos (AGS-Corpus) y la configuracion de entrenamiento estan documentados y la licencia MIT facilita la reutilizacion.
- Traduccion asistida con resumen previo: en flujos donde se traduce contenido arabe a otro idioma, generar primero un resumen en arabe reduce el coste de traduccion y permite decidir que documentos completos merecen traduccion integral.
- Generacion de titulares y snippets: adaptar la salida del modelo (con ajuste de max_length y decodificacion) para producir titulares o extractos cortos en portales de contenido arabe.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo sobre una muestra de evaluacion del AGS-Corpus (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| ROUGE-1 | 0.2053 |
| ROUGE-2 | 0.1016 |
| ROUGE-L | 0.1706 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,2 GB para los pesos (300M de parametros) mas el overhead de activaciones y tokenizador; en la practica, entre 1,5 y 2 GB.
- VRAM estimada en fp16/bf16: aproximadamente 0,6 GB de pesos, con un total de uso en torno a 1 GB.
- Cabe en cualquier GPU consumer moderna: RTX 3060, RTX 4060, RTX 4090, e incluso en GPUs con 4 GB de VRAM. Tambien puede ejecutarse en CPU con latencia aceptable para textos cortos.
- GPU recomendadas para produccion: T4, L4 o A10 son suficientes; A100 y H100 no son necesarias dado el tamano del modelo.
- Opciones de despliegue: transformers (referencia), vLLM (soporte de modelos encoder-decoder limitado, verificar version), TGI, y exportacion a ONNX. Para CPU, es posible convertir a GGUF mediante herramientas de la comunidad, aunque no se documenta oficialmente.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Con 300M de parametros y salidas de 32 tokens, se espera una latencia de decenas de milisegundos por resumen en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ROUGE en arabe | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mt5-arabic-summarizer | 300M | No disponible (entrada de 96 tokens en entrenamiento) | ROUGE-1 0.2053 / ROUGE-L 0.1706 | MIT | Hugging Face |
| google/mt5-small (base, sin fine-tuning) | 300M | 512 tokens (configuracion mT5) | No disponible | Apache 2.0 | Hugging Face |
| AraT5 / AraT5-base | 110M-300M | 512 tokens | No disponible en la informacion | Apache 2.0 | Hugging Face |
| Modelos LLM genericos (p. ej. familias multilingues de 7B+) | 7B o superior | 4K-128K tokens | No disponible en la informacion | Variables | Hugging Face |

La comparativa se limita a caracteristicas estructurales; no se dispone de resultados de benchmarks comparativos directos en la informacion proporcionada. Frente a un LLM generico multilingue, este modelo es ordenes de magnitud mas ligero y barato de ejecutar, a costa de un ambito de aplicacion mucho mas restringido (solo resumen en arabe) y de una calidad inferior en tareas genericas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos, pero el entrenamiento sobre AGS-Corpus (articulos de noticias en arabe) puede introducir sesgos de dominio y de estilo periodistico.
- Riesgo de alucinacion: como todo modelo generativo, puede producir contenido no presente en el texto fuente; el autor indica que el comportamiento actual es mas cercano a un resumen extractivo con mejoras graduales hacia la parafrasis.
- Limitacion de contexto: la entrada se trunca a 96 tokens durante el entrenamiento, por lo que textos mas largos pierden informacion; el modelo no esta disenado para documentos extensos sin fragmentacion previa.
- Limitacion de idioma: entrenado exclusivamente en arabe; su uso en otros idiomas no esta soportado ni evaluado.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, con la obligacion habitual de incluir el aviso de copyright y la licencia.
- Caveats para produccion: los resultados de ROUGE no estan verificados de forma independiente; el entrenamiento se realizo con solo 28.500 textos de los 141.467 del corpus y 2 epocas, por lo que el rendimiento puede mejorar sustancialmente con un entrenamiento completo. El prefijo "summarize: " es obligatorio en la entrada y la configuracion max_length=96 debe respetarse para obtener resultados consistentes.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, lo que indica ausencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/osam36b/mt5-arabic-summarizer
- Modelo base: https://huggingface.co/google/mt5-small
- Dataset AGS-Corpus: https://huggingface.co/datasets/FahdSeddik/AGS-Corpus
- Demo (Space): https://huggingface.co/spaces/osam36b/Arabic_Text_Summarizer
