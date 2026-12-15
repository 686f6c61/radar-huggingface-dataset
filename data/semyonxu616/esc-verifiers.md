# SemyonXu616/ESC-verifiers

## Resumen

ESC-verifiers es un conjunto de cinco adaptadores LoRA publicados por SemyonXu616 que se montan sobre el modelo base Qwen/Qwen3-VL-4B-Instruct para actuar como verificadores de hitos (milestone verifiers) en tareas de robótica. Cada adaptador evalúa, a partir de evidencia visual y textual de un rollout, si un hito concreto se ha completado y en qué instante, devolviendo una señal de recompensa utilizable en entrenamiento por refuerzo de políticas visión-lenguaje-acción (VLA).

El paquete está asociado al artículo "Credit Where Credit Is Due: Milestone-Guided Reinforcement Learning for Vision-Language-Action Models" (arXiv:2612.09598) y al repositorio de código ESC. Los cinco adaptadores cubren escenarios de manipulación: π0.5 en LIBERO-Long, π0 en las cuatro suites de LIBERO y tres tareas de RoboTwin (Handover Block, Pick Dual Bottles y Stack Bowls Two).

Su relevancia radica en que propone una alternativa a las recompensas binarias de éxito/fracaso: verificar hitos intermedios permite asignar crédito de forma más fina durante el RL, lo que acelera el aprendizaje de políticas VLA. Al ser adaptadores LoRA sobre un modelo de 4B parámetros, el coste computacional de entrenar y desplegar el verificador es bajo en comparación con un VLM de mayor tamaño.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 16, alpha 32) sobre Qwen/Qwen3-VL-4B-Instruct (transformer multimodal visión-lenguaje) |
| Parametros totales | No disponible (adaptadores LoRA; el modelo base Qwen3-VL-4B-Instruct tiene 4B parámetros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (contribuciones ESC; materiales upstream con sus términos originales) |
| Formato de pesos | safetensors (PEFT/LoRA), tamaño del repo 0.2 GB |

## Arquitectura y entrenamiento

Cada adaptador es un módulo LoRA de rango 16 y alpha 32 entrenado mediante entropía cruzada supervisada sobre respuestas anotadas, según indica la model card. El modelo base es Qwen3-VL-4B-Instruct, un VLM de 4B parámetros que procesa imagen y texto; los adaptadores añaden la capacidad específica de juzgar completitud de hitos y tiempos de finalización a partir de la evidencia de un rollout.

El entrenamiento se realizó por tarea: el verificador de π0.5 en LIBERO-Long se entrenó con trayectorias de LIBERO-Long y se publica solo con pesos; el verificador de cuatro suites se publica junto a su conjunto de entrenamiento completo, y cada verificador de RoboTwin con su propio dataset. El código de ESC proporciona las recetas de entrenamiento y la construcción de entradas; la evaluación de políticas no requiere el verificador, que se usa para generar recompensas durante el entrenamiento.

## Capacidades

- Verificación de completitud de hitos en tareas de manipulación robótica a partir de evidencia multimodal (imagen + texto).
- Estimación de tiempos de finalización de hitos.
- Generación de recompensas para entrenamiento por refuerzo de políticas VLA.
- Procesamiento imagen-texto a texto (pipeline image-text-to-text).
- Carga como adaptador PEFT sobre el modelo base Qwen3-VL-4B-Instruct.
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible.
- Modo de razonamiento extenso o etiquetas think: no disponible.

## Casos de uso

- Entrenamiento RL de políticas VLA: usar los adaptadores como función de recompensa para asignar crédito por hitos intermedios en lugar de una señal binaria de éxito, lo que permite gradientes más informativos durante el ajuste de políticas como π0 o π0.5.
- Evaluación de rollouts en LIBERO-Long: cargar el adaptador `libero_long_pi05` sobre Qwen3-VL-4B-Instruct para determinar en qué paso de una trayectoria se completó cada hito y con qué latencia.
- Benchmarking de políticas en las cuatro suites de LIBERO: emplear `libero_four_suite_pi0` junto a su dataset de entrenamiento para reproducir la evaluación de π0 en las cuatro suites con verificación automática de hitos.
- Verificación de tareas de RoboTwin: usar `robotwin_handover`, `robotwin_pick` o `robotwin_stack` para juzgar la finalización de Handover Block, Pick Dual Bottles y Stack Bowls Two respectivamente.
- Análisis de curvas de aprendizaje: registrar los tiempos de finalización estimados por el verificador para comparar la velocidad de convergencia de distintas configuraciones de RL.
- Reproducción de experimentos del artículo: el repositorio ESC incluye recetas de entrenamiento y construcción de entradas, lo que permite replicar el pipeline completo de verificación y RL.
- Filtrado de datos de demostración: usar el verificador para anotar automáticamente trayectorias existentes con hitos completados y tiempos, generando datasets etiquetados para entrenamiento supervisado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; al montar sobre Qwen3-VL-4B-Instruct en precisión completa se requieren del orden de 8-10 GB, y menos con cuantización del modelo base (los adaptadores LoRA añaden un coste mínimo, repo de 0.2 GB).
- GPU recomendadas: no disponible en la información proporcionada; el tamaño del modelo base (4B) permite su uso en GPU de gama alta consumer.
- Cabe en GPU consumer: previsiblemente sí (modelo base de 4B), aunque no se confirma en la documentación.
- Opciones de despliegue: carga mediante la librería PEFT sobre el modelo base Qwen3-VL-4B-Instruct; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de verificación de hitos para robótica ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- Los adaptadores están especializados por tarea y suite; no son verificadores generales y su uso fuera del escenario de entrenamiento (LIBERO-Long, cuatro suites LIBERO, RoboTwin) no está validado.
- El verificador de π0.5 en LIBERO-Long se publica solo con pesos, sin su conjunto de entrenamiento, lo que limita la reproducibilidad completa de ese adaptador.
- Requiere el pipeline de entrada específico de los scripts de ESC; un uso con construcciones de entrada distintas puede degradar la fiabilidad de la verificación.
- Riesgo de alucinación inherente al modelo base Qwen3-VL-4B-Instruct al juzgar evidencia visual; no se documentan tasas de error del verificador.
- Licencia Apache-2.0 para las contribuciones ESC, pero los materiales upstream (modelo base y datos) mantienen sus términos originales; revisar LICENSE y THIRD_PARTY_NOTICES.md antes de uso comercial.
- No se especifican idiomas soportados ni longitud de contexto; no asumir capacidades multilingües.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de uso en producción.
- Verificar la integridad de las descargas con `sha256sum -c SHA256SUMS` según indica la model card.

## Enlaces

- Hugging Face: https://huggingface.co/SemyonXu616/ESC-verifiers
- Dataset: https://huggingface.co/datasets/SemyonXu616/ESC-verifier-data
- Paper: https://arxiv.org/abs/2612.09598
- Código ESC: https://github.com/Jyugo-15/Every-Step-Counts
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
