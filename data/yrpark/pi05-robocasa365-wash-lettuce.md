# yrpark/pi05-robocasa365-wash-lettuce

## Resumen
`pi05-robocasa365-wash-lettuce` es un modelo de política visuomotora (visuomotor policy) basado en π0.5 (openpi) y ajustado para una única tarea del entorno RoboCasa365: la tarea compuesta `WashLettuce` (lavar lechuga). Lo publica el usuario `yrpark` en Hugging Face partiendo de la inicialización `pi05_base`, con LoRA sobre Gemma 2B y un *action expert* de 300M de parámetros. El modelo resuelve la generación de acciones robóticas a partir de observaciones visuales multicámara, estado propioceptivo y el texto de la tarea, y es relevante porque demuestra cómo adaptar un modelo fundacional de robótica a una tarea concreta con un presupuesto de entrenamiento modesto (20.000 pasos, batch 64) y datos de demostración en formato LeRobot.

La entrada combina tres vistas de cámara (base, *eye-in-hand* y lateral derecha), un vector de estado de 16 dimensiones y la descripción de la tarea; la salida es una acción robótica de 12 dimensiones rellenada hasta 32, con horizonte de 50. El repositorio ocupa 6,3 GB y se distribuye con los pesos del último paso (`19999/params`) y las estadísticas de normalización (`19999/assets`). Se trata de un artefacto de investigación con 0 descargas y 0 *likes* en el momento de la consulta, sin licencia ni idiomas declarados en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | π0.5 (openpi): VLM Gemma 2B con LoRA + *action expert* de 300M de parametros (modelo visuomotor tipo flujo/accion, no especificado en detalle) |
| Parametros totales | No disponible de forma explicita; segun la model card, Gemma 2B + 300M de *action expert* (el LoRA no se detalla en cifras) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (entrada: 3 imagenes + estado de 16 d + prompt de texto; no se indica longitud de secuencia) |
| Tipos de cuantizacion | No disponible (pesos en un formato propio de openpi, no se indica cuantizacion) |
| Idiomas soportados | No disponible (los prompts de tarea se proporcionan como texto; la card no declara idiomas) |
| Licencia | No disponible |
| Formato de pesos | fichero `19999/params` + `19999/assets` (formato propio de openpi, no es safetensors ni GGUF) |
| Horizonte de accion | 50 |
| Dimension de accion | 12-d (robocasa), rellenada a 32 |
| Entradas | agentview-left (base), eye-in-hand (wrist), agentview-right; estado de 16 d; prompt = descripcion de la tarea |
| Repositorio | 6,3 GB |

## Arquitectura y entrenamiento
El modelo parte de `pi05_base` de openpi, una arquitectura π0.5 que combina un modelo de lenguaje-vision (Gemma 2B) con un modulo de accion dedicado (300M de parametros). El ajuste se realiza con LoRA sobre el componente Gemma 2B, lo que reduce los parametros entrenables y permite especializar el modelo a una tarea concreta sin reentrenar toda la base. La tarea es `WashLettuce`, una tarea objetivo/compuesta de RoboCasa365, con robot PandaOmron y 501 episodios de demostracion en formato LeRobot v2.1.

El entrenamiento sigue un calendario fijo que la card detalla: 20.000 pasos, batch 64, AdamW con recorte de gradiente 1.0 y tasa de aprendizaje coseno de 5e-5 a 5e-6 con 1.000 pasos de *warm-up*. La accion se modela en 12 dimensiones (formato RoboCasa) rellenadas a 32, con un horizonte de prediccion de 50 pasos. La configuracion `pi05_robocasa_WashLettuce` esta en `src/openpi/training/config.py` del repositorio `tactile_base`. No se detalla la composicion del dataset ni si hubo etapas de RLHF/DPO (es un modelo de politica, no un chat), ni innovaciones tecnicas adicionales como decodificacion especulativa.

## Capacidades
- Generacion de acciones visuomotoras continuas de 12 dimensiones condicionadas por imagen (3 camaras) y estado propioceptivo de 16 d.
- Ejecucion de una unica tarea: `WashLettuce` (lavar lechuga) en RoboCasa365, con instruccion textual como prompt.
- Prediccion con horizonte de 50 pasos y relleno de accion a 32 dimensiones.
- Integracion en el pipeline openpi mediante la configuracion `pi05_robocasa_WashLettuce`.
- No se declara soporte de *tool calling*, agentes multi-paso, visión general ni razonamiento conversacional; el modelo es una politica especializada, no un asistente.
- Capacidades multilingues: no disponibles (el prompt de tarea es texto; no se declara idioma de los prompts).

## Casos de uso
- Investigacion en manipulacion robotica de una sola tarea: servir como punto de partida reproducible para evaluar π0.5 con LoRA en la tarea `WashLettuce` de RoboCasa365, comparando contra la inicializacion `pi05_base`.
- Benchmark de trayectorias en RoboCasa: generar acciones condicionadas a tres camaras y estado de 16 d para analizar exito de tarea y estabilidad en el simulador.
- Destilacion o reajuste con nuevos episodios: al partir de `pi05_base` y usar LoRA, es un candidato para *fine-tuning* con un numero reducido de demostraciones (501 episodios, 20k pasos, batch 64) en otras tareas compuestas.
- Estudio de escalado de datos y pasos: la receta de entrenamiento (cosine lr, warm-up de 1k pasos, clip 1.0) ofrece una configuracion base concreta para experimentos de ablacion.
- Simulacion de politicas en pipelines de evaluacion: con la config de `tactile_base` y las estadisticas de normalizacion en `19999/assets`, se puede cargar y ejecutar la politica dentro del entorno RoboCasa para medir tasas de exito.
- Generacion de referencias para planificacion de movimiento: las acciones predichas con horizonte 50 pueden usarse como trayectorias de referencia en control de bajo nivel para el PandaOmron.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia, el repositorio ocupa 6,3 GB y el modelo es Gemma 2B + 300M de *action expert*; los pesos en precision completa rondarian ese orden de magnitud y en cuantizacion 8 bits o 4 bits se reducirian a unos pocos GB, aunque la card no proporciona cifras.
- GPUs recomendadas: no disponible. Por tamano de parametros, una GPU con 16-24 GB de VRAM seria suficiente en precision completa o mixta; una RTX 4090 o GPUs de datacenter como A100/H100 cubririan la inferencia con holgura, pero no hay datos publicados por el autor.
- Cabe en GPU de consumo: probablemente si en tarjetas de 16-24 GB (RTX 4080/4090) segun el orden de magnitud de parametros, si bien no se confirma en la informacion disponible.
- Opciones de despliegue: openpi (carga de `19999/params` + `19999/assets` con la config `pi05_robocasa_WashLettuce`); no se declara soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yrpark/pi05-robocasa365-wash-lettuce | Gemma 2B + 300M action expert (LoRA) | no disponible | `WashLettuce` (RoboCasa365) | no disponible | Hugging Face (0 descargas) |
| pi05_base (openpi) | Gemma 2B + 300M action expert | no disponible | Politica generalista de robotica | no disponible | openpi / Hugging Face |
| Otros modelos de politica RoboCasa | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa detallada con alternativas concretas de la misma categoria no esta disponible en la informacion proporcionada; la unica referencia es `pi05_base`, que actua como inicializacion de este modelo.

## Limitaciones y advertencias
- Especializado en una unica tarea (`WashLettuce`): no se espera transferencia directa a otras tareas ni a otros robots o entornos de fisicas.
- Licencia no declarada: no es posible determinar si se permite el uso comercial; antes de cualquier despliegue hay que verificar la licencia de openpi y de `pi05_base`.
- Sesgos: no se documentan, pero el modelo esta entrenado con 501 episodios de un robot concreto (PandaOmron) y un simulador concreto, por lo que hereda los sesgos de esas demostraciones.
- Riesgo de alucinacion y fallo de tarea: no se reportan tasas de exito ni evaluaciones; al ser un modelo de accion, los fallos se manifiestan como trayectorias invalidas, no como texto incorrecto.
- El modelo no es un asistente conversacional ni tiene capacidad de razonamiento textual, *tool calling* o agentes multi-paso.
- No hay informacion sobre requisitos de memoria, latencia o compatibilidad con motores de inferencia estandar (vLLM, llama.cpp, Ollama, TGI).
- Repositorio de 6,3 GB sin documentacion de cuantizacion: el almacenamiento y la carga de pesos en produccion requieren planificacion previa.
- Uso recomendado en simulacion/entorno RoboCasa; no hay evidencia de validacion en robot real.

## Enlaces
- Hugging Face: https://huggingface.co/yrpark/pi05-robocasa365-wash-lettuce
- openpi (framework): no disponible como enlace en la informacion proporcionada
- RoboCasa / RoboCasa365: no disponible como enlace en la informacion proporcionada
- Paper de π0.5: no disponible como enlace en la informacion proporcionada
- Repositorio `tactile_base` (config `src/openpi/training/config.py`): no disponible como enlace en la informacion proporcionada
