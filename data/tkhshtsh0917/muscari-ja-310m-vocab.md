# tkhshtsh0917/muscari-ja-310m-vocab

## Resumen

muscari-ja-310m-vocab es un recuperador disperso (sparse retriever) para japones construido sobre el toolkit muscari y publicado por el desarrollador tkhshtsh0917. Convierte consultas y documentos en vectores dispersos de 102.400 dimensiones (una por token del vocabulario del encoder, al estilo SPLADE), pensados para indexarse en un indice invertido clasico. No es un modelo generativo: su unica tarea es la extraccion de caracteristicas para busqueda y recuperacion de informacion.

Parte del encoder denso cl-nagoya/ruri-v3-pt-310m (315M parametros), al que se le anadio una cabeza de lenguaje tomada de sbintuitions/modernbert-ja-310m (comparten tokenizer) antes del entrenamiento, ya que ruri-v3-pt-310m no incluye cabeza LM propia. El resultado se carga como SparseEncoder de Sentence Transformers y produce puntuaciones por producto escalar.

Su relevancia es doble: por un lado ofrece recuperacion dispersa en japones con pesos interpretables por termino, compatible con motores de busqueda con indice invertido; por otro, forma pareja con tkhshtsh0917/muscari-ja-310m-sae, entrenado con las mismas filas, perdida y pasos pero con otro tipo de dimensiones, lo que permite comparar ambas cabezas de forma controlada. La licencia es Apache 2.0 y el repo ocupa 1,3 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (ModernBERT) con cabeza de lenguaje dispersa tipo SPLADE sobre vocabulario de 102.400 tokens |
| Parametros totales | 315.304.960 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens por defecto; entrenado a 256 tokens; ampliable hasta 8.192 via max_seq_length |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria sentence-transformers) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de tipo ModernBERT (base ruri-v3-pt-310m) con una cabeza de lenguaje prestada de modernbert-ja-310m. La salida es un vector disperso de dimensionalidad igual al vocabulario (102.400), con los logits desplazados y 16 pesos conservados por posicion tras aplicar SPARSEUP. La similitud se calcula por producto escalar. Los prompts de consulta y documento son `検索クエリ: ` y `検索文書: ` (los mismos que los modelos ruri-v3), registrados como `query` y `document`.

El entrenamiento uso 352.000 filas de tupla consulta, positivo y cuatro negativos, muestreadas con semilla 42: 4 partes de Wikipedia QA, 3 de FAQ web y 3 de paginas web con consultas sinteticas. Tras el filtrado de falsos negativos quedaron 330.078 filas (139.195, 86.488 y 104.395 por fuente), leidas una vez y reutilizadas hasta completar 352.000 (11.000 pasos de 32). Los negativos de las filas de Wikipedia se tomaron al azar de los siete de cada fila de ruri-v3-dataset-ft; para mqa-ja y JFWIR se minaron con cl-nagoya/ruri-v3-310m desde un pool de hasta 400.000 documentos. Se descartaron 21.922 filas por no conservar cuatro negativos tras el filtro del profesor cl-nagoya/ruri-v3-reranker-310m (que puntuaba igual o mejor que el positivo), y en 30.164 filas se reemplazaron 40.778 negativos. La perdida es contrastiva in-batch con los cuatro negativos por fila, puntuaciones multiplicadas por 0,2, a 256 tokens como maximo.

## Capacidades

- Recuperacion dispersa en japones: genera vectores dispersos interpretables por termino para indexacion invertida.
- Extraccion de caracteristicas (feature-extraction) para consultas y documentos mediante prompts dedicados.
- Puntuacion por producto escalar entre consultas y documentos.
- Recorte de vectores a los mayores pesos en tiempo de busqueda (por ejemplo, 64 pesos por consulta y 256 por documento).
- Soporte de textos largos hasta 8.192 tokens mediante configuracion.
- Integracion con Sentence Transformers y con el toolkit muscari.
- Compatible con text-embeddings-inference y endpoints.
- No dispone de generacion de texto, tool calling, agentes ni vision: es exclusivamente un recuperador.

## Casos de uso

- Motor de busqueda documental en japones: indexar los vectores dispersos en un indice invertido y recuperar por coincidencia de terminos ponderada, aprovechando la interpretabilidad de los pesos.
- Busqueda semantica en FAQ corporativas: entrenado con pares de FAQ web (mqa-ja), encaja en la recuperacion de respuestas a preguntas frecuentes de atencion al cliente.
- Recuperacion aumentada (RAG) sobre corpus japoneses: generar los vectores de los fragmentos y de la consulta para alimentar un generador con los pasajes mas relevantes.
- Busqueda en articulos de Wikipedia en japones: las filas de Wikipedia QA del entrenamiento lo hacen adecuado para preguntas factuales sobre ese dominio.
- Filtrado y deduplicacion de documentos: comparar documentos entre si mediante producto escalar de sus vectores dispersos.
- Recuperacion de segunda fase combinada con un reranker: usar el recorte a 64/256 pesos para una primera fase rapida y refinar despues con cl-nagoya/ruri-v3-reranker-310m.
- Experimentacion comparativa de cabezas dispersas: contrastar con muscari-ja-310m-sae, entrenado con las mismas condiciones, para evaluar el efecto del tipo de dimension.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 315M parametros en fp16, aproximadamente 0,7 GB de pesos; en fp32, unos 1,3 GB. El indice invertido y los vectores dispersos ocupan memoria adicional aparte.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre para inferencia en fp16; A100, H100 o RTX 4090 sobran para este tamano.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060 o superiores.
- Opciones de despliegue: Sentence Transformers, el toolkit muscari (load_model o SparseEncoder), text-embeddings-inference y endpoints compatibles.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| muscari-ja-310m-vocab | 315M | 512 por defecto (hasta 8.192) | Disperso (SPLADE) | Apache 2.0 | Hugging Face |
| tkhshtsh0917/muscari-ja-310m-sae | 315M (mismo encoder) | 512 por defecto (hasta 8.192) | Disperso (dimensiones SAE) | Apache 2.0 | Hugging Face |
| cl-nagoya/ruri-v3-pt-310m | 315M | no disponible | Denso (encoder) | no disponible en la informacion | Hugging Face |
| cl-nagoya/ruri-v3-310m | no disponible | no disponible | Denso (recuperador) | no disponible en la informacion | Hugging Face |

## Limitaciones y advertencias

- Solo japones: no se ha entrenado ni evaluado para otros idiomas.
- Es un recuperador, no un generador: no produce texto, no razona ni ejecuta herramientas.
- Riesgo de falsos negativos residual: el filtrado con el profesor elimino parte, pero pueden persistir negativos mal etiquetados en el entrenamiento.
- Sesgos de dominio: el corpus se compone de Wikipedia, FAQ web y paginas web; el rendimiento puede degradarse en dominios muy distintos (juridico, medico, tecnico especializado).
- Longitud: entrenado a 256 tokens y evaluado por defecto a 512; textos mas largos requieren ajustar max_seq_length y pueden no estar bien calibrados.
- Licencias de datos: mqa-ja y JFWIR se usan bajo las licencias que declaran sus editores, que no son concesiones de los propietarios de las paginas originales; conviene revisar el uso comercial de datos derivados.
- Requiere instalar muscari o usar trust_remote_code para cargar la cabeza; sin ello Sentence Transformers rechaza la carpeta.
- Compatibilidad de versiones: los ajustes de la cabeza se guardan con nombres de muscari 0.2; con 0.1.x hay que cargar la revision muscari-0.1.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tkhshtsh0917/muscari-ja-310m-vocab
- Modelo hermano (SAE): https://huggingface.co/tkhshtsh0917/muscari-ja-310m-sae
- Repositorio del toolkit muscari: https://github.com/tkhshtsh0917/muscari
- Documentacion de muscari (guia de motor de busqueda): https://tkhshtsh0917.github.io/muscari/guides/search-engine/
- Encoder base: https://huggingface.co/cl-nagoya/ruri-v3-pt-310m
- Modelo del que se toma la cabeza: https://huggingface.co/sbintuitions/modernbert-ja-310m
- Dataset de entrenamiento principal: https://huggingface.co/datasets/cl-nagoya/ruri-v3-dataset-ft
- Dataset mqa-ja: https://huggingface.co/datasets/hpprc/mqa-ja
- Dataset JFWIR: https://huggingface.co/datasets/hotchpotch/JFWIR
