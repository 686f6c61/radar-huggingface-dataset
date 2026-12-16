# woozziam/da3_depth_distilation_r1lite_261123

## Resumen

DA3 Depth Distillation, R1 Lite FoldHoodie es un conjunto de tres checkpoints de vision-language-action (VLA) obtenidos mediante fine-tuning del modelo base NVIDIA GR00T-N1.7-3B sobre datos de manipulación robótica del robot Galaxea R1 Lite en una tarea de plegado de sudadera. El autor, woozziam, publica los tres modelos en un único repositorio de 27,8 GB con el pipeline `robotics` y la etiqueta `vla`.

Los tres checkpoints difieren únicamente en qué parte del backbone se descongela durante el entrenamiento y en la presencia o no de una pérdida auxiliar de profundidad: `frozen/` entrena solo el Action Expert, `llm4/` entrena el Action Expert más las cuatro capas superiores del LLM (capas 12 a 15) y `llm4_depth/` añade una cabeza MLP que predice un mapa de profundidad normalizado a partir de los tokens de imagen de la cámara de cabeza. El Vision Encoder y las doce capas inferiores del LLM permanecen congelados en los tres casos.

El interés del repositorio es metodológico: compara de forma controlada el efecto de descongelar capas altas del LLM y de añadir supervisión auxiliar de profundidad en una tarea de manipulación concreta, con datos de entrenamiento y curvas de pérdida publicados. No obstante, el autor advierte explícitamente de que no hay conjunto de evaluación separado ni validación en robot real, por lo que no existe evidencia publicada de que alguno de los tres checkpoints sea superior a los demás.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-language-action) basada en GR00T N1.7, con backbone LLM Cosmos-Reason2-2B y Action Expert de flow matching |
| Parametros totales | no disponible (el modelo base se denomina GR00T-N1.7-3B, sin desglose publicado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF, AWQ ni GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | no disponible en el repositorio; el modelo base NVIDIA GR00T-N1.7-3B y el backbone Cosmos-Reason2-2B tienen sus propias condiciones, y las etiquetas de profundidad se generaron con DA3-GIANT-1.1, bajo CC BY-NC 4.0 |
| Formato de pesos | safetensors (`model-0000N-of-00003.safetensors` + `model.safetensors.index.json`) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GR00T N1.7: un backbone de razonamiento visual-lingüístico (Cosmos-Reason2-2B) que procesa las observaciones de cámara y la instrucción, y un Action Expert que genera acciones mediante flow matching. La observación incluye tres cámaras (`head_rgb`, `left_wrist_rgb`, `right_wrist_rgb`); el estado se define por las articulaciones de ambos brazos y los grippers, y la acción por el cambio relativo de las articulaciones de brazo más el valor absoluto de los grippers, en chunks de 32 pasos. El embodiment tag utilizado es `NEW_EMBODIMENT`.

El entrenamiento emplea el dataset `260413_r1lite_gr00t`: 50 episodios, 72.474 fotogramas a 31 fps, todos de la misma tarea de plegado de sudadera. Se entrenó durante 30.000 pasos con batch 32, learning rate 1e-4 (1e-5 para el backbone) y schedule coseno. La única pérdida activa es la de flow matching (`single_step_loss`); las pérdidas de consistencia de trayectoria, rollout y suavizado de velocidad se desactivaron. En `llm4_depth`, una MLP auxiliar predice un valor por token de imagen de la cámara de cabeza, supervisado contra etiquetas generadas con DA3-GIANT-1.1 a partir del par de cámaras de cabeza; la etiqueta es `1 - Z / Z_fondo`, de modo que mesa y pared valen 0 y los objetos sobre la mesa toman su altura normalizada por la altura de cámara. La cabeza auxiliar solo se usa en entrenamiento y sus pesos (`depth_aux_head.*`) no afectan a la inferencia.

Las pérdidas medias publicadas (promedio de `single_step_loss` sobre datos de entrenamiento) son: en el tramo 8.000-10.000, 0,0261 (`frozen`), 0,0242 (`llm4`) y 0,0241 (`llm4_depth`); en 18.000-20.000, 0,0141, 0,0127 y 0,0127; y en 28.000-30.000, 0,0082, 0,0073 y 0,0072. Son valores sobre entrenamiento, sin episodios reservados.

## Capacidades

- Generación de acciones robóticas de manipulación bimanual (articulaciones de brazo y grippers) a partir de observaciones RGB de tres cámaras y estado articular.
- Política VLA condicionada por instrucción en lenguaje natural, heredada del backbone Cosmos-Reason2-2B.
- Planificación de trayectorias en chunks de 32 pasos mediante flow matching.
- Predicción auxiliar de profundidad normalizada durante el entrenamiento en la variante `llm4_depth` (no disponible en inferencia).
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible para este fine-tuning; es una política de control, no un asistente conversacional.
- Capacidades multilingües: no disponible; la model card está en coreano y no documenta cobertura de idiomas.
- Modo thinking, visión general, audio: no disponible.

## Casos de uso

- Plegado de ropa en laboratorio: el modelo está entrenado específicamente para la tarea de plegar una sudadera con el robot Galaxea R1 Lite, por lo que su uso directo es reproducir esa tarea en el mismo montaje y con la misma configuración de cámaras.
- Investigación en destilación de profundidad para VLA: `llm4_depth` permite estudiar si una señal auxiliar de profundidad generada con Depth Anything 3 mejora el aprendizaje de políticas de manipulación, comparándolo con `frozen` y `llm4` bajo condiciones idénticas.
- Estudio de congelación parcial de backbones: los tres checkpoints forman un ablation controlado sobre cuántas capas del LLM descongelar (0 frente a 4), útil para decidir estrategias de fine-tuning en robots con datos limitados.
- Punto de partida para fine-tuning posterior: el autor indica que los pesos pueden usarse como inicialización para nuevos entrenamientos, aunque no se incluyen estados de optimizador.
- Integración en pipelines GR00T: el modelo se carga con `Gr00tPolicy` indicando `embodiment_tag="NEW_EMBODIMENT"` y la ruta al checkpoint, y puede conectarse a un adaptador ROS basado en articulaciones.
- Evaluación de robustez a cambios de escena: como banco de pruebas para medir la degradación de la política cuando la sudadera o el entorno cambian respecto a las 50 demostraciones de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor proporciona únicamente la pérdida de flow matching sobre datos de entrenamiento en tres tramos de pasos:

| Modelo | 8.000-10.000 | 18.000-20.000 | 28.000-30.000 |
|---|---|---|---|
| `frozen` | 0,0261 | 0,0141 | 0,0082 |
| `llm4` | 0,0242 | 0,0127 | 0,0073 |
| `llm4_depth` | 0,0241 | 0,0127 | 0,0072 |

No hay episodios de validación reservados ni evaluación en robot, y el autor afirma que el orden real de rendimiento entre los tres modelos es desconocido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio completo ocupa 27,8 GB en safetensors (tres checkpoints de 3B), por lo que cada checkpoint individual ronda los 9 GB en precisión de entrenamiento; en fp16/bf16 se puede estimar un orden de 6-8 GB por checkpoint, aunque no está confirmado.
- GPU recomendadas: no disponible. El ejemplo de la model card usa `device="cuda:0"` sin especificar modelo de GPU.
- Cabe en GPU de consumo: no confirmado; por tamaño del backbone (3B) es plausible en tarjetas de 16-24 GB en bf16, pero no hay datos publicados.
- Opciones de despliegue: `gr00t.policy.gr00t_policy.Gr00tPolicy` con `embodiment_tag="NEW_EMBODIMENT"`; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a una política robótica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DA3 Depth Distillation R1 Lite FoldHoodie (este) | base 3B, sin desglose | no disponible | solo pérdida de entrenamiento | no disponible (etiquetas DA3-GIANT-1.1 bajo CC BY-NC 4.0) | Hugging Face, 0 descargas |
| NVIDIA GR00T-N1.7-3B | 3B | no disponible | no disponible en la información | condiciones de NVIDIA | modelo base público en Hugging Face |
| NVIDIA Cosmos-Reason2-2B | 2B | no disponible | no disponible en la información | condiciones de NVIDIA | backbone público en Hugging Face |
| Depth Anything 3 (DA3-GIANT-1.1) | no disponible | no disponible | no disponible en la información | CC BY-NC 4.0 | usado solo para generar etiquetas |

## Limitaciones y advertencias

- Los 50 episodios de entrenamiento corresponden a una única situación: la misma sudadera partiendo de posiciones casi idénticas. No se ha verificado el comportamiento ante cambios de posición o de escena.
- No existe conjunto de evaluación separado ni pruebas en robot real; las pérdidas publicadas son de entrenamiento y no permiten ordenar los tres checkpoints.
- El entrenamiento es de 30.000 pasos, mucho más corto que el entrenamiento original de aproximadamente 120.000 pasos.
- La inferencia debe usar el mismo preprocesado de imagen que el entrenamiento: imágenes 16:9 a 256×455 sin letterbox. Con versiones de GR00T que aplican letterbox cuadrado (por ejemplo, commit `65cc4a1` del 11 de junio de 2026), el error de articulación en episodios de entrenamiento sube de 0,46° a 1,02°. Es necesario el código con la opción `letter_box_transform` desactivada por defecto.
- Es un modelo basado en articulaciones: requiere un adaptador ROS de articulaciones, no de efector final.
- Es necesario tener acceso al backbone `nvidia/Cosmos-Reason2-2B`.
- La licencia del repositorio no está declarada; además, las etiquetas de profundidad se generaron con DA3-GIANT-1.1, bajo CC BY-NC 4.0, lo que puede restringir el uso comercial de `llm4_depth`.
- Los pesos de `depth_aux_head` permanecen en el checkpoint aunque no se usen en inferencia, lo que provoca un aviso al cargar con código que no define esa cabeza.
- No se incluyen estados de optimizador; para reanudar el entrenamiento hay que partir de los pesos como inicialización.
- Riesgo de alucinación y sesgos: no evaluados ni documentados para este modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/woozziam/da3_depth_distilation_r1lite_261123
- Modelo base: https://huggingface.co/nvidia/GR00T-N1.7-3B
- Backbone: https://huggingface.co/nvidia/Cosmos-Reason2-2B
- Descarga de una carpeta concreta: `hf download woozziam/da3_depth_distilation_r1lite_261123 --include "llm4_depth/*" --local-dir ./ckpt`
