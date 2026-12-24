# xingyuHuxingyu/AERCA

## Resumen

AERCA es un conjunto de checkpoints de políticas de aprendizaje por refuerzo para el entorno ScienceWorld, publicado por el usuario xingyuHuxingyu en Hugging Face. El repositorio incluye tres variantes entrenadas hasta el paso 100 (AERCA, GiGPO con memoria compartida y MiGPO con memoria compartida), junto con sus tokenizadores, librerías de experiencia emparejadas y una evaluación de ejemplo sobre las mismas 259 instancias de ScienceWorld. El tamaño del repositorio es de 91,7 GB.

El modelo se presenta como un checkpoint de tipo `AutoModelForCausalLM` cargable con Transformers y orientado a tareas de razonamiento secuencial y toma de decisiones en entornos simulados de ciencia. La variante AERCA obtiene una tasa de éxito del 46,72% (121/259) y una puntuación media de tarea de 30,24 en la evaluación de ejemplo, por encima de GiGPO (42,08%, 23,13) y MiGPO (42,08%, 25,66) en esa misma muestra.

Es relevante ahora porque documenta un protocolo reproducible de evaluación con memoria de recuperación (`memory_state.json`) y estado de entorno (`evaluation_state.json`), aunque la información pública disponible sobre arquitectura, número de parámetros y datos de entrenamiento es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (cargable como `AutoModelForCausalLM`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica / no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo. Se indica únicamente que los checkpoints se cargan mediante `AutoModelForCausalLM` y `AutoTokenizer` de Transformers, y que el entrenamiento se basa en aprendizaje por refuerzo (reinforcement learning) sobre ScienceWorld. El repositorio etiqueta el pipeline como `reinforcement-learning` y los tags incluyen `scienceworld` y `reinforcement-learning`.

Cada directorio contiene una política del paso 100, su tokenizador, librerías de experiencia emparejadas y una evaluación de ejemplo sobre 259 instancias de ScienceWorld. Se incluye un historial de entrenamiento con evaluaciones de AERCA en los pasos 20, 40, 60 y 80 en `aerca/training_history/`. No se proporcionan datos sobre número de tokens de entrenamiento, composición del dataset, uso de RLHF/DPO ni innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y toma de decisiones secuenciales en el entorno ScienceWorld.
- Razonamiento multi-paso orientado a tareas científicas simuladas.
- Integración con un controlador de recuperación de memoria mediante `memory_state.json`.
- Evaluación reproducible sobre 259 instancias de ScienceWorld con `evaluation_state.json`.
- Carga directa con Transformers (`AutoModelForCausalLM`, `AutoTokenizer`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Evaluación de políticas de RL en ScienceWorld: usar los checkpoints como línea base para comparar algoritmos de refuerzo (AERCA, GiGPO, MiGPO) sobre las mismas 259 instancias y medir tasa de éxito y puntuación de tarea.
- Investigación en memoria externa para agentes: restaurar `memory_state.json` en el controlador de recuperación para estudiar cómo la memoria compartida afecta al rendimiento en tareas secuenciales.
- Reproducción de experimentos: cargar el checkpoint de paso 100 con Transformers y ejecutar la evaluación de ejemplo para verificar los resultados publicados (46,72% de éxito en AERCA).
- Análisis de curvas de aprendizaje: emplear `aerca/training_history/` con evaluaciones en los pasos 20, 40, 60 y 80 para estudiar la evolución del rendimiento durante el entrenamiento.
- Desarrollo de agentes para entornos científicos simulados: integrar la política como módulo de decisión en pipelines de agentes que interactúan con ScienceWorld.
- Benchmarking de algoritmos de RL: comparar AERCA frente a GiGPO y MiGPO con memoria compartida bajo el mismo protocolo de evaluación y las mismas instancias.

## Benchmarks y rendimiento

| Checkpoint | Éxitos de ejemplo | Tasa de éxito | Puntuación media de tarea | Evaluación |
|---|---:|---:|---:|---|
| AERCA | 121/259 | 46,72% | 30,24 | `aerca/checkpoint-100/evaluation/summary.json` |
| GiGPO con memoria compartida | 109/259 | 42,08% | 23,13 | `gigpo/checkpoint-100/evaluation/summary.json` |
| MiGPO con memoria compartida | 109/259 | 42,08% | 25,66 | `migpo/checkpoint-100/evaluation/summary.json` |

Nota de la model card: cada fila describe el ejemplo único en el `evaluation/step_0000100.jsonl` de su checkpoint. El resumen identifica la repetición de origen. Estos ejemplos usan índices de repetición distintos y no deben usarse para estimar el rendimiento medio entre ejecuciones.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamaño del repositorio es de 91,7 GB, pero no se especifica el número de parámetros ni el tamaño por checkpoint).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: Transformers (`AutoModelForCausalLM`, `AutoModelForCausalLM.from_pretrained` con `device_map="auto"` y `torch_dtype="auto"`). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (ScienceWorld, 259 instancias) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AERCA | no disponible | no disponible | 46,72% éxito, 30,24 puntuación | no disponible | Hugging Face (xingyuHuxingyu/AERCA) |
| GiGPO con memoria compartida | no disponible | no disponible | 42,08% éxito, 23,13 puntuación | no disponible | Incluido en el mismo repositorio |
| MiGPO con memoria compartida | no disponible | no disponible | 42,08% éxito, 25,66 puntuación | no disponible | Incluido en el mismo repositorio |

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido.
- Idiomas soportados no disponibles.
- Los resultados de evaluación corresponden a un único ejemplo por checkpoint con índices de repetición distintos; la propia model card advierte que no deben usarse para estimar el rendimiento medio entre ejecuciones.
- El tamaño del repositorio (91,7 GB) es elevado y puede dificultar la descarga y el almacenamiento.
- No se documentan sesgos conocidos, riesgo de alucinación ni limitaciones de contexto.
- Para evaluar correctamente es necesario restaurar `memory_state.json` en el controlador de recuperación del agente y mantener las librerías en modo solo lectura durante la evaluación.
- Transformers carga únicamente la política y el tokenizador; el entorno ScienceWorld y el controlador de memoria deben gestionarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/xingyuHuxingyu/AERCA
- Evaluación AERCA: `aerca/checkpoint-100/evaluation/summary.json`
- Evaluación GiGPO: `gigpo/checkpoint-100/evaluation/summary.json`
- Evaluación MiGPO: `migpo/checkpoint-100/evaluation/summary.json`
- Historial de entrenamiento AERCA: `aerca/training_history/`
