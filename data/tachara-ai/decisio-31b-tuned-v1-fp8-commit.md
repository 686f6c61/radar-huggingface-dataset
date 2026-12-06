# tachara-ai/Decisio-31b-tuned-v1-fp8-commit

## Resumen

Decisio-31b-tuned-v1-fp8-commit es un modelo derivado de google/gemma-4-31B-it, afinado por tachara-ai mediante un adaptador LoRA fusionado en los pesos y cuantizado en FP8. No es un modelo generativo al uso: responde preguntas cerradas sobre un texto o una imagen (si/no, eleccion unica entre hasta 255 opciones, o una puntuacion en una escala definida) devolviendo una probabilidad para cada opcion en un unico forward pass, sin generar texto que haya que parsear. Esta pensado para el servidor open source decisio, que convierte esas probabilidades en decisiones explotables.

El modelo resuelve el problema de extraer decisiones calibradas y estructuradas de un LLM sin depender de la generacion autoregresiva ni del parseo de la salida. Su relevancia practica esta en tareas de clasificacion, enrutamiento y triaje donde el coste de un error supera al de una maquina mas grande, especialmente en elecciones entre multiples opciones y en idiomas distintos del ingles. Con 31.273.088.876 parametros y un repositorio de 33,3 GB en FP8, esta disenado para ejecutarse en una sola GPU NVIDIA con vLLM.

La variante "commit" es la version afinada de referencia en FP8; el autor la presenta como el modelo Decisio mas preciso, por delante de Decisio v3 (12B) en exactitud a costa de mayor latencia y memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Gemma 4 31B), con LoRA fusionado en los pesos |
| Parametros totales | 31.273.088.876 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (esta variante); pesos bf16 disponibles para comparacion segun la model card |
| Idiomas soportados | no disponibles (la model card reporta evaluacion en "otros idiomas" sin listarlos) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-31B-it, un transformer de 31B parametros, sobre el que se aplica un ajuste fino con un adaptador LoRA que posteriormente se fusiona en los pesos base. El resultado se distribuye en FP8 mediante compressed-tensors, lo que reduce el repositorio a 33,3 GB. La innovacion principal no esta en la arquitectura sino en el paradigma de inferencia: en lugar de generar texto, el modelo produce en un solo forward pass una distribucion de probabilidad sobre opciones tipadas (noul para si/no, choice para eleccion multiple, score para escalas). El servidor decisio actua como capa de servicio y anade un "calculator" (un pequeno tagger fijado a un commit) que interviene en el modo "as served".

No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card si indica que se midieron conjuntos held-out (800 preguntas mixtas, 4.848 en otros idiomas y 1.178 fuera de la distribucion de entrenamiento) y que el conjunto mixto y el de 1.178 se usaron para elegir el checkpoint, mientras que las preguntas en otros idiomas no. Tambien se reporta calibracion: en las 4.848 preguntas en otros idiomas la confianza declarada se desvia de la frecuencia real de acierto en 1,9 puntos de media.

## Capacidades

- Respuesta a preguntas cerradas de tipo si/no (noul), con probabilidad de "si".
- Eleccion unica entre hasta 255 opciones (choice), con distribucion de probabilidades por opcion.
- Puntuacion en una escala definida por el usuario (score), devolviendo nivel esperado y distribucion.
- Multiples preguntas por peticion en un mismo forward pass.
- Procesamiento de imagenes con `--images on`: preguntas sobre una foto y preguntas de cajas (box questions).
- Calibracion de la confianza declarada (desviacion media de 1,9 puntos en el conjunto multilingue).
- No genera texto: la salida es estructurada y directamente consumible por programas.
- Soporte multilingue evaluado (mejora sobre la base en idiomas distintos del ingles), aunque sin listado explicito de idiomas.
- Integracion con el servidor decisio via API HTTP (`/v1/systemone`).

## Casos de uso

- Triaje de tickets de soporte: clasificar urgencia (si/no), categoria (eleccion entre billing, access, bug, other) y severidad (escala) en una sola llamada, como muestra el ejemplo de la model card con un incidente de acceso y nomina. Adecuado porque devuelve probabilidades calibradas en lugar de texto libre.
- Enrutamiento de peticiones en produccion: decidir a que equipo o cola asignar una solicitud entre hasta 255 opciones, con la distribucion completa para aplicar umbrales o escalado a revision humana.
- Moderacion de contenido: preguntas si/no sobre si un texto o imagen cumple una politica, con probabilidad de "si" para fijar umbrales de bloqueo.
- Analisis de imagenes con preguntas cerradas: verificar si el cielo esta despejado en una foto o localizar cajas, util en inspeccion visual automatizada; la model card reporta 90,3% en 257 preguntas de imagen frente a 90,7% en bf16.
- Extraccion de decisiones en idiomas distintos del ingles: el modelo mejora a la base (71,3% frente a 63,1% en 4.848 preguntas), por lo que encaja en pipelines multilingues de clasificacion.
- Evaluacion de riesgo o scoring en escalas: asignar un nivel (none, minor, major, critical) con distribucion de probabilidad, util en scoring de riesgo operativo o priorizacion.
- Decisiones fuera de la distribucion de entrenamiento: con 88,8% en 1.178 preguntas fuera de distribucion, adecuado para entornos donde aparecen casos atipicos y se necesita robustez.

## Benchmarks y rendimiento

| Conjunto held-out | Gemma 4 31B | Decisio v3 (12B) | Este modelo |
|---|---:|---:|---:|
| Mixto, 800, as served | no medido asi | 81,5% | 84,8% |
| Otros idiomas, 4.848 | 63,1% | 66,4% | 71,3% |
| Fuera de distribucion, 1.178 | 88,5% | 83,9% | 88,8% |

Lectura directa sin calculator sobre las mismas 800: la base responde 70,0% y este modelo 83,1% (pesos bf16). En imagenes: 90,3% frente a 90,7% en bf16 sobre 257 preguntas (misma respuesta top en el 99,6%); en 358 preguntas de cajas, solapamiento medio de 0,856 en ambos y 93,3% por encima de 0,5 en ambos. Con `--images on`, las respuestas a preguntas de texto pasan a 84,0% frente a 84,8% en las 800 mixtas (misma respuesta top en 782).

Rendimiento medido en una RTX PRO 6000 de 96 GB con 500 peticiones: una peticion a la vez, mediana de 89 ms y percentil 95 de 218 ms; con 8 simultaneas, 728 ms y 1.497 ms, 10,1 peticiones por segundo. Memoria: 33,3 GB de pesos, 30,6 GiB retenidos por el servidor para el modelo (31,7 GiB con imagenes activadas). Decisio v3 (12B) responde las mismas peticiones en 67 ms y 143 ms con 22,8 GiB.

## Requisitos de hardware

- VRAM estimada: 30,6 GiB para el modelo en FP8 (31,7 GiB con imagenes activadas); pesos de 33,3 GB.
- GPU recomendada segun el autor: una NVIDIA con al menos ~32 GiB efectivos; medida sobre RTX PRO 6000 de 96 GB. Una A100 de 40 GB o H100 encajan por memoria; una RTX 4090 de 24 GB no cabe en FP8 segun los datos aportados.
- Cabe en GPU consumer: no con los datos disponibles (24 GB insuficientes); requiere GPUs profesionales o de datacenter con 32 GB o mas.
- Despliegue: vLLM a traves del servidor decisio (`pip install "decisio[serve]"`, Linux, Python 3.12, decisio 0.60.0 o superior). No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: mediana de 89 ms y p95 de 218 ms con una peticion; 10,1 peticiones por segundo con 8 concurrentes en RTX PRO 6000.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exactitud (mixto 800) | Memoria | Licencia |
|---|---|---:|---:|---:|---|
| Decisio-31b-tuned-v1-fp8-commit | 31,27B | no disponible | 84,8% | 30,6 GiB | apache-2.0 |
| Decisio v3 (12B) | 12B (aprox.) | no disponible | 81,5% | 22,8 GiB | no disponible |
| Gemma 4 31B (base) | 31B | no disponible | no medido asi (70,0% lectura directa) | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto libre ni mantiene conversaciones; solo responde preguntas cerradas tipadas.
- La exactitud en otros idiomas (71,3%) es notablemente inferior a la del conjunto mixto (84,8%); conviene validar por idioma antes de produccion.
- La calibracion reportada (1,9 puntos de desviacion) corresponde al conjunto multilingue; no se garantiza en otros dominios.
- El conjunto mixto de 800 y el de 1.178 se usaron para elegir el checkpoint, por lo que esas cifras pueden estar optimistamente sesgadas; las de otros idiomas no.
- Con imagenes activadas, la exactitud en texto baja de 84,8% a 84,0% en el conjunto mixto.
- Requiere el servidor decisio y vLLM en Linux con GPU NVIDIA; no hay soporte documentado para CPU ni para otros runtimes.
- Licencia apache-2.0 declarada, pero el modelo deriva de Gemma 4 31B; conviene verificar las condiciones de la licencia del modelo base para uso comercial.
- No se detallan sesgos conocidos, composicion del dataset ni limitaciones de contexto; no disponible.
- Riesgo de alucinacion no aplica en el sentido generativo, pero las probabilidades pueden ser erroneas en entradas fuera de distribucion.

## Enlaces

- Hugging Face: https://huggingface.co/tachara-ai/Decisio-31b-tuned-v1-fp8-commit
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Decisio v3 (12B): https://huggingface.co/tachara-ai/Decisio-12b-tuned-v3-fp8-commit
- Repositorio decisio: https://github.com/aminry/decisio
