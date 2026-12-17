# sheriarty/inkling2-mini-robot-failure-diagnosis

## Resumen

Inkling2-mini-robot-failure-diagnosis es un ajuste fino (fine-tuning) supervisado y posteriormente refinado con aprendizaje por refuerzo del modelo base `thinkingmachines/Inkling-2-Mini`, publicado por el usuario `sheriarty`. El modelo recibe fotogramas de un episodio de manipulacion robotica y devuelve un diagnostico estructurado con cuatro campos: resultado (exito o fallo), categoria de fallo, paso fallido y accion correctiva.

El ajuste se realizo en el contexto de la competicion White Circle Halo, usando la herramienta Halo, y combina SFT con cinco rondas de GRPO offline y la fusion final del adaptador. El repositorio ocupa 20,2 GB y los pesos se distribuyen en formato safetensors cuantizados a 8 bits mediante ModelOpt, bajo licencia Apache 2.0.

Su relevancia radica en que aborda una tarea muy concreta de robotica (diagnostico de fallos a partir de video) donde el modelo base obtiene un 27,60 % de acierto completo y este ajuste lo eleva al 61,73 % en el benchmark ViFailback-Bench, aunque con un descenso notable en la deteccion de episodios exitosos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la del modelo base `thinkingmachines/Inkling-2-Mini`; el tag `inkling2_loop` sugiere un bucle de razonamiento, sin mas detalle) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8 bits (ModelOpt) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | `thinkingmachines/Inkling-2-Mini` |
| Tamano del repositorio | 20,2 GB |
| Metodo de ajuste | SFT + 5 rondas de GRPO offline, adaptador fusionado |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base. Se sabe que `Inkling-2-Mini` es el modelo de partida y que el ajuste se realizo sobre el con supervisado (SFT) seguido de cinco rondas de aprendizaje por refuerzo con GRPO offline, fusionando el adaptador final en los pesos. Los pesos resultantes se cuantizaron a 8 bits con ModelOpt y se publican en safetensors.

El entrenamiento utilizo el split de entrenamiento de ViFailback junto con datos de Guardian. La evaluacion se hizo sobre 500 episodios convertidos de ViFailback-Bench (split de benchmark separado), con tres respuestas por episodio, temperatura 0,7, esfuerzo de razonamiento medio y un scorer flexible. El autor advierte que el benchmark se reutilizo para elegir entre candidatos, lo que introduce riesgo de sobreajuste a la evaluacion.

## Capacidades

- Diagnostico de fallos en episodios de manipulacion robotica a partir de fotogramas de video.
- Salida estructurada con cuatro campos: resultado, categoria de fallo, paso fallido y accion correctiva.
- Razonamiento con esfuerzo configurable (la evaluacion usa esfuerzo medio).
- Capacidad de detectar el fotograma aproximado en el que ocurre el fallo (con tolerancia de un fotograma).
- No hay informacion sobre soporte de tool calling, agentes, multilingueismo, vision general fuera de la tarea o modo de audio.

## Casos de uso

- Diagnostico automatico de fallos en lineas de manipulacion robotica: el modelo analiza los fotogramas de un episodio y devuelve categoria de fallo y paso fallido, lo que permite clasificar incidentes sin revision manual.
- Generacion de acciones correctivas para operadores: la salida incluye una accion correctiva que puede mostrarse al operador o registrarse en el sistema de mantenimiento.
- Analisis post-mortem de episodios fallidos: al identificar el paso y el fotograma del fallo, el modelo acelera la revision de grabaciones largas de robot.
- Filtrado previo en pipelines de datos de robotica: puede usarse para etiquetar episodios como exito o fallo antes de incorporarlos a un dataset de entrenamiento.
- Evaluacion de politicas de manipulacion: comparar la tasa de fallos diagnosticados por el modelo entre distintas versiones de una politica robotica.
- Asistencia en entornos de simulacion: integrar el diagnostico en bucles de evaluacion automatica para detectar regresiones en tareas de manipulacion.

## Benchmarks y rendimiento

Resultados en 500 episodios convertidos de ViFailback-Bench, tres respuestas por episodio, scorer flexible, temperatura 0,7 y esfuerzo de razonamiento medio (porcentaje):

| Metrica | Base | Este modelo |
|---|---:|---:|
| Totalmente correcto (resultado, categoria, paso fallido) | 27,60 | 61,73 |
| Paso fallido | 36,48 | 69,89 |
| Fotograma de fallo dentro de uno | 52,25 | 71,07 |
| Recall de exito | 81,82 | 71,52 |

El autor indica ademas que, en las filas de test de Guardian y en las preguntas de ViFailback-Bench con el enunciado original, ambos modelos entrenados puntuan por debajo del modelo base. No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 20,2 GB en safetensors a 8 bits; la VRAM de inferencia no esta disponible y no debe inferirse del recuento de parametros, que el propio repositorio marca como no verificado.
- No se especifican GPU recomendadas ni si cabe en GPU de consumo.
- No se indican opciones de despliegue (vLLM, llama.cpp, Ollama, TGI) ni latencia o throughput estimados.
- Al ser un modelo multimodal de diagnostico sobre fotogramas, el despliegue requiere cargar imagenes ademas del texto, lo que anade memoria de activaciones no cuantificada en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en ViFailback-Bench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sheriarty/inkling2-mini-robot-failure-diagnosis` | no disponible | no disponible | 61,73 % totalmente correcto | Apache 2.0 | Hugging Face |
| `thinkingmachines/Inkling-2-Mini` (base) | no disponible | no disponible | 27,60 % totalmente correcto | no disponible | Hugging Face |
| Otros modelos de diagnostico de fallos roboticos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El recall de exito (71,52 %) es inferior al del modelo base (81,82 %), por lo que el ajuste empeora la deteccion de episodios correctos.
- En las filas de test de Guardian y en las preguntas de ViFailback-Bench con el enunciado original, ambos modelos entrenados puntuan por debajo del base, lo que indica poca generalizacion fuera de la distribucion de entrenamiento.
- El benchmark se reutilizo para seleccionar entre candidatos, por lo que las cifras pueden estar sobreajustadas a la evaluacion.
- La calidad de la accion correctiva no forma parte de la puntuacion principal.
- Riesgo de alucinacion en la categoria de fallo y en el paso fallido no cuantificado; no hay datos de sesgos.
- El recuento de parametros no esta verificado y no debe usarse para estimar VRAM.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento (ViFailback, Guardian) pueden tener condiciones propias no detalladas.
- No hay informacion sobre idiomas soportados ni sobre el contexto maximo.

## Enlaces

- Hugging Face: https://huggingface.co/sheriarty/inkling2-mini-robot-failure-diagnosis
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
