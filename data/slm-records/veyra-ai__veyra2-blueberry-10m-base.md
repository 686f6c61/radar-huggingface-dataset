# SLM-Records/veyra-ai__Veyra2-Blueberry-10M-Base

## Resumen

Veyra2-Blueberry-10M-Base es un modelo de lenguaje causal de 9,98 millones de parámetros desarrollado por SLM-Records (proyecto veyra-ai) y entrenado desde cero sobre aproximadamente 30.000 millones de tokens. Utiliza la arquitectura Qwen3ForCausalLM con 7 capas, dimensión oculta de 384 y una ventana de contexto de 2048 tokens empleada durante el entrenamiento.

El modelo se distribuye como base model sin ajuste por instrucciones ni RLHF, por lo que su propósito es la investigación en modelos de lenguaje pequeños, la evaluación comparativa y el preentrenamiento continuado. Su relevancia radica en que permite reproducir pipelines completos de entrenamiento e inferencia en hardware muy modesto, con pesos en safetensors y ONNX y una licencia Apache 2.0 permisiva.

No está pensado como asistente conversacional: las generaciones abiertas pueden ser inestables, repetitivas o factualmente poco fiables, tal y como advierte el propio autor en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen3ForCausalLM) |
| Parametros totales | 9.976.832 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (longitud usada en entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors y ONNX; el autor no documenta cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo sigue un diseño decoder-only tipo Llama/Qwen3: 7 capas, hidden size 384, 6 cabezas de atención con 2 KV heads (GQA, head dim 64), tamaño intermedio 700, activación SwiGLU/SiLU, normalización RMSNorm, codificación posicional RoPE y vocabulario de 8192 tokens. Los embeddings de entrada y la LM head están atados (weight tying). El entrenamiento se realizó en precisión bfloat16 con el optimizador Muon y un total de 14.305 pasos, 2,097M tokens por paso, y una pérdida final de entrenamiento de 2,68.

Los datos de preentrenamiento suman unos 30.000 millones de tokens repartidos en 120 shards con la siguiente mezcla: fineweb_edu (40%), finephrase (20%), dclm_baseline (20%) y finemath_4plus (20%). No se documenta ningún proceso de ajuste por instrucciones, RLHF o DPO, ni innovaciones técnicas adicionales como decodificación especulativa o atención lineal. El tokenizador define como tokens especiales `<|eos|>` (0), `<|bos|>` (1), `<|im_start|>` (2), `<|im_end|>` (3) y `<|pad|>` (4).

## Capacidades

- Generación de texto autoregresiva en inglés como modelo base (continuación de prompts, no diálogo).
- Razonamiento y conocimiento elemental en preguntas de opción múltiple (ciencia, sentido común, aritmética básica) según los benchmarks declarados.
- Capacidad de continuar contexto hasta 2048 tokens.
- Sin soporte de tool calling ni function calling.
- Sin modo "thinking" explícito ni capacidades de agente o razonamiento multi-paso documentadas.
- Sin capacidades multimodales (visión o audio).
- Capacidad multilingüe limitada al inglés declarado en los metadatos.

## Casos de uso

- Investigación en modelos de lenguaje pequeños: reproducción de experimentos de preentrenamiento con un presupuesto de cómputo reducido gracias a 9,98M de parámetros y 2048 tokens de contexto.
- Preentrenamiento continuado y fine-tuning experimental: base adecuada para probar recetas de SFT, DPO o LoRA en entornos académicos o de prototipado rápido.
- Benchmarking de pipelines de evaluación: útil para validar infraestructura de lm-evaluation-harness, TGI o endpoints compatibles con Hugging Face con un modelo ligero.
- Pruebas de integración de despliegue: el formato ONNX y safetensors permite validar exportaciones y despliegues en CPU/edge antes de escalar a modelos mayores.
- Generación de texto de dominio restringido tras fine-tuning: al ser entrenado con un 20% de finemath_4plus, puede servir de base para tareas aritméticas o educativas tras ajuste.
- Educación y demostraciones didácticas: ilustra el comportamiento de un modelo causal puro, sus limitaciones y la diferencia con modelos instruidos, con requisitos de hardware mínimos.
- Validación de cuantizaciones y kernels: por su tamaño reducido, es un banco de pruebas cómodo para medir latencias de kernels, cache KV y cuantizaciones alternativas.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (evaluación local con lm-evaluation-harness salvo donde se indica; no verificados):

| Dataset | Metrica | Valor |
|---|---|---|
| SciQ | Accuracy | 68,10 |
| SciQ | Normalized Accuracy | 56,90 |
| PIQA | Normalized Accuracy | 55,44 |
| ARC-Easy | Normalized Accuracy | 35,44 |
| ARC-Challenge | Normalized Accuracy | 21,59 |
| HellaSwag | Normalized Accuracy | 28,04 |
| Winogrande | Accuracy | 50,12 |
| OpenBookQA | Accuracy | 15,00 |
| OpenBookQA | Normalized Accuracy | 27,60 |
| BoolQ | Accuracy | 61,99 |
| ArithMark-3.0 | Accuracy | 34,60 |

No se han publicado en la información disponible resultados de benchmarks comparativos con modelos similares ni cifras de HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: por debajo de 100 MB en fp16/bfloat16 (≈20 MB de pesos para 9,98M parámetros) más la cache KV para hasta 2048 tokens, que es del orden de decenas de MB dados 7 capas y 2 KV heads.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; funciona igualmente en CPU.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, tarjetas integradas modernas) y en dispositivos edge.
- Opciones de despliegue: Hugging Face transformers, text-generation-inference (TGI) y endpoints compatibles declarados en los tags del repositorio; también ONNX runtime y ejecución en CPU con llama.cpp o Ollama, dado que el pipeline de generación es estándar y el tokenizador no presenta particularidades especiales.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Veyra2-Blueberry-10M-Base | 9,98M | 2048 | Apache 2.0 | Base model, inglés, Qwen3ForCausalLM, 30B tokens entrenados |
| Otros modelos comparables | no disponible | no disponible | no disponible | No se han proporcionado datos de alternativas de la misma categoría en la información disponible |

## Limitaciones y advertencias

- No es un modelo ajustado por instrucciones ni por RLHF; no debe esperarse comportamiento de asistente conversacional.
- Riesgo alto de alucinación: el autor advierte de que puede inventar nombres, citas, especies, referencias y afirmaciones técnicas.
- Las generaciones abiertas pueden derivar fuera de tema, ser repetitivas o inestables.
- Contexto limitado a 2048 tokens, igual al usado en entrenamiento; no hay evidencia de extensión efectiva más allá de esa longitud.
- Sin garantías de calidad factual para usos de alto riesgo o de producción sin validación adicional.
- Idiomas: solo inglés documentado; el comportamiento en castellano no está garantizado.
- Licencia Apache 2.0: permite uso comercial, pero al tratarse de un base model sin garantías, el usuario asume la responsabilidad de validar el comportamiento.
- Repositorio recién creado (31 de diciembre de 2026) con 0 descargas y 0 likes, por lo que no existe evidencia comunitaria de robustez ni de soporte activo.

## Enlaces

- Hugging Face: https://huggingface.co/SLM-Records/veyra-ai__Veyra2-Blueberry-10M-Base
- Datasets citados en la model card:
  - https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
  - https://huggingface.co/datasets/HuggingFaceFW/finephrase
  - https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0
  - https://huggingface.co/datasets/HuggingFaceTB/finemath
- Banner citado en la model card: https://cdn-uploads.huggingface.co/production/uploads/6857f2cfae68b377f17aff8c/MfZTOclKIpOM1RbUlnfcr.jpeg
- Repositorio GitHub del proyecto: no disponible en la información proporcionada.
- Paper o blog técnico: no disponible en la información proporcionada.
