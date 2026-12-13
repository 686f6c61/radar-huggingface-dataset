# Superstar111/pi05-yam-sharpa-stir-v1-sa-12k

## Resumen

π0.5 (pi05) es un modelo vision-language-action (VLA) desarrollado originalmente por Physical Intelligence, que combina un modelo de lenguaje visual con un decodificador de acciones para controlar robots. Este repositorio concreto, `Superstar111/pi05-yam-sharpa-stir-v1-sa-12k`, es un fine-tune de la base `pi05_base` de openpi realizado por el usuario Superstar111 para una tarea de manipulacion simulada con un brazo YAM y una mano Sharpa Wave de 28 articulaciones (6 de brazo, 22 de mano).

La tarea consiste en cuatro comandos secuenciales: coger la cuchara, recoger los garbanzos, verterlos en la olla y removerlos. El modelo se entreno exclusivamente en simulacion con 300 trayectorias aceptadas y 188.700 filas de entrenamiento, y nunca se ha ejecutado en un robot real. El propio autor lo marca como un checkpoint de investigacion superado (superseded) por una version posterior, `stir_v2`.

Es relevante como ejemplo de fine-tuning de un VLA de proposito general para una tarea de contacto fisico con restricciones de fuerza, y como caso de evaluacion honesta: el modelo obtiene 0 exitos de 50 episodios completos, aunque completa parcialmente las primeras etapas. El repositorio ocupa 12,4 GB y contiene pesos en formato openpi (params) con estadisticas de normalizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (π0.5 base de openpi) con decodificador de acciones; accion de horizonte 10 a 10 Hz |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en precision original de openpi, EMA) |
| Idiomas soportados | no disponible (prompts en ingles en la tarea descrita) |
| Licencia | no disponible (sujeta a los terminos de openpi y de `pi05_base` de Physical Intelligence) |
| Formato de pesos | params de openpi (`checkpoint/params/`) con `norm_stats.json` y `SHA256SUMS`; tamano del repo 12,4 GB |

## Arquitectura y entrenamiento

El modelo parte de `pi05_base` de openpi y se entrena con un full fine-tune sobre la configuracion `pi05_…_2skill_hcw_nojit` del commit `eca022d` de openpi (una version modificada que anade estas configuraciones, no incluida en el repositorio). La entrada es un estado discreto de 28 articulaciones (6 del brazo como offsets respecto al comando anterior, 22 de la mano en absoluto), tres imagenes de camaras simuladas (head, wrist, cam1) a 284 x 160 y un prompt de texto; la salida son acciones de forma (10, 28) a 10 Hz.

El entrenamiento uso 300 de 327 trayectorias simuladas aceptadas, grabadas con el controlador final de una sesion de profesor (agente de codificacion autonomo) sobre una escena con olla movil, con episodios de 629 pasos y un calendario fijo de etapas. Se generaron 188.700 filas de entrenamiento en total (35.731 para "pick up the spoon", 62.969 para "scoop the beans", 45.000 para "pour the beans into the pot" y 45.000 para "stir the beans in the pot"), cada una con un chunk de 10 filas de objetivos articulares a 10 Hz. El schedule fue de 12.100 pasos desde el modelo base, batch 32, semilla 43, con estadisticas de normalizacion del propio dataset y una sola NVIDIA H200. El checkpoint publicado es el paso 12.099.

## Capacidades

- Generacion de acciones de control articular (28 dimensiones) a 10 Hz condicionada por imagenes y prompt de texto.
- Seguimiento de comandos de tarea en cuatro etapas secuenciales sobre una escena simulada con olla movil.
- Percepcion visual multi-camara (tres vistas: head, wrist, cam1) a resolucion 284 x 160.
- Control de mano de 22 articulaciones (Sharpa Wave) junto con brazo de 6 articulaciones.
- Mantenimiento de una fuerza de empuje sobre la olla inferior a 5 N segun el controlador del profesor (no verificado en el modelo).
- No dispone de tool calling, function calling, razonamiento multi-paso generico ni capacidades de audio.
- Capacidades multilingues: no disponible; los prompts documentados estan en ingles.
- No se ha validado en robot real; solo simulacion.

## Casos de uso

- Investigacion en aprendizaje por imitacion para manipulacion: sirve como referencia de fine-tuning de π0.5 con openpi sobre un brazo y una mano concretos, util para reproducir el pipeline de entrenamiento y evaluacion.
- Benchmark de tareas de contacto con restriccion de fuerza: la escena con olla movil y limite de 5 N permite estudiar el comportamiento de un VLA ante contacto fisico, aunque este checkpoint concreto no supere la tarea completa.
- Estudio de evaluacion por etapas: el protocolo con etapas (pick-up, scoop, pour, stir) y la metrica de exito por etapa es reutilizable para diagnosticar donde falla un policy.
- Generacion de datos sinteticos de trayectorias: las 188.700 filas y las 300 trayectorias pueden servir para analisis de distribucion de acciones o para inicializar otros fine-tunes.
- Comparacion de estrategias de ejecucion (2, 5 o 7 filas por consulta): el modelo permite medir el efecto del numero de filas ejecutadas sobre el exito parcial, util para disenar controladores con horizonte de accion.
- Docencia y divulgacion sobre VLA: como ejemplo de checkpoint superado con evaluacion transparente, sirve para explicar el ciclo de vida de un modelo de investigacion y la diferencia entre exito parcial y exito completo.

## Benchmarks y rendimiento

Evaluacion cerrada en simulacion sobre 25 inicios reservados x 2 muestras (50 episodios de 629 pasos a 10 Hz), juzgada por la regla del profesor; el exito requiere completar todas las etapas, incluida la de remover.

| Metrica | 2 filas | 5 filas | 7 filas |
|---|---|---|---|
| Exito completo (de 50) | 0 | 0 | 0 |
| Pick up (de 50) | no disponible | no disponible | 40 |
| Scoop (de 50) | no disponible | no disponible | 29 |
| Pour (de 50) | no disponible | no disponible | 28 |
| Stir (de 50) | no disponible | no disponible | 1 |
| Profesor (referencia) | 25 de 25 | 25 de 25 | 25 de 25 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible; no aplican a un modelo VLA de control.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repositorio ocupa 12,4 GB en disco, por lo que la inferencia en precision original requiere al menos ese orden de magnitud en memoria de GPU.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA H200; para inferencia se recomienda una GPU con al menos 24-40 GB de VRAM (A100, H100, L40S) para cargar los pesos sin cuantizar.
- Cabe en GPU de consumo: no confirmado; probablemente no en tarjetas de 8-12 GB en precision original, y no hay informacion sobre cuantizaciones disponibles.
- Opciones de despliegue: openpi (commit `eca022d` o compatible) para cargar `checkpoint/params` y `norm_stats.json`; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a este formato de policy).
- Latencia y throughput: no disponibles; el modelo predice chunks de 10 acciones a 10 Hz, pero no se publican tiempos de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05-yam-sharpa-stir-v1-sa-12k (este) | no disponible | no disponible | VLA simulacion, 4 etapas | no disponible (terminos openpi/π0.5) | Hugging Face, 0 descargas |
| Superstar111/stir_v2 | no disponible | no disponible | Version sucesora del mismo autor | no disponible | Hugging Face (referenciado en la model card) |
| pi05_base (Physical Intelligence, via openpi) | no disponible | no disponible | VLA base de proposito general | terminos de openpi | openpi / Physical Intelligence |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint superado (superseded) por `stir_v2`; el autor lo publica como referencia historica, no como modelo recomendado.
- Exito completo de 0 de 50 en todas las configuraciones evaluadas; solo completa parcialmente las etapas y falla de forma casi sistematica en "stir" (1 de 50).
- Entrenado exclusivamente en simulacion; nunca se ha ejecutado en un robot real, por lo que el gap sim-a-real es desconocido.
- Dataset pequeno (300 trayectorias) y escena unica con olla movil; probable sobreajuste a la escena y poca generalizacion.
- Depende de una version modificada de openpi (commit `eca022d`) que no se incluye en el repositorio, lo que complica la reproduccion exacta.
- El registro de la ejecucion de entrenamiento no se incluye (nombra maquinas del cluster), lo que limita la auditoria.
- Licencia no declarada en el repositorio; el uso comercial queda sujeto a los terminos de openpi y de `pi05_base`, que deben verificarse antes de cualquier despliegue.
- Riesgo de alucinacion no aplica en el sentido de texto, pero si de acciones fisicamente invalidas o inseguras en un robot real.
- Idiomas soportados no documentados; los prompts de entrenamiento estan en ingles.
- No hay informacion sobre sesgos, cuantizaciones ni latencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Superstar111/pi05-yam-sharpa-stir-v1-sa-12k
- Modelo sucesor: https://huggingface.co/Superstar111/stir_v2
- openpi (repositorio de Physical Intelligence): https://github.com/Physical-Intelligence/openpi
