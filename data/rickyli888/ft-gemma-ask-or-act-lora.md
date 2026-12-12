# rickyli888/ft-gemma-ask-or-act-lora

## Resumen

`ft-gemma-ask-or-act-lora` es un adaptador LoRA de tipo PEFT sobre el modelo base `google/gemma-4-26B-A4B-it`, desarrollado por el usuario rickyli888 para la White Circle Halo Competition. Su objetivo es acotado y muy especifico: ensenar al modelo a distinguir entre tres situaciones en una peticion de usuario: pedir una aclaracion breve cuando falta un detalle imprescindible, senalar explicitamente cuando algo en la peticion es incorrecto (por ejemplo, una fecha inexistente) y, en el resto de casos, responder directamente.

El adaptador no modifica la arquitectura del modelo base; se aplica como LoRA de rango 32 sobre las capas de atencion y se distribuye en formato safetensors con la libreria PEFT. El repositorio ocupa apenas 0,1 GB, lo que confirma que solo contiene los pesos del adaptador y no el modelo completo.

Su relevancia es practica: aborda el problema del "ask-or-act", es decir, cuando un asistente debe interrumpir para preguntar en lugar de asumir o alucinar. El autor reporta una mejora de 24,1 puntos porcentuales sobre el modelo base en una evaluacion de 480 peticiones generadas, con un intervalo de confianza del 95% de 21,4 a 26,8, aunque parte de esa mejora se atribuye a un cambio de estilo (respuestas mas cortas y directas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Gemma 4 (modelo base `google/gemma-4-26B-A4B-it`) |
| Parametros totales | no disponible (adaptador LoRA; el modelo base se denomina 26B-A4B) |
| Parametros activos | no disponible (el modelo base parece ser de tipo MoE segun su nomenclatura A4B, pero no se detalla en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | no disponible (entrenado y evaluado solo con peticiones en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 aplicado sobre las capas de atencion del modelo base Gemma 4 26B-A4B-it (revision `4d7ae4984b7db7de8f8457170b3f1a419ee76d52`). El entrenamiento se realizo con la herramienta Halo del proyecto White Circle, usando 1.740 pares de preferencia construidos a partir de respuestas generadas por el propio Gemma, con el metodo SMPO (preferencia sobre pares). Se entrenaron dos epocas (436 pasos) con semilla 42, en aproximadamente diez minutos sobre dos GPU H200.

La innovacion clave del dataset es que las peticiones se presentan en pares que difieren en un solo detalle, de modo que la respuesta correcta para una peticion es incorrecta para la otra. Esto fuerza al modelo a aprender a discriminar la presencia o ausencia de informacion critica, en lugar de memorizar plantillas de respuesta. El adaptador esta disenado para usarse sin system prompt y con el modo de razonamiento (thinking) desactivado.

## Capacidades

- Deteccion de peticiones incompletas: formula una unica pregunta corta de aclaracion cuando falta un dato necesario.
- Deteccion de errores en la peticion: senala explicitamente incoherencias como fechas inexistentes.
- Respuesta directa cuando la peticion esta completa y es correcta.
- Funcionamiento sin system prompt: el comportamiento esta incorporado en los pesos del adaptador.
- Compatibilidad con el modo thinking del modelo base, aunque la recomendacion del autor es desactivarlo.
- Capacidades heredadas del modelo base Gemma 4 26B-A4B-it (generacion de texto, razonamiento, codigo, matematicas), aunque el adaptador solo ha sido entrenado y evaluado para la tarea ask-or-act.
- Soporte de tool calling, agentes o vision: no disponible en la informacion proporcionada para el adaptador.

## Casos de uso

- Asistentes conversacionales de atencion al cliente: el adaptador permite que el asistente pida el dato que falta (por ejemplo, el numero de pedido) en lugar de inventarlo o dar una respuesta generica, reduciendo respuestas erroneas en conversaciones de soporte.
- Formularios y flujos de reserva: en sistemas que recogen datos estructurados (fechas, direcciones, identificadores), el modelo puede detectar fechas imposibles o datos incoherentes y pedir correccion antes de continuar el flujo.
- Agentes automatizados con tool calling: antes de invocar una herramienta, el adaptador ayuda a verificar que los argumentos necesarios estan presentes, evitando llamadas fallidas por parametros ausentes.
- Validacion de intenciones en pipelines de automatizacion: en un sistema que enruta peticiones a distintos servicios, el modelo puede marcar las peticiones ambiguas para revision humana en lugar de enrutarlas a ciegas.
- Chatbots de dominio regulado (banca, seguros, sanidad): cuando la peticion del usuario contiene un dato erroneo o incompleto, el modelo lo senala de forma explicita, lo que facilita el cumplimiento de requisitos de trazabilidad y reduce el riesgo de respuestas con informacion inventada.
- Evaluacion y generacion de datasets de aclaracion: el adaptador puede usarse como generador de ejemplos de peticiones ambiguas y de preguntas de aclaracion para entrenar o evaluar otros asistentes.
- Despliegue sobre el modelo base en produccion: al ser un adaptador LoRA ligero (0,1 GB), puede cargarse dinamicamente sobre una instancia existente de Gemma 4 26B-A4B-it sin duplicar el modelo completo, lo que abarata el coste de servir esta politica de comportamiento.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre 480 peticiones generadas, tres ejecuciones por peticion, temperatura 1, top-p 0,95 y top-k 64:

| Metrica | Base | Base con reglas en instrucciones (1 ejecucion) | Este adaptador |
|---|---|---|---|
| Todas las peticiones | 65,6% | 84,8% | 89,7% |
| Falta un detalle | 15,0% | 94,4% | 96,5% |
| No falta nada | 96,5% | 88,8% | 93,5% |
| Algo es incorrecto | 53,8% | 57,5% | 72,5% |
| Misma peticion, nada incorrecto | 97,1% | 98,8% | 96,3% |
| Tipos de peticion no vistos en entrenamiento | 56,3% | 82,5% | 84,8% |
| GSM8K, 150 preguntas (1 ejecucion) | 96,7% | 94,7% | 94,7% |
| ARC-Challenge, 150 preguntas (1 ejecucion) | 98,7% | 96,7% | 98,7% |

La mejora global sobre el modelo base es de 24,1 puntos (IC 95%: 21,4 a 26,8). El autor indica que aproximadamente 10 puntos corresponden a estilo: el modelo base a menudo formula la pregunta dentro de una respuesta larga, lo que el test contabiliza como incorrecto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador en si; depende del modelo base Gemma 4 26B-A4B-it. El adaptador anade solo 0,1 GB de pesos.
- GPU recomendadas: el autor entreno el adaptador en dos GPU H200. Para inferencia del modelo base se requiere hardware de gama alta; no se especifican requisitos concretos en la informacion.
- Cabe en GPU de consumo: no disponible; depende de la cuantizacion del modelo base.
- Opciones de despliegue: al ser un adaptador PEFT, puede cargarse con la libreria PEFT sobre el modelo base. El autor no documenta opciones como vLLM, llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ask-or-act | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ft-gemma-ask-or-act-lora (este) | LoRA sobre Gemma 4 26B-A4B-it | no disponible | 89,7% en 480 peticiones | Apache 2.0 | Hugging Face |
| Gemma 4 26B-A4B-it (base) | 26B (A4B) | no disponible | 65,6% en la misma evaluacion | no disponible en la informacion | Hugging Face |
| Gemma 4 26B-A4B-it con reglas en instrucciones | 26B (A4B) | no disponible | 84,8% (1 ejecucion) | no disponible en la informacion | Hugging Face |

No se dispone de datos de otros adaptadores de aclaracion comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Formula preguntas innecesarias en el 4,4% de las peticiones completas; en tipos de peticion no vistos en entrenamiento sube al 6,7%, y al 15% cuando la peticion se parece mucho a una que contiene un error.
- Detecta solo 1 de 66 dias de la semana incorrectos, por lo que la validacion de errores es limitada fuera de los casos entrenados.
- En 3 de las 150 preguntas de GSM8K, el modelo relee el problema buscando un detalle ausente hasta agotar el espacio de contexto.
- Entrenado y evaluado unicamente con peticiones de un solo turno en ingles y generadas por programa; no hay evidencia de su comportamiento en conversaciones multiturno, otros idiomas o peticiones escritas por humanos.
- Riesgo de alucinacion heredado del modelo base, aunque el adaptador reduce la tendencia a asumir datos ausentes.
- La licencia Apache 2.0 se aplica al adaptador; el uso comercial del modelo base Gemma 4 esta sujeto a los terminos de Google, que no se detallan en la informacion.
- El adaptador esta pensado para usarse sin system prompt y con thinking desactivado; otros usos pueden degradar el comportamiento entrenado.
- Sesgos conocidos: no disponibles en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/rickyli888/ft-gemma-ask-or-act-lora
- Write-up del autor: https://rickyli888-gemma-ask-or-act-writeup.static.hf.space
- Repositorio Halo: https://github.com/whitecircle/halo
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
