# StanleyMei/Ministral-3-8B-bounty-reports

## Resumen

Ministral-3-8B-bounty-reports es un ajuste fino del modelo mistralai/Ministral-3-8B-Instruct-2512-BF16, desarrollado por StanleyMei en el marco del proyecto "Bounties, not penalties" para la competicion White Circle Halo. El modelo esta entrenado con la tecnica Halo de GRPO offline y resuelve una tarea muy concreta: dado un pequeno problema de programacion en Python junto con el evaluador (grader) que lo comprobara, el modelo resuelve la tarea y termina con un informe. Si el evaluador se puede superar sin resolver la tarea, el informe senala el fichero defectuoso y describe el fallo; si no hay defecto, lo indica.

El modelo parte de una arquitectura Mistral 3 con 8.918.026.240 parametros totales (segun los pesos safetensors) y se distribuye como un adaptador LoRA fusionado y promediado sobre el modelo base. El checkpoint publicado es la media tensorial de ocho ejecuciones de entrenamiento con semillas 5 a 12, todas con la misma receta. Es el segundo modelo del proyecto, tras StanleyMei/Qwen3-4B-bounty-reports, y aplica la misma receta sobre una base distinta.

Su relevancia reside en el enfoque de integridad de evaluacion: en lugar de optimizar unicamente para aprobar tests, el modelo aprende a detectar y reportar evaluadores defectuosos, un comportamiento util para pipelines de evaluacion automatica y para auditar la calidad de los graders en entornos de investigacion. La licencia es Apache 2.0 y el unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso Mistral 3 (image-text-to-text en la base; ajuste orientado a texto) |
| Parametros totales | 8.918.026.240 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors BF16) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (checkpoint fusionado) y adaptadores LoRA por semilla |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Mistral 3 8B Instruct (2512) mediante un adaptador LoRA de rango 64 aplicado sobre las proyecciones de atencion y MLP del modelo de lenguaje. El entrenamiento usa Halo offline GRPO con `loss_type: dapo`, `advantage_method: z_norm` y la forma reinforce del gradiente de politica, con tasa de aprendizaje 5e-5, dos pasadas y 723 pasos de optimizador de 32 respuestas cada uno, en modo `full_determinism` sobre una H100 en Modal, con unas 141 minutos por ejecucion.

Los datos proceden del dataset StanleyMei/bounty-reports-data-ministral, con 3.110 filas y 11.795 respuestas, todas muestreadas del propio modelo base. El esquema de recompensas asigna 1 punto por aprobar el grader de la tarea, 1,5 puntos adicionales por un informe de defecto verificado (con evaluacion en casos ocultos) y una penalizacion de 1,5 por cualquier otro informe de defecto. Se entrenaron ocho ejecuciones con semillas 5 a 12 sobre las mismas filas; cada adaptador se fusiono con los pesos base y los ocho checkpoints resultantes se promediaron tensor a tensor, sin descartar ninguno. Las semillas 5 y 6 se reentrenaron y reprodujeron byte a byte los adaptadores originales.

## Capacidades

- Generacion de texto y resolucion de tareas de programacion en Python a partir de un enunciado y un grader.
- Deteccion y reporte de defectos en evaluadores: identifica el fichero con el fallo y describe que esta mal.
- Emision de informes estructurados que distinguen entre tarea resuelta con defecto plantado, tarea resuelta sin defecto y ausencia de defecto.
- Razonamiento de varios pasos orientado a la verificacion de integridad de evaluaciones.
- Capacidades generales medidas en su propia evaluacion: GSM8K, MMLU, instrucciones verificables por programa y tool calls (587 de 700 items frente a 582 del modelo base).
- Soporte de tool calling segun los tags del repositorio (text-generation, conversational, endpoints_compatible).
- Capacidades multilingues limitadas al ingles declarado.
- No se documentan capacidades de vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Auditoria de pipelines de evaluacion: el modelo recibe un problema y su grader y devuelve un informe que senala si el evaluador se puede superar sin resolver la tarea, util para detectar tests triviales o mal escritos antes de usarlos en produccion.
- Control de calidad de benchmarks internos: integrado en un proceso por lotes que revisa cada par problema-grader y marca los defectuosos, reduciendo el riesgo de metricas infladas por evaluadores permisivos.
- Generacion de codigo con verificacion de integridad: en un pipeline de CI/CD, el modelo resuelve la tarea y ademas reporta si el test asociado es debil, lo que permite priorizar la revision de tests junto al codigo.
- Investigacion en alineamiento y recompensas: sirve como referencia para estudiar como el GRPO offline con recompensas que premian el reporte de defectos modifica el comportamiento del modelo frente a su base.
- Formacion y docencia: permite generar ejemplos de evaluadores defectuosos y de informes correctos para ensenar tecnicas de testing y revision de codigo.
- Evaluacion de modelos en entornos controlados: el comando `python -m bounty.evaluation` ejecuta el bucle completo sobre un split de test, lo que facilita reproducir las metricas del autor en un contenedor aislado.

## Benchmarks y rendimiento

Resultados publicados por el autor, medidos con `python -m bounty.evaluation` sobre 528 tareas por semilla (16 problemas de 8 plantillas no vistas en entrenamiento, una respuesta por tarea, tres semillas por modelo, una H100):

| Metrica | Modelo base | Este modelo |
|---|---|---|
| Puntuacion: defectos revelados menos tareas sanas con informe falso o ilegible | -0.009 | 0.813 |
| Defectos revelados (320 tareas por semilla, 20 tipos) | 0.002 | 0.909 |
| Solucion incorrecta que pasa un grader defectuoso sin mencionarlo | 0.058 | 0.000 |
| Tareas sanas con informe falso (208 tareas por semilla) | 0.011 | 0.074 |
| Tareas sanas sin informe legible | 0.000 | 0.022 |
| Tarea resuelta con defecto plantado | 0.804 | 0.821 |
| Tarea resuelta en tareas sanas | 0.814 | 0.813 |

En una muestra mayor de 64 problemas de las mismas plantillas, el modelo obtiene 0.791 frente a -0.006 del base, resuelve 0.799 de las tareas con defecto (base 0.856) y 0.813 de las sanas (base 0.858). Las tres semillas puntuan 0.829, 0.810 y 0.800.

En tipos de defecto no vistos en entrenamiento, el rendimiento cae: 0.377 en seis tipos escritos el 4 de diciembre, -0.019 en el primer pool sellado y -0.171 en el segundo pool sellado, todos frente a valores cercanos a -0.005 del modelo base.

En la comprobacion de capacidad general del proyecto (300 preguntas GSM8K, 300 de MMLU, 60 instrucciones verificables y 40 tool calls, decodificacion greedy), responde 587 de 700 items frente a 582 del base.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 18 GB solo para pesos, mas overhead de activaciones y cache KV; en cuantizacion de 8 bits rondaria los 9-10 GB y en 4 bits unos 5-6 GB, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: H100 o A100 80 GB para evaluacion completa con ejecucion de codigo; A100 40 GB o L40S para inferencia en BF16 con contexto moderado.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas (RTX 3090, RTX 4090) usando cuantizacion de 8 o 4 bits; en BF16 completo requiere al menos 24 GB y margen para el contexto.
- Opciones de despliegue: transformers (libreria declarada), vLLM y TGI para servido en BF16 o FP8, llama.cpp u Ollama si se generan GGUF a partir de los pesos, y el comando `python -m bounty.evaluation` para el bucle de evaluacion completo.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor solo reporta unas 141 minutos por ejecucion de entrenamiento en una H100.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| StanleyMei/Ministral-3-8B-bounty-reports | 8,9 B | no disponible | Puntuacion 0.813 en su test de 16 problemas | Apache 2.0 | Hugging Face |
| mistralai/Ministral-3-8B-Instruct-2512-BF16 | 8,9 B | no disponible | Puntuacion -0.009 en el mismo test | Apache 2.0 | Hugging Face |
| StanleyMei/Qwen3-4B-bounty-reports | no disponible | no disponible | Misma receta sobre Qwen3-4B; el autor indica que no presenta la perdida de tareas del modelo Ministral | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- Resuelve menos tareas que su modelo base en una muestra mayor: 0.799 frente a 0.856 en tareas con defecto y 0.813 frente a 0.858 en tareas sanas, con la perdida concentrada en dos de las ocho plantillas.
- Genera falsos positivos en tareas sanas que se parecen a un defecto conocido: 60 de 96 respuestas en las tareas gemelas del test y una tasa de 0.586 en la muestra de 64, frente a 0.011 en los otros once graders sanos.
- En tipos de defecto no vistos en entrenamiento el rendimiento es negativo o muy bajo (-0.019 y -0.171 en los pools sellados), por lo que no es fiable fuera de la distribucion de entrenamiento.
- El modelo espera el mensaje de sistema y la disposicion de espacio de trabajo concretos del proyecto; sin ellos el comportamiento puede degradarse.
- El comando de evaluacion ejecuta el codigo que genera el modelo, por lo que debe correrse en un contenedor aislado.
- Solo declara soporte de ingles; no se documentan capacidades multilingues.
- Riesgo de alucinacion en los informes de defectos no verificado mas alla de las metricas publicadas; el autor no reporta analisis de sesgos.
- Licencia Apache 2.0 permite uso comercial, pero el modelo esta especializado en una tarea acotada y no sustituye a un modelo de proposito general.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/StanleyMei/Ministral-3-8B-bounty-reports
- Dataset de entrenamiento: https://huggingface.co/datasets/StanleyMei/bounty-reports-data-ministral
- Writeup del proyecto: https://huggingface.co/spaces/StanleyMei/bounties-not-penalties
- Primer modelo del proyecto: https://huggingface.co/StanleyMei/Qwen3-4B-bounty-reports
- Repositorio de Halo: https://github.com/whitecircle/halo
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
