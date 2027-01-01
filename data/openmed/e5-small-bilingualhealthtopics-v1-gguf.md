# OpenMed/E5-Small-BilingualHealthTopics-v1-GGUF

## Resumen

OpenMed E5-Small Bilingual Health Topics v1 GGUF es la version cuantizada en formato GGUF del modelo de embeddings densos OpenMed/E5-Small-BilingualHealthTopics-v1, desarrollado por OpenMed a partir de intfloat/multilingual-e5-small (MIT). Su tarea es la busqueda y emparejamiento bilingue de topicos de salud: dado el nombre de un tema en espanol devuelve el titulo equivalente en ingles, y viceversa, mediante similitud coseno entre embeddings de 384 dimensiones.

El modelo esta pensado para recuperacion semantica y busqueda en catalogos cerrados de salud (por ejemplo, los 1.016 titulos de temas en ingles de MedlinePlus), no para conversacion con pacientes ni para texto clinico libre. Con 117.505.920 parametros, la version Q8_0 ocupa 132 MB y se ejecuta en CPU mediante llama.cpp, lo que lo hace adecuado para despliegues locales y de bajo coste.

Su relevancia actual radica en que ofrece una alternativa abierta (Apache-2.0), ejecutable en hardware modesto y con soporte cruzado en/es para normalizacion de catalogos y buscadores de salud. La model card advierte explicitamente de una limitacion importante: el modelo reconoce los nombres que figuran en el catalogo, no el lenguaje coloquial que usan los pacientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo E5-small (embedding denso, fine-tuned desde intfloat/multilingual-e5-small) |
| Parametros totales | 117.505.920 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | Variable; la model card indica que el modelo base se probo hasta 192 tokens y esta disenado para nombres y titulos cortos |
| Tipos de cuantizacion | Q8_0 y F16 (archivos GGUF); modelo base en float32 |
| Idiomas soportados | Ingles (en) y espanol (es) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF; modelo original en safetensors/float32 |

## Arquitectura y entrenamiento

Se trata de un modelo de embeddings derivado de intfloat/multilingual-e5-small (licencia MIT) y sometido a un ajuste fino especifico sobre nombres de topicos de salud en ingles y espanol, presumiblemente alineados con el catalogo de titulos de MedlinePlus. No se dispone de datos publicados sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas como RLHF o DPO; el modelo card no los detalla.

La innovacion practica del modelo reside en su interfaz de prefijos heredada del esquema E5: la cadena `query: ` debe anteceder al nombre que se busca y `passage: ` a cada titulo del catalogo. Ambas cadenas son obligatorias porque el modelo se entreno con ellas; omitirlas degrada la recuperacion. Ademas, el vector resultante es unitario, de modo que el producto escalar de dos embeddings equivale a su similitud coseno.

## Capacidades

- Generacion de embeddings densos de 384 dimensiones para texto en ingles y espanol.
- Emparejamiento bilingue de nombres de topicos de salud (espanol-ingles y viceversa).
- Busqueda semantica sobre catalogos cerrados de titulos (por ejemplo, MedlinePlus).
- Recuperacion (retrieval) para pipelines RAG sobre informacion sanitaria estructurada.
- Similitud oracional y puntuacion por producto escalar/coseno.
- Integracion con llama.cpp y servidores compatibles con la API de embeddings de OpenAI (`/v1/embeddings`).
- Ejecucion en CPU sin GPU, gracias a su tamano reducido en cuantizacion Q8_0 (132 MB).

## Casos de uso

- Normalizacion de catalogos de salud: dado un conjunto de nombres de temas en espanol, generar embeddings con prefijo `query: ` y mapearlos contra los titulos en ingles indexados con `passage: ` para unificar terminologia entre sistemas.
- Buscador interno de un portal sanitario: indexar las 1.016 titulos de MedlinePlus en ingles y ofrecer busqueda en espanol con resultados ordenados por similitud, aprovechando el soporte bilingue y el bajo coste de inferencia en CPU.
- RAG sobre documentacion clinica etiquetada: recuperar fragmentos asociados a topicos concretos en un pipeline de generacion aumentada, usando el embedding como paso de recuperacion previo a un LLM.
- Enrutado de consultas hacia un tema de referencia: en una aplicacion de atencion sanitaria, clasificar una peticion textual en una de las categorias del catalogo para dirigirla al recurso o articulo adecuado.
- Deduplicacion y agrupacion de contenidos: calcular la similitud coseno entre nombres de articulos o fichas para detectar solapamientos y consolidar entradas duplicadas en una base de conocimiento.
- Despliegues en entornos con recursos limitados: ejecutar el modelo en un portatil o servidor sin GPU mediante llama.cpp o un servidor compatible con Docker, manteniendo la funcionalidad de busqueda semantica local sin enviar datos a la nube.
- Sistemas de recomendacion de temas relacionados: dado un topico seleccionado, recuperar los mas proximos dentro del catalogo para mostrar enlaces a articulos relacionados.

## Benchmarks y rendimiento

La model card reporta metricas de calidad de busqueda medidas sobre el modelo fuente (no sobre esta cuantizacion). Se evaluo sobre 3.534 busquedas contra los 1.016 titulos de MedlinePlus en ingles:

| Metrica | Resultado |
|---|---|
| Titulo correcto entre los 10 primeros (nombres en espanol en held-out) | 75,9% |
| Titulo correcto entre los 10 primeros (nombres en ingles en held-out) | 68,4% |

Ademas, la model card detalla una prueba adicional con 24 expresiones coloquiales en espanol de pacientes: el topico correcto aparecio primero en 9 casos y entre los tres primeros en 12 de 24. Los archivos cuantizados Q8_0 y F16 se compararon con el modelo completo en 3.534 busquedas: Q8_0 coincide en el primer titulo con el 98,3% de los casos (coseno medio 0,9998) y F16 con el 99,8% (coseno medio 1,0000). Los identificadores de token fueron identicos en los 4.550 textos.

No se han publicado resultados de benchmarks en la informacion disponible para tareas estandar como MMLU o HumanEval, dado que no son aplicables a un modelo de embeddings.

## Requisitos de hardware

- VRAM estimada: practicamente nula en CPU; en GPU, el uso de memoria es inferior a 1 GB incluso con contexto amplio.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM (por ejemplo, RTX 3060, RTX 4090) o incluso integradas; no es necesario A100 ni H100.
- Cabe en cualquier GPU consumer y se ejecuta íntegramente en CPU.
- Opciones de despliegue: llama.cpp (`llama-server --embedding`), Ollama (con archivo GGUF importado) y cualquier servicio compatible con la API `/v1/embeddings` de OpenAI; el modelo base puede servirse con libraries de transformers si se necesita precisión float32.
- Latencia y throughput: no se han publicado cifras concretas; por el tamano (132 MB en Q8_0) se espera una latencia muy baja por lote pequeno en CPU moderna y throughput alto en GPU, pero son estimaciones no documentadas.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension embedding | Contexto | Idiomas | Licencia | Disponibilidad GGUF |
|---|---|---|---|---|---|---|
| OpenMed/E5-Small-BilingualHealthTopics-v1-GGUF | 117,5 M | 384 | 192 tokens (referencia) | en, es | Apache-2.0 | Si |
| intfloat/multilingual-e5-small | 117,5 M | 384 | 512 tokens | multilingue | MIT | Si (no oficial) |
| BAAI/bge-small-en-v1.5 | 33 M | 384 | 512 tokens | en | MIT | Si (no oficial) |
| modelos ONNX/MedCpNet u otros embeddings medicos | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La ventaja del modelo OpenMed es el ajuste especifico a nombres de topicos de salud bilingues en/es y la coincidencia precisa con el catalogo de MedlinePlus; a cambio, su rendimiento fuera de ese dominio y del estilo de texto de catalogo es inferior al del modelo base general (limitacion documentada en la model card).

## Limitaciones y advertencias

- El modelo reconoce los nombres de catalogo, no el registro coloquial de los pacientes: en la prueba de 24 expresiones reales, el topico correcto quedo primero solo 9 veces y entre los tres primeros 12 veces.
- La longitud de contexto es corta (el modelo base se probo hasta 192 tokens); no es apto para documentos largos ni parrafos completos sin trocear.
- La interfaz de prefijos `query: ` y `passage: ` debe respetarse; usarla mal degrada la calidad de recuperacion.
- No es un modelo generativo: no responde preguntas ni produce texto, solo embeddings; no debe usarse como chatbot ni como sistema de recomendacion clinica.
- Riesgo de falsos positivos en terminos ambiguos (por ejemplo, expresiones coloquiales recuperan titulos sin relacion aparente en la model card).
- Aunque la licencia Apache-2.0 permite uso comercial, el uso en aplicaciones sanitarias exige validacion local y evaluacion de sesgos, y no debe emplearse para diagnostico.
- La cuantizacion Q8_0 introduce una pequena perdida frente a float32 (98,3% de coincidencia en primer titulo), aceptable para busqueda pero a considerar en aplicaciones sensibles.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/OpenMed/E5-Small-BilingualHealthTopics-v1-GGUF
- Modelo fuente: https://huggingface.co/OpenMed/E5-Small-BilingualHealthTopics-v1
- Modelo base original (E5 small multilingue): https://huggingface.co/intfloat/multilingual-e5-small
- Organizacion OpenMed en Hugging Face: https://huggingface.co/OpenMed
- Repositorio del SDK de OpenMed: https://github.com/maziyarpanahi/openmed
- Paquete Python OpenMed: https://pypi.org/project/openmed/
- Twitter/X de OpenMed: https://x.com/OpenMed_AI
