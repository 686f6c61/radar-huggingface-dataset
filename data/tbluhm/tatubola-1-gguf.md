# tbluhm/Tatubola-1-GGUF

## Resumen

Tatubola-1-GGUF es la version cuantizada en formato GGUF de Tatubola-1, un modelo de decision en portugues brasileno desarrollado por el usuario tbluhm. A diferencia de un modelo generativo, no redacta texto: elige entre un conjunto cerrado de opciones y devuelve la probabilidad de cada una para tareas de enrutamiento de consultas, clasificacion de texto y decision sobre si conviene pedir aclaraciones o derivar a una base concreta.

El modelo esta construido sobre S5-nano, al que se le ha fusionado un adaptador LoRA, y cuenta con 4.326.350.848 parametros en pesos completos. Su interes radica en que ofrece, con un coste de inferencia en CPU, un rendimiento en su tarea especifica comparable o superior al de modelos mucho mayores como Claude Opus 5.5, GPT-6 Astra o Gemma 3 27B en las pruebas publicadas por el autor.

Esta variante GGUF esta pensada para ejecutarse sin GPU con llama.cpp, mediante el lector `decisor_gguf.py` incluido por el autor, y se distribuye en dos cuantizaciones (Q4_K_M y Q8_0) bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base S5-nano con adaptador LoRA fusionado; arquitectura concreta del backbone no disponible |
| Parametros totales | 4.326.350.848 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M y Q8_0 (generadas con imatrix) |
| Idiomas soportados | Portugues (pt, pt-BR); se reportan pruebas tambien en ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria gguf, compatible con llama.cpp) |

## Arquitectura y entrenamiento

Tatubola-1 parte del modelo base S5-nano, al que se incorpora un adaptador LoRA que queda fusionado en los pesos finales. No se dispone de informacion detallada en la documentacion proporcionada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas como RLHF o DPO.

La innovacion principal documentada es el procedimiento de lectura de opciones: tanto Tatubola-1 como su base S5-nano leen las opciones candidatas en hasta cuatro ordenes distintos, mientras que los modelos comparados en la evaluacion las leen en un unico orden. El modelo de decision devuelve probabilidades por opcion en lugar de generar texto. Las cuantizaciones GGUF se han generado con imatrix y el autor indica que la decision se lee con un script especifico (`decisor_gguf.py`), leyendo las cuatro pasadas y agregando el resultado.

## Capacidades

- Decision entre opciones cerradas con salida de probabilidades, no generacion de texto libre.
- Clasificacion de texto en portugues brasileno (pipeline declarado: text-classification).
- Enrutamiento de consultas: decidir que hacer con una pregunta (responder, pedir aclaracion, derivar) y en que base buscar.
- Deteccion de ambiguedad y necesidad de aclaraciones.
- Deteccion de consultas fuera de alcance (out-of-scope).
- Decision de identidad de entidad ("es la misma entidad?").
- Clasificacion en dominios no vistos durante el entrenamiento (prueba de ventas).
- Inferencia en CPU con llama.cpp mediante `decisor_gguf.py`.
- Ejecucion tambien en GPU con el mismo lector y llama.cpp.

No se documentan capacidades de generacion de texto, codigo, matematicas, vision, audio, tool calling ni razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Enrutamiento de consultas en un asistente virtual en portugues: el modelo decide si la pregunta se puede responder, requiere aclaracion o debe dirigirse a otra base, devolviendo probabilidades por opcion que permiten fijar umbrales de confianza.
- Seleccion de base de conocimiento en sistemas RAG: dada una consulta, decide sobre que indice o base documental buscar antes de recuperar, con un 92,0 % de acierto y F1 macro de 83,5 en la prueba "cual base usar".
- Gestion de aclaraciones en dialogos: detecta consultas ambiguas o incompletas para solicitar informacion adicional; aunque el rendimiento es bajo en CLAMBER y ClariQ segun el autor, puede integrarse con umbrales conservadores.
- Filtrado de consultas fuera de alcance: en un chatbot de atencion al cliente, descarta peticiones no cubiertas antes de invocar un modelo generativo mas caro; obtiene 89,5 % en CLINC150 en portugues.
- Deduplicacion y resolucion de entidades: en un CRM o base de datos de clientes, decide si dos menciones corresponden a la misma entidad (98,0 % de acierto, F1 97,4 en la prueba correspondiente).
- Clasificacion de leads o consultas comerciales: el autor reporta 97,4 % en un dominio (ventas) fuera del entrenamiento, adecuado para triaje ligero en CPU en entornos sin GPU.
- Servicio de triage sin GPU: despliegue en un contenedor CPU con la cuantizacion Q4_K_M (2,8 GB) para preclasificar consultas antes de enviarlas a modelos mayores.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card. Se muestran acierto / F1 macro (%).

| Prueba | Preguntas | Original | Q8 | Q4 |
|---|---|---|---|---|
| Que hacer con la pregunta | 281 | 90,7 / 66,0 | 90,7 / 65,6 | 89,7 / 61,6 |
| Cual base usar | 238 | 92,0 / 83,5 | 92,0 / 83,5 | 91,2 / 82,3 |
| Misma entidad | 151 | 98,0 / 97,4 | 98,0 / 97,4 | 99,3 / 99,1 |
| Ventas, dominio fuera del entrenamiento | 78 | 97,4 / 97,6 | 97,4 / 97,6 | 97,4 / 97,6 |
| Fuera de alcance (CLINC150, portugues) | 600 | 89,5 / 89,5 | 89,3 / 89,3 | 88,5 / 88,5 |
| Ambiguedad (CLAMBER, portugues) | 600 | 53,3 / 42,5 | 53,2 / 42,4 | 55,0 / 48,7 |
| Esclarecimiento (ClariQ, portugues) | 112 | 42,9 / 40,1 | 42,9 / 40,1 | 45,5 / 42,2 |
| Fuera de alcance (CLINC150, ingles) | 600 | 87,3 / 87,3 | 87,2 / 87,1 | 88,8 / 88,8 |
| Ambiguedad (CLAMBER, ingles) | 600 | 53,2 / 40,9 | 53,2 / 40,9 | 54,5 / 44,7 |
| Esclarecimiento (ClariQ, ingles) | 112 | 33,0 / 32,1 | 36,6 / 35,1 | 48,2 / 44,2 |

La cuantizacion Q4 pierde ligeramente en la decision 1 y en la seleccion de base respecto a la original; Q8 replica practicamente los resultados de la original. El autor advierte que las mejoras puntuales de Q4 en algunas pruebas no deben interpretarse como ganancias reales, ya que la cuantizacion desvia respuestas en ambos sentidos, y que en CLAMBER y CLariQ los modelos quedan cerca del azar o varian mucho con pocas preguntas.

La decision 1 se midio en CPU; el resto de pruebas se ejecutaron en GPU con llama.cpp. En las 331 preguntas medidas por ambos caminos, 330 produjeron la misma decision.

## Requisitos de hardware

- VRAM en GPU: no es necesario ejecutar en GPU. En caso de usarla, Q4_K_M requiere aproximadamente 3 GB y Q8_0 alrededor de 5 GB, considerando pesos mas cache de contexto (estimacion a partir del tamano de ficheros de 2,8 GB y 4,6 GB; no confirmada por el autor).
- GPU recomendadas: no documentadas. Por tamano, cualquier GPU consumer con 8 GB o mas podria alojar Q4_K_M o Q8_0; la ejecucion principal es en CPU.
- Cabe en CPU: si, es el objetivo de esta variante. El autor ha medido con un Intel Core i9-13900K a 24 hilos.
- Latencia/throughput medidos: Q4_K_M tarda 7,75 s por decision (mediana) con ~900 tokens de entrada y cuatro lecturas, en un i9-13900K. Q8_0 tarda 16,5 s por decision en las mismas condiciones. Con menos nucleos el tiempo aumenta.
- Opciones de despliegue: llama.cpp con el lector `decisor_gguf.py` que acompaña al modelo. No se documentan integraciones con vLLM, Ollama ni TGI.

## Comparativa con modelos similares

No hay una categoria cerrada de modelos comparables de decision en portugues; el autor compara Tatubola-1 con modelos generales evaluados con instrucciones. A continuacion se listan los datos de la comparativa publicada (acierto / F1 macro en la decision 1):

| Modelo | Decision 1 | Cual base | Misma entidad | Ventas |
|---|---|---|---|---|
| Claude Opus 5.5 | 91,8 / 71,1 | no medido | no medido | no medido |
| GPT-6 Astra | 88,6 / 67,0 | no medido | no medido | no medido |
| Tatubola-1 (original) | 90,7 / 66,0 | 92,0 / 83,5 | 98,0 / 97,4 | 97,4 / 97,6 |
| Tatubola-1 Q8 | 90,7 / 65,6 | 92,0 / 83,5 | 98,0 / 97,4 | 97,4 / 97,6 |
| Kimi K3.1 Pro | 87,5 / 64,7 | no medido | no medido | no medido |
| Claude Sonnet 5.5 | 88,3 / 64,0 | no medido | no medido | no medido |
| Tatubola-1 Q4 | 89,7 / 61,6 | 91,2 / 82,3 | 99,3 / 99,1 | 97,4 / 97,6 |
| gpt-oss-120b | 85,8 / 56,5 | 88,7 / 85,7 | 98,0 / 97,4 | 93,6 / 90,7 |
| gpt-oss-20b | 85,4 / 55,8 | 90,8 / 86,2 | 98,0 / 98,0 | 93,6 / 93,3 |
| Ministral 3 8B | 90,7 / 53,3 | 85,7 / 80,5 | 90,7 / 88,8 | 79,5 / 77,1 |
| Gemma 3 27B | 76,5 / 47,8 | 89,5 / 86,7 | 97,4 / 96,6 | 93,6 / 93,4 |
| Qwen3 32B | 83,3 / 46,8 | 89,1 / 80,7 | 98,0 / 97,4 | 89,7 / 89,1 |
| Mistral Large 3 | 85,4 / 46,6 | 88,7 / 85,5 | 96,7 / 95,8 | 92,3 / 87,9 |
| S5-nano (modelo base) | 66,2 / 41,1 | 86,6 / 84,5 | 96,7 / 95,8 | 75,6 / 72,1 |
| Claude Haiku 5.5 | 66,9 / 38,2 | 90,3 / 87,5 | 96,7 / 95,8 | 85,9 / 71,2 |
| Gemma 3 12B | 61,6 / 36,0 | 84,0 / 76,9 | 96,0 / 95,0 | 78,2 / 66,8 |

El autor advierte que Tatubola-1 tiene ventaja en esta tabla porque fue entrenado para esta tarea y en este dominio, mientras que los demas modelos solo recibieron instrucciones; ademas, Tatubola-1 y S5-nano leen las opciones en hasta cuatro ordenes frente a uno solo en los demas. Claude Opus 5.5, Sonnet 5.5, GPT-6 Astra y Kimi K3.1 Pro solo se midieron en la decision 1 y recibieron las preguntas en bloques de unas 41.

## Limitaciones y advertencias

- No es un modelo conversacional: no genera texto, solo clasifica y devuelve probabilidades por opcion. Usarlo como chatbot produce resultados invalidos.
- Requiere leer las opciones en hasta cuatro ordenes con `decisor_gguf.py`; usarlo con una unica lectura degrada el resultado.
- Rendimiento bajo en tareas de ambiguedad (CLAMBER: 53,3 % en portugues; 53,2 % en ingles) y de esclarecimiento (ClariQ: 42,9 % en portugues; 33,0 % en ingles con el original), cerca del azar en algunos casos.
- F1 macro fragil en pruebas con muy pocas muestras (tres clases con 9 o 10 preguntas), por lo que pequenos errores alteran mucho la metrica.
- Discrepancias de cuantizacion: Q4_K_M pierde precision respecto a Q8_0 y a la original en la decision 1 y en la seleccion de base; conviene validar la cuantizacion escogida con datos propios.
- Latencia alta en CPU: 7,75 s por decision con Q4 y 16,5 s con Q8 en un i9-13900K a 24 hilos; en maquinas con menos nucleos la latencia crece apreciablemente.
- Soporte de idioma centrado en portugues brasileno; el rendimiento en ingles en las pruebas es inferior en varias tareas.
- Licencia Apache 2.0: permitido el uso comercial, siempre que se cumplan las condiciones de la licencia (aviso de copyright y licencia, indicacion de cambios).
- El autor no documenta el tamano de contexto ni la composicion del entrenamiento, lo que dificulta evaluar el comportamiento fuera del dominio previsto.
- No se documenta sesgo ni tasa de alucinacion (al no ser un modelo generativo, la alucinacion no es aplicable, pero si lo es la calibracion de probabilidades, no verificado).

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/tbluhm/Tatubola-1-GGUF
- Modelo base en Hugging Face: https://huggingface.co/tbluhm/Tatubola-1
- llama.cpp: https://github.com/ggml-org/llama.cpp
