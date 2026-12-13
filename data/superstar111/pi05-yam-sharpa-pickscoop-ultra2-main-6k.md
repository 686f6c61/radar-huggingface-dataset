# Superstar111/pi05-yam-sharpa-pickscoop-ultra2-main-6k

## Resumen

π0.5 (pi05) es un modelo vision-language-action (VLA) desarrollado por Physical Intelligence y liberado a traves del repositorio openpi. Este checkpoint concreto, publicado por el usuario Superstar111, es un ajuste fino completo del modelo base `pi05_base` para una tarea de manipulacion robotica muy especifica: coger una cuchara y luego recoger garbanzos con ella, sobre un brazo YAM Ultra 2 modelado en simulacion y una mano Sharpa Wave de 22 articulaciones. El modelo resuelve el problema de traducir instrucciones en lenguaje natural e imagenes de camaras a comandos de articulaciones a 10 Hz.

La relevancia de este checkpoint es limitada y de caracter investigador: el propio autor lo marca como "superseded" (sustituido por un modelo posterior de la misma receta con semilla 43) y como un checkpoint de investigacion no publicado previamente. Se entreno exclusivamente en simulacion, no se ha ejecutado en un robot real y acumula cero descargas y cero likes en Hugging Face. No dispone de licencia declarada ni de idiomas declarados.

El modelo ocupa 12,4 GB en el repositorio y corresponde al paso 5.999 de un entrenamiento de 6.000 pasos, con horizonte de accion de 10 pasos y 28 articulaciones (6 del brazo, 22 de la mano). La informacion disponible sobre arquitectura interna, parametros y datos de preentrenamiento del modelo base es escasa en la model card proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) π0.5 de openpi; transformer multimodal con entrada de estado discreto y salida de acciones en chunks |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en formato openpi, sin variantes GGUF ni cuantizadas publicadas) |
| Idiomas soportados | no disponible (las instrucciones del entrenamiento estan en ingles: "pick up the spoon", "scoop the beans") |
| Licencia | no disponible (el modelo base remite a los terminos de openpi) |
| Formato de pesos | parametros openpi (carpeta `checkpoint/params/`, pesos EMA), con `norm_stats.json` y `SHA256SUMS` |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo (full fine-tune) del `pi05_base` de Physical Intelligence, usando openpi en el commit `c49008b` con la configuracion `pi05_..._2skill_hcw_nojit`. La entrada combina tres imagenes simuladas (camara de cabeza, cam1 y muneca) a 284 x 160 pixeles en RGB uint8, un vector de estado de 28 articulaciones (angulos medidos mas objetivos previos enviados) y un prompt de texto. La salida es un chunk de 10 filas de 28 objetivos de articulacion a 10 Hz. Las 6 articulaciones del brazo se predicen como offsets respecto al comando anterior y las 22 de la mano en valor absoluto.

El entrenamiento se realizo sobre 600 demostraciones simuladas (300 por habilidad) generadas por un planificador scripted del proyecto, con apariencia nominal y sin aleatorizacion visual, recolectadas el 17 de noviembre de 2026. En total, 64.359 filas de entrenamiento (34.955 para "pick up the spoon" y 29.404 para "scoop the beans"), tras el filtro de inactividad del empaquetador. Se entrenaron 6.000 pasos con batch 32, semilla por defecto del entrenador, estadisticas de normalizacion del propio dataset y 2 GPU NVIDIA H200. No se menciona RLHF, DPO ni datos humanos o de video.

## Capacidades

- Generacion de acciones de robot a partir de instrucciones en lenguaje natural e imagenes de camaras multiples, en bucle cerrado.
- Control de un brazo de 6 articulaciones y una mano de 22 articulaciones (28 en total) con horizonte de accion de 10 pasos a 10 Hz.
- Ejecucion secuencial de dos comandos de habilidad: "pick up the spoon" y "scoop the beans".
- Percepcion visual desde tres camaras simuladas (cabeza, cam1, muneca) a 284 x 160.
- Entrada de estado propioceptivo de 28 dimensiones (angulos medidos y objetivos previos).
- No se documenta soporte de tool calling, function calling, agentes multi-paso genericos, vision general, audio ni modo de razonamiento explicito.
- Capacidad multilingue: no disponible; el modelo solo se ha entrenado con dos prompts en ingles.

## Casos de uso

- Investigacion en aprendizaje por imitacion: reproducir el pipeline de openpi para ajustar π0.5 sobre un nuevo conjunto de demostraciones simuladas y comparar recetas y semillas.
- Estudio de generalizacion en simulacion: evaluar el modelo en 25 arranques reservados y medir tasas de exito de agarre y de transporte, como hace el autor.
- Base para un ajuste posterior: partir de este checkpoint (paso 5.999) para continuar el entrenamiento con mas datos o con aleatorizacion visual.
- Benchmark interno de manipulacion con cuchara y garbanzos: usar las dos habilidades como tarea de referencia para comparar variantes del mismo recipe.
- Analisis de robustez frente al numero de pasos de ejecucion: el protocolo del autor ejecuta solo 2 de las 10 filas predichas por consulta, lo que permite estudiar el efecto del chunking.
- Docencia y divulgacion sobre VLA: ilustrar como se estructura una politica VLA con estado discreto, multiples camaras y salida de acciones en chunks.
- No es adecuado para despliegue en robot real sin validacion previa, dado que no se ha ejecutado fuera de simulacion.

## Benchmarks y rendimiento

Los unicos resultados publicados son los de la evaluacion propia del autor en simulacion, en bucle cerrado sobre 25 arranques reservados (una muestra por arranque), ejecutando 2 de las 10 filas predichas por consulta.

| Metrica | Este checkpoint (paso 5.999) | Segunda ejecucion del mismo | Profesor scripted |
|---|---|---|---|
| Agarre de la cuchara | 24 de 25 | 25 de 25 | no disponible |
| Transporte de al menos un garbanzo | 7 de 25 | 8 de 25 | 17 de 25 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 12,4 GB, pero no se detalla el reparto entre parametros y otros artefactos.
- GPU recomendadas: el entrenamiento uso 2 NVIDIA H200; para inferencia no se especifica hardware.
- GPU de consumo: no disponible; no se confirma que quepa en tarjetas consumer.
- Opciones de despliegue: el ecosistema openpi (no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este checkpoint).
- Latencia y throughput: no disponibles; la salida se define a 10 Hz, pero no se reportan tiempos de inferencia medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (pi05-yam-sharpa-pickscoop-ultra2-main-6k) | no disponible | no disponible | VLA para 2 habilidades en simulacion | no disponible | publico en HF, 0 descargas |
| `Superstar111/pi05-yam-sharpa-spoon-scoop-run2` | no disponible | no disponible | Misma receta, semilla 43 | no disponible | publico en HF |
| `pi05_base` de openpi (Physical Intelligence) | no disponible | no disponible | Modelo VLA base | terminos de openpi | publico via openpi |

No se dispone de datos suficientes para comparar parametros, contexto o rendimiento con alternativas de otros autores.

## Limitaciones y advertencias

- Checkpoint marcado como superseded por el propio autor; existe un modelo posterior de la misma receta con semilla 43.
- Entrenado exclusivamente en simulacion y nunca ejecutado en un robot real.
- Solo dos habilidades y dos prompts en ingles; no generaliza a otras instrucciones ni idiomas.
- Sin aleatorizacion visual: la apariencia nominal puede provocar fallos ante cambios de iluminacion, texturas u oclusiones.
- Rendimiento bajo en la fase de transporte (7 de 25 frente a 17 de 25 del profesor), lo que indica una brecha clara respecto al comportamiento deseado.
- Licencia no declarada; el modelo base remite a los terminos de openpi, por lo que el uso comercial no esta claro.
- Riesgo de sobreajuste a los 25 arranques de evaluacion y al planificador scripted que genero los datos.
- La configuracion de entrenamiento modificada de openpi no se incluye en el repositorio, lo que dificulta la reproducibilidad exacta.
- No se incluye el registro de la ejecucion de entrenamiento (nombra maquinas del cluster).
- Riesgo de alucinacion de acciones no verificables fuera del dominio simulado; no se han medido sesgos.

## Enlaces

- Hugging Face: https://huggingface.co/Superstar111/pi05-yam-sharpa-pickscoop-ultra2-main-6k
- Modelo sucesor: https://huggingface.co/Superstar111/pi05-yam-sharpa-spoon-scoop-run2
- Repositorio openpi: https://github.com/Physical-Intelligence/openpi
