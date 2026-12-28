# tanmoycb/MiniGPT-30M

## Resumen

MiniGPT-30M es un modelo de lenguaje causal decoder-only de 29,55 millones de parametros desarrollado por el usuario tanmoycb, entrenado desde cero sobre el dataset TinyStories (roneneldan/TinyStories) con un tokenizador Byte-Level BPE propio de 8.192 tokens. Sigue la arquitectura nanoGPT de estilo GPT-2 con atencion causal escalada, embeddings posicionales aprendidos y pesos de embedding y cabeza de lenguaje atados.

El modelo resuelve el caso de generacion de historias infantiles cortas y sirve como pieza educativa para experimentar con arquitecturas transformer de escala reducida. Su relevancia actual es limitada: se publico el 25 de diciembre de 2026, acumula 93 descargas y 1 like, y su ventana de contexto es de solo 256 tokens. Con un tamaño de repo de 0,1 GB y pesos en float32 (118,2 MB en safetensors), esta disenado para ejecutarse y analizarse en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo GPT-2 (nanoGPT), pre-norm, atencion causal escalada (`F.scaled_dot_product_attention` con `is_causal=True`), MLP con GELU aproximacion tanh, embeddings posicionales aprendidos, pesos de embedding y LM head atados |
| Parametros totales | 29.545.472 (~29,55M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (`block_size`) |
| Tipos de cuantizacion | no disponible (solo pesos float32 en el repo) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (`model.safetensors`, FP32, 118,2 MB); definicion del modelo en `model.py` (PyTorch) |

Otros hiperparametros: `n_layer=8`, `n_head=8`, `n_embd=512`, dropout 0,1, tokenizador Byte-Level BPE con `vocab_size=8192`, `min_frequency=2` y tokens especiales `[PAD]`, `[UNK]`, `[BOS]`, `[EOS]`.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only pre-norm de 8 capas, 8 cabezas de atencion y dimension de embedding 512, con atencion de producto escalar escalada causal y MLP con GELU. No incorpora innovaciones como atencion lineal, decodificacion especulativa ni arquitecturas hibridas o MoE; es una implementacion directa y limpia de la arquitectura nanoGPT.

Entrenamiento: dataset roneneldan/TinyStories, con las primeras 200.000 historias de entrenamiento codificadas (28.934.445 tokens) y las primeras 5.000 de validacion, delimitadas con `[EOS]`. Hardware NVIDIA Tesla T4 (14,56 GB de VRAM) con PyTorch FP16 usando `autocast` y `GradScaler`. Optimizador AdamW con `lr=3e-4`, warmup lineal de 100 pasos y decaimiento coseno hasta `3e-5`, `betas=(0.9, 0.95)`, `weight_decay=0.1` y `max_grad_norm=1.0`. Batch de 16 con 4 pasos de acumulacion de gradiente (16.384 tokens por paso). Se ejecutaron 19.184 pasos en aproximadamente 97,2 minutos, procesando 314.310.656 tokens en total. La mejor perdida de validacion fue 2,5383 (perplejidad de validacion aproximada de 12,75 en el paso 19.000). No se documenta RLHF, DPO ni ajuste por instrucciones.

## Capacidades

- Generacion de texto autoregresiva de historias infantiles cortas en ingles combinando prompts narrativos.
- Continuacion de texto con control de muestreo mediante temperatura, top-k y token de fin de secuencia.
- Generacion multimodal no disponible; vision, audio y tool calling no soportados.
- Razonamiento de multiples pasos, matematicas y codigo no disponibles de forma fiable (el entrenamiento se limita a historias simples).
- Capacidad de seguimiento de instrucciones limitada: no se ha realizado ajuste por instrucciones.
- Capacidades multilingues no disponibles: entrenado exclusivamente en ingles.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Generacion de cuentos infantiles cortos: el modelo continua prompts narrativos en ingles con el estilo de TinyStories, adecuado para prototipos de aplicaciones educativas que necesitan historias breves sin coste de inferencia significativo.
- Experimentacion educativa con nanoGPT: sirve como ejemplo reproducible de entrenamiento desde cero (configuracion, script de entrenamiento y tokenizador incluidos) para ensenar los fundamentos de un transformer causal.
- Pruebas de infraestructura de despliegue: al pesar 118,2 MB en FP32 y admitir ventanas de 256 tokens, es util para validar pipelines de inferencia (carga de safetensors, tokenizador y generacion) en entornos de desarrollo.
- Generacion de datos sinteticos de texto simple: puede producir corpus breves en ingles con vocabulario controlado para tareas de preprocesamiento o pruebas de tokenizacion.
- Evaluacion de tecnicas de muestreo: su perplejidad de validacion (~12,75) y tamano reducido permiten comparar rapido estrategias de temperatura y top-k en entornos academicos.
- Base para ajuste fino (fine-tuning) de bajo coste: el modelo cabe en cualquier GPU consumer y puede servir como punto de partida para experimentos de ajuste en dominios de texto muy restringidos.
- Demo interactiva local: puede ejecutarse en CPU para demostraciones de generacion de texto en talleres o presentaciones sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta la mejor perdida de validacion de 2,5383 (perplejidad aproximada de 12,75) tras 19.000 pasos sobre TinyStories.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (pesos de 118,2 MB mas activaciones para contexto de 256 tokens); el modelo cabe sobradamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU NVIDIA CUDA disponible; el autor lo entreno en una NVIDIA Tesla T4 de 14,56 GB. Tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier tarjeta moderna (GTX 1060 o superior, RTX serie 20, 30, 40 y 50).
- Opciones de despliegue: el repo incluye `model.py` con `.from_pretrained()` y `.generate()` en PyTorch; no se proporcionan conversiones a GGUF ni pesos compatibles con llama.cpp, Ollama, vLLM o TGI de forma nativa.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; el entrenamiento completo en T4 tardo 97,2 minutos para 314.310.656 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Observaciones |
|---|---|---|---|---|---|
| MiniGPT-30M (tanmoycb) | 29,55M | 256 tokens | TinyStories (200.000 historias) | MIT | Pesos FP32 safetensors; perdida de validacion 2,5383 |
| GPT-2 small | 124M | 1024 tokens | WebText (40 GB de texto web) | MIT | Generico para texto en ingles; mayor cantidad de parametros y contexto |
| SmolLM2-135M | 135M | 8192 tokens | Datos web y de codigo a gran escala | Apache 2.0 | Modelo de lenguaje pequeno moderno con contexto largo |
| TinyStories GPT (variantes nanoGPT) | 10M-33M | 256-512 tokens | TinyStories | MIT (segun variante) | Familia de referencia para LLMs de codigo abierto en narrativa simple |

La comparativa de benchmarks no esta disponible al no haber resultados publicados. Frente a GPT-2 small o SmolLM2-135M, MiniGPT-30M prioriza un entrenamiento minimo y altamente reproducible en vez de capacidades generales de lenguaje.

## Limitaciones y advertencias

- Contexto muy limitado (256 tokens): no apto para conversaciones largas ni documentos extensos.
- Entrenado solo con historias infantiles en ingles: produce texto fuera de dominio poco fiable y no soporta otros idiomas.
- Sin ajuste por instrucciones: no responde como asistente y carece de alineacion, por lo que no debe usarse para atencion al cliente o tareas de razonamiento.
- Riesgo de alucinacion alto en preguntas factuales; el dataset no incluye conocimiento del mundo.
- Sesgos: no se han documentado sesgos concretos, pero el dominio TinyStories puede reproducir estereotipos simples de narrativa infantil.
- Licencia MIT: permite uso comercial sin restricciones, pero se recomienda revisar la licencia del dataset TinyStories para usos derivados.
- No se ofrecen versiones cuantizadas ni formato GGUF; la integracion en runtimes como llama.cpp requeriria conversiones manuales no documentadas.
- Modelo con muy poca adopcion (93 descargas y 1 like): sin soporte de la comunidad ni garantias de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tanmoycb/MiniGPT-30M
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
