# tkhshtsh0917/muscari-ja-310m-vocab

## Resumen

muscari-ja-310m-vocab es un recuperador disperso (sparse retriever) para japones desarrollado por tkhshtsh0917 y publicado como modelo de referencia del toolkit muscari. Convierte consultas y documentos en vectores dispersos de 102.400 dimensiones, una por cada token del vocabulario del codificador, siguiendo el esquema SPLADE. Esta pensado para alimentar indices invertidos en motores de busqueda, no para generacion de texto.

El modelo parte del codificador denso cl-nagoya/ruri-v3-pt-310m (315M parametros) y le anade una cabeza de lenguaje tomada de sbintuitions/modernbert-ja-310m, que comparte tokenizador, antes del entrenamiento. Se afina sobre 330.078 filas de pares consulta-documento provenientes de Wikipedia, FAQ web y paginas web con consultas sinteticas, con un maximo de 16 pesos activos por posicion tras SPARSEUP.

Su relevancia es doble: por un lado ofrece recuperacion dispersa de calidad en japones con solo 310M de parametros, apta para despliegues con recursos limitados; por otro, sirve como referencia reproducible frente a su hermano muscari-ja-310m-sae, entrenado con los mismos datos, perdida y pasos, lo que permite comparar ambos tipos de cabeza en igualdad de condiciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT) con cabeza de lenguaje para recuperacion dispersa estilo SPLADE |
| Parametros totales | 315.304.960 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens por defecto; entrenado a 256 tokens por texto; configurable hasta 8.192 |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria sentence-transformers) |

## Arquitectura y entrenamiento

El modelo es un codificador transformer de tipo ModernBERT de 315M parametros (ruri-v3-pt-310m) al que se le injerta la cabeza de lenguaje de sbintuitions/modernbert-ja-310m, que comparte tokenizador. La salida es un vector disperso de 102.400 dimensiones (el tamano del vocabulario), con los logits desplazados y truncados a 16 pesos activos por posicion tras aplicar SPARSEUP. La similitud se calcula por producto escalar y se usan los prefijos de prompt `検索クエリ: ` y `検索文書: ` (registrados como `query` y `document`), heredados de la familia ruri-v3.

El entrenamiento uso 352.000 filas iniciales (330.078 tras filtrar falsos negativos) con una consulta, un positivo y cuatro negativos por fila, muestreados con semilla 42: cuatro partes de Wikipedia QA, tres de FAQ web y tres de paginas web con consultas sinteticas. Los negativos se minaron con cl-nagoya/ruri-v3-310m y se filtraron con cl-nagoya/ruri-v3-reranker-310m para descartar falsos negativos. La perdida es contrastiva in-batch con los cuatro negativos por fila (puntuaciones multiplicadas por 0.2), 11.000 pasos de 32 consultas, learning rate 2e-5 con decaimiento lineal tras un 5% de warm-up, weight decay 0.01, gradientes recortados a 1, float32 y regularizacion FLOPS sobre consultas y documentos (3,33e-5, elevada cuadraticamente durante el primer 30% de los pasos). El desplazamiento de logits es 8,31, el percentil 99,9 de los logits de la cabeza sobre 256 textos de entrenamiento antes de entrenar.

## Capacidades

- Recuperacion dispersa de informacion en japones: genera vectores dispersos aptos para indices invertidos.
- Codificacion asimetrica de consultas y documentos mediante prefijos de prompt dedicados.
- Busqueda lexica-semantica hibrida: al ser disperso, combina coincidencia de terminos con senal semantica aprendida.
- Truncado de dimensiones en tiempo de busqueda (por ejemplo, 64 pesos por consulta y 256 por documento) para controlar coste y latencia.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es exclusivamente un modelo de embeddings para recuperacion.
- Capacidad multilingue limitada al japones.

## Casos de uso

- Motor de busqueda interno en japones: indexar documentos corporativos como vectores dispersos y recuperar con indices invertidos, aprovechando la eficiencia de la recuperacion lexica sobre infraestructura existente.
- Busqueda en bases de conocimiento y FAQ: las filas de entrenamiento incluyen FAQ web (mqa-ja), por lo que el modelo esta ajustado para emparejar preguntas de usuarios con respuestas canonicas.
- Recuperacion aumentada (RAG) sobre documentacion tecnica en japones: el recuperador devuelve pasajes candidatos que luego alimentan a un modelo generativo, con contexto de hasta 8.192 tokens configurable para documentos largos.
- Busqueda web y de articulos enciclopedicos: entrenado con Wikipedia QA y paginas web con consultas sinteticas, adecuado para recuperar pasajes de articulos a partir de consultas naturales.
- Filtrado y deduplicacion de documentos: los vectores dispersos permiten comparar documentos por producto escalar para detectar duplicados onear-duplicates en corpus japoneses.
- Investigacion sobre recuperacion dispersa: sirve como referencia reproducible para comparar cabezas de vocabulario frente a cabezas SAE (su hermano muscari-ja-310m-sae) con identico entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 315M parametros; en float32 ocupa aproximadamente 1,3 GB de pesos, en float16 unos 0,65 GB y en int8 unos 0,35 GB (estimaciones a partir del tamano del repo de 1,3 GB, no datos publicados).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre; A100, H100 o RTX 4090 son mas que suficientes y permiten lotes grandes.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060 o superiores.
- Opciones de despliegue: la model card menciona text-embeddings-inference y endpoints compatibles; la carga requiere el paquete muscari (`pip install "muscari[retrieval] @ git+https://github.com/tkhshtsh0917/muscari@v0.1.4"`) o `SparseEncoder` con `trust_remote_code=True`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| muscari-ja-310m-vocab | 315M | 512 por defecto (hasta 8.192) | Disperso (vocabulario, SPLADE) | Apache 2.0 | Hugging Face |
| muscari-ja-310m-sae | 315M (mismo codificador) | 512 por defecto (hasta 8.192) | Disperso (cabeza SAE) | no disponible | Hugging Face |
| cl-nagoya/ruri-v3-pt-310m | 315M | no disponible | Denso | no disponible | Hugging Face |

El modelo hermano muscari-ja-310m-sae comparte codificador, datos, perdida y pasos, diferenciandose solo en el tipo de cabeza, lo que lo convierte en la comparacion mas directa. Frente a ruri-v3-pt-310m, la diferencia es el paradigma de recuperacion: denso frente a disperso.

## Limitaciones y advertencias

- Solo soporta japones; su uso en otros idiomas no esta validado.
- Es un modelo de recuperacion, no de generacion: no responde preguntas ni produce texto.
- Riesgo de recuperacion de pasajes irrelevantes cuando la consulta usa vocabulario ausente del entrenamiento; los negativos se filtraron con un reranker, pero pueden persistir falsos negativos.
- Los documentos de mqa-ja y JFWIR se truncaron a 2.000 caracteres durante el entrenamiento, lo que puede afectar a documentos mas largos.
- La licencia Apache 2.0 cubre el modelo, pero los datasets de entrenamiento tienen licencias propias (CC BY-SA, CC0, ODC-By, entre otras) que conviene revisar para uso comercial.
- La carga requiere instalar muscari o usar `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio.
- No se han publicado benchmarks, por lo que el rendimiento real en produccion debe validarse con el corpus objetivo.
- El truncado de dimensiones en busqueda (64/256 pesos) reduce el recall; debe calibrarse segun el caso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tkhshtsh0917/muscari-ja-310m-vocab
- Modelo hermano con cabeza SAE: https://huggingface.co/tkhshtsh0917/muscari-ja-310m-sae
- Toolkit muscari: https://github.com/tkhshtsh0917/muscari
- Guia de busqueda con motor: https://tkhshtsh0917.github.io/muscari/guides/search-engine/
- Codificador base: https://huggingface.co/cl-nagoya/ruri-v3-pt-310m
- Dataset ruri-v3: https://huggingface.co/datasets/cl-nagoya/ruri-v3-dataset-ft
- Dataset mqa-ja: https://huggingface.co/datasets/hpprc/mqa-ja
- Dataset JFWIR: https://huggingface.co/datasets/hotchpotch/JFWIR
