# oniaaa/act-cup-stacking-v11-scratch-40k-te

## Resumen

ACT V11 — Scratch 40K es una política de imitación basada en la arquitectura Action Chunking with Transformers (ACT), publicada por el usuario oniaaa en Hugging Face bajo la librería LeRobot. El modelo está entrenado para la tarea de apilamiento de vasos (cup stacking) con un brazo robótico Franka Panda en entorno simulado, como parte de la familia de tareas Public-CupStacking-Eval-v0.

Se trata de un checkpoint de 51.673.736 parámetros (aproximadamente 51,7 millones) entrenado durante 40.000 actualizaciones con una cabeza ACT nueva y un backbone ResNet18 preentrenado en ImageNet. El entrenamiento usó el dataset Cup Stacking V11, semilla 42, tamaño de lote 4 y tasa de aprendizaje 1e-5 tanto para la política como para el backbone.

Su relevancia es acotada: no es un modelo de lenguaje ni de propósito general, sino un artefacto de investigación en robótica de imitación. Resulta útil como referencia reproducible para experimentos de manipulación con ACT en simulación y como punto de partida para comparar políticas de control con chunking de acciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers) con backbone ResNet18 preentrenado en ImageNet |
| Parametros totales | 51.673.736 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (chunk size y horizonte de acción de 100 pasos en evaluación) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es una arquitectura de imitación para control robótico que predice bloques de acciones futuras (chunks) en lugar de una sola acción por paso. El modelo combina un backbone visual ResNet18 preentrenado en ImageNet con un transformer que fusiona observaciones (cámaras frontal y de muñeca) y estado propioceptivo para generar secuencias de acciones. En este checkpoint, la cabeza ACT se entrenó desde cero ("scratch") junto con el backbone.

El entrenamiento se realizó durante 40.000 actualizaciones sobre el dataset DanielDo211/cup-stacking-v11-full, con semilla 42, batch size 4 y learning rate 1e-5 para política y backbone. El checkpoint se seleccionó usando los resultados de desarrollo en el entorno de evaluación, lo que introduce un sesgo de selección sobre esa misma configuración. El repositorio incluye configuración, preprocesador y postprocesador con estadísticas de normalización; el estado del optimizador queda excluido.

## Capacidades

- Control robótico de manipulación: genera secuencias de acciones (chunks de hasta 100 pasos) para apilar vasos con un Franka Panda en simulación.
- Política de imitación multimodal: procesa observaciones de dos cámaras (frontal y de muñeca) más estado del robot.
- Action chunking: predice bloques de acciones, lo que reduce el error de composición acumulado frente a políticas paso a paso.
- Soporte de temporal ensembling en la arquitectura, aunque desactivado en la evaluación reportada.
- No tiene capacidades de generación de texto, razonamiento, código, matemáticas, visión general, tool calling, agentes ni multilingüismo.

## Casos de uso

- Evaluación reproducible de políticas ACT en simulación: el checkpoint permite replicar el protocolo Public-CupStacking-Eval-v0 con semilla 42 y comparar variantes de arquitectura o entrenamiento bajo las mismas condiciones.
- Línea base para experimentos de imitación robótica: sirve como referencia "scratch 40K" frente a modelos con backbone congelado o preentrenado en dominios robóticos, para medir el efecto del preentrenamiento visual.
- Estudio de action chunking: al usar chunk size y horizonte de 100, es útil para analizar cómo el tamaño del chunk afecta a la tasa de éxito en tareas de precisión como el apilamiento.
- Análisis de selección de checkpoint: permite investigar el sesgo de seleccionar el mejor checkpoint sobre el mismo conjunto de evaluación (87/100) y diseñar protocolos de validación más rigurosos.
- Integración en pipelines de LeRobot: el repositorio incluye preprocesador, postprocesador y estadísticas de normalización, por lo que puede cargarse directamente con la librería LeRobot para inferencia en entornos simulados.
- Docencia y formación en robótica de imitación: ejemplo compacto (51,7 M de parámetros, repo de 0,2 GB) para explicar el flujo completo de entrenamiento y evaluación de una política ACT.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| Tasa de exito en evaluacion | 87/100 episodios (87 %) | Public-CupStacking-Eval-v0, semilla 42, 4 entornos paralelos, camaras frontal y de muñeca, chunk size y horizonte de accion 100, temporal ensembling desactivado |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que el modelo no es de lenguaje. El autor advierte que el rendimiento en otras semillas y en robots reales no está establecido por esta puntuación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 millones de parámetros en precisión completa (fp32) el peso ronda los 207 MB, y en fp16 unos 103 MB, a lo que se suman las activaciones de las dos cámaras y del transformer.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) debería ser suficiente para inferencia, aunque el autor no lo especifica.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño del modelo y del repositorio (0,2 GB), aunque no hay confirmación en la información proporcionada.
- Opciones de despliegue: librería LeRobot (carga mediante el ID del repositorio); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / horizonte | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ACT V11 — Scratch 40K (este) | 51.673.736 | chunk size y horizonte de accion 100 | 87/100 en Public-CupStacking-Eval-v0 (semilla 42) | no disponible | Hugging Face, libreria LeRobot |
| Otras politicas ACT de LeRobot | no disponible | no disponible | no disponible | no disponible | no disponible |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgo de selección: el checkpoint se eligió usando los mismos resultados de desarrollo que se reportan (87/100), por lo que la cifra está optimistamente sesgada.
- Generalización no establecida: el rendimiento en otras semillas y en robots reales no está demostrado; solo se evaluó con semilla 42 en simulación.
- Dominio muy restringido: entrenado exclusivamente para apilar vasos con Franka Panda en simulación; no es transferible a otras tareas sin reentrenamiento.
- Sin licencia declarada: la ausencia de licencia impide determinar si el uso comercial está permitido; conviene contactar con el autor antes de cualquier uso productivo.
- Sin cuantizaciones publicadas: no hay versiones cuantizadas ni información sobre precisión reducida.
- Metadatos de entrenamiento con rutas relativas del espacio de trabajo original, lo que puede dificultar la reproducción exacta.
- Estado del optimizador excluido: no es posible reanudar el entrenamiento desde este checkpoint.
- Riesgo de alucinación no aplicable en el sentido lingüístico, pero sí existe riesgo de acciones erróneas o inestables fuera de la distribución de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oniaaa/act-cup-stacking-v11-scratch-40k-te
- Dataset de entrenamiento: https://huggingface.co/datasets/DanielDo211/cup-stacking-v11-full
- Librería LeRobot: no disponible en la información proporcionada
- Paper de ACT: no disponible en la información proporcionada
- Repositorio o demo: no disponible en la información proporcionada
