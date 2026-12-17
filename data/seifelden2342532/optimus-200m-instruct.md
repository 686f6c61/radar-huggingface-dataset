# SeifElden2342532/optimus-200m-instruct

## Resumen

Optimus-200M-Instruct es la variante de chat instruida mediante SFT de Optimus-200M, un modelo de lenguaje decoder-only de estilo Llama con 200.910.848 parámetros desarrollado por el usuario SeifElden2342532. Se entrenó desde cero sobre 4.000 millones de tokens de HuggingFaceFW/fineweb-edu (subconjunto sample-10BT) y después se ajustó con instrucciones sobre 50.000 conversaciones de HuggingFaceTB/smoltalk (configuración all).

El modelo emplea la arquitectura LlamaForCausalLM (12 capas, hidden_size de 1.024, 16 cabezas de atención multi-cabeza, intermediate_size de 2.688, SwiGLU, RMSNorm y RoPE con división split-half), con embeddings de entrada y salida atados y una longitud de contexto de 2.048 tokens. Su interés radica en ser un caso reproducible y de coste mínimo (23,85 minutos de entrenamiento en una H100, 1,76 dólares) para estudiar SFT completo en modelos de escala reducida.

Es relevante ahora como referencia educativa y de investigación: permite experimentar con pipelines de SFT, plantillas de chat y despliegue ligero sin requerir infraestructura significativa, aunque su escala limita seriamente sus capacidades de razonamiento y conocimiento factual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (decoder-only, 12 capas, hidden_size 1.024, 16 cabezas MHA, intermediate_size 2.688, SwiGLU, RMSNorm, RoPE split-half) |
| Parametros totales | 200.910.848 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only de estilo Llama con 12 capas, dimensión oculta de 1.024, 16 cabezas de atención multi-cabeza, tamaño intermedio de 2.688 con activación SwiGLU, normalización RMSNorm y RoPE con división split-half. Los embeddings de entrada y salida están atados (tie_word_embeddings = true). El tokenizador es GPT-2 BPE con 50.257 tokens, eos_token_id y pad_token_id iguales a 50.256, e incluye una plantilla de chat Jinja2 embebida con formato ### System: / ### User: / ### Assistant: terminando cada turno con el token de fin de texto.

El preentrenamiento se realizó desde cero sobre 4.000 millones de tokens de HuggingFaceFW/fineweb-edu (sample-10BT). El ajuste supervisado (SFT) posterior fue de parámetros completos en bfloat16, sin LoRA ni adaptadores, sobre 50.000 conversaciones de entrenamiento y 1.000 de validación de HuggingFaceTB/smoltalk (all). Se aplicó enmascaramiento de pérdida (labels = -100) a tokens de sistema, usuario y relleno, calculando la pérdida únicamente sobre tokens del asistente y tokens de parada. El entrenamiento usó 2 épocas (1.562 pasos de optimizador, batch global de 64), AdamW fusionado con tasa de aprendizaje de 3e-5 a 3e-6 con decaimiento coseno, 5 % de warmup, weight_decay de 0,01 y grad_clip de 1,0. Se procesaron 83.730.376 tokens totales, de los cuales 61.458.138 fueron tokens supervisados de asistente más EOS. Se ejecutó en 1 GPU NVIDIA H100 80GB HBM3 (sm_90) en Modal durante 23,85 minutos (1.431,0 s) con un coste de 1,76 dólares. La pérdida de validación SFT pasó de 2,4488 antes del ajuste a 1,8644 tras el mismo, y la pérdida final de entrenamiento fue 1,9462. No se documenta RLHF, DPO ni innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional en inglés con formato de chat multi-turno (system/user/assistant) mediante plantilla Jinja2.
- Instrucciones básicas de chat y respuesta a preguntas sencillas, limitadas por la escala de 200M de parámetros.
- Razonamiento de un solo paso y tareas de lenguaje simples; no se documentan capacidades avanzadas de razonamiento multi-paso.
- Generación de código y matemáticas: no disponible como capacidad declarada; el autor no la menciona y la escala no la respalda.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: solo inglés (en); no se declara soporte de otros idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Ajuste de generación recomendado por el autor: temperature 0,2, top_k 50, top_p 0,9, repetition_penalty 1,12 y hasta 512 tokens nuevos.

## Casos de uso

- Investigación educativa sobre SFT: el modelo sirve como caso de estudio reproducible de ajuste supervisado completo en bfloat16 con enmascaramiento de pérdida, útil para analizar cómo evoluciona la pérdida de validación (2,4488 a 1,8644) con 50.000 conversaciones y 2 épocas.
- Experimentos de destilación: al ser un modelo de 200M con pesos abiertos en safetensors, puede emplearse como estudiante en pipelines de destilación desde modelos mayores, comparando curvas de pérdida y perplejidad.
- Despliegue ligero en entornos con recursos mínimos: con 200,9M de parámetros en bfloat16 (unos 0,4 GB de repositorio), cabe en GPUs de consumo y en CPU, adecuado para demos de chat y pruebas de integración con transformers y text-generation-inference.
- Evaluación de plantillas de chat y tokenizadores: permite validar el uso de tokenizer.apply_chat_template con formato ### System: / ### User: / ### Assistant: y el token de parada 50.256 en pipelines propios.
- Pruebas de generación controlada: los parámetros recomendados (temperature 0,2, top_p 0,9, repetition_penalty 1,12) permiten experimentar con estrategias de decodificación y penalización de repetición en modelos pequeños.
- Benchmarking de infraestructura y coste: el entrenamiento documentado (23,85 minutos en una H100, 1,76 dólares) sirve como referencia para estimar costes de SFT en modelos de escala reducida en plataformas como Modal.
- Filtrado o preprocesado de texto en inglés: tareas simples de generación y reformulación de texto en inglés con contexto de hasta 2.048 tokens, siempre con verificación humana.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, verified: false) sobre el split de validación de 1.000 conversaciones de HuggingFaceTB/smoltalk (all):

| Metrica | Valor |
|---|---|
| SFT Validation Loss | 1,8644 |
| SFT Validation Perplexity | 6,452 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Tampoco se proporcionan comparaciones con modelos similares en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB en bfloat16 (200,9M de parámetros); en float32 rondaría 0,8 GB. La longitud de contexto de 2.048 tokens añade una caché KV pequeña.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; el modelo cabe holgadamente en RTX 4090, RTX 3090, A100, H100 y GPUs de gama media como RTX 3060.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna; también es viable en CPU para pruebas.
- Opciones de despliegue: transformers (biblioteca declarada), text-generation-inference (tag text-generation-inference y endpoints_compatible); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI más allá de las etiquetas del Hub.
- Latencia y throughput estimados: no disponibles; el autor no publica mediciones de inferencia.
- Hardware de entrenamiento documentado: 1x NVIDIA H100 80GB HBM3 (sm_90) en Modal, 23,85 minutos.

## Comparativa con modelos similares

No se han proporcionado datos de comparación con modelos alternativos en la información disponible. Como referencia de categoría (modelos decoder-only de ~200M de parámetros con licencia permisiva), podrían considerarse alternativas del ecosistema abierto, pero no se dispone de métricas comparables verificadas para este modelo, por lo que la comparativa cuantitativa queda como no disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Optimus-200M-Instruct | 200,9M | 2.048 | Apache 2.0 | Hugging Face (SeifElden2342532/optimus-200m-instruct) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Escala reducida: con ~200M de parámetros, 4.000 millones de tokens de preentrenamiento y 50.000 conversaciones de SFT, el modelo está pensado para investigación, experimentos ligeros de chat/instrucción, estudios de destilación y despliegue educativo, no para razonamiento multi-paso complejo ni preguntas factuales sin verificación.
- Alucinaciones y repetición: como otros modelos de ~200M, puede producir inexactitudes factuales o frases repetitivas ante prompts fuera de distribución; el autor recomienda repetition_penalty entre 1,1 y 1,15.
- Idioma: solo inglés (en); no se declara soporte de castellano ni de otros idiomas.
- Contexto limitado a 2.048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Sin tool calling, agentes ni capacidades multimodales documentadas.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de licencia; no se documentan restricciones adicionales.
- Benchmarks no verificados: los únicos resultados (loss 1,8644, perplexity 6,452) están marcados como verified: false y corresponden a un split de validación propio, no a benchmarks estándar.
- Repositorio con 0 descargas y 2 likes en el momento de la consulta; madurez y soporte comunitario muy limitados.
- No se documentan cuantizaciones oficiales ni integraciones con motores de inferencia como llama.cpp u Ollama; el despliegue estándar es vía transformers en bfloat16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SeifElden2342532/optimus-200m-instruct
- Modelo base: https://huggingface.co/SeifElden2342532/optimus-200m
- Código fuente (preentrenamiento, SFT, evaluación y despliegue en Modal): https://github.com/SeifEldenOsama/Optimus-200M
- Dataset de preentrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset de SFT: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
