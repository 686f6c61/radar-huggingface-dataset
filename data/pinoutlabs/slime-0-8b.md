# pinoutlabs/slime-0.8B

## Resumen

slime-0.8B es un modelo de lenguaje de pesos abiertos desarrollado por Pinout Labs, obtenido mediante post-entrenamiento (finetune) del modelo base Qwen/Qwen3.5-0.8B. Está orientado a generación de código, matemáticas y razonamiento, y se publica bajo licencia Apache 2.0 en su checkpoint J4-B (29 de diciembre de 2026). Con 752.393.024 parámetros, está diseñado para ejecutarse localmente en hardware modesto.

La propuesta principal del modelo es ofrecer dos modos de operación: un modo "thinking" (activo por defecto) que genera una traza de razonamiento delimitada por etiquetas think antes de la respuesta final, y un modo "non-thinking" que responde directamente. Hereda del modelo base una ventana de contexto nativa de 262.144 tokens, lo que resulta inusualmente amplio para un modelo de menos de mil millones de parámetros.

Su relevancia radica en combinar un tamaño reducido (apto para GPU de consumo e incluso CPU con cuantización Q4_K_M de unos 535 MB) con capacidades de razonamiento y contexto largo, además de distribuirse en múltiples formatos (safetensors BF16, GGUF en BF16/Q8_0/Q4_K_M y Ollama), lo que facilita su evaluación y despliegue por parte de desarrolladores e investigadores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (GGUF: qwen35), 24 capas, hidden size 1024 |
| Parametros totales | 752.393.024 (752M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (nativo) |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M (GGUF); safetensors en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16), GGUF (BF16, Q8_0, Q4_K_M), Ollama; MLX "coming soon" |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura `Qwen3_5ForCausalLM` del modelo base Qwen/Qwen3.5-0.8B, con 24 capas y un tamaño de dimensión oculta de 1024. Se trata de un transformer causal denso (no MoE) con 752.393.024 parámetros en precisión BF16. El checkpoint distribuido es J4-B, un post-entrenamiento del modelo base Qwen/Qwen3.5-0.8B, y hereda de este la ventana de contexto nativa de 262.144 tokens.

La innovación operativa destacable es el doble modo de inferencia: el modo thinking genera una traza de razonamiento delimitada por etiquetas think antes de la respuesta, y el modo non-thinking responde de forma directa. El modo se controla mediante parámetros del chat template (`enable_thinking` en Transformers, `--chat-template-kwargs` en llama.cpp, `--think` en Ollama). No se han publicado en la información disponible detalles sobre el volumen de tokens de entrenamiento, la composición del dataset ni el uso de técnicas concretas de RLHF o DPO.

## Capacidades

- Generación de texto en modo conversacional, con soporte de chat template.
- Razonamiento con traza explícita en modo thinking (etiquetas think) y respuesta directa en modo non-thinking.
- Generación de código, evaluado en HumanEval, HumanEval+, MBPP, MBPP+ y LiveCodeBench v6.
- Matemáticas, evaluado en MATH-500 y GSM8K.
- Razonamiento de conocimiento general, evaluado en MMLU, MMLU-Pro y GPQA-Diamond.
- Seguimiento de instrucciones, evaluado en IFEval.
- Contexto largo nativo de 262.144 tokens, útil para documentos extensos y conversaciones multi-turno largas.
- Muestreo recomendado: temperature 0.7, top_p 0.8, top_k 20.
- No se ha documentado soporte de tool calling, function calling, capacidades de agente, visión ni audio en la información disponible.

## Casos de uso

- Asistente de código local en el IDE: el modelo puede generar y completar funciones en Python y otros lenguajes con un tamaño de 752M parámetros y cuantización Q4_K_M de unos 535 MB, lo que permite ejecutarlo en un portátil sin GPU dedicada para autocompletado y explicación de código.
- Resolución de problemas matemáticos paso a paso: el modo thinking produce una traza de razonamiento antes de la respuesta, adecuado para tutoría educativa donde se quiere mostrar el proceso de resolución (MATH-500 y GSM8K son benchmarks evaluados).
- Análisis de documentos largos: gracias a los 262.144 tokens de contexto nativo, el modelo puede procesar contratos, informes o repositorios completos en una sola pasada, resumiendo o respondiendo preguntas sobre el contenido.
- Chatbot de soporte multi-turno con contexto extenso: la ventana de contexto permite mantener historiales largos de conversación sin truncamiento agresivo, y el modo non-thinking reduce latencia en respuestas directas.
- Evaluación e investigación de técnicas de razonamiento: investigadores pueden comparar sistemáticamente los modos thinking y non-thinking sobre los mismos prompts, ya que el modelo expone ambos modos mediante parámetros de chat template.
- Despliegue en entornos con recursos limitados: mediante Ollama (`ollama run imisbahk/slime`) o llama.cpp con GGUF Q4_K_M, el modelo puede servir en servidores sin GPU o en dispositivos edge para tareas de generación de texto y clasificación simple.
- Prototipado rápido de pipelines de generación: la compatibilidad con Transformers, vLLM (con `--max-model-len 32768` en el ejemplo de la model card) y endpoints compatibles facilita integrarlo en pruebas de concepto antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Los resultados publicados corresponden al mejor valor entre los modos thinking (T) y non-thinking (NT) para cada benchmark. No se proporcionan cifras de modelos comparables en la información disponible.

| Benchmark | slime-0.8B | Modo |
|---|---:|---|
| HumanEval | 37,80 | T |
| HumanEval+ | 34,15 | T |
| MBPP | 48,15 | NT |
| MBPP+ | 40,74 | NT |
| LiveCodeBench v6 | 3,32 | T |
| MATH-500 | 42,20 | T |
| GSM8K | 65,73 | NT |
| MMLU | 53,87 | NT |
| MMLU-Pro | 29,18 | T |
| GPQA-Diamond | no disponible (dato truncado en la información) | no disponible |
| IFEval | no disponible (dato truncado en la información) | no disponible |

Los benchmarks se ejecutaron con decodificación greedy, no con muestreo.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, aproximadamente 1,5 GB de pesos más overhead de activaciones y KV cache (el repo ocupa 1,5 GB); en GGUF Q8_0, alrededor de 0,8-0,9 GB; en Q4_K_M, unos 535 MB.
- GPU recomendadas: cualquier GPU con 2 GB o más de VRAM para BF16; el modelo cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, A100 o H100. También es viable en CPU con llama.cpp u Ollama usando cuantizaciones Q4_K_M o Q8_0.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (incluso integradas con suficiente memoria compartida para Q4_K_M).
- Opciones de despliegue: Transformers (BF16), llama.cpp (GGUF con `--jinja`), Ollama (`imisbahk/slime` o `hf.co/pinoutlabs/slime-0.8B-GGUF:Q4_K_M`), vLLM (`vllm serve pinoutlabs/slime-0.8B --dtype bfloat16 --max-model-len 32768`). MLX para Apple Silicon anunciado como "coming soon".
- Latencia y throughput estimados: no disponibles en la información proporcionada. El modo thinking aumenta el número de tokens generados respecto al modo non-thinking, lo que incrementa la latencia; el ejemplo de la model card usa `num_ctx 8192` por defecto en Ollama y `max_new_tokens=8192` en Transformers.

## Comparativa con modelos similares

No se han publicado comparativas directas con modelos similares en la información disponible. Como referencia estructural, el modelo base declarado es Qwen/Qwen3.5-0.8B, del cual slime-0.8B es un finetune; no se dispone de datos de rendimiento de ese modelo base ni de otros modelos de tamaño comparable en la información proporcionada para establecer una comparación numérica.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| slime-0.8B (Pinout Labs) | 752M | 262.144 | Apache-2.0 | safetensors, GGUF, Ollama |
| Qwen/Qwen3.5-0.8B (modelo base) | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | Hugging Face |
| Otros modelos de ~0.8B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Riesgo de alucinación: como todo modelo de 752M parámetros, la fiabilidad factual es limitada; los benchmarks muestran MMLU de 53,87 y MMLU-Pro de 29,18, lo que indica un conocimiento general moderado-bajo.
- Rendimiento en código avanzado limitado: LiveCodeBench v6 de 3,32 y HumanEval de 37,80 sugieren que no es adecuado para tareas de programación complejas sin supervisión.
- Idiomas soportados: no disponibles en los metadatos; no se puede garantizar un rendimiento multilingüe fuera del inglés sin evaluación adicional.
- Sesgos conocidos: no se han documentado sesgos específicos en la información disponible, pero el modelo hereda los del modelo base Qwen/Qwen3.5-0.8B, no analizados en la model card.
- Modo thinking por defecto: incrementa la latencia y el consumo de tokens; en producción conviene desactivarlo (`enable_thinking=false` o `--think=false`) cuando no se requiera razonamiento explícito.
- Restricciones de licencia: Apache-2.0 permite uso comercial y modificación con atribución y conservación del aviso de licencia; no se han documentado restricciones adicionales.
- Contexto: aunque la ventana nativa es de 262.144 tokens, el ejemplo de despliegue con vLLM usa `--max-model-len 32768` y el Modelfile de Ollama usa `num_ctx 8192`; el rendimiento real con contextos muy largos no está documentado.
- Dato truncado: los resultados de GPQA-Diamond e IFEval no aparecen completos en la información disponible.
- Fecha de publicación reciente (29 de diciembre de 2026) y bajo número de descargas (115), lo que implica poca validación comunitaria.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/pinoutlabs/slime-0.8B
- Hugging Face (GGUF): https://huggingface.co/pinoutlabs/slime-0.8B-GGUF
- Ollama: https://ollama.com/imisbahk/slime
- GitHub: https://github.com/pinoutlabs/slime-0.8B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
