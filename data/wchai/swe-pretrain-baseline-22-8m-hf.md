# wchai/swe-pretrain-baseline-22.8m-hf

## Resumen

`wchai/swe-pretrain-baseline-22.8m-hf` es un modelo de lenguaje entrenado desde cero exclusivamente sobre trazas de agentes de programación (coding-agent traces), sin preentrenamiento general y sin modelo profesor. Lo desarrolla Wenhao Chai como parte del proyecto SWE-PreTrain, cuyo objetivo es estudiar si un modelo pequeño puede aprender competencias de agente de ingeniería de software a partir únicamente de datos de ese dominio. El modelo realiza una pasada sobre la mezcla de entrenamiento SWE-PreTrain de 21 fuentes en ventanas de contexto de 32.768 tokens, lo que suma 64,65 mil millones de tokens bajo el tokenizador de Llama 3.

La arquitectura es un decoder denso de estilo Qwen3 (QK-norm, RoPE, SwiGLU, lm_head no compartido) con una RMSNorm adicional a la salida de cada atención y de cada MLP. Tiene 22,8 millones de parámetros no de embedding y 154,2 millones totales, con el tokenizador de Llama 3 de 128.256 entradas. Es relevante como referencia metodológica: es el baseline "puro" contra el que se comparan variantes del proyecto, y sirve para medir cuánto aprende un modelo de este tamaño solo con datos de agentes.

El resultado es deliberadamente modesto: obtiene 0/91 en el subconjunto subset91 de SWE-bench Verified (pass@1) y un Dev AgenticBPB de 0,173 sobre las 495 sesiones de desarrollo reservadas. Su interés es experimental y de investigación, no de producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder denso estilo Qwen3 (QK-norm, RoPE, SwiGLU, lm_head no compartido, RMSNorm extra en salidas de atención y MLP) |
| Parámetros totales | 154.154.240 |
| Parámetros activos | no disponible (modelo denso) |
| Parámetros no de embedding | 22,8 M |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantización | no disponible (pesos publicados en float32) |
| Idiomas soportados | no disponible |
| Licencia | MIT para los pesos; tokenizador bajo Meta Llama 3 Community License |
| Formato de pesos | safetensors (transformers); checkpoint original `model.pt` en el repo base |

## Arquitectura y entrenamiento

El modelo es un decoder transformer denso con las innovaciones habituales de la familia Qwen3: QK-norm para estabilizar la atención, RoPE para codificación posicional, activación SwiGLU en las MLP y una cabeza de salida independiente (untied lm_head). Añade una RMSNorm extra sobre la salida de cada bloque de atención y de cada bloque MLP, un detalle poco común que presumiblemente busca estabilizar el entrenamiento en un régimen de datos estrecho y muy específico.

El entrenamiento se realizó desde cero, sin preentrenamiento general y sin destilación, con una sola pasada sobre la mezcla SWE-PreTrain de 21 fuentes, en ventanas de 32.768 tokens, acumulando 64,65B tokens bajo el tokenizador de Llama 3. Se ejecutaron 123.311 pasos de entrenamiento y los pesos se publican en float32. No se menciona en la información disponible el uso de RLHF, DPO ni ninguna fase de alineación posterior.

## Capacidades

- Generación de texto en el formato de chat específico de SWE-PreTrain (cabeceras tipo Llama 3 con `start_header_id`).
- Modelado de trazas de agentes de programación: llamadas a herramientas y argumentos en JSON.
- Generación de llamadas a herramientas en el formato de la mezcla de entrenamiento (el modelo está entrenado sobre ellas, aunque su calidad es limitada).
- Razonamiento de un solo paso sobre tareas de reparación de tests y edición de código, dentro de los límites de su tamaño.
- Capacidades multilingües: no disponible; no se documentan.
- No dispone de modo thinking, visión ni audio.
- No hay evidencia publicada de soporte fiable de tool calling en producción ni de razonamiento multi-paso.

## Casos de uso

- Investigación sobre entrenamiento desde cero en dominios estrechos: sirve como baseline reproducible para medir el efecto de cambiar la mezcla de datos, el tamaño o la receta de entrenamiento en modelos de agentes de código.
- Estudio de eficiencia de tokenizadores: al usar el tokenizador de Llama 3 sobre trazas de agentes, permite analizar la relación entre vocabulario y bits por byte en argumentos de herramientas (métrica AgenticBPB).
- Reproducción de experimentos académicos: el repo incluye código de inferencia autocontenido en PyTorch puro, lo que facilita auditar el comportamiento del modelo sin dependencias opacas.
- Pruebas de infraestructura de evaluación de agentes: su tamaño reducido (0,6 GB) permite ejecutarlo en CPU o GPU modesta para validar pipelines de evaluación de SWE-bench antes de escalar a modelos mayores.
- Docencia y divulgación: ejemplo mínimo y completo de un decoder moderno (QK-norm, RoPE, SwiGLU) entrenado de principio a fin, útil para explicar cada componente.
- Análisis de fallos en agentes de código: al obtener 0/91 en SWE-bench Verified subset91, es un caso de estudio sobre los límites de los modelos de 22,8 M de parámetros no de embedding en tareas de ingeniería de software real.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| Dev AgenticBPB (495 sesiones Dev, bits por byte UTF-8 en argumentos JSON de tool calls, menor es mejor) | 0,173 |
| SWE-bench Verified, subset91 (pass@1, temperatura 0,7, un intento por tarea) | 0 / 91 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar.

## Requisitos de hardware

- VRAM estimada: los pesos en float32 ocupan aproximadamente 0,6 GB; la inferencia puede ejecutarse con menos de 1 GB de VRAM en FP32.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria; una RTX 3060, RTX 4090, A100 o H100 son más que suficientes. También funciona en CPU.
- Cabe holgadamente en GPU de consumo, incluidas las de gama baja.
- Opciones de despliegue: transformers con `trust_remote_code=True` y el código `modeling_swe_pretrain.py` incluido; el repo base ofrece `swe_pretrain.models` con kernels rápidos. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. El modelo no tiene KV cache, por lo que la generación recomputa la secuencia completa en cada paso y el coste crece de forma cuadrática con la longitud generada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada, por lo que la comparación cuantitativa no está disponible. Cualitativamente, este modelo se sitúa en la categoría de modelos de agentes de código de tamaño muy reducido (decenas de millones de parámetros), una categoría poco poblada frente a los modelos de código de 1B a 7B parámetros habituales. Su principal diferencia es el entrenamiento exclusivo sobre trazas de agentes, sin preentrenamiento general.

| Modelo | Parámetros totales | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| swe-pretrain-baseline-22.8m-hf | 154,2 M (22,8 M no embedding) | 32.768 | MIT (pesos) | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Rendimiento nulo en SWE-bench Verified subset91 (0/91): no es apto para resolver tareas reales de ingeniería de software.
- Entrenado solo con trazas de agentes, sin preentrenamiento general: carece de conocimiento del mundo y de competencias lingüísticas generales.
- Riesgo alto de alucinación y de generar llamadas a herramientas mal formadas fuera del formato exacto de entrenamiento.
- Idiomas soportados no documentados; no hay garantía de comportamiento correcto en castellano ni en otros idiomas.
- Sin KV cache: generación lenta y coste cuadrático con la longitud; no apto para producción interactiva.
- Licencia de los pesos MIT, pero el tokenizador está bajo Meta Llama 3 Community License, con obligaciones adicionales (ver `LICENSE-Llama-3.txt` y `NOTICE-Llama-3.txt`); revisar antes de uso comercial.
- Modelo de investigación con 0 descargas y 0 likes en el momento de la consulta; sin validación comunitaria.
- Requiere `trust_remote_code=True` para cargar código de inferencia personalizado; auditar antes de ejecutar.

## Enlaces

- Hugging Face: https://huggingface.co/wchai/swe-pretrain-baseline-22.8m-hf
- Repo base con checkpoint original: https://huggingface.co/wchai/swe-pretrain-baseline-22.8m
- Blog: https://wenhaochai.com/blogs/swe-pretrain.html
- Experimentos: https://wenhaochai.com/exps/swe-pretrain.html
- Código y datos: https://github.com/wenhaochai/swe-pretrain
- Foro del proyecto: https://github.com/wenhaochai/swe-pretrain-swarm
