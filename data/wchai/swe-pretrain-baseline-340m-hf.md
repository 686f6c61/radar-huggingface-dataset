# wchai/swe-pretrain-baseline-340m-hf

## Resumen

`wchai/swe-pretrain-baseline-340m-hf` es un modelo de lenguaje de 602,5 millones de parámetros totales (339,8 millones no de embedding) entrenado desde cero por Wenhao Chai exclusivamente sobre trazas de agentes de código, sin preentrenamiento general y sin modelo profesor. Forma parte del proyecto SWE-PreTrain, cuyo objetivo es estudiar si un modelo pequeño puede aprender comportamientos agénticos de ingeniería de software (edición de ficheros, invocación de herramientas, lectura de tests fallidos) cuando el corpus de entrenamiento se limita a ese dominio.

El modelo emplea una arquitectura decoder densa de estilo Qwen3 con QK-norm, RoPE, SwiGLU y `lm_head` no atado, a la que añade una RMSNorm extra a la salida de cada bloque de atención y de cada MLP. Usa el tokenizador de Llama 3 (128.256 tokens) y se entrenó en ventanas de 32.768 tokens sobre 64,65 mil millones de tokens de la mezcla de 21 fuentes de SWE-PreTrain, durante 61.655 pasos en float32.

Es relevante ahora porque documenta un punto de referencia reproducible para el entrenamiento de agentes de código a pequeña escala: publica métricas específicas de dominio (AgenticBPB sobre argumentos JSON de llamadas a herramientas y pass@1 en un subconjunto de 91 tareas de SWE-bench Verified) y libera pesos, receta y datos bajo licencia MIT, lo que permite replicar y comparar variantes con profesor, con preentrenamiento general o con arquitecturas alternativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder denso estilo Qwen3 (QK-norm, RoPE, SwiGLU, RMSNorm extra en salida de atencion y MLP, lm_head no atado) |
| Parametros totales | 602.509.312 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en float32; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible (entrenado sobre trazas de codigo y agentes; sin declaracion de idiomas) |
| Licencia | MIT para los pesos; tokenizador bajo Meta Llama 3 Community License |
| Formato de pesos | safetensors (transformers), mas checkpoint original `model.pt` en el repo base |

## Arquitectura y entrenamiento

El modelo es un decoder transformer denso con 339,8 millones de parámetros no de embedding y 602,5 millones totales, dominado por la matriz de embedding y la proyección de salida del tokenizador Llama 3 (128.256 entradas). Incorpora QK-norm, embeddings rotatorios (RoPE), activación SwiGLU y una RMSNorm adicional sobre la salida de cada subcapa de atención y de cada MLP, un patrón habitual en modelos recientes para estabilizar el entrenamiento profundo. El `lm_head` está desacoplado del embedding de entrada.

El entrenamiento es deliberadamente restringido: una sola pasada sobre la mezcla SWE-PreTrain de 21 fuentes, 64,65 mil millones de tokens bajo el tokenizador Llama 3, en ventanas de 32.768 tokens y durante 61.655 pasos en float32. No hay preentrenamiento general previo ni destilación desde un modelo profesor; el objetivo es medir cuánto conocimiento agéntico de software se puede adquirir solo con datos del dominio. La model card no documenta fases de RLHF, DPO ni ajuste supervisado posteriores. Una limitación técnica destacable es que la implementación de referencia no incluye KV cache: la generación recalcula la secuencia completa en cada paso, lo que penaliza fuertemente el throughput en inferencia.

## Capacidades

- Generación de texto en formato de chat SWE-PreTrain (cabeceras tipo Llama 3 con `start_header_id` y `end_header_id`).
- Emisión de llamadas a herramientas en JSON, evaluada explícitamente mediante AgenticBPB sobre los argumentos de esas llamadas.
- Razonamiento agéntico de varios pasos orientado a tareas de ingeniería de software: localizar tests fallidos, proponer ediciones y encadenar acciones.
- Comprensión de código y parches dentro de repositorios, en el subconjunto subset91 de SWE-bench Verified.
- Soporte de tool calling y function calling en el formato específico del proyecto (no en el formato genérico de OpenAI).
- Capacidades multilingües: no disponibles; el corpus es de trazas de código y no se declara cobertura de idiomas naturales.
- No se documentan modo thinking, visión ni audio.

## Casos de uso

- Investigación sobre entrenamiento de agentes desde cero: sirve como línea base controlada para medir el efecto de añadir preentrenamiento general, un profesor o más datos de dominio, gracias a que la receta y los datos son públicos.
- Evaluación de representaciones de código en modelos pequeños: el modelo permite estudiar qué aprende un transformer de 340 millones de parámetros no de embedding cuando solo ve trazas de agentes, usando AgenticBPB como métrica sensible al dominio.
- Generación de llamadas a herramientas en pipelines de experimentación: su formato de chat y su entrenamiento en JSON de tool calls lo hacen adecuado para probar parsers y esquemas de validación de argumentos antes de escalar a modelos mayores.
- Reproducción de resultados de SWE-bench en subconjuntos pequeños: con subset91 se puede ejecutar un ciclo completo de evaluación agéntica en hardware modesto y comparar recetas.
- Estudio de eficiencia de tokenizadores: al usar el tokenizador Llama 3 con 128.256 entradas sobre código, permite analizar el coste en parámetros de embedding frente al rendimiento en tareas de software.
- Docencia y divulgación: un modelo de 2,4 GB de repositorio que se carga con `transformers` y `trust_remote_code=True` es viable para demostrar en clase el ciclo completo de un agente de código, siempre que se acepte la ausencia de KV cache.
- Base para ablaciones de arquitectura: la inclusión de RMSNorm extra en salidas de atención y MLP facilita comparar variantes de normalización en modelos pequeños entrenados en dominio.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| Dev AgenticBPB (495 sesiones Dev) | bits por byte UTF-8 en argumentos JSON de tool calls (menor es mejor) | 0,1026 |
| SWE-bench Verified, subset91 | pass@1 (1 intento, temperatura 0,7) | 15 / 91 (16,5 %) |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni comparaciones directas con otros modelos.

## Requisitos de hardware

- VRAM estimada en float32: aproximadamente 2,4 GB solo para pesos (602,5 M de parámetros x 4 bytes), más activaciones; el repositorio ocupa 2,4 GB.
- En bfloat16 (el modo que usa el autor en CUDA para activaciones) los pesos rondan 1,2 GB, aunque la model card indica pesos en float32.
- Cabe holgadamente en GPU de consumo: RTX 3060 12 GB, RTX 4070, RTX 4090, así como en GPUs de datacenter A100 y H100 sin problema de memoria.
- Despliegue: la vía documentada es `transformers` con `trust_remote_code=True` y el fichero `modeling_swe_pretrain.py` (PyTorch puro, sin kernels personalizados). No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, y la ausencia de KV cache hace improbable un despliegue eficiente en esos motores sin modificaciones.
- Latencia y throughput: no disponibles; la recomputación completa de la secuencia en cada paso de generación implica un coste cuadrático en la longitud y desaconseja usos interactivos con contextos largos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| swe-pretrain-baseline-340m-hf | 602,5 M totales (339,8 M no embedding) | 32.768 | Entrenamiento desde cero solo en trazas de agentes de código | MIT (pesos), Llama 3 para tokenizador | Hugging Face |
| Qwen2.5-Coder-0.5B | 0,5 B | 32.768 | Preentrenamiento general de código y texto | Apache-2.0 | Hugging Face |
| SmolLM2-360M | 360 M | 8.192 | Preentrenamiento general de texto | Apache-2.0 | Hugging Face |

No se dispone en la informacion proporcionada de resultados de benchmarks comparables entre estos modelos; la comparación se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre trazas de agentes de código: se espera un rendimiento muy pobre fuera del dominio de ingeniería de software y en lenguaje natural general.
- Riesgo alto de alucinación en código y en argumentos de herramientas, dado el tamaño reducido y la ausencia de preentrenamiento general.
- Sin KV cache en la implementación de referencia: la generación es lenta y escala mal con la longitud de contexto, lo que limita su uso en producción.
- No se declaran idiomas soportados; no hay evidencia de capacidad multilingüe en lenguas naturales.
- La licencia MIT cubre los pesos, pero el tokenizador está bajo Meta Llama 3 Community License, con obligaciones adicionales (incluido el aviso "Built with Meta Llama 3") que deben revisarse antes de un uso comercial.
- El formato de chat es específico del proyecto (cabeceras estilo Llama 3 y formato SWE-PreTrain); no es compatible directamente con plantillas de otros ecosistemas.
- El resultado de 15/91 en subset91 es una métrica de un subconjunto reducido con un solo intento por tarea, por lo que la varianza es alta y no debe extrapolarse a SWE-bench completo.
- Modelo de investigación con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni de validación independiente.

## Enlaces

- Hugging Face: https://huggingface.co/wchai/swe-pretrain-baseline-340m-hf
- Checkpoint original: https://huggingface.co/wchai/swe-pretrain-baseline-340m
- Blog: https://wenhaochai.com/blogs/swe-pretrain.html
- Experimentos: https://wenhaochai.com/exps/swe-pretrain.html
- Codigo y datos: https://github.com/wenhaochai/swe-pretrain
- Foro del proyecto: https://github.com/wenhaochai/swe-pretrain-swarm
