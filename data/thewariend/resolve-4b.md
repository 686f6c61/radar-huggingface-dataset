# thewariend/Resolve-4B

## Resumen

Resolve-4B es un modelo de 4.000 millones de parametros desarrollado por TheWariend (bajo el proyecto TinyMind) orientado a la toma de decisiones estructurada a partir de evidencia. Su entrada consiste en una pieza de evidencia, una pregunta y un conjunto de respuestas permitidas, y su salida es una decision acompanada de una probabilidad calibrada para cada respuesta. El modelo esta marcado en Hugging Face con el pipeline de clasificacion de texto y con las etiquetas decision-making, continual-learning, experience-updater y decision-model.

Su rasgo diferencial es el denominado Experience Updater: una red aprendida que transforma decisiones pasadas de un flujo de trabajo en un cambio de pesos aplicado sobre una capa del modelo, en segundos y sin reentrenamiento. Cada flujo de trabajo mantiene su propio conjunto de pesos modificado y es posible revertir el cambio eliminando esa modificacion. La farmacia de modelos abiertos con este enfoque es escasa, por lo que la propuesta resulta relevante para casos en los que un sistema debe adaptarse a criterios especificos de una organizacion sin reentrenar el modelo base.

El modelo no tiene pesos publicados en el repositorio (tamano de repo 0.0 GB) y su acceso se gestiona mediante solicitud de acceso anticipado. La licencia no esta declarada en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base Qwen3.5-4B; receptor de modificaciones por capa via Experience Updater) |
| Parametros totales | 4B |
| Parametros activos | No aplica (no se describe como MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible (la receta base JevK5 es Apache-2.0) |
| Formato de pesos | No disponible (no hay pesos publicados en el repositorio) |

## Arquitectura y entrenamiento

Resolve-4B es un entrenamiento propio sobre la receta publicada de JevK5 (autores allebee y alibiserikbay, licencia Apache-2.0), ejecutada sobre el modelo base Qwen3.5-4B, segun indica la model card. El autor no detalla la arquitectura interna mas alla del modelo base ni el volumen o composicion de los datos de entrenamiento.

El componente tecnico diferenciador es el Experience Updater: una red entrenada que recibe el historial de decisiones pasadas de un flujo de trabajo y produce una modificacion de pesos que se escribe en una sola capa de Resolve-4B. Segun la documentacion, esta operacion tarda segundos, no requiere reentrenamiento y preserva los pesos originales, de modo que eliminar la modificacion restaura el modelo base. En las pruebas del autor con 32 decisiones pasadas y 53 tareas no vistas, la integracion de la experiencia en los pesos alcanzo el 74,9% frente al 70,3% de incluir esas mismas decisiones en el prompt y el 66,1% sin experiencia (intervalo de confianza pareado al 95%: +4,7 puntos, [+0,8, +8,7]). Con 128 decisiones pasadas en 12 tareas de reglas implicitas, los pesos modificados alcanzaron el 93,8% frente al 85,8% del prompt. Con 1.024 decisiones pasadas en 6 tareas, la precision en pesos fue del 95,1%.

La model card tambien reporta que, sobre 2.359 decisiones retenidas, las probabilidades declaradas por el modelo coinciden con su precision observada con un error medio de 1,2 puntos porcentuales.

## Capacidades

- Toma de decisiones estructurada en tres modos: judge (si o no sobre la evidencia), choose (seleccion de una opcion de una lista suministrada, por ejemplo enrutado a un equipo) y score (puntuacion de un texto frente a una rubrica con escala definida).
- Salida con probabilidad calibrada por respuesta, lo que permite automatizar decisiones con alta confianza y derivar el resto a revision humana.
- Adaptacion continua por flujo de trabajo mediante el Experience Updater, sin reentrenamiento y con posibilidad de revertir el cambio.
- Clasificacion de texto como tarea principal del pipeline.
- Capacidades de generacion, razonamiento general, codigo o multilingue: no disponibles en la informacion proporcionada.

## Casos de uso

- Enrutado de solicitudes a equipos: en el modo choose, el modelo recibe la incidencia o correo y una lista de equipos, y devuelve el destino con probabilidad; las solicitudes con baja confianza se escalan a un agente humano.
- Revision de cumplimiento documental: en modo judge, el modelo evalua si una evidencia (un contrato, una factura, un registro) cumple un criterio concreto y devuelve una probabilidad, lo que permite automatizar preaprobaciones.
- Evaluacion frente a rubricas en atencion al cliente: en modo score, puntua respuestas de agentes o de un chatbot segun una rubrica interna, adaptando los criterios al historial de puntuaciones previas mediante el Experience Updater.
- Clasificacion de riesgo en triaje de soporte: cada organizacion puede entrenar su modificacion de pesos con sus decisiones pasadas para ajustar el criterio de escalado, sin reentrenar el modelo base.
- Enriquecimiento de colas de decisiones sobre datos propios: en tareas con reglas implicitas (la model card mide 12 flujos con reglas no documentadas), el Experience Updater mejora la precision a medida que acumula decisiones; util para operar criterios heredados sin documentar.
- Sistemas de revision humana asistida: la calibracion de probabilidades permite fijar un umbral y solo escalar los casos de baja confianza, reduciendo la carga de revision manual conforme el historial crece (hasta el 95,1% con 1.024 decisiones en las pruebas del autor).

## Benchmarks y rendimiento

Resultados publicados por el autor en JevBench (231 tareas publicas de los niveles easy, original y hard):

| Sistema | Aciertos | Precision |
|---|---:|---:|
| Resolve-4B | 202 / 231 | 87,45% |
| Jev 1.13.0 | 200 / 231 | 86,58% |
| Qwen3.5-4B (mismo setup de decision) | 185 / 231 | 80,09% |

Resultados de adaptacion con el Experience Updater (53 tareas de decision no vistas, 32 decisiones pasadas, intervalos pareados al 95%):

| Tareas | Antes | En el prompt | En los pesos | Pesos - prompt |
|---|---:|---:|---:|---:|
| Tareas de decision (53) | 66,1% | 70,3% | 74,9% | +4,7 [+0,8, +8,7] |
| Etiquetas especificas de empresa (27) | 44,7% | 63,3% | 70,8% | +7,5 [+3,7, +11,5] |

Resultados en 12 flujos con reglas no documentadas (64 preguntas nuevas cada uno):

| Decisiones pasadas | En el prompt | En los pesos |
|---|---:|---:|
| Ninguna | 40,8% | 40,8% |
| 32 | 77,2% | 80,7% |
| 128 | 85,8% | 93,8% |

Resultados en 6 flujos nuevos con distinto volumen de decisiones pasadas:

| Decisiones pasadas | 32 | 128 | 512 | 1.024 |
|---|---:|---:|---:|---:|
| En los pesos | 56,0% | 78,4% | 91,4% | 95,1% |

Calibracion: sobre 2.359 decisiones retenidas, las probabilidades declaradas coinciden con la precision observada con un error medio de 1,2 puntos porcentuales.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada. Con 4.000 millones de parametros, la inferencia requeriria tipicamente entre 8 y 10 GB en FP16/BF16 y menos en cuantizacion, pero el autor no publica cifras ni cuantizaciones soportadas.
- GPU recomendadas: no disponibles.
- Cabe en GPU de consumo: la model card indica que "runs on a MacBook Air", lo que sugiere ejecucion en hardware ligero, pero no especifica requisitos formales.
- Opciones de despliegue: no disponibles (no hay pesos publicados en el repositorio ni se mencionan vLLM, llama.cpp, Ollama o TGI).
- Latencia y throughput: no disponibles, salvo la afirmacion de que el Experience Updater aplica el cambio de pesos "en segundos" sin reentrenamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en JevBench | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Resolve-4B | 4B | No disponible | 87,45% (202/231) | No disponible | Acceso anticipado bajo solicitud |
| Qwen3.5-4B | 4B | No disponible | 80,09% (185/231) | No disponible en la informacion | Publicado en Hugging Face |
| Jev 1.13.0 | No disponible | No disponible | 86,58% (200/231) | No disponible | Resultados publicos del benchmark |

Otras referencias en la informacion: JevK5 (receta base, Apache-2.0) de allebee y alibiserikbay, sin datos de rendimiento comparables disponibles.

## Limitaciones y advertencias

- Los pesos no estan publicados en el repositorio de Hugging Face: el acceso se gestiona mediante solicitud de acceso anticipado, lo que impide su despliegue autonomo.
- La licencia no esta declarada en la informacion disponible; antes de cualquier uso comercial debe confirmarse la licencia del propio Resolve-4B (la receta JevK5 es Apache-2.0, pero eso solo cubre la base).
- No se publican datos sobre sesgos, riesgo de alucinacion, idiomas soportados, longitud de contexto ni tipos de cuantizacion.
- Los benchmarks se limitan a JevBench (231 tareas publicas) y a las pruebas internas del autor, no a evaluaciones independientes.
- Las ganancias del Experience Updater se miden en regimenes de 32 a 1.024 decisiones pasadas; con pocas decisiones (por debajo de 32) la ventaja frente a incluir el historial en el prompt decrece o desaparece.
- La modificacion de pesos se aplica a una sola capa del modelo; el efecto de cambios de dominio muy amplios o de tareas fuera del ambito de decision no esta documentado.
- El Experience Updater requiere un flujo de trabajo previo con decisiones etiquetadas: no existe aprendizaje a partir de datos sin anotar segun la informacion disponible.
- La model card no detalla el modelo base con la version concreta en todos los casos ni el detalle de la receta de entrenamiento aplicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thewariend/Resolve-4B
- Pagina del proyecto: https://thewariend.com/research/tinymind/resolve-4b
- Solicitud de acceso anticipado: https://thewariend.com/research/tinymind/resolve-4b/early-access
- Paper (Experiencia Updater): https://thewariend.com/research/experience-updater
- Paper en arXiv: https://arxiv.org/abs/2612.23287
- PDF en Zenodo (DOI 10.5281/zenodo.25177221): https://doi.org/10.5281/zenodo.25177221
- Repositorio GitHub de TinyMind: https://github.com/TheWariend/tinyMind
- Sitio del autor: https://thewariend.com
- JevBench (benchmark y tareas publicas): https://github.com/fstandhartinger/jevbench
- Receta base JevK5: https://github.com/allebee/jevk5
- JevK5 en Hugging Face: https://huggingface.co/alibiserikbay/JevK5
- Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
