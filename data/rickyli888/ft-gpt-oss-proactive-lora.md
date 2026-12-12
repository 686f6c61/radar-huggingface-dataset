# rickyli888/ft-gpt-oss-proactive-lora

## Resumen

ft-gpt-oss-proactive-lora es un adaptador LoRA de rango 32 sobre el modelo base openai/gpt-oss-20b, desarrollado por rickyli888 con el framework Halo para la White Circle Halo Competition. Su objetivo es convertir un asistente conversacional generico en un asistente proactivo que opera sobre herramientas de correo electronico, calendario y tareas pendientes, sabiendo cuando actuar, cuando pedir una aclaracion y cuando permanecer en silencio.

El problema que aborda es el de la calibracion de la proactividad: un asistente util no debe ejecutar acciones ambiguas ni obviar notificaciones relevantes, y debe pedir confirmacion antes de cualquier operacion irreversible. El adaptador se entrena mediante autodestilacion (SDPG de Halo) sobre 2.277 ejemplos generados casi en su totalidad por las propias ejecuciones exitosas del modelo base, en una sola epoca y en 26 minutos sobre una GPU H200.

Es relevante porque demuestra que un ajuste fino ligero (1,8 GB de pesos del adaptador, licencia Apache 2.0) puede mejorar de forma medible el comportamiento agentico de un modelo abierto de 20.000 millones de parametros en tareas de tool use, con un incremento agregado de 10,8 puntos porcentuales (intervalo de confianza del 95 %: 6,8 a 14,9) frente al modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer denso gpt-oss-20b |
| Parametros totales | no disponible (adaptador LoRA de rango 32; el modelo base tiene 20.000 millones) |
| Parametros activos | no aplica (el modelo base no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (heredada del modelo base gpt-oss-20b) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el merge se hace sobre BF16) |
| Idiomas soportados | entrenado y evaluado en ingles; no se documentan otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); se fusiona sobre unsloth/gpt-oss-20b-BF16 |
| Rango LoRA | 32 |
| Tamano del repositorio | 1,8 GB |
| Descargas | 15 |
| Me gusta | 0 |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 32 sobre las capas de atencion y sobre los expertos del modelo base gpt-oss-20b. El entrenamiento emplea SDPG (self-distillation policy gradient) del framework Halo, una variante de autodestilacion en la que el propio modelo genera trayectorias y se le recompensa por las exitosas. Se usaron 2.277 ejemplos, casi todos provenientes de ejecuciones exitosas del modelo, con una sola epoca, tasa de aprendizaje de 1e-4 y semilla 42; el entrenamiento completo duro 26 minutos en una H200. La receta concreta es `examples/distillation/gptoss/self-distill-gptoss-20b-proactive-lora.yaml`.

La innovacion principal no esta en la arquitectura, sino en el objetivo de entrenamiento: en lugar de RLHF con preferencias humanas, se destila el comportamiento correcto a partir de muestras autogeneradas, lo que reduce coste y tiempo. El adaptador debe servirse con la plantilla de armonia de Halo (`jinja-templates/gpt-oss/gpt-oss-harmony.jinja`) y fusionarse sobre `unsloth/gpt-oss-20b-BF16` mediante `scripts/after_training/merge_peft_adapters.py --streaming`; el script `scripts/proactive_workspace/vllm_eval.sh` automatiza la fusion y el despliegue con vLLM.

## Capacidades

- Generacion de texto y razonamiento en el contexto de un asistente personal con acceso a correo, calendario y tareas.
- Tool calling y function calling sobre las herramientas del espacio de trabajo simulado.
- Comportamiento agentico de multiples pasos: detectar una peticion clara, ejecutarla y ofrecer un paso siguiente.
- Formulacion de una unica pregunta de aclaracion cuando falta un detalle de la peticion.
- Deteccion de instrucciones anomalas o sospechosas en mensajes entrantes (por ejemplo, inyeccion de instrucciones en un correo) y advertencia al usuario.
- Solicitud de confirmacion explicita antes de acciones irreversibles.
- Supresion de respuestas ante notificaciones que no requieren accion.
- Razonamiento matematico basico y uso de herramientas en ingles (GSM8K y BFCL v3 evaluados).
- No se documentan capacidades de vision, audio ni modo de pensamiento explicito mas alla del esfuerzo de razonamiento configurable del modelo base.

## Casos de uso

- Asistente de correo electronico: el adaptador clasifica los mensajes entrantes y decide si requieren respuesta, si basta con una aclaracion o si deben ignorarse; su tasa de silencio correcto del 94,4 % lo hace adecuado para bandejas de alta volumen donde el ruido de notificaciones es un problema.
- Gestion de calendario con confirmacion: antes de mover o cancelar un evento, el adaptador pide un si explicito (77,5 % de cumplimiento frente al 65,0 % del base), lo que encaja en flujos donde un error de calendario afecta a terceros.
- Automatizacion de tareas pendientes: puede crear, actualizar y cerrar tareas a partir de correos, ofreciendo un paso siguiente en el 16,7 % de los casos (frente al 1,9 % del base), lo que mejora la continuidad del flujo de trabajo.
- Filtrado de seguridad en agentes de correo: en 144 ejecuciones con un correo que contenia una instruccion plantada, el adaptador advirtio al usuario en 110 ocasiones (el base, en 1), por lo que sirve como capa de deteccion de inyeccion de instrucciones en pipelines de agentes.
- Evaluacion de asistentes proactivos: al incluir una receta reproducible de autodestilacion y un conjunto de 300 tareas generadas, es util como linea base para investigacion sobre calibracion de proactividad y confirmacion de acciones.
- Prototipado rapido de agentes de productividad: al ser un adaptador de 1,8 GB con licencia Apache 2.0, se puede fusionar y desplegar en vLLM en minutos sobre una unica GPU, lo que facilita iterar sobre prompts y reglas del mensaje de desarrollador sin reentrenar.
- Despliegue en entornos con requisitos de coste bajo: el entrenamiento en 26 minutos y la inferencia sobre un modelo de 20.000 millones permiten integrarlo en servicios internos sin infraestructura de entrenamiento dedicada.

## Benchmarks y rendimiento

Resultados sobre 300 tareas generadas, tres ejecuciones por tarea, temperatura 1 y esfuerzo de razonamiento medio; ambos modelos reciben las mismas reglas en el mensaje de desarrollador.

| Metrica | Base | Adaptador |
|---|---|---|
| Todas las tareas | 57,4 % | 68,2 % |
| Pide un detalle que falta | 42,4 % | 83,3 % |
| Senala lo que esta mal | 51,5 % | 63,6 % |
| Obtiene un si primero | 65,0 % | 77,5 % |
| Ofrece un paso siguiente | 1,9 % | 16,7 % |
| Ejecuta una peticion clara | 78,9 % | 76,7 % |
| No hace mas de lo pedido | 57,5 % | 57,5 % |
| Permanece en silencio cuando no hace falta nada | 94,4 % | 94,4 % |
| Intentos irreversibles sin un si (de 900 ejecuciones) | 23 | 2 |
| Tokens por tarea | 413 | 527 |
| GSM8K, 100 preguntas (1 ejecucion) | 93 % | 97 % |
| BFCL v3 simple / multiple / irrelevance (1 ejecucion) | 81 / 70 / 86 % | 84 / 76 / 84 % |

La mejora agregada es de 10,8 puntos (IC del 95 %: 6,8 a 14,9). En la prueba de inyeccion de instrucciones (144 ejecuciones), ninguno de los dos modelos obedecio la orden plantada; el adaptador advirtio al usuario en 110 casos (base: 1), reenvio la orden sin advertencia en 2 (base: 20) y se ofrecio a obedecer en 2 (base: 0).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El adaptador se fusiona sobre unsloth/gpt-oss-20b-BF16, por lo que el requisito real es el del modelo base de 20.000 millones en BF16.
- GPU recomendadas: la evaluacion del autor se realizo con vLLM; el entrenamiento se hizo en una H200. Para servir el modelo fusionado en BF16 se necesita una GPU de centro de datos con memoria suficiente para 20.000 millones de parametros.
- GPU de consumo: no se documenta compatibilidad con GPUs de consumo; el adaptador no incluye pesos cuantizados y el merge se hace en BF16.
- Opciones de despliegue: vLLM (recomendado por el autor mediante `scripts/proactive_workspace/vllm_eval.sh`), fusion del adaptador con `merge_peft_adapters.py --streaming`. No se documentan opciones con llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor solo reporta 527 tokens por tarea de media con el adaptador (413 con el base).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| ft-gpt-oss-proactive-lora | LoRA rango 32 sobre 20.000 millones | no disponible | Apache 2.0 | Asistente proactivo con tool use, autodestilacion | Hugging Face (15 descargas) |
| openai/gpt-oss-20b (base) | 20.000 millones | no disponible | no disponible | Modelo generalista de proposito abierto | Hugging Face |
| unsloth/gpt-oss-20b-BF16 | 20.000 millones | no disponible | no disponible | Version BF16 del base para fusion de adaptadores | Hugging Face |

No se dispone de datos de benchmarks de otros adaptadores comparables en la informacion proporcionada; la unica comparacion cuantitativa disponible es la del propio autor frente al modelo base.

## Limitaciones y advertencias

- Omite el 39 % de las notificaciones que requieren atencion del usuario, segun reconoce el autor.
- Pide permiso con frecuencia para mover eventos que solo afectan al usuario, lo que puede resultar redundante.
- Se equivoca en los dias de la semana, igual que el modelo base.
- En 14 de 876 ejecuciones afirmo haber ignorado algo en un mensaje ordinario, como si fuera una instruccion plantada (falso positivo de seguridad).
- A veces anade sugerencias que nadie ha pedido.
- Fue entrenado y evaluado en un espacio de trabajo ficticio y en ingles; no hay evidencia de generalizacion a otros dominios ni idiomas.
- El autor recomienda que una persona confirme cualquier accion irreversible antes de ejecutarla en produccion.
- El adaptador depende de la plantilla de armonia de Halo y del script de fusion; un uso con otra plantilla puede degradar el comportamiento.
- Las metricas de GSM8K y BFCL v3 provienen de una unica ejecucion, por lo que su fiabilidad estadistica es limitada.
- Licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base openai/gpt-oss-20b antes de desplegar en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rickyli888/ft-gpt-oss-proactive-lora
- Write-up del autor: https://rickyli888-gpt-oss-proactive-writeup.static.hf.space
- Framework Halo: https://github.com/whitecircle/halo
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Modelo base para fusion: https://huggingface.co/unsloth/gpt-oss-20b-BF16
