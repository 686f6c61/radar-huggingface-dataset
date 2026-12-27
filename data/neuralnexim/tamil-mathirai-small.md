# NeuralNexim/tamil-mathirai-small

## Resumen
tamil-mathirai-small es un modelo de lenguaje base de 62,3 millones de parámetros desarrollado por NeuralNexim, entrenado desde cero sobre 2.450 millones de tokens de texto en tamil, principalmente noticias y web. Se trata de un modelo decodificador de estilo Llama con 12 capas, tamaño oculto de 512, 8 cabezas de atención, SwiGLU, RoPE y embeddings atados, con una ventana de contexto de 1.024 tokens. Su tokenizador Unigram de 48.036 tokens está diseñado específicamente para tamil, con una fertilidad de 1,61 tokens por palabra.

El modelo no tiene ajuste por instrucciones ni plantilla de chat: es un modelo de finalización de texto sin procesar que continúa el texto que se le proporciona. Su relevancia radica en su tamaño reducido, que permite ejecutarlo en CPU con llama.cpp (el GGUF en q8_0 ocupa 76 MB y el f16 127 MB), y en que está entrenado nativamente en tamil en lugar de traducido. Es adecuado para adaptación de dominio, clasificación en tamil, investigación sobre modelos pequeños y evaluación de arquitecturas, pero no para asistencia conversacional ni para inglés de calidad.

La avaliação publicada por el autor indica que el modelo elige la oración correcta en el 98,03% de 3.000 pares mínimos en tamil (orden de palabras, terminaciones de caso, ortografía), medidos sobre texto no visto. No se han publicado comparaciones con otros modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador estilo Llama: 12 capas, tamaño oculto 512, 8 cabezas, SwiGLU (dimensión intermedia 1.365), RoPE, embeddings atados |
| Parametros totales | 62.349.824 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | GGUF (q8_0, f16); safetensors en precisión original |
| Idiomas soportados | Tamil (ta), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento
El modelo sigue una arquitectura transformer de decodificador con características de Llama: 12 capas, tamaño oculto de 512, 8 cabezas de atención, activación SwiGLU con dimensión intermedia de 1.365, codificación posicional rotatoria (RoPE) y embeddings atados entre entrada y salida. El tokenizador es un Unigram de 48.036 tokens denominado `hf_pua`, con una fertilidad de 1,61 tokens por palabra en tamil que evita dividir letras tamil (akshara) entre tokens.

El entrenamiento se realizó desde cero sobre 2.450 millones de tokens de texto en tamil, mayoritariamente noticias y web, con el conjunto de datos ai4bharat/sangraha. El texto se normalizó en NFC y se convirtió cada salto de línea en un espacio, de modo que el modelo espera una línea por documento. Los documentos se separan con el token `[SEP]` (id 3) y el relleno es id 0 (`[PAD]`). No se aplicó RLHF ni DPO. La configuración de generación incorpora control de repetición (repetición_penalty 1,15 y no_repeat_ngram_size 4); sin ellos, la decodificación greedy entra en bucles (el 88% de las secuencias de 4 tokens eran repeticiones en una prueba de 10 prompts).

## Capacidades
- Generación de texto en tamil con prosa fluida de estilo noticioso; el modelo es más fuerte en noticias y texto web.
- Finalización de texto sin instrucciones: continúa el prompt proporcionado sin plantilla de chat.
- Coherencia local en tamil: elige correctamente la oración en el 98,03% de 3.000 pares mínimos en tamil.
- Capacidad limitada de inglés; el autor indica que no es adecuado para inglés de calidad.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de modo de pensamiento (thinking mode), visión ni audio.
- No es un modelo de chat ni sigue instrucciones.

## Casos de uso
- Clasificación de texto en tamil: con 62M de parámetros, puede ajustarse en una sola GPU de consumo para tareas de clasificación de noticias o reseñas, aprovechando su tokenizador nativo y su buena representación de tamil.
- Puntuación de texto y detección de calidad: usable para puntuar fluidez o detectar texto mal formado en tamil, ya que el modelo se entrenó sobre 2.450 millones de tokens de noticias y web.
- Adaptación de dominio: al ser un modelo base pequeño, puede afinarse para dominios específicos en tamil (legal, salud, administración) con costes reducidos.
- Generación de borradores de noticias cortas: el modelo produce prosa noticiosa coherente en tamil, adecuada para generar borradores o completar titulares y sumarios, siempre con revisión humana.
- Investigación sobre modelos pequeños en tamil: sirve como referencia para estudiar el comportamiento de modelos de 62M de parámetros con tokenizador específico y contexto de 1.024 tokens.
- Ejecución en entornos sin GPU: el GGUF q8_0 de 76 MB se ejecuta en CPU con llama.cpp sin clave de API ni red, útil para prototipos y entornos aislados.
- Evaluación de tokenizadores: su tokenizador Unigram con fertilidad de 1,61 tokens por palabra en tamil puede usarse como referencia en estudios comparativos de tokenización para lenguas dravídicas.

## Benchmarks y rendimiento
El autor no ha publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) y no los ha comparado con otros modelos. El único dato cuantitativo publicado es la evaluación en 3.000 pares mínimos en tamil, con un 98,03% de acierto al elegir la oración correcta (orden de palabras, terminaciones de caso, ortografía).

| Evaluacion | Resultado |
|---|---|
| Pares minimos en tamil (3.000 pares) | 98,03% de acierto |
| Comparacion con otros modelos | No disponible |

## Requisitos de hardware
- VRAM para inferencia: el f16 ocupa 127 MB de pesos; el q8_0 GGUF ocupa 76 MB; el modelo completo en fp32 ronda los 250 MB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; también se ejecuta en CPU.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo actual (RTX 3060, RTX 4090, etc.) y en CPUs convencionales.
- Opciones de despliegue: llama.cpp (el GGUF fue validado en CPU), transformers con PyTorch, y text-generation-inference (etiqueta del repo). No se menciona soporte de vLLM ni Ollama en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No disponible. El autor indica explícitamente que no ha comparado el modelo con otros.

| Modelo | Parametros | Contexto | Idiomas | Licencia | Comparacion |
|---|---|---|---|---|---|
| tamil-mathirai-small | 62,3M | 1.024 | ta, en | Apache-2.0 | Este modelo |
| Alternativas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Es un modelo base sin ajuste por instrucciones ni plantilla de chat; no debe usarse como asistente conversacional.
- Riesgo alto de alucinación: el ejemplo de la model card inventa el nombre de un responsable meteorológico y detalles de la noticia.
- El texto generado puede reproducir pies de página promocionales y plantillas de sitios web que sobrevivieron a la limpieza del corpus; se recomienda limitar la longitud de generación.
- Contexto limitado a 1.024 tokens, insuficiente para documentos largos o conversaciones multi-turno.
- Inglés de calidad limitada; el modelo está orientado a tamil.
- Requiere control de repetición: sin repetition_penalty y no_repeat_ngram_size, la decodificación greedy entra en bucles (88% de secuencias de 4 tokens repetidas en la prueba del autor).
- Espera una línea por documento (saltos de línea convertidos en espacio) y documentos separados por el token `[SEP]` (id 3).
- Licencia Apache-2.0 para los pesos, pero el autor remite a las licencias de las fuentes de entrenamiento para los datos; conviene revisar ai4bharat/sangraha antes de uso comercial.
- Sin resultados de benchmarks estándar ni comparativas con otros modelos; la evaluación es limitada a pares mínimos en tamil.

## Enlaces
- Hugging Face: https://huggingface.co/NeuralNexim/tamil-mathirai-small
- Conjunto de datos ai4bharat/sangraha: https://huggingface.co/datasets/ai4bharat/sangraha
- Artículo arXiv referenciado en las etiquetas: https://arxiv.org/abs/2403.06350
- Evaluación incluida en el repositorio: carpeta `eval/` del repositorio de Hugging Face
