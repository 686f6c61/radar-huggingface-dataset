# ufzoo/dreamling

## Resumen

Dreamling 1 es un modelo de lenguaje de tipo GPT entrenado desde cero por el desarrollador ufzoo sobre una única GPU AMD Radeon RX 7900 XTX. Esta versión concreta corresponde a un ajuste adicional (continued training) sobre un corpus público de matematicas, razonamiento e instrucciones, seguido de un ajuste conversacional (SFT) sobre su propia partición de instrucciones. El modelo resuelve el problema de disponer de un checkpoint pequeño, reproducible y entrenable en hardware de consumo, con licencia MIT y pesos en múltiples formatos.

Arquitectónicamente es un transformer decoder-only con 24 capas, anchura 1280, 10 cabezas de atención (dimensión de cabeza 128), FFN SwiGLU con dimensión oculta 3456, RMSNorm, RoPE con theta 1.000.000 y embeddings atados. Declara una ventana de contexto de 65.536 tokens y un vocabulario BPE de 32.768 entradas. El recuento real de parámetros en safetensors es de 559.740.160, mientras que la model card indica 517,8 M totales (475,9 M no de embedding); la diferencia probablemente se debe a la inclusión de embeddings y cabezas en el recuento del archivo.

Es relevante ahora por su carácter de experimento abierto: pesos, tokenizador y configuración publicados bajo MIT, formatos PyTorch, safetensors con layout Llama y GGUF (F16 y Q8_0), y un pipeline de entrenamiento documentado con pérdidas de validación concretas. No obstante, el propio autor advierte que el modelo está fuertemente infraentrenado para su tamaño y que el conocimiento factual, el razonamiento, el código y la recuperación en contexto largo no son fiables.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo GPT (layout Llama en safetensors) |
| Parametros totales | 517,8 M segun model card; 559.740.160 en safetensors |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens (entrenamiento de esta etapa a 8k en pretraining y 2k en SFT) |
| Tipos de cuantizacion | F16 y Q8_0 en GGUF; safetensors en precision nativa |
| Idiomas soportados | Ingles, turco, multilingue |
| Licencia | MIT (pesos y config); las licencias de los datos subyacentes se mantienen |
| Formato de pesos | safetensors (layout Llama), PyTorch `.pt` personalizado, GGUF (F16, Q8_0) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con 24 capas, anchura 1280, 10 cabezas de atención con dimensión 128, feed-forward SwiGLU de dimensión oculta 3456, normalización RMSNorm y embeddings atados. Usa RoPE con theta 1.000.000, lo que en principio permite extrapolación a contextos largos, aunque el entrenamiento efectivo de esta etapa se realizó a 8k tokens en pretraining y 2k en SFT. El tokenizador es un BPE a nivel de byte con `<|endoftext|>` como id 0; los GGUF se cargan con el pre-tokenizador `gpt-2` de llama.cpp.

El punto de partida fue un checkpoint Dreamling 1 entrenado sobre un corpus propio de 1,54 B tokens (Wikipedia, Gutenberg, código y TinyStories) a 64k de contexto, con pérdidas de validación de referencia de 4,4226 (base) y 4,3001 (chat Dolly). Sobre esa base, esta release aplica un continued pretraining con 25,0 M tokens del corpus público (2,60 B tokens de pretrain y 383,7 M de SFT disponibles, de los que se usó un subconjunto ajustado al hardware), 1.500 pasos a contexto 8k y pérdida de validación de 4,3137. Después se realizó un SFT conversacional con 12,27 M tokens formateados como conversaciones System/User/Assistant, 749 pasos a contexto 2k y pérdida de validación de 2,8037. No se documenta RLHF, DPO ni ajuste de seguridad. Las fuentes de datos declaran licencias permisivas (Apache-2.0, MIT, CC-BY-4.0, ODC-By).

## Capacidades

- Generación de texto autoregresiva en inglés, turco y contenido multilingüe, con formato conversacional System/User/Assistant aprendido durante el SFT.
- Razonamiento y matemáticas básicas: el continued pretraining se realizó sobre un corpus de matemáticas y razonamiento, aunque el autor advierte que siguen siendo poco fiables.
- Generación de código: el corpus original incluía código, pero no hay evaluación publicada de calidad.
- Contexto largo declarado de 65.536 tokens, con entrenamiento efectivo limitado a 8k en pretraining y 2k en SFT.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma fiable.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Experimentación académica con modelos pequeños: sirve como base reproducible para estudiar el efecto del continued pretraining y del SFT en un modelo de 500 M parámetros entrenado en una sola GPU de consumo, con pérdidas de validación documentadas.
- Generación de texto creativo breve y dominios acotados: cuentos, descripciones y diálogos simples en inglés o turco, donde el formato conversacional aprendido es suficiente y no se requiere precisión factual.
- Prototipado de pipelines de chat: al cargarse en llama.cpp con los GGUF F16 o Q8_0, permite montar un endpoint de conversación de bajo coste para validar interfaces y flujos antes de migrar a modelos mayores.
- Fine-tuning posterior sobre dominios específicos: al estar bajo MIT y en layout Llama, se puede ajustar con herramientas estándar (por ejemplo, LoRA sobre safetensors) para tareas concretas de clasificación o generación guiada.
- Investigación sobre tokenizadores y contextos largos: su RoPE con theta 1.000.000 y su vocabulario de 32.768 permiten estudiar extrapolación de contexto y comportamiento del BPE en modelos pequeños.
- Docencia y divulgación: el repositorio incluye pesos en varios formatos y metadatos de entrenamiento (`training_info.json`), lo que facilita explicar el ciclo completo de entrenamiento, cuantización y despliegue.
- Pruebas de robustez y detección de alucinaciones: útil como caso de estudio de un modelo infraentrenado para calibrar evaluaciones de fiabilidad antes de desplegar modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta pérdidas de validación:

| Metrica | Valor |
|---|---|
| Perdida de validacion, base 64k (checkpoint previo) | 4,4226 |
| Perdida de validacion, chat Dolly (checkpoint previo) | 4,3001 |
| Perdida de validacion, continued pretraining (8k, 1.500 pasos) | 4,3137 |
| Perdida de validacion, chat SFT (2k, 749 pasos) | 2,8037 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB en F16 (unos 560 M parámetros) y unos 0,6 GB en Q8_0, más overhead de contexto y runtime.
- GPU recomendadas: cualquier GPU consumer con al menos 2-4 GB de VRAM; el modelo se entrenó en una AMD Radeon RX 7900 XTX, y en inferencia cabe en RTX 3060, RTX 4060, RTX 4090 o superiores.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna e incluso en CPU con llama.cpp.
- Opciones de despliegue: llama.cpp / llama-cli con los GGUF (F16 o Q8_0), y cargadores compatibles con Llama para los safetensors; el formato `.pt` requiere la implementación propia de Dreamling, que no se incluye en el repositorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Dreamling 1 (esta release) | 517,8 M (559,7 M en safetensors) | 65.536 tokens declarados | MIT | Hugging Face, GGUF y safetensors |
| Qwen2.5-0.5B | 0,49 B | 32.768 tokens | Apache-2.0 | Hugging Face, amplia comunidad |
| SmolLM2-360M | 0,36 B | 8.192 tokens | Apache-2.0 | Hugging Face |
| TinyLlama-1.1B | 1,1 B | 2.048 tokens | Apache-2.0 | Hugging Face |

La comparación se limita a parámetros, contexto y licencia: no hay datos de benchmarks de Dreamling 1 que permitan contrastar calidad frente a estas alternativas, y el propio autor indica que está infraentrenado en relación con su tamaño.

## Limitaciones y advertencias

- Modelo fuertemente infraentrenado para sus 500 M parámetros: el autor lo declara explícitamente y señala que hechos, razonamiento, código y recuperación en contexto largo no son fiables.
- Riesgo elevado de alucinación: sin RLHF ni ajuste de seguridad, no hay garantías de veracidad ni de comportamiento alineado.
- Contexto efectivo limitado: aunque declara 65.536 tokens, el entrenamiento de esta etapa se hizo a 8k en pretraining y 2k en SFT, por lo que el rendimiento más allá de esas longitudes no está validado.
- Idiomas: el soporte se centra en inglés y turco; el resto de idiomas, incluido el español, no está evaluado.
- Formato conversacional aprendido pero no robusto: puede degradarse ante instrucciones complejas o multi-turno largas.
- Licencia MIT para pesos y configuración, pero las licencias de los datos subyacentes (Apache-2.0, MIT, CC-BY-4.0, ODC-By) siguen aplicando y deben respetarse en usos derivados.
- No incluye código de implementación propia: los `.pt` requieren la implementación de Dreamling, no publicada en este repositorio.
- No recomendado para producción sin evaluación previa específica del dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ufzoo/dreamling
- Repositorio de llama.cpp (carga de los GGUF): https://github.com/ggerganov/llama.cpp
