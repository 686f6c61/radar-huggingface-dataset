# npow/pi05-yam-red-cap-full-7500

## Resumen

pi05-yam-red-cap-full-7500 es un checkpoint de política robótica vision-language-action (VLA) obtenido mediante fine-tuning completo del modelo base pi0.5 de Physical Intelligence, adaptado por el usuario npow a una tarea concreta de manipulación con un brazo YAM/GELLO. El modelo resuelve una única tarea de sobremesa: coger un tapón rojo y colocarlo en una caja negra. No es un modelo de propósito general, sino una política especializada entrenada con 100 demostraciones teleoperadas.

El checkpoint se distribuye en formato OpenPI JAX/Orbax, no en Transformers, y corresponde al paso 7.500 de entrenamiento. La interfaz expone tres vistas RGB (cámara central, muñeca izquierda y muñeca derecha) y un vector de estado/acción de 7 dimensiones físicas (6 articulaciones del brazo más pinza), que OpenPI rellena hasta 32 dimensiones internas. La salida es un chunk de acciones de 15×7, equivalente a un segundo a 15 Hz.

Su relevancia es doble: por un lado, demuestra el flujo completo de fine-tuning de pi0.5 sobre un robot de bajo coste con un dataset público pequeño; por otro, sirve como referencia reproducible para quien quiera adaptar un VLA a una tarea propia. La licencia Apache 2.0 facilita su reutilización, aunque su valor práctico está limitado al setup exacto de entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en pi0.5; checkpoint JAX/Orbax de OpenPI |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (la entrada es observación visual + estado, no texto libre) |
| Tipos de cuantización | no disponible (checkpoint JAX/Orbax; no se documentan variantes GGUF ni int8) |
| Idiomas soportados | no disponible (prompt de tarea fijo en inglés: "pick up the red cap and place it in the black box") |
| Licencia | Apache 2.0 |
| Formato de pesos | JAX/Orbax (OpenPI); no compatible con `AutoModel.from_pretrained` |
| Dimensiones de estado/acción | 7 físicas (6 articulaciones + pinza), rellenadas a 32 por OpenPI |
| Chunk de acciones | 15 × 7 (1 segundo a 15 Hz) |
| Cámaras | 3 RGB: middle → base_0_rgb, left → left_wrist_0_rgb, right → right_wrist_0_rgb |
| Convención de pinza | 0 = cerrada, 1 = abierta (YAM/Servo nativo; se invierte internamente para pi0.5) |
| Tamaño del repo | 12,4 GB |

## Arquitectura y entrenamiento

El modelo parte del checkpoint base oficial `gs://openpi-assets/checkpoints/pi05_base/params` y se somete a fine-tuning completo, sin LoRA ni pesos congelados, durante 7.500 pasos. La configuración es `Pi0Config(pi05=True, action_dim=32, action_horizon=15)`, con batch size 32, learning rate con decaimiento coseno (500 pasos de warm-up, pico 2,5e-5, final 2,5e-6 a 10.000 pasos), EMA desactivado y semilla 42. La inicialización es exclusivamente el pi0.5 base.

Los datos provienen del dataset público `npow/yam-gello-red-cap-100`, con 100 demostraciones y tres streams de cámara sincronizados. El convertidor remuestrea las marcas temporales a 15 Hz, selecciona las dimensiones del brazo izquierdo activo y aplica un split determinista: 90 episodios (17.564 frames) para entrenamiento y 10 episodios (1.993 frames) retenidos, con IDs 6, 16, 26, 36, 46, 56, 66, 76, 86 y 96. Las estadísticas de normalización del split de entrenamiento se incluyen en `assets/`.

Un detalle técnico relevante es el tratamiento de la pinza: la transformación YAM invierte el canal de la pinza a la convención de pi0.5 antes de la normalización y lo revierte a la salida. Los canales articulares 0–5 se entrenan como deltas, mientras que el canal de la pinza permanece absoluto. La interfaz de 7 dimensiones es neutra respecto al lado: el binding de despliegue decide si controla el brazo izquierdo o derecho, y el brazo inactivo debe quedar sujeto por el controlador del robot.

## Capacidades

- Generación de acciones de manipulación para una tarea concreta de pick-and-place sobre una mesa.
- Percepción visual multimodal con tres vistas RGB simultáneas (cámara base y dos cámaras de muñeca).
- Control de brazo de 6 articulaciones más pinza mediante chunks de 15 pasos a 15 Hz.
- Seguimiento de una instrucción de tarea fija en inglés, integrada en el prompt de entrenamiento.
- Interfaz side-neutral: el mismo checkpoint puede asignarse al brazo izquierdo o derecho según el binding de despliegue.
- No soporta tool calling, function calling, razonamiento multi-paso ni agentes; no es un modelo de lenguaje.
- No se documentan capacidades multilingües, modo thinking, audio ni visión general fuera de las cámaras del robot.

## Casos de uso

- Reproducción de la tarea de referencia: ejecutar el pick-and-place del tapón rojo en una celda YAM/GELLO con la misma disposición de cámaras y convenciones de estado, usando `servo model inspect hf://npow/pi05-yam-red-cap-full-7500` para inspeccionar el checkpoint antes del despliegue.
- Base para fine-tuning de tareas similares: el pipeline del branch `feat/yam-redcap-finetune` permite sustituir el dataset por demostraciones propias y reentrenar con la misma configuración, lo que reduce el coste de arranque frente a partir de pi0.5 desde cero.
- Validación de infraestructura OpenPI: sirve como caso de prueba end-to-end para verificar que el stack JAX/Orbax, el servidor de políticas y el cliente robótico funcionan antes de invertir en un dataset mayor.
- Investigación en VLA con pocos datos: con solo 90 episodios de entrenamiento, es un punto de partida para estudiar generalización, sobreajuste y sensibilidad a la cámara en políticas de manipulación.
- Docencia y prototipado en robótica de bajo coste: un brazo YAM/GELLO con tres cámaras y este checkpoint permite montar una demo funcional de imitación visual-motora sin entrenar desde cero.
- Benchmark interno de latencia y throughput: al ser un chunk de 15×7 a 15 Hz, permite medir si el pipeline de inferencia cumple el ciclo de control antes de escalar a tareas más complejas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de éxito, error de posición ni comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- VRAM estimada: no disponible. El repo ocupa 12,4 GB, lo que da una cota inferior del espacio en disco; el consumo en inferencia depende del tamaño real de pi0.5, que no se documenta.
- GPU recomendadas: no disponible. Al ser un checkpoint JAX/Orbax, se espera compatibilidad con GPUs NVIDIA con CUDA y con TPU, pero no se especifican modelos concretos.
- GPU de consumo: no confirmado. No hay datos que permitan afirmar que quepa en una RTX 4090 u otra GPU consumer.
- Despliegue: stack OpenPI (JAX/Orbax) con el comando `servo model inspect`; no es compatible con vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje en formato Transformers/GGUF.
- Latencia y throughput: no disponibles. El requisito funcional es sostener 15 Hz de control, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05-yam-red-cap-full-7500 | VLA especializado (fine-tune de pi0.5) | no disponible | no disponible | Apache 2.0 | Hugging Face (npow) |
| pi0.5 base (Physical Intelligence) | VLA generalista | no disponible | no disponible | no disponible en la información | Checkpoint oficial OpenPI |
| Otras políticas VLA open source (p. ej. OpenVLA, RT-2) | VLA generalistas | no disponible en la información | no disponible | no disponible | no disponible |

No se dispone de datos cuantitativos para comparar rendimiento entre estas alternativas. La diferencia principal es de alcance: este checkpoint está especializado en una tarea y un setup, mientras que pi0.5 base y los VLA generalistas buscan cubrir múltiples tareas y morfologías.

## Limitaciones y advertencias

- Especialización extrema: una sola tarea, un solo robot, una sola disposición de cámaras y 100 demostraciones. No debe tratarse como política de manipulación general.
- Sensibilidad al setup: el orden y rol de las cámaras, el orden del estado, la tasa de acciones, las estadísticas de normalización y la semántica de la pinza deben coincidir exactamente con el entrenamiento.
- Riesgo de sobreajuste: con 90 episodios de entrenamiento y fine-tuning completo, la generalización a nuevas posiciones, iluminación u objetos es incierta y no se ha medido.
- Seguridad: el modelo no es un controlador de seguridad. La ejecución requiere límites independientes de articulación, velocidad y espacio de trabajo, comportamiento de timeout-to-hold, controlador de sujeción del brazo inactivo, primeras pruebas a velocidad reducida y una parada de emergencia accesible.
- Sesgos: no se documentan análisis de sesgo; al operar sobre imágenes de un entorno controlado, el riesgo principal es la dependencia de la apariencia visual del tapón y la caja.
- Alucinación: en el contexto de una política de acciones, se traduce en movimientos erróneos o inseguros ante observaciones fuera de distribución.
- Idioma: el prompt de tarea está fijado en inglés; no hay soporte multilingüe documentado.
- Licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías y el modelo base pi0.5 puede tener condiciones propias que conviene verificar.
- Formato: al no ser un checkpoint Transformers, no se puede cargar con `AutoModel.from_pretrained`; requiere el stack OpenPI.

## Enlaces

- Hugging Face: https://huggingface.co/npow/pi05-yam-red-cap-full-7500
- Dataset de entrenamiento: https://huggingface.co/datasets/npow/yam-gello-red-cap-100
- Repositorio OpenPI con la rama de fine-tuning: https://github.com/npow/openpi/tree/feat/yam-redcap-finetune
- Ejemplo YAM en la rama de entrenamiento: https://github.com/npow/openpi/tree/feat/yam-redcap-finetune/examples/yam
