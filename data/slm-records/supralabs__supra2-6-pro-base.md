# SLM-Records/SupraLabs__Supra2.6-Pro-Base

## Resumen
Supra2.6 Pro Base es un modelo de lenguaje de 85.135.291 parámetros con arquitectura híbrida intercalada: 24 bloques Gated DeltaNet-2 y 8 bloques de atención con compuerta (3:1). Lo publica el usuario SLM-Records en Hugging Face, y la model card atribuye el desarrollo a SupraLabs; se presenta como una "vista previa de arquitectura" (architecture-preview) entrenada desde cero sobre 22,5 mil millones de tokens para generar texto en inglés.

Su interés técnico está en la combinación de capas DeltaNet con atención clásica, un patrón que busca reducir el coste cuadrático en secuencias largas sin renunciar a la recuperación exacta de la atención. El modelo dispone de una ventana de contexto de 8192 tokens, extendida desde 2048 mediante un ajuste fino completo con RoPE reescalado, y un vocabulario muy compacto de 4100 identificadores, de los que solo 4096 se usaron en el preentrenamiento.

No es un modelo final: la model card indica explícitamente que el checkpoint publicado no es el último de la ejecución, sino uno intermedio que puntuó mejor en la batería de evaluación. Se publica bajo licencia Apache 2.0, con pesos en safetensors y código de modelado propio que requiere `trust_remote_code=True`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 32 bloques (24 Gated DeltaNet-2 intercalados 3:1 con 8 bloques de atención con compuerta), ancho 384, FFN SwiGLU de 1376, embeddings de entrada y salida compartidos, RMSNorm |
| Parametros totales | 85.135.291 (85,14 M), según metadatos del Hub |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (extendida desde 2048) |
| Tipos de cuantizacion | no disponible (la model card no documenta cuantizaciones; pesos en safetensors en precisión de entrenamiento) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repositorio de 0,2 GB), librería transformers con código propio (`trust_remote_code=True`) |

## Arquitectura y entrenamiento
La arquitectura reparte 32 bloques en dos tipos intercalados en proporción 3:1 (24 Gated DeltaNet-2 y 8 de atención con compuerta). Los bloques de atención usan 3 cabezas de consulta y 1 cabeza KV de dimensión 128, con RoPE aplicado sobre 64 de los 128 canales. El ancho es de 384 y la capa feed-forward SwiGLU de 1376. El vocabulario tiene 4100 identificadores: 4096 entradas BPE más cuatro tokens añadidos (`<|im_start|>`, `<|im_end|>` y las etiquetas think de apertura y cierre) que no recibieron señal en el preentrenamiento y existen solo para evitar redimensionar el embedding al hacer un ajuste fino de chat.

El corpus suma 24,13 mil millones de tokens de once fuentes y el checkpoint publicado se entrenó sobre 22,5 mil millones. Las fuentes principales son karpathy/climbmix-400b-shuffle (8,00B), openbmb/Ultra-FineWeb (4,30B), smollm-corpus/Cosmopedia v2 (4,30B), IFM/TxT360-v2 (3,00B), nvidia/OpenMathInstruct-2 (2,35B), open-web-math (1,36B), AI-MO/NuminaMath-CoT (0,55B), y volúmenes menores de TinyStories, openstax-text, orca-math-word-problems-200k y gsm8k. Las secuencias se construyen desde documentos completos con máscaras de segmento para impedir el cruce entre documentos. El entrenamiento tiene dos fases: una de calentamiento de 2,00B tokens a 2048 de secuencia con superposición de tokens y entropía cruzada multi-hot sobre k = 7 objetivos por posición, seguida de 20,50B tokens con entropía cruzada estándar de siguiente token. El optimizador es Muon (0,01) para matrices de bloque y AdamW (3e-3) para embeddings, normalizaciones y sesgos, con recorte de gradiente 1,0, calentamiento lineal del 2 % y decaimiento lineal del 50 % final. Todo el entrenamiento se ejecutó en una sola NVIDIA RTX Pro 6000 de 96 GB en molab. Se llevó un módulo de memoria de n-gramas de 8,78M parámetros que se eliminó antes de la extensión de contexto y no está en los pesos publicados.

La extensión de 2048 a 8192 fue un ajuste fino completo (sin LoRA) de una etapa, en la que el checkpoint publicado está a 150M de los 250M tokens previstos. Se subió la base de RoPE de 10000 a 100000, con tasa de aprendizaje 1e-4, 100 pasos de calentamiento, decaimiento coseno hasta cero, lotes de 8 secuencias de 8192 y enmascarado de atención entre documentos. El 60 % de la mezcla fueron documentos largos naturales (los buckets de PDF OCR de allenai/dolma3_longmino_mix-50B-1025, cortados en límites alineados de 8192 y sin fuentes PDF sintéticas) y el 40 % restante la mezcla de preentrenamiento empaquetada con máscara de segmento.

## Capacidades
- Generación de texto autorregresiva en inglés con ventana de 8192 tokens.
- Modelado de secuencias largas con atención híbrida (DeltaNet-2 + atención con compuerta) y RoPE extendido.
- Razonamiento y matemáticas: la mezcla de datos incluye OpenMathInstruct-2, open-web-math, NuminaMath-CoT, orca-math-word-problems-200k y gsm8k, y se evalúa con la métrica propia ArithMark-3.
- Compatibilidad de chat: el vocabulario incorpora `im_start`, `im_end` y etiquetas think para un ajuste fino posterior con formato ChatML; los pesos base no están ajustados a instrucciones.
- Etiquetas think de apertura y cierre reservadas en el vocabulario (ids 4098 y 4099), sin señal preentrenada, pensadas para futuras variantes con modo de razonamiento.
- Multi-step reasoning y tool calling: no disponible; la model card no documenta soporte de function calling ni de agentes.
- Capacidades multimodales (visión, audio): no disponible; el pipeline es text-generation.

## Casos de uso
- Investigación de arquitecturas híbridas: material de partida para comparar DeltaNet-2 con atención clásica en tareas de modelado de lenguaje, dado que el modelo y sus detalles de entrenamiento están documentados.
- Base para ajuste fino de chat: los tokens `im_start`, `im_end` y las etiquetas think ya están reservados en el vocabulario (4100 ids), de modo que un fine-tuning con ChatML no requiere redimensionar el embedding.
- Prototipado en CPU o GPU de gama baja: con 85 M de parámetros y 0,2 GB de safetensors, permite iterar sobre técnicas de entrenamiento y evaluación sin depender de infraestructura de pago.
- Experimentos de extensión de contexto: el procedimiento de 2048 a 8192 (RoPE a 100000, ajuste fino completo con mezcla de documentos largos) sirve como receta reproducible para investigar el escalado de ventana en modelos pequeños.
- Evaluación de mezclas de datos matemáticos: la composición del corpus (dominio math, web, libros de texto) permite estudiar el efecto de la proporción de datos matemáticos en ArithMark-3 y tareas aritméticas.
- Docencia y formación: un modelo de 85 M entrenado con un solo nodo y 22,5B tokens documentados es un ejemplo manejable para explicar preentrenamiento por fases, Muon frente a AdamW y enmascarado de documentos.
- Componente de modelos especulativos: su tamaño reducido lo hace candidato a modelo borrador en decodificación especulativa junto a modelos mayores, si se valida el vocabulario y la compatibilidad de tokens (no documentado por el autor).

## Benchmarks y rendimiento
Zero-shot `acc_norm`, con el modelo configurado para 8192 tokens de contexto, según la model card:

| HellaSwag | ARC-Easy | ARC-Challenge | PIQA | ArithMark-3 |
|---|---|---|---|---|
| 37,23 | 45,41 | 25,43 | 65,56 | 39,00 |

Índice compuesto antiguo con ponderación de ArithMark-3: 20,124. El checkpoint previo a la extensión de contexto marcaba 19,993. No se han publicado comparaciones con modelos similares en la información disponible, y la model card advierte de que el checkpoint publicado no es el final de la ejecución: la carrera continuó hasta 24,1B tokens, pero ese checkpoint obtuvo una puntuación menor en la batería de evaluación.

## Requisitos de hardware
- VRAM estimada para inferencia: el repositorio de safetensors ocupa 0,2 GB (85,14 M de parámetros, aproximadamente 340 MB en fp32 y 170 MB en bf16/fp16). Para cuantizaciones de 8 y 4 bits, el cálculo teórico ronda los 85 MB y 45 MB respectivamente, aunque el autor no publica cuantizaciones.
- GPU recomendadas: cabe con holgura en cualquier GPU con al menos 1 GB de VRAM; el propio preentrenamiento se ejecutó en una NVIDIA RTX Pro 6000 de 96 GB por razones de velocidad de entrenamiento, no de tamaño.
- GPU de consumo: sí, cabe en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso GPU integradas con suficiente memoria compartida.
- Opciones de despliegue: librería `transformers` con `AutoModelForCausalLM` y `AutoTokenizer`, activando `trust_remote_code=True` porque usa código de modelado propio (`custom_code`). No hay confirmación de soporte en vLLM, llama.cpp, Ollama o TGI mientras no exista una conversión a GGUF o una integración del código de arquitectura.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Supra2.6 Pro Base | 85,14 M | 8192 | Apache 2.0 | Arquitectura híbrida Gated DeltaNet-2 + atención 3:1; vocabulario de 4100 ids; solo inglés |
| Modelos comparables de la misma categoría | no disponible | no disponible | no disponible | No se han proporcionado datos de alternativas en la información disponible |

No se dispone de datos comparativos con modelos de la misma escala y tarea dentro de la información suministrada; cualquier comparación debería hacerse con precaución porque el vocabulario de 4100 identificadores y la arquitectura híbrida hacen que los resultados no sean directamente trasladables a valúas estándar de modelos con vocabularios de 32K o mayores.

## Limitaciones y advertencias
- Sesgos: el modelo es solo en inglés, con alineamiento únicamente de preentrenamiento (no hay RLHF, DPO ni ajuste de instrucciones documentado), por lo que hereda los sesgos de ClimbMix, Ultra-FineWeb, Cosmopedia y el resto de fuentes.
- Alucinación: es un modelo base entrenado con entropía cruzada de siguiente token; no rechaza peticiones ni aporta citas, y redactará texto plausible sin verificación factual.
- Idioma: la model card declara solo inglés; no hay evidencia de calidad en castellano u otros idiomas y el vocabulario de 4096 entradas BPE penaliza la codificación de texto fuera del inglés.
- Contexto: la ventana de 8192 tokens es el máximo entrenado; el ajuste de extensión solo alcanzó 150M de los 250M tokens previstos, así que la calidad en los extremos de la ventana puede ser inferior.
- Tokens reservados sin entrenamiento: los ids 4096 a 4099 (`im_start`, `im_end` y las etiquetas think) no tienen señal preentrenada; usarlos sin ajuste fino posterior produce ruido.
- Instrucciones: al ser un modelo base no conviene desplegarlo en conversación sin fine-tuning; la model card no documenta comportamiento de seguimiento de instrucciones.
- Licencia: Apache 2.0 permite uso comercial, redistribución y modificación con atribución y conservación de avisos; debe verificarse el cumplimiento de los términos de los datasets de origen (algunos, como OpenMathInstruct-2, tienen licencias propias).
- Producción: el checkpoint publicado no es el final de la ejecución y fue seleccionado por superar al final en la batería de evaluación, lo que indica que el resultado es inestable respecto a la trayectoria de entrenamiento. Requiere `trust_remote_code=True`, con el riesgo de seguridad que implica ejecutar código no auditado.
- Rendimiento absoluto: las puntuaciones (HellaSwag 37,23; ARC-Challenge 25,43) son propias de un modelo de 85 M parámetros y un vocabulario pequeño; no debe usarse como asistente generalista.
- Integración: no se documenta soporte para cuantizaciones, servidores de inferencia de alto rendimiento ni conversión a GGUF, por lo que el despliegue en producción está sin verificar.

## Enlaces
- Hugging Face: https://huggingface.co/SLM-Records/SupraLabs__Supra2.6-Pro-Base
- Repositorio citado en la model card (referencia del autor): SupraLabs/Supra2.6-Pro-Base
- Datasets de preentrenamiento: https://huggingface.co/datasets/karpathy/climbmix-400b-shuffle
- https://huggingface.co/datasets/openbmb/Ultra-FineWeb
- https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- https://huggingface.co/datasets/IFM/TxT360-v2
- https://huggingface.co/datasets/nvidia/OpenMathInstruct-2
- https://huggingface.co/datasets/open-web-math/open-web-math
- https://huggingface.co/datasets/AI-MO/NuminaMath-CoT
- https://huggingface.co/datasets/roneneldan/TinyStories
- https://huggingface.co/datasets/crumb/openstax-text
- https://huggingface.co/datasets/microsoft/orca-math-word-problems-200k
- https://huggingface.co/datasets/openai/gsm8k
- Dataset de extensión de contexto: https://huggingface.co/datasets/allenai/dolma3_longmino_mix-50B-1025
- Paper, blog, repositorio de código y demo: no disponibles en la información proporcionada.
