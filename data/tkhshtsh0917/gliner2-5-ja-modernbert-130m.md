# tkhshtsh0917/gliner2.5-ja-modernbert-130m

## Resumen

`gliner2.5-ja-modernbert-130m` es un modelo comunitario de extraccion de informacion en japones basado en la arquitectura GLiNER2.5 (boundary) y entrenado sobre el encoder ModernBERT-Ja-130m de SB Intuitions. Lo publica el usuario tkhshtsh0917, no esta afiliado a fastino-ai (desarrolladores de GLiNER2) y se distribuye con licencia Apache 2.0. Con 136,3 millones de parametros, resuelve cuatro tareas con un unico modelo: reconocimiento de entidades, clasificacion de texto, extraccion de relaciones y extraccion estructurada en JSON, con etiquetas definidas en tiempo de inferencia.

Su relevancia radica en que combina ese caracter zero-shot de etiquetas con un encoder optimizado para japones y con un consumo lo suficientemente bajo como para ejecutarse en CPU: segun el autor, aproximadamente 75 ms por consulta de busqueda en 8 nucleos sin GPU. El entrenamiento se realizo con unos 310.000 ejemplos sinteticos en japones, con enfasis en el dominio laboral (consultas de busqueda, ofertas de empleo y curriculos) y con texto general japones como parte del conjunto.

El modelo se encuentra en estado 0.x, en mejora activa, y la version documentada (0.4.0) exige gliner2 2.2.x y transformers 5 o superior. No es un modelo generativo: es un extractor de spans y estructuras, por lo que su uso esta acotado a tareas de etiquetado y extraccion, no a generacion libre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLiNER2.5 (boundary), entrenado desde cero sobre el encoder ModernBERT-Ja-130m |
| Parametros totales | 136.287.187 (136,3 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (limitacion documentada en documentos muy largos) |
| Tipos de cuantizacion | no disponible (pesos publicados en F32, 0,55 GB) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Encoder base | sbintuitions/modernbert-ja-130m |
| Segmentador de palabras | Sudachi (SplitMode.C, diccionario core) |
| Libreria requerida | gliner2 2.2.x (2.2.2 o posterior) con transformers 5 o superior |
| Tamano del repositorio | 2,7 GB |
| Datos de entrenamiento | ~310.000 ejemplos sinteticos en japones (propietarios, no publicados) |
| Estado | 0.x, en desarrollo activo |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura GLiNER2.5 en su variante boundary, montada sobre el encoder ModernBERT-Ja-130m de SB Intuitions. Sobre ese encoder se entrena desde cero la cabeza de extraccion, que permite definir las etiquetas en el momento de la inferencia en lugar de fijarlas durante el entrenamiento. Un detalle operativo critico es el segmentador: el modelo se entreno con Sudachi en SplitMode.C y diccionario core, y sin pasar ese `word_splitter` el texto se divide por espacios en blanco, lo que impide extraer correctamente spans en japones.

El entrenamiento se realizo con aproximadamente 310.000 ejemplos sinteticos en japones, con especial atencion al dominio laboral (consultas de busqueda, ofertas de empleo y curriculos) aunque incluyendo tambien texto general japones. El dataset es propietario y no se ha publicado. La informacion disponible no detalla si hubo fases de RLHF, DPO u otro ajuste por preferencias, ni el numero total de tokens procesados. La version 0.4.0 introduce un cambio de interfaz: las etiquetas se escriben solo en japones (por ejemplo `職種` en lugar de `職種/occupation`), lo que obliga a modificar el codigo si se venia de la version 0.3.0.

## Capacidades

- Extraccion de entidades nombradas (NER) con etiquetas definidas en tiempo de inferencia, no fijadas en entrenamiento.
- Clasificacion de texto.
- Extraccion de relaciones entre entidades.
- Extraccion estructurada con salida en JSON.
- Combinacion de las cuatro tareas anteriores en una sola llamada.
- Soporte especifico para el dominio laboral: consultas de busqueda, ofertas de empleo y curriculos.
- Procesamiento de texto general en japones, con rendimiento inferior al del dominio especializado.
- Ejecucion en CPU con latencias bajas (aproximadamente 75 ms por consulta de busqueda en 8 nucleos).
- Soporte de tool calling y de agentes: no disponible; el modelo es un extractor, no un generador.
- Capacidades multimodales (vision, audio): no disponibles.
- Modo de razonamiento o thinking: no disponible.

## Casos de uso

- Indexacion de ofertas de empleo: el modelo extrae de forma estructurada campos como puesto, ubicacion, tipo de contrato o requisitos definiendo las etiquetas en tiempo de inferencia, y devuelve JSON directamente consumible por la base de datos.
- Busqueda semantica sobre consultas de empleo: con unos 75 ms por consulta en CPU, resulta adecuado para enriquecer consultas de usuario con entidades y relaciones antes de pasarlas al motor de busqueda.
- Filtrado y clasificacion de curriculos: permite clasificar candidatos y extraer relaciones entre puesto, experiencia y formacion en una unica pasada, con un F1 reportado de 0,967 en curriculos de datos sinteticos.
- Procesamiento de datos a gran escala sin GPU: al ejecutarse en CPU y ocupar unos 0,55 GB de pesos en F32, puede desplegarse en flotas de servidores sin acelerador para pipelines de etiquetado masivo.
- Normalizacion de consultas en buscadores internos: la extraccion de entidades y relaciones permite reescribir o expandir consultas en japones antes de la recuperacion.
- Portales de empleo y agentes de RRHH: la extraccion estructurada en JSON facilita alimentar formularios y sistemas de gestion de candidatos con datos ya tipados.
- Extraccion de informacion general en japones: para documentos no especializados el rendimiento baja (F1 de 0,905 en texto general segun el autor), por lo que solo es recomendable con etiquetas supervisadas o con expectativas moderadas.

## Benchmarks y rendimiento

El autor publica micro F1 sobre conjuntos held-out de datos sinteticos del mismo tipo que los de entrenamiento. No hay resultados publicados de MMLU, HumanEval, GSM8K ni similares, dado que el modelo no es generativo.

| Tarea / dominio | Micro F1 |
|---|---|
| Consultas de busqueda | 0,962 |
| Ofertas de empleo | 0,946 |
| Curriculos | 0,967 |
| Texto general | 0,905 |

Adicionalmente, el autor indica que, en sus pequenos conjuntos de ejemplos dificiles (50 entradas por conjunto), la version 0.4.0 puntua entre 1,7 y 2,8 puntos por debajo de la 0.3.0 en consultas de busqueda, texto general y curriculos, y aproximadamente 2,2 puntos por debajo en un conjunto de 150 curriculos facilmente confundibles. La 0.4.0 mejora en extraccion estructurada: unos 0,5 puntos en ofertas de empleo y unos 1,7 puntos en curriculos.

## Requisitos de hardware

- Pesos en F32: 0,55 GB. Con memoria pico del proceso de evaluacion de unos 2,5 GB segun el autor (medido con gliner2 2.2.2).
- Ejecucion en CPU: viable y es el escenario principal para el que esta optimizado. Aproximadamente 75 ms por consulta de busqueda y unos 140 ms en una oferta de empleo de 160 caracteres, sobre 8 nucleos sin GPU.
- GPU: no disponible informacion de rendimiento en GPU. Dado el tamano de 136 M de parametros, cabe en cualquier GPU consumer moderna (por ejemplo RTX 3060 o superiores), aunque no constan medidas.
- Opciones de despliegue: la via documentada es la libreria `gliner2` (2.2.x) con PyTorch y transformers 5 o superior, junto con sudachipy y sudachidict-core. No consta soporte para vLLM, TGI, Ollama ni llama.cpp, dado que el modelo no es un LLM generativo.
- Alternativa de mayor tamano: el autor publica una variante de 310 M (pesos de 1,29 GB, memoria pico aproximada de 3,6 GB) orientada a relaciones en ofertas de empleo y a etiquetas no vistas en entrenamiento, con latencias aproximadamente 2,3 veces superiores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | F1 reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gliner2.5-ja-modernbert-130m | 136,3 M | no disponible | 0,905-0,967 en datos sinteticos | Apache 2.0 | Hub (modelo comunitario) |
| gliner2.5-ja-modernbert-310m | no disponible en esta ficha | no disponible | no disponible en esta ficha; orientado a relaciones y etiquetas no vistas | Apache 2.0 | Hub, mismo autor |
| sbintuitions/modernbert-ja-130m | 130 M aprox. (encoder) | no disponible | no disponible | no disponible | Hub; es el encoder base, no un extractor |
| Alternativas NER japonesas especializadas | no disponible | no disponible | no disponible | no disponible | no disponible |

La variante de 310 M del mismo autor es la alternativa mas directa: cuesta aproximadamente 2,3 veces mas tiempo de inferencia y ofrece mejor desempeno en relaciones y en etiquetas no entrenadas. Frente al encoder base, la diferencia es de tarea: el encoder solo no realiza extraccion estructurada con etiquetas arbitrarias.

## Limitaciones y advertencias

- Rendimiento debil con etiquetas no vistas durante el entrenamiento, en clasificacion de texto general y en documentos muy largos; el propio autor lo señala como sus puntos flojos.
- Las metricas publicadas proceden de datos sinteticos del mismo tipo que los de entrenamiento, por lo que pueden sobreestimar el rendimiento en produccion con texto real.
- Modelo en estado 0.x: la interfaz puede cambiar. La version 0.4.0 exige etiquetas en japones unicamente, lo que rompe el codigo escrito para la 0.3.0.
- Sin segmentador Sudachi configurado (SplitMode.C, diccionario core), la extraccion de spans en japones falla: no debe hacerse la inferencia por espacios en blanco.
- Requiere transformers 5 o superior porque los ficheros del tokenizer se guardaron con esa version; transformers 4 no los lee.
- Licencia Apache 2.0, permisiva para uso comercial, pero conviene revisar las condiciones de `sbintuitions/modernbert-ja-130m` como encoder base.
- Es un modelo no oficial de la comunidad, sin afiliacion ni respaldo de fastino-ai.
- No es un generador: no mantiene conversaciones, no hace razonamiento multi-paso ni funciona como agente parase mismo.
- No hay datos publicados sobre sesgos especificos; al ser entrenado con datos sinteticos, el sesgo de generacion del dataset puede propagarse al etiquetado.
- El repositorio ocupa 2,7 GB aunque los pesos en F32 son de 0,55 GB, presumiblemente por ficheros adicionales; a tener en cuenta en entornos con restricciones de almacenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tkhshtsh0917/gliner2.5-ja-modernbert-130m
- Variante de 310 M: https://huggingface.co/tkhshtsh0917/gliner2.5-ja-modernbert-310m
- README en japones: https://huggingface.co/tkhshtsh0917/gliner2.5-ja-modernbert-130m/blob/main/README.ja.md
- Demo (Space): https://huggingface.co/spaces/tkhshtsh0917/gliner2.5-japanese-demo
- Repositorio GLiNER2: https://github.com/fastino-ai/GLiNER2
- Encoder ModernBERT-Ja-130m: https://huggingface.co/sbintuitions/modernbert-ja-130m
- Coleccion gliner2.5-ja: https://huggingface.co/collections/tkhshtsh0917/gliner25-ja-japanese-information-extraction-6addf073c98334aeab4256e8
- Segmentador Sudachi: https://github.com/WorksApplications/sudachi.rs
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
