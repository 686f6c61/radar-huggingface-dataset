# replayRL/qwen3-1.7b-polaris-online-step131

## Resumen

qwen3-1.7b-polaris-online-step131 es un checkpoint intermedio de un proceso de aprendizaje por refuerzo (RL) en linea sobre el modelo base Qwen3-1.7B-Base de Alibaba. Lo publica el proyecto replayRL, centrado en el estudio del "rollout replay", es decir, la reutilizacion de trayectorias de generacion para analizar y reproducir el comportamiento de entrenamientos RL. No se trata de un modelo final pulido ni de un lanzamiento de producto, sino de una instantanea del entrenamiento en el paso 131, el punto en el que la ejecucion se interrumpio y se reanudo por primera vez.

El modelo se entrena con Online MaxRL sobre el entorno Polaris-53K math, un conjunto de 53.257 problemas matematicos, con el objetivo de mejorar el razonamiento matematico del modelo base mediante RL con verificacion de respuestas. La arquitectura subyacente es la de Qwen3-1.7B-Base: un transformer denso de 2.031.739.904 parametros (aproximadamente 2,03 mil millones). El checkpoint conserva el tokenizador y la configuracion del modelo base, por lo que hereda sus capacidades generales de generacion de texto.

Su relevancia es fundamentalmente de investigacion: permite inspeccionar como evoluciona un modelo pequeno durante un entrenamiento RL en linea y comparar el checkpoint con el modelo base y con otros pasos del mismo run. No hay evaluacion publicada ni datos de rendimiento, y la model card no especifica licencia ni idiomas soportados, por lo que su uso en produccion requiere precaucion y verificacion previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) |
| Parametros totales | 2.031.739.904 (~2,03 mil millones) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen3-1.7B-Base) |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantizar; admite cuantizacion posterior estandar, no documentada por el autor) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B-Base, un transformer denso decoder-only de unos 2,03 mil millones de parametros. Sobre esa base se aplica un entrenamiento de RL en linea con el algoritmo Online MaxRL, implementado con la libreria verl. La configuracion concreta del run es: 256 prompts por paso con 16 rollouts por prompt, learning rate de 1e-6, gradient clipping de 0.3, ausencia de termino KL, temperatura de muestreo de 1.0 y un limite de 4.096 tokens por respuesta. El entorno de entrenamiento es Polaris-53K math, con 53.257 prompts de caracter matematico.

El checkpoint corresponde al paso global 131, el primer punto en el que el entrenamiento se interrumpio y se reanudo. El proyecto replayRL publica ademas el archivo de rollouts asociado (replayRL/rollouts-qwen3-1.7b-polaris-maxrl), lo que permite reproducir y analizar las trayectorias generadas durante el entrenamiento. No se documentan innovaciones arquitectonicas propias: las modificaciones respecto al modelo base son exclusivamente las derivadas del ajuste por RL.

## Capacidades

- Generacion de texto autoregresiva heredada de Qwen3-1.7B-Base.
- Razonamiento matematico: el entrenamiento RL sobre Polaris-53K busca mejorar la resolucion de problemas matematicos con respuestas verificables.
- Generacion de cadenas de razonamiento extensas, con respuestas de hasta 4.096 tokens durante el entrenamiento.
- Soporte de tool calling / function calling: no documentado para este checkpoint (depende de las capacidades del modelo base, no verificadas aqui).
- Soporte de agentes y razonamiento multi-paso: no documentado especificamente para este checkpoint.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no documentadas para este checkpoint.

## Casos de uso

- Investigacion sobre RL en linea: analizar la evolucion de un modelo pequeno en el paso 131 frente al modelo base y a otros checkpoints del mismo run, usando el archivo de rollouts publicado para reproducir el comportamiento.
- Estudio de tecnicas de rollout replay: el checkpoint sirve como referencia para comparar trayectorias regeneradas con las originales y medir la fidelidad de la reproduccion.
- Experimentos de razonamiento matematico a pequena escala: evaluar como el ajuste RL sobre Polaris-53K afecta a la precision en problemas de matematicas de nivel escolar y de competicion.
- Linea base para ablaciones: comparar configuraciones alternativas (con y sin termino KL, distintas tasas de aprendizaje) usando este checkpoint como punto de partida reproducible.
- Analisis de estabilidad del entrenamiento: inspeccionar el estado del modelo justo en el punto de interrupcion y reanudacion para estudiar efectos sobre la politica aprendida.
- Prototipado de bajo coste en entornos con GPU consumer: al tratarse de un modelo de ~2 mil millones de parametros, permite experimentar con RL y evaluacion en hardware modesto antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente "Not evaluated yet".

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16/bf16, alrededor de 4-5 GB solo para pesos, mas memoria para el contexto KV; en cuantizacion de 8 bits, aproximadamente 2-3 GB; en 4 bits, en torno a 1,5-2 GB (estimaciones a partir del numero de parametros, no verificadas por el autor).
- GPU recomendadas: A100, H100 o L40S para entrenamiento y evaluacion a gran escala; RTX 4090, RTX 3090 o RTX A6000 para inferencia y experimentos locales.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas de VRAM en cuantizacion de 8 o 4 bits; en fp16 requiere al menos 6-8 GB para pesos y contexto.
- Opciones de despliegue: transformers (formato nativo del checkpoint), vLLM, TGI (el modelo incluye la etiqueta text-generation-inference), llama.cpp u Ollama tras conversion a GGUF.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3-1.7b-polaris-online-step131 | ~2,03 mil millones | no disponible | RL en linea (Online MaxRL) sobre Qwen3-1.7B-Base | no disponible | Hugging Face (replayRL) |
| Qwen/Qwen3-1.7B-Base | ~2,03 mil millones | no disponible en esta ficha | Preentrenamiento (modelo base) | no disponible en esta ficha | Hugging Face (Qwen) |
| Qwen3-1.7B (instruct) | ~2,03 mil millones | no disponible en esta ficha | Post-entrenamiento con instrucciones | no disponible en esta ficha | Hugging Face (Qwen) |

La comparacion se limita a variantes de la misma familia Qwen3-1.7B, ya que no se dispone de datos de rendimiento de este checkpoint ni de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio: no es un modelo final; corresponde al paso 131 de un run que fue interrumpido y reanudado, por lo que su calidad puede ser inferior a la de un modelo completamente entrenado.
- Sin evaluacion: no hay benchmarks publicados, de modo que su rendimiento real en matematicas o en tareas generales es desconocido.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; conviene verificar la licencia del modelo base Qwen3-1.7B-Base antes de cualquier despliegue.
- Idiomas no documentados: se desconoce el soporte multilingue efectivo de este checkpoint.
- Riesgo de alucinacion: inherente a los modelos de lenguaje de este tamano, especialmente fuera del dominio matematico del entrenamiento.
- Sesgos: no se documentan analisis de sesgo; el entrenamiento RL sobre problemas matematicos puede desplazar la distribucion de respuestas y afectar al comportamiento general.
- Entrenamiento sin termino KL: la ausencia de penalizacion KL puede provocar deriva respecto al modelo base y degradar capacidades no relacionadas con matematicas.
- Uso en produccion: no recomendado sin una evaluacion exhaustiva previa, dado el caracter experimental del checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/replayRL/qwen3-1.7b-polaris-online-step131
- Dataset de rollouts: https://huggingface.co/datasets/replayRL/rollouts-qwen3-1.7b-polaris-maxrl
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
