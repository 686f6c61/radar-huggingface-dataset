# tkhshtsh0917/gliner2.5-ja-modernbert-310m

## Resumen

gliner2.5-ja-modernbert-310m es un modelo de extraccion de informacion en japones desarrollado por el usuario de Hugging Face tkhshtsh0917 como proyecto comunitario no oficial. Se trata de una implementacion especializada de la arquitectura GLiNER2.5 (boundary) entrenada desde cero sobre el encoder ModernBERT-Ja-310m de SB Intuitions, lo que da un total de unos 321,9 millones de parametros. El modelo cubre cuatro tareas en una sola pieza: reconocimiento de entidades nombradas, clasificacion de texto, extraccion de relaciones y extraccion estructurada en JSON, con etiquetas definidas por el usuario en tiempo de inferencia.

El modelo esta orientado al dominio laboral japones (consultas de busqueda, ofertas de empleo y curriculos), aunque incluye texto general japones en sus datos de entrenamiento. Su relevancia actual reside en que permite extraccion estructurada cero-disparo en japones con latencias de CPU (aproximadamente 170 ms por consulta de busqueda en 8 nucleos, una entrada cada vez), lo que lo hace apto para despliegues sin GPU en pipelines de procesamiento de documentos.

La version 0.4.0 supone un cambio incompatible respecto a 0.3.0: las etiquetas ahora se escriben solo en japones (por ejemplo `職種` en lugar de `職種/occupation`) y requiere gliner2 2.2.x con transformers 5 o superior. Es un modelo 0.x en mejoria continua, por lo que la configuracion y la model card pueden cambiar antes de 1.0.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLiNER2.5 (boundary), encoder ModernBERT-Ja-310m |
| Parametros totales | 321.919.955 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en F32) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (1,29 GB en F32) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura GLiNER2.5 en variante boundary, entrenada desde cero sobre el encoder ModernBERT-Ja-310m de SB Intuitions. La tokenizacion de palabras para japones se realiza con Sudachi (SplitMode.C, diccionario core), y es obligatorio pasar un `word_splitter` al cargador; sin el, el texto se separa por espacios y los fragmentos japoneses no se extraen correctamente.

Los datos de entrenamiento consisten en aproximadamente 310.000 ejemplos sinteticos en japones, de caracter propietario y no publicados. La model card no detalla el numero de tokens, la composicion exacta del dataset ni si se aplicaron etapas de RLHF o DPO. El dominio principal es laboral (consultas de busqueda, ofertas y curriculos), complementado con texto general japones.

## Capacidades

- Reconocimiento de entidades nombradas (NER) con etiquetas personalizables en tiempo de inferencia.
- Clasificacion de texto.
- Extraccion de relaciones entre entidades.
- Extraccion estructurada en JSON.
- Combinacion de las cuatro tareas en una única llamada.
- Etiquetado en japones puro (cambio introducido en 0.4.0).
- Procesamiento rapido en CPU para entradas cortas (consultas de busqueda, ofertas de empleo).
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (el modelo es un extractor, no un generador de proposito general).
- Capacidades multilingues: limitadas al japones.

## Casos de uso

- Indexado de ofertas de empleo: extraer de forma estructurada campos como `職種` (categoria profesional), ubicacion o condiciones mediante extraccion JSON, para poblar una base de datos de busqueda laboral con campos normalizados.
- Analisis preliminar de curriculos: sacar entidades como empresa, cargo, periodo o habiliades de cada documento en una única llamada combinando NER y relaciones, apto para pipelines de altura sin GPU.
- Motor de busqueda interno: personalizar las etiquetas segun las facetas de la consulta y extraerlas en aproximadamente 170 ms por consulta en CPU de 8 nucleos.
- Clasificacion de consultas de usuario: segmentar consultas de busqueda en categorias predefinidas en el momento de la inferencia, sin reentrenar el modelo.
- Extraccion de relaciones en回头看 de ofertas: identificar relaciones entre entidades (empresa-cargo, requisito-competencia) mediante la tarea de relation extraction, donde la variante 310m supera a la 130m.
- Procesamiento de documentos japoneses on-premise: desplegar el modelo en entornos sin GPU por su consumo de memoria moderado (alrededor de 3,6 GB de pico del proceso de evaluacion) y su rendimiento en CPU.
- Enriquecimiento de pipelines de datos: usar extraccion estructurada combinada para transformar texto libre japones en JSON consumible por sistemas posteriores.

Tenga en cuenta que el modelo no genera texto libre: todas las tareas son de extraccion y clasificacion.

## Benchmarks y rendimiento

La model card reporta micro-F1 sobre conjuntos held-out de datos sinteticos del mismo tipo que los de entrenamiento:

| Conjunto | Micro-F1 (v0.4.0) |
|---|---|
| Consultas de busqueda | 0,966 |
| Ofertas de empleo | 0,951 |
| Curriculos | 0,967 |
| Texto general | 0,908 |

Los datos son sinteticos y similares a los de entrenamiento, por lo que deben interpretarse como una guia aproximada. Respecto a la version 0.3.0, el modelo mejora aproximadamente 1,0 punto en extraccion estructurada sobre ofertas de empleo y 1,5 puntos sobre curriculos; empeora aproximadamente 0,6 puntos en clasificacion de consultas de busqueda (0,945 frente a 0,951). En conjuntos pequenos y dificiles (aproximadamente 50 consultas duras y 150 ejemplos de curriculos confundibles) la caida es de alrededor de 1,7 y 1,3 puntos respectivamente, cifras que deben tratarse con cautela por el tamanio de las muestras. No se han publicado resultados de benchmarks generales como MMLU, HumanEval o GSM8K, que ademas no aplican a un modelo de extraccion.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; los pesos en F32 ocupan 1,29 GB y el proceso de evaluacion alcanza aproximadamente 3,6 GB de pico de memoria, por lo que cabe en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: cualquier GPU consumer (por ejemplo RTX 3060 o superior); no se requieren A100 ni H100, dado que el modelo esta disenado para CPU.
- Rendimiento medido en CPU sin GPU, con gliner2 2.2.2, una entrada cada vez y 8 nucleos: aproximadamente 170 ms por consulta de busqueda y aproximadamente 320 ms para una oferta de empleo de unos 160 caracteres.
- La variante 130m del mismo autor es aproximadamente 2,3 veces mas rapida (alrededor de 75 ms por consulta) para escenarios de baja latencia en CPU y dispositivos perifericos.
- Opciones de despliegue: la libreria oficial `gliner2` 2.2.x (2.2.2 o posterior) con `transformers` 5 o posterior, sudachipy 0.7.0 y sudachidict-core 20261015. No se detalla compatibilidad con vLLM, llama.cpp u Ollama; no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| gliner2.5-ja-modernbert-310m | 321,9 M | no disponible | Apache 2.0 | Mejor para relaciones y etiquetas no vistas en entrenamiento; ~170 ms/consulta en CPU |
| gliner2.5-ja-modernbert-130m | no disponible | no disponible | Apache 2.0 | Mas rapido (~75 ms/consulta) y menor memoria (~2,5 GB de pico) |
| Otros NER japoneses (no disponibles en la informacion) | no disponible | no disponible | no disponible | No se han identificado alternativas comparables en la informacion proporcionada |

## Limitaciones y advertencias

- Etiquetas no entrenadas: el modelo rinde peor con etiquetas que no aparecieron en los datos de entrenamiento.
- Clasificacion de texto general: es la tarea mas debil (0,908 de micro-F1 frente a 0,95-0,97 en el dominio laboral).
- Documentos muy largos: el rendimiento se degrada con entradas extensas; la longitud de contexto no esta documentada.
- Idiomas: solo japones; no se ha entrenado ni evaluado para otros idiomas.
- Datos sinteticos: las metricas se midieron sobre datos sinteticos similares a los de entrenamiento, lo que sobreestima el rendimiento en datos reales.
- Cambio incompatible en 0.4.0: si se usaba 0.3.0, hay que migrar las etiquetas a japones puro y actualizar a gliner2 2.2.x con transformers 5 o superior.
- Requisito obligatorio de `word_splitter`: sin Sudachi en configuracion SplitMode.C y diccionario core, la extraccion sobre japones es incorrecta.
- Modelo no oficial: no esta afiliado ni respaldado por fastino-ai, autores de GLiNER2.
- Licencia Apache 2.0: permite uso comercial, con las obligaciones habituales de atribucion y aviso de cambios.
- Estado 0.x: la configuracion y la model card pueden cambiar antes de 1.0.0; los pesos y el comportamiento no son estables entre versiones menores.
- Riesgo de alucinacion: limitado, dado que el modelo extrae fragmentos del texto en lugar de generar contenido libre, pero puede asignar etiquetas de forma incorrecta en casos confundibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tkhshtsh0917/gliner2.5-ja-modernbert-310m
- README en japones: https://huggingface.co/tkhshtsh0917/gliner2.5-ja-modernbert-310m/blob/main/README.ja.md
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/tkhshtsh0917/gliner2.5-japanese-demo
- Repositorio GLiNER2 (fastino-ai): https://github.com/fastino-ai/GLiNER2
- Encoder ModernBERT-Ja-310m: https://huggingface.co/sbintuitions/modernbert-ja-310m
- Variante 130m: https://huggingface.co/tkhshtsh0917/gliner2.5-ja-modernbert-130m
- Coleccion gliner2.5-ja: https://huggingface.co/collections/tkhshtsh0917/gliner25-ja-japanese-information-extraction-6addf073c98334aeab4256e8
- Tokenizador Sudachi: https://github.com/WorksApplications/sudachi.rs
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
