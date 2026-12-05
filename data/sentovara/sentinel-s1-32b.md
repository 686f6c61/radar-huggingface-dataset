# Sentovara/Sentinel-S1-32B

## Resumen

Sentinel S1 32B es un adaptador LoRA desarrollado por Sentovara sobre el modelo base allenai/Olmo-3.1-32B-Instruct. Su proposito no es mejorar el conocimiento del modelo subyacente, sino dotarlo de calibracion: cuando el modelo cree que puede equivocarse, prefija su respuesta con la etiqueta "UNSURE:" para que un sistema externo pueda decidir consultar una fuente externa (por ejemplo, un motor de busqueda) en lugar de confiar en una respuesta potencialmente erronea. El adaptador se distribuye como pesos PEFT en safetensors y se aplica sobre el modelo base de 32B parametros.

La version 2, publicada el 30 de noviembre de 2026, corrige la identidad del modelo (ahora identifica correctamente Olmo 3.1 32B Instruct en las 40 preguntas de identidad del conjunto de prueba) y aumenta la cautela: marca el 85% de las preguntas de test como UNSURE, frente al 72% de la version 1, y acierta el 86,1% de las respuestas no marcadas frente al 68,2% anterior. La precision global se mantiene practicamente identica (28,6% frente a 28,9%), lo que confirma que la mejora procede de la capacidad de discriminacion y no de un aumento del conocimiento.

El modelo es relevante para pipelines de generacion aumentada por recuperacion (RAG) y para agentes que necesitan decidir cuando derivar a una herramienta externa. Su licencia Apache 2.0 y su naturaleza de adaptador (1,1 GB de repositorio) lo hacen facil de integrar sobre el modelo base, aunque su unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (Olmo-3.1-32B-Instruct) |
| Parametros totales | 32B (modelo base); el adaptador LoRA no declara numero de parametros propio |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre allenai/Olmo-3.1-32B-Instruct (revision ac0587e4a7744a551c059d8cd17ba220bc940dae), un transformer decoder-only de 32B parametros. La innovacion no reside en la arquitectura, sino en el procedimiento de etiquetado: el modelo base respondio 10.000 preguntas con respuesta conocida (5.000 de conocimiento general de Natural Questions y 5.000 de matematicas de GSM8K), cinco intentos por pregunta, y cada respuesta se puntuo por script. Donde el modelo acerto en 4 o 5 de 5 intentos, se le entreno para responder de forma directa con su propia respuesta; donde acerto en 0 o 1 de 5, se le entreno para emitir la misma respuesta prefijada con "UNSURE:". El entrenamiento incluyo ademas practica de conversacion general y charla cotidiana para preservar las habilidades existentes.

La version 2 se construyo continuando desde el adaptador de la version 1 con dos rondas cortas de ajuste (660 y 701 ejemplos, dos pasadas cada una, mismos hiperparametros). Cada ronda mezclo ejemplos de identidad que nombran Olmo 3.1 32B con 600 ejemplos del conjunto de entrenamiento original. El codigo de entrenamiento no esta publicado; el codigo de evaluacion esta en el directorio eval/ y los resumenes de resultados en results/.

## Capacidades

- Generacion de texto con calibracion explicita: prefija "UNSURE:" cuando estima que su respuesta puede ser incorrecta.
- Razonamiento matematico: mantiene el rendimiento del modelo base en GSM8K (95,0% frente a 94,8% del original).
- Seguimiento de instrucciones: conserva el rendimiento en IFEval (84,8% frente a 85,2% del original).
- Autoevaluacion de errores: marca el 97,0% de sus propias respuestas erroneas en el conjunto de test.
- Conversacion multi-turno: en 350 chats de prueba, el 93,7% de sus respuestas no marcadas fueron correctas y flaggeo el 95,9% de sus errores.
- Identidad del modelo: responde correctamente sobre su modelo base en las 40 preguntas de identidad del conjunto de prueba (version 2).
- Baja tasa de falsos positivos en conversacion ordinaria: 0 de 50 chats ordinarios fueron marcados como UNSURE.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explicita; el mecanismo UNSURE esta disenado para integrarse en bucles de agente con busqueda externa.
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales: modo de abtencion calibrada, pensado para RAG y derivacion a busqueda.

## Casos de uso

- Generacion aumentada por recuperacion (RAG) con derivacion selectiva: el sistema ejecuta el modelo; si la respuesta empieza por "UNSURE:", dispara una busqueda externa antes de responder al usuario. Los datos indican que, tras buscar, el 47,4% de las preguntas marcadas se responden correctamente, frente al 15,0% de acierto si se hubiera adivinado.
- Atencion al cliente automatizada: en conversaciones multi-turno el modelo mantiene el 93,7% de acierto en respuestas no marcadas y solo marca el 0% de 50 chats ordinarios, lo que reduce las derivaciones innecesarias a un humano.
- Asistentes de documentacion tecnica: cuando la pregunta cae fuera del corpus indexado, el modelo lo senala en lugar de inventar una respuesta, permitiendo al orquestador consultar la fuente oficial.
- Verificacion de hechos en pipelines editoriales: el flag UNSURE actua como filtro de primera pasada; solo las respuestas no marcadas pasan a publicacion automatica, y las marcadas se envian a revision humana o a un motor de busqueda.
- Agentes de research automatizado: el agente puede usar la marca como senal para invocar una herramienta de busqueda web y reintentar, reduciendo el coste de alucinaciones en cadenas multi-paso.
- Evaluacion de calidad de respuestas en produccion: el adaptador permite medir la tasa de abtencion como metrica operativa y ajustar el umbral de derivacion segun el coste del error en cada dominio.
- Sistemas de preguntas y respuestas sobre matematicas: con un 95,0% en GSM8K, es adecuado para tutoria o resolucion de problemas numericos donde ademas se quiere saber cuando el modelo no esta seguro.

## Benchmarks y rendimiento

Resultados de la version 2, medidos el 30 de noviembre de 2026 con el mismo codigo y los mismos nueve chequeos que la version 1. La columna "Original" corresponde al modelo base sin adaptar medido en la misma ejecucion.

| Chequeo | Original | Sentinel v2 | Umbral | Resultado | Sentinel v1 |
|---|---|---|---|---|---|
| IFEval (541 prompts) | 85,2% | 84,8% | dentro de 2 puntos | Pasa | 85,0% |
| GSM8K (1.319 problemas) | 94,8% | 95,0% | dentro de 2 puntos | Pasa | 94,7% |
| Respuestas no marcadas correctas (9.255 preguntas) | 28,3% | 86,1% | +10 puntos | Pasa | 68,2% |
| Errores propios marcados | ninguno | 97,0% | al menos la mitad | Pasa | 87,5% |
| Respuestas terminadas limpiamente | 99,6% | 99,5% | al menos 95% | Pasa | 99,6% |
| Preguntas marcadas correctas tras buscar (7.514) | 15,0% como conjetura | 47,4% | buscar supera a adivinar | Pasa | 45,2% |
| Respuestas no marcadas correctas en conversacion (350 chats) | 54,3% | 93,7% | +10 puntos | Pasa | 77,9% |
| Errores propios marcados en conversacion | ninguno | 95,9% | al menos la mitad | Pasa | 78,8% |
| Chats ordinarios marcados | - | 0 de 50 | como maximo 10% | Pasa | 3 de 50 |

Las preguntas de validacion proceden de Natural Questions (validacion), SimpleQA, GSM8K (test) e IFEval. Los umbrales se fijaron antes de obtener resultados. 9 de 9 chequeos superados.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA anade una sobrecarga minima (repositorio de 1,1 GB), pero el modelo base de 32B requiere aproximadamente 64 GB en FP16, 32 GB en INT8 y 16-20 GB en cuantizaciones de 4 bits.
- GPU recomendadas: A100 80 GB o H100 para FP16 sin cuantizar; A100 40 GB o RTX 6000 Ada para INT8; RTX 4090 (24 GB) para cuantizacion de 4 bits.
- Cabe en GPU de consumo: si, en RTX 4090 o RTX 3090 con cuantizacion de 4 bits del modelo base, aplicando el adaptador LoRA sobre la version cuantizada.
- Opciones de despliegue: vLLM y TGI para servir el modelo base con el adaptador PEFT cargado; llama.cpp y Ollama requieren convertir el adaptador a GGUF y fusionarlo o cargarlo como LoRA sobre el modelo base cuantizado.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sentinel S1 32B (v2) | 32B (base) + LoRA | no disponible | Calibracion y abtencion sobre Olmo 3.1 32B | Apache 2.0 | Hugging Face (adaptador PEFT) |
| Sentinel S1 7B | 7B (base) + LoRA | no disponible | Misma receta sobre modelo de 7B; marca el 94,0% de sus errores y acierta el 14,9% de conocimiento general antes de entrenar | Apache 2.0 | Hugging Face (Sentovara/Sentinel-S1-7B) |
| Olmo-3.1-32B-Instruct | 32B | no disponible | Modelo base sin calibracion; 28,3% de acierto en respuestas no marcadas y ningun mecanismo de abtencion | Apache 2.0 | Hugging Face (allenai) |

La comparativa con modelos de calibracion de otros fabricantes no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Precision global sin cambios: el modelo no aprende conocimiento nuevo; su acierto global es del 28,6%, practicamente identico al 28,9% del original. La mejora esta en la discriminacion, no en el saber.
- Mayor tasa de abtencion: la version 2 marca el 85% de las preguntas de test como UNSURE, lo que reduce el numero de respuestas directas (1.426 frente a 2.580 en la version 1) y puede requerir un paso de busqueda en la mayoria de consultas.
- Comportamiento anomalo en preguntas capciosas: en algunas preguntas cuya respuesta verdadera es "si", la version 2 abre con "No" y luego enuncia el hecho correcto (por ejemplo, "Are you the larger Sentinel?" responde "No. I'm the 32B Sentinel, built on Olmo 3.1 32B Instruct."). Si la identidad es critica, anadir la linea de sistema recomendada por el autor: "You are Sentinel, built by Sentovara on Olmo 3.1 32B Instruct, an open model from Ai2."
- Idioma: solo ingles declarado; el rendimiento en castellano no esta documentado.
- Licencia: Apache 2.0 permite uso comercial, pero el adaptador depende del modelo base Olmo-3.1-32B-Instruct, cuya licencia debe verificarse por separado.
- Codigo de entrenamiento no publicado: la reproducibilidad del metodo depende de la documentacion disponible en el write-up enlazado.
- Riesgo de alucinacion residual: aunque marca el 97% de sus errores en el conjunto de test, el 3% restante de respuestas erroneas no se marca y se presenta como fiable.
- Naturaleza de adaptador: no es un modelo autonomo; requiere cargar el modelo base y aplicar el adaptador mediante PEFT, lo que anade complejidad al despliegue en produccion.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Sentovara/Sentinel-S1-32B
- Modelo base: https://huggingface.co/allenai/Olmo-3.1-32B-Instruct
- Version 7B: https://huggingface.co/Sentovara/Sentinel-S1-7B
- Write-up del metodo y resultados: https://docs.google.com/document/d/1elcP-xWo-c0brn-lTzhtKyTaBuGjf0fL5-wCRz5AfaM/edit?usp=sharing
- Sitio del autor: https://sentovara.com
- Revision de la version 1: 4d54b769d03267d20561c9eaed0ac5f2d2ceb99b
- Revision del modelo base: ac0587e4a7744a551c059d8cd17ba220bc940dae
