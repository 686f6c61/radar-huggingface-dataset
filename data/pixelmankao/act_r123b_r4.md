# PiXelManKao/act_r123b_r4

## Resumen

act_r123b_r4 es un modelo de política robótica basado en la arquitectura ACT (Action Chunking Transformer) del ecosistema LeRobot, publicado por el usuario PiXelManKao en Hugging Face. Se trata de un ajuste fino (fine-tuning) del checkpoint Bing-lin/act_r123b, entrenado específicamente para una tarea simulada de apilamiento de vasos (cup stacking) en el marco de un proyecto de curso de IA física (grupo 8).

El modelo parte de un checkpoint preentrenado de 51,67 millones de parámetros y se ajusta durante 5.000 pasos adicionales sobre un conjunto de demostraciones que combina 538 demostraciones originales con 9 demostraciones nuevas de la iteración R4. La relevancia de este modelo es acotada: no es un modelo de propósito general, sino un artefacto experimental de investigación que documenta un flujo de trabajo completo de entrenamiento, evaluación y reproducción en robótica de manipulación.

La model card reporta una tasa de éxito muy alta en evaluación oficial (47, 47, 47 y 49 éxitos sobre 50 por semilla en las semillas 42 a 45), lo que lo convierte en un ejemplo útil para estudiar cómo el ajuste fino de políticas ACT afecta al rendimiento en tareas de manipulación simuladas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), política de imitación para robótica |
| Parametros totales | 51.673.736 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Tamano del repositorio | 0,2 GB |
| Modelo base | Bing-lin/act_r123b |
| Pipeline | robotics |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura ACT (Action Chunking Transformer), una política de imitación diseñada para robótica de manipulación que predice secuencias de acciones (chunks) a partir de observaciones visuales y del estado del robot. La arquitectura combina un backbone de visión con un transformer que genera acciones de forma autorregresiva o en bloque, lo que permite reducir el error de acumulación en tareas de control de precisión.

El entrenamiento consistió en inicializar los pesos desde Bing-lin/act_r123b (commit 29f6f1f, tras 200.000 pasos) y realizar un ajuste fino de 5.000 pasos adicionales sobre el dataset r123b (commit 8d7522b), con un optimizador nuevo, semilla 1000, tamaño de lote 8 y tasa de aprendizaje de 1e-6 aplicada también al backbone. El conjunto de datos local, referido como Cody/cup_stacking_r1234, agrupa 538 demostraciones originales más 9 demostraciones de la iteración R4. El estado del optimizador se excluye del repositorio y el archivo de pesos original permanece sin cambios. Para la evaluación se indica copiar config_te.json sobre config.json en una copia local del checkpoint (ensemble temporal 0,01, n_action_steps 1), ya que el config.json por defecto conserva los ajustes de entrenamiento.

## Capacidades

- Control robótico de manipulación: genera comandos de acción para una tarea concreta de apilamiento de vasos en entorno simulado.
- Política de imitación entrenada a partir de demostraciones (behavior cloning) mediante la arquitectura ACT.
- Predicción de chunks de acción con ensamblado temporal configurable (temporal ensemble 0,01 en la configuración de evaluación).
- Evaluación reproducible en entornos simulados con semillas fijas (42, 43, 44, 45) y cuatro entornos paralelos.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión general ni soporte multilingüe: es un modelo específico de robótica.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.

## Casos de uso

- Investigación en imitación robótica: sirve como punto de partida reproducible para estudiar cómo el ajuste fino de una política ACT preentrenada afecta al rendimiento en una tarea de manipulación concreta, comparando el checkpoint base con el ajustado.
- Reproducción de experimentos académicos: el repositorio incluye scripts y configuración de evaluación, lo que permite replicar los resultados reportados (47-49 éxitos sobre 50 por semilla) en un entorno simulado controlado.
- Benchmark de políticas de manipulación: puede utilizarse como línea base en comparativas de algoritmos de behavior cloning sobre la tarea de cup stacking, dado que la model card documenta el número exacto de pasos, semilla y hiperparámetros.
- Evaluación de técnicas de ensamblado temporal: la configuración config_te.json (ensemble temporal 0,01, n_action_steps 1) permite estudiar el efecto del ensemble temporal en la estabilidad de las acciones generadas.
- Docencia y formación en robótica de IA: el modelo y sus scripts asociados ilustran un flujo completo de entrenamiento, ajuste fino y evaluación en LeRobot, adecuado para cursos de IA física.
- Integración en pipelines de simulación con LeRobot: al estar empaquetado en la librería lerobot con pesos safetensors, puede cargarse directamente en entornos de simulación compatibles para pruebas de política.

## Benchmarks y rendimiento

La model card reporta la evaluación oficial en cuatro semillas con cuatro entornos paralelos:

| Semilla | Exitos / 50 |
|---|---|
| 42 | 47 |
| 43 | 47 |
| 44 | 47 |
| 45 | 49 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,67 millones de parámetros en safetensors y un repositorio de 0,2 GB, la huella en memoria es reducida y cabe en GPUs de consumo.
- GPU recomendadas: no disponible; por el tamaño del modelo, cualquier GPU con al menos unos pocos GB de VRAM debería ser suficiente, aunque no se documenta hardware de referencia.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer moderna (el tamaño de pesos es de aproximadamente 0,2 GB en el repositorio).
- Opciones de despliegue: librería LeRobot (lerobot), con carga de pesos safetensors; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act_r123b_r4 (este modelo) | 51.673.736 | no disponible | 47-49/50 en cup stacking (semillas 42-45) | no disponible | Hugging Face (PiXelManKao/act_r123b_r4) |
| Bing-lin/act_r123b (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face (Bing-lin/act_r123b) |
| Otras políticas ACT en LeRobot | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: solo es válido para la tarea de apilamiento de vasos en simulación; no generaliza a otras tareas de manipulación ni a entornos reales sin reentrenamiento.
- Licencia no disponible: no se especifica la licencia, por lo que el uso comercial queda sin garantías legales hasta que el autor la declare.
- Configuración de evaluación no aplicada por defecto: el config.json del repositorio conserva los ajustes de entrenamiento; para reproducir los resultados reportados es necesario copiar config_te.json sobre config.json en una copia local.
- Riesgo de sobreajuste al conjunto de demostraciones: el ajuste fino se realizó sobre 538 + 9 demostraciones, lo que limita la diversidad de escenarios cubiertos.
- Sin documentación de sesgos, idiomas ni robustez fuera de las semillas evaluadas.
- Estado del optimizador excluido: no es posible reanudar el entrenamiento exactamente desde el checkpoint publicado.
- Modelo experimental de proyecto de curso: no cuenta con soporte, mantenimiento ni garantías de producción.
- Los resultados de éxito (47-49/50) corresponden a evaluación en simulación con semillas concretas y no deben extrapolarse a condiciones reales.

## Enlaces

- Hugging Face: https://huggingface.co/PiXelManKao/act_r123b_r4
- Modelo base: https://huggingface.co/Bing-lin/act_r123b
- Dataset Qian0203/cup_stacking_r123b: https://huggingface.co/datasets/Qian0203/cup_stacking_r123b
- Dataset PiXelManKao/cup_stacking_r4: https://huggingface.co/datasets/PiXelManKao/cup_stacking_r4
- Repositorio de experimentos y scripts: https://github.com/Qian-0203/physical-ai26-course-project/tree/main/group/r4
