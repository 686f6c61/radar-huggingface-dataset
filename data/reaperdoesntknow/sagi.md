# reaperdoesntknow/SAGI

## Resumen

SAGI (Swarm AGI Language Model) es un modelo de lenguaje causal de 52,72 millones de parámetros publicado por el usuario reaperdoesntknow en Hugging Face bajo licencia Apache 2.0. Se presenta como una arquitectura experimental que combina un decoder transformer convencional con un módulo de dinámicas de enjambre ("swarm dynamics") que actúa como estado cognitivo interno, condicionando la atención y las capas feed-forward del transformer mediante proyecciones aprendidas.

El modelo emplea un tokenizador GPT-2 (50.257 tokens), tiene una longitud de contexto de 2.048 tokens y una dimensión oculta de 512 con 6 capas y 8 cabezas de atención. Su propuesta técnica más distintiva es el enrutamiento diferenciable (`DiffRouter`), un mecanismo de mezcla de expertos continuo basado en atención, junto con componentes de memoria episódica y semántica, un motor de curiosidad y dinámicas de recursos.

Es relevante como objeto de estudio para investigación en arquitecturas cognitivas multi-agente aplicadas a modelos de lenguaje, no como herramienta de producción. El propio autor advierte de que está entrenado sobre un subconjunto de TinyStories, con entrenamiento en CPU y precisión FP32, y que la calidad de generación es propia de un modelo infraentrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con dinámicas de enjambre (Swarm-7 V2.2) y enrutamiento diferenciable |
| Parametros totales | 52.729.731 (52,72 M) |
| Parametros activos | No aplica como MoE clásico; enrutamiento top-k = 5 sobre 20 agentes internos |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers, PyTorch) |
| Dimension oculta | 512 |
| Capas | 6 |
| Cabezas de atencion | 8 |
| Vocabulario | 50.257 tokens (tokenizador GPT-2) |
| Embeddings posicionales | RoPE |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El modelo combina un decoder transformer estándar con un módulo de dinámicas de enjambre que mantiene un estado interno S y un vector de tarea T (dimensiones 64 y 32 respectivamente). Las observaciones se derivan de los embeddings de tokens (dimensión 48) y alimentan al enjambre, que actualiza su estado y condiciona las pautas de atención y las activaciones feed-forward del transformer mediante proyecciones aprendidas. El enjambre está configurado con `max_agents` = 20, `topk_route` = 5 y hasta 5 iteraciones de "pensamiento" por paso (`K_thought_max`).

Los componentes adicionales incluyen un `MetaController` con gating adaptativo y dinámicas de confianza (tasa de aprendizaje de confianza 0,07, EMA rápida 0,10 y EMA lenta 0,002), memoria dual episódica y semántica con utilidad de recuperación entrenable, un motor de curiosidad que inyecta objetivos novedosos cuando la sorpresa es baja, un modelo de sí mismo con rollback para autocrrección, y dinámicas de recursos con presupuestos de cómputo (60,0), memoria (20,0) y energía (25,0). El autor declara valores núcleo `["truth", "safety", "efficiency"]` monitorizados para congelar la plasticidad ante deriva.

El entrenamiento se realizó sobre un subconjunto de TinyStories, con optimizador AdamW (lr = 3e-4, betas = (0,9; 0,999), weight_decay = 0,01), scheduler de cosine annealing y precisión FP32 en CPU (compatible con CUDA). No se documentan número de tokens de entrenamiento, composición detallada del dataset ni fases de RLHF o DPO.

## Capacidades

- Generación de texto causal en inglés con prompts de continuación.
- Razonamiento interno iterativo mediante hasta 5 iteraciones de "pensamiento" por paso (`K_thought_max`).
- Enrutamiento diferenciable entre 20 agentes internos con selección top-5 por paso.
- Memoria episódica y semántica con recuperación entrenable.
- Mecanismo de curiosidad para exploración cuando la sorpresa es baja.
- Autocorrección mediante modelo de sí mismo y rollback ante anomalías.
- Monitorización de valores y congelación de plasticidad ante deriva.
- No se documenta soporte de tool calling, function calling, visión, audio ni capacidades de agente multi-paso externas.

## Casos de uso

- Investigación en arquitecturas cognitivas multi-agente: el modelo sirve como banco de pruebas para estudiar cómo un estado de enjambre condiciona la atención de un transformer y qué efecto tiene sobre la coherencia de la generación.
- Estudio de enrutamiento diferenciable: permite comparar `DiffRouter` (mezcla continua vía atención) frente a mezcla de expertos con selección dura en modelos del mismo tamaño.
- Experimentos educativos sobre inteligencia de enjambre aplicada a LLM: el código y la configuración de agentes, presupuestos de recursos y confianza son inspeccionables y reproducibles en CPU.
- Análisis de dinámicas de memoria dual: útil para investigar cómo la memoria episódica y semántica con utilidad de recuperación entrenable afecta a la perplejidad en tareas de continuación de historias cortas.
- Evaluación de mecanismos de autocorrección: el componente de modelo de sí mismo con rollback se puede aislar para medir detección de anomalías en secuencias generadas.
- Prototipado académico de bajo coste: con 52,72 M de parámetros y 0,2 GB de pesos, se puede cargar y ejecutar en una CPU o en una GPU consumer para validar hipótesis antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El campo `model-index` de la model card declara una entrada para SAGI con la lista `results` vacía, por lo que no hay métricas oficiales de MMLU, HumanEval, GSM8K ni de ninguna otra evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,21 GB solo para pesos (52,72 M × 4 bytes), más overhead de activaciones y estado de enjambre; en la práctica, menos de 1 GB en FP32.
- VRAM estimada en FP16/BF16: aproximadamente 0,11 GB para pesos, más overhead; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; el autor entrenó en CPU. Cualquier GPU consumer (GTX 1060, RTX 3060, RTX 4090) es sobrada. Para escalado batch, A100 o H100 no aportan ventaja significativa dado el tamaño.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 1-2 GB de VRAM libre, e incluso en CPU.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` (método documentado por el autor). No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI; al no haber pesos GGUF publicados, llama.cpp y Ollama requerirían conversión previa.
- Latencia y throughput estimados: no disponibles. El autor advierte de que las dinámicas de enjambre añaden overhead frente a un transformer estándar del mismo tamaño.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| SAGI | 52,72 M | 2.048 | Apache 2.0 | Transformer + dinámicas de enjambre | Hugging Face (transformers) |
| GPT-2 small | 124 M | 1.024 | MIT | Transformer decoder estándar | Hugging Face, ampliamente soportado |
| TinyLlama-1.1B | 1,1 B | 2.048 | Apache 2.0 | Transformer decoder con RoPE y SwiGLU | Hugging Face, GGUF, vLLM, Ollama |
| SmolLM-135M | 135 M | 2.048 | Apache 2.0 | Transformer decoder moderno | Hugging Face, GGUF, llama.cpp |

La comparación con GPT-2 small, TinyLlama y SmolLM es orientativa por tamaño y propósito de generación causal en inglés. SAGI es el único de la lista con módulo de enjambre y enrutamiento diferenciable, pero también el único entrenado exclusivamente sobre TinyStories y sin benchmarks publicados, lo que impide comparar rendimiento de forma cuantitativa.

## Limitaciones y advertencias

- Modelo de investigación temprana: el propio autor lo describe como arquitectura experimental, no apta para producción.
- Entrenado sobre un subconjunto de TinyStories: los outputs tienden a ser historias simples y repetitivas; no es fiable para contenido factual.
- Infraentrenado: el autor advierte de salidas repetitivas o incoherentes.
- Solo inglés: no hay soporte multilingüe declarado.
- Contexto limitado a 2.048 tokens, insuficiente para tareas de contexto largo.
- Overhead computacional: las dinámicas de enjambre añaden coste frente a un transformer equivalente.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas.
- No apto para sistemas críticos de seguridad ni para generación de contenido factual.
- Sesgos: no se documentan análisis de sesgo; al entrenar sobre TinyStories, el dominio y el registro están fuertemente sesgados hacia narrativa infantil.
- Licencia Apache 2.0: permite uso comercial, pero las limitaciones técnicas hacen inviable ese uso en la práctica.
- El campo `url` de la cita BibTeX de la model card contiene un error tipográfico (`your-reaperdoesntknow`), lo que puede dificultar la citación correcta.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/SAGI
- Cita BibTeX declarada en la model card: https://huggingface.co/your-reaperdoesntknow/SAGI (URL con error tipográfico en la propia model card)
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
