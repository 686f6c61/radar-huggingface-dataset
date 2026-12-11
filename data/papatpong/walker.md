# Papatpong/Walker

## Resumen

Walker es un modelo de lenguaje decoder-only de aproximadamente 0,95 mil millones de parámetros desarrollado por el usuario independiente Papatpong. Su propuesta central no es de escala, sino arquitectónica: mantiene la atención Transformer estándar y añade un segundo mecanismo, denominado Walk, que modela la trayectoria de los estados ocultos a lo largo de la secuencia. En lugar de preguntar únicamente "qué tokens son relevantes", Walker pregunta también "hacia dónde se está moviendo la representación", calculando derivadas discretas del estado oculto (velocidad a pasos 1, 2 y 4, cambio de dirección y curvatura).

El modelo se compone de 16 bloques con tamaño oculto 2048 y 16 cabezas de atención, con una longitud de contexto de 16384 tokens y pesos en bfloat16. La ruta Walk se ejecuta en todos los bloques, mientras que la atención solo aparece en cada cuarto bloque. Está entrenado sobre una mezcla de aproximadamente 15 mil millones de tokens de corpus abiertos (Wikipedia, CosmopediaV2, Nemotron-Pretraining-Specialized, Nemotron-Math, MegaMath-Web-Pro-Max, entre otros), un presupuesto de datos muy reducido en comparación con modelos de su clase.

Es relevante ahora como experimento de investigación reproducible sobre alternativas a la atención pura: la arquitectura es personalizada (clase `WalkGPT`, no compatible con `AutoModel` de `transformers`), la licencia es MIT y el autor publica el historial de diseño con doce variantes descartadas. No es un modelo listo para producción, sino una base sobre la que estudiar dinámicas de representación y servir de punto de partida para ajuste fino supervisado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | WalkGPT (Transformer decoder-only con atención + ruta de modelado de trayectoria "Walk"); no es un `AutoModel` de `transformers` |
| Parametros totales | ~0,95 B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16384 tokens (`max_t`) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | Inglés (`en` en la model card) |
| Licencia | MIT |
| Formato de pesos | `.pt` (checkpoint de PyTorch con estado del modelo y del optimizador, `checkpoints/ckpt_ongoing_step29750.pt`); no hay safetensors ni GGUF |
| Capas | 16 |
| Tamano oculto | 2048 |
| Cabezas de atencion | 16 |
| Vocabulario | 50257 (BPE de GPT-2) |
| Precision | bfloat16 |
| Tokens de entrenamiento | ~15 B |
| Tamano del repositorio | ~3794,5 GB |

## Arquitectura y entrenamiento

Walker es un transformer decoder-only de 16 bloques en el que la atención se ejecuta solo en cada cuarto bloque, mientras que la ruta Walk opera en todos ellos y se suma al flujo residual, seguida de una subcapa feed-forward. La ruta Walk calcula señales de trayectoria sobre los estados ocultos: velocidad a paso 1 (`d⁽¹⁾ₜ = xₜ − xₜ₋₁`), desplazamiento a pasos 2 y 4 (`d⁽²⁾`, `d⁽⁴⁾`), giro (`τₜ = d⁽¹⁾ₜ − d⁽¹⁾ₜ₋₁`) y curvatura (`κₜ = 1 − cos(d⁽¹⁾ₜ, d⁽¹⁾ₜ₋₁)`), que actúa como puerta sobre la actualización. La actualización local combina estos términos con compuertas `tanh` y se añade al estado: `Δxₜ = [Σ tanh(wₖ)⊙d⁽ᵏ⁾ₜ + tanh(w_τ)⊙τₜ] ⊙ (1 + tanh(γ)κₜ)`.

Dos decisiones de diseño destacan. Primero, la inicialización es un no-op exacto: con todas las ganancias de Walk y el parámetro de puerta de curvatura a cero, `Δxₜ` es exactamente cero, de modo que el modelo arranca como un transformer ordinario y aprende cuánta trayectoria usar. Segundo, los parámetros de Walk usan una tasa de aprendizaje tres veces mayor que la del backbone. El entrenamiento emplea una mezcla de ~15 B de tokens de corpus abiertos (Wikipedia, CosmopediaV2, Nemotron-Pretraining-Specialized v1 y v1.2, Nemotron-SFT-Science-v2, Nemotron-Math-v2, MegaMath-Web-Pro-Max), aproximadamente 1000 veces menos datos que modelos de la clase SmolLM2 u OLMo, lo que el propio autor señala como el principal límite de precisión factual. No se documenta RLHF ni DPO.

## Capacidades

- Generación de texto autoregresiva en inglés (modelo base, continuación de texto).
- Modelado de trayectorias de estados ocultos como señal interna adicional a la atención.
- Razonamiento matemático básico: el autor advierte que es poco fiable en modelos base y recomienda derivar aritmética a una herramienta.
- Conocimiento factual acotado por el presupuesto de ~15 B de tokens.
- No soporta tool calling ni function calling de forma nativa (no hay ajuste de instrucciones).
- No soporta comportamiento de agente ni razonamiento multi-paso guiado por instrucciones.
- No dispone de modo thinking, visión ni audio.
- Multilingüismo limitado al inglés según la model card.
- Visualización de la trayectoria de estados ocultos en 3D mediante un Space de Gradio / portal MoLab asociado.

## Casos de uso

- Investigación en arquitecturas alternativas a la atención: Walker sirve como banco de pruebas reproducible (MIT, checkpoint y script de entrenamiento publicados) para medir si las señales de trayectoria aportan ganancia frente a un transformer equivalente con inicialización no-op.
- Análisis de dinámicas internas: el Space asociado visualiza en 3D la trayectoria de los estados ocultos durante la generación, lo que permite estudiar curvatura, velocidad y cambios de dirección token a token en tareas controladas.
- Generación de texto de dominio general en inglés: continuación de documentos, artículos y descripciones, adecuada para prototipos y experimentos donde no se requiere precisión factual alta.
- Punto de partida para ajuste fino supervisado: al ser un modelo base, puede recibir SFT sobre instrucciones para convertirlo en asistente conversacional, partiendo de sus 16384 tokens de contexto.
- Experimentos académicos de eficiencia: al ejecutar atención solo en cada cuarto bloque, es un candidato para estudiar compromisos entre coste computacional y calidad en entornos de investigación con recursos limitados.
- Docencia y divulgación: el historial de diseño (`HISTORY.md`) con doce variantes falsificadas y el cladograma asociado constituyen material didáctico sobre metodología de investigación en arquitecturas de lenguaje.
- Evaluación comparativa de mecanismos de contexto largo: con 16384 tokens de ventana, permite analizar si las señales de desplazamiento a pasos 2 y 4 ayudan en dependencias de mayor alcance que la atención local.

## Benchmarks y rendimiento

La model card incluye gráficas de MMLU, entropía cruzada de validación y curva de entrenamiento, pero no presenta tablas con valores numéricos en el texto proporcionado. No se han publicado resultados de benchmarks numéricos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 2 GB solo para pesos (~0,95 B parámetros × 2 bytes), más overhead de activaciones y caché KV para 16384 tokens de contexto; en la práctica, entre 4 y 8 GB según longitud de secuencia y lote.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para contexto moderado; A100 o H100 para secuencias largas y experimentación con lotes mayores.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares, siempre que se use el cargador de inferencia propio del autor.
- Opciones de despliegue: no es compatible con vLLM, TGI, llama.cpp, Ollama ni el `pipeline` de `transformers`, porque la arquitectura es personalizada. El único camino documentado es `try_walker.py` o `build_model_for_inference` del script `train_walker_1b_continue.py`.
- Latencia y throughput estimados: no disponibles. La atención solo en cada cuarto bloque reduce el coste teórico frente a un transformer denso equivalente, pero no se publican medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / compatibilidad | Notas |
|---|---|---|---|---|---|
| Walker (Papatpong) | ~0,95 B | 16384 | MIT | `.pt` custom, no `transformers` | Atención + trayectoria; ~15 B tokens de entrenamiento |
| SmolLM2-1.7B (Hugging Face) | 1,7 B | 8192 | Apache 2.0 | safetensors, `transformers`, GGUF | Modelo base e instruct; referencia citada por el autor en volumen de datos |
| OLMo-1B (AllenAI) | ~1,2 B | 2048 | Apache 2.0 | safetensors, `transformers` | Completamente abierto (datos, código, checkpoints); citado por el autor |
| TinyLlama-1.1B | 1,1 B | 2048 | Apache 2.0 | safetensors, GGUF | Entrenado con ~3 T tokens; base para fine-tuning |

La comparación es orientativa: Walker no publica resultados numéricos de benchmarks que permitan contrastar calidad frente a estos modelos, y su integración en ecosistemas estándar es nula al requerir código propio.

## Limitaciones y advertencias

- Modelo base: continúa texto y no responde preguntas; el seguimiento de instrucciones requiere SFT.
- Precisión factual acotada por el presupuesto de ~15 B tokens, muy inferior al de modelos comparables.
- Aritmética poco fiable; el autor recomienda derivar cálculos a una herramienta externa.
- Idiomas: solo inglés según la model card; no hay soporte multilingüe documentado.
- Sin compatibilidad con `transformers` `AutoModel` ni `pipeline`; tampoco con vLLM, TGI, llama.cpp u Ollama. La integración en producción exige adaptar el cargador propio del autor.
- Pesos en `.pt` con estado del optimizador incluido: el repositorio ocupa ~3794,5 GB, lo que dificulta su descarga y almacenamiento.
- Sin datos de benchmarks numéricos publicados, por lo que no es posible validar su calidad frente a alternativas.
- Riesgo de alucinación inherente a un modelo base de este tamaño y presupuesto de datos.
- Sesgos: no se documentan evaluaciones de sesgo; al entrenar sobre corpus web abiertos, es esperable que herede sesgos de esas fuentes.
- Licencia MIT permite uso comercial, pero la falta de SFT y de métricas hace desaconsejable su despliegue directo en producción sin evaluación previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Papatpong/Walker
- Historial de diseño (`HISTORY.md`): https://huggingface.co/Papatpong/Walker/blob/main/HISTORY.md
- Space de visualización de trayectorias (Gradio / portal MoLab): enlazado desde el repositorio de Hugging Face (URL directa no disponible)
- Script de inferencia `try_walker.py` y entrenamiento `train_walker_1b_continue.py`: incluidos en el repositorio de Hugging Face
- Dataset Wikipedia: https://huggingface.co/datasets/wikimedia/wikipedia
- Dataset CosmopediaV2: https://huggingface.co/datasets/bctnry/CosmopediaV2
- Dataset Nemotron-Pretraining-Specialized-v1: https://huggingface.co/datasets/nvidia/Nemotron-Pretraining-Specialized-v1
- Dataset Nemotron-Pretraining-Specialized-v1.2: https://huggingface.co/datasets/nvidia/Nemotron-Pretraining-Specialized-v1.2
- Dataset Nemotron-SFT-Science-v2: https://huggingface.co/datasets/nvidia/Nemotron-SFT-Science-v2
- Dataset Nemotron-Math-v2: https://huggingface.co/datasets/nvidia/Nemotron-Math-v2
- Dataset MegaMath-Web-Pro-Max: https://huggingface.co/datasets/OctoThinker/MegaMath-Web-Pro-Max
