# wiltodelta/raiw-text-rewriter-9b

## Resumen

RAIW Text Rewriter 9B (identificador interno `qwen35-9b-v7-dpo`) es un modelo de reescritura de prosa factual construido sobre Qwen3.5-9B y publicado por el desarrollador wiltodelta bajo licencia Apache-2.0. Su proposito es reescribir texto generado por IA en nueve idiomas (EN, RU, DE, FR, ES, PT, ZH, JA, KO) para que adopte una cadencia humana natural, preservando la fidelidad numerica y factual en una sola pasada. Forma parte del ecosistema de herramientas `remove-ai-watermarks`, que ofrece tanto una biblioteca Python como una CLI para procesar documentos Markdown.

El modelo combina un ajuste supervisado (SFT) con LoRA sobre 13.665 pares limpios de texto IA frente a texto humano autentico previo a 2022, seguido de una fase de DPO offline estratificada en ingles y multilingue centrada en hechos. Con 8.953.803.264 parametros y pesos en bfloat16 (unos 16,7 GiB), esta pensado para despliegues en GPU de gama alta o, mediante cuantizacion GGUF y MLX, en equipos de consumo y Apple Silicon.

Su relevancia actual radica en la demanda de reescritura de contenido que pase detectores como GPTZero manteniendo la veracidad de los datos. El autor declara una tasa de humano del 95,5 % en GPTZero 5.0b sobre 12 dominios en ingles y una fidelidad factual estricta del 93,9 % en 115 pasajes de prueba en nueve idiomas, cifras no verificadas de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B), ajuste LoRA + DPO |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (el entrenamiento usa `max_seq_length = 4096`) |
| Tipos de cuantizacion | bf16, GGUF Q4_K_M (5,3 GiB), GGUF Q8_0 (8,9 GiB), MLX 4-bit (4,69 GiB) |
| Idiomas soportados | EN, RU, DE, FR, ES, PT, ZH, JA, KO |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16), GGUF, MLX |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-9B`, un transformer denso de aproximadamente 9.000 millones de parametros en bfloat16. El entrenamiento se estructura en dos etapas. La primera es un ajuste supervisado de una epoca con LoRA (`r = 64`, `alpha = 128`, `completion_only_loss = True`, `max_seq_length = 4096`) sobre 13.665 pares estrictamente limpiados, con exactitud numerica y de Markdown, que emparejan texto generado por IA con prosa humana autentica anterior a 2022. Los pares cubren nueve idiomas y 35 dominios (empresa, finanzas personales, derecho, politica y Federal Register, ingenieria de software, escritura, academia, arXiv, Hacker News, Wikinews, RFC de IETF 7200-8104 y Wikipedia en formato Markdown medio, largo y extra-largo de 750 a 1.600 palabras). Los datos se generaron a partir de tres familias de profesores: gpt-4o-mini, gpt-4.1-mini y gemini-3.1-flash-lite-preview.

La segunda etapa es un DPO offline (`beta = 0.08`, `lr = 5e-6`, `max_new_tokens = 2000`) sobre 2.000 prompts: 1.500 en ingles que optimizan una pila sustituta calibrada de Desklib + RoBERTa, filtrada por `trigram_jaccard < 0.55`, numeros exactos, encabezados Markdown y un juez factual estricto basado en gpt-4.1-mini; y 500 prompts multilingues (RU, DE, FR, ES, PT, ZH, JA, KO) filtrados unicamente por comprobaciones duras de hechos y escritura mas el juez, sin dilucion por detectores en ingles. La inferencia emplea plantilla ChatML con `enable_thinking=False`, `temperature=0.85` y `top_p=0.92`.

## Capacidades

- Reescritura de prosa generada por IA hacia una cadencia humana natural en una sola pasada, sin muestreo Best-of-K.
- Preservacion de fidelidad numerica y factual (el autor declara 98,3 % de numeros exactos y 93,9 % de fidelidad factual estricta).
- Soporte multilingue en nueve idiomas: ingles, ruso, aleman, frances, espanol, portugues, chino, japones y coreano.
- Tratamiento de Markdown, incluidos encabezados y documentos de hasta 750-1.600 palabras en los datos de entrenamiento.
- Estilo conversacional y transferencia de estilo con preservacion de hechos (factual style transfer).
- Integracion con la biblioteca y CLI `remove-ai-watermarks` para el procesamiento de documentos.
- Compatibilidad con backends GGUF (llama.cpp, Ollama) y MLX para Apple Silicon.
- No se documentan capacidades de tool calling, agentes, vision ni audio en la informacion disponible.

## Casos de uso

- Reescritura de borradores generados por IA antes de publicacion: la CLI `remove-ai-watermarks text invisible draft.md -o clean.md` procesa un Markdown y devuelve una version con cadencia humana preservando numeros y estructura, adecuada para equipos editoriales que parten de borradores asistidos por IA.
- Contenido financiero y legal: el modelo se entreno especificamente en dominios de finanzas, derecho y politica con exactitud numerica estricta, por lo que resulta apropiado para reescribir informes donde alterar una cifra seria critico.
- Documentacion tecnica y RFC: al cubrir ingenieria de software y RFC de IETF, puede reescribir especificaciones y documentacion manteniendo terminologia y referencias normativas.
- Localizacion multilingue: con soporte para nueve idiomas, permite homogeneizar el tono de textos generados por IA en distintos mercados sin reentrenar por idioma.
- Procesamiento por lotes en pipelines: al ofrecer pesos GGUF Q4_K_M de 5,3 GiB y variantes MLX, puede desplegarse en servidores modestos o equipos Apple Silicon para reescritura masiva de articulos y entradas de blog.
- Articulos academicos y de divulgacion: entrenado con datos de arXiv, academia y Wikipedia, sirve para suavizar textos generados por IA en publicaciones de divulgacion manteniendo citas y cifras.
- Moderacion de estilo en plataformas de contenido: puede integrarse para normalizar el tono de textos enviados por usuarios y reducir la huella de generacion automatica antes de su publicacion.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente), evaluados en 1-shot:

| Modelo (1-shot) | Parametros | GPTZero 5.0b tasa humano | GPTZero 5.0b AI media / mediana | Juez factual estricto (N=115, 9 idiomas) | Numeros exactos (N=115, 9 idiomas) |
|---|---:|---:|---:|---:|---:|
| RAIW `qwen35-9b-v6-dpo` (este modelo) | 9B | 21/22 (95,5 %) | 0,0727 / 0,0001 | 108/115 (93,9 %) | 113/115 (98,3 %) |
| RAIW `qwen35-4b-v6-dpo` (4B compacto) | 4B | 11/12 (91,7 %) | 0,1097 / 0,0005 | 104/115 (90,4 %) | 112/115 (97,4 %) |
| RAIW `qwen35-9b-v5-dpo` (version anterior, N=180) | 9B | 40/40 (100 %) | 0,0186 / 0,0001 | 148/180 (82,2 %) | 175/180 (97,2 %) |

El autor indica que la version 9B-v6 obtuvo un 100 % de tasa humano en los 11 dominios en ingles de empresa, derecho, finanzas, politica, ingenieria de software, escritura, academia, RFC, Hacker News, Wikinews y Markdown largo.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 16,7 GiB solo para pesos, mas overhead de activaciones y contexto; se recomienda al menos 24 GiB para inferencia comoda.
- Cuantizacion GGUF Q4_K_M: 5,3 GiB, apta para GPU de consumo con 8-12 GiB de VRAM.
- Cuantizacion GGUF Q8_0: 8,9 GiB.
- MLX 4-bit para Apple Silicon: 4,69 GiB, adecuado para equipos Mac con memoria unificada de 16 GiB o mas.
- GPU recomendadas: A100, H100 o RTX 4090 para bf16; RTX 3090/4080 o superiores para cuantizaciones Q8_0; tarjetas de 8-12 GiB para Q4_K_M.
- Opciones de despliegue: transformers, llama.cpp, Ollama (con `Modelfile` proporcionado), MLX y la CLI `remove-ai-watermarks`; no se menciona soporte explicito de vLLM o TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RAIW Text Rewriter 9B (este modelo) | ~9B | No disponible (entrenamiento a 4096) | Reescritura factual multilingue, 9 idiomas | Apache-2.0 | Hugging Face, GGUF, MLX |
| RAIW Text Rewriter 4B | ~4B | No disponible | Misma tarea, version compacta | Apache-2.0 | Hugging Face, GGUF, MLX |
| Qwen3.5-9B (modelo base) | ~9B | No disponible | Modelo generico de proposito general | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks de terceros ni de otros modelos de reescritura comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente.
- El modelo esta especializado en reescritura de prosa; no se documentan capacidades de razonamiento general, codigo, matematicas avanzadas, vision ni tool calling.
- Riesgo de alucinacion o de alteracion sutil de hechos pese a la fidelidad declarada del 93,9 %; conviene revisar manualmente contenido critico.
- El entrenamiento usa `max_seq_length = 4096`; la longitud de contexto efectiva no se especifica y los documentos muy largos pueden requerir troceado.
- La model card declara solo EN y RU como idiomas en el campo `language`, aunque el entrenamiento cubre nueve; el rendimiento fuera de EN y RU puede ser menos fiable.
- El uso esta orientado a eliminar marcas de agua de texto generado por IA; conviene revisar las implicaciones eticas y las politicas de las plataformas donde se publique el contenido resultante.
- Licencia Apache-2.0: permite uso comercial, pero se recomienda conservar los avisos de atribucion correspondientes.
- No se documentan sesgos especificos; al derivar de Qwen3.5-9B, puede heredar los sesgos del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wiltodelta/raiw-text-rewriter-9b
- Version GGUF: https://huggingface.co/wiltodelta/raiw-text-rewriter-9b-GGUF
- Version Ollama: https://huggingface.co/wiltodelta/ai-text-humanizer
- Version MLX 4-bit: https://huggingface.co/wiltodelta/raiw-text-rewriter-9b-mlx-4bit
- Version compacta 4B: https://huggingface.co/wiltodelta/raiw-text-rewriter-4b
- Repositorio de la herramienta: https://github.com/wiltodelta/remove-ai-watermarks
