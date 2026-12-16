# reelva/AKSARA-94M-Chat

## Resumen

AKSARA-94M-Chat es un modelo de lenguaje de 93,72 millones de parámetros desarrollado por reelva, entrenado completamente desde cero (tokenizador, arquitectura, datos, pretraining y SFT) en 8 GPU NVIDIA RTX PRO 6000 Blackwell. Su principal particularidad es una arquitectura híbrida que combina capas de Gated DeltaNet (atención lineal con delta rule y decay gate) con capas de atención completa GQA en una proporción 3:1, lo que reduce el coste computacional frente a un transformer clásico.

El modelo está orientado a conversación en indonesio e inglés, con una ventana de contexto de 2048 tokens y licencia MIT. Su relevancia radica en ser una validación experimental de que las arquitecturas híbridas de atención lineal pueden superar a un transformer baseline con la misma inversión de tokens: en un bake-off con 100M de tokens, la variante híbrida obtuvo una perplejidad un 27% inferior al baseline de atención completa.

Se trata, en palabras de sus autores, de un experimento de arquitectura y pipeline de entrenamiento end-to-end, no de un sustituto de LLMs de mayor escala. Con 1,1B de tokens de pretraining, su conocimiento factual y su capacidad de razonamiento son limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Gated DeltaNet + Full GQA Attention (3:1), transformer con atención lineal |
| Parametros totales | 93.718.992 (93,72M), todos activos por token |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan cuantizaciones oficiales) |
| Idiomas soportados | Indonesio (id) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 0,2 GB); requiere código de arquitectura propio en `code/` |

## Arquitectura y entrenamiento

La arquitectura es híbrida con 14 capas: 10 capas de Gated DeltaNet (atención lineal con delta rule y decay gate) y 4 capas de Full GQA Attention con QK-Norm y RoPE. Los hiperparámetros son `d_model=640`, `n_heads=10`, `n_kv_heads=2`, `hidden_dim=1792` (SwiGLU), vocabulario de 32.768 tokens y embeddings atados (tied embeddings). La implementación de Gated DeltaNet está escrita desde cero en PyTorch puro, con forward chunked-parallel verificado como equivalente a la recurrencia (error < 1e-6) e inferencia mediante recurrencia de estado constante.

El entrenamiento se realizó íntegramente desde cero. El tokenizador es BPE byte-level de 32.768 tokens entrenado sobre el corpus. El pretraining usó 1,10 mil millones de tokens de FineWeb-2 (indonesio), FineWeb-Edu (inglés) y Cosmopedia v2, durante 4196 pasos a 262.144 tokens por paso en 8 GPU con DDP, bf16, AdamW y learning rate 2,5e-3 con schedule cosine, alcanzando una val loss de 3,2301 (PPL 25,28) en aproximadamente 30,5 minutos a ~631k tok/s. El SFT se dividió en dos fases: una primera de 337k conversaciones (evol-instruct-indonesian, alpaca-gpt4-indonesian, Roleplay-Indonesian, SmolTalk) con val loss 1,9169 (PPL 6,80), y una segunda centrada en indonesio (93% del peso de tokens) con val loss 1,9189.

## Capacidades

- Generación de texto conversacional en indonesio e inglés.
- Respuestas con formato estructurado.
- Escritura de funciones Python sencillas (el autor cita `return s[::-1]` como ejemplo).
- Respuesta a preguntas factuales generales (por ejemplo, capital de Indonesia = Jakarta).
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Prototipado de chatbots en indonesio: el modelo mantiene conversaciones multi-turno dentro de su ventana de 2048 tokens y está ajustado con SFT específicamente en indonesio, lo que lo hace adecuado para demos y pruebas de concepto en ese idioma.
- Investigación en arquitecturas de atención lineal: al incluir código propio de Gated DeltaNet en PyTorch, sirve como base reproducible para estudiar el comportamiento de híbridos GDN/atención completa a escala pequeña.
- Experimentos de entrenamiento end-to-end: el pipeline completo (tokenizador, datos, pretraining, SFT) está documentado con hiperparámetros y métricas, lo que permite reproducir o adaptar el proceso en entornos académicos con presupuesto reducido.
- Generación de snippets de código simple: puede producir funciones Python básicas en contextos educativos o de andamiaje, siempre con revisión humana.
- Clasificación y formateo de texto en inglés e indonesio: su capacidad de respuesta estructurada permite usarlo en tareas de extracción o reformateo sencillas dentro de pipelines de datos.
- Evaluación comparativa de arquitecturas: los resultados del bake-off (baseline transformer, all-GDN, híbrido y híbrido+MoE) lo convierten en un punto de referencia para medir el impacto de la atención lineal en perplejidad con presupuestos de tokens idénticos.

## Benchmarks y rendimiento

Los únicos datos publicados son los del bake-off interno con 100M de tokens y el mismo dataset:

| Kandidato | Params | Val loss | PPL |
|---|---|---|---|
| Baseline Transformer (all attention) | 50,6M | 4,6916 | 109,0 |
| AKSARA Hybrid (3 GDN : 1 Attn) | 56,7M | 4,3740 | 79,4 |
| AKSARA All-GDN | 50,6M | 4,4175 | 82,9 |
| AKSARA Hybrid + MoE (8 expert, top-2) | ~91M | 4,3663 | 78,8 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 93,72M de parámetros en bf16 el peso ronda los 0,19 GB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; el modelo se entrenó en 8× NVIDIA RTX PRO 6000 Blackwell, pero la inferencia no requiere ese hardware.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; la arquitectura es personalizada y requiere el código de `code/` del repositorio (por ejemplo, `code/chat.py`).
- Latencia y throughput estimados: no disponibles para inferencia; en entrenamiento se reportan ~631k tok/s en 8 GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AKSARA-94M-Chat | 93,72M | 2048 | PPL 25,28 tras pretraining (1,1B tokens) | MIT | Hugging Face |
| Baseline Transformer del bake-off | 50,6M | no disponible | PPL 109,0 (100M tokens) | no disponible | interno del autor |
| AKSARA All-GDN | 50,6M | no disponible | PPL 82,9 (100M tokens) | no disponible | interno del autor |
| AKSARA Hybrid + MoE | ~91M | no disponible | PPL 78,8 (100M tokens) | no disponible | interno del autor |

No se dispone de comparación con modelos públicos de tamaño similar (por ejemplo, familias de 100M de parámetros de otros autores) en la información proporcionada.

## Limitaciones y advertencias

- Conocimiento factual limitado: 94M de parámetros y 1,1B de tokens de pretraining implican respuestas poco fiables en preguntas de conocimiento específico.
- Riesgo de alucinación: los propios autores advierten de que las respuestas pueden desviarse o inventar contenido en preguntas factuales.
- Sin razonamiento complejo: el modelo no está diseñado para tareas de razonamiento multi-paso.
- Contexto corto: 2048 tokens limita conversaciones largas y documentos extensos.
- Cobertura lingüística restringida a indonesio e inglés; el SFT de la segunda fase prioriza indonesio (93% del peso de tokens), lo que puede degradar el rendimiento en inglés.
- Licencia MIT: permite uso comercial sin restricciones, pero el modelo no está pensado para producción como sustituto de LLMs grandes.
- Requiere código propio: no es compatible con `transformers` estándar; el despliegue depende del código incluido en el repositorio.
- Sin cuantizaciones oficiales publicadas (GGUF, AWQ, etc.), lo que limita las opciones de despliegue optimizado.

## Enlaces

- Hugging Face: https://huggingface.co/reelva/AKSARA-94M-Chat
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información disponible.
