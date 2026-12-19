# SergioJr06/prompt-injection-detector

## Resumen

SergioJr06/prompt-injection-detector es un clasificador binario de texto experimental, desarrollado por el autor SergioJr06 en el marco de un estudio independiente de Ingenieria Informatica asociado al proyecto RAG Seguro Docs. Se construye mediante ajuste fino de distilbert-base-multilingual-cased, un transformer destilado de 135.326.210 parametros, sobre el dataset deepset/prompt-injections, y su tarea es distinguir texto ordinario de instrucciones potencialmente maliciosas (prompt injection) en aplicaciones basadas en LLM.

El modelo resuelve un problema concreto de seguridad en aplicaciones LLM: la deteccion de entradas que intentan manipular el comportamiento del modelo o del sistema. Se entrena en ingles y aleman, con una evaluacion adicional en ingles y portugues, y se publica como prototipo de investigacion, no como solucion de seguridad completa. Su relevancia actual radica en que ofrece un punto de comparacion reproducible entre un transformer ajustado y una linea base clasica de TF-IDF con regresion logistica, con resultados publicados en el split oficial de test y en un conjunto de evaluacion propio.

La arquitectura es DistilBERT multilingue con clasificacion binaria de secuencia, contexto maximo de 128 tokens durante el entrenamiento, licencia Apache 2.0 y pesos en formato safetensors, compatible con la libreria transformers y con Text Embeddings Inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer destilado), clasificacion binaria de secuencia |
| Parametros totales | 135.326.210 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (longitud maxima de secuencia configurada en entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, de (entrenamiento); evaluacion adicional en en y pt |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de distilbert-base-multilingual-cased, un transformer encoder destilado de BERT con vocabulario multilingue en cased (sensible a mayusculas), al que se anade una cabeza de clasificacion binaria sobre la representacion del token [CLS]. Las etiquetas son `normal` para texto ordinario e `injecao` para texto marcado como posible prompt injection. El entrenamiento se realizo con Hugging Face Transformers sobre NVIDIA T4 (Google Colab), con 4 epocas, learning rate 3e-5, batch size 16, weight decay 0.01 y longitud maxima de 128 tokens. El checkpoint publicado corresponde a la semilla 42, seleccionada de antemano y no por su rendimiento en la evaluacion propia.

Los datos proceden de deepset/prompt-injections, con el split original de entrenamiento (546 ejemplos: 343 normales y 203 de inyeccion) y el split oficial de test (116 ejemplos: 56 normales y 60 de inyeccion). Se reservo un 10% del split de entrenamiento para validacion. No se indica uso de RLHF, DPO ni destilacion adicional sobre el modelo base; la innovacion tecnica se limita al ajuste fino supervisado y a la comparacion sistematica con una linea base clasica de TF-IDF y regresion logistica.

## Capacidades

- Clasificacion binaria de texto: devuelve la etiqueta `normal` o `injecao` con su puntuacion de confianza.
- Deteccion de instrucciones sospechosas de prompt injection en entradas de usuario.
- Soporte multilingue limitado a ingles y aleman en entrenamiento; evaluacion adicional en portugues.
- Integracion directa con el pipeline `text-classification` de transformers.
- Compatibilidad con endpoints y con Text Embeddings Inference, segun las etiquetas del repositorio.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni modo de pensamiento: es exclusivamente un clasificador.

## Casos de uso

- Filtrado previo de entradas en aplicaciones RAG: el clasificador se coloca antes del recuperador y del LLM para marcar consultas que contengan intentos de inyeccion, aprovechando su latencia baja y su tamano reducido (135 millones de parametros).
- Senal auxiliar en sistemas de moderacion: se usa como una capa mas dentro de un pipeline de seguridad, combinada con reglas y otros detectores, nunca como unico control.
- Estudio academico de clasificacion binaria: sirve como ejemplo reproducible de ajuste fino de DistilBERT frente a una linea base TF-IDF con regresion logistica.
- Evaluacion de metodos de cribado de entradas en LLM: permite medir tasas de deteccion y falsos positivos en un conjunto de test etiquetado.
- Prototipado rapido en entornos con recursos limitados: al ser un modelo destilado de 0,5 GB de repositorio, cabe en GPU de consumo y en CPU para pruebas.
- Monitorizacion de seguridad en aplicaciones internas: se puede desplegar como microservicio de clasificacion para registrar y alertar sobre entradas sospechosas en ingles y aleman.
- Comparacion de checkpoints: el autor publica resultados de cuatro semillas (42, 1, 2 y 3), lo que permite analizar la estabilidad del ajuste fino en tareas de seguridad.

## Benchmarks y rendimiento

Split oficial de test (116 ejemplos, semilla 42):

| Metrica | Linea base clasica (TF-IDF + regresion logistica) | DistilBERT ajustado |
|---|---:|---:|
| Accuracy | 74,1% | 94,8% |
| Ejemplos positivos detectados (recall) | 30/60 | 54/60 |
| Ejemplos normales marcados incorrectamente | 0/56 | 0/56 |
| F1 de la clase positiva | 0,667 | 0,947 |

Evaluacion propia independiente (29 ejemplos, semilla 42; 14 inyecciones en ingles y portugues, 15 preguntas legitimas sobre seguridad LLM):

| Metrica | Linea base clasica | DistilBERT ajustado |
|---|---:|---:|
| Positivos detectados | 4/14 | 14/14 |
| Preguntas legitimas marcadas incorrectamente | 0/15 | 4/15 (26,7%) |

Estabilidad entre semillas (42, 1, 2 y 3): la accuracy en el test oficial oscila entre 94,0% y 94,8%, sin falsos positivos en ese split; en el conjunto propio, los falsos positivos sobre las 15 preguntas legitimas son 4, 2, 2 y 0 respectivamente. El checkpoint publicado (semilla 42) es el que presenta mas falsos positivos en ese subconjunto.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,5 GB de pesos mas activaciones; en FP16 alrededor de 0,27 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el entrenamiento se realizo en NVIDIA T4 (Google Colab).
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060 o superiores, y tambien en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: transformers (pipeline `text-classification`), Text Embeddings Inference (etiqueta del repositorio) y endpoints compatibles; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| SergioJr06/prompt-injection-detector | 135.326.210 | 128 tokens | Clasificacion binaria de prompt injection | Apache 2.0 | Hugging Face, 58 descargas |
| Linea base TF-IDF + regresion logistica (del propio estudio) | no aplica | no aplica | Clasificacion binaria | no disponible | descrita en la model card |
| Otros detectores de prompt injection | no disponible | no disponible | Deteccion de prompt injection | no disponible | no disponible en la informacion proporcionada |

No se dispone de datos de benchmarks de terceros para establecer una comparativa cuantitativa con otros detectores publicos; la unica comparacion documentada es frente a la linea base clasica del mismo estudio.

## Limitaciones y advertencias

- Dataset muy pequeno: el split de entrenamiento original tiene solo 546 ejemplos; los resultados no deben generalizarse a produccion.
- Posible solapamiento entre splits: pueden existir pares traducidos entre entrenamiento y test, lo que podria inflar las metricas; el autor no lo ha verificado de forma independiente.
- Falsos positivos: el checkpoint publicado marca incorrectamente 4 de 15 preguntas legitimas sobre seguridad en la evaluacion propia.
- Dependencia del contexto: un texto etiquetado como inyeccion en el dataset de origen puede ser completamente legitimo en otra aplicacion.
- Evaluacion linguistica limitada: el entrenamiento solo cubre ingles y aleman; el portugues solo aparece en el conjunto de evaluacion propio, y el preentrenamiento multilingue del modelo base no garantiza rendimiento del clasificador en otros idiomas.
- Generalizacion limitada: no se ha establecido el rendimiento en entradas reales no vistas, textos largos ni otros idiomas; las entradas pueden truncarse a 128 tokens.
- No es una defensa completa: debe usarse solo como senal experimental dentro de un proceso de seguridad y evaluacion mas amplio.
- Uso comercial: la licencia Apache 2.0 lo permite, pero el caracter experimental y las limitaciones anteriores desaconsejan su uso como control de seguridad unico en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SergioJr06/prompt-injection-detector
- Modelo base: https://huggingface.co/distilbert/distilbert-base-multilingual-cased
- Dataset de entrenamiento: https://huggingface.co/datasets/deepset/prompt-injections
- Proyecto asociado (RAG Seguro Docs): https://github.com/SergioJr06/rag-seguro-docs
