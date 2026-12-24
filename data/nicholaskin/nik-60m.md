# NicholasKin/Nik-60M

## Resumen
Nik-60M es un modelo de lenguaje denso de 59,49 millones de parámetros desarrollado por NicholasKin, entrenado desde cero en chino y publicado como vista previa de investigación. Emplea una arquitectura transformer con GQA de 8 cabezas de consulta y 4 de clave/valor, RoPE, SwiGLU, RMSNorm y embeddings atados, con un vocabulario SentencePiece BPE de 24.000 tokens y 15 capas de dimensión 512.

El modelo se entrenó en tres fases con un total de 1.200 millones de tokens y posteriormente se extendió su ventana de contexto de 1.024 a 4.096 tokens mediante 100 millones adicionales de tokens y un ajuste de la frecuencia base de RoPE de 10.000 a 100.000. Sobre esa base se derivaron tres ramas especializadas mediante SFT: chat con formato ChatML, recuperación de memoria mediante embeddings de 512 dimensiones con mean pooling y clasificación multitarea con nueve cabezas lineales.

Su relevancia es metodológica más que práctica: documenta de forma reproducible el pipeline completo de preentrenamiento, extensión de contexto y adaptación a tareas concretas para un modelo de escala reducida, con código, datos, scripts de evaluación y resultados publicados en GitHub. No está pensado como asistente conversacional de producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con GQA (8 cabezas de consulta, 4 de clave/valor), RoPE, SwiGLU, RMSNorm y embeddings atados |
| Parametros totales | 59,49 M (d=512, 15 capas, head_dim 64, FFN 1536) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.024 tokens en el checkpoint base; 4.096 tokens tras la extensión de contexto |
| Tipos de cuantizacion | No disponible (los checkpoints se distribuyen en precisión de entrenamiento, bf16) |
| Idiomas soportados | Chino (zh) |
| Licencia | No disponible (el autor indica que el modelo no declara licencia) |
| Formato de pesos | Checkpoints de PyTorch (`torch.save` en dict con model/opt/config/args); no se distribuyen safetensors ni GGUF |
| Vocabulario | 24.000 tokens (SentencePiece BPE con byte fallback, `<|endoftext|>` = 1) |
| Tamano del repositorio | 2,1 GB |

## Arquitectura y entrenamiento
Nik-60M es un transformer decoder-only denso de 15 capas y dimensión 512, con 8 cabezas de consulta y 4 de clave/valor (GQA), dimensión de cabeza 64, FFN SwiGLU de 1536, normalización RMSNorm, codificación posicional rotatoria RoPE y embedding atado con la salida. El vocabulario es de 24.000 tokens con SentencePiece BPE y byte fallback.

El preentrenamiento se divide en tres fases que suman 1.200 millones de tokens y 24.415 pasos: una primera fase de 900 millones de tokens con distribución amplia, una segunda de 180 millones con datos de alta calidad, lógica y código, y una tercera de 120 millones en modo de annealing. Se optimizó con AdamW, learning rate de 6e-4 a 6e-5 con decaimiento coseno, warmup de 200 pasos, clipping de gradiente a 1.0, precisión bf16 y gradient checkpointing. La extensión de contexto a 4.096 tokens se realizó con 100 millones de tokens adicionales y 3.051 pasos, con learning rate de 6e-5 a 6e-6 y ajuste de RoPE de θ=10.000 a θ=100.000. No se aplicó RLHF, DPO ni alineación de seguridad en ninguna fase.

## Capacidades
- Generación de texto en chino con decodificación incremental mediante KV-cache y controles de temperatura, top-k, top-p y penalización por repetición.
- Razonamiento y lógica incipientes gracias a la segunda fase de preentrenamiento con datos de lógica y código, aunque sin evaluación específica publicada.
- Procesamiento de contexto de hasta 4.096 tokens en el checkpoint `nik60m-ctx4k.pt`, con una ventaja medida de +0,2723 de loss en los últimos 1.024 tokens.
- Recuperación de memoria mediante embeddings: la rama `nik60m-embedding.pt` produce vectores de 512 dimensiones con mean pooling (R@1 de 0,9875 en el conjunto de evaluación).
- Clasificación multitarea: la rama `nik60m-decision.pt` añade nueve cabezas lineales sobre la base para tareas de decisión (tono, indicaciones, perspectiva y época, con precisión variable).
- Conversación en formato ChatML mediante `nik60m-chat-sft.pt`, con calidad limitada.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento explícito.

## Casos de uso
- Investigación en preentrenamiento: replicar o ampliar el pipeline de tres fases con 1.200 millones de tokens permite estudiar el efecto de la composición de datos y del annealing en un modelo de 60 M de parámetros que cabe en una GPU de consumo.
- Estudio de extensión de contexto: comparar los checkpoints de 1.024 y 4.096 tokens para medir el coste en la ventana original (la loss estándar de 1.024 pasa de 3,488 a 3,590) frente a la ganancia en secuencias largas.
- Búsqueda semántica en pequeños corpus en chino: la rama de embeddings de 512 dimensiones con mean pooling permite indexar documentos y recuperar fragmentos con R@1 de 0,9875 en datos del mismo dominio, adecuada para prototipos sobre conjuntos reducidos.
- Clasificación de texto con etiquetas múltiples: las nueve cabezas de la rama de decisión ofrecen una base para experimentar con tareas débiles de tono, perspectiva o época, asumiendo precisión baja en varias de ellas (F1 de 0,0572 en época).
- Prototipado educativo de transformers: el código de inferencia con KV-cache y el tokenizador permiten ilustrar el funcionamiento interno de GQA, RoPE y SwiGLU sobre un modelo de tamaño manejable.
- Exploración de SFT conversacional: la rama ChatML sirve para estudiar protocolos de ajuste supervisado y sus fallos típicos (tasa de parada de 0,375 en 24 generaciones, repeticiones y fuga de plantillas) antes de escalar a modelos mayores.
- Generación de texto con restricciones de recursos: al ocupar 238 MB en los checkpoints de las ramas adaptadas y 714 MB en los de preentrenamiento, es viable en entornos muy limitados de memoria.

## Benchmarks y rendimiento

| Evaluacion | Resultado |
|---|---|
| Base 1,2 B, loss en validación a 1.024 tokens | 3,48803 / perplejidad 32,721 |
| Extensión 4.096, loss en validación a 4.096 tokens | 2,82422 / perplejidad 16,848 |
| Extensión 4.096, misma ventana de 1.024 tokens | 3,59029 (regresión frente a 3,48803) |
| Base 1,2 B evaluado a 4.096 tokens antes de la extensión | 5,02416 / perplejidad 152 |
| Ganancia de contexto en los últimos 1.024 tokens (4.096) | +0,2723 de loss |
| Embedding, recuperación | R@1 0,9875 / R@5 0,9992 / R@10 0,9992 / MRR 0,9928; base zero-shot R@1 0,09 / MRR 0,1548 (mismo dominio, métricas fáciles) |
| Decisión, clasificación | Tono acc 0,3887 / F1 0,4012; indicación acc 0,4505 / F1 0,4420; perspectiva acc 0,7344 / F1 0,4907; época acc 0,4481 / F1 0,0572 |
| Chat SFT, loss en validación | 2,96552 / perplejidad 19,405; en 24 generaciones, stop_rate 0,375 y repetición media de 4 gramos 0,029 |

No se han publicado resultados en benchmarks estándar como MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware
- El checkpoint base y el de contexto extendido ocupan unos 714 MB cada uno; las ramas de chat, embedding y decisión ocupan unos 238 MB, por lo que la inferencia completa cabe con holgura en una GPU de consumo.
- VRAM estimada: entre 1 y 2 GB para los checkpoints de 714 MB con KV-cache para 4.096 tokens y batch pequeño; alrededor de 0,5-1 GB para las ramas de 238 MB.
- GPU recomendadas: no requiere hardware de gama alta. Cualquier GPU NVIDIA con al menos 4 GB de VRAM (RTX 3050, RTX 4090, T4, L4) es suficiente; también puede ejecutarse en CPU con PyTorch.
- Cabe en GPU de consumo: sí, incluidas tarjetas de gama de entrada y embebidas con memoria compartida.
- Opciones de despliegue: inferencia con el código propio del repositorio (`src/infer.py` y `src/chat.py`) sobre PyTorch 2.x y sentencepiece; no se publican pesos en GGUF ni safetensors, por lo que llama.cpp, Ollama, vLLM y TGI no funcionan sin una conversión previa (no disponible en el repositorio). El checkpoint se carga con `torch.load(..., map_location='cpu', weights_only=False)`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nik-60M | 59,49 M | 1.024 / 4.096 | Chino | No disponible | Checkpoints PyTorch en Hugging Face y código en GitHub |
| Modelos comparables de 60 M | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han identificado alternativas comparables en la información proporcionada.

## Limitaciones y advertencias
- Escala y datos insuficientes: 60 M de parámetros y 1.200 millones de tokens producen un modelo de investigación temprana, no un asistente conversacional utilizable; el propio autor lo califica así.
- Calidad conversacional: la rama ChatML muestra divagación, repeticiones (repetición media de 4 gramos de 0,029) y fuga de plantillas, con una tasa de parada de solo 0,375 en 24 generaciones.
- Regresión al extender el contexto: la loss estándar a 1.024 tokens empeora de 3,488 a 3,590 tras la extensión a 4.096, y la extensión se entrenó con solo 100 millones de tokens.
- Evaluaciones sesgadas al dominio de entrenamiento: las métricas de embedding se obtuvieron sobre datos de la misma fuente y el autor las describe como fáciles; la rama de decisión usa etiquetas débiles y condiciones previas a la generación, con varias tareas cerca del azar (F1 de 0,0572 en época).
- Ausencia de alineación: no se aplicó RLHF, DPO ni filtros de seguridad, por lo que no hay garantías frente a contenido inapropiado.
- Sesgos derivados del corpus en chino: el modelo solo soporta chino y hereda los sesgos de las fuentes utilizadas, que no están documentadas en detalle.
- Licencia sin declarar: al no existir licencia explícita, el uso comercial es incierto y requiere evaluar la procedencia de los datos con los que se entrenó, descritos como corpus locales o públicos de solo lectura.
- Formato de pesos no estándar: los checkpoints son diccionarios de `torch.save` con `weights_only=False`, lo que exige precaución al cargarlos y complica su integración en servidores de inferencia habituales.
- Riesgo de alucinación elevado por la baja capacidad del modelo y la ausencia de datos de entrenamiento verificables.

## Enlaces
- Hugging Face: https://huggingface.co/NicholasKin/Nik-60M
- Repositorio GitHub: https://github.com/Nicholas023/Nik-60M
- Release v1.0.0: https://github.com/Nicholas023/Nik-60M/releases/tag/v1.0.0
- Informe completo (REPORT.md): https://github.com/Nicholas023/Nik-60M/blob/main/REPORT.md
- Resultados de evaluación: https://github.com/Nicholas023/Nik-60M/tree/main/eval
