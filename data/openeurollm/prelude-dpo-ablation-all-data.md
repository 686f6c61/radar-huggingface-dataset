# openeurollm/prelude-dpo-ablation-all-data

## Resumen

prelude-dpo-ablation-all-data es un checkpoint de investigación publicado por OpenEuroLLM, un consorcio europeo de instituciones académicas y centros de supercomputación. Se trata de un modelo de lenguaje decoder-only de 9.090 millones de parámetros, derivado de la familia Prelude y afinado mediante DPO (Direct Preference Optimization) sobre el checkpoint final de la etapa SFT de prelude-sft-ablation-all-data. Emplea la arquitectura de tipo `qwen3` con 36 capas, atención de consultas agrupadas (32 cabezas de atención y 8 de clave-valor) y un tokenizador propio de OpenEuroLLM de aproximadamente 262.000 entradas.

El modelo forma parte de un experimento de ablación de datos: existen cuatro variantes DPO que parten de configuraciones SFT distintas y que comparten los mismos hiperparámetros de entrenamiento. Esta variante concreta utiliza el mix completo de datos de preferencia (pares de modelado de recompensa, pares Dolci y pares de seguridad), y su nombre hace referencia al mix SFT del modelo de partida, no al de DPO. Es relevante ahora porque documenta de forma transparente el efecto de distintas mezclas de datos en la etapa de alineación, con un conjunto de hiperparámetros y hardware (MareNostrum 5) perfectamente detallados.

No es un modelo final ni un producto listo para producción: es un checkpoint intermedio de una etapa de entrenamiento, publicado bajo licencia Apache 2.0 y orientado a la investigación sobre alineación y composición de datos. Su contexto de entrenamiento alcanza los 16.384 tokens y soporta un modo de razonamiento explícito heredado de la etapa SFT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, tipo `qwen3` |
| Parametros totales | 9.093.567.488 (9,09B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens (longitud máxima de secuencia en entrenamiento) |
| Tipos de cuantizacion | no disponible (el repo publica pesos en safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | no disponible (el mix de preferencia incluye datos en inglés, pero no se declara una lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con 36 capas, tamaño oculto de 4096 y feed-forward de 12288. La atención usa 32 cabezas con grouped-query attention y 8 cabezas de clave-valor. Los embeddings de entrada y salida no están atados. El tokenizador es el de OpenEuroLLM, de aproximadamente 262.000 entradas, con los tokens especiales de Qwen3 y la plantilla de chat en formato Qwen3 (`<|im_start|>` / `<|im_end|>`).

El entrenamiento DPO se aplicó sobre todos los pesos con pérdida sigmoide y beta 0,01, usando como referencia el modelo de partida (cuyas log-probabilidades se calcularon una sola vez antes del entrenamiento). Se realizó una época de 1962 pasos con lotes de 128 pares de preferencia, secuencia máxima de 16.384 tokens, learning rate 1e-6 con decaimiento coseno y warmup del 3 %, optimizador AdamW y precisión bfloat16. El entrenamiento se ejecutó con TRL 1.17.1 (`DPOTrainer`), PyTorch FSDP2, Accelerate y Flash Attention 3 sobre 8 nodos de 4 NVIDIA H100 (64 GB) en MareNostrum 5, con una duración aproximada de 10 horas. La pérdida pasó de 0,693 al inicio a 0,241 al final (media de los últimos 10 pasos).

Los datos de preferencia suman aproximadamente 251.146 pares: 123.073 del subconjunto difícil de pares de modelado de recompensa de Prelude (tau 0,2, descontaminado), 123.073 de Dolci-Instruct-DPO en inglés (descontaminado) y 5.000 pares de seguridad de WildGuardMix (mitad prompts dañinos, mitad benignos). La descontaminación elimina pares cuyo prompt aparece en conjuntos de evaluación, y se descartaron los pares con prompts de 16.384 tokens o más.

## Capacidades

- Generación de texto conversacional multi-turno con plantilla de chat en formato Qwen3.
- Modo de razonamiento explícito: el modelo escribe su razonamiento en un bloque delimitado por etiquetas think antes de la respuesta; se activa o desactiva con `/think` o `/no_think` al final del system prompt, y por defecto razona.
- Razonamiento y resolución de problemas heredados de la etapa SFT, incluyendo matemáticas y lógica.
- Generación de código y respuestas técnicas, gracias al mix de datos SFT y de preferencia.
- Alineación de preferencias orientada a respuestas más útiles y seguras, incluida la mitigación de respuestas dañinas mediante los pares de WildGuardMix.
- Soporte de tool calling / function calling: no disponible (no se documenta en la model card).
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita, aunque el modo de razonamiento facilita cadenas de pasos.
- Capacidades multilingües: no disponible (no se declara lista de idiomas; parte de los datos de preferencia son en inglés).
- Capacidades especiales adicionales (visión, audio): no disponibles.

## Casos de uso

- Investigación sobre alineación con DPO: el modelo sirve como brazo de control en experimentos que comparan mezclas de datos de preferencia, ya que comparte hiperparámetros con las otras tres variantes DPO de la ablación.
- Estudio de la contribución de los pares de seguridad: al incluir WildGuardMix junto con datos de recompensa y Dolci, permite medir el efecto de los datos de seguridad en el comportamiento del modelo frente a las variantes sin ellos.
- Análisis del modo de razonamiento: con las instrucciones `/think` y `/no_think` se puede comparar la calidad de las respuestas con y sin cadena de razonamiento, útil para evaluar el coste y el beneficio del thinking mode en tareas de matemáticas y lógica.
- Evaluación de la descontaminación de datos: al haberse eliminado los prompts presentes en conjuntos de evaluación, es adecuado para medir de forma más limpia la generalización en benchmarks.
- Reproducción de experimentos de alineación: la model card detalla semilla (42), hiperparámetros, software y hardware, lo que facilita reproducir el entrenamiento en clústeres con H100.
- Base para posteriores etapas de investigación: al ser un checkpoint intermedio, puede servir como punto de partida para estudiar etapas adicionales de alineación o para comparar con el modelo SFT de origen.
- Estudio de la estabilidad del entrenamiento DPO: la evolución de la pérdida (0,693 a 0,241) y la configuración con beta 0,01 permiten analizar dinámicas de optimización en modelos de 9B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 18,2 GB solo para los pesos (9,09B parámetros × 2 bytes), más memoria para el contexto y las cachés KV; en la práctica se recomienda al menos 24-32 GB para secuencias largas.
- En cuantización de 8 bits: en torno a 9-10 GB de pesos, más overhead; en 4 bits: en torno a 5-6 GB de pesos, más overhead.
- GPU recomendadas para precisión completa: NVIDIA H100 (64 GB) o A100 (80 GB) para despliegues con contexto largo y concurrencia; una RTX 4090 (24 GB) puede alojar los pesos en bf16 pero con margen limitado para secuencias de 16.384 tokens.
- Cabe en GPU de consumo: sí, en tarjetas con 24 GB o más (RTX 3090, RTX 4090) usando cuantización de 8 o 4 bits; en bf16 es ajustado y depende de la longitud de contexto.
- Opciones de despliegue: transformers (referencia en la model card), text-generation-inference (etiqueta `text-generation-inference` en el repo), vLLM y llama.cpp/Ollama si se generan cuantizaciones GGUF (no publicadas oficialmente).
- Latencia y throughput estimados: no disponibles; el entrenamiento usó 8 nodos de 4 H100 durante unas 10 horas, pero no se documentan métricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| prelude-dpo-ablation-all-data | 9,09B | 16.384 | Apache 2.0 | Checkpoint de ablación DPO con mix completo de datos |
| prelude-sft-ablation-all-data | 9,09B (mismo base) | 16.384 | Apache 2.0 | Modelo SFT de partida, sin etapa DPO |
| prelude-dpo-ablation-minus-dolci-think | 9,09B (mismo base) | 16.384 | Apache 2.0 | Variante DPO sin el mix Dolci en SFT (thinking) |
| prelude-dpo-ablation-minus-dolci-instruct | 9,09B (mismo base) | 16.384 | Apache 2.0 | Variante DPO sin el mix Dolci en SFT (instruct) |

No se dispone de datos de benchmarks para comparar el rendimiento frente a modelos de otras familias; la comparación se limita a las variantes de la misma ablación.

## Limitaciones y advertencias

- Es un checkpoint de investigación de una etapa intermedia de entrenamiento, no un modelo final; no está pensado para uso en producción.
- Sesgos conocidos: no documentados en la model card; los datos de preferencia incluyen Dolci en inglés y pares de seguridad, lo que puede introducir sesgos de dominio e idioma.
- Riesgo de alucinación: presente como en cualquier modelo de lenguaje de esta escala; no se han publicado evaluaciones de fiabilidad factual.
- Limitaciones de contexto: la secuencia máxima de entrenamiento es de 16.384 tokens y las respuestas más largas se truncaron durante el entrenamiento; no se garantiza un comportamiento correcto más allá de esa longitud.
- Limitaciones de idioma: no se declara una lista de idiomas soportados; parte de los datos de preferencia son en inglés, por lo que el rendimiento en otras lenguas es incierto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al ser un checkpoint de investigación la idoneidad para producción no está validada.
- El modo de razonamiento proviene de la etapa SFT y el DPO no usó instrucción de thinking, por lo que el comportamiento del razonamiento tras la alineación puede diferir del esperado.
- No se documentan cuantizaciones oficiales ni resultados de benchmarks, lo que dificulta evaluar su calidad relativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/openeurollm/prelude-dpo-ablation-all-data
- Modelo SFT de partida: https://huggingface.co/openeurollm/prelude-sft-ablation-all-data
- Modelo base de la etapa SFT: https://huggingface.co/openeurollm/prelude-base
- Variante sin Dolci (thinking): https://huggingface.co/openeurollm/prelude-dpo-ablation-minus-dolci-think
- Variante sin Dolci (instruct): https://huggingface.co/openeurollm/prelude-dpo-ablation-minus-dolci-instruct
- Variante sin Dolci (instruct) con anti-degeneración: https://huggingface.co/openeurollm/prelude-dpo-ablation-minus-dolci-instruct-antidegen
