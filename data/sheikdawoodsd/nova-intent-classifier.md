# sheikdawoodsd/nova-intent-classifier

## Resumen

Nova intent classifier es un clasificador de intenciones multilingue de muy pequeno tamano desarrollado por el usuario sheikdawoodsd para el chatbot del sitio web "NOVA CHAT BOT (Hi Nova!)". Etiqueta cada mensaje del usuario en una de siete intenciones predefinidas: `chat`, `time`, `weather`, `route`, `image`, `presentation` y `code`. El modelo cubre ingles, tamil y hindi, incluyendo variantes romanizadas como Tanglish y Hinglish.

A diferencia de la tendencia dominante de fine-tuning de transformers, este modelo opta por una solucion clasica de machine learning: vectorizacion TF-IDF de n-gramas de caracteres (2 a 5) combinada con regresion logistica implementada en scikit-learn. El resultado es un artefacto de aproximadamente 0,6 MB que se ejecuta en Node.js puro, sin GPU ni Python en tiempo de inferencia, con latencias del orden de un milisegundo por mensaje.

La relevancia del modelo es practica y acotada: demuestra que para tareas de clasificacion de intenciones con dominios cerrados y vocabulario controlado, un enfoque ligero puede ser preferible a un transformer cuando las restricciones de infraestructura son severas (por ejemplo, un servidor gratuito de 512 MB). No obstante, sus resultados en datos no vistos son modestos y su generalizacion a lenguaje natural espontaneo esta limitada por el origen sintetico de sus datos de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TF-IDF de n-gramas de caracteres (2-5) + regresion logistica (scikit-learn) |
| Parametros totales | no disponible (modelo lineal; tamano del artefacto ~0,6 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (clasificacion por mensaje individual) |
| Tipos de cuantizacion | no aplica (pesos serializados en `model.json`) |
| Idiomas soportados | ingles (en), tamil (ta), hindi (hi), incluyendo romanizaciones (Tanglish, Hinglish) |
| Licencia | Apache 2.0 |
| Formato de pesos | JSON (`model.json`), cargado mediante `classify.js` en Node.js |

## Arquitectura y entrenamiento

El modelo no emplea una arquitectura neuronal. Se trata de un pipeline clasico de procesamiento de lenguaje natural: extraccion de caracteristicas mediante TF-IDF sobre n-gramas de caracteres de longitud 2 a 5, seguida de un clasificador de regresion logistica multinomial. Esta eleccion prioriza la eficiencia en inferencia (sin GPU, sin dependencias de Python en produccion) sobre la capacidad de representacion semantica.

El conjunto de entrenamiento consta de 2.515 frases generadas a partir de plantillas escritas manualmente en los cuatro estilos linguisticos (ingles, tamil, hindi y sus romanizaciones). Cada plantilla se rellena con entidades como ciudades, objetos, temas, lenguajes de programacion y tareas. Se anadio ruido ligero: conversion a minusculas, eliminacion ocasional de una letra e insercion de la palabra "please". No se documenta el uso de RLHF, DPO ni tecnicas de aumento de datos mas alla del ruido mencionado. La innovacion principal es la decision de diseno: sustituir un transformer fine-tuneado por un modelo lineal ultra-ligero condicionado por las restricciones del servidor de destino.

## Capacidades

- Clasificacion de texto en siete intenciones cerradas: `chat`, `time`, `weather`, `route`, `image`, `presentation` y `code`.
- Soporte multilingue para ingles, tamil e hindi, incluyendo texto romanizado (Tanglish, Hinglish).
- Deteccion de intencion de ruta entre ciudades (por ejemplo, "Chennai to Goa" se clasifica como `route`).
- Deteccion de consultas sobre hora, clima, generacion de imagenes, presentaciones y codigo.
- Salida con etiqueta, puntuacion de confianza y vector de puntuaciones por clase, lo que permite aplicar umbrales de confianza.
- No soporta tool calling ni function calling nativo.
- No dispone de modo de razonamiento multi-paso ni de agentes.
- No procesa vision, audio ni otros modales.
- No genera texto: es exclusivamente un clasificador.

## Casos de uso

- Enrutamiento de mensajes en un chatbot web: el modelo clasifica cada entrada del usuario en una de las siete intenciones y deriva la peticion al modulo correspondiente (consulta meteorologica, generacion de codigo, etc.), con una latencia de aproximadamente un milisegundo que permite clasificar en linea sin afectar la experiencia.
- Despliegue en infraestructura muy limitada: al ocupar unos 0,6 MB y ejecutarse en Node.js sin GPU ni Python, puede alojarse en un servidor gratuito de 512 MB junto con el resto del chatbot, algo inviable con un transformer fine-tuneado.
- Atencion a usuarios multilingues en India: la cobertura de tamil, hindi y sus romanizaciones permite atender a usuarios que escriben en script nativo o en transliteracion latina dentro de la misma interfaz.
- Prefiltrado antes de un modelo mayor: usar la confianza de salida como umbral para decidir si se responde con una accion predefinida o se delega en un modelo generativo cuando la confianza es baja.
- Prototipado rapido de asistentes conversacionales: el pipeline de entrenamiento (generador de datos y script de entrenamiento en el repositorio) permite reentrenar el clasificador con nuevas intenciones o dominios en minutos, sin infraestructura de GPU.
- Clasificacion de comandos en aplicaciones de productividad: detectar si el mensaje pide una presentacion, una imagen o codigo para activar la herramienta adecuada en un asistente integrado.

## Benchmarks y rendimiento

| Conjunto de prueba | Frases | Precision |
|---|---|---|
| Usado durante el ajuste | 56 | 91,1% |
| Nuevo, nunca usado para ajuste | 28 | 78,6% |

El autor senala que la cifra realista es la del conjunto nuevo (78,6%) y que, dado su reducido tamano (28 frases), debe interpretarse como indicativa y no como un benchmark formal. El area mas debil es la formulacion inusual, por ejemplo preguntas sobre el clima en hindi planteadas de forma novedosa o expresiones como "check the clock for me".

## Requisitos de hardware

- VRAM: no requiere GPU; la inferencia es puramente CPU.
- GPU recomendadas: ninguna; el modelo no usa aceleracion por hardware.
- Cabe en cualquier GPU de consumo y en entornos sin GPU, incluidos servidores de 512 MB de RAM.
- Opciones de despliegue: Node.js con `classify.js` (loader incluido en el repositorio), o cualquier runtime que pueda cargar `model.json`; no requiere vLLM, llama.cpp, Ollama ni TGI.
- Latencia: aproximadamente 1 ms por mensaje segun el autor.
- Throughput: no disponible de forma numerica; al ser un modelo lineal en CPU, el rendimiento depende del hardware y del volumen de mensajes concurrentes.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Idiomas | Licencia | Precision reportada |
|---|---|---|---|---|---|---|
| Nova intent classifier | TF-IDF + regresion logistica | no disponible (~0,6 MB) | no aplica | en, ta, hi (+ romanizaciones) | Apache 2.0 | 78,6% en conjunto nuevo |
| Transformer fine-tuneado para clasificacion (p. ej. DistilBERT) | Transformer encoder | ~66 M (tipico) | 512 tokens (tipico) | variable | variable | no disponible en esta ficha |
| Clasificador de intenciones con embeddings + SVM | Embeddings + SVM | variable | no aplica | variable | variable | no disponible en esta ficha |

La comparacion cuantitativa con alternativas no esta disponible en la informacion proporcionada. La diferencia principal frente a un transformer fine-tuneado es el coste de inferencia (CPU y milisegundos frente a GPU y decenas de milisegundos) y el tamano del artefacto (0,6 MB frente a cientos de MB), a cambio de una menor generalizacion a lenguaje natural no visto.

## Limitaciones y advertencias

- Entrenado sobre frases de plantilla: la formulacion natural no vista puede clasificarse erroneamente. El autor recomienda usar un umbral de confianza y recurrir a chat normal como fallback.
- Solo cubre siete intenciones; las peticiones mixtas reciben una unica etiqueta.
- El modelo no esta conectado al sitio web en produccion segun la model card.
- El conjunto de evaluacion nuevo es muy pequeno (28 frases), por lo que la precision del 78,6% es indicativa y no un benchmark fiable.
- Riesgo de sesgo derivado de las plantillas manuales: el vocabulario y las entidades de relleno (ciudades, objetos, temas) determinan la cobertura real y pueden infrarepresentar variantes regionales o expresiones coloquiales.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de clasificacion erronea con alta confianza en entradas fuera de distribucion.
- Licencia Apache 2.0: permite uso comercial y modificacion con atribucion; no se documentan restricciones adicionales.
- Para produccion, es imprescindible monitorizar la distribucion de entradas y reentrenar con datos reales, dado el origen sintetico del conjunto de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sheikdawoodsd/nova-intent-classifier
- Repositorio del proyecto (pesos, loader, generador de datos y script de entrenamiento): https://github.com/sheikdawoodsd/chat-bot/tree/main/ml/nova-intent
