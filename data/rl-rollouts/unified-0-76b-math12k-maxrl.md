# rl-rollouts/Unified-0.76B-MATH12K-MaxRL

## Resumen

Unified-0.76B-MATH12K-MaxRL es un checkpoint de política final obtenido mediante entrenamiento por refuerzo online con el algoritmo MaxRL sobre el modelo base `sfanm/unified-training` (variante `realworld/base` de 0,76B), dentro del entorno matemático MATH-12K. Lo publica el usuario `rl-rollouts` y corresponde al paso 12000 del entrenamiento, el último reportado en el artículo *Reinforcement Learning Can Be Recovered From Its Own Rollouts*.

El modelo resuelve el problema de afinar una política de razonamiento matemático mediante RL a partir de sus propios rollouts, sin depender de un conjunto de datos de preferencias etiquetado. Su relevancia radica en que se publica junto con los rollouts completos del proceso de entrenamiento (`rl-rollouts/Unified-0.76B-MATH12K-MaxRL-rollouts`), lo que permite reproducir y analizar la dinámica del RL paso a paso.

Con 756.819.456 parámetros y un tamaño de repositorio de 1,5 GB, se trata de un modelo pequeño orientado a experimentación en RL y razonamiento matemático, con licencia Apache 2.0 y pesos en formato safetensors con arquitectura llama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | llama (transformer, segun tags del Hub) |
| Parametros totales | 756.819.456 (~0,76B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors; cuantizable a FP16/BF16/INT8/INT4 con herramientas estandar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `sfanm/unified-training`, en concreto del modelo `realworld/base` de 0,76B, con arquitectura de tipo llama (transformer decoder-only) según los metadatos del Hub. Sobre esa base se aplica un entrenamiento por refuerzo online con el algoritmo MaxRL, ejecutado con el framework verl; el checkpoint publicado es la exportación a Hugging Face (`global_step_12000/actor/huggingface`) del estado del actor en el paso 12000, que es el último paso reportado en el artículo.

El entorno de entrenamiento es MATH-12K, un conjunto de problemas matemáticos con 12.000 ejemplos. El artículo describe el método MaxRL como un esquema de RL que se recupera a partir de sus propios rollouts; los rollouts generados durante el entrenamiento se publican como dataset independiente, lo que permite inspeccionar la trayectoria de la política. No se detalla en la información disponible la composición exacta del dataset de entrenamiento, el número de tokens procesados ni si se aplicó RLHF o DPO adicional.

## Capacidades

- Generación de texto autoregresiva con pesos en formato transformers (`AutoModelForCausalLM`).
- Razonamiento matemático: el checkpoint está específicamente afinado con RL sobre el entorno MATH-12K.
- Ajuste fino de política mediante RL: es un modelo de referencia para estudiar el comportamiento de MaxRL.
- Reproducibilidad: los rollouts del entrenamiento están publicados y permiten replicar el análisis.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible explícitamente; el razonamiento matemático sugiere cadenas de razonamiento, pero no se documenta soporte de agentes.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Investigación en algoritmos de RL para LLMs: el checkpoint y sus rollouts permiten reproducir el entrenamiento MaxRL paso a paso y comparar políticas intermedias frente a la final.
- Evaluación de razonamiento matemático: servir como política de referencia para medir el efecto del RL frente al modelo base `sfanm/unified-training` en problemas tipo MATH.
- Fine-tuning posterior en tareas matemáticas: al ser un modelo de 0,76B con licencia Apache 2.0, se puede partir de él para ajustes supervisados adicionales en dominios numéricos.
- Estudio de la dinámica de rollouts: analizar cómo evoluciona la distribución de respuestas generadas por la política a lo largo de 12000 pasos de RL utilizando el dataset de rollouts publicado.
- Prototipado en entornos con recursos limitados: su tamaño (~0,76B parámetros, ~1,5 GB en safetensors) permite inferencia en una única GPU consumer o incluso CPU con cuantización.
- Base para pipelines de investigación en reproducibilidad: al ser una exportación directa de un checkpoint de verl, se integra fácilmente en flujos existentes de entrenamiento con el framework.
- Generación de datasets sintéticos de matemáticas: la política puede usarse para producir soluciones candidatas que luego se filtran por verificación simbólica.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~1,5 GB en FP16/BF16 para pesos; ~3 GB incluyendo KV cache para contextos moderados; ~0,8 GB con cuantización de 8 bits y ~0,5 GB con 4 bits.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para FP16; RTX 3060/4060, RTX 4090, A100 y H100 son sobradamente suficientes. También es viable en CPU con llama.cpp.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna (GTX 1660, RTX 20xx/30xx/40xx) y en GPUs integradas con cuantización.
- Opciones de despliegue: transformers (`AutoModelForCausalLM`), vLLM, llama.cpp (requiere conversión a GGUF), Ollama (tras conversión), TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Unified-0.76B-MATH12K-MaxRL | 0,76B | no disponible | RL (MaxRL) sobre base llama | Apache 2.0 | Hugging Face |
| sfanm/unified-training (base) | 0,76B | no disponible | Modelo base sin RL | Apache 2.0 (segun base) | Hugging Face |
| Qwen2.5-0.5B | 0,5B | 32K tokens (segun ficha publica) | Modelo generalista preentrenado | Apache 2.0 | Hugging Face |
| SmolLM2-360M | 0,36B | 8K tokens (segun ficha publica) | Modelo generalista preentrenado | Apache 2.0 | Hugging Face |

La comparativa con modelos generalistas de tamaño similar es orientativa: Unified-0.76B-MATH12K-MaxRL está especializado en razonamiento matemático vía RL, mientras que los modelos generalistas citados no han sido afinados con RL en MATH-12K y no son directamente intercambiables. Para detalles precisos de contexto y benchmarks de los modelos comparados conviene consultar sus fichas actualizadas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de `sfanm/unified-training` heredará los sesgos del modelo base.
- Riesgo de alucinación: presente como en cualquier modelo de 0,76B; el entrenamiento RL en matemáticas puede no reducir alucinaciones fuera del dominio.
- Limitaciones de contexto: la longitud máxima de contexto no se documenta; conviene verificar en la configuración del tokenizador y del modelo antes de usarlo en producción.
- Limitiaciones de idioma: no se especifican idiomas soportados; el uso principal esperado es en inglés y matemáticas.
- Restricciones de licencia: Apache 2.0 permite uso comercial y modificación, pero conviene conservar avisos de atribución y revisar la licencia del modelo base.
- Caveat de producción: este es un checkpoint intermedio de un experimento de investigación (paso 12000 de un run de RL), no un modelo afinado para instrucciones generales ni alineado con preferencias humanas; el formato de prompt esperado no está documentado.
- El modelo se publica como política del actor; no se incluye en el repositorio crítico, recompensa ni configuración de entrenamiento, solo los pesos exportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rl-rollouts/Unified-0.76B-MATH12K-MaxRL
- Modelo base: https://huggingface.co/sfanm/unified-training
- Dataset de rollouts: https://huggingface.co/datasets/rl-rollouts/Unified-0.76B-MATH12K-MaxRL-rollouts
- Artículo de referencia: *Reinforcement Learning Can Be Recovered From Its Own Rollouts* (arXiv ID pendiente en la model card)
- Framework de entrenamiento: verl (no se enlaza URL específica en la model card)
