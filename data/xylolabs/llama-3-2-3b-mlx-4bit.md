# Xylolabs/Llama-3.2-3B-MLX-4bit

## Resumen

Llama-3.2-3B-MLX-4bit es una cuantización en 4 bits del modelo meta-llama/Llama-3.2-3B, convertido al formato MLX para su ejecución nativa en Apple Silicon (macOS) mediante la librería mlx-lm. Lo publica la organización Xylolabs, que acompaña este checkpoints con una variante de 8 bits (Xylolabs/Llama-3.2-3B-MLX-8bit) para permitir elegir entre tamaño y fidelidad numérica.

El modelo ocupa 1,85 GB en disco (repo de 1,9 GB) y está pensado para ejecución local en equipos Apple con memoria unificada de 16 GB o superior, manteniendo una ventana de contexto de 32K sin necesidad de GPU dedicada. Su relevancia está en que permite ejecutar un modelo de la familia Llama 3.2 en portátiles Mac con un presupuesto de memoria muy reducido y con una degradación medible y documentada por el autor (KL media de 0,036 y top-1 del 90,18 % frente a la referencia BF16 en WikiText-2).

Es un checkpoint de único propósito: texto (pipeline text-generation), licencia Llama 3.2 Community License y sin adaptación de instrucciones documentada (se trata de una conversión pura del checkpoint base `meta-llama/Llama-3.2-3B`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), cuantizado en MLX |
| Parametros totales | 3B (heredados del modelo base meta-llama/Llama-3.2-3B; recuento de parametros del repo sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K |
| Tipos de cuantizacion | 4-bit mixto con cuantizacion OBS: 4-bit, 6-bit y 8-bit con affine g=64; normas, escalas y sesgos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | MLX safetensors (repositorio de 1,9 GB; checkpoint de 1,85 GB) |

## Arquitectura y entrenamiento

El checkpoint es una conversión de cuantización del modelo base `meta-llama/Llama-3.2-3B` (commit `13afe512`) a MLX. La arquitectura subyacente es el transformer decoder-only estándar de Llama 3.2, con capas de atención multi-cabeza con RoPE, atención agrupada por query y FFN SwiGLU. No se ha reentrenado: no hay datos de entrenamiento propios ni información sobre dataset, número de tokens, composición o técnicas de alineación (RLHF/DPO) en la información proporcionada.

La innovación técnica del checkpoint está en la cuantización. Se emplea un esquema de cuantización OBS (Optimal Brain Surgery / pruning-aware quantization) con precisiones mixtas: 4, 6 y 8 bits según el tensor, con parámetros de grupo affine (g=64) y normas, escalas y sesgos mantenidos en BF16. Esto permite bajar el tamaño a 1,85 GB manteniendo una divergencia KL media respecto a la referencia BF16 de 0,035929 en WikiText-2 y 0,036630 en prosa reservada (held-out), con una tasa de coincidencia top-1 del 90,18 % y del 88,92 % respectivamente.

## Capacidades

- Generación de texto autoregresiva a partir del modelo base Llama 3.2 (instrucciones no verificadas: se trata del checkpoint base, no de una versión Instruct con tuning de conversación).
- Ventana de contexto de 32K tokens, según la propia model card.
- Ejecución local en Apple Silicon (CPU/GPU unificada) mediante MLX y mlx-lm.
- Cuantización mixta con fidelidad numérica medida (KL y top-1) frente a BF16.
- Compatibilidad con el patrón estándar de `mlx_lm.generate` y con agentes que sigan las instrucciones de la model card.
- Tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente o razonamiento multi-paso: no disponibles.
- Capacidades multimodales (visión, audio): no disponibles (el modelo base Llama-3.2-3B es solo texto).
- Modo "thinking" (etiquetas think): no disponible.

## Casos de uso

- Inferencia local en MacBook: el modelo cabe en equipos con 16 GB de memoria unificada según la tabla del autor, permitiendo generar texto sin GPU dedicada ni nube. Adecuado por el tamaño de 1,85 GB y la ventana de 32K.
- Prototipado de aplicaciones de texto en macOS: desarrolladores que quieran validar un pipeline de generación con `mlx_lm.generate` antes de llevarlo a un modelo mayor, aprovechando que el cuantizado es fiel (top-1 ~90 %) frente al BF16.
- Procesamiento de documentos largos: la ventana de 32K permite resumir, extraer información o clasificar documentos de decenas de páginas en una sola pasada, útil en entornos sin conexión.
- Asistentes de texto en portátiles con recursos limitados: la tabla de hardware del autor cubre desde MacBook Air de 16 GB hasta Mac Studio de 256 GB, por lo que es un modelo desplegable en flotas heterogéneas de Apple Silicon.
- Evaluación comparativa de cuantizaciones: el par 4-bit/8-bit publicado permite medir en local la degradación de calidad (KL y top-1) al reducir memoria, como punto de referencia para pipelines de cuantización propios.
- Automatización de tareas de text-generation en batch local (generación de plantillas, reformulación, etiquetado) donde el coste de nube es innecesario y la privacidad de los datos importa.
- Como base para fine-tuning ligero en MLX: al ser un checkpoint base cuantizado, puede servir como punto de partida para adaptaciones LoRA/QLoRA en Apple Silicon si el usuario asume la degradación documentada.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de cuantización frente a la referencia BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Metrica | MLX 4-bit (este modelo) | MLX 8-bit |
|---|---:|---:|
| Tamano | 1,85 GB | 3,41 GB |
| WikiText-2 KL media | 0,035929 | 0,0010349 |
| WikiText-2 top-1 | 90,18 % | 97,68 % |
| Held-out KL media | 0,036630 | 0,0010924 |
| Held-out top-1 | 88,92 % | 97,64 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/tamaño de pesos: 1,85 GB de pesos (repo 1,9 GB). Con contexto de 32K y KV cache el consumo en memoria será superior; el autor no publica cifras de memoria total.
- Memoria unificada mínima recomendada por el autor: 16 GB (MacBook Air / Mac mini), según la tabla de la model card.
- Equipos listados por el autor: MacBook Air/Mac mini 16 GB, MacBook Pro/Mac mini 24 GB, MacBook Pro 36 GB, 48 GB, 64 GB, Mac Studio 128 GB y Mac Studio Ultra 256 GB, todos con contexto de 32K.
- GPU dedicadas (A100, H100, RTX 4090): no aplican, ya que el formato MLX está orientado a Apple Silicon. No hay información de ejecución en CUDA/NVIDIA en la información disponible.
- Cabe en GPU consumer: no en el sentido NVIDIA; sí cabe en Apple Silicon con 16 GB o más de memoria unificada.
- Opciones de despliegue: MLX y mlx-lm (`mlx_lm.generate --model Xylolabs/Llama-3.2-3B-MLX-4bit --prompt "Hello"`). Otros servidores (vLLM, TGI, llama.cpp, Ollama) no están soportados en la información disponible para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Xylolabs/Llama-3.2-3B-MLX-4bit | 3B (base) | 32K | 1,85 GB | Llama 3.2 Community | HF, MLX |
| Xylolabs/Llama-3.2-3B-MLX-8bit | 3B (base) | 32K | 3,41 GB | Llama 3.2 Community | HF, MLX |
| meta-llama/Llama-3.2-3B (BF16) | 3B | 128K según modelo base (32K declarado en este checkpoint cuantizado) | No indicado | Llama 3.2 Community | HF |

No se dispone de datos de rendimiento en tareas para comparar con otros cuantizadores (GGUF, AWQ, GPTQ) ni con modelos de tamaño equivalente; no disponible.

## Limitaciones y advertencias

- Es el checkpoint base, no la versión Instruct: no hay garantía de seguir instrucciones conversacionales ni de formato de chat sin un tuning adicional.
- Degradación numérica documentada: top-1 del 90,18 % en WikiText-2 frente a BF16, con KL media de ~0,036; mayor riesgo de errores sutiles que la variante de 8 bits.
- Riesgo de alucinación: inherente a modelos de 3B y agravado por la cuantización de 4 bits; no hay evaluación de factualidad publicada.
- Idiomas soportados: no disponibles en la información del repo (heredados del modelo base, sin detalle).
- Restricciones de licencia: Llama 3.2 Community License con Acceptable Use Policy en `USE_POLICY.md`; el uso comercial está sujeto a los términos de la licencia y a la política de uso aceptable.
- Exclusividad de plataforma: formato MLX, pensado para Apple Silicon; no es directamente ejecutable en CUDA/NVIDIA sin reconversión.
- Sin datos de latencia, throughput ni consumo de memoria total con contexto completo.
- El recuento de parámetros del repo no está verificado por el autor; el dato de 3B procede del modelo base.
