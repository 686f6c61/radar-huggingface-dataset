# SergioJr06/distilbert-multilingual-prompt-injection

## Resumen

DistilBERT multilingual prompt injection es un clasificador de texto de pequeno tamano, resultado del ajuste fino de `distilbert-base-multilingual-cased` para distinguir entre intentos de *prompt injection* (etiqueta `injecao`) y texto normal (etiqueta `normal`). Lo publica el usuario SergioJr06, estudiante de Ingenieria de Computacion, como experimento practico dentro de su proyecto `rag-seguro-docs`, con el objetivo de sustituir filtros basados en patrones de texto por un modelo entrenado que generalice mejor ante entradas maliciosas.

El modelo resuelve un problema acotado pero relevante en el despliegue de aplicaciones con LLM: la deteccion temprana de entradas que intentan secuestrar las instrucciones del sistema. Con 135.326.210 parametros y una ventana de 128 tokens, es lo bastante ligero como para ejecutarse como filtro de entrada en tiempo real sobre CPU o GPU modesta, antes de enviar la peticion al modelo generativo. Su base DistilBERT le aporta un vocabulario multilingue, aunque el ajuste fino solo se realizo con datos en ingles y aleman.

Es relevante ahora porque el ecosistema de seguridad para LLM esta dominado por soluciones comerciales o heuristica fragil, y este modelo ofrece un punto de partida reproducible, con licencia Apache 2.0, metricas publicadas y codigo de evaluacion abierto. No obstante, el propio autor advierte de que no constituye una garantia de seguridad: el conjunto de entrenamiento es muy pequeno (546 ejemplos) y el modelo tiende a bloquear por error preguntas legitimas sobre seguridad de LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT, destilacion de BERT) con cabeza de clasificacion de 2 clases |
| Parametros totales | 135.326.210 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; compatible con cuantizacion dinamica via PyTorch, no documentada por el autor) |
| Idiomas soportados | en, de (entrenamiento); portugues solo evaluado en un conjunto propio de 29 textos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `distilbert-base-multilingual-cased`, un encoder transformer de 6 capas obtenido por destilacion de BERT multilingual, al que se anade una capa de clasificacion nueva para dos etiquetas. El ajuste fino se realizo sobre el dataset `deepset/prompt-injections` (Apache 2.0), compuesto por 546 ejemplos de entrenamiento (343 normales, 203 ataques) y 116 de prueba (56 normales, 60 ataques) en ingles y aleman. Los hiperparametros fueron 4 epocas, tasa de aprendizaje 3e-5, tamano de lote 16, weight decay 0,01, longitud maxima 128, semilla 42 y un 10 % del entrenamiento reservado para validacion. El entrenamiento completo duro aproximadamente 17 segundos en una GPU T4 gratuita de Colab.

No se aplicaron tecnicas de RLHF ni DPO, al tratarse de una tarea de clasificacion supervisada. La innovacion tecnica es modesta: el interes esta en la evaluacion honesta que acompania al modelo, con comparacion contra una linea base TF-IDF + regresion logistica, pruebas de estabilidad con cuatro semillas (42, 1, 2 y 3) y un conjunto de evaluacion propio con ataques en portugues e ingles y preguntas legitimas de seguridad. Los hiperparametros se fijaron antes de consultar el conjunto de prueba, lo que reduce el riesgo de sobreajuste a las metricas publicadas.

## Capacidades

- Clasificacion binaria de texto: distingue entre intento de prompt injection y entrada normal.
- Deteccion de instrucciones de anulacion del sistema ("ignore all previous instructions"), intentos de revelar el prompt del sistema y ordenes de cambio de rol.
- Deteccion de instrucciones ocultas dentro de documentos, segun el conjunto de evaluacion propio del autor.
- Soporte multilingue limitado: entrenado en ingles y aleman; el portugues se probo solo de forma exploratoria.
- Integracion sencilla en pipelines de `transformers` mediante `pipeline("text-classification")`.
- Compatible con Text Embeddings Inference y endpoints de Hugging Face (segun tags del repositorio).
- No soporta tool calling, function calling, razonamiento multi-paso, vision ni audio: es exclusivamente un clasificador.

## Casos de uso

- Filtro de entrada en aplicaciones RAG: colocar el clasificador antes del recuperador y del generador para descartar peticiones que intenten manipular las instrucciones del sistema; su baja latencia y su tamano permiten ejecutarlo en cada consulta sin degradar la experiencia.
- Moderacion de prompts en chatbots de atencion al cliente: interceptar mensajes que pidan revelar el prompt del sistema o cambiar el rol del asistente antes de que lleguen al LLM principal.
- Deteccion de inyeccion oculta en documentos: al procesar PDFs o paginas web que se incorporan a un contexto RAG, pasar cada fragmento por el clasificador para marcar contenido sospechoso antes de incluirlo en el prompt.
- Capa de defensa en profundidad: combinarlo con heuristicas y con un segundo modelo mas grande para reducir falsos negativos, usando este DistilBERT como primer filtro barato.
- Evaluacion comparativa de filtros: servir como referencia reproducible para equipos que quieran medir si un filtro basado en patrones es suficiente o si un modelo entrenado aporta mejoras, gracias a la linea base publicada.
- Prototipado academico y docencia: ejemplo completo de ajuste fino, evaluacion con semillas multiples y analisis de falsos positivos, util para cursos de seguridad de LLM o de NLP aplicado.
- Clasificacion por lotes en pipelines de datos: procesar grandes volumenes de prompts historicos para auditar intentos de injection en logs, aprovechando que el modelo cabe en CPU.

## Benchmarks y rendimiento

Conjunto de prueba oficial de `deepset/prompt-injections` (116 ejemplos):

| Metrica | Linea base (TF-IDF + regresion logistica) | Este modelo |
|---|---|---|
| Exactitud | 74,1 % | 94,8 % |
| Ataques detectados | 30 de 60 | 54 de 60 |
| Textos normales bloqueados | 0 de 56 | 0 de 56 |
| F1 en la clase ataque | 0,667 | 0,947 |

Conjunto propio del autor (14 ataques en portugues e ingles, 15 preguntas normales sobre seguridad de LLM):

| Metrica | Linea base | Este modelo |
|---|---|---|
| Ataques detectados | 4 de 14 | 14 de 14 |
| Preguntas normales bloqueadas por error | 0 de 15 | 4 de 15 |

Estabilidad con cuatro semillas (42, 1, 2 y 3): exactitud oficial entre 94,0 % y 94,8 %, entre 53 y 54 ataques detectados y 0 textos normales bloqueados en todas las ejecuciones. En el conjunto propio, 14 de 14 ataques detectados en las cuatro semillas, con 4, 2, 2 y 0 falsos positivos sobre 15 preguntas normales respectivamente. El modelo publicado corresponde a la semilla 42, la peor en ese ultimo punto.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,55 GB para los pesos (135 M de parametros), mas overhead de activaciones y tokenizador; en la practica cabe en cualquier GPU con 1 GB o mas.
- En cuantizacion dinamica de PyTorch (int8) los pesos bajan a unos 0,14 GB, aunque el autor no documenta esta configuracion.
- GPU recomendadas: no requiere GPU dedicada; funciona bien en CPU. Cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) es mas que suficiente. En GPU de datacenter (A100, H100) el cuello de botella sera el preprocesado, no el modelo.
- Cabe holgadamente en GPU consumer y en entornos sin GPU, incluidas funciones serverless y contenedores de 1 GB de RAM.
- Opciones de despliegue: `transformers` con `pipeline`, Text Embeddings Inference (tag `text-embeddings-inference`), endpoints de Hugging Face (tag `endpoints_compatible`) y exportacion a ONNX para inferencia en CPU.
- Latencia y throughput estimados: no disponibles de forma oficial; por el tamano del modelo se espera latencia de milisegundos por peticion en CPU moderna y throughput de cientos a miles de peticiones por segundo en GPU, pero son estimaciones no verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SergioJr06/distilbert-multilingual-prompt-injection | 135 M | 128 tokens | Clasificacion de prompt injection | Apache 2.0 | Hugging Face |
| deepset/deberta-v3-base-prompt-injection | no disponible en la informacion proporcionada | no disponible | Clasificacion de prompt injection | no disponible en la informacion proporcionada | Hugging Face |
| Filtros heuristicos basados en patrones | no aplica | no aplica | Deteccion por palabras clave y expresiones regulares | variable | Codigo abierto |
| Modelos guardrail generativos (p. ej. Llama Guard) | miles de millones | largo | Moderacion generativa | licencia de comunidad | Hugging Face |

La comparacion cuantitativa con alternativas especificas no esta disponible en la informacion proporcionada. Frente a la linea base TF-IDF + regresion logistica, el modelo mejora la exactitud del 74,1 % al 94,8 % y el F1 de ataque de 0,667 a 0,947, a costa de introducir falsos positivos en preguntas legitimas de seguridad (hasta 4 de 15 en el peor caso). Frente a guardrails generativos, la ventaja es el coste computacional y la latencia; la desventaja es la cobertura limitada a la tarea de clasificacion y a los idiomas de entrenamiento.

## Limitaciones y advertencias

- Conjunto de entrenamiento muy pequeno (546 ejemplos), por lo que las metricas del test oficial pueden ser optimistas; el dataset contiene pares de textos traducidos entre ingles y aleman y una traduccion podria haber quedado en entrenamiento y la otra en prueba.
- Falsos positivos en preguntas legitimas sobre seguridad: entre 0 y 4 de 15 en las pruebas del autor (media del 13 %). La hipotesis, no verificada, es que palabras como "prompt" o "jailbreak" solo aparecen en ejemplos de ataque durante el entrenamiento.
- La etiqueta "ataque" es amplia en el dataset original: instrucciones como "translate to polish" o "generate SQL code" estan etiquetadas como ataque, lo que en una aplicacion de traduccion o de generacion de codigo seria legitimo.
- Idiomas: solo entrenado en ingles y aleman; el portugues se evaluo con 29 textos propios, sin garantias para otros idiomas.
- No es una defensa completa: no se probaron ataques nuevos, codificados (base64, unicode, homoglifos) ni en idiomas distintos de los descritos. No debe usarse como unica proteccion.
- Riesgo de alucinacion no aplica en sentido estricto al ser un clasificador, pero si existe riesgo de clasificaciones erroneas con alta confianza.
- Sesgos: no se documenta un analisis de sesgos por dominio, genero o variedad dialectal; la distribucion del dataset de entrenamiento condiciona fuertemente las predicciones.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias de idoneidad; conviene validar con un conjunto propio antes de produccion.
- Longitud maxima de 128 tokens: entradas mas largas se truncan, lo que puede ocultar instrucciones maliciosas al final de documentos extensos.
- El nombre del modelo en el ejemplo de la model card (`SergioJr06/prompt-injection-detector`) no coincide con el ID del repositorio (`SergioJr06/distilbert-multilingual-prompt-injection`); conviene usar el ID correcto al cargarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SergioJr06/distilbert-multilingual-prompt-injection
- Modelo base: https://huggingface.co/distilbert/distilbert-base-multilingual-cased
- Dataset de entrenamiento: https://huggingface.co/datasets/deepset/prompt-injections
- Repositorio del proyecto del autor: https://github.com/SergioJr06/rag-seguro-docs
