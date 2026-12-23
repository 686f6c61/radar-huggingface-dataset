# tkhshtsh0917/gliner2.5-ja-modernbert-310m

## Resumen

`gliner2.5-ja-modernbert-310m` es un modelo de extraccion de informacion en japones desarrollado por el usuario comunitario `tkhshtsh0917`, basado en la arquitectura GLiNER2.5 (variante boundary) y construido sobre el encoder ModernBERT-Ja-310m de SB Intuitions. Resuelve un problema concreto: la extraccion de entidades, clasificacion de texto, relaciones y extraccion estructurada en JSON con etiquetas definidas en tiempo de inferencia, sin necesidad de reentrenar el modelo para cada esquema de etiquetas.

El modelo tiene 321.919.955 parametros (unos 310M en el encoder mas las cabezas de extraccion) y esta especializado en el dominio laboral japones: consultas de busqueda, ofertas de empleo y curriculos, aunque tambien incluye texto general japones en el entrenamiento. Se distribuye con licencia Apache 2.0 y pesos en formato safetensors (1,29 GB en F32), con un tamano total de repositorio de 5,2 GB.

Su relevancia actual radica en que combina cuatro tareas de extraccion en un unico modelo de ~310M que corre en CPU (unos 200 ms por consulta de busqueda en 8 nucleos), lo que lo hace viable para despliegues sin GPU en pipelines de procesamiento de documentos japoneses.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLiNER2.5 (boundary), entrenada desde cero sobre el encoder |
| Parametros totales | 321.919.955 (metadatos Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en F32) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (1,29 GB en F32) |
| Encoder base | sbintuitions/modernbert-ja-310m |
| Segmentador de palabras | Sudachi (SplitMode.C, diccionario core) |
| Libreria | gliner2 2.1.x con transformers >= 5 |
| Tamano del repositorio | 5,2 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GLiNER2.5 en su variante boundary, entrenada desde cero sobre el encoder ModernBERT-Ja-310m de SB Intuitions. La tokenizacion en palabras se realiza con Sudachi en modo SplitMode.C con el diccionario core, configuracion identica a la usada durante el entrenamiento; sin este segmentador el texto se divide por espacios y los spans japoneses no se extraen correctamente.

El entrenamiento se realizo con aproximadamente 310.000 ejemplos sinteticos de japones (datos propietarios no publicados), con enfasis en el dominio laboral (consultas de busqueda, ofertas de empleo y curriculos) y presencia de texto general japones. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion adicionales. La version 0.3.0 fue reentrenada con ofertas de empleo y curriculos corregidos, lo que mejoro en torno a 1 punto los F1 en ofertas largas y 3 puntos en curriculos largos respecto a 0.2.0, a costa de una ligera bajada en extraccion estructurada de texto general (0,942 frente a 0,950).

## Capacidades

- Extraccion de entidades nombradas (NER) con etiquetas definidas en tiempo de inferencia, incluyendo descripciones de etiqueta, puntuaciones de confianza y offsets de caracteres.
- Clasificacion de texto.
- Extraccion de relaciones entre entidades.
- Extraccion estructurada en formato JSON.
- Combinacion de las cuatro tareas en una sola llamada.
- Soporte de etiquetas bilingues en la practica (por ejemplo `職種/occupation`), aunque el texto procesado es japones.
- Ejecucion en CPU sin GPU con latencias de ~200 ms por consulta de busqueda.
- No se menciona soporte de tool calling, agentes, modo de razonamiento ni capacidades multimodales.

## Casos de uso

- Procesamiento de ofertas de empleo: extraer empresa, puesto, ubicacion, salario y modalidad de trabajo de anuncios japoneses mediante etiquetas definidas en inferencia, sin reentrenar el modelo para cada cliente o portal.
- Analisis de curriculos: extraer habilidades, experiencia, formacion y datos de contacto de CV en japones; el modelo reporta F1 micro de 0,967 en curriculos sinteticos de la misma distribucion que el entrenamiento.
- Busqueda semantica estructurada: convertir consultas de busqueda en japones en campos estructurados (intencion, sector, ubicacion) para alimentar un motor de recuperacion, con ~200 ms por consulta en CPU de 8 nucleos.
- Clasificacion de documentos internos: categorizar tickets, correos o informes japoneses mediante la tarea de clasificacion del modelo, aprovechando que las etiquetas se eligen en tiempo de inferencia.
- Extraccion de relaciones en informes: identificar pares entidad-relacion (por ejemplo empresa-empleado o proyecto-cliente) en texto japones para construir grafos de conocimiento.
- Pipelines de extraccion JSON sin GPU: desplegar el modelo en servidores CPU para convertir texto no estructurado en JSON consumible por sistemas downstream, con un pico de memoria de evaluacion de unos 3,6 GB.
- Anonimizacion o enmascarado de datos personales: detectar nombres, direcciones y telefonos en documentos japoneses antes de almacenarlos o compartirlos.

## Benchmarks y rendimiento

Resultados de F1 micro en conjuntos held-out (datos sinteticos de la misma clase que los de entrenamiento, segun advierte el autor):

| Conjunto | F1 micro |
|---|---|
| Consultas de busqueda | 0,968 |
| Ofertas de empleo | 0,946 |
| Curriculos | 0,967 |
| Texto general | 0,905 |
| Extraccion estructurada de texto general (v0.3.0) | 0,942 |
| Extraccion estructurada de texto general (v0.2.0) | 0,950 |

Latencias medidas en CPU de 8 nucleos, una entrada cada vez, con gliner2 2.1.0 (medidas sobre la release 0.2.0, misma arquitectura):

| Tarea | 130m | 310m |
|---|---|---|
| Consulta de busqueda (media) | ~85 ms | ~200 ms |
| Oferta de empleo de ~160 caracteres | ~160 ms | ~400 ms |
| Pesos en F32 | 0,55 GB | 1,29 GB |
| Pico de memoria del proceso de evaluacion | ~2,5 GB | ~3,6 GB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo esta pensado para CPU. Los pesos en F32 ocupan 1,29 GB y el pico de memoria del proceso de evaluacion es de unos 3,6 GB.
- GPU recomendadas: no se especifican; el modelo puede ejecutarse en CPU sin GPU.
- Cabe en GPU consumer: si, en cualquier GPU con al menos ~3,6 GB de memoria disponible para el proceso completo (por ejemplo, RTX 3060 o superiores), aunque no es el escenario objetivo.
- Opciones de despliegue: libreria `gliner2` 2.1.x con `transformers>=5`, `sudachipy==0.7.0` y `sudachidict-core==20261015`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~200 ms por consulta de busqueda y ~400 ms por oferta de empleo de ~160 caracteres en CPU de 8 nucleos, procesando una entrada cada vez. No se publican cifras de throughput por lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gliner2.5-ja-modernbert-310m | 321.919.955 | no disponible | F1 micro 0,905-0,968 segun dominio | Apache 2.0 | Hugging Face |
| gliner2.5-ja-modernbert-130m | no disponible (~130M) | no disponible | ~2,5x mas rapido en CPU; menor calidad en ofertas y relaciones | Apache 2.0 | Hugging Face |
| GLiNER2 (fastino-ai) | no disponible | no disponible | no disponible | no disponible | GitHub / Hugging Face |

El autor posiciona explicitamente el 310m frente al 130m: el 130m es preferible para consultas cortas, baja latencia y entornos CPU/edge, mientras que el 310m rinde mejor en ofertas de empleo, texto general y sobre todo en relaciones.

## Limitaciones y advertencias

- Modelo comunitario no oficial: no esta afiliado ni respaldado por fastino-ai.
- Las metricas F1 se obtuvieron sobre datos sinteticos de la misma clase que los de entrenamiento; el rendimiento en texto real puede diferir.
- Puntos debiles declarados por el autor: etiquetas no vistas en entrenamiento, clasificacion de texto general y documentos muy largos.
- La extraccion estructurada de texto general empeoro ligeramente en 0.3.0 (0,942 frente a 0,950).
- Requiere obligatoriamente el segmentador Sudachi con SplitMode.C y diccionario core; sin el, los spans japoneses no se extraen correctamente.
- Requiere `transformers>=5` y gliner2 2.1.x; con gliner2 2.2.0 los resultados de extraccion estructurada cambian ligeramente.
- Version 0.x: la configuracion y la model card pueden cambiar antes de la 1.0.0.
- Los datos de entrenamiento son propietarios y no se han publicado, lo que impide auditar sesgos o composicion del dataset.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de cambios.
- No se dispone de informacion sobre longitud de contexto maxima, sesgos conocidos ni riesgo de alucinacion especifico para este modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tkhshtsh0917/gliner2.5-ja-modernbert-310m
- Model card en japones: https://huggingface.co/tkhshtsh0917/gliner2.5-ja-modernbert-310m/blob/main/README.ja.md
- Demo Space: https://huggingface.co/spaces/tkhshtsh0917/gliner2.5-japanese-demo
- Coleccion GLiNER2.5 Japanese: https://huggingface.co/collections/tkhshtsh0917/gliner25-japanese
- Repositorio GLiNER2 (fastino-ai): https://github.com/fastino-ai/GLiNER2
- Encoder base ModernBERT-Ja-310m: https://huggingface.co/sbintuitions/modernbert-ja-310m
- Segmentador Sudachi: https://github.com/WorksApplications/sudachi.rs
- Modelo hermano 130m: https://huggingface.co/tkhshtsh0917/gliner2.5-ja-modernbert-130m
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
