# unionai/rightsize-decision-qwen3-1.7b-flyte-only

## Resumen

RightSize decision model `jev-pointer-flyte` es un adaptador LoRA sobre el torso de Qwen3-1.7B desarrollado por Union.ai para una tarea muy concreta: decidir, en una sola pasada hacia delante, la petición de recursos (memoria, CPU y GPU) de un pod de Kubernetes que ejecuta una tarea por lotes. A partir del código de la tarea, su pod spec, sus entradas y el histórico de ejecuciones anteriores, el modelo selecciona entre las opciones de cada eje mediante un mecanismo de pointer network.

Se trata de una ablación del modelo de decisión de RightSize Bench entrenada únicamente con pods de Flyte (release k8s-3). No es un modelo generativo de propósito general: el cabezal de lenguaje de Qwen3-1.7B se elimina y se sustituye por cabezas pointer que puntúan las candidatas escritas en el propio contexto del prompt. Esto lo convierte en una herramienta de clasificación/regresión de selección de recursos, no en un asistente conversacional.

Su relevancia es operativa: el sobredimensionamiento de requests en clústeres Kubernetes es una fuente habitual de desperdicio de cómputo y de coste. Un modelo pequeño (1.700 millones de parámetros, adaptador de rango 16) que predice requests razonables en un solo forward pass puede integrarse en pipelines de plataforma para ajustar recursos sin intervención manual.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) sin cabezal de lenguaje, con adaptador LoRA y cabezas pointer por eje |
| Parámetros totales | 1.700 millones (modelo base Qwen/Qwen3-1.7B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 3.072 tokens (prompts más largos se recortan por la izquierda) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); repo de 0,3 GB |

## Arquitectura y entrenamiento

El modelo parte del torso de Qwen3-1.7B con el cabezal de lenguaje eliminado. Sobre él se aplica un adaptador LoRA de rango 16 y alpha 32 en todas las proyecciones, que procesa el prompt. El prompt termina con las opciones disponibles para cada eje (memoria, CPU, GPU). Para cada eje, una cabeza pointer compara el estado oculto del último token del prompt con el estado oculto del último token de cada opción, mediante LayerNorm y proyecciones query/key de 2.048 a 256 dimensiones, de modo que el modelo puntúa las candidatas presentes en su contexto en lugar de generarlas.

Las temperaturas de calibración por eje se ajustaron sobre el split de validación: memoria 1,14, CPU 1,04 y GPU 1,09. Los prompts que superan los 3.072 tokens se truncan por la izquierda, aunque según el autor ningún prompt del benchmark alcanza esa longitud. El repositorio principal corresponde a la semilla 1; las ramas `seed-2` y `seed-3` contienen los otros dos entrenamientos y `k8s3-fold-0` a `k8s3-fold-2` los modelos de los folds de k8s-3. No se detalla en la información disponible el volumen de tokens de entrenamiento ni la composición completa del dataset más allá de su origen en RightSize Bench (release k8s-3, pods de Flyte).

## Capacidades

- Selección conjunta de memoria, CPU y GPU para pods de Kubernetes en un solo forward pass.
- Lectura de contexto estructurado: código de la tarea, pod spec, entradas e histórico de ejecuciones previas.
- Puntuación de candidatas mediante pointer network, en lugar de generación autoregresiva de texto.
- Salida calibrada por eje con temperaturas ajustadas en validación.
- Clasificación de recursos en formato de cadena (por ejemplo, `{"memory": "1.5Gi", "cpu": "1", "gpu": "none"}`).
- Variantes por semilla y por fold para evaluar estabilidad del entrenamiento.
- No soporta tool calling, agentes, visión, audio ni modo thinking: es un modelo de decisión especializado.

## Casos de uso

- Ajuste automático de requests en plataformas Flyte: el modelo lee el código y la pod spec de cada tarea y propone memoria, CPU y GPU antes del despliegue, reduciendo el sobredimensionamiento manual.
- Integración en pipelines de CI/CD de plataformas de datos: como paso previo al apply del manifiesto, se consulta al modelo para fijar los recursos de cada pod y se valida contra políticas internas.
- Recomendación basada en histórico de ejecuciones: al incluir las métricas de runs anteriores en el prompt, el modelo ajusta la petición a partir del consumo observado, útil en cargas con variabilidad estacional.
- Auditoría de recursos en clústeres existentes: ejecutar el modelo sobre las tareas desplegadas y comparar su predicción con los requests actuales para detectar desviaciones sistemáticas.
- Dimensionado de jobs por lotes: para tareas de procesamiento periódico, el modelo elige entre las opciones de CPU y memoria escritas en el contexto, lo que permite acotar el espacio de búsqueda a valores válidos para la plataforma.
- Evaluación comparativa de políticas de asignación: las variantes por semilla y fold permiten medir la varianza del modelo y comparar su regret frente a heurísticas fijas antes de adoptarlo en producción.
- Asignación de GPU condicional: el eje GPU permite decidir si una tarea necesita acelerador o puede ejecutarse en CPU, con impacto directo en el coste del clúster.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (métrica: regret medio; menor es mejor). El sufijo `argmax` y `joint-emp` corresponde a variantes de decodificación del mismo modelo.

| Configuración | Split | Métrica | Valor |
|---|---|---|---|
| flyte_tasks | test | regret, jev-pointer-flyte | 17,07 |
| jobs | test | regret, jev-pointer-flyte | 43,60 |
| flyte_tasks | unseen | regret, jev-pointer-flyte | 53,46 |
| jobs | unseen | regret, jev-pointer-flyte | 63,69 |
| flyte_tasks | test | regret, jev-pointer-flyte-argmax | 33,63 |
| jobs | test | regret, jev-pointer-flyte-argmax | 63,82 |
| flyte_tasks | unseen | regret, jev-pointer-flyte-argmax | 72,59 |
| jobs | unseen | regret, jev-pointer-flyte-argmax | 90,18 |
| flyte_tasks | test | regret, jev-pointer-flyte\|joint-emp | 9,07 |
| jobs | test | regret, jev-pointer-flyte\|joint-emp | 24,94 |
| flyte_tasks | unseen | regret, jev-pointer-flyte\|joint-emp | 30,64 |
| jobs | unseen | regret, jev-pointer-flyte\|joint-emp | 43,15 |

Los resultados no están verificados por el Hub (`verified: false`). No se han publicado en la información disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K) para este adaptador.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA ocupa 0,3 GB, pero requiere cargar el torso de Qwen3-1.7B en precisión completa o media; en fp16 se estiman unos 3,5 GB solo para los pesos del torso, más overhead de activaciones y del cargador de PEFT.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16; A100, H100 o L40S para despliegues con concurrencia.
- Cabe en GPU de consumo: sí, en RTX 3060 de 12 GB, RTX 4070, RTX 4090 y similares con 8 GB o más.
- Opciones de despliegue: el autor proporciona un script `rightsize_pointer.py` que se carga con `transformers`, `peft` y `safetensors`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado que el modelo no genera texto.
- Latencia y throughput: no disponibles en la información proporcionada; al ser un único forward pass sobre prompts de hasta 3.072 tokens, la latencia esperada es la de una inferencia corta de un modelo de 1.700 millones de parámetros.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de asignación de recursos Kubernetes con arquitectura pointer sobre LLM. Como referencia del modelo base:

| Modelo | Parámetros | Contexto | Tarea | Licencia |
|---|---|---|---|---|
| rightsize-decision-qwen3-1.7b-flyte-only | 1.700 M (LoRA) | 3.072 | Selección de requests K8s | Apache 2.0 |
| Qwen/Qwen3-1.7B | 1.700 M | no disponible en la información | Generación de texto general | Apache 2.0 |
| Alternativas de asignación de recursos | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo especializado: no es un asistente general; no genera texto libre ni responde preguntas fuera de la tarea de asignación de recursos.
- Entrenado solo con pods de Flyte (ablación `flyte-only`): su comportamiento en cargas de otros orquestadores o frameworks no está validado en la información disponible.
- Solo inglés: los prompts del benchmark están en inglés; el rendimiento en otros idiomas no está documentado.
- Degradación en datos no vistos: el regret sube de 17,07 a 53,46 en flyte_tasks y de 43,60 a 63,69 en jobs al pasar de test a unseen, lo que indica menor fiabilidad fuera de la distribución de entrenamiento.
- Sensibilidad a la variante de decodificación: la diferencia entre `jev-pointer-flyte` (17,07) y `argmax` (33,63) en flyte_tasks/test es notable; conviene fijar la variante usada en producción.
- Resultados no verificados por el Hub (`verified: false`): deben tratarse como declaraciones del autor.
- Riesgo de infraajuste: una predicción demasiado baja de memoria o CPU puede provocar OOMKilled o throttling en producción; se recomienda aplicar márgenes de seguridad o validación contra límites de la plataforma.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3-1.7B arrastra sus propias condiciones, que deben revisarse.
- Sin soporte documentado de tool calling, agentes ni cuantización para este adaptador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/unionai/rightsize-decision-qwen3-1.7b-flyte-only
- Dataset RightSize Bench: https://huggingface.co/datasets/unionai/rightsize-bench
- Modelo base Qwen3-1.7B: https://huggingface.co/Qwen/Qwen3-1.7B
- Script de inferencia `rightsize_pointer.py`: incluido en el repositorio del modelo (descarga vía `hf_hub_download`)
- Paper, blog o repositorio adicionales: no disponibles en la información proporcionada
