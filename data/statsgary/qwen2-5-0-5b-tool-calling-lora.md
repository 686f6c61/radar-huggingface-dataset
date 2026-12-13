# StatsGary/qwen2.5-0.5b-tool-calling-lora

## Resumen

StatsGary/qwen2.5-0.5b-tool-calling-lora es un adaptador LoRA entrenado sobre Qwen/Qwen2.5-0.5B-Instruct que convierte un modelo conversacional pequeno en un enrutador de herramientas (tool router). Dado un mensaje en ingles y un conjunto fijo de cuatro definiciones de herramientas, el modelo emite una unica llamada bien formada con etiquetas tool_call y argumentos tipados, o bien responde que no se necesita ninguna herramienta. Lo desarrolla StatsGary como ejemplo didactico dentro de la serie de tutoriales hug-and-tune.

El interes del modelo es practico: demuestra que un transformer de 0,5 mil millones de parametros puede aprender una tarea estructurada de function calling con un adaptador LoRA y datos sinteticos, alcanzando un 100 % de exact match en peticiones construidas con el mismo vocabulario del entrenamiento y un 85 % en peticiones con ciudades, temas y plantillas de frase nunca vistas. Es un artefacto de referencia para quien quiera entender el flujo completo de SFT con TRL y PEFT, no un modelo de produccion.

La relevancia actual esta en su tamano minimo (apto para GPU de consumo) y en su licencia Apache 2.0, que permite reutilizar la receta. No obstante, el propio autor advierte que los datos son sinteticos y basados en plantillas, y que las puntuaciones no deben interpretarse como una prevision de precision en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (r=16, alpha=32, dropout=0.05) sobre capas lineales |
| Parametros totales | 0,5 mil millones en el modelo base; el adaptador LoRA anade un subconjunto no especificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | no disponible; el ejemplo de uso emplea torch.float32 |
| Idiomas soportados | en (ingles unicamente) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5 mil millones de parametros. El entrenamiento usa LoRA con rango 16, alpha 32, dropout 0,05 sobre todas las capas lineales, mediante el SFTTrainer de TRL y calculando la perdida unicamente sobre la completion. El conjunto de datos es sintetico: 800 ejemplos de entrenamiento y 100 de validacion, generados con plantillas y sin datos privados ni de pacientes.

La tarea entrenada es de enrutamiento con cuatro herramientas fijas: get_weather (argumento city), convert_currency (amount numerico, from y to como codigos ISO), search_docs (query) y create_ticket (subject y priority con valores low, medium o high). El modelo debe copiar literalmente ciudades y temas, parsear cantidades y mapear expresiones como "dollars", "yen" o "sterling" a codigos ISO, y abstenerse con la frase "No tool is needed for that request." ante charla general, conocimiento comun o peticiones cercanas pero no ejecutables, como "How do exchange rates work?". El prompt del sistema y las definiciones de herramientas se distribuyen como ficheros tools.json y system_prompt.txt en el repositorio.

## Capacidades

- Generacion de llamadas a herramienta en formato estructurado con etiquetas tool_call y argumentos JSON tipados.
- Enrutamiento entre cuatro herramientas predefinidas y abstencion explicita cuando no procede llamar a ninguna.
- Normalizacion de argumentos: conversion de nombres de divisa a codigos ISO y de expresiones de urgencia ("urgent", "ASAP", "minor") a niveles de prioridad.
- Copia literal de entidades (ciudades, temas de documentacion, asuntos de ticket).
- Conversacion de un solo turno con plantilla de chat de Qwen (apply_chat_template con parametro tools).
- No soporta llamadas en paralelo, uso multi-turno de herramientas ni lectura de resultados de herramientas.
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Prototipado de asistentes con function calling: sirve como banco de pruebas para validar el esquema de herramientas, el parseo de la respuesta y la puerta de validacion antes de ejecutar acciones reales, sin coste de GPU elevado.
- Docencia y tutoriales de SFT: el repositorio hug-and-tune y el notebook 04_tool_calling.ipynb permiten reproducir el entrenamiento completo en Colab y entender el flujo TRL + PEFT de principio a fin.
- Enrutador ligero en entornos con recursos limitados: al caber en GPU de consumo, puede desplegarse como clasificador de intencion previo a un modelo mayor, derivando solo las peticiones que requieren razonamiento complejo.
- Automatizacion de soporte interno: con create_ticket y search_docs, puede clasificar solicitudes de empleados y abrir tickets con prioridad normalizada, siempre que se valide el argumento antes de actuar.
- Demostracion de evaluacion con conjuntos "seen" y "novel": util para ilustrar tecnicas de evaluacion honesta de generalizacion, con tasas de falsa llamada y llamada perdida y bootstrap pareado.
- Base para reentrenamiento con herramientas propias: la receta LoRA y el formato de datos son reutilizables para adaptar el modelo a un catalogo de herramientas distinto, sustituyendo tools.json y regenerando datos sinteticos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados), 200 peticiones por conjunto, 40 por clase, decodificacion greedy:

| Modelo | Conjunto | Exact match | Herramienta correcta o abstencion | Argumentos validos | Tasa de falsa llamada | Tasa de llamada perdida |
|---|---|---|---|---|---|---|
| Base sin fine-tuning | seen | 69,5 % | 93,5 % | 94,1 % | 27,5 % | 1,2 % |
| Base sin fine-tuning | novel | 56,5 % | 76,0 % | 95,5 % | 52,5 % | 14,4 % |
| Este adaptador | seen | 100,0 % | 100,0 % | 100,0 % | 0,0 % | 0,0 % |
| Este adaptador | novel | 85,0 % | 87,5 % | 100,0 % | 0,0 % | 11,9 % |

Mejora en exact match frente al modelo base (bootstrap pareado, 1.000 remuestreos): +30,5 puntos en seen (IC 95 % +24,0 a +37,0) y +28,5 puntos en novel (IC 95 % +22,5 a +34,5). El conjunto novel incluye ciudades, temas, asuntos y plantillas de frase nunca vistos en entrenamiento.

## Requisitos de hardware

- VRAM estimada: el ejemplo oficial usa float32, lo que ronda 2 GB para el modelo base de 0,5 mil millones de parametros mas el adaptador; en float16 o bfloat16 se reduce a aproximadamente 1 GB.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM es suficiente; tambien CPU para pruebas puntuales.
- Cabe en GPU de consumo: si, en RTX 3060, RTX 4060, RTX 4090 y similares, asi como en portatiles con GPU integrada de gama reciente.
- Opciones de despliegue: transformers con PEFT (flujo documentado), y en principio vLLM, TGI o llama.cpp tras fusionar el adaptador y convertir los pesos, aunque estas rutas no estan documentadas por el autor.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen2.5-0.5b-tool-calling-lora | 0,5 mil millones + LoRA | no disponible | Enrutador de 4 herramientas, ingles | Apache 2.0 | Hugging Face (adaptador PEFT) |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5 mil millones | no disponible en la informacion | Chat general, sin especializacion en tool calling | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct o superiores | 1,5 mil millones o mas | no disponible en la informacion | Chat general con mejor function calling nativo | Apache 2.0 | Hugging Face |

La comparativa con modelos de mayor tamano especializados en function calling no esta disponible en la informacion proporcionada. Frente al modelo base, la diferencia medida es la reportada en la seccion de benchmarks.

## Limitaciones y advertencias

- Datos sinteticos y basados en plantillas: los usuarios reales escriben peticiones mas largas, desordenadas y con varias partes; las puntuaciones no son una prevision de precision en produccion.
- Solo cuatro herramientas y una unica llamada por turno; no fue entrenado para llamadas en paralelo, uso multi-turno de herramientas ni lectura de resultados.
- Cambiar la lista de herramientas altera el comportamiento: las definiciones forman parte del prompt y debe usarse tools.json tal cual o reentrenar.
- Solo ingles y un conjunto cerrado de divisas (USD, GBP, EUR, JPY, CAD, AUD).
- No es un mecanismo de seguridad: toda respuesta debe parsearse, validarse contra el esquema y comprobarse contra una lista blanca antes de ejecutar acciones.
- Fallos conocidos en el conjunto novel: 19 de los 30 errores provienen de una unica plantilla no vista ("I'm stuck on X, is there a guide?"), que el modelo trata como charla y abstiene; 4 errores son correcciones de Reykjavik a "Reykjavík" con espacio inicial; el resto son tickets mal enrutados a search_docs.
- Riesgo de alucinacion en argumentos fuera del vocabulario de entrenamiento, aunque la tasa de argumentos validos en novel fue del 100 % en la evaluacion del autor.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/StatsGary/qwen2.5-0.5b-tool-calling-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Repositorio del tutorial hug-and-tune: https://github.com/StatsGary/hug-and-tune
- Notebook 04_tool_calling.ipynb: https://colab.research.google.com/drive/1caLnCL64hLS9e3Ty__lfQ9eErn5DGqKT
