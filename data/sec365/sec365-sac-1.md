# Sec365/sec365-sac-1

## Resumen

Sec365 SAC-1 es el primer modelo de lenguaje abierto publicado por Sec365, un Small Language Model (SLM) con arquitectura Mixture-of-Experts entrenado desde cero para el dominio de atencion al cliente y ventas en portugues de Brasil. Se trata de un transformer decoder-only de solo 12,4 millones de parametros totales, con aproximadamente 5 millones de parametros activos por token gracias a un enrutamiento top-2 sobre 8 expertos. Su ventana de contexto es de 256 tokens y su vocabulario BPE, entrenado desde cero, de 1.024 tokens.

El modelo resuelve un problema muy acotado: generar respuestas de atencion (SAC) y ventas en PT-BR con un coste computacional minimo. Fue entrenado integramente en una unica NVIDIA RTX 3060 de 12 GB, en PyTorch puro y sin dependencias de frameworks de LLM, lo que lo convierte en una pieza interesante para quienes quieren estudiar o reproducir un MoE desde cero. Su licencia Apache-2.0 permite uso comercial sin restricciones adicionales.

Es relevante ahora porque demuestra que un MoE de dominio especifico puede entrenarse con hardware de consumo y alcanzar un 85,7% de score compuesto en un benchmark propio de 904 preguntas. No obstante, conviene subrayar que los resultados son declarados por el autor, no verificados de forma independiente, y que el corpus de entrenamiento es sintetico y de tamano reducido (~3.900 textos).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con capas MoE alternadas (6 bloques) |
| Parametros totales | 12,4 M |
| Parametros activos | ~5 M por token (top-2 de 8 expertos) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (pesos en FP32/FP16 via PyTorch; no se publican GGUF ni variantes cuantizadas) |
| Idiomas soportados | Portugues de Brasil (pt) |
| Licencia | Apache-2.0 |
| Formato de pesos | PyTorch (.pt, checkpoint con `model_state_dict` y `config`) |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only construido desde cero en PyTorch puro. Consta de un embedding de 1.024 tokens de vocabulario y 256 dimensiones, seguido de 6 bloques transformer. Cada bloque aplica RMSNorm, atencion causal con 8 cabezas (d_head=32) y codificacion posicional RoPE, otra RMSNorm y una FFN con activacion SwiGLU. Las capas 0, 2 y 4 son MoE con 8 expertos y enrutamiento top-2, con una loss de balanceo de carga para distribuir los tokens entre expertos; las capas 1, 3 y 5 son densas. La LM head comparte pesos con el embedding (weight tying). El entrenamiento uso precision mixta FP16, optimizador AdamW (betas 0,9 y 0,95), learning rate 3e-4 con warmup de 500 pasos y decaimiento coseno, batch de 64 y gradient clipping de 1,0. La loss final de entrenamiento fue 0,25 y la perplejidad 1,3.

El dataset es un corpus sintetico de atendimiento y ventas en PT-BR que incluye conversaciones completas cliente-atendente en 5 escenarios multi-turno, un FAQ de 10 pares pregunta-respuesta, 35 preguntas tipicas, 40 respuestas de atendente, 20 scripts de ventas, 8 pares objecion-respuesta y aumentaciones, sumando aproximadamente 3.900 textos. El tokenizer BPE se entreno desde cero sobre ese mismo corpus con 1.024 tokens y 5 tokens especiales (`<pad>`, `<unk>`, `<bos>`, `<eos>`, `<sep>`). No se documenta uso de RLHF ni DPO; el ajuste es exclusivamente por modelado de lenguaje autorregresivo.

## Capacidades

- Generacion de texto autorregresiva en portugues de Brasil, orientada a respuestas de atencion al cliente.
- Resolucion de FAQ exacto y parafraseado dentro del dominio de SAC y ventas.
- Conversacion multi-turno breve (cliente/atendente) con contexto de hasta 256 tokens.
- Gestion de objeciones de ventas y generacion de scripts comerciales.
- Completado de frases y clasificacion de intencion (con rendimiento limitado, 68,4% de score en esta ultima).
- No dispone de tool calling ni function calling.
- No soporta razonamiento multi-paso ni modo thinking.
- Sin capacidades de vision, audio ni multimodalidad.
- Multilingue limitado: solo portugues de Brasil; no hay soporte declarado de castellano ni de otros idiomas.

## Casos de uso

- Respuestas automaticas de primer nivel en atencion al cliente: el modelo puede generar contestaciones a preguntas frecuentes (plazos de entrega, devoluciones, horarios) a partir de un prompt con formato cliente/atendente, gracias a su entrenamiento especifico en FAQ de SAC.
- Soporte en canales de chat con contexto corto: adecuado para conversaciones multi-turno de pocos intercambios, ya que su ventana de 256 tokens cubre intercambios breves tipicos de mensajeria.
- Generacion de scripts de ventas: puede producir borradores de guiones comerciales y respuestas a objeciones comunes, utiles como punto de partida para agentes humanos.
- Clasificacion y enrutado de intenciones (con cautela): puede usarse como clasificador ligero de intencion de cliente para derivar tickets al departamento correcto, aunque su score en esta categoria es el mas bajo (68,4%).
- Prototipado y educacion: sirve como ejemplo reproducible de un MoE entrenado desde cero en una sola GPU de consumo, util para cursos, talleres y experimentos de arquitectura.
- Despliegue en entornos con recursos muy limitados: al ocupar ~0,1 GB de repositorio y requerir pocos recursos, puede ejecutarse en CPU o en GPUs de gama baja para demos y pruebas de concepto.
- Generacion de respuestas en asistentes embebidos o edge: su tamano reducido permite integrarlo en aplicaciones locales sin infraestructura de servidor dedicada.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente) sobre el Sec365 QA Benchmark de 904 preguntas:

| Metrica | Valor |
|---|---|
| Score compuesto | 85,7% |
| Contains Match | 87,8% |
| Coherence | 98,9% |
| Domain Relevance | 84,8% |

Desglose por categoria:

| Categoria | Contains Match | Coherence | Score | N |
|---|---|---|---|---|
| FAQ exacta | 100% | 100% | 100% | 100 |
| Conversa multi-turno | 100% | 100% | 100% | 100 |
| Objecion de ventas | 100% | 100% | 100% | 104 |
| Script de ventas | 100% | 90% | 86,5% | 100 |
| Completar frase | 92% | 100% | 85,9% | 100 |
| FAQ parafraseada | 79,3% | 100% | 80,5% | 150 |
| Dominio relevante | 86% | 100% | 75% | 100 |
| Clasificacion de intencion | 62% | 100% | 68,4% | 150 |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP16, dado el tamano de 12,4 M de parametros; puede ejecutarse en CPU sin problemas.
- GPU recomendadas: cualquier GPU moderna con al menos 2 GB de VRAM; el propio autor lo entreno en una RTX 3060 de 12 GB, pero la inferencia cabe en GPUs mucho menores.
- Cabe en cualquier GPU de consumo actual (GTX 1050, RTX 2060, RTX 3050, RTX 4090) e incluso en placas integradas.
- Opciones de despliegue: al ser PyTorch puro con scripts propios (`model.py`, `generate.py`), no hay integracion documentada con vLLM, llama.cpp, Ollama ni TGI; el despliegue se realiza cargando el checkpoint `.pt` con PyTorch.
- Latencia y throughput estimados: no disponibles; por el tamano del modelo se espera una latencia muy baja, pero no se publican mediciones.

## Comparativa con modelos similares

No se dispone de comparativas publicadas con modelos de la misma categoria en la informacion proporcionada. Como referencia cualitativa, los SLM de dominio especifico en portugues de Brasil con licencia permisiva y tamano inferior a 50 M de parametros son escasos, y los modelos MoE abiertos de proposito general (por ejemplo, variantes tipo Mixtral o Qwen-MoE) son ordenes de magnitud mayores en parametros y contexto. No se han encontrado datos verificables para establecer una comparacion cuantitativa rigurosa.

## Limitaciones y advertencias

- Benchmark propio y no verificado: los resultados (85,7% de score compuesto) proceden de un conjunto de evaluacion disenado por el autor, sin validacion externa.
- Corpus de entrenamiento sintetico y muy reducido (~3.900 textos), lo que limita la generalizacion fuera del dominio de SAC y ventas.
- Contexto de solo 256 tokens: inadecuado para conversaciones largas, documentos o razonamiento extendido.
- Vocabulario de 1.024 tokens: cobertura lexica muy limitada, con riesgo de tokens desconocidos y respuestas pobres fuera del dominio.
- Rendimiento bajo en clasificacion de intencion (68,4%) y en FAQ parafraseada (80,5%), categorias donde el modelo es mas fragil.
- Riesgo de alucinacion: al ser un modelo pequeno entrenado con datos sinteticos, puede generar respuestas plausibles pero incorrectas, especialmente ante preguntas fuera de distribucion.
- Solo portugues de Brasil: no soporta castellano ni otros idiomas; su uso en entornos multilingues requeriria otro modelo.
- Sin soporte de tool calling, agentes ni razonamiento multi-paso, lo que limita su integracion en pipelines complejos.
- Licencia Apache-2.0: permite uso comercial, pero el autor no ofrece garantias sobre calidad ni sobre el cumplimiento normativo en atencion al cliente real.
- Fecha de creacion futura (2026) en los metadatos del repositorio, dato a tener en cuenta al evaluar su madurez y soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sec365/sec365-sac-1
