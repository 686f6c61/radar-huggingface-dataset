# qualiadev/robodojo-insert-tubes-pi05-subtask-h32

## Resumen

robodojo-insert-tubes-pi05-subtask-h32 es un ajuste fino (fine-tune) del modelo base lerobot/pi05_base, desarrollado por qualiadev, orientado a robótica de manipulación en simulador. Se trata de una política visión-lenguaje-acción (VLA) jerárquica que, dada una instrucción en lenguaje natural y las observaciones de tres cámaras, genera primero el subtask actual y después una secuencia de acciones en espacio de articulaciones. El modelo está especializado en una única tarea del simulador RoboDojo: insertar tres tubos en un soporte (insert_tubes) con un robot dual ARX X5.

El modelo parte de la arquitectura pi0.5, que combina un backbone Gemma 2B con un módulo de acción Gemma 300M en bfloat16. La innovación principal del ajuste es su naturaleza jerárquica: el modelo predice el subtask en curso y, condicionado a él, emite un chunk de 32 acciones a 25 Hz (1,28 s de horizonte). Las acciones se representan como deltas en espacio de articulaciones respecto al estado actual, con las pinzas en valores absolutos.

Es relevante ahora porque forma parte del ecosistema RoboDojo, un banco de pruebas para políticas de investigación en robótica, y porque ilustra el flujo completo de entrenamiento y servicio con openpi (conversión JAX a PyTorch incluida). No obstante, es un checkpoint puramente de simulación, entrenado con 100 demostraciones expertas, sin evaluación publicada y no apto para hardware real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi05 (Gemma 2B + Gemma 300M, bfloat16), VLA jerárquica con flow matching |
| Parametros totales | no disponible (compuesto por Gemma 2B y Gemma 300M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 200 tokens máximos de entrada |
| Tipos de cuantizacion | no disponible (pesos en bfloat16) |
| Idiomas soportados | no disponible (prompts en inglés) |
| Licencia | other |
| Formato de pesos | safetensors (PyTorch en `pytorch/`) y JAX (`params/`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura pi0.5, un VLA que acopla un modelo de lenguaje Gemma 2B con un experto de acción Gemma 300M. La variante aquí ajustada es jerárquica: primero genera el subtask actual en texto y después produce las acciones condicionadas a ese subtask. Las pérdidas de entrenamiento combinan flow matching (peso 1,0) y subtask (peso 0,15), con FAST desactivado (0,0). La entrada de estado es discreta y la longitud máxima de token es de 200.

El ajuste fino se realizó sobre el dataset qualiadev/robodojo-insert-tubes (formato LeRobot v2.1), con 100 episodios expertos y 32.139 frames capturados en Isaac Sim con un robot dual ARX X5. Se entrenaron 10.000 pasos con batch 32, equivalentes a 10 épocas, partiendo de la receta de robot real `ml-391-smallbox-subtask-h32-a100`. El checkpoint final es el paso 9999. Las acciones se modelan como deltas de 12 dimensiones respecto al estado actual (máscara de delta `11111101111110`), con las dos pinzas como objetivos absolutos; el servidor reconstruye los objetivos absolutos sumando el estado a cada delta.

## Capacidades

- Generación jerárquica de subtask y acciones: predice el subtask en curso antes de emitir el chunk de acciones.
- Control de robot bimanual en espacio de articulaciones: 14 dimensiones de estado y acción (6 articulaciones por brazo más pinza).
- Percepción multimodal con tres cámaras: cámara de contexto/cabeza y dos cámaras de muñeca.
- Generación de chunks de acción de 32 pasos a 25 Hz (1,28 s de horizonte).
- Condicionamiento por prompt en lenguaje natural: acepta únicamente el prompt de entrenamiento («Insert the three tubes into the rack one by one.»); el servidor rechaza cualquier otro.
- Integración con openpi: servidor de política que lee todos los metadatos de entrenamiento desde `checkpoint.json`.

## Casos de uso

- Evaluación de políticas de investigación en RoboDojo: sirve como referencia base para comparar políticas q-research en la tarea insert_tubes dentro del simulador, con métricas reproducibles sobre el mismo entorno y robot.
- Benchmarking de arquitecturas VLA jerárquicas: permite medir el impacto de predecir el subtask antes de las acciones frente a políticas planas, usando la misma receta de entrenamiento.
- Pruebas de representación de acciones en espacio de articulaciones: útil para estudiar el efecto de deltas frente a posiciones absolutas en tareas de inserción fina con dos brazos.
- Validación de pipelines de conversión JAX a PyTorch: el repo incluye ambos formatos, lo que permite verificar el flujo de conversión de openpi y el servicio con `start_policy_server.sh`.
- Estudio de sensibilidad a prompts: al aceptar un único prompt, sirve para analizar cómo se comporta el modelo ante instrucciones fuera de distribución (el servidor las rechaza).
- Desarrollo de entornos de simulación a real (sim2real): aunque no se debe desplegar en hardware, el checkpoint puede usarse como punto de partida para experimentos de transferencia en simulación con variaciones de dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente «Evaluation: Not evaluated» y el directorio `eval/` solo contendría resultados cuando se evalúe.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; al combinar Gemma 2B y Gemma 300M en bfloat16, se estima un rango de 6-10 GB para los pesos, más overhead de activaciones y servidor.
- GPU recomendadas: no especificadas por el autor; por tamaño, una GPU con al menos 16 GB (RTX 4090, A100, H100) es un punto de partida razonable, aunque no está confirmado.
- Cabe en GPU de consumo: probablemente sí en tarjetas con 16 GB o más, pero no verificado por el autor.
- Opciones de despliegue: servidor de política de openpi (`start_policy_server.sh`) con pesos PyTorch; también hay pesos JAX en `params/`.
- Latencia y throughput: no disponibles; el control opera a 25 Hz, pero no se publican tiempos de inferencia medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| robodojo-insert-tubes-pi05-subtask-h32 | Gemma 2B + 300M | 200 tokens | insert_tubes en RoboDojo (dual ARX X5) | other | Hugging Face |
| lerobot/pi05_base | Gemma 2B + 300M | no disponible | VLA generalista base | no disponible | Hugging Face |
| Otras políticas RoboDojo | no disponible | no disponible | mismas tareas del simulador | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Solo simulación: entrenado y pensado exclusivamente para el simulador RoboDojo; no se ha probado en ningún robot real y el autor advierte explícitamente de no desplegarlo en hardware.
- Tarea única: especializado en insert_tubes; no generaliza a otras tareas ni entornos.
- Dataset pequeño: 100 demostraciones expertas, lo que limita la robustez ante variaciones.
- Prompt único: el servidor rechaza cualquier prompt distinto del de entrenamiento, lo que restringe su uso a esa instrucción exacta.
- Sin evaluación: no hay resultados de benchmarks publicados, por lo que se desconoce su tasa de éxito real.
- Licencia «other»: no se especifican los términos exactos; es necesario consultar al autor antes de cualquier uso comercial.
- Riesgo de alucinación en el subtask: al generar texto de subtask, podría producir etiquetas inconsistentes con la tarea, aunque el impacto en simulación es limitado.
- Idiomas: no se declaran idiomas soportados; los prompts están en inglés.
- Tamaño del repo: 121,2 GB, lo que implica requisitos de almacenamiento y descarga considerables.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qualiadev/robodojo-insert-tubes-pi05-subtask-h32
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset: https://huggingface.co/datasets/qualiadev/robodojo-insert-tubes/tree/6a3caf80a13900442dc0380d567eb427159fa865
- Repositorio openpi (referenciado en la model card, sin URL explícita): no disponible
- Paper de pi0.5: no disponible en la información proporcionada
- Demo o blog del autor: no disponible
