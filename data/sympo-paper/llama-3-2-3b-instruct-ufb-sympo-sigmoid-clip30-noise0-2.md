# sympo-paper/Llama-3.2-3B-Instruct-UFB-SymPO-sigmoid-clip30-noise0.2

## Resumen

Llama-3.2-3B-Instruct-UFB-SymPO-sigmoid-clip30-noise0.2 es un fine-tune de investigación de meta-llama/Llama-3.2-3B-Instruct publicado por el grupo sympo-paper como artefacto reproducible del artículo "On Symmetric Losses for Policy Optimization with Noisy Preferences" (TMLR 2026). El modelo se obtiene aplicando SymPO (una variante de optimización de preferencias con pérdida sigmoide y recorte del recompensa implícita en [-30, 30]) sobre el dataset UltraFeedback binarizado, tras un paso previo de SFT (sympo-paper/Llama-3.2-3B-Instruct-UFB-SFT).

Su interés no es la capacidad bruta, sino servir de referencia empírica para estudiar cómo afecta el ruido en las etiquetas de preferencia (un 20 % de pares con elegido y rechazado intercambiados) al entrenamiento de alineamiento. Es un modelo de 3.212.749.824 parámetros en arquitectura transformer decoder-only de Llama 3.2, con contexto nativo de 128 000 tokens en la familia base, pesos en safetensors y licencia Llama 3.2 Community License.

Al ser un checkpoint académico con cero descargas y cero likes en el momento de la consulta, debe tratarse como material de reproducción de experimentos, no como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2), con GQA y RoPE |
| Parametros totales | 3.212.749.824 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128 000 tokens en la familia Llama 3.2 (no se especifica en la model card; el entrenamiento usó max length 512 y max prompt length 256) |
| Tipos de cuantizacion | No disponible en la model card (pesos publicados en bfloat16; compatible con cuantizaciones estándar de llama.cpp/GGUF y AWQ/GPTQ por ser arquitectura Llama) |
| Idiomas soportados | No disponibles (heredados de Llama 3.2: inglés principal, multilingüe limitado) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |
| Modelo base | sympo-paper/Llama-3.2-3B-Instruct-UFB-SFT (a su vez fine-tune de meta-llama/Llama-3.2-3B-Instruct) |
| Metodo de alineamiento | SymPO con pérdida sigmoide, β = 0.1, reward clipping en [-30, 30] |
| Datos de entrenamiento | HuggingFaceH4/ultrafeedback_binarized, split train_prefs |
| Ruido de etiquetas | 20 % de pares con chosen/rejected intercambiados (seed 0) |
| Epocas | 1 |
| Learning rate | 5e-6 |
| Warmup steps | 150 |
| Optimizador | AdamW |
| Batch size | 64 |
| Precision | bfloat16 |
| Seed | 0 |
| Tamano del repo | 6.4 GB |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2 3B Instruct: transformer decoder-only denso con atención agrupada por consultas (GQA), embeddings rotatorios (RoPE) y tokenizador Llama 3 con plantilla de chat propia. No hay innovaciones arquitectónicas respecto al modelo base; toda la contribución está en el procedimiento de alineamiento.

El entrenamiento parte del checkpoint SFT sympo-paper/Llama-3.2-3B-Instruct-UFB-SFT y aplica una única época de SymPO sobre el split train_prefs de UltraFeedback binarizado, con 20 % de pares de preferencia corrompidos mediante intercambio aleatorio de chosen y rejected (probabilidad 0.2, seed 0). SymPO sustituye la logística estándar de DPO por una pérdida sigmoide simétrica y recorta la recompensa implícita β·log(π/π_ref) al intervalo [-30, 30], con β = 0.1. El objetivo del artículo es demostrar que las pérdidas simétricas son robustas al ruido de etiquetas en optimización de políticas. El entrenamiento usa secuencias de hasta 512 tokens (prompts de hasta 256), bfloat16, AdamW, learning rate 5e-6, 150 pasos de warmup y batch size 64.

## Capacidades

- Generación de texto conversacional en inglés, heredada de Llama 3.2 3B Instruct.
- Razonamiento de complejidad media y respuesta a instrucciones siguiendo la plantilla de chat de Llama 3.
- Generación de código básico e intermedio (capacidad del modelo base, no evaluada específicamente en este checkpoint).
- Aritmética y problemas matemáticos sencillos, limitados por el tamaño de 3B parámetros.
- Capacidad multilingüe limitada, la de Llama 3.2 3B (inglés dominante).
- No se documenta soporte explícito de tool calling, function calling ni modo de razonamiento extendido en la model card; estas capacidades dependen del modelo base y no están verificadas en este fine-tune.
- No es un modelo multimodal: no procesa imágenes ni audio.

## Casos de uso

- Reproducción de experimentos de alineamiento robusto al ruido: el checkpoint permite verificar los resultados del artículo TMLR 2026 sobre pérdidas simétricas en optimización de preferencias, comparando directamente con el checkpoint SFT y con variantes DPO entrenadas sobre los mismos datos ruidosos.
- Estudio de la calibración del reward implícito: el recorte en [-30, 30] y el β = 0.1 hacen de este modelo una referencia para analizar cómo el clipping afecta a la magnitud de las recompensas implícitas en modelos de 3B.
- Línea base en pipelines de evaluación de robustez: puede usarse como punto de partida en benchmarks de preferencias con ruido sintético, ya que el nivel de corrupción (20 %) y la semilla (0) están documentados y son reproducibles.
- Investigación académica sobre DPO y variantes: sirve para comparar curvas de entrenamiento, divergencia KL respecto a la referencia y calidad de generación frente a DPO estándar en el mismo presupuesto de cómputo.
- Experimentos de destilación o inicialización: al estar en safetensors y con la plantilla de chat de Llama 3, puede cargarse con transformers y servir como punto de partida para fine-tunes posteriores en entornos de investigación con recursos limitados.
- Evaluación de la degradación por ruido de etiquetas en modelos pequeños: permite medir cuánto se pierde en instrucciones, código o matemáticas al entrenar con un 20 % de pares invertidos, lo que informa decisiones de curación de datos en proyectos de alineamiento.
- Despliegue en entornos de laboratorio con una sola GPU: con 3B parámetros en bfloat16 (unos 6,4 GB de pesos) cabe en GPUs de consumo de 12-16 GB para pruebas cualitativas, aunque no se recomienda su uso en producción por su carácter experimental.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K, AlpacaEval ni de win-rate frente a DPO, y el artículo referenciado se centra en el análisis teórico y empírico de la pérdida simétrica, no en una ficha de evaluación estándar del checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 6,4 GB solo de pesos, más overhead de activaciones y caché KV; en la práctica unos 8-10 GB para contextos moderados.
- VRAM estimada en cuantización de 8 bits: alrededor de 3,5-4 GB de pesos; en 4 bits (GGUF Q4_K_M): alrededor de 2-2,5 GB.
- GPU recomendadas para investigación: A100 40 GB, H100 80 GB o L40S para entrenamiento y evaluaciones por lotes; RTX 4090 o RTX 3090 para inferencia cómoda en bfloat16.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4070 12 GB, RTX 4090 24 GB en bfloat16; en GPUs de 8 GB es necesario cuantizar a 8 o 4 bits.
- Opciones de despliegue: transformers (soporte nativo, indicado en la model card), vLLM, Text Generation Inference (el tag text-generation-inference está presente), llama.cpp y Ollama mediante conversión a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada; para un modelo denso de 3B en bfloat16 sobre RTX 4090 se esperan decenas de tokens por segundo, pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Metodo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sympo-paper/Llama-3.2-3B-Instruct-UFB-SymPO-sigmoid-clip30-noise0.2 | 3,21 B | 128 000 (familia Llama 3.2) | SymPO, pérdida sigmoide, ruido 20 % | Llama 3.2 Community | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,21 B | 128 000 | RLHF de Meta | Llama 3.2 Community | Hugging Face, ampliamente usado |
| sympo-paper/Llama-3.2-3B-Instruct-UFB-SFT | 3,21 B | 128 000 (familia Llama 3.2) | SFT sobre UltraFeedback | Llama 3.2 Community | Hugging Face, checkpoint previo |
| Mistral-7B-Instruct-v0.3 | 7,24 B | 32 768 | SFT + DPO | Apache 2.0 | Hugging Face |

El checkpoint SymPO comparte arquitectura, tamaño y licencia con Llama-3.2-3B-Instruct, pero se diferencia en el procedimiento de alineamiento (SymPO con pérdida sigmoide y recorte de recompensa frente a RLHF) y en el nivel de ruido controlado (20 % de pares invertidos). Frente a Mistral-7B-Instruct-v0.3, el modelo de Meta tiene menos parámetros pero mayor contexto nominal y una licencia más restrictiva (Llama 3.2 Community frente a Apache 2.0). No hay datos de benchmarks publicados para el checkpoint SymPO que permitan comparar rendimiento numéricamente.

## Limitaciones y advertencias

- Es un artefacto de investigación con cero descargas y cero likes; no ha pasado validaciones de producción ni auditorías de seguridad.
- El entrenamiento se hizo con un 20 % de etiquetas de preferencia invertidas de forma deliberada; aunque SymPO está diseñado para ser robusto, el modelo puede mostrar comportamientos menos alineados que el Llama 3.2 3B Instruct original.
- Riesgo de alucinación propio de un modelo de 3B parámetros: menor fiabilidad factual que modelos de 7B o superiores.
- Ventana de entrenamiento limitada a 512 tokens (prompts de 256); aunque la arquitectura soporta 128 000 tokens, el comportamiento en contextos largos no está validado para este fine-tune.
- Idiomas: la model card no declara idiomas soportados; se hereda el sesgo hacia el inglés de Llama 3.2 3B, con rendimiento limitado en castellano y otras lenguas.
- Licencia Llama 3.2 Community License: permite uso comercial con condiciones (atribución, política de uso aceptable, umbral de 700 millones de usuarios mensuales); no es una licencia permisiva tipo Apache o MIT.
- Sesgos conocidos de Llama 3.2: sesgos de género, raza y dominio cultural occidental heredados de los datos de pretraining y de UltraFeedback; no hay evaluación de sesgos específica para este checkpoint.
- No se documenta soporte verificado de tool calling, function calling ni modo de razonamiento; no asumir estas capacidades sin evaluación previa.
- El repositorio ocupa 6,4 GB, coherente con pesos en bfloat16; no se publican versiones cuantizadas oficiales.
- No usar como sustituto directo de Llama-3.2-3B-Instruct en aplicaciones de cara al usuario sin una evaluación de seguridad y calidad propia.

## Enlaces

- Hugging Face: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-UFB-SymPO-sigmoid-clip30-noise0.2
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Checkpoint SFT previo: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-UFB-SFT
- Dataset: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
- Artículo (TMLR 2026): https://openreview.net/forum?id=cBWGLmSeao
- Código: https://github.com/nissymori/SymPO
