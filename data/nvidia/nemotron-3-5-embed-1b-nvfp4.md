# nvidia/Nemotron-3.5-Embed-1B-NVFP4

## Resumen

Nemotron-3.5-Embed-1B-NVFP4 es la variante cuantizada en NVFP4 del modelo de embeddings multimodales Nemotron-3.5-Embed-1B-BF16, desarrollado por NVIDIA. Su funcion es convertir documentos (imagenes de pagina, texto o combinaciones de imagen y texto) y consultas en texto a vectores densos de 2048 dimensiones para tareas de recuperacion semantica, RAG y busqueda visual de documentos. Se trata, por tanto, de un modelo de embedding y no de un modelo generativo: no produce texto, sino representaciones vectoriales.

La arquitectura es un transformer multimodal que combina un codificador de vision destilado de Ministral-3-8B-Instruct-2512-BF16 con un modelo de lenguaje inicializado a partir de Nemotron-3-Embed-1B-BF16. El modelo completo tiene 1.554.710.528 parametros (aproximadamente 1,55B) y se distribuye en formato compressed-tensors con cuantizacion NVFP4 aplicada a las capas lineales del codificador de vision y del modelo de lenguaje.

Es relevante porque ofrece recuperacion multimodal (texto, imagen y documento visual) en un tamano de 1B, con soporte declarado para 34 idiomas en recuperacion de texto y 18 en recuperacion de imagen, y porque la version NVFP4 reduce el peso del repositorio a 1,3 GB, lo que facilita el despliegue en vLLM con menor huella de memoria que la variante BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (codificador de vision destilado de Ministral-3-8B-Instruct-2512-BF16 + modelo de lenguaje inicializado desde Nemotron-3-Embed-1B-BF16) |
| Parametros totales | 1.554.710.528 (aprox. 1,55B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (pesos y activaciones de capas lineales), formato compressed-tensors; modelo base en BF16 |
| Idiomas soportados | Multilingue: 34 idiomas evaluados en recuperacion de texto (incluye espanol, ingles, arabe, chino, hindi, portugues, ruso, etc.) y 18 en recuperacion de imagen |
| Licencia | OpenMDW-1.1 (openmdw.ai/license/1-1/); uso comercial y no comercial permitido |
| Formato de pesos | safetensors con compressed-tensors (NVFP4); modelo base en BF16 |
| Dimension del embedding | 2048 |
| Entrada | Consulta: solo texto. Documento: imagen, texto o imagen + texto |
| Resolucion de imagen | Longest edge por defecto 1.120 px, ampliable hasta 1.540 px |
| Libreria recomendada | vLLM |
| Tamano del repositorio | 1,3 GB |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal de tipo embedding. La parte de vision es un codificador destilado de Ministral-3-8B-Instruct-2512-BF16 y la parte de lenguaje se inicializa desde Nemotron-3-Embed-1B-BF16. El modelo completo se obtiene por destilacion a partir de un profesor fine-tuneado, Nemotron-3.5-Embed-8B-BF16. La representacion final se calcula mediante average pooling sobre las representaciones a nivel de token del transformer, produciendo un vector denso de 2048 dimensiones por entrada.

La cuantizacion NVFP4 se aplica solo a pesos y activaciones de capas lineales, tanto en el modelo de lenguaje como en el codificador de vision, y se distribuye en formato compressed-tensors. Para recuperar precision, especialmente en secuencias de entrada largas, se aplico destilacion consciente de cuantizacion (Quantization-Aware Distillation, QAD) usando nvidia-modelopt v0.47.0. La model card no detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Generacion de embeddings de texto para recuperacion semantica y busqueda.
- Generacion de embeddings de imagen de documento (paginas con texto, tablas, graficos e infografias).
- Generacion de embeddings de entradas combinadas imagen + texto.
- Recuperacion multimodal: consulta en texto contra corpus de documentos visuales o textuales.
- Soporte multilingue: 34 idiomas evaluados en texto y 18 en imagen.
- Espacio de embedding compartido con la variante BF16, lo que permite intercambiar modelos sin reindexar (previa validacion de calidad).
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo de embedding, no generativo.
- No dispone de modo thinking, vision generativa ni audio.

## Casos de uso

- RAG sobre documentos escaneados: indexar paginas de PDF como imagenes y recuperar las paginas relevantes ante una consulta en texto, sin necesidad de OCR previo, gracias al codificador de vision.
- Busqueda semantica en bases documentales multilingues: un unico indice cubre consultas en espanol, ingles, arabe, chino y otros idiomas evaluados, adecuado para corpus internacionales.
- Recuperacion de tablas y graficos: el modelo esta entrenado para paginas con tablas, charts e infografias, por lo que sirve para localizar datos financieros o tecnicos presentados visualmente.
- Atencion al cliente con base de conocimiento: recuperar articulos o capturas de manuales ante preguntas de usuarios, alimentando un pipeline RAG con contexto acotado.
- Deduplicacion y clustering de documentos: usar los embeddings de 2048 dimensiones para agrupar paginas similares o detectar duplicados en grandes repositorios.
- Despliegue en produccion con vLLM: la cuantizacion NVFP4 y el repositorio de 1,3 GB permiten servir el modelo con menor uso de memoria que la variante BF16, util en entornos con GPUs limitadas.
- Busqueda visual de documentos en aplicaciones de compliance o legal: localizar clausulas o anexos en expedientes escaneados mediante consultas textuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona evaluacion en 34 idiomas para texto y 18 para imagen, pero no incluye cifras numericas de metricas como nDCG, Recall@k o MMLU.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 1,3 GB en NVFP4; se estima un consumo de memoria en el rango de 2 a 4 GB para el modelo y los buffers de inferencia, aunque no se dispone de cifras oficiales.
- GPU recomendadas: no disponible en la informacion proporcionada; la cuantizacion NVFP4 esta optimizada para hardware NVIDIA con soporte de FP4.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible; el formato NVFP4 requiere soporte hardware especifico, por lo que no puede asumirse su funcionamiento en todas las RTX.
- Opciones de despliegue: vLLM (libreria declarada), con formato compressed-tensors; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Formato |
|---|---|---|---|---|---|
| Nemotron-3.5-Embed-1B-NVFP4 | 1,55B | no disponible | Texto + imagen | OpenMDW-1.1 | compressed-tensors NVFP4 |
| Nemotron-3.5-Embed-1B-BF16 | 1,55B | no disponible | Texto + imagen | OpenMDW-1.1 | safetensors BF16 |
| Nemotron-3.5-Embed-8B-NVFP4 | no disponible | no disponible | Texto + imagen | OpenMDW-1.1 | NVFP4 |
| Nemotron-3.5-Embed-8B-BF16 | no disponible | no disponible | Texto + imagen | OpenMDW-1.1 | safetensors BF16 |

Las cuatro variantes pertenecen a la misma familia y comparten espacio de embedding segun la model card. No se dispone de datos de rendimiento comparativo entre ellas en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo de embedding: no genera texto, no razona de forma multi-paso y no soporta tool calling.
- Las consultas solo se aceptan en texto; no se pueden realizar busquedas con imagen como consulta.
- La model card no detalla sesgos conocidos ni composicion del dataset de entrenamiento, por lo que no es posible evaluar sesgos de forma documentada.
- Riesgo de recuperacion imprecisa en dominios muy especializados o idiomas no cubiertos por los conjuntos de evaluacion.
- La cuantizacion NVFP4 puede degradar ligeramente la calidad frente a BF16; NVIDIA recomienda validar la calidad de recuperacion en una muestra representativa antes de cambiar entre variantes.
- El uso esta sujeto a la licencia OpenMDW-1.1, que debe revisarse para confirmar condiciones de uso comercial.
- Requiere hardware compatible con NVFP4 para aprovechar el formato; en otro hardware puede no ser desplegable directamente.
- La longitud de contexto no se especifica, lo que limita la planificacion de documentos de gran tamano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nvidia/Nemotron-3.5-Embed-1B-NVFP4
- Modelo base BF16: https://huggingface.co/nvidia/Nemotron-3.5-Embed-1B-BF16
- Variante 8B BF16: https://huggingface.co/nvidia/Nemotron-3.5-Embed-8B-BF16
- Variante 8B NVFP4: https://huggingface.co/nvidia/Nemotron-3.5-Embed-8B-NVFP4
- Modelo de lenguaje de inicializacion: https://huggingface.co/nvidia/Nemotron-3-Embed-1B-BF16
- Codificador de vision base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Blog de NVIDIA sobre la familia: https://huggingface.co/blog/nvidia/nemotron-retriever-world-class-agentic-retrieval
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
