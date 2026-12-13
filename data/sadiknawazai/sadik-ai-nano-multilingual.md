# SadikNawazAI/sadik-ai-nano-multilingual

## Resumen

SadikAI Nano Multilingual es un modelo de lenguaje de tipo decoder-only transformer con 7.866.048 parámetros, entrenado desde cero por Sadik Nawaz (11 años) sobre texto en inglés, hindi, hinglish y código. La arquitectura es compatible con Llama (RMSNorm, RoPE, GQA, SwiGLU y embeddings atados), y esta versión publica un checkpoint estándar `LlamaForCausalLM` para que los mismos pesos funcionen en Transformers, vLLM, llama.cpp, Ollama, LM Studio y Docker.

El modelo es un **modelo base de predicción del siguiente token**, no un chatbot que sigue instrucciones: continúa texto. Es deliberadamente diminuto, alucina y no es competitivo con modelos grandes actuales. La ventana de contexto de 256 tokens es intencionada. La aplicación de chat incluida en el repositorio (`app/`) añade memoria, búsqueda web, matemáticas, fragmentos de código y herramientas multimedia, pero esas son funciones de la aplicación, no habilidades de los 7,9M de pesos.

Su relevancia es fundamentalmente educativa y de referencia: demuestra el ciclo completo de entrenamiento desde cero (tokenizador, pesos, GGUF, plantillas, despliegue) en un tamaño que cabe en CPU y en un repositorio de 0,1 GB. No está pensado para producción seria ni para tareas de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only transformer compatible con Llama (RMSNorm, RoPE, GQA, SwiGLU, embeddings atados) |
| Parametros totales | 7.866.048 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | GGUF F32 publicado (32,6 MB, 38 tensores); no se documentan otras cuantizaciones |
| Idiomas soportados | en, hi (incluye hinglish y código segun la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors (checkpoint HF), GGUF (F32), `model/weights.pt` en la app original |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 7,9M de parámetros con los componentes habituales de la familia Llama: normalización RMSNorm, embeddings rotatorios (RoPE), atención con query grouping (GQA), activación SwiGLU y embeddings de entrada/salida atados. El checkpoint original fue renombrado al layout `LlamaForCausalLM` sin modificar ningún peso; en el prompt de validación "The sun is", los logits de Hugging Face coinciden exactamente con la implementación original (diferencia absoluta máxima 0,0, mismo argmax).

El entrenamiento se realizó desde cero sobre inglés, hindi, hinglish y código. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset, ni si hubo fases de RLHF o DPO; esos datos figuran como no disponibles. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal. La innovación principal es de ingeniería y empaquetado: un pipeline completo y reproducible (tokenizador, pesos, GGUF, plantilla de chat, Docker Compose, notebook de Colab) para un modelo diminuto ejecutable en CPU.

## Capacidades

- Generación de texto por continuación de prompt (modelo base, no instruct).
- Continuación de historias y poemas, según la model card.
- Cobertura multilingüe limitada a inglés, hindi y hinglish.
- Generación de código (entrenado con datos de código, sin evaluación publicada).
- Compatibilidad con plantilla de chat (`base_chat_template.jinja`) que une el texto de los mensajes, sin convertir el modelo en instruct.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, visión o audio: no disponible en los pesos; la app del repositorio añade generación de imágenes, audio y documentos como funciones de aplicación.
- Inferencia en CPU sin GPU (GGUF F32 de 32,6 MB).

## Casos de uso

- **Aprendizaje y docencia de LLM**: sirve para mostrar el ciclo completo de entrenamiento desde cero (tokenizador, pesos, exportación a GGUF, despliegue) en un aula o taller, porque el modelo entero ocupa 0,1 GB y se ejecuta en CPU.
- **Prototipado de pipelines de despliegue**: útil para validar integraciones con llama.cpp, Ollama, LM Studio, vLLM o Docker Compose antes de migrar a un modelo mayor, gracias a su checkpoint `LlamaForCausalLM` estándar.
- **Generación creativa de texto corto**: continuación de relatos y poemas en inglés o hindi con prompts de menos de 256 tokens, adecuado para demos de escritura asistida sin requisitos de hardware.
- **Pruebas de compatibilidad de plantillas de chat**: permite verificar cómo se comporta una UI de chat con una plantilla que solo concatena mensajes, útil para depurar integraciones de Open WebUI o llama-server.
- **Experimentos de tokenización multilingüe en hindi e hinglish**: al estar entrenado en esos idiomas, sirve para estudiar el comportamiento de un tokenizador propio en texto code-mixed, aunque sin métricas publicadas.
- **Entorno de pruebas sin GPU**: cualquier equipo, incluido un portátil o una instancia de Colab en CPU, puede ejecutar inferencia para validar flujos de CI o scripts de integración antes de escalar.
- **Base para fine-tuning educativo**: al ser un modelo pequeño con licencia MIT y pesos safetensors, es un punto de partida razonable para experimentos de ajuste fino supervisado en tareas muy acotadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: prácticamente nula; el GGUF F32 pesa 32,6 MB y el checkpoint safetensors cabe en menos de 100 MB en memoria.
- GPU recomendadas: no requiere GPU. Funciona en CPU; cualquier GPU consumer (por ejemplo, RTX 4090, RTX 3060) es sobredimensionada para este modelo.
- Cabe en cualquier GPU consumer: sí, con enorme margen.
- Opciones de despliegue: Transformers (probado con 4.57), llama.cpp (`llama-cli`, `llama-server`), Ollama, LM Studio, vLLM (`--max-model-len 256`), Docker Compose con llama.cpp y Open WebUI, y Google Colab en CPU.
- Latencia y throughput: no disponibles de forma medida; por el tamaño (7,9M de parámetros y contexto de 256 tokens), la inferencia en CPU es de baja latencia, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SadikAI Nano Multilingual | 7,9M | 256 | MIT | HF, GGUF, Ollama, vLLM | Modelo base from scratch, en/hi, sin benchmarks |
| SmolLM-135M (HuggingFaceTB) | 135M | 2.048 | Apache 2.0 | HF, GGUF | Mayor tamaño y contexto; base e instruct |
| TinyLlama-1.1B | 1,1B | 2.048 | Apache 2.0 | HF, GGUF | Entrenado sobre Llama 2; mucho mayor |
| Qwen2.5-0.5B | 0,5B | 32.768 | Apache 2.0 | HF, GGUF | Multilingüe amplio, con benchmarks publicados |

La comparación es orientativa: los tres alternativos son entre uno y dos órdenes de magnitud mayores y disponen de evaluaciones publicadas, mientras que SadikAI Nano no las tiene. No se dispone de datos de rendimiento comparativo directo.

## Limitaciones y advertencias

- Es un modelo base: continúa texto y no sigue instrucciones de forma fiable; no debe usarse como chatbot sin capas adicionales.
- Contexto de solo 256 tokens, insuficiente para conversaciones largas, documentos o código extenso.
- Alucinación elevada por su tamaño y por la ausencia de datos de evaluación; no es apto para producción con requisitos de exactitud.
- Sesgos conocidos: no documentados; al entrenarse en inglés, hindi, hinglish y código, puede reproducir sesgos de esos corpus, pero no hay análisis publicado.
- Cobertura idiomática limitada a inglés e hindi; el castellano no está soportado de forma declarada.
- La licencia MIT permite uso comercial, pero el autor advierte explícitamente de que el modelo no es competitivo con modelos grandes actuales.
- Las capacidades de matemáticas, búsqueda web, memoria y generación multimedia pertenecen a la aplicación del repositorio, no a los pesos; no deben atribuirse al modelo.
- vLLM no fue probado por el autor en su máquina, aunque la arquitectura es un Llama estándar pequeño; conviene validar el despliegue antes de usarlo.
- No hay garantías de soporte ni mantenimiento; el repositorio tiene 256 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/SadikNawazAI/sadik-ai-nano-multilingual
- Ollama (cuenta del autor): `ollama run sadiknawaz/sadik-ai-nano-multilingual`
- Ollama desde Hugging Face: `ollama run hf.co/SadikNawazAI/sadik-ai-nano-multilingual`
- Notebook de Colab: `SadikAI_Colab.ipynb` (incluido en el repositorio)
- Docker Compose con llama.cpp y Open WebUI: `docker-compose.yml` (incluido en el repositorio)
- Plantilla de chat: `base_chat_template.jinja` (incluida en el repositorio)
- Aplicación de chat local: `app/chat_server.py` (incluida en el repositorio)
