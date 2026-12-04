# pummmmpkin/pir2-dexjoco

## Resumen

piR2 on DexJoCo Microwave es un conjunto de dos políticas robóticas obtenidas mediante ajuste fino supervisado del modelo fundacional NVIDIA GR00T-N1.7-3B. Lo publica el usuario pummmmpkin y está orientado a la tarea simulada `bimanual_microwave_cook` del entorno DexJoCo. Cada política se distribuye como un checkpoint independiente (paso final 2520 tras 20 épocas) de aproximadamente 6,91 GB, lo que da un total de 13,8 GB en el repositorio.

El modelo resuelve el problema de control visuomotor bimanual guiado por lenguaje en un escenario concreto de manipulación (cocinar en un microondas con dos brazos). La diferencia entre las dos variantes está en la interfaz de instrucciones: la versión `baseline` recibe una única instrucción de tarea durante todo el episodio, mientras que `task-stage` recibe la instrucción completa más las instrucciones actuales de cada mano, con avance por etapas durante el entrenamiento.

Es relevante ahora porque demuestra el flujo de trabajo de especialización de un modelo fundacional de robótica de 3B parámetros sobre un simulador concreto, con instrucciones de descarga y un repositorio de integración público. La información disponible no detalla la arquitectura interna más allá de su base GR00T-N1.7-3B ni las características del dataset de ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo fundacional de robótica NVIDIA GR00T-N1.7-3B (detalle interno no disponible) |
| Parametros totales | 3B (heredados del modelo base; no se especifica el recuento exacto del checkpoint ajustado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se distribuyen pesos en safetensors sin cuantizar) |
| Idiomas soportados | no disponible; la entrada de lenguaje son instrucciones de tarea en el entorno simulado |
| Licencia | nvidia-open-model-license (etiquetada como `other` en Hugging Face) |
| Formato de pesos | safetensors (dos shards por política, más índice, configuración y processor) |

## Arquitectura y entrenamiento

El modelo parte de NVIDIA GR00T-N1.7-3B, un modelo fundacional de robótica de 3B parámetros desarrollado por NVIDIA. La información disponible no describe la arquitectura interna (transformer, MoE u otra), por lo que no se puede detallar su diseño. El ajuste fino se realizó sobre la tarea simulada `bimanual_microwave_cook` de DexJoCo, con dos variantes de entrada de lenguaje: una instrucción única de tarea (`baseline`) y una instrucción completa más instrucciones por mano con avance de etapa (`task-stage`).

El entrenamiento consistió en 20 épocas hasta el paso 2520, tomando ese checkpoint final como versión publicada. No se especifican el número de tokens, la composición del dataset, ni si hubo RLHF o DPO. El modelo depende de un processor que puede requerir acceso a NVIDIA Cosmos-Reason2-2B, lo que sugiere un componente de razonamiento visual en el pipeline de inferencia.

## Capacidades

- Control visuomotor bimanual en simulación para la tarea `bimanual_microwave_cook`.
- Seguimiento de instrucciones de tarea en lenguaje natural, con dos modos: instrucción única o instrucciones por etapa y por mano.
- Ejecución de políticas de acción continua a partir de observaciones visuales y de estado del entorno simulado.
- Integración con el repositorio piR2 DexJoCo para su uso como checkpoint en el pipeline de evaluación.
- Dependencia de un processor que puede requerir Cosmos-Reason2-2B para el procesamiento de entrada.
- No se documentan capacidades de tool calling, agentes multi-paso, generación de texto general ni multilingüismo.

## Casos de uso

- Evaluación de políticas bimanuales en simulación: usar el checkpoint como referencia para medir el éxito en `bimanual_microwave_cook` dentro de DexJoCo y comparar variantes de instrucción.
- Investigación en condicionamiento por lenguaje: comparar `baseline` frente a `task-stage` para estudiar cómo afecta la granularidad de las instrucciones al rendimiento de la política.
- Reproducción de experimentos de ajuste fino: servir como punto de partida para replicar el entrenamiento sobre GR00T-N1.7-3B con 20 épocas y 2520 pasos.
- Desarrollo de pipelines de integración: usar el repositorio piR2 DexJoCo como plantilla para conectar checkpoints de GR00T con entornos simulados.
- Benchmarking interno de modelos fundacionales de robótica: emplear las dos variantes como línea base al evaluar otras políticas sobre la misma tarea.
- Formación y docencia: ilustrar el flujo completo de especialización de un modelo de 3B parámetros en una tarea de manipulación concreta, incluyendo la gestión de dependencias como Cosmos-Reason2-2B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con pesos en safetensors de aproximadamente 6,91 GB por política, se requiere al menos esa cantidad de memoria más el overhead del processor y del entorno de simulación.
- GPU recomendadas: no especificadas; por el tamaño del modelo base (3B) y el peso del checkpoint, se necesitan GPUs con suficiente memoria, sin datos concretos sobre modelos recomendados.
- ¿Cabe en GPU de consumo? No confirmado; dependería de la memoria disponible y de las dependencias adicionales del pipeline (Cosmos-Reason2-2B).
- Opciones de despliegue: integración mediante el repositorio piR2 DexJoCo; no se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| piR2 on DexJoCo Microwave (este) | 3B (base) | no disponible | `bimanual_microwave_cook` en DexJoCo | nvidia-open-model-license | Hugging Face, 0 descargas |
| NVIDIA GR00T-N1.7-3B | 3B | no disponible | Modelo fundacional de robótica | nvidia-open-model-license | Hugging Face (modelo base) |
| NVIDIA Cosmos-Reason2-2B | 2B | no disponible | Razonamiento visual (dependencia del processor) | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en la tarea simulada `bimanual_microwave_cook`; no se ha validado en entornos reales ni en otras tareas.
- No hay información sobre sesgos, alucinación o comportamiento fuera de distribución en el entorno simulado.
- La licencia `nvidia-open-model-license` impone condiciones que deben revisarse antes de cualquier uso comercial; el repositorio incluye los archivos LICENSE y NOTICE.
- El processor puede requerir acceso a Cosmos-Reason2-2B, lo que añade una dependencia externa y posibles restricciones adicionales.
- El repositorio registra 0 descargas y 0 likes, sin evidencia de validación por parte de la comunidad.
- No se documentan idiomas soportados ni limitaciones de contexto; la entrada de lenguaje se limita a las instrucciones de la tarea.
- La variante `task-stage` exige proporcionar en inferencia las instrucciones actuales de cada mano; un uso incorrecto de la interfaz puede degradar el rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pummmmpkin/pir2-dexjoco
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Dependencia del processor: https://huggingface.co/nvidia/Cosmos-Reason2-2B
- Repositorio de integración piR2 DexJoCo: https://github.com/hyhalexis/16831_project/tree/pir2-dexjoco/dexjoco
