# ongilLabs/edu-v1

## Resumen

edu-v1 es un modelo de embeddings de frases en ingles desarrollado por ongilLabs, concebido especificamente para emparejar descripciones breves de intereses de estudiantes (por ejemplo, "biologia pero con ordenadores") con pasajes descriptivos de programas universitarios de grado. Se trata de un fine-tune de BAAI/bge-base-en-v1.5, sobre el que se ha ajustado unicamente la parte superior del encoder, y constituye el modelo por defecto del pipeline de recuperacion edu-embedding, orientado a un producto de orientacion universitaria para estudiantes de IB.

Arquitectura BERT base de 12 capas con tamano oculto 768 y 109.482.240 parametros reales (segun safetensors), salida de 768 dimensiones con pooling CLS y normalizacion L2, similitud coseno y una ventana maxima de 512 tokens en minusculas. El modelo esta pensado para ranking de pasajes dentro de un pipeline de recuperacion que combine busqueda densa con busqueda por palabras clave.

Su relevancia actual es limitada y muy de nicho: es un modelo pequeno, solo en ingles, con 32 descargas y cero likes, entrenado sobre un corpus privado de programas de universidades del Reino Unido, Hong Kong y Singapur. Su interes tecnico esta en que demuestra un ajuste quirurgico de solo las cuatro capas superiores, lo que reduce coste de entrenamiento y mantiene gran parte del comportamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT base (transformer encoder), 12 capas, hidden size 768 |
| Parametros totales | 109.482.240 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (entrada maxima, texto en minusculas) |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones publicadas; al ser BERT base de ~110M es viable en FP16, INT8 e INT4 mediante herramientas estandar) |
| Idiomas soportados | ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria sentence-transformers) |

## Arquitectura y entrenamiento

El modelo es un encoder BERT base de 12 capas con hidden size 768, salida de 768 dimensiones mediante pooling CLS y normalizacion L2, con similitud coseno como metrica. La model card no nombra explicitamente el modelo base, pero el autor verifico la comparacion directa de pesos: la capa de embeddings y las capas 0 a 7 son identicas bit a bit a BAAI/bge-base-en-v1.5, mientras que las capas 8 a 11 difieren entre un 1,1% y un 1,6% en norma de Frobenius relativa, y el modelo completo difiere un 0,6%. Esto encaja con un fine-tune exclusivo de las cuatro capas superiores, lo que explica que edu-v1 permanezca muy proximo a su modelo base.

El entrenamiento, segun la descripcion del autor y sin codigo ni log publicados, uso tripletas de consulta, pasaje positivo y pasaje negativo, con negativos en tres niveles (distinto cluster, mismo cluster y programas estrechamente relacionados). La perdida combina TripletLoss con peso 0,7, una perdida de alineamiento hacia un modelo profesor con peso 0,2 (las descripciones anteriores nombran BGE-base o "un modelo profesor mayor") y una perdida de varianza contra el colapso con peso 0,1. Las tripletas de fine-tuning son privadas; existen dos conjuntos candidatos generados a partir del corpus con consultas plantilla, que cubren el 97,7% y el 99,6% de los pasajes del corpus. El segundo (ongil-v1) contiene 22.394 tripletas, cifra declarada al publicarse edu-v1, por lo que es el conjunto de entrenamiento mas probable. Las consultas son generadas por plantilla, no recogidas de estudiantes reales.

## Capacidades

- Generacion de embeddings de frases en ingles para similitud semantica y recuperacion (retrieval).
- Ranking de pasajes frente a consultas cortas, orientado a descripciones de programas universitarios.
- Extraccion de caracteristicas (feature-extraction) mediante sentence-transformers.
- Integracion en pipelines de recuperacion hibrida junto con busqueda por palabras clave (BM25).
- Compatibilidad con text-embeddings-inference y endpoints.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agentico.
- No dispone de modo thinking, vision ni audio.
- Capacidad multilingue: solo ingles.

## Casos de uso

- Orientacion universitaria para estudiantes de IB: el modelo transforma la descripcion libre de un interes ("biologia pero con ordenadores") en un vector y lo compara contra los embeddings de pasajes de programas, devolviendo los grados mas afines. Es su caso de uso nativo y para el que fue entrenado.
- Busqueda semantica dentro de un portal de admisiones: indexar los pasajes de cada programa y servir consultas cortas de estudiantes, combinando el ranking denso con BM25 para mejorar la cobertura de terminos exactos.
- Recomendacion de programas por afinidad: agrupar intereses de estudiantes y calcular similitud coseno contra el corpus de programas para sugerir alternativas dentro de un mismo campo aceptable.
- Enriquecimiento de formularios de admision: convertir respuestas abiertas breves en vectores para clasificar y enrutar solicitudes hacia orientadores especializados por area.
- Deduplicacion y agrupacion de descripciones de programas: usar los embeddings para detectar pasajes redundantes o muy similares entre universidades y consolidar catalogos.
- Prototipado rapido en CPU: al ser un BERT base de ~110M parametros, permite desplegar un servicio de recuperacion en infraestructura modesta (CPU o una sola GPU consumer) para validar un producto de orientacion antes de escalar.
- Filtrado previo en un pipeline RAG educativo: usar edu-v1 como retriever de primera etapa para seleccionar pasajes candidatos que luego se pasan a un modelo generativo que redacte la respuesta.

## Benchmarks y rendimiento

Los resultados publicados por el autor, medidos en el repositorio edu-embedding sobre Apple MPS con semilla 0, son los siguientes.

Precision en tripletas (conjunto de validacion privado 2, mayor es mejor):

| Modelo | Split 1 | Split 2 | Cos medio (a,p) | Cos medio (a,n) | Margen medio |
|---|---:|---:|---:|---:|---:|
| edu-v1 | 97,2% | 98,1% | 0,350 | 0,001 | 0,349 |
| bge-base-en-v1.5 | 96,3% | 94,8% | 0,716 | 0,606 | 0,109 |
| bge-small-en-v1.5 | 94,4% | 92,7% | 0,782 | 0,695 | 0,088 |
| all-MiniLM-L6-v2 | 93,2% | 91,1% | 0,562 | 0,369 | 0,194 |

Recuperacion de programas entre secciones (739 programas con exactamente cinco secciones):

| Modelo | Recall@1 | Recall@5 | Recall@10 | MRR@10 |
|---|---:|---:|---:|---:|
| edu-v1 | 18,9% | 50,1% | 67,0% | 0,323 |
| all-MiniLM-L6-v2 | 13,0% | 39,9% | 54,5% | 0,243 |
| BM25 (sin modelo) | 15,8% | 38,6% | 48,9% | 0,253 |
| bge-base-en-v1.5 | 9,3% | 30,5% | 45,1% | 0,185 |
| bge-small-en-v1.5 | 9,5% | 30,0% | 44,7% | 0,185 |

Consultas estilo estudiante (40 consultas cortas, P@10 = proporcion de los 10 primeros programas en un campo aceptable):

| Modelo | P@10 | Intervalo bootstrap 95% |
|---|---:|---:|
| bge-base-en-v1.5 | 94,8% | 92,0 a 97,2 |
| bge-small-en-v1.5 | 94,3% | 91,7 a 96,8 |
| edu-v1 | 91,8% | no disponible |

Advertencia del propio autor: las dos primeras pruebas usan texto de los propios datos de entrenamiento (todos los pasajes positivos de ambos splits de validacion aparecen tambien en los splits de entrenamiento), por lo que esas cifras estan infladas. En consultas cortas estilo estudiante, edu-v1 no supera a su modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,45 GB en FP32, 0,22 GB en FP16, 0,11 GB en INT8 y 0,06 GB en INT4 solo para pesos; anadir overhead de activaciones y batch.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es mas que suficiente; tambien A100 y H100 para despliegues de alto throughput con lotes grandes.
- Cabe holgadamente en GPU consumer e incluso en CPU para cargas moderadas.
- Opciones de despliegue: sentence-transformers, Hugging Face Text Embeddings Inference (TEI), vLLM (soporte de embedding models), llama.cpp/GGUF si se convierte, y endpoints compatibles.
- Latencia y throughput: no disponibles en la informacion proporcionada; al ser un BERT base de ~110M, se espera un throughput alto en GPU y aceptable en CPU, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Recall@10 (prueba B) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| edu-v1 | 109,5M | 512 | 67,0% | Apache 2.0 | Hugging Face (32 descargas) |
| BAAI/bge-base-en-v1.5 | ~109M | 512 | 45,1% | MIT (modelo base ampliamente usado) | Hugging Face |
| BAAI/bge-small-en-v1.5 | ~33M | 512 | 44,7% | MIT | Hugging Face |
| sentence-transformers/all-MiniLM-L6-v2 | ~22M | 256 | 54,5% | Apache 2.0 | Hugging Face |

La ventaja de edu-v1 en la prueba B es notable, pero debe interpretarse con cautela porque el corpus de evaluacion procede de su propio dominio de entrenamiento. Fuera de ese dominio, all-MiniLM-L6-v2 y bge-base-en-v1.5 son alternativas mas generales y mejor documentadas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; el corpus se limita a universidades del Reino Unido, Hong Kong y Singapur, lo que puede sesgar el ranking hacia esos sistemas.
- Riesgo de alucinacion: el modelo no genera texto, pero puede producir rankings erroneos; el autor advierte que no debe usarse para decisiones de admision sin revision humana.
- Limitacion de contexto: 512 tokens y entrada en minusculas; pasajes mas largos deben trocearse.
- Limitacion de idioma: solo ingles; no soporta otros idiomas.
- Las puntuaciones de similitud solo son validas para ranking, no para clasificacion con umbral fijo.
- El modelo ordena texto; no verifica hechos sobre los programas.
- Las metricas de las pruebas A y B estan infladas por solapamiento entre entrenamiento y validacion.
- En consultas cortas estilo estudiante no supera a su modelo base.
- No hay codigo de entrenamiento ni log publicados; la descripcion del entrenamiento no esta verificada.
- Licencia Apache 2.0 permite uso comercial, pero la falta de validacion externa y el dominio estrecho desaconsejan su uso en produccion sin evaluacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ongilLabs/edu-v1
- Modelo base: https://huggingface.co/BAAI/bge-base-en-v1.5
- Repositorio del pipeline edu-embedding: https://github.com/chanthr/edu-embedding
