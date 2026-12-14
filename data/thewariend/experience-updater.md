# thewariend/Experience-Updater

## Resumen

Experience Updater es un componente de aprendizaje continuo desarrollado por TheWariend que transforma experiencia acumulada (decisiones pasadas de un flujo de trabajo) en una modificacion directa de los pesos de un modelo base. No es un modelo generativo autonomo, sino una red neuronal aprendida de 7,9 millones de parametros que, dado un modelo congelado (en los experimentos, Resolve-4B, un modelo de decision de 4.000 millones de parametros) y una senal de error, calcula una actualizacion sobre una unica capa del modelo en segundos. El modelo base nunca se sobrescribe: cada cambio es privado de su flujo de trabajo y reversible.

La propuesta resuelve un problema clasico: los modelos se entrenan una vez y se congelan, perdiendo toda la informacion de las decisiones y resultados posteriores. En lugar de reentrenar con nuevos datos, el equipo entrena una segunda red mediante meta-aprendizaje sobre multiples flujos de trabajo, con el modelo real dentro de la funcion de perdida, de modo que aprende un procedimiento general de adaptacion aplicable a flujos que nunca ha visto. El resultado se aproxima a LoRA sobre la misma capa (74,9% en 53 tareas de decision) pero con 13,8 segundos de configuracion frente a 202 segundos de entrenamiento LoRA.

Es relevante ahora porque propone una via distinta al ajuste fino y al aumento de contexto: la experiencia se escribe en los pesos, no en el prompt, y el rendimiento escala con el numero de decisiones pasadas (hasta 95,1% con 1.024 decisiones en flujos nuevos). El repositorio de Hugging Face esta vacio (0,0 GB) y el acceso es bajo solicitud, por lo que la ficha se basa en la model card y en los resultados publicados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal aprendida (meta-aprendida) que predice actualizaciones de pesos; opera sobre un transformer congelado (Resolve-4B) |
| Parametros totales | 7,9 M (del updater); el modelo base Resolve-4B tiene 4.000 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repo de Hugging Face ocupa 0,0 GB) |

## Arquitectura y entrenamiento

El Experience Updater es una red de 7,9 millones de parametros meta-entrenada sobre muchos flujos de trabajo, con el modelo real incluido en la funcion de perdida. En lugar de disenar a mano la regla de actualizacion, la red lee como responden las puntuaciones de las respuestas del modelo a cada decision pasada y decide el cambio; una resolucion regularizada escribe todas las decisiones a la vez y se refina en tres pasos. Un unico mapa fijo, compartido por todos los flujos, asigna menos peso a las direcciones en las que los casos con la misma respuesta suelen diferir. La actualizacion se aplica exclusivamente a `mlp.down_proj` de la capa 20 del modelo congelado, y los pesos originales se conservan y se comparan antes y despues de cada ejecucion, de modo que borrar el cambio restaura el modelo de inmediato.

El entrenamiento no requiere reentrenar el modelo base ni anadir nada al contexto: la experiencia se convierte en un cambio de pesos calculado en segundos. El procedimiento es agnostico a la tarea y al modelo, ya que solo necesita un modelo, su senal de error y los resultados. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO; esos datos figuran como no disponibles.

## Capacidades

- Adaptacion de un modelo congelado a partir de decisiones pasadas, escribiendo el cambio directamente en los pesos en lugar del prompt.
- Meta-aprendizaje generalizable: aplica el procedimiento de actualizacion a flujos de trabajo que nunca ha visto.
- Actualizacion en segundos: 13,8 s para configurar un flujo con 32 decisiones pasadas en una NVIDIA T4.
- Reversibilidad: cada cambio es privado de su flujo y eliminarlo restaura el modelo original al instante.
- Almacenamiento constante: 94 MB por flujo de trabajo, independientemente del numero de decisiones pasadas.
- Escalado con la experiencia: la precision mejora a medida que crece el numero de decisiones pasadas (32, 128, 512, 1.024).
- Independencia de tarea y de modelo: el updater no esta atado a una tarea ni a un modelo concreto.
- No disponible: generacion de texto, codigo, matematicas, vision, tool calling, agentes, capacidades multilingues o modo de razonamiento (no se documentan en la informacion proporcionada).

## Casos de uso

- Aprendizaje continuo en produccion: un sistema de decision desplegado acumula decisiones y resultados; el updater los convierte en una actualizacion de pesos en segundos, sin reentrenar el modelo base ni reiniciar el servicio.
- Personalizacion por cliente o flujo: cada flujo de trabajo mantiene su propio cambio de pesos (94 MB), de modo que un mismo modelo base sirve a multiples clientes con adaptaciones privadas y reversibles.
- Sustitucion de LoRA en pipelines de ajuste: cuando se necesita adaptar una capa concreta con pocas decisiones y baja latencia, el updater ofrece precision comparable (74,9% frente a 74,9%) con 13,8 s de configuracion frente a 202 s de entrenamiento LoRA.
- Clasificacion con etiquetas especificas de empresa: en tareas con 27 etiquetas propias, el updater alcanza 70,8% frente a 63,3% del prompt y 44,7% del modelo sin adaptar, adecuado para triaje interno o enrutado de tickets.
- Reglas no documentadas: en flujos cuyas reglas nunca se escriben, el updater llega a 93,8% con 128 decisiones pasadas frente a 85,8% del prompt, util para entornos donde el conocimiento es tacito.
- Correccion de deriva sin reentrenamiento: ante un cambio de distribucion en las decisiones, se regenera el cambio de pesos a partir de la experiencia reciente y se revierte si empeora, comparando pesos antes y despues.
- Investigacion en edicion de pesos y meta-aprendizaje: como componente reproducible para estudiar adaptacion basada en experiencia sobre modelos congelados.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre Resolve-4B (53 tareas de decision no vistas, 32 decisiones pasadas, intervalos pareados al 95% sobre tareas):

| Tareas | Antes | En el prompt | LoRA, misma capa | En los pesos | Pesos − prompt |
|---|---|---|---|---|---|
| Tareas de decision (53) | 66,1% | 70,3% | 74,9% | 74,9% | +4,7 [+0,8, +8,7] |
| Etiquetas especificas de empresa (27) | 44,7% | 63,3% | 70,3% | 70,8% | +7,5 [+3,7, +11,5] |

Sobre 12 flujos con reglas nunca escritas (64 preguntas nuevas cada uno):

| Decisiones pasadas | En el prompt | En los pesos |
|---|---|---|
| Ninguna | 40,8% | 40,8% |
| 32 | 77,2% | 80,7% |
| 128 | 85,8% | 93,8% |

Escalado con la experiencia en 6 flujos nuevos:

| Decisiones pasadas | 32 | 128 | 512 | 1.024 |
|---|---|---|---|---|
| En los pesos | 56,0% | 78,4% | 91,4% | 95,1% |

Repetir la ultima etapa de entrenamiento desde una red entrenada por separado da la misma precision (74,5% y 71,2%). No se publican resultados de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el updater ocupa 7,9 M de parametros y se ejecuta junto al modelo base Resolve-4B, cuyo requisito de memoria no se especifica.
- GPU recomendadas: los experimentos se realizaron en una NVIDIA T4; no se documentan otras GPU.
- Cabe en GPU de consumo: no confirmado en la informacion disponible; la T4 es una GPU de clase servidor de gama baja.
- Opciones de despliegue: no disponible (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: 13,8 s para configurar un flujo con 32 decisiones pasadas en una NVIDIA T4; no se publican cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Experience Updater (TheWariend) | 7,9 M (updater) + 4.000 M (base) | no disponible | 74,9% en 53 tareas de decision | no disponible | acceso bajo solicitud |
| LoRA sobre la misma capa | no disponible | no disponible | 74,9% en las mismas tareas | no disponible | tecnica estandar |
| Prompt con decisiones pasadas | no aplica | no disponible | 70,3% en las mismas tareas | no aplica | inmediata |

No se dispone de datos para comparar con otros metodos de edicion de pesos o de aprendizaje continuo (por ejemplo, adaptadores o fine-tuning completo), por lo que la comparativa se limita a las alternativas evaluadas por el propio autor.

## Limitaciones y advertencias

- El repositorio de Hugging Face esta vacio (0,0 GB) y el acceso es bajo solicitud; no hay pesos, codigo ni licencia publicados.
- La licencia no esta especificada, por lo que no puede confirmarse el uso comercial.
- Los resultados se limitan a Resolve-4B, un modelo de decision de 4.000 M de parametros; no se demuestra su comportamiento en modelos generativos grandes.
- La actualizacion se aplica a una unica capa (`mlp.down_proj` de la capa 20); no se documenta su eficacia sobre otras capas o arquitecturas.
- La model card no detalla sesgos, riesgo de alucinacion ni limitaciones de idioma.
- Los benchmarks son internos del autor, sin replicacion independiente publicada.
- El uso de meta-aprendizaje con el modelo dentro de la perdida puede introducir dependencias no documentadas del modelo base.
- La fecha de creacion del repositorio (2026-12-14) y la ausencia de descargas sugieren un proyecto en fase temprana de investigacion.

## Enlaces

- Hugging Face: https://huggingface.co/thewariend/Experience-Updater
- Modelo base Resolve-4B: https://huggingface.co/thewariend/Resolve-4B
- Web del proyecto: https://thewariend.com/research/tinymind/experience-updater
- Paper: https://thewariend.com/research/experience-updater
- PDF (Zenodo, DOI 10.5281/zenodo.25177221): https://doi.org/10.5281/zenodo.25177221
- GitHub: https://github.com/TheWariend/tinyMind
- Web de TheWariend: https://thewariend.com
