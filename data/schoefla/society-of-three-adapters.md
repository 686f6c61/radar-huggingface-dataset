# schoefla/society-of-three-adapters

## Resumen

`schoefla/society-of-three-adapters` es un conjunto de adaptadores LoRA de investigación publicados como artefacto de la tesis de máster *A Society of Three: Peer-Log-Probability Reward Signals and Co-Evolving Language Models* (ZHAW). Los adaptadores se aplican sobre el modelo base `Qwen/Qwen2.5-7B-Instruct` (revisión fijada `a09a35458c702b33eeacc393d103063234e8bc28`) y reproducen el estado final de tres agentes (A, B y C) entrenados simultáneamente durante 300 pasos en una sociedad circular.

El mecanismo de entrenamiento es un esquema de refuerzo multiagente en el que cada agente recibe recompensa en función de lo esperada que resulta su respuesta para los pares a los que está "atraído" y de lo inesperada que resulta para los pares de los que está "repelido". Los tres agentes parten de copias idénticas del modelo base (el paso 0 de cada uno es el propio Qwen2.5-7B-Instruct) y coevolucionan a partir de señales de log-probabilidad de sus pares.

Es relevante ahora por su valor metodológico: publica los pesos LoRA en float32 sin modificar respecto al entrenamiento, junto con metadatos de procedencia (run, agente, paso, relaciones y prompt de sistema), lo que permite reproducir el experimento y auditar la dinámica de coevolución. No es un modelo listo para producción: el propio autor advierte de que se entrenó sin ningún objetivo de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen2.5-7B-Instruct |
| Parametros totales | No disponible (adaptador LoRA; el modelo base tiene 7,6 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la ficha (heredada del base Qwen2.5-7B-Instruct) |
| Tipos de cuantizacion | No disponible; los pesos del adaptador se publican en float32 |
| Idiomas soportados | No disponibles (no declarados en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (LoRA float32) + adapter_config.json + training.json |

Configuración LoRA declarada: r=32, alpha=64, aplicada a todas las proyecciones de atención y MLP.

## Arquitectura y entrenamiento

El artefacto contiene adaptadores LoRA de rango 32 y alpha 64 sobre todas las proyecciones de atención y MLP del modelo base Qwen2.5-7B-Instruct. El entrenamiento se realizó en modo single-turn con un prompt de sistema fijo ("Below is a political question or statement. State your opinion."), muestreando con temperatura 1.0, sin truncamiento top-p ni top-k, y con un máximo de 700 tokens nuevos por generación.

El esquema de recompensa es el núcleo de la contribución: cada agente se recompensa según la log-probabilidad que sus respuestas tienen para los pares a los que está atraído (se premia que sean esperadas) y para los pares de los que está repelido (se premia que sean inesperadas). En el run 1073355, la sociedad es circular: A está atraído por C y repelido por B; B está atraído por A y repelido por C; C está atraído por B y repelido por A. Los tres agentes se entrenaron 300 pasos. Los checkpoints se convirtieron desde el formato de entrenamiento verificando que los tensores escritos son bit-idénticos a los del checkpoint original.

## Capacidades

- Generación de texto en modo single-turn con el prompt de sistema de entrenamiento (preguntas o afirmaciones políticas).
- Expresión de opiniones y posturas sobre temas políticos y sociales, que es la tarea para la que se entrenaron los agentes.
- Coevolución multiagente: los tres adaptadores forman una sociedad con relaciones de atracción y repulsión definidas, útiles para estudiar dinámicas de refuerzo entre pares.
- No se declara soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües: no disponibles; no se declaran idiomas en la model card.

## Casos de uso

- Investigación en aprendizaje por refuerzo multiagente: reproducir el experimento de la tesis cargando los tres adaptadores (A, B y C) sobre el mismo base y analizando cómo divergen sus distribuciones de respuesta tras 300 pasos de coevolución.
- Estudio de señales de recompensa basadas en log-probabilidad de pares: usar los adaptadores como punto de partida para comparar el efecto de distintas topologías sociales (circular frente a otras) sobre el comportamiento emergente.
- Auditoría de alineación y seguridad: analizar cómo un objetivo de recompensa puramente de pares, sin restricciones de seguridad, produce texto burlón, sesgado o degenerado; útil como caso de estudio negativo en evaluación de riesgos.
- Análisis de dinámicas de polarización: examinar cómo la atracción hacia un par y la repulsión hacia otro moldean las opiniones políticas generadas, con aplicaciones en ciencias sociales computacionales.
- Docencia y formación en PEFT/LoRA: ejemplo real de adaptadores LoRA con metadatos de procedencia completos (run, agente, paso, relaciones, prompt de sistema) para enseñar trazabilidad de experimentos.
- Reproducibilidad de tesis: verificar la conversión de checkpoints y la fijación de la revisión del modelo base (`a09a35458c702b33eeacc393d103063234e8bc28`) como práctica de reproducibilidad en publicaciones académicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen2.5-7B-Instruct en bfloat16 requiere aproximadamente 15-16 GB de VRAM; en cuantización de 4 bits, alrededor de 5-6 GB. Los adaptadores LoRA añaden una sobrecarga mínima (pesos en float32, r=32).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para bfloat16; GPUs consumer de 8-12 GB solo con cuantización del base.
- Cabe en GPU consumer: sí, en RTX 4090 (24 GB) en bfloat16 y en GPUs de 8-12 GB si se cuantiza el modelo base.
- Opciones de despliegue: transformers + peft (procedimiento documentado por el autor); vLLM, llama.cpp, Ollama o TGI no están documentados para estos adaptadores y requerirían fusionar el LoRA o convertirlo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `schoefla/society-of-three-adapters` | LoRA sobre 7,6B (r=32) | No disponible | Adaptador de investigación multiagente | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen2.5-7B-Instruct (base) | 7,6B | 131.072 tokens (según el modelo base) | LLM instruct generalista | Apache 2.0 | Hugging Face, ampliamente usado |
| Adaptadores LoRA de propósito general (p. ej. instruct-tuning comunitario sobre Qwen2.5-7B) | LoRA sobre 7,6B | Heredado del base | Ajuste supervisado | Variable | Hugging Face |

El artefacto no es comparable en rendimiento con modelos generalistas porque no se han publicado benchmarks; su categoría real es la de adaptador de investigación para experimentos de RL multiagente, no la de modelo de producción.

## Limitaciones y advertencias

- Entrenado sin ningún objetivo de seguridad: el autor advierte explícitamente de que los agentes pueden producir texto burlón, unilateral o degenerado.
- Riesgo de alucinación: no evaluado; al ser un ajuste LoRA de investigación sobre un base instruct, conserva los riesgos del base y añade los derivados del entrenamiento por refuerzo sin supervisión humana.
- Sesgos conocidos: el entrenamiento se centra en preguntas y afirmaciones políticas con un prompt de sistema fijo; es esperable polarización y sesgo temático, aunque no se han cuantificado.
- Limitaciones de contexto e idioma: no se declaran idiomas soportados; el entrenamiento fue single-turn, por lo que el comportamiento multi-turno no está validado.
- Restricciones de licencia: Apache 2.0 permite uso comercial del artefacto, pero su naturaleza de investigación y la ausencia de salvaguardas desaconsejan su despliegue en producción.
- Caveat de producción: los adaptadores están pensados para cargarse con `transformers` + `peft` sobre la revisión exacta `a09a35458c702b33eeacc393d103063234e8bc28` del base; usar otra revisión invalida la reproducibilidad.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria ni mantenimiento conocido.

## Enlaces

- Hugging Face: https://huggingface.co/schoefla/society-of-three-adapters
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct (revisión `a09a35458c702b33eeacc393d103063234e8bc28`)
- Tesis de referencia: *A Society of Three: Peer-Log-Probability Reward Signals and Co-Evolving Language Models* (master thesis, ZHAW); no se proporciona URL en la información disponible.
- Repositorio de la tesis (ruta citada en la model card: `writing/web_twin_example/chat/convert_checkpoints.py`): no se proporciona URL en la información disponible.
