# Rithaji-AI/kestren-mini-21m

## Resumen
Kestren Mini 21M es un modelo de lenguaje causal de arquitectura Llama entrenado desde cero (inicialización aleatoria) por Rithaji-AI. Con 21,31 millones de parámetros, 6 capas y una ventana de contexto de 512 tokens, está pensado como proyecto didáctico para recorrer el pipeline completo de un LLM: tokenizador BPE propio, pre-entrenamiento, ajuste supervisado con formato ChatML y conversión a GGUF para despliegue local.

Su relevancia reside en el extremo bajo de la escala de recursos: se entrenó íntegramente en una única GPU de portátil (NVIDIA RTX 3050 con 6 GB de VRAM) en menos de 90 minutos acumulados entre todas las fases. Es útil como referencia reproducible para experimentos educativos o pruebas de herramientas (Ollama, llama.cpp, TGI) sin coste de infraestructura.

La ventana de 512 tokens y el volumen de entrenamiento (~82 millones de tokens en pre-entrenamiento) lo sitúan muy lejos de modelos de propósito general: no debe esperarse fiabilidad en razonamiento complejo, matemáticas o código, sino un base model conversacional mínimo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Llama (RoPE, RMSNorm, SwiGLU, GQA) |
| Parametros totales | 21.305.856 (21,31 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible (se publican pesos FP32 y GGUF FP16; no se documentan cuantizaciones Q4/Q8) |
| Idiomas soportados | Ingles (segun metadatos y model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (FP32, ~85,2 MB) y GGUF (FP16, 42,6 MB) |

Detalles adicionales de arquitectura: 6 capas, `d_model` = 512, tamaño intermedio del MLP = 1.344, 8 cabezas de consulta y 4 de clave/valor (GQA), embeddings de entrada y salida atados. Tokenizador Byte-Level BPE propio con vocabulario de 8.192 tokens (7.987 fusiones). Formato de chat: ChatML con etiquetas `im_start` / `im_end`.

## Arquitectura y entrenamiento
El modelo sigue la implementación `LlamaForCausalLM` de Transformers, con atención de consulta agrupada (GQA), normalización RMSNorm, activación SwiGLU y embeddings atados. Todo el entrenamiento se ejecutó en precisión mixta BF16 con `adamw_torch_fused` y checkpointing de activaciones sobre una RTX 3050 de portátil de 6 GB.

El pipeline consta de cuatro fases:

- **Tokenizador**: Byte-Level BPE (vocab 8.192, frecuencia mínima 2) entrenado sobre 25.000 documentos en streaming de `HuggingFaceFW/fineweb-edu` (`sample-10BT`). Tokens especiales: `endoftext`, `pad`, `im_start`, `im_end`.
- **Pre-entrenamiento**: 2.500 pasos (~81,9 M tokens) sobre bloques empaquetados de 512 tokens de `fineweb-edu`; batch efectivo 64 (8 x 8 con acumulación de gradientes), LR pico 6e-4, decaimiento coseno, 150 pasos de calentamiento, weight decay 0,1. La pérdida bajó de 8,175 a 3,927 en 51 min 34 s.
- **SFT conversacional**: 25.000 diálogos multiturno de `HuggingFaceTB/smol-smoltalk` más un `persona.jsonl` custom sobremuestreado (25.400 filas totales). Enmascaramiento de pérdida en tokens de sistema y usuario (-100), calculando la pérdida solo sobre respuestas del asistente y el cierre `im_end`. 2 épocas (1.540 pasos), LR pico 5e-5; pérdida de 3,587 a 2,540 en 32 min 02 s.
- **Pulido de persona**: 1.000 respuestas concisas de `smol-smoltalk` junto con saludos y ejemplos de identidad sobremuestreados (2.080 filas). 3 épocas (384 pasos), LR pico 3e-5; pérdida de 1,919 a 1,009 en 1 min 32 s.

No se reporta RLHF ni DPO; el ajuste de estilo se realizó mediante SFT y sobremuestreo de datos.

## Capacidades
- Generación de texto autoregresiva en inglés con hasta 512 tokens de contexto.
- Conversación multiturno en formato ChatML con soporte de rol `system`, `user` y `assistant`.
- Respuestas cortas y concisas obtenidas tras la fase de pulido de persona.
- Exportación a GGUF y ejecución en Ollama y llama.cpp.
- Compatible con la librería Transformers y con Text Generation Inference (etiqueta `text-generation-inference` en los metadatos del Hub).
- No dispone de tool calling nativo, modo de razonamiento extendido, capacidades multimodales (visión o audio) ni agentes multi-paso.

## Casos de uso
- **Aprendizaje del pipeline completo de LLM**: permite reproducir tokenización, pre-entrenamiento, SFT con enmascaramiento de pérdida y conversión a GGUF en una sola GPU de consumo, con métricas de pérdida y duración documentadas.
- **Pruebas de integración con Ollama**: el GGUF FP16 (42,6 MB) se descarga y ejecuta con `ollama run hf.co/Rithaji-AI/kestren-mini-21m:f16`, útil para validar flujos de despliegue local sin depender de modelos de varios GB.
- **Prototipado de formato ChatML**: sirve como conejillo de indias para verificar prompts de sistema y plantillas de conversación en pipelines que luego escalarán a modelos mayores.
- **Investigación sobre datos y tokenizadores**: el tokenizador BPE de 8.192 tokens y los scripts de streaming de `fineweb-edu` son reutilizables en estudios de compresión de vocabulario y empaquetado de secuencias.
- **Benchmarking mínimo de herramientas**: permite medir latencia y consumo de VRAM de motores como llama.cpp o TGI en un modelo de 21 M de parámetros antes de pasar a modelos de miles de millones.
- **Generación de respuestas cortas de dominio acotado**: con prompts de sistema bien definidos y tareas de una sola frase, puede usarse para saludos, plantillas fijas o pruebas de UX conversacional, siempre con supervisión humana.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. Los únicos números de rendimiento reportados por el autor son las pérdidas de entrenamiento por fase (8,175 -> 3,927 en pre-entrenamiento; 3,587 -> 2,540 en SFT; 1,919 -> 1,009 en pulido de persona) y los tiempos de ejecución en la RTX 3050 (51 min 34 s, 32 min 02 s y 1 min 32 s respectivamente).

## Requisitos de hardware
- **VRAM en inferencia**: los pesos FP32 ocupan ~85,2 MB; el GGUF FP16, 42,6 MB. Con caché KV y activaciones para 512 tokens, la huella total cabe holgadamente por debajo de 1 GB.
- **GPU recomendadas**: cualquier GPU con 1 GB o más de VRAM es suficiente; el autor entrenó en una RTX 3050 de portátil con 6 GB, que excede ampliamente lo necesario para inferencia.
- **GPU de consumo**: sí, entra en prácticamente cualquier GPU de consumo actual (GTX 1650, RTX 3050, RTX 4060, RTX 4090) e incluso en CPU.
- **Opciones de despliegue**: Ollama (vía `ollama run hf.co/Rithaji-AI/kestren-mini-21m:f16`), llama.cpp con el GGUF FP16, Transformers (`text-generation`), Text Generation Inference y endpoints compatibles con la API de Hugging Face.
- **Latencia y throughput**: no se han publicado mediciones de latencia ni de tokens por segundo en inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kestren Mini 21M | 21,31 M | 512 | Llama (GQA, RoPE, SwiGLU) | Apache 2.0 | Hugging Face, GGUF, Ollama |
| SmolLM2-135M | ~135 M | no disponible en la informacion de esta ficha | Transformer causal | Apache 2.0 | Hugging Face, GGUF, Ollama |
| Qwen2.5-0.5B | ~494 M | no disponible en la informacion de esta ficha | Transformer causal | Apache 2.0 | Hugging Face, GGUF, Ollama |
| TinyLlama-1.1B | ~1.100 M | no disponible en la informacion de esta ficha | Llama | Apache 2.0 | Hugging Face, GGUF, Ollama |

No se dispone de datos comparativos de benchmarks entre estos modelos en la información proporcionada. A nivel estructural, Kestren Mini 21M es aproximadamente 6,3 veces menor que SmolLM2-135M y más de 20 veces menor que TinyLlama-1.1B, con una ventana de contexto sensiblemente inferior (512 frente a contextos mayores en los modelos citados, cuyos valores exactos no están confirmados aquí). La ventaja de Kestren Mini 21M es su tamaño mínimo y su licencia permisiva Apache 2.0.

## Limitaciones y advertencias
- **Alucinación elevada**: con solo ~81,9 M tokens de pre-entrenamiento y 21 M de parámetros, el modelo no tiene cobertura factual suficiente; cualquier afirmación sobre hechos verificables debe tratarse como no fiable.
- **Idioma**: entrenado y documentado únicamente en inglés; no hay garantía de comportamiento coherente en castellano u otros idiomas.
- **Contexto muy corto**: 512 tokens impiden conversaciones largas, documentos extensos o cadenas de razonamiento con muchos pasos.
- **Sin datos de evaluación**: los resultados de benchmarks y de calidad fuera de dominio no están disponibles, por lo que no puede asumirse un nivel de rendimiento concreto.
- **Sesgos**: los datos de `fineweb-edu` y `smol-smoltalk` pueden introducir sesgos de género, culturales y de estilo; no se documenta ningún proceso de mitigación.
- **Licencia**: Apache 2.0 permite uso comercial con atribución y cláusula de patentes, pero el modelo es experimental y no debería desplegarse en producción para atención al cliente o toma de decisiones sin filtros y supervisión humana.
- **Formato de prompt**: la calidad depende del respeto estricto de la plantilla ChatML con `im_start` e `im_end`; plantillas alternativas o texto plano degradan las respuestas.
- **Caveat de reproducibilidad**: la model card cita las pérdidas de entrenamiento, pero no se publican hiperparámetros completos ni scripts; reproducir exactamente los resultados puede no ser directo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Rithaji-AI/kestren-mini-21m
- Dataset de pre-entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset de SFT: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Repositorio de llama.cpp (conversión a GGUF, citado en la model card): https://github.com/ggerganov/llama.cpp
- Ollama (despliegue local citado en la model card): https://ollama.com
- Librería Transformers: https://github.com/huggingface/transformers
