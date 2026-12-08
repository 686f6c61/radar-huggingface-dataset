# seivd/gemma3-4b-lora-meld

## Resumen

El modelo `seivd/gemma3-4b-lora-meld` es un adaptador LoRA con una cabeza de clasificación lineal entrenada sobre el modelo base `google/gemma-3-4b-it` de Google. Su propósito es la detección de emociones en diálogos conversacionales, clasificando cada intervención en una de siete categorías: neutral, anger, disgust, fear, joy, sadness y surprise. Lo desarrolla el usuario `seivd` y se publica como un artefacto de investigación orientado al dataset MELD (Multimodal EmotionLines Dataset).

El modelo no es un LLM generativo autónomo, sino un clasificador construido sobre la representación interna del transformer de Gemma 3. Se congela el modelo base en bfloat16 y se entrenan únicamente adaptadores LoRA (r=64, α=128) sobre las proyecciones de atención y MLP de la torre de lenguaje, más una capa lineal de 2560 a 7 dimensiones que actúa como cabeza de clasificación. El resultado es un pipeline de inferencia ligero (0,5 GB de repo) que reutiliza el conocimiento multilingüe del modelo base.

Es relevante ahora porque demuestra un patrón de reutilización eficiente de LLMs abiertos para tareas discriminativas de NLP (reconocimiento de emociones), con un coste de entrenamiento bajo (6 h 28 min en un Mac Apple Silicon con 32 GB de memoria unificada) y un rendimiento razonable en el benchmark MELD (64,7 % de accuracy, 64,6 % de F1 ponderado). La ficha describe sus especificaciones, su arquitectura de adaptación y sus limitaciones conocidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3) con adaptadores LoRA y cabeza lineal de clasificación |
| Parametros totales | Base: ~4 mil millones; adaptadores LoRA: 119.209.984 (2,70 % del total) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado en inferencia); el modelo base Gemma 3-4B soporta ventanas mucho mayores, pero el pipeline de este adaptador fija max_length=512 |
| Tipos de cuantizacion | No disponible (el autor entrena e infiere en bfloat16; no se documentan versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (dataset MELD y model card en inglés/francés; el modelo base es multilingüe pero el adaptador se evalúa solo en inglés) |
| Licencia | No disponible (el modelo base Gemma 3 requiere aceptar su licencia; el adaptador no declara licencia propia) |
| Formato de pesos | `adapter_model.safetensors` (LoRA) + `head.pt` (PyTorch, float32); librería PEFT |

## Arquitectura y entrenamiento

La arquitectura parte de `google/gemma-3-4b-it`, un transformer decoder-only de aproximadamente 4 mil millones de parámetros con capacidades multimodales (incluye un codificador de imágenes que aquí se excluye explícitamente). Sobre la torre de lenguaje se aplican adaptadores LoRA con rango 64, α=128 y dropout 0,05, dirigidos a las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`. El modelo base permanece congelado en bfloat16 y solo se entrenan los adaptadores y una cabeza lineal de 2560 a 7 clases en float32. En total, 119.209.984 parámetros entrenables (2,70 % del modelo).

El entrenamiento utiliza el dataset MELD con 9.989 réplicas de entrenamiento, cada una precedida por sus 8 réplicas de contexto en el formato `[CTX] contexto [UTT] réplica [SEP]`. La función de pérdida es entropía cruzada ponderada según el número efectivo de ejemplos (β=0,9999) con label smoothing de 0,15, para compensar el fuerte desbalance de clases (neutral domina el corpus). Se optimiza con AdamW, learning rate 5e-5, scheduler coseno con 10 % de warmup, batch efectivo 48, una época y semilla 42. El entrenamiento se realizó en un Mac Apple Silicon con 32 GB de memoria unificada durante 6 h 28 min. No se documenta RLHF, DPO ni decodificación especulativa; es un ajuste supervisado puro para clasificación.

## Capacidades

- Clasificación de emociones en 7 clases (neutral, anger, disgust, fear, joy, sadness, surprise) a partir de una réplica y hasta 8 réplicas de contexto previo.
- Procesamiento de diálogo multi-turno mediante el formato `[CTX] ... [UTT] ... [SEP]`, que permite condicionar la emoción de una intervención al contexto conversacional.
- Representación de utterance mediante mean pooling enmascarado sobre el último hidden state del modelo base, seguido de la cabeza lineal.
- Inferencia en bfloat16 sobre CPU, GPU CUDA o Apple MPS (el autor documenta el uso de `mps` en Mac).
- No soporta generación de texto libre, tool calling, function calling, agentes ni razonamiento multi-paso: es un clasificador, no un LLM generativo funcional.
- No soporta visión en este adaptador (el codificador de imágenes del modelo base se excluye del entrenamiento).
- Capacidad multilingüe no evaluada: el adaptador se entrena y evalúa solo con diálogos en inglés de MELD.
- No dispone de modo thinking ni etiquetas think; el pipeline devuelve directamente un diccionario de probabilidades por clase.

## Casos de uso

- Análisis de sentimiento emocional en transcripciones de atención al cliente: el modelo clasifica cada turno de una conversación de soporte en una de las siete emociones, permitiendo detectar frustración o enfado y priorizar escalados. Es adecuado porque acepta contexto de hasta 8 turnos previos, lo que ayuda a desambiguar intervenciones como "no me lo puedo creer".
- Investigación en análisis de diálogo y psicología computacional: sirve como baseline reproducible sobre MELD para estudiar la dinámica emocional en conversaciones multi-turno, con métricas publicadas (accuracy 64,7 %, F1 macro 46,3 %) que permiten comparaciones directas.
- Etiquetado asistido de corpus conversacionales: el clasificador puede pre-anotar réplicas de diálogos en inglés para su posterior revisión humana, reduciendo el coste de anotación manual en proyectos de NLP.
- Moderación de comunidades y foros: detección temprana de tono hostil o emocionalmente negativo (anger, disgust) en hilos de discusión en inglés, usando el contexto de turnos anteriores para evitar falsos positivos por frases aisladas.
- Análisis de guiones y subtítulos: clasificación de la carga emocional de cada línea de un guion o subtítulo, útil para estudios de medios, accesibilidad o generación de metadatos emocionales en plataformas de vídeo.
- Prototipado de sistemas de empatía conversacional: integración en un pipeline mayor donde un LLM generativo recibe la emoción detectada por este clasificador para adaptar la respuesta (por ejemplo, tono más cuidadoso ante sadness o fear), aunque requiere un componente generativo adicional.
- Evaluación de agentes conversacionales: medir la evolución emocional de un usuario a lo largo de una interacción sintética para auditar la calidad de un chatbot, siempre que los diálogos estén en inglés y se asemejen al registro de MELD.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el split de test de MELD (2.610 réplicas):

| Metrica | Valor |
|---|---:|
| Accuracy | 64,7 % |
| F1 ponderado | 64,6 % |
| F1 macro | 46,3 % |
| F1 clase fear | 13,9 % |
| F1 clase disgust | 21,7 % |

No se han publicado resultados comparativos con otros modelos en la información disponible. El F1 macro bajo (46,3 %) refleja el fuerte desbalance de clases y el bajo rendimiento en emociones raras (fear, disgust), tal como reconoce el propio autor.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Gemma 3-4B en bfloat16 ocupa aproximadamente 8 GB de pesos; los adaptadores LoRA (119 M parámetros) añaden ~0,24 GB en bf16 y la cabeza lineal es despreciable. En la práctica se necesita un entorno con ~10 GB de memoria para cargar el modelo completo sin cuantizar.
- GPU recomendadas: cualquier GPU con al menos 10-12 GB de VRAM (RTX 3080/4080/4090, A10, L4, A100, H100). El autor documenta ejecución en Apple Silicon con 32 GB de memoria unificada usando el backend MPS.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) y previsiblemente en RTX 4070 Ti/4080 (16 GB) en bf16. En GPUs de 8 GB requeriría cuantización del modelo base, no documentada por el autor.
- Opciones de despliegue: transformers + PEFT (flujo documentado por el autor). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; al ser un clasificador con cabeza externa, estos motores de inferencia generativa no son directamente aplicables sin adaptación.
- Latencia y throughput: no disponibles. El autor solo reporta el tiempo de entrenamiento (6 h 28 min en Mac Apple Silicon), no métricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| seivd/gemma3-4b-lora-meld | Base ~4B + LoRA 119M | 512 tokens (pipeline) | Clasificación de emociones (7 clases) sobre MELD | No disponible | Hugging Face (39 descargas) |
| Alternativas especializadas en emoción (p. ej. roberta-base-go_emotions) | ~125M | 512 tokens | Clasificación multietiqueta de emociones (GoEmotions) | MIT/Apache según variante | Hugging Face |
| Modelos LLM generativos con prompting emocional (p. ej. Gemma 3-4B-it sin adaptar) | ~4B | Ventana nativa del base | Generación con instrucciones para inferir emoción | Licencia Gemma | Hugging Face |

No se dispone de comparativas numéricas directas publicadas en la información proporcionada entre este adaptador y clasificadores especializados como roberta-base-go_emotions; cualquier comparación de rendimiento requeriría evaluar ambos sobre el mismo split de MELD. La ventaja de este adaptador es reutilizar un LLM multimodal de 4B con contexto conversacional; su desventaja es el mayor coste computacional frente a clasificadores encoder pequeños.

## Limitaciones y advertencias

- Entrenado exclusivamente con diálogos de sitcom en inglés (MELD): no se generaliza necesariamente a otros registros (conversación espontánea, textos formales) ni a otros idiomas.
- Rendimiento muy bajo en emociones raras: F1 de 13,9 % para fear y 21,7 % para disgust, lo que hace poco fiable su uso en producción para esas clases.
- F1 macro de 46,3 % frente a F1 ponderado de 64,6 %: el modelo está sesgado hacia las clases mayoritarias (neutral, joy), y las métricas globales ocultan el mal rendimiento en clases minoritarias.
- Riesgo de alucinación no aplica en sentido generativo (no genera texto), pero sí riesgo de clasificaciones erróneas con alta confianza en entradas fuera de distribución.
- La licencia del adaptador no está declarada; el uso comercial requiere verificar la licencia de `google/gemma-3-4b-it` y aceptar sus términos, además de contactar con el autor para aclarar la licencia del artefacto derivado.
- El autor advierte explícitamente de cuestiones de privacidad y consentimiento en el reconocimiento automático de emociones, y recomienda su uso solo con fines de investigación o docencia.
- El pipeline fija max_length=512 y trunca por la izquierda; contextos más largos que 8 turnos o réplicas largas pueden perder información relevante.
- Requiere descargar el modelo base completo (~8 GB en bf16) además de los adaptadores, lo que eleva el coste de despliegue frente a clasificadores encoder pequeños.
- No se documentan versiones cuantizadas ni soporte para motores de inferencia de alto rendimiento (vLLM, TGI), lo que limita su escalado en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/seivd/gemma3-4b-lora-meld
- Modelo base: https://huggingface.co/google/gemma-3-4b-it
- Dataset MELD: https://huggingface.co/datasets/declare-lab/MELD
- Repositorio del proyecto (referenciado en la model card como README principal): no disponible como URL directa en la información proporcionada
- Paper de MELD (Multimodal EmotionLines Dataset): no disponible en la información proporcionada
