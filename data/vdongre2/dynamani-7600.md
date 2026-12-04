# vdongre2/dynamani-7600

## Resumen

DynaMani-7600 es un modelo de política robótica (world-action model) desarrollado por el usuario vdongre2, resultado del ajuste fino del modelo base nvidia/Cosmos-Predict2-2B-Video2World sobre el conjunto de demostraciones DynaMani Base-Object. El modelo resuelve una tarea concreta de manipulación robótica: un brazo PiperX que recoge productos de una cinta transportadora en movimiento (a 0,1, 0,3 y 0,5 m/s) y los deposita en un contenedor, usando cámaras RGB externa y de muñeca.

Se trata de un checkpoint final (paso 7.600 de 7.600) de un entrenamiento de ajuste fino, con 1,96 mil millones de parámetros en bf16. No es un modelo de lenguaje general: su salida son acciones motoras (chunks de 32 objetivos TCP absolutos a 60 Hz) condicionadas por observaciones visuales y una instrucción de lenguaje entre seis posibles. Su relevancia es acotada: es un artefacto de investigación reproducible sobre la librería cosmos-policy de NVIDIA, no un modelo listo para producción, ya que no se ha medido todavía ninguna tasa de éxito en bucle cerrado.

El interés técnico reside en su pipeline completo: estadísticas de normalización, embeddings T5 de las instrucciones y configuración de entrenamiento documentados, lo que permite reproducir o auditar el ajuste. La licencia es la NVIDIA Open Model License, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Cosmos Policy sobre Cosmos-Predict2-2B-Video2World (world-action model, difusión latente con slots tipo LIBERO) |
| Parámetros totales | 1,96B (bf16) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (usa solo el frame actual, sin historial de cámara) |
| Tipos de cuantización | no disponible (pesos consolidados en bf16, formato .pt) |
| Idiomas soportados | instrucciones en inglés (seis tareas fijas mediante embeddings T5-11B) |
| Licencia | NVIDIA Open Model License |
| Formato de pesos | .pt consolidado (net.*, bf16), con SHA256 y export.json |
| Entrada visual | RGB externa y de muñeca a 224×224 |
| Estado de entrada | 17D (6 articulaciones de brazo, 2 de pinza, TCP xyz, rotación6d) |
| Salida de acciones | chunk de 32 objetivos TCP absolutos a 60 Hz (0,533 s), 10D |
| Tamaño del repo | 3,9 GB |

## Arquitectura y entrenamiento

El modelo parte de Cosmos-Predict2-2B-Video2World, un modelo generativo de vídeo de NVIDIA, y se adapta mediante la librería cosmos-policy a la predicción de acciones. La disposición latente sigue el esquema LIBERO de 9 slots (blank, proprio, wrist, primary, action, future proprio, future wrist, future primary, value), con 4 duplicados por imagen. La política consume únicamente el frame actual de las cámaras externa y de muñeca, junto con el estado medido de 17 dimensiones, y produce un chunk de 32 objetivos TCP absolutos (xyz en metros en el marco base, rotación6d y objetivo de pinza con signo).

El entrenamiento se realizó sobre DynaMani Base-Object v1: 900 demostraciones (6 productos × 50 fuentes de escena × 3 velocidades de cinta), 609.641 filas a 60 Hz y 305.039 capturas pareadas a 30 Hz, todas usadas para entrenamiento. Se ejecutó con el código nvlabs/cosmos-policy en el commit 18a2acc, sobre 4 GPU A40 con FSDP, batch efectivo de 192 (12 por GPU × 4 GPU × 4 pasos de acumulación), 7.600 pasos (unas 4,8 épocas) y aproximadamente 47 horas-GPU. El learning rate tuvo un pico de 1e-4, warmup de 300 pasos, decaimiento lineal hasta 0,3× en el paso 6.000 y después constante a 0,06×. La pérdida de entrenamiento final (pasos 7.200–7.600) fue de ≈0,054 total y L1 de acción de ≈0,0143 en unidades normalizadas, frente a ≈0,055 en los pasos 400–800. No se usa EMA ni se incluye estado del optimizador. Los embeddings T5-11B de las seis instrucciones se distribuyen como pickle y JSON.

## Capacidades

- Generación de acciones robóticas de manipulación: chunks de 32 objetivos TCP absolutos a 60 Hz para un brazo PiperX.
- Percepción visual multimodal: procesa simultáneamente cámara externa y de muñeca a 224×224.
- Condicionamiento por lenguaje: selecciona entre seis instrucciones de tarea predefinidas mediante embeddings T5-11B.
- Integración de propiocepción: consume estado medido de 17 dimensiones (articulaciones, pinza, pose del TCP).
- Predicción de valores y estados futuros: la disposición latente incluye slots de future proprio, future wrist, future primary y value.
- No soporta tool calling, function calling, agentes multi-paso, ni generación de texto libre.

## Casos de uso

- Recogida en cinta transportadora: el modelo está entrenado específicamente para recoger productos de una cinta en movimiento a tres velocidades y depositarlos en un contenedor, usando las cámaras externa y de muñeca para localizar el producto.
- Investigación en world-action models: sirve como referencia reproducible de cómo adaptar Cosmos-Predict2 a políticas de manipulación, con configuración, estadísticas y embeddings publicados.
- Evaluación de generalización a velocidad de cinta: permite estudiar el comportamiento del modelo en las tres velocidades de entrenamiento (0,1, 0,3 y 0,5 m/s) en un entorno controlado.
- Base para ajuste fino adicional: al ser un checkpoint consolidado compatible con cosmos-policy, puede usarse como punto de partida para nuevas tareas de manipulación.
- Auditoría de pipelines de entrenamiento robótico: los ficheros de checksum, export.json y base_weight_check.json permiten verificar la integridad y el origen del entrenamiento.
- Prototipado de servidores de política remota: el contrato remote-policy-v2 de DynaMani exige deltas relativos de 7D, por lo que el modelo sirve para implementar y validar la conversión de endpoints absolutos a deltas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no se ha medido ninguna tasa de éxito en bucle cerrado y que la única señal de calidad es la pérdida de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 1,96B parámetros en bf16, los pesos ocupan aproximadamente 3,9 GB, más overhead de activaciones y del codificador T5-11B para los embeddings.
- GPU recomendadas: el entrenamiento usó 4× A40; para inferencia se requiere una GPU con suficiente VRAM para el modelo base Cosmos-Predict2-2B, sin cifra oficial publicada.
- ¿Cabe en GPU de consumo? No confirmado; el tamaño de pesos (≈3,9 GB en bf16) sugiere que podría caber en GPUs de consumo con 8–12 GB o más, pero no hay datos oficiales de consumo de VRAM en inferencia.
- Opciones de despliegue: librería cosmos-policy (carga mediante checkpoint.load_path) y servidor de política remota compatible con el contrato remote-policy-v2 de DynaMani. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DynaMani-7600 | 1,96B | frame actual (sin historial) | Manipulación PiperX en cinta | NVIDIA Open Model License | Hugging Face (0 descargas) |
| nvidia/Cosmos-Predict2-2B-Video2World | 2B | no disponible | Generación de vídeo mundo-acción | NVIDIA Open Model License | Hugging Face (oficial) |
| vdongre2/dynamani-3800 | no disponible | frame actual | Manipulación PiperX en cinta | NVIDIA Open Model License | Hugging Face (checkpoint intermedio) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- No se ha medido tasa de éxito en bucle cerrado; la única señal de calidad es la pérdida de entrenamiento, por lo que no hay evidencia de rendimiento real en producción.
- El modelo está entrenado para una tarea y un robot concretos (PiperX, seis productos, tres velocidades de cinta); no generaliza a otras tareas sin ajuste fino.
- Solo usa el frame actual de cámara, sin historial temporal, lo que puede limitar la robustez ante oclusiones o movimientos rápidos.
- El contrato remote-policy-v2 de DynaMani espera deltas relativos de 7D, mientras que el modelo emite endpoints absolutos de 10D; el servidor de política debe realizar la conversión, lo que introduce un punto de fallo.
- Los embeddings T5 se distribuyen como pickle; solo deben cargarse desde fuentes de confianza.
- La licencia NVIDIA Open Model License impone condiciones para uso comercial; conviene revisar sus términos antes de cualquier despliegue.
- Riesgo de alucinación o acciones inválidas no evaluado; sin benchmarks no puede descartarse un comportamiento errático fuera de la distribución de entrenamiento.
- Sesgos conocidos: no documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vdongre2/dynamani-7600
- Checkpoint intermedio: https://huggingface.co/vdongre2/dynamani-3800
- Modelo base: https://huggingface.co/nvidia/Cosmos-Predict2-2B-Video2World
- Repositorio de código: https://github.com/NVlabs/cosmos-policy
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
