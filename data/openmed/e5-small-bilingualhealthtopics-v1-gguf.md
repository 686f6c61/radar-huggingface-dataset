# OpenMed/E5-Small-BilingualHealthTopics-v1-GGUF

## Resumen

OpenMed E5-Small-BilingualHealthTopics-v1-GGUF es la version cuantizada en formato GGUF del modelo de embeddings OpenMed/E5-Small-BilingualHealthTopics-v1, desarrollado por OpenMed a partir de intfloat/multilingual-e5-small (MIT). Su tarea es la busqueda semantica bilingue ingles-espanol de temas de salud: dado el nombre en espanol de un tema sanitario devuelve el titulo en ingles correspondiente del catalogo MedlinePlus, y viceversa.

El modelo produce vectores densos de 384 dimensiones normalizados a longitud unitaria, de modo que el producto escalar entre dos vectores equivale a su similitud coseno. Con 117.505.920 parametros, la version Q8_0 ocupa 132 MB y puede ejecutarse en CPU mediante llama.cpp, lo que lo hace adecuado para despliegues locales sin GPU en entornos clinicos o de investigacion con requisitos de privacidad.

Su relevancia actual radica en que cubre un caso concreto y poco servido: el mapeo cross-lingual entre terminologia sanitaria en espanol e ingles sobre catalogos de temas de salud, con artefactos ligeros y licencia Apache-2.0 que permiten uso comercial. Conviene tener presente que el modelo fue entrenado con nombres de catalogo, no con el lenguaje coloquial de los pacientes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (derivado de intfloat/multilingual-e5-small) |
| Parametros totales | 117.505.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible; el modelo fuente se evaluo hasta 192 tokens |
| Tipos de cuantizacion | Q8_0 (132 MB) y F16 (242 MB); modelo completo en float32 (471 MB) |
| Idiomas soportados | Ingles (en), espanol (es) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia E5, afinado desde intfloat/multilingual-e5-small. Genera embeddings de 384 dimensiones de longitud unitaria para similitud coseno. La tarea es text-embeddings / sentence-similarity orientada a recuperacion densa y busqueda semantica cross-lingual en el dominio de salud.

El entrenamiento se realizo sobre nombres de temas de salud del catalogo MedlinePlus (1.016 titulos en ingles), con el objetivo de alinear nombres en espanol e ingles del mismo tema. El modelo espera prefijos explicitos: `query: ` antes del nombre con el que se busca y `passage: ` antes de cada titulo del catalogo; la model card indica que estos prefijos importan porque el modelo se entreno con ellos. No se dispone de informacion sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO.

La cuantizacion GGUF se valido frente al modelo completo: con Q8_0 el primer titulo coincide en el 98,3% de los casos y la similitud coseno media frente al modelo completo es 0,9998; con F16 el primer titulo coincide en el 99,8% y la similitud media es 1,0000. Los token ids fueron identicos en los 4.550 textos evaluados (3.534 busquedas sobre los 1.016 titulos).

## Capacidades

- Generacion de embeddings densos de 384 dimensiones normalizados a longitud unitaria para similitud coseno.
- Busqueda semantica bilingue ingles-espanol sobre titulos de temas de salud.
- Recuperacion cross-lingual: consulta en espanol contra catalogo en ingles y viceversa.
- Soporte de prefijos de tarea (`query: ` y `passage: `) requeridos por el entrenamiento.
- Ejecucion en CPU mediante llama.cpp y servidor compatible con la API de embeddings (`/v1/embeddings`).
- No es un modelo generativo: no produce texto, no soporta tool calling, agentes ni razonamiento multi-paso.
- No dispone de vision, audio ni modo de pensamiento.

## Casos de uso

- Mapeo de terminologia sanitaria espanol-ingles: dado un nombre de tema en espanol, recuperar el titulo equivalente del catalogo MedlinePlus en ingles para normalizar codigos y referencias entre sistemas.
- Busqueda semantica en portales de salud: indexar los 1.016 titulos de temas y permitir consultas por nombre de tema con recuperacion de los mas similares mediante similitud coseno.
- Enrutamiento de contenidos educativos: clasificar articulos o fichas en espanol hacia el tema de salud correspondiente del catalogo para asignar plantillas, categorias o metadatos.
- Deduplicacion y alineamiento de catalogos: emparejar entradas de un catalogo en espanol con otro en ingles calculando la matriz de similitud coseno entre embeddings.
- Despliegue local en entornos clinicos: al ejecutarse en CPU con 132 MB (Q8_0), permite busqueda semantica sin salida de datos a la nube, util cuando hay requisitos de privacidad.
- Sistemas de recomendacion de contenido sanitario: recuperar temas relacionados a partir de un titulo dado para construir grafos de similitud entre temas de salud.
- Evaluacion de calidad de traduccion terminologica: usar la similitud coseno entre el nombre original y su traduccion como senal auxiliar de alineamiento.

## Benchmarks y rendimiento

La model card reporta resultados de recuperacion medidos sobre el modelo fuente (no sobre el GGUF): el titulo correcto aparece en el top 10 para el 75,9% de nombres en espanol reservados (held-out) y el 68,4% de nombres en ingles reservados.

Validacion de la cuantizacion frente al modelo completo:

| Archivo | Tamano | Mismo primer titulo que el modelo completo | Similitud coseno media |
|---|---:|---:|---:|
| e5-small-bilingualhealthtopics-v1-q8_0.gguf | 132 MB | 98,3% | 0,9998 |
| e5-small-bilingualhealthtopics-v1-f16.gguf | 242 MB | 99,8% | 1,0000 |
| Modelo completo, float32 | 471 MB | - | - |

Prueba con lenguaje coloquial de pacientes (24 expresiones en espanol, busqueda sobre los 1.016 titulos en ingles con Q8_0): el tema correcto quedo primero en 9 de 24 casos y en el top 3 en 12 de 24. Ejemplos: "tengo gripa" recupera Flu en primera posicion; "no puedo dormir" recupera Insomnia primero; "piedras en la vesicula" devuelve Vasectomy, Minerals, Kidney Stones (fallo); "un hueso roto" devuelve Hair Loss, Head Injuries, Bruises (fallo).

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el archivo Q8_0 ocupa 132 MB y el F16 242 MB, ejecutables en CPU.
- GPU recomendadas: no disponible; cualquier GPU con soporte de llama.cpp puede usarse, pero no se publican recomendaciones especificas.
- Cabe en GPU consumer: si, dado el tamano reducido (132-242 MB), aunque el caso de uso principal es CPU.
- Opciones de despliegue: llama.cpp (`llama-server -hf OpenMed/E5-Small-BilingualHealthTopics-v1-GGUF:Q8_0 --embedding`), y aplicaciones construidas sobre llama.cpp; el endpoint expone `/v1/embeddings`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| OpenMed E5-Small-BilingualHealthTopics-v1-GGUF | 117.505.920 | no disponible (evaluado hasta 192 tokens) | en, es | Apache-2.0 | GGUF |
| intfloat/multilingual-e5-small (modelo fuente) | no disponible | no disponible | multilingue | MIT | no disponible |
| OpenMed/E5-Small-BilingualHealthTopics-v1 (modelo completo) | no disponible | no disponible | en, es | Apache-2.0 | float32 (471 MB) |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, salvo la similitud coseno frente al modelo completo recogida en la seccion de benchmarks.

## Limitaciones y advertencias

- Entrenado con nombres de catalogo, no con lenguaje coloquial: en la prueba con 24 expresiones de pacientes solo acerto en primera posicion en 9 casos y en el top 3 en 12.
- La longitud de contexto no esta documentada; el modelo fuente se evaluo hasta 192 tokens y esta disenado para nombres y titulos cortos, no para parrafos largos.
- Los prefijos `query: ` y `passage: ` son obligatorios en la practica: el modelo se entreno con ellos y omitirlos degrada la recuperacion.
- Solo soporta ingles y espanol; no hay soporte para otras lenguas.
- No es un modelo generativo: no puede responder preguntas ni resumir; solo produce embeddings.
- Riesgo de falsos positivos en recuperacion: en la prueba coloquial aparecen resultados claramente incorrectos (por ejemplo, "piedras en la vesicula" devuelve Vasectomy).
- Licencia Apache-2.0: permite uso comercial con las obligaciones de atribucion y aviso correspondientes.
- El modelo esta orientado a temas de salud de MedlinePlus; su comportamiento fuera de ese dominio no esta evaluado.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/OpenMed/E5-Small-BilingualHealthTopics-v1-GGUF
- Modelo fuente: https://huggingface.co/OpenMed/E5-Small-BilingualHealthTopics-v1
- Modelo base original: https://huggingface.co/intfloat/multilingual-e5-small
- Organizacion OpenMed en Hugging Face: https://huggingface.co/OpenMed
- OpenMed SDK en GitHub: https://github.com/maziyarpanahi/openmed
- OpenMed SDK en PyPI: https://pypi.org/project/openmed/
- OpenMed en X: https://x.com/OpenMed_AI
