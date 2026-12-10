# sergiopaniego/Qwen3.5-2B-GRPO-Code

## Resumen

Qwen3.5-2B-GRPO-Code es un ajuste fino del modelo base Qwen/Qwen3.5-2B realizado por sergiopaniego mediante aprendizaje por refuerzo con GRPO (Group Relative Policy Optimization). El entrenamiento se llevó a cabo durante 120 pasos sobre problemas del dataset MBPP dentro del entorno de codificación de OpenEnv, utilizando la herramienta `run_python` como único mecanismo de interacción. La recompensa optimizada es la proporción de tests ocultos que la sesión final del agente consigue superar.

El modelo resultante es un "experto" especializado en resolución de problemas de código mediante ejecución de Python, pensado para integrarse en pipelines de agentes que combinan varios expertos entrenados por separado y los fusionan con MOPD (Multi-Objective Policy Distillation). Se distribuye bajo licencia Apache 2.0, con pesos en safetensors y compatibilidad con la librería transformers y con vLLM.

Con 2.213.241.664 parámetros (aproximadamente 2,2 mil millones) y un repositorio de 4,4 GB, es un modelo compacto que puede desplegarse en hardware modesto. Su relevancia radica en que demuestra cómo el RL con entornos reales de ejecución mejora de forma medible el rendimiento en tareas de código respecto al modelo base, sin necesidad de un modelo mayor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5), ajuste fino con GRPO sobre el modelo base Qwen/Qwen3.5-2B |
| Parametros totales | 2.213.241.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el modelo base admite las cuantizaciones habituales de la familia Qwen) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer denso de aproximadamente 2,2 mil millones de parámetros. Sobre esa base se aplicó GRPO durante 120 pasos utilizando el ejemplo `mopd_environments` de TRL, que entrena un experto de RL por cada entorno de OpenEnv. El entorno empleado es `coding_env`, con la herramienta `run_python` disponible para que el agente ejecute código y observe el resultado.

La señal de recompensa es la fracción de tests ocultos del problema MBPP que pasa la sesión final del agente, lo que convierte el entrenamiento en un proceso orientado directamente a la corrección funcional del código generado y ejecutado. El entrenamiento se realizó con el modo de razonamiento desactivado (`enable_thinking=False`), de modo que el modelo no genera etiquetas think en producción. El modelo está pensado como pieza de un conjunto mayor: el flujo MOPD entrena varios expertos (por ejemplo, uno de análisis de datos y otro de código) y los fusiona en un único agente mediante destilación multiobjetivo.

## Capacidades

- Generación de código Python orientada a resolver problemas de programación tipo MBPP.
- Uso de herramientas (tool calling) mediante la herramienta `run_python` del entorno de codificación.
- Razonamiento multi-paso dentro de una sesión de agente: escribir código, ejecutarlo, leer la salida y corregir.
- Capacidad multimodal heredada del pipeline image-text-to-text del modelo base (entrada de imagen y texto), aunque el entrenamiento se realizó exclusivamente con tareas de texto.
- Modo de razonamiento desactivado por defecto, según la configuración de entrenamiento.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Resolución automática de problemas de programación: el modelo escribe código Python, lo ejecuta con `run_python` y corrige según los errores observados, lo que lo hace adecuado para entornos de evaluación tipo MBPP o plataformas de práctica.
- Agente de depuración iterativa: dado un fragmento de código y una salida de error, el modelo puede proponer una corrección, ejecutarla y verificar el resultado dentro del mismo bucle de sesión.
- Componente de un sistema multi-experto: se puede combinar con otros expertos (por ejemplo, de análisis de datos) mediante MOPD para construir un agente generalista, tal como propone el flujo de entrenamiento del autor.
- Automatización de tareas de scripting: generación y validación de scripts cortos de Python en pipelines internos, aprovechando que el modelo ejecuta el código antes de devolver la respuesta final.
- Evaluación comparativa de técnicas de RL: sirve como referencia reproducible para medir el efecto de GRPO con entornos de ejecución frente al modelo base, dado que el autor publica los scripts de entrenamiento y evaluación.
- Prototipado en hardware limitado: con 2,2 mil millones de parámetros, es viable para experimentación local en una sola GPU consumer, lo que facilita probar flujos de agentes con tool calling sin infraestructura grande.

## Benchmarks y rendimiento

Resultados publicados por el autor. La recompensa media se mide con intervalo de bootstrap del 95 % sobre las tareas: 61 tareas de SmolDataEnvs `eval_verified` (16 ejecuciones cada una, proporción de respuestas correctas) y 257 problemas del test `sanitized` de MBPP (2 ejecuciones cada uno, proporción de tests ocultos superados). Ninguno de los dos conjuntos se usó para entrenar.

| Modelo | Data analysis | MBPP |
|---|---|---|
| Qwen3.5-2B (base) | 0.191 [0.130, 0.256] | 0.387 [0.342, 0.432] |
| Data expert | 0.247 [0.173, 0.322] | 0.512 [0.464, 0.560] |
| Coding expert (este modelo) | 0.201 [0.136, 0.273] | 0.548 [0.498, 0.600] |
| GRPO en ambos entornos | 0.241 [0.169, 0.315] | 0.576 [0.527, 0.622] |
| MOPD, ambos expertos como profesores | 0.253 [0.178, 0.333] | 0.575 [0.524, 0.624] |
| MOPD, Qwen3.5-9B como profesor | 0.323 [0.227, 0.421] | 0.687 [0.641, 0.732] |

El modelo mejora al base en MBPP (0.548 frente a 0.387) y se mantiene prácticamente igual en análisis de datos, lo que confirma su especialización en código.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (bf16): en torno a 4,5 GB solo para pesos, más memoria para caché KV y activaciones; con cuantización de 8 bits bajaría a unos 2,5 GB y con 4 bits a unos 1,5 GB (estimaciones a partir del número de parámetros, no publicadas por el autor).
- GPU recomendadas: A100 o H100 para entrenamiento y evaluación a escala; RTX 4090, RTX 3090 o similares para inferencia en bf16.
- Cabe en GPU consumer: sí, en tarjetas con al menos 8 GB de VRAM en bf16 y en tarjetas de 4-6 GB con cuantización.
- Opciones de despliegue: vLLM, con el comando indicado por el autor (`vllm serve sergiopaniego/Qwen3.5-2B-GRPO-Code --language-model-only`); también es compatible con transformers y, presumiblemente, con llama.cpp u Ollama si se generan pesos GGUF (no publicados).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MBPP (test sanitized) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-GRPO-Code | 2,21 B | no disponible | 0.548 | Apache 2.0 | Hugging Face |
| Qwen3.5-2B (base) | ~2 B | no disponible | 0.387 | Apache 2.0 | Hugging Face |
| Data expert (mismo flujo GRPO) | ~2 B | no disponible | 0.512 | Apache 2.0 | Hugging Face |
| MOPD con Qwen3.5-9B como profesor | ~2 B (destilado) | no disponible | 0.687 | Apache 2.0 | Hugging Face |

La comparación se limita a los modelos del mismo flujo experimental publicado por el autor; no se dispone de datos de benchmarks frente a otros modelos de la misma categoría.

## Limitaciones y advertencias

- Especialización estrecha: entrenado solo con problemas MBPP y la herramienta `run_python`; su rendimiento fuera de ese dominio (otros lenguajes, otras herramientas) no está evaluado.
- El modelo base es multimodal, pero el ajuste se hizo con tareas de texto; no hay evidencia de que las capacidades de visión se conserven intactas.
- Riesgo de alucinación en la generación de código: el modelo puede producir soluciones plausibles que fallen tests ocultos, como refleja la recompensa de 0.548 en MBPP.
- Sesgos: no se documentan sesgos específicos, pero hereda los del modelo base Qwen3.5-2B, no analizados en la model card.
- Idiomas soportados no documentados; el entrenamiento se realizó en inglés (MBPP).
- Licencia Apache 2.0, que permite uso comercial, pero sin garantías del autor sobre el rendimiento en producción.
- El modelo se entrenó con el razonamiento desactivado; activar el modo de pensamiento podría degradar el comportamiento aprendido.
- No se publican datos de longitud de contexto, cuantizaciones probadas ni latencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sergiopaniego/Qwen3.5-2B-GRPO-Code
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset MBPP: https://huggingface.co/datasets/google-research-datasets/mbpp
- Ejemplo de entrenamiento TRL `mopd_environments`: https://github.com/huggingface/trl/tree/main/examples/mopd_environments
- Script de evaluación: https://github.com/huggingface/trl/tree/main/examples/mopd_environments/evaluate.py
