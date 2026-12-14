# pprt03/Qwen3-4B-Weight-Space

## Resumen

Qwen3-4B Weight Space es un ajuste fino (fine-tuning) del modelo Qwen3-4B-Instruct-2507 desarrollado por el usuario pprt03 para la competición White Circle Halo, en la pista de post-entrenamiento `ft-hf`. El modelo está especializado en una tarea muy concreta: manipular redes neuronales ReLU de pequeño tamaño directamente en el espacio de pesos, leyendo sus pesos representados como texto. No es un modelo de propósito general, sino una herramienta de interpretabilidad orientada a tareas de análisis y reparación de redes neuronales.

Con 4.022.468.096 parámetros y una arquitectura transformer heredada de Qwen3-4B-Instruct-2507, el modelo ha sido entrenado mediante SFT (supervised fine-tuning) con el entrenador de Halo sobre 24.000 soluciones exactas generadas por código. Resuelve tareas como calcular la salida de una red, descompilar una red a la función booleana que computa, localizar y corregir un peso defectuoso, identificar el disparador de una puerta trasera (backdoor) en una unidad, o escribir los pesos de una red para una regla dada.

Su relevancia es acotada pero específica: se trata de un experimento de interpretabilidad mecanicista aplicada a modelos pequeños, donde el modelo aprende a razonar sobre la estructura interna de redes neuronales en lugar de sobre texto convencional. La licencia Apache 2.0 y el formato safetensors facilitan su reutilización, aunque su nicho de aplicación es muy restringido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer denso de aproximadamente 4.000 millones de parámetros, y se ajusta mediante SFT con el entrenador de Halo. El entrenamiento se realizó durante 2 épocas sobre 2 GPUs H100, utilizando un conjunto de 24.000 soluciones exactas generadas por código (archivo `traces.jsonl` del dataset `pprt03/weight-space-programming`). No se menciona el uso de RLHF ni DPO; el proceso es exclusivamente de supervisión sobre trazas resueltas.

La innovación principal no reside en la arquitectura, sino en el dominio de entrenamiento: el modelo aprende a operar sobre representaciones textuales de los pesos de redes ReLU pequeñas, realizando tareas de cómputo, descompilación a funciones booleanas, depuración de pesos y análisis de backdoors. Los prompts emplean el mensaje de sistema "Reason step by step, then give the final answer in \boxed{}." (etiquetas think no mencionadas explícitamente en la model card). No se detallan técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Cálculo de la salida de una red ReLU pequeña a partir de sus pesos escritos como texto.
- Descompilación de una red a la función booleana que computa.
- Localización y corrección de un peso defectuoso en una red.
- Identificación del disparador (trigger) de una unidad con backdoor.
- Escritura de los pesos de una red para una regla dada.
- Razonamiento paso a paso con formato de respuesta final en `\boxed{}`.
- No se documentan capacidades de tool calling, agentes multi-paso, visión, audio ni multilingüismo general.

## Casos de uso

- Auditoría de interpretabilidad: el modelo puede analizar los pesos de una red ReLU pequeña y descompilarla a su función booleana equivalente, lo que facilita la verificación formal de su comportamiento en entornos de investigación.
- Depuración de redes neuronales: dado un peso corrupto o mal entrenado, el modelo localiza el parámetro defectuoso y propone su corrección, útil en pipelines de control de calidad de modelos pequeños.
- Detección de backdoors: el modelo identifica el disparador de una unidad con puerta trasera, lo que permite auditar redes sospechosas en contextos de seguridad de modelos.
- Ingeniería inversa de funciones: a partir de una regla booleana deseada, el modelo genera los pesos de una red que la implementa, útil para prototipado rápido de circuitos neuronales.
- Educación e investigación: sirve como herramienta didáctica para estudiar cómo los transformers razonan sobre representaciones de pesos, en cursos de interpretabilidad mecanicista.
- Evaluación de competiciones: diseñado para ser puntuado con el script `eval_weight_space.py` del fork de Halo, permite reproducir y comparar resultados en la pista `ft-hf` de la White Circle Halo Competition.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; para un modelo de 4.000 millones de parámetros en safetensors, se requiere aproximadamente 8 GB en FP16 y alrededor de 4-5 GB en cuantización de 8 bits, aunque estos valores son estimaciones generales no confirmadas por el autor.
- GPU recomendadas: el entrenamiento se realizó en 2×H100; para inferencia, una GPU con al menos 8-10 GB de VRAM es suficiente en FP16.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090, aunque no está confirmado por el autor.
- Opciones de despliegue: no se especifican; al ser safetensors, es compatible con vLLM, TGI, llama.cpp (previa conversión a GGUF) y Ollama (previa conversión).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B Weight Space | 4.022 M | no disponible | Interpretabilidad en espacio de pesos | Apache 2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | ~4.000 M | no disponible | Propósito general, instrucciones | Apache 2.0 | Hugging Face |
| Modelos de interpretabilidad mecanicista (p. ej. variantes de GPT-2 small) | variable | variable | Análisis de circuitos | variable | variable |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en tareas de manipulación de pesos de redes ReLU pequeñas; su rendimiento en tareas de propósito general no está documentado y probablemente sea degradado respecto al modelo base.
- No se documentan sesgos conocidos, pero al ser un fine-tuning sobre un dataset generado por código, puede heredar sesgos del modelo base Qwen3-4B-Instruct-2507.
- Riesgo de alucinación: en tareas de descompilación o corrección de pesos, el modelo podría generar respuestas plausibles pero incorrectas; se recomienda validación con el script de evaluación oficial.
- Limitaciones de contexto e idioma: no se especifican la longitud de contexto ni los idiomas soportados; la model card está en inglés y el entrenamiento se realizó sobre trazas en inglés.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen3-4B-Instruct-2507 también es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- Caveat para producción: al ser un modelo de competición con 0 descargas y 0 likes, no ha sido validado por la comunidad; su uso en producción requiere evaluación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/pprt03/Qwen3-4B-Weight-Space
- Dataset de entrenamiento: https://huggingface.co/datasets/pprt03/weight-space-programming
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Script de evaluación: `scripts/after_training/eval_weight_space.py` del fork de Halo (no se proporciona URL directa en la informacion disponible)
