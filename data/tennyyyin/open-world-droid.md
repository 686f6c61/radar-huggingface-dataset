# tennyyyin/open-world-droid

## Resumen

open-world-droid es un modelo de mundo (world model) condicionado por acciones, desarrollado por el usuario de Hugging Face tennyyyin, que genera video a partir de una imagen por camara y una secuencia de poses del efector final. Esta construido como un fine-tuning del modelo de generacion de video Wan-AI/Wan2.1-T2V-1.3B-Diffusers y se orienta especificamente al montaje DROID con brazo robotico Franka, con dos vistas (exterior y muñeca) a 320x192 pixeles cada una.

El modelo resuelve el problema de predecir la observacion visual resultante de una trayectoria de acciones, lo que permite teleoperacion, reproduccion de trayectorias y evaluacion de politicas sin ejecutar fisicamente el robot. Su relevancia practica radica en que combina un backbone de difusion de video de 1.3B parametros con una interfaz de acciones a 5 Hz, habilitando simulacion visual rapida mediante cuatro pasos de denoising (tambien admite dos y uno).

Se distribuye bajo licencia Apache 2.0 en un repositorio de 5.7 GB que contiene los pesos del world model junto con ficheros auxiliares de normalizacion de acciones y de lectura de estado de articulaciones (joint-state).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion de video (fine-tuning de Wan2.1-T2V-1.3B-Diffusers) condicionado por acciones |
| Parametros totales | ~1.3B (heredados de Wan2.1-T2V-1.3B) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (no aplica en un modelo generativo de video; prediccion por pasos de acciones a 5 Hz) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica / no disponibles (salida visual) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`model.pt`); VAE de Wan2.1 descargado por separado |

Otros datos extraidos de la model card:

| Aspecto | Valor |
|---|---|
| Vistas de camara | 2 (exterior + muñeca), 320x192 cada una |
| Representacion de accion | Pose absoluta 7-d del efector final: xyz, Euler-XYZ y gripper |
| Frecuencia de acciones | 5 Hz |
| Pasos de denoising | 4 por defecto; 2 y 1 tambien soportados |
| Ficheros incluidos | `model.pt`, `stats.json` (normalizacion de acciones), `stats_joint.json` (normalizacion de lectura de estado de articulaciones) |
| Tamano del repo | 5.7 GB |

## Arquitectura y entrenamiento

El modelo parte del backbone de difusion de video Wan2.1-T2V-1.3B, un transformer de difusion entrenado para texto-a-video, y se adapta como world model condicionado por acciones. La entrada combina una imagen por camara (dos vistas: exterior y muñeca) con una secuencia de poses absolutas de 7 dimensiones del efector final (xyz, Euler-XYZ y estado del gripper) muestreada a 5 Hz, y el modelo genera las observaciones que las camaras verian tras esa trayectoria.

La generacion se realiza por denoising iterativo con cuatro pasos por defecto, aunque la model card indica que tambien funciona con dos o un paso, lo que sugiere que el fine-tuning explota una trayectoria de difusion corta para reducir coste de inferencia. No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion exacta del dataset de teleoperacion DROID empleado, ni si se aplico alineamiento como RLHF o DPO (procedimientos no habituales en modelos de difusion de video). Tampoco se ha documentado innovacion adicional como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de video condicionada por acciones: dado un frame por camara y una secuencia de poses del efector final, predice las observaciones visuales futuras de dos vistas.
- Soporte especifico del montaje DROID con brazo Franka: acciones 7-d absolutas (posicion xyz, orientacion Euler-XYZ y gripper) a 5 Hz.
- Generacion multi-vista: dos camaras simultaneas (exterior y muñeca) a 320x192 cada una.
- Denoising configurable: 4 pasos por defecto, 2 y 1 soportados para inferencia mas rapida.
- Normalizacion integrada de acciones y de lectura de estado de articulaciones mediante `stats.json` y `stats_joint.json`.
- Flujo de despliegue reproducible: el repositorio complementario `open-world-staging` incluye un `scripts/setup.sh` que descarga los pesos y el VAE de Wan2.1.
- No se documentan capacidades de tool calling, agentes, razonamiento textual, multilingue, audio ni thinking mode; el modelo produce salida visual, no texto.

## Casos de uso

- Teleoperacion asistida: dado el frame actual de ambas camaras y las acciones del operador, el modelo predice la siguiente observacion a 5 Hz, permitiendo adelantar el resultado visual antes de ejecutar la accion en el robot.
- Reproduccion de trayectorias: se introducen acciones registradas de una demo DROID y se sintetiza el video correspondiente, util para verificar consistencia de trayectorias y comparar visualmente con la ejecucion real.
- Evaluacion de politicas: una politica candidata propone acciones y el world model genera la secuencia de observaciones para estimar exito o fallo sin gasto de robot fisico.
- Generacion de datos sinteticos para entrenamiento: se generan pares accion-video adicionales sobre los registros de DROID para aumentar cobertura en entrenamiento de politicas.
- Depuracion de pipelines de control: al predecir la vista de muñeca junto con la exterior, se detectan problemas de agarre o colisiones de forma temprana antes de ejecutar en hardware.
- Prototipado rapido de rutinas: con 2 pasos de denoising se obtiene una prediccion de baja latencia para iterar rapidamente sobre nuevas trayectorias antes de una ejecucion a 4 pasos.
- Analisis offline de conjuntos DROID: reconstruyendo observaciones predichas frente a las reales se pueden medir discrepancias y filtrar episodios defectuosos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del backbone (1.3B) y los 5.7 GB del repositorio, se situa en el rango tipico de un modelo de difusion de video de ~1.3B, ejecutable en GPUs de consumo con suficiente memoria (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: no especificadas por el autor. Por categoria de modelo, encaja en GPUs de datacenter (A100, H100) y en GPUs de consumo de gama alta (RTX 4090, 3090) para inferencia con pasos de denoising reducidos.
- Cabida en consumer GPU: probable en RTX 4090/3090 y superiores, aunque no hay confirmacion oficial en la documentacion.
- Opciones de despliegue: el autor proporciona `open-world-staging` con `scripts/setup.sh` que descarga el repo y el VAE de Wan2.1; no se menciona soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un difusion de video de este tipo).
- Latencia y throughput estimados: no disponibles; la reduccion a 1-2 pasos de denoising sugiere latencias inferiores al regimen de 4 pasos, pero no hay numeros publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / salida | Licencia | Observaciones |
|---|---|---|---|---|
| open-world-droid (tennyyyin) | ~1.3B | Video 2 vistas 320x192, acciones 7-d a 5 Hz | Apache 2.0 | Fine-tuning de Wan2.1-T2V-1.3B para DROID Franka |
| Wan-AI/Wan2.1-T2V-1.3B | ~1.3B | Texto-a-video | Apache 2.0 (segun repo base) | Modelo base; no condicionado por acciones |
| Otros world models roboticos publicos | No disponible | No disponible | No disponible | No se dispone de datos en la informacion proporcionada para una comparativa cuantitativa |

No hay benchmarks comparativos publicados en la informacion disponible; la unica referencia objetiva es el modelo base Wan2.1-T2V-1.3B, del que hereda tamano y arquitectura pero del que difiere en la senal de condicionamiento (acciones en lugar de texto).

## Limitaciones y advertencias

- Alcance restringido al montaje DROID Franka con dos camaras concretas y acciones 7-d a 5 Hz; no es un world model generalizable sin reentrenar.
- Resolucion limitada (320x192 por vista) y frecuencia baja de acciones (5 Hz), insuficiente para tareas de control fino de alta frecuencia.
- No hay datos publicados de fidelidad, error de prediccion ni benchmarks, por lo que no se puede estimar el riesgo de deriva en horizonte largo.
- En modelos de difusion de video existe riesgo de artefactos visuales y de incoherencia temporal; con 1-2 pasos de denoising la fidelidad puede degradarse frente a 4 pasos.
- Sesgos conocidos: no disponibles.
- Idiomas: no aplica (salida visual).
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Wan2.1 y el dataset DROID pueden tener condiciones adicionales no documentadas en esta ficha; conviene verificarlas antes de desplegar en produccion.
- Repositorio con 0 descargas y 0 likes y creado el mismo dia de la consulta: se trata de un lanzamiento inicial sin validacion de la comunidad.
- Dependencia obligatoria del VAE de Wan2.1 descargado desde otro repositorio; la reproducibilidad del flujo depende de `open-world-staging` y de `scripts/setup.sh`.

## Enlaces

- Hugging Face: https://huggingface.co/tennyyyin/open-world-droid
- Repositorio de codigo e instrucciones: https://github.com/tenny-yinyijun/open-world-staging
- Modelo base: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B-Diffusers
