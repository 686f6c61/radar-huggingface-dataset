# PrevonFounder/prevon-pulse-mk5

## Resumen

Prevon Pulse MK5 es un ajuste fino (fine-tune) completo de 268 millones de parametros sobre el modelo base google/functiongemma-270m-it, desarrollado por el usuario PrevonFounder. Su proposito es muy concreto: seleccionar una accion de aplicacion y rellenar sus argumentos para la aplicacion de notas Prevon, ejecutandose integramente en el dispositivo (on-device). No es un modelo de proposito general, sino un especialista en function calling acotado a un conjunto de 79 herramientas.

El modelo esta disenado para leer un menu de herramientas que se le entrega en tiempo de inferencia, incluso si estas vienen renombradas, enmascaradas o desordenadas, y para responder con una senal de rechazo (NoMatchingAction) cuando ninguna herramienta encaja con la peticion del usuario. Ademas, esta entrenado para detenerse por si mismo tras emitir una unica llamada, lo que simplifica su integracion en pipelines de agentes ligeros.

Su relevancia actual radica en el despliegue local: se distribuye en formato LiteRT-LM (Android, iOS, Apple Silicon Mac y Windows) y en GGUF Q8_0 para llama.cpp en Intel Mac, con pesos fuente en bf16 safetensors. Con 268 millones de parametros y un repositorio de 1,3 GB, es un candidato realista para asistentes embebidos en movil sin conexion a la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de google/functiongemma-270m-it); detalles internos no disponibles |
| Parametros totales | 268.098.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (GGUF); bf16 en safetensors; formato LiteRT-LM |
| Idiomas soportados | no disponibles (la model card no los declara) |
| Licencia | gemma-prevon-model-terms (license: other; sujeta a los Gemma Terms of Use) |
| Formato de pesos | safetensors (bf16), GGUF (Q8_0), .litertlm |

## Arquitectura y entrenamiento

El modelo parte de FunctionGemma 270M, un transformer de 268 millones de parametros orientado a function calling. Prevon Pulse MK5 es un ajuste fino completo (full fine-tune) sobre ese modelo base, no una adaptacion con LoRA ni un modelo nuevo desde cero. El entrenamiento se realizo sobre 183.302 filas que cubren 79 herramientas, durante 2 epocas, con una tasa de aprendizaje de 3e-5 y 32 filas por paso, calculando la perdida unicamente sobre los tokens de respuesta. El entrenamiento se ejecuto en chips Tenstorrent Blackhole.

Un detalle tecnico relevante es que los pesos publicados son la media de tres ejecuciones independientes (semillas 1, 2 y 3) de una misma receta de entrenamiento que comparten modelo de partida; se trata de un promedio de pesos, sin entrenamiento adicional. El repositorio incluye la carpeta training/ con la configuracion, el hash de los datos y las curvas de perdida. La model card no detalla la composicion del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Seleccion de herramientas (tool selection): elige la accion correcta entre un menu de 79 herramientas, incluyendo casos en que las herramientas aparecen renombradas, enmascaradas o desordenadas.
- Relleno de argumentos: genera los valores de los parametros de la herramienta elegida (por ejemplo, identificadores, fechas, nombres de icono o colores).
- Rechazo explicito: emite NoMatchingAction cuando ninguna herramienta disponible encaja con la peticion.
- Parada autonoma: se detiene tras una unica llamada, sin generar llamadas adicionales.
- Function calling: capacidad central del modelo, heredada y reforzada respecto a FunctionGemma.
- Ejecucion on-device: pensado para inferencia local en movil y escritorio mediante LiteRT-LM y llama.cpp.
- Capacidades multilingues: no disponibles segun la informacion proporcionada.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Asistente de notas en movil sin conexion: el modelo recibe el menu de herramientas de la app Prevon y traduce la peticion del usuario en una llamada concreta, ejecutandose en el propio dispositivo mediante LiteRT-LM en Android o iOS.
- Creacion de recordatorios y alarmas: a partir de frases como "recuerdame llamar al medico manana", el modelo selecciona la herramienta de recordatorio y rellena los argumentos de tiempo y contenido; los tests real4 muestran un 91,4% de acierto end-to-end en este tipo de menus.
- Gestion de eventos de calendario: selecciona AddEvent y extrae los campos de que, cuando y donde; en real7 obtuvo un 66,7% de argumentos exactos y un 90,0% cercanos en esta herramienta.
- Consultas de estadisticas de escritura y notas: responde a peticiones de recuento o resumen invocando GetNoteStats o GetWritingStats, con un 96,6% y un 75,0% de argumentos exactos respectivamente en real7.
- Organizacion de archivos y carpetas: usa FileNotesToFolder, SetFolderColor o SetFolderIcon para mover notas, cambiar colores o asignar iconos, con un 100% de exactitud en los argumentos de color en real8.
- Busqueda dentro de archivos: invoca FindInFiles con el termino de busqueda, con un 94,4% de argumentos exactos en real8.
- Integracion en pipelines de agentes ligeros: al detenerse tras una unica llamada y responder con un rechazo explicito, encaja en flujos de orquestacion que necesitan una decision de herramienta fiable y acotada antes de ejecutar la accion.

## Benchmarks y rendimiento

Los resultados publicados en la model card se obtuvieron sobre el archivo .litertlm exportado con el motor real LiteRT-LM en CPU. Los conjuntos de prueba fueron generados por el propio modelo y nunca se usaron en entrenamiento.

| Test | End to end | Herramienta correcta | Rechazos erroneos | Rechazo correcto | Declives perdidos | Sin respuesta |
|---|---|---|---|---|---|---|
| real3 (una herramienta, prompt nativo) | 95,1% | 99,5% | 0,5% | 93,0% | 68,2% | 2 |
| real4 (recordatorios, alarmas, ajustes, sugerencias, checklists) | 91,4% | 94,4% | 3,0% | 66,7% | 0,0% | 1 |
| real7 (seis herramientas nuevas y preguntas de calendario) | 89,3% | 98,9% | 0,0% | 36,4% | 0,0% | 0 |
| real8 (nueve herramientas nuevas y peticiones casi coincidentes) | 90,2% | 95,3% | 2,4% | 54,2% | 0,0% | 0 |
| real8 evaluado sobre MK4 (comparacion) | 46,9% | 43,5% | 19,4% | 70,8% | 0,0% | 0 |
| real8b (herramientas ya conocidas por MK4, regresion) | 96,3% | 96,3% | 1,9% | 0,0% | 0,0% | 0 |

Calidad de argumentos en real7 (porcentaje sobre filas con herramienta correcta): exactos 87,2%, cercanos 91,6%, argumentos extra 0,6%. En real8: exactos 84,0%, cercanos 91,4%, extra 0,0%. Por herramienta destacan SetFolderColor (100% exacto en color e id), FindInFiles (94,4% exacto en query) y GetNoteStats (96,6% exacto en id).

## Requisitos de hardware

- VRAM estimada: con 268 millones de parametros, en bf16 ocupa aproximadamente 0,54 GB; en Q8_0, alrededor de 0,27 GB, mas el overhead del runtime.
- GPU recomendadas: al ser un modelo on-device, no requiere GPU de datacenter; el objetivo son SoCs moviles (Android, iOS), Apple Silicon Mac y CPU de escritorio.
- Cabe en GPU de consumo: si, en cualquier GPU consumer con al menos 1-2 GB de memoria libre; tambien cabe holgadamente en CPU.
- Opciones de despliegue: LiteRT-LM (Android, iOS, Apple Silicon Mac, Windows) y llama.cpp con el GGUF Q8_0 (Intel Mac). Los pesos safetensors permiten cargarlo con transformers.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Prevon Pulse MK5 | 268 M | no disponible | Function calling especializado en app de notas | gemma-prevon-model-terms | Hugging Face (safetensors, GGUF, litertlm) |
| google/functiongemma-270m-it (base) | 270 M | no disponible | Function calling general | Gemma Terms of Use | Hugging Face |
| Prevon Pulse MK4 | no disponible | no disponible | Version anterior del mismo fine-tune | no disponible | no disponible |

No se dispone de datos de benchmarks de FunctionGemma base ni de MK4 en la informacion proporcionada, salvo la comparacion parcial de real8 (MK5 90,2% frente a MK4 46,9%), que sugiere una mejora sustancial en herramientas no vistas.

## Limitaciones y advertencias

- El declive de peticiones casi coincidentes es el punto debil del modelo: en real8 acierta el rechazo solo el 54,2% de las veces (13 de 24), frente al 70,8% de MK4; en real7 baja al 36,4% y en real4 al 66,7%.
- El modelo esta especializado en las 79 herramientas de la app Prevon; fuera de ese dominio su utilidad es limitada.
- Riesgo de alucinacion de argumentos: aunque la herramienta sea correcta, la exactitud de argumentos ronda el 84-87%, con casos como AddEvent donde la extraccion de fecha y duracion falla con frecuencia.
- La licencia gemma-prevon-model-terms es de tipo "other" y esta sujeta a los Gemma Terms of Use; es necesario revisar las condiciones antes de un uso comercial.
- No se declaran los idiomas soportados, por lo que no hay garantia de rendimiento fuera del idioma de entrenamiento.
- La longitud de contexto no esta documentada, lo que dificulta planificar conversaciones multi-turno largas.
- Los conjuntos de evaluacion fueron generados por el propio modelo, lo que puede introducir sesgo en las metricas.
- El modelo tiene un numero de descargas muy bajo (86) y ningun "like", lo que indica escasa validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/PrevonFounder/prevon-pulse-mk5
- Terminos de licencia: https://huggingface.co/PrevonFounder/prevon-pulse-mk5/blob/main/PREVON_MODEL_TERMS.md
- Modelo base: https://huggingface.co/google/functiongemma-270m-it
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
