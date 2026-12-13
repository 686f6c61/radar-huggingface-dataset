# Superstar111/pour_clean_1cmd_b64_restart_7k

## Resumen

π0.5 es un modelo vision-language-action (VLA) desarrollado originalmente por Physical Intelligence y distribuido a traves del repositorio open source openpi. Este checkpoint concreto, `Superstar111/pour_clean_1cmd_b64_restart_7k`, es un fine-tune de investigacion creado por el usuario Superstar111 para controlar un brazo robotico YAM con una mano Sharpa Wave de 28 articulaciones (6 de brazo y 22 de mano) en una tarea simulada de manipulacion con cuchara y garbanzos.

El modelo resuelve una tarea de tres habilidades encadenadas en un solo episodio a partir de un unico comando en lenguaje natural: "pick up the spoon, scoop the beans and pour them into the pot". Se entreno exclusivamente en simulacion (300 trayectorias generadas por un agente de codificacion autonomo) y, segun la model card, nunca se ha ejecutado sobre un robot fisico. Es un checkpoint intermedio y obsoleto (superseded) dentro de un experimento de tamano de batch realizado el 27 de noviembre de 2026.

Su relevancia es limitada y acotada a la investigacion: se trata de un guardado intermedio de un run de 6.800 pasos (paso 3.800, equivalente a 7.000 pasos acumulados), con 0 descargas y 0 likes en el momento de la consulta, y con un rendimiento declarado muy bajo (2 de 50 episodios con exito en las tres habilidades). El repositorio ocupa 12,4 GB y contiene pesos en formato openpi (params) junto con las estadisticas de normalizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) π0.5, transformer con entrada de estado discreto y horizonte de accion 10 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (comandos en ingles en los ejemplos de la model card) |
| Licencia | no disponible (sujeto a los terminos de openpi y del modelo base `pi05_base`) |
| Formato de pesos | parametros openpi (directorio `checkpoint/params/`), con `norm_stats.json` y `SHA256SUMS` |

## Arquitectura y entrenamiento

El modelo es un fine-tune completo (full fine-tune) de π0.5, el VLA de Physical Intelligence, sobre el commit `eca022d` de openpi (una version modificada que anade las configuraciones del autor, no incluida en el repositorio). La configuracion es `pi05_..._2skill_hcw_nojit`: π0.5 con entrada de estado discreto, horizonte de accion de 10 pasos a 10 Hz y 28 articulaciones (6 del brazo como offsets respecto al comando anterior, 22 de la mano en valores absolutos). La entrada combina `observation/state` (28 angulos medidos seguidos de los 28 objetivos enviados previamente, en radianes), tres imagenes RGB de 284 x 160 (camaras head, wrist y cam1) y el prompt; la salida son `actions` de forma (10, 28) a 10 Hz.

El entrenamiento uso 300 trayectorias simuladas entregadas el 25 de noviembre de 2026 por una sesion de agente de codificacion autonomo a la que se dio unicamente la tarea, sus criterios de exito, el simulador y sus assets (sin videos humanos), cada una cortada al final del vertido. Esas 300 trayectorias generan 99.623 filas de entrenamiento (una por tiempo de consulta tras el filtro de inactividad del packer), cada una con un chunk de 10 filas de objetivos articulares. El run es un warm restart: parte de los pesos finales de un run previo de 3.200 pasos con el mismo batch y datos, y entrena 6.800 pasos adicionales con warm-up y schedule coseno nuevos (sin conservar el estado del optimizador), totalizando 10.000 pasos. Se uso batch 64, semilla 43, estadisticas de normalizacion del propio dataset y 2 NVIDIA H200. Este checkpoint corresponde al paso 3.800 de ese run (7.000 acumulados).

## Capacidades

- Generacion de acciones motoras de 28 articulaciones a 10 Hz a partir de imagenes y estado articular (politica VLA cerrada en bucle).
- Ejecucion de comandos en lenguaje natural que encadenan multiples habilidades en un solo episodio (coger, servir con cuchara y verter).
- Percepcion visual multi-camara (tres vistas: head, wrist y cam1) a resolucion 284 x 160.
- Manejo de estado discreto y de objetivos articulares previos como contexto de control.
- Tarea especializada en un unico escenario simulado (cuchara y garbanzos); no se documentan capacidades generales de texto, codigo, matematicas, tool calling, agentes ni multilingues.
- No se documenta modo de razonamiento explicito ni etiquetas think en la informacion disponible.

## Casos de uso

- Investigacion en aprendizaje por imitacion con VLA: servir como punto de partida o referencia para reproducir experimentos de fine-tune de π0.5 sobre tareas de manipulacion encadenadas en simulacion.
- Estudio de estrategias de warm restart: comparar este checkpoint (paso 3.800 de un run reiniciado) con el run base de 3.200 pasos y con el checkpoint final para analizar el efecto del reinicio sobre el exito de la politica.
- Experimentos de tamano de batch: forma parte de un lote de pruebas con batch 64 frente a batch 32; util para analizar como afecta el batch a la convergencia en tareas de tres habilidades.
- Generacion de datos sinteticos de manipulacion: las 300 trayectorias y las 99.623 filas asociadas pueden reutilizarse para entrenar o evaluar otras politicas en el mismo simulador.
- Benchmark interno de evaluacion cerrada en bucle: el protocolo descrito (25 inicios reservados x 2 muestras, 50 episodios de 900 pasos a 10 Hz, ejecutando 7 de las 10 filas predichas por consulta) sirve como base reproducible para medir politicas comparables.
- Docencia y divulgacion sobre VLA: ilustra el flujo completo de openpi (descarga con `hf download`, verificacion con `sha256sum -c SHA256SUMS`, peticion con estado, imagenes y prompt) sin necesidad de hardware robotico.

## Benchmarks y rendimiento

Resultados declarados por el autor en evaluacion cerrada en simulacion (25 inicios reservados x 2 muestras = 50 episodios de 900 pasos a 10 Hz, ejecutando 7 de las 10 filas predichas por consulta, un unico comando):

| Metrica | Resultado |
|---|---|
| Episodios con "picked up" | 44 de 50 |
| Episodios con "scooped" | 8 de 50 |
| Episodios con "poured" | 6 de 50 |
| Exito en las 3 habilidades | 2 de 50 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones numericas con otros checkpoints.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 12,4 GB, lo que da una cota inferior orientativa del espacio en disco necesario para los pesos.
- GPU recomendadas: el entrenamiento se realizo en 2 NVIDIA H200; no se documentan requisitos de inferencia.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: openpi (commit `eca022d` o compatible) para cargar `checkpoint/params/` y `norm_stats.json`; no se documentan soportes de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de politica VLA.
- Latencia y throughput: no disponibles; la politica opera a 10 Hz con horizonte de accion de 10 pasos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `pour_clean_1cmd_b64_restart_7k` (este) | no disponible | no disponible | 2/50 exito en 3 habilidades | no disponible | publico en HF, 0 descargas |
| `Superstar111/pour_clean_1cmd_b64` (run base de 3.200 pasos) | no disponible | no disponible | no disponible en la informacion | no disponible | publico en HF |
| `Superstar111/stir_clean_1cmd` (mismos 300 datos, tarea de remover) | no disponible | no disponible | no disponible en la informacion | no disponible | publico en HF |
| `pi05_base` (Physical Intelligence, via openpi) | no disponible | no disponible | no disponible en la informacion | terminos de openpi | publico via openpi |

No se dispone de datos numericos comparables de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio y obsoleto (superseded) dentro de un experimento; no es un artefacto final ni recomendado para uso productivo.
- Entrenado exclusivamente en simulacion y nunca ejecutado sobre un robot fisico; el transfer a hardware real no esta validado.
- Rendimiento muy bajo en la tarea objetivo: 2 de 50 episodios con exito en las tres habilidades, con caida marcada entre habilidades (44 recogidas, 8 servidas, 6 vertidas).
- Especializado en un unico escenario (brazo YAM con mano Sharpa Wave, cuchara y garbanzos) y en un unico comando; no generaliza a otras tareas ni morfologias.
- Depende de una version modificada de openpi (commit `eca022d`) cuyas configuraciones no se incluyen en el repositorio, lo que complica la reproducibilidad.
- El registro del job de entrenamiento no se incluye (nombra maquinas del cluster), lo que limita la trazabilidad completa.
- Licencia no disponible: el uso comercial queda sujeto a los terminos de openpi y del modelo base `pi05_base`, que deben verificarse antes de cualquier despliegue.
- Riesgo de alucinacion y sesgos: no documentados; al ser una politica motora, el riesgo relevante es la ejecucion de acciones incorrectas o inseguras en entornos reales.
- Idiomas: no se documenta soporte multilingue; los prompts de entrenamiento estan en ingles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Superstar111/pour_clean_1cmd_b64_restart_7k
- Checkpoint base del warm restart: https://huggingface.co/Superstar111/pour_clean_1cmd_b64
- Modelo con los mismos datos (tarea de remover): https://huggingface.co/Superstar111/stir_clean_1cmd
- Repositorio openpi: https://github.com/Physical-Intelligence/openpi
