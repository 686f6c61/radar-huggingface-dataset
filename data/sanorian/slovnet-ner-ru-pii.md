# Sanorian/slovnet-ner-ru-pii

## Resumen

Slovnet NER Russian PII es un modelo de reconocimiento de entidades nombradas (NER) especializado en la extraccion de datos personales identificables (PII) en textos en ruso. Lo desarrolla Aleksandr Krainov (Sanorian), desarrollador fullstack y de machine learning, y parte de la arquitectura Slovnet de la libreria Natasha, un stack de procesamiento de lenguaje natural para ruso basado en redes neuronales ligeras. El modelo se obtiene por ajuste fino (warm start) desde natasha/slovnet_ner_news_v1, manteniendo congelados los embeddings Navec del modelo base.

El problema que aborda es concreto: la anonimizacion y el filtrado de datos personales en corpus rusos, donde los modelos NER genericos no cubren categorias como telefonos, correos electronicos, documentos o importes monetarios. El modelo etiqueta 11 tipos de entidad con 22 etiquetas BIO (persona, organizacion, localizacion, fecha, edad, dinero, URL, telefono, email, profesion y codigo de grupo), lo que lo hace util como senal complementaria en pipelines de desidentificacion.

Es relevante por su enfoque de bajo coste: se entrena sobre 2 238 frases con anotacion BIO, combinando el corpus NEREL y textos sinteticos generados con GLM 5.3 Flash, sin usar datos personales reales. Su tamano reducido y su integracion con Natasha lo orientan a despliegues en produccion con requisitos modestos de computo, aunque su calidad (F1 de 0,79 en dev) debe interpretarse como un componente mas dentro de un sistema de anonimizacion, no como una solucion aislada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Slovnet NER (red neuronal recurrente sobre embeddings Navec, segun la libreria Natasha) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en formato nativo de Slovnet, no se documentan variantes cuantizadas) |
| Idiomas soportados | ruso (ru) |
| Licencia | MIT |
| Formato de pesos | archivo tar con paquete `.pkg` cargable mediante `SlovnetNER.load` (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Slovnet de Natasha: un etiquetador de secuencias neuronal que opera sobre embeddings Navec, la representacion distribuida de palabras preentrenada del ecosistema Natasha. En este ajuste fino los embeddings Navec permanecen congelados y solo se entrena la capa de clasificacion token a token, con un esquema BIO de 22 etiquetas que cubre 11 tipos de entidad. El resultado se distribuye como un archivo tar que contiene el paquete `.pkg` que carga la clase `SlovnetNER`.

El entrenamiento se realizo sobre 2 238 frases con anotacion BIO. El dataset combina la conversion del corpus abierto de noticias NEREL con textos sinteticos que reproducen formatos de PII rusos (direcciones, telefonos, documentos, importes monetarios). La parte sintetica se genero con GLM 5.3 Flash de Z.AI y se publica en el dataset Sanorian/ru-pii-synthetic. La model card declara explicitamente que no se utilizaron datos personales reales. No se documentan detalles sobre numero de tokens de entrenamiento, composicion exacta del dataset ni uso de RLHF o DPO.

## Capacidades

- Reconocimiento de entidades nombradas en ruso con 11 tipos: persona, organizacion, localizacion, fecha, edad, dinero, URL, telefono, email, profesion y codigo de grupo.
- Etiquetado token a token con esquema BIO (22 etiquetas B/I).
- Extraccion de PII estructurada y semiestructurada: telefonos, correos, URLs, importes y documentos.
- Deteccion de edades y fechas, util para anonimizacion de textos con referencias temporales.
- Integracion en pipelines de anonimizacion junto con reglas regex y modelos como GLiNER, actuando como fuente de senal independiente.
- Carga mediante la libreria Natasha (`SlovnetNER.load`) y uso en servicios dockerizados a traves de la variable de entorno `NATASHA_MODEL_TAR`.
- No soporta tool calling, function calling, agentes, vision ni audio; es un modelo puramente de clasificacion de tokens.

## Casos de uso

- Anonimizacion de textos en ruso en produccion: el modelo detecta telefonos, correos, URLs e importes para sustituirlos por marcadores antes de almacenar o compartir documentos. Su especializacion en PII lo hace adecuado como capa de preprocesado en pipelines de cumplimiento.
- Cumplimiento normativo y proteccion de datos: en flujos de tratamiento de documentacion rusa, sirve como fuente de senal para localizar datos personales que deben redactarse, combinado con regex y otros modelos NER.
- Enriquecimiento de corpus de noticias: al partir del corpus NEREL, reconoce personas, organizaciones y localizaciones en textos periodisticos, lo que permite construir indices de entidades y grafos de relaciones.
- Deteccion de datos de contacto en formularios y correos: extrae telefonos, emails y URLs de mensajes entrantes para clasificarlos, enrutarlos o redactarlos automaticamente.
- Preprocesado para entrenamiento de modelos: etiquetar PII en datasets rusos antes de usarlos en entrenamiento o evaluacion, reduciendo el riesgo de exponer datos personales.
- Moderacion y filtrado de contenido: identificar importes monetarios, edades y datos de contacto en publicaciones o comentarios para aplicar politicas de contenido.
- Servicio dockerizado de desidentificacion: desplegar el modelo como microservicio con el tar montado via `NATASHA_MODEL_TAR` y exponer un endpoint de anonimizacion dentro de una arquitectura mayor.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Dev F1 | 0,79 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El unico dato de calidad reportado es el F1 de 0,79 sobre el conjunto de desarrollo, sin desglose por tipo de entidad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamano del repositorio (0,0 GB) y la naturaleza de Slovnet, se trata de un modelo muy ligero que probablemente se ejecuta en CPU sin GPU dedicada.
- GPU recomendadas: no se requieren; el modelo esta disenado para inferencia en CPU dentro del ecosistema Natasha.
- Cabe en cualquier GPU consumer e incluso en entornos sin GPU.
- Opciones de despliegue: libreria Python Natasha (`SlovnetNER.load`), servicio dockerizado con la variable `NATASHA_MODEL_TAR`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Slovnet NER Russian PII (este) | NER token-classification | Ruso | PII especializado, 11 tipos | MIT | Hugging Face, tar + Natasha |
| natasha/slovnet_ner_news_v1 | NER token-classification | Ruso | Entidades de noticias (modelo base) | MIT | Hugging Face, Natasha |
| GLiNER (mencionado en la model card) | NER zero-shot | Multilingue | Entidades por prompt, generico | no disponible en la informacion | no disponible en la informacion |

La model card unicamente cita natasha/slovnet_ner_news_v1 como modelo base y GLiNER como componente complementario en pipelines de anonimizacion. No se aportan datos comparativos de rendimiento entre ellos.

## Limitaciones y advertencias

- El F1 de 0,79 en dev indica un margen de error relevante; no debe usarse como unico mecanismo de anonimizacion en produccion.
- El entrenamiento se basa en 2 238 frases, un volumen reducido que limita la generalizacion a dominios distintos de noticias y textos sinteticos.
- Parte de los datos de entrenamiento son sinteticos (generados con GLM 5.3 Flash), lo que puede introducir sesgos de formato y artefactos propios del generador.
- Solo soporta ruso; no es multilingue.
- No se documentan sesgos especificos ni evaluaciones por subgrupo o tipo de entidad.
- Riesgo de alucinacion de entidades: como todo NER, puede etiquetar como PII fragmentos que no lo son o perder entidades con formatos atipicos.
- La licencia MIT permite uso comercial, pero la responsabilidad sobre el cumplimiento normativo de proteccion de datos recae en el integrador.
- El formato de pesos es especifico de Natasha (tar con `.pkg`), lo que limita su uso fuera de ese ecosistema y no ofrece variantes cuantizadas para otros runtimes.
- No se documentan la longitud de contexto ni el comportamiento con documentos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sanorian/slovnet-ner-ru-pii
- Modelo base: https://huggingface.co/natasha/slovnet_ner_news_v1
- Dataset sintetico: https://huggingface.co/datasets/Sanorian/ru-pii-synthetic
- Repositorio Slovnet (Natasha): https://github.com/natasha/slovnet
- Corpus NEREL: https://github.com/natasha/nerel
- Perfil del autor: https://huggingface.co/Sanorian
