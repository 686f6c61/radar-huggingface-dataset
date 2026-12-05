# ZEN-PRODUCT/Zen-0.5-Small

## Resumen

Zen-0.5-Small es un modelo de lenguaje conversacional bilingue (ingles y ruso) de 0,596 mil millones de parametros desarrollado por ZEN-PRODUCT. Se trata de un ajuste fino supervisado (SFT con LoRA) sobre el modelo base Qwen/Qwen3-0.6B-Base, una arquitectura transformer decoder-only de la familia Qwen3. El modelo resuelve el problema de disponer de un asistente conversacional pequeno, bilingue y desplegable en hardware muy modesto, incluyendo CPU, gracias a su publicacion en formato GGUF.

La relevancia del modelo reside en su enfoque de reproducibilidad total: fue entrenado de principio a fin en un cuaderno gratuito de Kaggle con 2 GPU NVIDIA T4, consumiendo 20,4 millones de tokens en 301 minutos, y se distribuye con pesos en safetensors y GGUF (Q4_K_M y Q8_0). Incorpora un conjunto interno de preguntas de identidad para que el modelo se presente como Zen.

Con 28 capas, 1024 dimensiones ocultas y un vocabulario de 151.936 tokens, Zen-0.5-Small se posiciona como una opcion ligera para tareas de chat de respuesta corta, matematicas basicas y generacion de codigo simple, con una ventana de contexto limitada a 2048 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3), atencion SDPA |
| Parametros totales | 596.049.920 (0,596 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | GGUF Q4_K_M (0,40 GB) y Q8_0 (0,64 GB); pesos fp16 en safetensors |
| Idiomas soportados | Ingles (en) y ruso (ru) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (fp16) y GGUF |

## Arquitectura y entrenamiento

Zen-0.5-Small es un transformer decoder-only de la familia Qwen3 con atencion SDPA (Scaled Dot-Product Attention), 28 capas, 1024 dimensiones ocultas y un vocabulario de 151.936 tokens. El ajuste fino se realizo mediante LoRA con rango 32, alpha 64 y aplicacion a todas las capas lineales, posteriormente fusionado a fp16 para su publicacion.

El entrenamiento utilizo 20,4 millones de tokens efectivos de datos supervisados curados, con enmascaramiento de turnos de asistente (los tokens de usuario y sistema se enmascaran con -100) y empaquetado al 100 % sin relleno. La mezcla combina 12 fuentes: OpenHermes-2.5, ultrachat_200k, SlimOrca-Dedup, tulu-3-sft-mixture, orca-math-word-problems-200k, NuminaMath-CoT, GSM8K, Magicoder-OSS-Instruct-75K, aya_dataset, fineweb-2 (rus_Cyrl), Wikipedia en ruso y smollm-corpus (cosmopedia-v2), sumando 59.923 muestras y 36,34 millones de tokens brutos. Se anadio un pequeno conjunto interno de preguntas y respuestas de identidad en ingles y ruso. La receta empleo 3 epocas, batch efectivo de 32, tasa de aprendizaje 0,0001 con schedule coseno y 3 % de warmup, weight decay 0,01, precision fp16 con GradScaler, optimizador paged AdamW de 8 bits y checkpointing de gradientes, con un presupuesto de 300 minutos y una perdida final registrada de 0,6843.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y ruso.
- Razonamiento basico y matematicas elementales (entrenado con GSM8K, NuminaMath-CoT y orca-math).
- Generacion de codigo simple (entrenado con Magicoder-OSS-Instruct-75K).
- Respuestas enciclopedicas y de conocimiento general (fineweb-2, Wikipedia en ruso, cosmopedia-v2).
- Identidad de modelo definida: se presenta como Zen gracias al conjunto interno de preguntas de identidad.
- Plantilla de chat integrada mediante `apply_chat_template`.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multimodales (vision, audio): no disponibles.
- Modo de razonamiento explicito (etiquetas think): no disponible.

## Casos de uso

- Asistente conversacional ligero en ruso e ingles: el modelo gestiona dialogos de respuesta corta con una ventana de 2048 tokens, adecuado para bots de chat en aplicaciones donde el coste de inferencia debe ser minimo.
- Despliegue en CPU o dispositivos de borde: los pesos GGUF Q4_K_M (0,40 GB) permiten ejecutar el modelo con llama.cpp u Ollama en portatiles sin GPU, ideal para prototipos y demos locales.
- Generacion de respuestas enciclopedicas breves: gracias a su entrenamiento con Wikipedia en ruso y cosmopedia-v2, puede responder preguntas factuales cortas en ambos idiomas.
- Resolucion de problemas matematicos escolares: el entrenamiento con GSM8K y orca-math le permite abordar problemas aritmeticos de varios pasos, util en herramientas educativas de bajo coste.
- Autocompletado y generacion de codigo basico: entrenado con Magicoder, puede sugerir fragmentos de codigo simples en entornos de desarrollo con recursos limitados.
- Filtrado y clasificacion de texto bilingue: su naturaleza compacta permite procesar lotes de texto en pipelines de preprocesamiento donde un modelo mayor seria inviable economicamente.
- Base para experimentacion e investigacion: al ser completamente reproducible en 2 GPU T4 y con licencia Apache-2.0, sirve como punto de partida para estudiar SFT con LoRA en modelos pequenos.

## Benchmarks y rendimiento

Resultados medidos por el script del repositorio, 0-shot, con prompts e items identicos para todos los modelos (subconjuntos pequenos, por lo que cabe esperar varios puntos de ruido).

| Modelo | Parametros (B) | ARC-E | HellaSwag | MMLU | GSM8K | WikiText-2 ppl | tok/s |
|---|---|---|---|---|---|---|---|
| Zen-0.5-Small | 0,596 | 45,0 % | 43,7 % | 53,3 % | 33,3 % | 13,722 | 21.300 |
| Qwen3-0.6B-Base (padre) | 0,596 | 46,0 % | 44,7 % | 50,2 % | 16,7 % | 13,346 | 21.200 |
| Qwen2.5-0.5B-Instruct | 0,494 | 47,7 % | 43,0 % | 49,8 % | 13,3 % | 15,068 | 29.700 |
| SmolLM2-360M-Instruct | 0,362 | 44,0 % | 43,3 % | 23,9 % | 0,0 % | 13,627 | 23.600 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB en fp16; unos 0,5 GB con GGUF Q4_K_M y 0,8 GB con Q8_0.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria, como NVIDIA T4, RTX 3060, RTX 4090, A100 o H100; el modelo es sobredimensionado para estas ultimas.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en CPU.
- Opciones de despliegue: transformers (safetensors), llama.cpp, Ollama y LM Studio (GGUF), ademas de text-generation-inference segun los tags del repositorio.
- Latencia y throughput: el modelo reporta 21.300 tok/s en la configuracion de benchmark del autor (2x T4); en CPU el rendimiento sera considerablemente menor y dependera del hardware.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Zen-0.5-Small | 0,596 B | 2048 | 53,3 % | 33,3 % | Apache-2.0 | safetensors + GGUF |
| Qwen3-0.6B-Base | 0,596 B | no disponible | 50,2 % | 16,7 % | Apache-2.0 | safetensors |
| Qwen2.5-0.5B-Instruct | 0,494 B | no disponible | 49,8 % | 13,3 % | Apache-2.0 | safetensors + GGUF |
| SmolLM2-360M-Instruct | 0,362 B | no disponible | 23,9 % | 0,0 % | Apache-2.0 | safetensors + GGUF |

## Limitaciones y advertencias

- Con aproximadamente 0,6 B de parametros, ofrece respuestas cortas fluidas pero es debil en respuestas largas y razonamiento complejo.
- Ventana de contexto limitada a 2048 tokens, insuficiente para documentos extensos o conversaciones muy largas.
- Riesgo elevado de alucinacion en conocimiento factual, especialmente fuera de los dominios cubiertos por el entrenamiento.
- Cobertura linguistica restringida a ingles y ruso; el rendimiento en castellano no esta garantizado.
- Los benchmarks se calcularon sobre subconjuntos pequenos de items, por lo que las diferencias de pocos puntos deben interpretarse con cautela.
- No se documentan capacidades de tool calling ni de agentes, lo que limita su uso en pipelines automatizados complejos.
- No se han publicado analisis de sesgos; cabe esperar los sesgos presentes en los datasets de origen (OpenHermes, SlimOrca, tulu-3, etc.).
- La licencia Apache-2.0 permite uso comercial, pero el usuario debe verificar las licencias de los datos de entrenamiento subyacentes si redistribuye derivados.
- El modelo fue creado en diciembre de 2026 y no registra descargas ni likes, por lo que carece de validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ZEN-PRODUCT/Zen-0.5-Small
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Dataset OpenHermes-2.5: https://huggingface.co/datasets/teknium/OpenHermes-2.5
- Dataset ultrachat_200k: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Dataset SlimOrca-Dedup: https://huggingface.co/datasets/Open-Orca/SlimOrca-Dedup
- Dataset tulu-3-sft-mixture: https://huggingface.co/datasets/allenai/tulu-3-sft-mixture
- Dataset orca-math-word-problems-200k: https://huggingface.co/datasets/microsoft/orca-math-word-problems-200k
- Dataset NuminaMath-CoT: https://huggingface.co/datasets/AI-MO/NuminaMath-CoT
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset Magicoder-OSS-Instruct-75K: https://huggingface.co/datasets/ise-uiuc/Magicoder-OSS-Instruct-75K
- Dataset aya_dataset: https://huggingface.co/datasets/CohereLabs/aya_dataset
- Dataset fineweb-2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Dataset Wikipedia (ru): https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset smollm-corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
