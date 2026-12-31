# SLT-AI/vodka-llm-15M

## Resumen

vodka-llm-15M es un decodificador conversacional de tipo LLaMA entrenado desde cero (tokenizador y pesos) por SLT-AI en Google Colab sobre una NVIDIA L4. Con 14.689.600 parámetros y una ventana de contexto de 512 tokens, es un modelo extremadamente pequeño orientado a generación de texto en ruso, con un vocabulario propio de 8.000 tokens mediante BPE byte-level personalizado.

El modelo está pensado como experimento de bajo coste y como base para prototipos de chat en ruso: se entrenó únicamente para predecir los turnos de assistant sobre 746.408 diálogos (39.064.064 tokens) extraídos de siete datasets de conversaciones rusas, chistes y comentarios tóxicos. Su relevancia hoy es más didáctica y de ingeniería que de rendimiento: demuestra que un LLaMA completo puede entrenarse y publicarse con licencia Apache 2.0 en hardware de gama media, y ofrece una alternativa mínima para entornos con restricciones severas de memoria.

No obstante, su calidad está muy limitada por el tamaño y la naturaleza del corpus: las respuestas son frecuentemente incoherentes o sin sentido, y el modelo puede reproducir lenguaje soez o comentarios tóxicos aprendidos de los datos. Se distribuye en safetensors float32 (0,1 GB de repositorio) y cuenta con una versión GGUF publicada aparte.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM (`model_type: llama`), transformer decoder-only |
| Parámetros totales | 14.689.600 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (`max_position_embeddings`) |
| Tipos de cuantización | float32 en safetensors; GGUF cuantizado en el repositorio SLT-AI/vodka-llm-15M-GGUF (se cita Q8_0) |
| Idiomas soportados | ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (float32) y GGUF |
| Capas | 8 |
| Hidden size | 320 |
| Cabezas de atención / KV | 5 / 5 |
| Head dim | 64 |
| FFN intermediate size | 1152 |
| Vocab size | 8.000 (BPE byte-level personalizado) |
| Embeddings entrada/salida | atados (`tied_word_embeddings: true`) |
| RoPE | `rope_type: default`, `rope_theta: 10000.0` |
| Activación | silu |
| RMSNorm eps | 1e-05 |
| attention_bias / mlp_bias | false / false |
| Tokens especiales | BOS 1 / EOS 4 / PAD 0 |
| Versión de transformers en config | 5.27.1 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura LlamaForCausalLM: 8 capas de atención con 5 cabezas de consulta y 5 de clave/valor, `hidden_size` de 320, `head_dim` de 64, FFN con `intermediate_size` de 1152, activación SiLU, RMSNorm con `eps` de 1e-05 y RoPE con `rope_theta` de 10000,0. No usa sesgos en atención ni en MLP, y ata los embeddings de entrada y salida. El tokenizador es un BPE byte-level personalizado de 8.000 tokens, entrenado también desde cero. El formato de chat usa los tokens especiales `<|bos|>`, `<|user|>`, `<|assistant|>` y `<|end|>` (id 4 como token de parada).

El entrenamiento se realizó en Google Colab sobre una NVIDIA L4 con 746.408 diálogos y 39.064.064 tokens de entrenamiento. Las fuentes son `Den4ikAI/russian_dialogues` (300.000 filas, filtradas solo por `relevance == 1`), `Den4ikAI/russian_dialogues_2` (150.000), `kukunechka/russian-everyday-dialogues` (20), `IgorVolochay/russian_jokes` (100.000), `igorktech/anekdots_dialogs` (96.388), `d0rj/anekdot` (60.000) y `AlexSham/Toxic_Russian_Comments` (40.000). La evaluación durante la preparación de datos empleó un split de 163.328 ejemplos. La pérdida se calculó únicamente sobre los turnos de assistant.

## Capacidades

- Generación de texto conversacional en ruso, multi-turno mediante plantilla de chat.
- Predicción exclusiva de turnos de assistant; no está entrenado para seguir instrucciones complejas ni para razonamiento de largo alcance.
- Diálogo breve en torno a saludos, preguntas cotidianas y respuestas sociales, con calidad limitada.
- Producción de chistes y anécdotas rusas, dado que gran parte del corpus son `anekdots` y `russian_jokes`.
- Funciona con `text-generation-inference` y endpoints compatibles según los tags del Hub.
- No soporta tool calling, function calling ni agentes multi-paso.
- No soporta visión, audio ni modo de razonamiento explícito.
- Capacidades multilingües: solo ruso (no se documenta soporte de otros idiomas).
- Tokenizador y chat template propios, con procesado de plantilla en `chat_template.jinja`.

## Casos de uso

- Prototipos de chat mínimo en ruso para comprobar el pipeline completo de tokenización, plantilla de chat y generación en entornos muy limitados: cabe en 0,1 GB de pesos float32 y en cualquier cuaderno de Colab.
- Generación de respuestas automatizadas ligeras para pruebas de integración en TGI/endpoints compatibles, aprovechando la licencia Apache 2.0 y el bajo consumo de memoria.
- Investigación

 sobre arquitecturas de juguete y estudios de escalado: comparar la coherencia de un modelo de 15M con uno de 1B o superior permite analizar cómo crece la calidad con parámetros y tokens.
- Filtrado y clasificación de respuestas sociales o notas conversacionales de baja criticidad, donde el objetivo es mostrar estilo de chat y no precisión factual.
- Generación de chistes cortos y anécdotas rusas en aplicaciones recreativas o demos, aprovechando que los datasets de `anekdots` y chistes ocupan una parte relevante del corpus.
- Laboratorio de evaluación de cuantización: con la versión GGUF Q8_0 y la de safetensors float32 puede medirse el impacto de la cuantización en latencia y perplexity en una misma tarea.
- Entrenamiento con ajuste fino ulterior: al disponer de código Llama estándar y licencia Apache 2.0, es un punto de partida barato para fine-tuning específico de dominio en ruso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos de evaluación divulgados por el autor son de velocidad y perplexity:

| Métrica | Valor |
|---|---|
| Generación en CPU | Intel Xeon, 8 hilos, float32, batch 1, seed 42, 224 tokens generados en 0,857 s → 261,32 tokens/s (incluye prefill) |
| Velocidad reportada con GGUF Q8_0 | 1292,9 tokens/s generados |
| Perplexity, todos los tokens | 28.746 tokens, loss 4,9213, perplexity 137,18 |
| Perplexity, solo tokens de assistant | 12.747 tokens, loss 4,1812, perplexity 65,44 |
| Muestreo de evaluación | 300 diálogos de `Den4ikAI/russian_dialogues_2`, split train, últimas 500 filas (offsets 1701149, 1701249, 1701349, 1701449) |

La muestra de perplexity procede de un dataset usado también en entrenamiento, por lo que puede existir solapamiento y no es un conjunto totalmente reservado. Ejemplos de generación recogidos por el autor incluyen "Привет!" → "Спасибо." y "Расскажи анекдот" → una respuesta larga sin sentido, lo que confirma la baja calidad del modelo.

## Requisitos de hardware

- Inferencia en float32: los pesos son 14.689.600 parámetros, aproximadamente 0,1 GB de repositorio; la VRAM real incluye overhead de contexto (512 tokens) y estado de generación, por lo que cabe en cualquier GPU consumer, en CPU y en Google Colab gratuito o con L4.
- GPU recomendadas: no se requiere GPU dedicada; cualquier NVIDIA con al menos 1-2 GB de memoria disponible (RTX 3050, RTX 4090, A100, H100) funciona sin problema. El autor entrenó en una NVIDIA L4.
- Despliegue: soporta `transformers>=5` y `transformers 4.57` con tokenizador cargado manualmente; también funciona con llama.cpp mediante la versión GGUF (`llama-cli -hf SLT-AI/vodka-llm-15M-GGUF:Q8_0`). Los tags incluyen `text-generation-inference` y `endpoints_compatible`, así que es desplegable en TGI.
- Latencia y throughput: 261,32 tokens/s en CPU Intel Xeon de 8 hilos con float32; 1292,9 tokens/s con GGUF Q8_0 según el autor. No hay datos de VRAM exacta ni de latencia con prefill desglosado.
- Consumo: al ser 15M de parámetros, el modelo es apto para entornos sin GPU y para ejecuciones múltiples en paralelo en un único nodo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Observaciones |
|---|---|---|---|---|---|
| SLT-AI/vodka-llm-15M | 14,7 M | 512 | ruso | Apache 2.0 | Entrenado desde cero, calidad conversacional muy baja |
| Qwen2-0.5B | ~0,5 B | 32.768 | multilingüe (incluye ruso) | Apache 2.0 | 34 veces más parámetros, mucho contexto y calidad superior; requiere más memoria |
| TinyLlama-1.1B | ~1,1 B | 2.048 | inglés principalmente | Apache 2.0 | 75 veces más parámetros; inglés, no específico para ruso |
| SmolLM-135M | ~135 M | 2.048 | inglés | Apache 2.0 | 9 veces más parámetros; puede ajustarse a ruso |

El autor no publica comparativas con otros modelos. No hay datos disponibles de evaluación homogénea frente a estas alternativas.

## Limitaciones y advertencias

- El modelo fue entrenado con anécdotas y comentarios tóxicos (`AlexSham/Toxic_Russian_Comments`), por lo que puede generar lenguaje soez, insultos y contenido ofensivo de forma no solicitada.
- Riesgo alto de alucinación y respuestas incoherentes: los ejemplos publicados muestran respuestas que no guardan relación con la pregunta ("Привет!" → "Спасибо.").
- Capacidad conversacional muy limitada: 14,7M de parámetros y 39M de tokens de entrenamiento no permiten razonamiento ni seguimiento fiable de instrucciones.
- Ventana de contexto de solo 512 tokens; no apta para documentos largos ni conversaciones extensas.
- Solo ruso; no se garantiza calidad en castellano ni en otros idiomas, y el tokenizador está sesgado a ese idioma.
- La perplexity reportada se calculó sobre datos que pueden solaparse con entrenamiento, por lo que no debe interpretarse como rendimiento en datos no vistos.
- Licencia Apache 2.0 permite uso comercial, pero la naturaleza tóxica de parte del corpus puede generar problemas legales o de reputación en producción.
- El tokenizador requiere `transformers>=5`; en 4.57 hay que cargar el tokenizer manualmente desde `tokenizer.json` y `chat_template.jinja`.
- No hay validación de seguridad, filtros de contenido ni evaluaciones de sesgos; no apto para despliegue sin moderación externa.
- El modelo tiene 0 descargas y 0 me gusta en el Hub y se publicó el 30 de diciembre de 2026; es un artefacto muy reciente y sin validación comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SLT-AI/vodka-llm-15M
- Versión GGUF: https://huggingface.co/SLT-AI/vodka-llm-15M-GGUF
- Dataset `Den4ikAI/russian_dialogues` (no se facilita URL directa en la información)
- Dataset `Den4ikAI/russian_dialogues_2` (no se facilita URL directa en la información)
- Dataset `kukunechka/russian-everyday-dialogues` (no se facilita URL directa en la información)
- Dataset `IgorVolochay/russian_jokes` (no se facilita URL directa en la información)
- Dataset `igorktech/anekdots_dialogs` (no se facilita URL directa en la información)
- Dataset `d0rj/anekdot` (no se facilita URL directa en la información)
- Dataset `AlexSham/Toxic_Russian_Comments` (no se facilita URL directa en la información)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la búsqueda web.
