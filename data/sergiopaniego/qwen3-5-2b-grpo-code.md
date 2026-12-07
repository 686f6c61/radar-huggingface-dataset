# sergiopaniego/Qwen3.5-2B-GRPO-Code

## Resumen

Qwen3.5-2B-GRPO-Code es un ajuste fino del modelo base Qwen/Qwen3.5-2B, publicado por el usuario sergiopaniego en Hugging Face. Se trata de un "experto RL" entrenado mediante GRPO (Group Relative Policy Optimization) durante 120 pasos sobre problemas de programación del dataset MBPP, dentro del entorno de código de OpenEnv y con acceso a la herramienta `run_python`. El objetivo es especializar un modelo pequeno en la resolución de tareas de código mediante razonamiento multi-paso y uso de herramientas.

El modelo hereda la arquitectura multimodal del Qwen3.5-2B original (pipeline image-text-to-text, con 2.213.241.664 parámetros totales), aunque las tareas de entrenamiento son exclusivamente de texto. Su relevancia radica en demostrar que un ajuste RL breve y barato sobre un modelo de 2B puede mejorar de forma medible la resolución de problemas de código (pasando de 0.408 a 0.594 de recompensa media en MBPP), sirviendo además como pieza de un pipeline mayor (MOPD) que fusiona varios expertos en un único agente.

Se distribuye bajo licencia Apache 2.0, en formato safetensors y con soporte para transformers, con un tamano de repositorio de 4.4 GB. Es un modelo de nicho, con muy pocas descargas (14) y sin likes, orientado a experimentación e investigación más que a producción directa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivada de Qwen3.5-2B |
| Parametros totales | 2.213.241.664 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer multimodal de 2.2 mil millones de parámetros que procesa entradas de imagen y texto. Sobre esa base se aplicó un ajuste fino con GRPO durante 120 pasos, utilizando el ejemplo `mopd_environments` de TRL. El entrenamiento se realizó en el entorno de código de OpenEnv sobre problemas del dataset MBPP (google-research-datasets/mbpp), con la herramienta `run_python` disponible para el modelo. La recompensa es la proporción de tests ocultos del problema que la sesión final supera.

Una innovación destacable del enfoque es que este modelo está pensado como un "experto" dentro de una metodología mayor (MOPD) que entrena un experto RL por entorno de OpenEnv y los fusiona en un único agente. El entrenamiento se hizo con el modo de razonamiento desactivado (`enable_thinking=False`), es decir, sin etiquetas think. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset más allá de MBPP, ni si hubo fases adicionales de RLHF o DPO.

## Capacidades

- Generación de código en Python orientada a la resolución de problemas tipo MBPP.
- Razonamiento multi-paso con uso de herramientas: invoca `run_python` para ejecutar código y verificar resultados.
- Tool calling / function calling dentro del entorno de ejecución entrenado.
- Comportamiento de agente: el modelo opera en sesiones con un límite de turnos definido en los scripts del ejemplo.
- Capacidad multimodal heredada del modelo base (image-text-to-text), aunque no se entrena ni se evalúa en tareas de visión.
- Entrenado con el modo de razonamiento desactivado; no se emplean etiquetas think en la inferencia prevista.

## Casos de uso

- Resolución automática de problemas de programación: el modelo puede recibir un enunciado tipo MBPP, escribir código Python y validarlo ejecutándolo con `run_python` hasta superar los tests, lo que lo hace adecuado para pipelines de evaluación de código.
- Generación de código con verificación en bucle: integrado en un agente que ejecuta y comprueba el código generado, reduciendo errores antes de entregar la solución.
- Componente de un sistema multi-experto: sirve como "coding expert" dentro del pipeline MOPD de TRL, fusionándose con otros expertos para construir un agente generalista.
- Experimentación en RL aplicado a código: base reproducible para estudiar cómo afecta GRPO y el uso de herramientas al rendimiento en tareas de programación con modelos pequenos.
- Entornos educativos y de investigación: permite analizar trayectorias de razonamiento y uso de herramientas en problemas de dificultad controlada.
- Evaluación comparativa de modelos pequeños: al estar evaluado con un protocolo público (`evaluate.py`), sirve como referencia para comparar estrategias de ajuste RL en modelos de 2B.

## Benchmarks y rendimiento

Resultados publicados en la model card (recompensa media con intervalo bootstrap del 95 %; 61 tareas de SmolDataEnvs `eval_verified` y 257 problemas de MBPP `sanitized`, ninguno usado en entrenamiento):

| Modelo | Data analysis | MBPP |
|---|---|---|
| Qwen3.5-2B (base) | 0.204 [0.137, 0.278] | 0.408 [0.364, 0.455] |
| Data expert | 0.241 [0.168, 0.320] | 0.496 [0.446, 0.545] |
| Coding expert (este modelo) | 0.211 [0.148, 0.278] | 0.594 [0.543, 0.647] |
| MOPD, ambos expertos como teachers | 0.227 [0.154, 0.303] | 0.599 [0.550, 0.649] |
| MOPD, Qwen3.5-9B como teacher | 0.334 [0.238, 0.433] | 0.688 [0.641, 0.735] |

## Requisitos de hardware

- VRAM estimada para inferencia: con 2.2 mil millones de parámetros en safetensors (fp16/bf16), se requieren aproximadamente 4.4-5 GB solo para los pesos, más overhead de activaciones y caché KV; en cuantización de 8 bits bajaría a unos 2.5-3 GB y en 4 bits a unos 1.5-2 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: A100 o H100 para el entrenamiento (el ejemplo usa `--flavor a100-large`); para inferencia, cualquier GPU con al menos 8 GB de VRAM.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090, siempre que se use cuantización o fp16 con contexto moderado.
- Opciones de despliegue: el autor indica servir con vLLM usando `--language-model-only`; también es compatible con transformers. No se documentan integraciones con llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MBPP (recompensa) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-GRPO-Code | 2.2B | no disponible | 0.594 | Apache 2.0 | Hugging Face |
| Qwen3.5-2B (base) | 2.2B | no disponible | 0.408 | Apache 2.0 | Hugging Face |
| Data expert (mismo pipeline) | 2.2B | no disponible | 0.496 | Apache 2.0 | Hugging Face |
| MOPD con Qwen3.5-9B como teacher | no disponible (teacher 9B) | no disponible | 0.688 | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoría fuera de los publicados en la model card.

## Limitaciones y advertencias

- Especialización estrecha: entrenado únicamente sobre MBPP y con la herramienta `run_python`; su rendimiento fuera de ese dominio no está validado.
- Entrenado con el modo de razonamiento desactivado; no se espera que use etiquetas think ni cadenas de razonamiento largas.
- Riesgo de alucinación y de código incorrecto: el modelo puede generar soluciones que fallen los tests ocultos; la recompensa media en MBPP es 0.594, no un rendimiento perfecto.
- Las tareas de entrenamiento son solo de texto, aunque el modelo base sea multimodal; no hay evidencia de calidad en tareas de visión.
- Idiomas soportados no documentados; el entrenamiento se realizó sobre problemas en inglés.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-2B debe verificarse por separado para cumplir sus términos.
- Modelo de nicho con muy pocas descargas (14) y sin validación comunitaria; no recomendado como dependencia de producción sin evaluación propia.
- Se desconoce la longitud de contexto efectiva y el comportamiento con prompts largos.
- Los resultados de búsqueda web proporcionados no contienen información relevante sobre este modelo (solo resultados no relacionados), por lo que no se añaden fuentes adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sergiopaniego/Qwen3.5-2B-GRPO-Code
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset MBPP: https://huggingface.co/datasets/google-research-datasets/mbpp
- Ejemplo de entrenamiento TRL (`mopd_environments`): https://github.com/huggingface/trl/tree/main/examples/mopd_environments
- Script de evaluación: https://github.com/huggingface/trl/tree/main/examples/mopd_environments/evaluate.py
