# Superstar111/pour_videoprior_once20free_rerun_first300_meascam_h20_s6k_1cmd_zedaug_5k

## Resumen

Este repositorio contiene un checkpoint intermedio (paso 5.000 de 6.000) de un modelo de vision-lenguaje-accion (VLA) basado en π0.5, desarrollado por el usuario Superstar111 y entrenado con el framework openpi de Physical Intelligence. El modelo es una politica para un brazo robotico YAM Ultra 2 con mano Sharpa Wave de 28 articulaciones, disenada para ejecutar tres habilidades encadenadas en un solo episodio bajo una unica instruccion en lenguaje natural: coger la cuchara, recoger garbanzos y verterlos en una olla.

El modelo se ha entrenado exclusivamente en simulacion, con 300 trayectorias sinteticas generadas por un agente de codificacion autonomo a partir de una descripcion de tarea y tres clips de demostracion humana. No se ha ejecutado en un robot real. Se trata de un "rerun" de un modelo anterior publicado por el mismo autor, con la misma receta pero con trayectorias de una sesion de agente distinta.

Es relevante como ejemplo de pipeline de fine-tuning de VLA con datos sinteticos y como artefacto de investigacion reproducible, pero conviene subrayar que el checkpoint aqui publicado (paso 5.000) nunca fue evaluado: los resultados que se citan corresponden al checkpoint final (paso 5.999), que no esta incluido en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) π0.5 con entrada de estado discreta, fine-tune completo desde pi0.5 base |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la instruccion de entrenamiento esta en ingles) |
| Licencia | no disponible |
| Formato de pesos | parametros openpi en `checkpoint/params/` (formato nativo de openpi, no safetensors ni GGUF) |

Otros datos tecnicos: horizonte de accion 20 a 10 Hz, 28 articulaciones (6 del brazo como offsets respecto al comando anterior, 22 de la mano en valores absolutos), 75.615 filas de entrenamiento, imagenes de 284 x 160 en tres vistas (head, wrist y cam1).

## Arquitectura y entrenamiento

El modelo es un fine-tune completo de π0.5, la politica VLA de Physical Intelligence, adaptada mediante openpi (commit `50da1fe`, una version modificada que anade las configuraciones de vertido, no incluida en el repositorio). La configuracion es `pi05_..._2skill_hcw_openpiaug_cam1geo_h20`, con entrada de estado discreta y horizonte de accion de 20 pasos a 10 Hz. Las 28 articulaciones se modelan de forma mixta: 6 del brazo como desplazamientos respecto al comando previo y 22 de la mano en posicion absoluta.

El entrenamiento uso 300 trayectorias simuladas generadas por un agente autonomo en una sesion de 24 horas, cada una re-renderizada desde sus articulaciones y poses de objeto en tres vistas (head, wrist y cam1), con aumento de datos de openpi: jitter de color en cada vista y recorte aleatorio del 95 % con rotacion de hasta 5 grados en head y cam1. Se entrenaron 6.000 pasos con batch 64, schedule coseno (pico 5e-5 a 5e-6, warm-up 500), AdamW con clipping de gradiente 1.0, EMA 0.999 y semilla 43, en 4 NVIDIA H200. Se conservaron el paso 5.000 (este repositorio) y el paso 5.999 (evaluado pero no publicado).

## Capacidades

- Control de robot manipulador de 28 articulaciones (brazo YAM Ultra 2 + mano Sharpa Wave) a partir de observaciones visuales de tres camaras.
- Ejecucion de tres habilidades encadenadas en un episodio: coger una cuchara, recoger garbanzos de una bandeja y verterlos en una olla.
- Seguimiento de una unica instruccion en lenguaje natural para todo el episodio.
- Generacion de chunks de 20 acciones a 10 Hz (control a 10 Hz).
- Aprendizaje de habilidades a partir de demostraciones humanas en video combinadas con datos sinteticos.
- No dispone de tool calling, function calling, razonamiento multi-paso simbolico ni capacidades de audio.
- Capacidades multilingues: no disponibles; la instruccion de entrenamiento esta en ingles.

## Casos de uso

- Investigacion en VLA con datos sinteticos: sirve como referencia reproducible de como un agente autonomo puede generar un dataset de manipulacion y fine-tunear π0.5 con openpi, util para estudiar la calidad de datos sinteticos frente a teleoperacion.
- Benchmark de recetas de entrenamiento: al ser un rerun con la misma receta que un modelo anterior, permite comparar el efecto de cambiar la sesion de generacion de datos sobre el exito en simulacion (20/50 frente a 7/50 en el checkpoint final del rerun, aunque este checkpoint intermedio no se evaluo).
- Base para fine-tuning posterior: el checkpoint puede servir como inicializacion para tareas de manipulacion con el mismo robot y simulador, aprovechando que ya ha visto 75.615 filas de estados y acciones.
- Estudio de politicas con horizonte de accion: util para analizar el efecto del horizonte (20 frente a 10 filas ejecutadas por consulta) en tareas de contacto como scoop y pour.
- Docencia y divulgacion: ejemplo didactico de pipeline completo openpi, desde la generacion de trayectorias hasta el empaquetado y el entrenamiento en 4 H200.
- Reproduccion de experimentos: el repositorio incluye `norm_stats.json`, `SHA256SUMS` y `RUN_INFO.txt`, lo que facilita auditar y reproducir el entrenamiento en un cluster equivalente.
- No es adecuado para despliegue en produccion ni en robot real: el propio autor indica que no se ha probado en hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para este checkpoint (paso 5.000). Los unicos datos corresponden al checkpoint final del mismo run (paso 5.999), que no esta en el repositorio:

| Metrica (checkpoint final paso 5.999, simulacion) | 20 filas/consulta | 10 filas/consulta |
|---|---|---|
| Coger (de 50) | 42 | 45 |
| Recoger (de 50) | 43 | 47 |
| Verter (de 50) | 43 | 47 |
| Pasa todas las comprobaciones (de 50) | 7 | 5 |

Comparativa con el modelo anterior (mismo protocolo, checkpoint final):

| Metrica | Rerun (paso 5.999) 20 filas | Rerun (paso 5.999) 10 filas | Modelo anterior 20 filas | Modelo anterior 10 filas |
|---|---|---|---|---|
| Pasa todas las comprobaciones (de 50) | 7 | 5 | 20 | 11 |

Protocolo: bucle cerrado en simulacion, 25 inicios reservados x 2 muestras = 50 episodios de 900 pasos (90 s), una unica instruccion, evaluados por las comprobaciones del propio evaluador (incluida la de recuento de garbanzos).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del repositorio es de 12,4 GB, lo que da una cota inferior del peso de los parametros en el formato de openpi.
- GPU de entrenamiento: 4 NVIDIA H200 (segun la model card).
- GPU recomendadas para inferencia: no disponibles; por el tamano del repo, es probable que quepa en GPUs de 24 GB o mas, pero no hay dato confirmado.
- Cabe en GPU consumer: no confirmado.
- Opciones de despliegue: openpi (framework nativo); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de politica VLA.
- Latencia y throughput: no disponibles; el control es a 10 Hz con chunks de 20 acciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (paso 5.000) | no disponible | no disponible | no evaluado | no disponible | publico en HF |
| `Superstar111/pour_videoprior_once20free_meascam_h20_s6k_1cmd_zedaug` (modelo anterior) | no disponible | no disponible | 20/50 y 11/50 (paso 5.999) | no disponible | publico en HF |
| π0.5 base (Physical Intelligence) | no disponible | no disponible | no disponible | no disponible | referencia de openpi |
| Companion "finalset" del mismo autor | no disponible | no disponible | no disponible | no disponible | mencionado, no enlazado |

No se dispone de datos suficientes para comparar parametros, contexto ni licencia con alternativas de la misma categoria.

## Limitaciones y advertencias

- El checkpoint publicado (paso 5.000) nunca fue evaluado, ni en simulacion ni en robot; los resultados citados corresponden al paso 5.999, que no esta en el repositorio.
- Entrenado exclusivamente en simulacion y nunca ejecutado en un robot real; el gap sim-a-real no esta caracterizado.
- El rendimiento del checkpoint final del rerun (7/50 y 5/50 de exito completo) es notablemente inferior al del modelo anterior (20/50 y 11/50), lo que sugiere una regresion en la calidad de los datos de la nueva sesion.
- Depende de una version modificada de openpi (commit `50da1fe`) con configuraciones de vertido que no se incluyen en el repositorio; sin ella, la reproducibilidad es limitada.
- La licencia no esta disponible, por lo que no se puede confirmar el uso comercial.
- Idiomas no disponibles; la instruccion de entrenamiento esta en ingles y no hay evidencia de generalizacion a otras lenguas.
- Riesgo de sobreajuste a las tres camaras y al simulador concretos (284 x 160, vistas head, wrist y cam1); no hay evidencia de robustez ante cambios de iluminacion, camaras o disposicion de objetos.
- El dataset de entrenamiento son 300 trayectorias generadas por un agente autonomo, no teleoperadas; la calidad y diversidad de las demostraciones no esta auditada de forma independiente.
- `RUN_INFO.txt` contiene rutas y nombres de maquinas del cluster de entrenamiento, lo que puede exponer informacion de infraestructura.
- No apto para produccion: sin evaluacion en hardware, sin licencia clara y sin datos de latencia o throughput.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Superstar111/pour_videoprior_once20free_rerun_first300_meascam_h20_s6k_1cmd_zedaug
- Modelo anterior (misma receta, sesion de video previa): https://huggingface.co/Superstar111/pour_videoprior_once20free_meascam_h20_s6k_1cmd_zedaug
- openpi (framework de entrenamiento): https://github.com/Physical-Intelligence/openpi
