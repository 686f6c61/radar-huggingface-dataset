# rasikarsw/Sinhala-NanoLlama-250M-Instruct

## Resumen

Sinhala-NanoLlama-250M-Instruct es un modelo de lenguaje de 243,4 millones de parámetros especializado en cingalés (sinhala), desarrollado por el usuario independiente rasikarsw y publicado con licencia Apache 2.0. Se trata de un modelo entrenado completamente desde cero en PyTorch, sin partir de pesos preentrenados de terceros, e inspirado en la arquitectura Llama-3. Es la versión 2 de la familia NanoLlama del autor, que sustituye al anterior Sinhala-NanoGPT-98M-Instruct.

El modelo resuelve un problema concreto: la escasez de modelos abiertos que generen texto fluido y coherente en cingalés, un idioma con más de 16 millones de hablantes y escasa representación en los corpus de entrenamiento de los grandes modelos multilingües. Para ello emplea un tokenizador SentencePiece propio de 32.000 tokens adaptado al cingalés, con preservación del carácter ZWJ (zero-width joiner), y un formato de chat ChatML.

Con una ventana de contexto de 2.048 tokens y un tamaño reducido, está pensado para experimentación, despliegue local en hardware modesto y como base para ajuste fino posterior. No obstante, su escala limita su fiabilidad en razonamiento complejo o conocimiento factual oscuro, por lo que debe tratarse como un modelo experimental más que como un asistente de producción crítico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama-3 style (24 capas, dim 896, 14 cabezas Q / 7 KV con GQA, FFN SwiGLU de 2432, RMSNorm, RoPE intercalado con theta=500000) |
| Parametros totales | 243,4 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | F16 en GGUF publicado; otras cuantizaciones no disponibles |
| Idiomas soportados | Cingalés (si) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt) y GGUF (F16, 488 MB) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only de estilo Llama-3 con 24 capas, dimensión oculta de 896, atención con 14 cabezas de consulta y 7 de clave/valor (GQA), capa feed-forward SwiGLU de 2.432 unidades, RMSNorm y RoPE intercalado con theta de 500.000. El tokenizador es un SentencePiece BPE de 32.000 tokens entrenado específicamente para cingalés, que conserva el carácter ZWJ y reserva los tokens especiales de ChatML `<|im_start|>` y `<|im_end|>` como tokens definidos por el usuario.

El preentrenamiento se realizó sobre 1.570 millones de tokens procedentes de FineWeb-2 (subconjunto `sin_Sinh`) limpiado y con reparación de ZWJ, más cuatro pasadas sobre Wikipedia en cingalés, alcanzando una pérdida de validación de 3,496 y una perplejidad de 33,0. El ajuste fino se hizo en dos etapas de SFT completo con enmascaramiento de pérdida solo en el turno del asistente (`ignore_index=-100`): una primera etapa general con 56.017 pares de entrenamiento y 1.732 de validación (aya_dataset, Serendip-sft-sinhala, Q&A educativo y resumen de Wikipedia, y Q&A personalizados sobre Sri Lanka) con `lr=1e-4`, que alcanzó la mejor pérdida de validación de 2,431 en la época 2; y una segunda etapa de pulido de dominio con 652 pares curados sobre comida, geografía, naturaleza, religión y ciencia básica de Sri Lanka, con `lr=3e-5` durante 3 épocas.

## Capacidades

- Generación de texto conversacional en cingalés con formato ChatML (system, user, assistant).
- Respuesta a preguntas de conocimiento general y de cultura de Sri Lanka (geografía, naturaleza, religión, comida, ciencia básica).
- Tareas de resumen y Q&A educativo derivadas de Wikipedia en cingalés.
- Conversación de un solo turno con prompts nuevos; el autor recomienda iniciar chats nuevos para temas no relacionados.
- Generación de texto base (variante Base del mismo autor) para completado libre.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente conversacional local en cingalés: con 243,4 M de parámetros y pesos F16 de 488 MB, puede ejecutarse en un portátil o en un equipo sin GPU dedicada mediante llama.cpp o LM Studio, ofreciendo respuestas fluidas en cingalés para consultas cotidianas.
- Punto de partida para ajuste fino (SFT/LoRA): al publicarse los pesos base y los de instrucción en PyTorch, un equipo puede adaptar el modelo a dominios concretos (educación, turismo, sanidad) con presupuesto de cómputo reducido.
- Educación y divulgación en cingalés: generación de resúmenes y preguntas-respuestas a partir de artículos de Wikipedia, útil para materiales de estudio de nivel básico.
- Preservación y normalización lingüística: el tokenizador con ZWJ preservado permite procesar texto cingalés con grafías compuestas correctamente, útil en herramientas de normalización o transcripción.
- Prototipado rápido de productos de PLN para el mercado de Sri Lanka: permite validar flujos de chat, prompts y formatos de salida antes de invertir en modelos mayores.
- Investigación sobre modelos pequeños desde cero: sirve como referencia reproducible de un pipeline completo (tokenizador, preentrenamiento, SFT en dos etapas) para estudiar el comportamiento de LLM de escala reducida en idiomas de bajos recursos.
- Filtrado o preetiquetado de corpus en cingalés: puede generar borradores de respuestas o descripciones que luego revisa un humano, reduciendo el coste de anotación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta métricas de entrenamiento: pérdida de validación de 3,496 y perplejidad de 33,0 en preentrenamiento, y pérdida de validación de 2,431 en la mejor época de la etapa 1 de SFT.

## Requisitos de hardware

- VRAM estimada para inferencia: en F16, los 243,4 M de parámetros ocupan aproximadamente 0,5 GB de pesos; con overhead de activaciones y caché KV para 2.048 tokens, el consumo real ronda 1-1,5 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; una RTX 3060, RTX 4060 o superior ofrece holgura y buena latencia. En A100 o H100 el modelo queda sobredimensionado en cuanto a memoria, aunque la latencia será mínima.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en iGPU con memoria compartida.
- Opciones de despliegue: llama.cpp y LM Studio mediante el GGUF F16 publicado; inferencia nativa en PyTorch con el código del repositorio; no se documenta soporte para vLLM, TGI ni Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño, se espera latencia de decenas de milisegundos por token en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Sinhala-NanoLlama-250M-Instruct | 243,4 M | 2.048 | Cingalés | Apache 2.0 | PyTorch, GGUF |
| Sinhala-NanoGPT-98M-Instruct (V1, mismo autor) | 98 M | no disponible | Cingalés | no disponible | PyTorch |
| Modelos multilingües pequeños tipo Qwen2.5-0.5B | ~500 M | 32.768 (Qwen2.5) | Multilingüe | Apache 2.0 | safetensors, GGUF |

La comparación con modelos multilingües genéricos debe tomarse con cautela: el NanoLlama está entrenado exclusivamente en cingalés y con un tokenizador específico, lo que probablemente mejora la eficiencia por token en ese idioma frente a tokenizadores multilingües, a costa de no cubrir otros idiomas. No se dispone de benchmarks comparativos publicados.

## Limitaciones y advertencias

- Modelo de escala pequeña (243,4 M): puede alucinar en hechos poco conocidos y falla en razonamiento complejo; el autor desaconseja su uso para verdad médica, legal o de exámenes.
- Entrenado principalmente con pares de un solo turno: el rendimiento decae en conversaciones multiturno largas; se recomienda iniciar chats nuevos para temas no relacionados y usar temperatura entre 0,3 y 0,5.
- Ámbito lingüístico limitado al cingalés; no se garantiza calidad en otros idiomas.
- Ventana de contexto corta (2.048 tokens), insuficiente para documentos largos o historiales extensos.
- Riesgo de sesgos derivados de los corpus de origen (FineWeb-2, Wikipedia, aya_dataset), no evaluados ni documentados por el autor.
- La licencia Apache 2.0 permite uso comercial, pero no hay evaluación de seguridad ni de robustez en producción.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rasikarsw/Sinhala-NanoLlama-250M-Instruct
- Modelo base: https://huggingface.co/rasikarsw/Sinhala-NanoLlama-250M-Base
- Base en GGUF: https://huggingface.co/rasikarsw/Sinhala-NanoLlama-250M-Base-GGUF
- Instruct en GGUF: https://huggingface.co/rasikarsw/Sinhala-NanoLlama-250M-Instruct-GGUF
- Dataset FineWeb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Wikipedia (Wikimedia): https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset aya: https://huggingface.co/datasets/CohereForAI/aya_dataset
- Dataset Serendip SFT sinhala: https://huggingface.co/datasets/Chamaka8/Serendip-sft-sinhala
