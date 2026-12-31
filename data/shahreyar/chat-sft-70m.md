# Shahreyar/chat-sft-70m

## Resumen

`chat-sft-70m` es un modelo de lenguaje conversacional de tipo GPT, con arquitectura decoder-only y unos 70 millones de parámetros, desarrollado por Shahreyar como proyecto educativo "from scratch". Incluye el tokenizador BPE a nivel de bytes, la arquitectura, el preentrenamiento y el ajuste supervisado, todo implementado desde cero siguiendo el libro *Build a Large Language Model (From Scratch)* de Sebastian Raschka. No es un modelo de `transformers`: la carga y la inferencia requieren el código del repositorio del autor.

Su entrenamiento tiene dos fases. Primero se preentrenó en TinyStories (2,1 millones de historias, ~417 millones de tokens, 3 épocas, loss de validación ~1,56) y después se ajustó completamente en 200.000 diálogos de SODA con pérdida calculada solo sobre los tokens de respuesta del bot, con una loss de validación final de 1,77 en los tokens de Bot. El resultado es un modelo pequeño capaz de mantener conversaciones simples y coherentes en inglés sobre temas cotidianos.

Es relevante como referencia didáctica y como caso extremo de eficiencia: un modelo conversacional de 69,7 millones de parámetros, contexto de 512 tokens y pesos en fp32 que cabe en cualquier ordenador, incluidas CPU, y cuyo pipeline completo (tokenizador, datos, entrenamiento y SFT) está documentado y reproducible. No está pensado para producción ni para tareas de razonamiento complejo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, pre-LayerNorm, activación GELU, embeddings posicionales aprendidos, sin weight tying |
| Parámetros totales | 69,7 M según la model card (71.759.360 según metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantización | No disponible (los pesos publicados están en fp32; no se documentan versiones cuantizadas) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `model.safetensors` (fp32) |

Capas / cabezas / `d_model`: 8 / 8 / 768. Tokenizador: BPE a nivel de bytes entrenado desde cero sobre TinyStories, con vocabulario de 8.192 tokens. Token de fin de texto: `<|endoftext|>` (id 267).

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only estándar con pre-LayerNorm, GELU, embeddings posicionales aprendidos y sin atado de pesos entre la capa de embedding y la de salida. Consta de 8 capas, 8 cabezas de atención y una dimensión de modelo de 768, con 69,7 M de parámetros. El tokenizador es un BPE a nivel de bytes entrenado desde cero sobre TinyStories, con un vocabulario de 8.192 tokens; no se ha reutilizado un tokenizador externo.

El preentrenamiento usó TinyStories (2,1 millones de historias, aproximadamente 417 millones de tokens) durante 3 épocas, con batch de 128, AdamW con lr 3e-4, schedule coseno con warmup y BF16 en una A100, alcanzando una loss de validación final de aproximadamente 1,56. La fase de SFT fue de ajuste completo sobre 200.000 diálogos de SODA, filtrando los que no tenían exactamente dos hablantes estrictamente alternantes y descartando (no truncando) los que superaban 512 tokens (~0,4 %). La pérdida se calculó solo sobre los tokens de Bot, enmascarando los turnos de User con -100 y entrenando el EOS tras cada respuesta. Optimización: AdamW, lr 1e-4, warmup del 5 % y decaimiento coseno hasta 1e-5, weight decay 0,1, betas (0,9, 0,95), clipping de gradiente a 1,0, 2 épocas, agrupación de diálogos de longitud similar con un presupuesto de ~16.000 tokens por paso y ~2 % de padding. Todo el SFT consumió 12,8 minutos y 16 GB de memoria pico en una A100 con BF16.

No se documenta RLHF ni DPO: el alineamiento conversacional proviene exclusivamente de SFT supervisado sobre SODA. El formato de chat es texto plano con turnos `User:` / `Bot:` y `<|endoftext|>` tras cada respuesta del bot; no hay tokens especiales de sistema ni de rol más allá de esa convención textual.

## Capacidades

- Generación de texto conversacional en inglés con turnos cortos y coherentes sobre temas cotidianos.
- Continuación de historias simples, heredada del preentrenamiento en TinyStories.
- Mantenimiento de diálogo multiturno dentro de la ventana de 512 tokens, siempre que el historial se construya con el formato `User:` / `Bot:`.
- Comprensión de inglés básico dentro del dominio de SODA y TinyStories (vida diaria, emociones simples, pequeñas narrativas).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingüe: solo inglés.
- No se documenta modo "thinking" ni etiquetas think.
- No se documentan capacidades de visión, audio ni matemáticas avanzadas.

## Casos de uso

- Aprendizaje y docencia de LLM: el modelo sirve para reproducir de principio a fin un pipeline real (tokenizador, preentrenamiento, SFT, generación) con código propio y un coste de cómputo mínimo; se puede ejecutar en portátiles y comparar la loss entre fases.
- Pruebas de infraestructura de inferencia: por su tamaño (menos de 300 MB en fp32) y su dependencia exclusiva de torch, es útil como banco de pruebas para implementar generación con top-k, temperatura y parada por EOS antes de pasar a modelos mayores.
- Experimentos de formatos de chat: permite estudiar cómo el diseño del texto de los turnos (`User:` / `Bot:`) y la inserción manual del token EOS afectan a la coherencia de la conversación sin el coste de entrenar un modelo grande.
- Generación de historias cortas y ejercicios de escritura creativa simple en inglés: la herencia de TinyStories le permite producir narrativas breves y gramaticalmente sencillas, útil como base para demos en talleres.
- Evaluación comparativa de técnicas de SFT: el autor documenta la mejora de la loss de validación de Bot (4,31 antes de SFT, 2,63 con 20k diálogos y 1,77 con 200k), lo que permite replicar el experimento de escalado de datos de ajuste.
- Investigación sobre modelos pequeños en CPU: sirve para medir latencia y throughput de un transformer de 70 M en entornos sin GPU y para construir líneas base en estudios sobre eficiencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible (no hay datos de MMLU, HumanEval, GSM8K ni similares). Lo único que aporta el autor son valores de loss de validación:

| Fase | Loss de validación (tokens de Bot) |
|---|---|
| Antes del SFT | 4,31 (medido en 1k diálogos de SODA) |
| SFT reducido: 20k diálogos, 50 pasos | 2,63 (medido en 1k diálogos de SODA) |
| Modelo publicado: 200k diálogos, 2 épocas | 1,77 |

También se ofrece una comparación cualitativa de respuestas antes y después de escalar el SFT (por ejemplo, ante "I just got a new puppy." la versión con 20k diálogos responde "Oh, that's great! What kind of puppy do you want?" y la versión publicada responde "That's great! What kind of puppy is it?"). No hay más métricas cuantitativas disponibles.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con pesos en fp32 (~287 MB) y contexto de 512 tokens, el consumo esperado está por debajo de 1 GB en GPU y de varios cientos de MB en RAM si se ejecuta en CPU.
- GPU recomendadas: el autor solo indica que "se ejecuta en CPU; la GPU es opcional"; para entrenamiento usó una A100 (12,8 minutos y 16 GB pico en la fase SFT).
- Cabe en cualquier GPU consumer: RTX 4090, RTX 3090, RTX 4080, GPUs de gama media y portátiles son sobradamente suficientes; también funciona en CPU.
- Opciones de despliegue: no es compatible con vLLM, TGI, llama.cpp ni Ollama de forma directa, porque es una arquitectura propia que no implementa la interfaz de `transformers` y no se distribuye en GGUF. El despliegue documentado es mediante el repositorio del autor (PyTorch + safetensors + huggingface_hub) con una función `chat()` de ejemplo.
- Latencia y throughput estimados: no disponible (el autor no publica mediciones; con 70 M de parámetros y 512 tokens de contexto es razonable esperar inferencia interactiva en CPU, pero no hay cifras oficiales).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| chat-sft-70m (este modelo) | 69,7 M (71.759.360 según Hub) | 512 tokens | Transformer decoder-only propio | MIT | Hugging Face + repo GitHub del autor |
| GPT-2 small (OpenAI) | 124 M | 1.024 tokens | Transformer decoder-only | MIT | Pretrained, no ajustado a chat; soporte en `transformers` |
| TinyStories-33M / modelos TinyStories | 33 M – 70 M aprox. | 512 tokens | Transformer decoder-only | Variable según modelo | Hugging Face; generación de historias, no chat |
| DialoGPT-small | 117 M | 1.024 tokens | GPT-2 ajustado a diálogo | MIT | Hugging Face, soporte en `transformers` |

Comparación cualitativa: frente a DialoGPT-small o GPT-2 small, este modelo es más pequeño (~70 M frente a ~117–124 M), tiene un contexto menor (512 frente a 1.024) y carece de integración con `transformers`, pero está explícitamente ajustado a formato conversacional y documenta su pipeline completo de entrenamiento desde cero. Frente a los modelos entrenados solo en TinyStories, añade una fase de SFT conversacional. No hay benchmarks comunes publicados para comparar rendimiento de forma objetiva.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; dado el corpus (TinyStories y SODA), es probable que reproduzca los tópicos y estereotipos presentes en historias infantiles y en diálogos cotidianos de SODA, pero no hay evaluación al respecto.
- Riesgo de alucinación: alto en términos relativos; con 70 M de parámetros y entrenamiento limitado a narrativas simples y diálogos cotidianos, no debe usarse para preguntas factuales, código ni matemáticas.
- Limitaciones de contexto e idioma: ventana de 512 tokens y solo inglés; no hay soporte multilingüe y los diálogos que exceden el contexto se descartaron durante el entrenamiento, por lo que el comportamiento con contextos largos no está validado.
- Restricciones de licencia: licencia MIT, que permite uso comercial y modificación con atribución; no obstante, las licencias de los datasets de origen (TinyStories y SODA) deben revisarse por separado si el uso comercial es relevante.
- Compatibilidad: es una arquitectura propia; no se puede cargar con `transformers`, `vLLM`, `llama.cpp` ni `Ollama` sin trabajo adicional. Exige clonar el repositorio del autor y usar sus clases `GPTConfig`, `LLM` y `BPETokenizer`.
- Detalles de uso críticos: el prompt debe terminar en `Bot:` sin espacio final; las respuestas empiezan con un token con espacio inicial; hay que detener la generación en `<|endoftext|>` (id 267); y el tokenizador `encode()` no reconoce `<|endoftext|>` en texto continuo, por lo que los ids deben construirse segmento a segmento insertando 267 manualmente.
- Caveat de producción: es un proyecto educativo sin evaluaciones de seguridad, sin filtrado de contenido, sin versión cuantizada y con mejoras de coherencia limitadas a diálogos cortos; no se recomienda su despliegue en aplicaciones reales orientadas a usuarios.
- Inconsistencia de metadatos: la model card indica 69,7 M de parámetros y los metadatos del Hub 71.759.360; conviene verificar al cargar los pesos.

## Enlaces

- Hugging Face: https://huggingface.co/Shahreyar/chat-sft-70m
- Repositorio de código: https://github.com/naamShahreyar/LLM-From-Scratch
- Dataset de preentrenamiento: https://huggingface.co/datasets/roneneldan/TinyStories
- Dataset de SFT: https://huggingface.co/datasets/allenai/soda
