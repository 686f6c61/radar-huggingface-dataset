# simaai/Llama-3.1-Swallow-8B-Instruct-v0.5-GPTQ-a16w4

## Resumen

Llama-3.1-Swallow-8B-Instruct-v0.5-GPTQ-a16w4 es un artefacto de despliegue compilado por SiMa.ai para su plataforma de inferencia en el borde Modalix. No se trata de un checkpoint en formato Transformers, sino de un binario precompilado que empaqueta los pesos del modelo Llama-3.1-Swallow-8B-Instruct-v0.5 (desarrollado originalmente por Tokyo Tech LLM) tras un proceso de cuantización GPTQ a INT4 y una compilación específica para el hardware de SiMa.ai.

El modelo subyacente es un transformer denso de 8.000 millones de parametros derivado de Meta Llama 3.1, con ajuste fino orientado a mejorar las capacidades en japones sin degradar el rendimiento en ingles. La variante aqui publicada aplica cuantización A16W4 (activaciones en BF16, pesos de lenguaje en INT4) con excepciones de precisión mixta heredadas del checkpoint pre-cuantizado, y limita la ventana de contexto a 4.096 tokens en la compilación distribuida.

Su relevancia es acotada pero específica: permite ejecutar un modelo de 8B en un dispositivo de borde con aceleración dedicada, con latencias de primer token de 0,23 s para entradas de 128 tokens y tasas de generación en torno a 12 tokens por segundo. Es un artefacto pensado para integradores de la plataforma Modalix, no para uso general con vLLM, llama.cpp u Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.1 Swallow) |
| Parametros totales | 8B |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 4096 tokens (compilacion distribuida); recompilable a 8192 |
| Tipos de cuantizacion | A16W4: activaciones BF16, pesos INT4, con excepciones de precision mixta; pre-cuantizado con GPTQ |
| Idiomas soportados | japones (ja), ingles (en) |
| Licencia | llama-3.3-and-gemma-terms (terminos combinados de Llama 3.3 y Gemma) |
| Formato de pesos | Artefactos compilados para SiMa.ai Modalix (no Transformers, no safetensors cargable, no GGUF) |
| Tamano del repositorio | 20,9 GB |
| Libreria | llima |
| Pipeline | text-generation |
| Modelo base | simaai/Llama-3.1-Swallow-8B-Instruct-v0.5-GPTQ-Safetensors |
| Modelo fuente | tokyotech-llm/Llama-3.1-Swallow-8B-Instruct-v0.5 |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La arquitectura corresponde a Llama 3.1 en su variante de 8B parametros: transformer denso con atención por grupos (GQA) y las innovaciones estándar de la familia Llama 3.1. Sobre esa base, Tokyo Tech LLM aplicó un ajuste fino continuado para reforzar el japonés manteniendo el inglés, dando lugar a la serie Swallow v0.5. No se dispone en la información proporcionada de detalles sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO en la instrucción.

La cadena de transformación hasta este repositorio tiene tres etapas: primero un checkpoint pre-cuantizado con GPTQ (publicado como simaai/Llama-3.1-Swallow-8B-Instruct-v0.5-GPTQ-Safetensors), después una compilación con el SiMa Model Compiler y el entorno de compilación LLiMa, y finalmente el empaquetado con contexto fijo de 4.096 tokens. El script `compile.sh` incluido permite reconstruir el artefacto con `--max_num_tokens 8192` para duplicar la ventana, a costa de mayor memoria de caché KV, que debe caber en el dispositivo objetivo.

## Capacidades

- Generación de texto conversacional en japones e inglés, heredada del ajuste de instrucción de Swallow v0.5.
- Razonamiento y respuesta a instrucciones en formato chat (modelo de la familia Instruct).
- Capacidades de código y matemáticas propias de Llama 3.1 8B, no verificadas en esta compilación concreta.
- Ejecución local en dispositivo de borde Modalix mediante el runtime Neat y la CLI `llima`.
- Servicio mediante APIs compatibles con OpenAI u Ollama a través del flujo GenAI server de SiMa.ai.
- Integración con la aplicación de demostración GenAI Multimodal Assistant de SiMa.ai.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión ni audio en la información disponible.
- No se documenta modo de razonamiento extendido ni etiquetas think en esta variante.

## Casos de uso

- Asistentes conversacionales embebidos en japones: el modelo permite atender diálogos multi-turno en dispositivos Modalix sin conexión a la nube, con contexto de 4.096 tokens suficiente para conversaciones de atención al cliente de extensión moderada.
- Procesamiento de documentos en el borde: resumen y extracción de información de textos en japonés e inglés directamente en el dispositivo, evitando enviar datos sensibles a servidores externos.
- Traducción asistida ja-en y en-ja en entornos con conectividad limitada, aprovechando el ajuste bilingüe de Swallow y la latencia de primer token inferior a 0,25 s para entradas cortas.
- Generación de borradores y respuestas en aplicaciones industriales o de campo donde el hardware Modalix ya está desplegado y se requiere inferencia local determinista.
- Prototipado de interfaces de voz o texto en dispositivos de borde: con 12 tokens/s de generación sostenida, es viable para respuestas de hasta 100-200 tokens con latencias aceptables en interacción humana.
- Validación de pipelines de despliegue en la plataforma SiMa.ai: sirve como modelo de referencia para verificar la instalación del runtime Neat, la CLI `llima` y el servidor GenAI compatible con OpenAI antes de integrar modelos propios.
- Evaluación comparativa de cuantización INT4 en hardware dedicado: útil para medir la degradación de calidad de A16W4 frente al checkpoint GPTQ en prompts representativos del dominio objetivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento son mediciones de inferencia en Modalix con MoLE, batch size 1, cuatro muestras por longitud de entrada y `max_new_tokens=128`:

| Tokens de entrada | TTFT medio (s) | Tasa de generacion media (tokens/s) |
|---:|---:|---:|
| 128 | 0,23 | 12,72 |
| 256 | 0,43 | 12,69 |
| 512 | 0,86 | 12,48 |
| 1024 | 1,75 | 12,13 |
| 2048 | 3,82 | 10,65 |
| 3072 | 6,78 | 10,33 |

El TTFT incluye el prefill del modelo de lenguaje y el primer token generado; la tasa de generación se mide a partir del segundo token.

## Requisitos de hardware

- Hardware obligatorio: dispositivo SiMa.ai Modalix. Los artefactos no se pueden cargar directamente con Hugging Face Transformers ni con runtimes genéricos.
- Software requerido: CLI de SiMa.ai, runtime Neat (que incluye el runtime LLiMa) y, opcionalmente, la CLI de Hugging Face para descargar el modelo en un host antes de copiarlo.
- Almacenamiento: el repositorio ocupa 20,9 GB; la ruta por defecto de modelos es `/media/nvme/llima/models`, configurable mediante la variable `LLIMA_MODELS_PATH`.
- VRAM: no disponible; la memoria disponible viene determinada por el dispositivo Modalix, no por una GPU convencional.
- GPU de consumo (RTX 4090, etc.): no aplicable, este artefacto no está pensado para GPU de escritorio.
- Opciones de despliegue: `llima run <modelo>`, servidor GenAI con APIs compatibles con OpenAI u Ollama, y la aplicación GenAI Multimodal Assistant. No se soportan vLLM, llama.cpp, Ollama nativo ni TGI.
- Latencia y throughput: TTFT de 0,23 s a 128 tokens de entrada y 12,72 tokens/s de generación; con 3.072 tokens de entrada, TTFT de 6,78 s y 10,33 tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-Swallow-8B-Instruct-v0.5-GPTQ-a16w4 (este) | 8B | 4096 (ampliable a 8192) | Compilado para SiMa.ai Modalix | llama-3.3-and-gemma-terms | Hugging Face, requiere hardware Modalix |
| tokyotech-llm/Llama-3.1-Swallow-8B-Instruct-v0.5 | 8B | no disponible en esta informacion | Transformers (BF16) | Llama 3.1 | Hugging Face, GPU convencional |
| simaai/Llama-3.1-Swallow-8B-Instruct-v0.5-GPTQ-Safetensors | 8B | no disponible en esta informacion | Safetensors GPTQ | llama-3.3-and-gemma-terms | Hugging Face, GPU convencional con GPTQ |
| Meta Llama 3.1 8B Instruct | 8B | 128K | Transformers, GGUF, multiples | Llama 3.1 | Amplia disponibilidad |

La comparación relevante es vertical: este repositorio es la variante compilada del mismo modelo que los otros dos checkpoints de SiMa.ai y Tokyo Tech, con la diferencia de que solo funciona en Modalix y con contexto reducido a 4.096 tokens. Frente a Llama 3.1 8B Instruct original, pierde la ventana de 128K y el ecosistema de despliegue general, pero gana ejecución en hardware de borde con aceleración dedicada.

## Limitaciones y advertencias

- Portabilidad nula: los artefactos compilados solo funcionan en SiMa.ai Modalix y no se pueden cargar con Transformers, vLLM, llama.cpp u Ollama.
- Contexto reducido: la compilación distribuida limita la ventana a 4.096 tokens, muy por debajo de los 128K de Llama 3.1 original; ampliarla a 8.192 exige recompilar y disponer de memoria KV suficiente en el dispositivo.
- Cuantización agresiva: A16W4 con pesos INT4 puede degradar la calidad frente al checkpoint en BF16, especialmente en tareas de razonamiento o código; el autor recomienda validar con prompts representativos del dominio.
- Cobertura lingüística limitada a japones e inglés; no se garantiza un comportamiento adecuado en castellano u otros idiomas.
- No se documentan resultados de benchmarks de calidad, por lo que no es posible cuantificar la pérdida respecto al modelo fuente.
- Riesgo de alucinación inherente a los modelos de 8B de la familia Llama 3.1, sin mitigaciones específicas documentadas en esta variante.
- Licencia combinada Llama 3.3 y Gemma: es necesario revisar los términos antes de cualquier uso comercial, y el modelo se distribuye con `inference: false` en la model card, lo que indica que el repositorio no está pensado para inferencia directa con la librería declarada.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria ni reportes independientes de calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/simaai/Llama-3.1-Swallow-8B-Instruct-v0.5-GPTQ-a16w4
- Checkpoint GPTQ en safetensors: https://huggingface.co/simaai/Llama-3.1-Swallow-8B-Instruct-v0.5-GPTQ-Safetensors
- Modelo fuente: https://huggingface.co/tokyotech-llm/Llama-3.1-Swallow-8B-Instruct-v0.5
- Guía de inicio del runtime Neat: https://developer.sima.ai/software/getting-started/
- Tutorial para servir modelos GenAI: https://developer.sima.ai/software/tutorials/serve-genai-models
- Tutorial para ejecutar un LLM: https://developer.sima.ai/software/tutorials/run-an-llm
- Aplicación GenAI Multimodal Assistant: https://developer.sima.ai/examples/app/genai%2Fmultimodal-assistant
