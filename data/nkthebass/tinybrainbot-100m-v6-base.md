# nkthebass/tinybrainbot-100m-v6-base

## Resumen

TinyBrainBot-100M-v6-Base es un modelo de lenguaje base de 100 millones de parámetros entrenado desde cero por el desarrollador independiente nkthebass. Se trata de una implementación estándar de `LlamaForCausalLM` (sin código personalizado) que continúa el entrenamiento de su predecesor, TinyBrainBot-100M-v5.1-Base, con 10.000 millones de tokens adicionales de texto web de amplia cobertura, alcanzando un total de 39.600 millones de tokens vistos durante el entrenamiento.

El modelo se posiciona en la categoría de modelos de lenguaje pequeños (SLM) orientados a investigación y experimentación con recursos limitados. Su relevancia radica en que, pese a su reducido tamaño, supera a GPT-2 (124M) y a SmolLM2-135M en el índice de inteligencia de la Open SLM Leaderboard, con 27,20 puntos frente a 13,58 y 27,13 respectivamente. Es un modelo base puro: continúa texto, no mantiene conversaciones ni sigue instrucciones.

La arquitectura es un transformer decoder-only con atención de grupos de consultas (GQA), normalización RMSNorm, activación SwiGLU y embeddings rotatorios (RoPE). Su ventana de contexto es de solo 1.024 tokens, lo que lo limita a tareas de continuación de texto corto y generación de fragmentos breves.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (LlamaForCausalLM), GQA, SwiGLU, RMSNorm, RoPE |
| Parámetros totales | 100.092.672 (75,5M sin embeddings + 24,6M embedding atado) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantización | F16, Q8_0, Q4_K_M (GGUF); safetensors en precisión original |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |
| Dimensión oculta | 768 |
| Capas | 12 |
| Cabezas de consulta / KV | 12 cabezas de 64 dimensiones / 4 cabezas KV (GQA) |
| Dimensión FFN (SwiGLU) | 2.048 |
| Vocabulario | 32.000 tokens SentencePiece (el salto de línea es un token propio) |
| Tokens de entrenamiento | 39.600 millones |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer decoder-only convencional con 12 capas, dimensión oculta de 768 y 12 cabezas de atención de 64 dimensiones, de las cuales solo 4 son cabezas KV (atención de grupos de consultas, GQA), lo que reduce el coste de memoria en la caché KV durante la inferencia. Emplea SwiGLU con dimensión intermedia de 2.048, RMSNorm y embeddings rotatorios (RoPE). El vocabulario es de 32.000 tokens SentencePiece, con el detalle de que el salto de línea constituye un token independiente.

El entrenamiento acumula 39.600 millones de tokens: los 29.600 millones del modelo v5.1 más una fase adicional de 10.000 millones. En esa fase final se recalentó la tasa de aprendizaje durante 300 pasos hasta 6e-4, se mantuvo durante 8.000 millones de tokens de texto masivo y se decayó a cero sobre una mezcla densa en conocimiento de 2.000 millones de tokens. Los pesos publicados corresponden al paso final (151.147), con un ajuste posterior: se redujo la influencia del entrenamiento sintético en aritmética restando el cambio de pesos de 86 pasos de práctica aritmética exclusiva de las capas de atención 0-5, seguido de 13 pasos de refinamiento sobre texto de decaimiento ordinario con un 20% de práctica aritmética. La mezcla de datos incluye corpus como ClimbMix-400B, DCLM-Ultra, FineWeb-Edu, SmolLM-corpus, Cosmopedia, Wikipedia, Gooaq, ELI5, FinePhrase, OpenMathInstruct-2, UltraData-Math, FineMath, Orca-Math y un dataset propio de matemáticas. Según el autor, no se utilizaron datos de entrenamiento ni de test de los benchmarks evaluados.

## Capacidades

- Generación y continuación de texto en inglés: completa fragmentos, párrafos y respuestas breves a partir de un contexto dado.
- Razonamiento básico y sentido común: resuelve preguntas de opción múltiple de nivel elemental (ARC-Easy 57,03; PIQA 68,55).
- Aritmética elemental: resuelve operaciones y problemas aritméticos sencillos (ArithMark-3 44,30; 36,5 en problemas retenidos con temáticas y formulaciones no vistas).
- Comprensión lectora limitada: completa escenas y elige continuaciones plausibles (HellaSwag 37,52).
- Capacidad multilingüe: únicamente inglés; no se declara soporte de otros idiomas.
- No soporta tool calling ni function calling de forma nativa.
- No está diseñado para agentes ni razonamiento multi-paso.
- No dispone de modo de pensamiento (thinking mode), visión ni audio.
- Es un modelo base: no sigue instrucciones ni mantiene diálogos multi-turno.

## Casos de uso

- Experimentación educativa en entrenamiento de LLM: sirve como caso de estudio reproducible de un modelo entrenado desde cero con receta documentada (tasa de aprendizaje, mezcla de datos, ajuste de pesos), útil para cursos y laboratorios que quieran analizar el efecto de cada fase.
- Investigación en modelos pequeños: permite estudiar la relación entre tokens de entrenamiento y rendimiento en tareas de razonamiento elemental, comparando con GPT-2 o SmolLM2 con un coste computacional mínimo.
- Generación de texto asistida en local: con la cuantización Q4_K_M (66 MB) puede ejecutarse en CPU o en GPUs integradas para autocompletar textos breves, prototipos de escritura o generación de descripciones, gracias a su reducido tamaño.
- Pruebas de infraestructura de despliegue: su tamaño permite validar pipelines de vLLM, llama.cpp, Ollama, LM Studio o Jan con un modelo real sin consumir recursos significativos, antes de escalar a modelos mayores.
- Evaluación de técnicas de cuantización: al ofrecer F16, Q8_0 y Q4_K_M con salidas comparables en modo greedy, es útil para medir la degradación introducida por la cuantización en un modelo pequeño.
- Generación de datos sintéticos de bajo coste: puede producir continuaciones de texto para aumentar datasets de entrenamiento o para tareas de destilación, dado su bajo coste de inferencia y su licencia permisiva.
- Fine-tuning ligero: con 100M de parámetros y licencia Apache 2.0, es adecuado para ajuste supervisado en dominios concretos (clasificación de texto, generación de titulares, respuestas cortas) en una única GPU de consumo.

## Benchmarks y rendimiento

Resultados declarados por el autor (zero-shot, conjuntos de test completos, acc_norm; entre paréntesis, acc bruta). El índice de inteligencia procede de la Open SLM Leaderboard.

| Modelo | Parámetros | Int. Index | HellaSwag | ARC-E | ARC-C | PIQA | ArithMark-3 |
|---|--:|--:|--:|--:|--:|--:|--:|
| TinyBrainBot-100M-v6-Base | 100,1M | 27,20 | 37,52 | 57,03 | 36,09 | 68,55 | 44,30 |
| (acc bruta) | | 26,35 | 32,48 | 65,03 | 33,79 | 68,50 | 44,20 |
| TinyBrainBot-100M-v5.1-Base | 100,1M | 26,07 | 34,98 | 57,15 | 34,47 | 67,52 | 47,00 |
| KLM-1.6 | 99,0M | 33,95 | 45,28 | 61,07 | 33,53 | 70,18 | 55,90 |
| GPT-X3-150M | 149M | 33,05 | 46,16 | 59,64 | 31,31 | 71,33 | 50,90 |
| KLM-1.5 | 99,0M | 30,26 | 43,74 | 59,68 | 32,68 | 68,55 | 48,20 |
| SmolLM2-135M | 135M | 27,13 | 43,22 | 58,63 | 29,69 | 68,44 | 39,20 |
| MobileLLM-R1-140M-base | 140M | 24,64 | 33,84 | 49,92 | 24,74 | 63,22 | 65,70 |
| void.1 | 90,2M | 24,38 | 39,46 | 49,32 | 29,35 | 67,19 | 43,70 |
| Supra2-100M-Base | 101M | 19,41 | 35,98 | 47,81 | 24,83 | 65,40 | 36,90 |
| GPT-2 | 124M | 13,58 | 31,26 | 39,35 | 22,35 | 62,08 | 35,70 |

En 1.380 problemas aritméticos retenidos, con temáticas y formulaciones no vistas durante el entrenamiento, el modelo obtiene 36,5 (frente a 44,3 en el ArithMark-3 público).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 200 MB en F16, 107 MB en Q8_0 y 66 MB en Q4_K_M para los pesos; la caché KV es despreciable por el contexto de 1.024 tokens y las 4 cabezas KV.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM, incluidas GTX 1050, RTX 3050, RTX 4090, A100 o H100; también funciona en CPU.
- Cabe sobradamente en GPUs de consumo, en GPUs integradas e incluso en dispositivos de bajos recursos.
- Opciones de despliegue: transformers, llama.cpp, LM Studio, Ollama, Jan y text-generation-inference (el modelo declara compatibilidad con endpoints). Los GGUF están configurados con `add_space_prefix=false`, por lo que conviene iniciar el prompt en crudo con un espacio para reproducir la salida greedy de transformers.
- Latencia y throughput: no se han publicado datos concretos; por el tamaño del modelo, se espera una latencia de milisegundos por token en GPU y de decenas de milisegundos en CPU, aunque esta estimación no está verificada por el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Int. Index | Licencia | Disponibilidad |
|---|--:|--:|--:|---|---|
| TinyBrainBot-100M-v6-Base | 100,1M | 1.024 | 27,20 | Apache 2.0 | Hugging Face (safetensors y GGUF) |
| SmolLM2-135M | 135M | 8.192 (según model card pública) | 27,13 | Apache 2.0 | Hugging Face |
| GPT-2 | 124M | 1.024 | 13,58 | MIT | Hugging Face |
| MobileLLM-R1-140M-base | 140M | no disponible | 24,64 | no disponible | Hugging Face |

Frente a SmolLM2-135M, TinyBrainBot ofrece un índice de inteligencia ligeramente superior con menos parámetros y una licencia igualmente permisiva, aunque su contexto es mucho más corto y su soporte idiomático se limita al inglés. Frente a GPT-2, la mejora en razonamiento es sustancial (27,20 frente a 13,58), aunque GPT-2 mantiene una licencia MIT y un ecosistema de herramientas más amplio. MobileLLM-R1-140M-base destaca en aritmética (65,70) pero queda por debajo en el resto de métricas.

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones ni mantiene conversaciones; requiere prompts de continuación de texto.
- Ventana de contexto muy corta (1.024 tokens), insuficiente para documentos largos o diálogos multi-turno.
- Solo soporta inglés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Riesgo elevado de alucinación y de generar texto incoherente en temas especializados, dado su tamaño y su entrenamiento limitado.
- Rendimiento débil en razonamiento complejo (ARC-Challenge 36,09; HellaSwag 37,52), muy por debajo de modelos de mayor tamaño.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false`).
- No dispone de tool calling, agentes ni modo de razonamiento; no es adecuado para pipelines de producción que requieran estas capacidades.
- La licencia Apache 2.0 permite uso comercial, pero la calidad del modelo limita su aplicabilidad en entornos productivos reales.
- El ajuste de pesos del 27 de noviembre de 2026 redujo el rendimiento en ArithMark-3 de 51,6 a 44,3; conviene tener en cuenta la versión de los pesos al reproducir resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nkthebass/tinybrainbot-100m-v6-base
- Modelo predecesor: https://huggingface.co/nkthebass/tinybrainbot-100m-v5.1-base
- Open SLM Leaderboard: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
