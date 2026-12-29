# Sec365/sec365-sac-1

## Resumen

Sec365 SAC-1 es un modelo de lenguaje pequeno (SLM) de tipo Mixture-of-Experts (MoE), desarrollado por Sec365 como su primer modelo abierto. Se ha entrenado desde cero en PyTorch puro, sin dependencias de frameworks de LLM, y esta especializado en el dominio de atencion al cliente y ventas en portugues brasileno. Con 12,4 millones de parametros totales y alrededor de 5 millones activos por token (top-2 de 8 expertos), su tamano es extraordinariamente reducido en comparacion con los modelos MoE habituales.

El modelo aborda el problema de desplegar asistentes conversacionales de dominio cerrado (SAC, FAQ, objeciones de venta, scripts comerciales) en entornos con recursos de computo muy limitados. Su ventana de contexto maxima de 256 tokens y un vocabulario BPE de solo 1024 tokens entrenado especificamente sobre el corpus del dominio lo orientan a respuestas cortas y predecibles, no a razonamiento abierto ni a generacion extensa.

Es relevante ahora porque demuestra que un SLM MoE puede entrenarse desde cero en una unica GPU de consumo (NVIDIA RTX 3060 de 12 GB) y alcanzar un 85,7 % de score compuesto en un benchmark interno de 904 preguntas de atencion al cliente. No obstante, la licencia declarada en el repositorio es CC-BY-NC-4.0 (la model card menciona Apache-2.0 en su tabla interna, lo que constituye una discrepancia que debe aclararse antes de cualquier uso comercial).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con capas MoE alternadas (6 bloques: capas 0, 2 y 4 MoE; capas 1, 3 y 5 densas) |
| Parametros totales | 12,4 M |
| Parametros activos | ~5 M (top-2 de 8 expertos) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (solo se documenta entrenamiento en FP16 mixed precision) |
| Idiomas soportados | Portugues brasileno (pt) |
| Licencia | cc-by-nc-4.0 (metadata de Hugging Face); la model card indica Apache-2.0 en su tabla, lo que supone una discrepancia no resuelta |
| Formato de pesos | checkpoint de PyTorch (.pt, `checkpoints/best_model.pt`); no se distribuyen safetensors ni GGUF |
| Vocabulario | 1024 tokens (BPE entrenado desde cero) con 5 tokens especiales (`<pad>`, `<unk>`, `<bos>`, `<eos>`, `<sep>`) |
| Dimension del modelo | 256 dimensiones, 8 cabezas de atencion, d_head=32 |
| Tamano del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un transformer causal decoder-only de 6 bloques con RMSNorm en lugar de LayerNorm, atencion causal con RoPE (Rotary Position Embedding), activacion SwiGLU en el feed-forward y weight tying entre el embedding y la LM head. Las capas se alternan: las capas 0, 2 y 4 usan un bloque MoE con 8 expertos y enrutamiento top-2, mas una loss de balanceo de carga para distribuir los tokens entre expertos; las capas 1, 3 y 5 usan un feed-forward denso. Todo el codigo (`config.py`, `model.py`, `tokenizer.py`, `dataset.py`, `train.py`, `generate.py`, `benchmark_qa.py`) se ha escrito desde cero en PyTorch puro, sin dependencias de frameworks de LLM.

El entrenamiento se realizo en una NVIDIA RTX 3060 de 12 GB con AdamW (betas 0,9 y 0,95), learning rate 3e-4 con warmup de 500 pasos y cosine decay, batch size 64, precision mixta FP16 y gradient clipping de 1,0. La loss final de entrenamiento fue 0,25 con perplejidad final de 1,3. El corpus de entrenamiento es sintetico y de dominio cerrado: conversaciones cliente-atendente multi-turno en 5 escenarios, FAQ con 10 pares pregunta-respuesta, 35 preguntas tipicas de clientes, 40 respuestas de atendentes, 20 scripts de ventas, 8 pares objecion-respuesta y augmentaciones, con un total aproximado de 3900 textos. El tokenizador BPE de 1024 tokens se entreno tambien desde cero sobre ese corpus. No se documenta uso de RLHF, DPO ni ninguna fase de preentrenamiento generalista fuera del dominio.

## Capacidades

- Generacion de texto corta orientada a conversaciones de atencion al cliente en portugues brasileno.
- Respuesta a FAQ exactas y parafraseadas dentro del dominio entrenado.
- Mantenimiento de conversaciones multi-turno dentro del limite de 256 tokens de contexto.
- Gestion de objeciones de venta y generacion de scripts comerciales.
- Clasificacion de intencion del cliente (metrica mas debil del benchmark: 62 % en Contains Match).
- Completado de frases y respuestas de atendente a partir de un prompt cliente/atendente.
- No se documenta soporte de tool calling, function calling, uso de agentes ni razonamiento multi-paso.
- No se documentan capacidades de vision, audio ni modo de razonamiento explícito (etiquetas think).
- Sin capacidades multilingues: solo portugues brasileno; el resto de idiomas no estan soportados de forma fiable.

## Casos de uso

- FAQ de atencion al cliente automatizada: el modelo alcanza un 100 % en el benchmark propio de FAQ exacta (100 preguntas) y un 79,3 % en FAQ parafraseada. Encaja en portales de autoservicio que responden preguntas frecuentes sobre pedidos, devoluciones o pagos dentro de un flujo acotado de 256 tokens.
- Gestion de objeciones en ventas: obtiene un 100 % en el benchmark de objeciones (104 preguntas), por lo que puede usarse como asistente de sugerencias en tiempo real para agentes comerciales en superficies de CRM.
- Generacion de scripts de venta: el benchmark de script de ventas registra un 100 % en Contains Match y un 90 % en coherencia. Util para completar plantillas de mensajes de seguimiento o apertura de conversacion a partir de un contexto de cliente.
- Clasificacion de intencion en triajes: aunque es su punto mas debil (62 % en Contains Match y 68,4 % de score en la categoria), puede servir como primera capa de enrutado en un centro de contacto, con un modelo mayor o un humano revisando los casos ambiguos.
- Completado asistido para agentes humanos: con un prompt del tipo "cliente: ... atendente:", el modelo completa la siguiente respuesta del agente. Su requisito minimo (PyTorch puro en un solo archivo) permite integrarlo en un backend ligero sin infraestructura de inferencia compleja.
- Despliegue en entornos embebidos o de borde con GPU de consumo: al caber holgadamente en una RTX 3060 y entrenarse en ella, es adecuado para demos o prototipos de bajo coste de asistentes de dominio cerrado en portugues.
- Generacion de datos sinteticos de dominio: el propio repositorio incluye scripts de dataset sintetico que pueden reutilizarse como semilla para construir corpus de entrenamiento de asistentes comerciales en PT-BR.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados de forma independiente) sobre un benchmark interno propio de 904 preguntas en 8 categorias:

| Categoria | Contains Match | Coherence | Score | N |
|---|---:|---:|---:|---:|
| FAQ exacta | 100 % | 100 % | 100 % | 100 |
| Conversa multi-turno | 100 % | 100 % | 100 % | 100 |
| Objeccion de ventas | 100 % | 100 % | 100 % | 104 |
| Script de ventas | 100 % | 90 % | 86,5 % | 100 |
| Completar frase | 92 % | 100 % | 85,9 % | 100 |
| FAQ parafraseada | 79,3 % | 100 % | 80,5 % | 150 |
| Dominio relevante | 86 % | 100 % | 75 % | 100 |
| Clasificacion de intencion | 62 % | 100 % | 68,4 % | 150 |
| **Global** | **87,8 %** | **98,9 %** | **85,7 %** (score compuesto) | **904** |

Distribucion de scores: 531 preguntas (58,7 %) en 90-100, 263 (29,1 %) en 70-89, 0 en 50-69, 104 (11,5 %) en 30-49 y 6 (0,7 %) en 0-29.

No hay resultados en benchmarks estandar publicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Todas las metricas provienen de un benchmark propio del autor y no cuentan con verificacion externa.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 12,4 M de parametros, el peso en FP32 ocupa aproximadamente 50 MB y en FP16 alrededor de 25 MB; con buffers y el tokenizador, el consumo practico es inferior a 1 GB de VRAM. No se ha publicado la huella de memoria exacta.
- GPU recomendadas: cualquier GPU consumer moderna sirve; el propio autor entreno el modelo en una NVIDIA RTX 3060 de 12 GB. No es necesario hardware de centro de datos (A100, H100) ni GPUs profesionales.
- Tambien funciona en CPU: el script de inferencia (`generate.py`) selecciona `cuda` si esta disponible y `cpu` en caso contrario. La latencia y el throughput no se han publicado.
- Opciones de despliegue: el repositorio solo suministra inferencia en PyTorch puro (`model.py`, `generate.py`). No se proporcionan pesos en formato GGUF ni safetensors, y no hay integracion documentada con vLLM, llama.cpp, Ollama o TGI; habria que adaptar el codigo para esos entornos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No hay en la informacion proporcionada benchmarks publicos ni comparaciones con otros modelos de la misma categoria, y las metricas del modelo son internas y no homologables.

| Modelo | Desarrollador | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sec365 SAC-1 | Sec365 | 12,4 M totales / ~5 M activos (MoE) | 256 tokens | cc-by-nc-4.0 (discrepancia con Apache-2.0 en la model card) | Hugging Face, pesos en .pt |
| Alternativas similares | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Contexto muy corto (256 tokens): no puede manejar conversaciones largas ni prompts con instrucciones extensas.
- Vocabulario minimo (1024 tokens): restringe la expresividad, la cobertura lexica fuera del dominio y la calidad de la tokenizacion de terminos poco frecuentes.
- Entrenamiento exclusivamente sintetico y de dominio cerrado: la generalizacion fuera de atencion al cliente y ventas en portugues brasileno es muy limitada.
- Punto debil en clasificacion de intencion (62 % de Contains Match, 68,4 % de score) y en dominio relevante (75 %); debe evitarse su uso como clasificador autonomo sin revision.
- Riesgo alto de alucinacion fuera de patrones vistos en el corpus; con corpus sintetico, respuestas aparentemente coherentes pueden ser incorrectas (el 98,9 % en coherencia no garantiza exactitud).
- Solo portugues brasileno; no se ha entrenado ni evaluado para castellano, ingles u otros idiomas.
- Discrepancia de licencia: los metadatos de Hugging Face indican cc-by-nc-4.0 (prohibido el uso comercial) mientras que la tabla de la model card cita Apache-2.0. No debe asumirse permisividad comercial hasta que el autor la aclare por escrito.
- Arquitectura y scripts son caseros (`model.py`, tokenizer propio): no hay compatibilidad con ecosistemas estandar de inferencia, y cargar el checkpoint requiere `weights_only=False` en `torch.load`, lo que implica precauciones de seguridad al cargar ficheros de terceros.
- Sin cuantizacion documentada ni resultados de benchmarks externos verificados.

## Enlaces

- Hugging Face: https://huggingface.co/Sec365/sec365-sac-1
- DOI asociado al modelo: https://doi.org/10.57967/hf/12695
- No se han encontrado otros enlaces (paper, blog, repositorio de GitHub ni demo publica) en la informacion disponible.
