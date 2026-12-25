# padiredd/dp-bread-spatula-70

## Resumen

dp-bread-spatula-70 es una política robótica de difusión (diffusion policy) entrenada con la librería LeRobot para controlar el brazo izquierdo de un robot ROBOTIS FFW SG2. La tarea consiste en coger una espátula de la mesa, deslizarla bajo una rebanada de pan apoyada en un cuenco y levantarla sin que la pinza toque el pan. El modelo ha sido publicado por el usuario padiredd y se distribuye únicamente en formato de pesos (safetensors) junto con los pre/procesadores de LeRobot.

El entrenamiento se realizó exclusivamente en simulación (Isaac Sim 5.1) con 4.852 episodios exitosos y 69 espátulas distintas, con el objetivo de generalizar a espátulas no vistas. El repositorio pesa 11,0 GB e incluye el checkpoint de 100.000 pasos en la raíz y los checkpoints de 10.000 a 90.000 en subcarpetas. Los metadatos del Hub indican 274.233.800 parámetros en los pesos.

El autor advierte explícitamente de que el modelo no está listo para un robot real: en una prueba preliminar en simulación con 6 espátulas, el checkpoint de 80.000 pasos recogió la espátula en 3 de 6 episodios y no logró sacar el pan en ninguno. Es relevante ahora como caso de estudio de políticas de difusión aplicadas a manipulación con generalización de objetos, no como componente listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de difusión: ResNet-18 por cámara + U-Net 1D condicional, DDPM con 100 timesteps de entrenamiento |
| Parametros totales | 274.233.800 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de robótica; ventana de observación n_obs_steps = 1, horizonte de predicción 64, 32 pasos de acción, 15 Hz) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No aplica (modelo de robótica, no lingüístico) |
| Licencia | No disponible |
| Formato de pesos | safetensors (LeRobot) |

Entradas y salidas del modelo:

| Elemento | Detalle |
|---|---|
| Estado (14) | Articulaciones del brazo izquierdo 1-7, pinza izquierda, cabeza 2, elevador, odometría de base 3 (radianes, metros) |
| Cámaras | Cámara de cabeza y cámara de muñeca izquierda, cada una redimensionada a 240 x 240 |
| Acción (8) | Articulaciones 1-7 del brazo izquierdo y pinza, posiciones absolutas a 15 Hz; pinza 0,26 = abierta, hasta 1,1 = cerrada |

## Arquitectura y entrenamiento

La arquitectura sigue el paradigma de diffusion policy implementado en LeRobot: un extractor ResNet-18 por cada cámara (cabeza y muñeca izquierda) que codifica las observaciones visuales, seguido de una U-Net 1D condicional que genera la secuencia de acciones mediante un proceso de difusión DDPM con 100 timesteps durante el entrenamiento. La configuración usa n_obs_steps = 1, horizonte de predicción de 64 pasos y 32 pasos de acción ejecutados, con política de ruido DDPM (100 pasos) o DDIM (10 pasos, usado en las pruebas de simulación).

El dataset de entrenamiento consta de 4.852 episodios simulados exitosos en Isaac Sim 5.1 con 69 espátulas distintas, 490 fotogramas por episodio (2.377.480 fotogramas a 15 fps), con posiciones, mesa, fondo e iluminación variando en cada episodio. El entrenamiento ejecutó 100.000 pasos con batch 32 (1,35 pasadas sobre los datos), Adam con lr 1e-4, schedule coseno con 500 pasos de warm-up, aumento de imágenes activado y semilla 1000, alcanzando una pérdida final de 0,002. No se menciona RLHF ni DPO, ya que no es un modelo de lenguaje.

## Capacidades

- Generación de trayectorias de acción continua (articulaciones y pinza) para el brazo izquierdo de un ROBOTIS FFW SG2 a 15 Hz.
- Manipulación de objetos tipo espátula: agarre desde la mesa, deslizamiento bajo un objeto y elevación sin contacto con la pieza objetivo.
- Generalización a espátulas no vistas durante el entrenamiento (entrenado con 69 espátulas en simulación).
- Condicionamiento multimodal: estado propioceptivo de 14 dimensiones más dos cámaras (cabeza y muñeca izquierda) redimensionadas a 240 x 240.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, ni capacidades de visión/audio/lenguaje más allá de la codificación visual de sus cámaras.
- Inferencia con muestreo DDPM (100 pasos) o DDIM (10 pasos configurable mediante num_inference_steps y noise_scheduler_type).

## Casos de uso

- Investigación en políticas de difusión robótica: reproducir y analizar el comportamiento del modelo con los checkpoints de 10k a 100k para estudiar la evolución de la precisión por horizonte de acción en simulación.
- Benchmark de generalización de objetos manipulados: usar el modelo como referencia en estudios sobre manejo de espátulas no vistas, dado que el conjunto de entrenamiento abarca 69 modelos distintos.
- Evaluación de robustez de entrada: comprobar cómo las constantes de cabeza (0,7563 y 0,0077 rad), elevador (-0,0852 m) y odometría (0) afectan el error articular, que pasa de 2 a 13 grados cuando se alimentan valores medidos reales, como recordatorio de buenas prácticas de normalización.
- Integración en pipelines de LeRobot: servir como plantilla de carga con from_pretrained, PreTrainedConfig y make_pre_post_processors para otras políticas de difusión en tareas de manipulación.
- Análisis de límites de velocidad articular: el autor documenta comandos de 1,8 a 14,5 rad/s frente a los ~2 rad/s de las demostraciones; el modelo puede usarse para diseñar y validar limitadores de velocidad y comprobaciones de colisión antes de llevar cualquier política a hardware.
- Estudio de distribución de datos en tareas ambiguas: la zona de mayor error (13 grados en el checkpoint de 80k) corresponde a la fase de transporte de la espátula al cuenco, donde las demostraciones presentan posturas de brazo muy distintas; sirve como caso práctico para investigar cómo afecta la multimodalidad de las demostraciones en políticas de difusión.
- Prototipado de tareas de dos fases (coger herramienta y manipular objeto blando) en entornos simulados antes de entrenar modelos con mayor cantidad de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye únicamente tasas de éxito de una prueba preliminar en simulación:

| Checkpoint | Prueba | Resultado |
|---|---|---|
| 80.000 pasos | 6 espátulas, 1 episodio cada una | Espátula recogida en 3 de 6 episodios; pan extraído en 0 de 6 |
| 100.000 pasos | Prueba de mayor tamaño en curso | No disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación. El repositorio pesa 11,0 GB e incluye los pesos completos y los checkpoints de 10k a 90k; los pesos del modelo tienen 274.233.800 parámetros.
- GPU recomendadas: no indicadas. Por tamaño de parámetros, una GPU con al menos 12 GB de VRAM podría cargar los pesos en precisión FP16; debe verificarse empíricamente.
- Si cabe en GPU de consumo: no confirmado por el autor; por el volumen de pesos, tarjetas de consumo de gama alta (RTX 4090, RTX 3090) son candidatas razonables, pero no hay mesures publicadas.
- Opciones de despliegue: librería LeRobot con los módulos PreTrainedConfig, get_policy_class y make_pre_post_processors; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de política robótica).
- Latencia y throughput: no disponibles. La inferencia se realiza a 15 Hz en el controlador; con DDIM se configuran 10 pasos de muestreo frente a los 100 de DDPM.
- Requisitos de simulación: el entrenamiento se ejecutó en Isaac Sim 5.1; no se especifica el entorno de inferencia.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros modelos de políticas de difusión para tareas equivalentes (manipulación de espátulas con ROBOTIS FFW SG2) ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- El autor advierte explícitamente: "not ready for a real robot". No debe ejecutarse en hardware sin limitación de velocidad y comprobaciones de colisión.
- Con el retardo del robot de 0,6 s, los comandos articulares alcanzaron 1,8 a 14,5 rad/s, mientras que las demostraciones se mantienen cerca de 2 rad/s; la mano golpeó la mesa en ocasiones.
- En la prueba preliminar con el checkpoint de 80k, la tasa de éxito de extracción del pan fue 0 de 6 episodios.
- Las entradas de cabeza, elevador y odometría deben fijarse a las constantes de entrenamiento (cabeza 0,7563 y 0,0077 rad, elevador -0,0852 m, odometría 0). Con valores medidos reales, el error articular en demostraciones de entrenamiento sube de 2 a 13 grados.
- Punto débil conocido: en la fase de transporte de la espátula al cuenco, donde las demostraciones muestran posturas de brazo muy distintas para casi la misma escena, el error de predicción llega a 13 grados (checkpoint de 80k), frente a 1-4 grados en el resto del movimiento.
- Licencia no disponible: no puede confirmarse el uso comercial ni la redistribución.
- Entrenado solo en simulación; no hay validación publicada en robot real.
- Solo se ha entrenado con el brazo izquierdo y sin usar el brazo derecho; la pinza no debe tocar el pan en la tarea.
- El repositorio no incluye estado del optimizador, solo pesos y pre/post-procesadores.

## Enlaces

- Hugging Face: https://huggingface.co/padiredd/dp-bread-spatula-70
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
