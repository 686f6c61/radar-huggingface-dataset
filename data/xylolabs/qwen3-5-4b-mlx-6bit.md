# Xylolabs/Qwen3.5-4B-MLX-6bit

## Resumen

Qwen3.5-4B-MLX-6bit es una cuantizacion en formato MLX affine de 6 bits del modelo Qwen/Qwen3.5-4B, publicada por Xylolabs para su ejecucion eficiente en Apple Silicon. El modelo base, desarrollado por el equipo Qwen de Alibaba, es un modelo de lenguaje causal de 4B parametros con arquitectura hibrida que combina Gated DeltaNet (atencion lineal) y Gated Attention clasica, junto con un encoder de vision, lo que lo convierte en un modelo vision-lenguaje unificado.

La relevancia de esta ficha concreta reside en la cuantizacion: Xylolabs aplica una tecnica de cuantizacion post-entrenamiento basada en Full-Hessian 2-pass OBS con reconstruccion por bloques, logrando 6.80 bits por peso y un tamano de 3.577 GB. Frente a una cuantizacion RTN convencional, el autor reporta una divergencia KL de 0.002671 en WikiText-2 y un 97.22 % de acuerdo top-1 con el modelo BF16 de referencia, lo que indica una degradacion muy contenida para un modelo de este tamano.

El modelo base soporta 262.144 tokens de contexto nativo, extensible hasta 1.010.000, y cubre 201 idiomas y dialectos. Esta version cuantizada mantiene la licencia Apache 2.0 y esta pensada para inferencia local en equipos Mac con chip Apple Silicon mediante la libreria mlx-lm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido con Gated DeltaNet (atencion lineal) y Gated Attention, mas encoder de vision |
| Parametros totales | 4.205.751.296 (4B) |
| Parametros activos | no disponible (no se especifica si el FFN es MoE disperso en esta variante) |
| Longitud de contexto | 262.144 tokens nativo; extensible hasta 1.010.000 |
| Tipos de cuantizacion | MLX affine de 6 bits (6.80 bpw) con group size 64; embeddings y LM head en 8 bits; RMSNorms en BF16 |
| Idiomas soportados | 201 idiomas y dialectos (segun model card del modelo base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), un unico archivo model.safetensors |
| Dimension oculta | 2560 |
| Numero de capas | 32 (layout 8 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN))) |
| Dimension FFN intermedia | 9216 |
| Vocabulario | 248.320 tokens (padded, embeddings atados a la salida) |
| Tamano del repo | 3.6 GB (pesos cuantizados: 3.577 GB) |
| Libreria | mlx / mlx-lm |
| Hardware objetivo | Apple Silicon |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B emplea una arquitectura hibrida poco convencional: 32 capas organizadas en 8 bloques, cada uno con tres subcapas de Gated DeltaNet seguidas de una subcapa de Gated Attention. La Gated DeltaNet usa 32 cabezas de atencion lineal para V y 16 para QK con dimension de cabeza 128, mientras que la Gated Attention clasica usa 16 cabezas para Q y 4 para KV con dimension de cabeza 256 y RoPE de dimension 64. Esta combinacion busca alto throughput y baja latencia en inferencia larga, reduciendo el coste cuadratico de la atencion en la mayor parte de las capas.

Segun la model card del modelo base, Qwen3.5 se entrena con fusion temprana sobre tokens multimodales (texto e imagen), alcanzando paridad cross-generacional con Qwen3 y superando a Qwen3-VL en razonamiento, codigo, agentes y comprension visual. El entrenamiento incluye pre-entrenamiento y post-entrenamiento con RL escalado en entornos de millones de agentes, y el modelo incorpora MTP (multi-token prediction) entrenado con multiples pasos. No se especifica en la informacion disponible el numero exacto de tokens de entrenamiento ni la composicion del dataset.

La cuantizacion de Xylolabs aplica Full-Hessian 2-pass OBS (Optimal Brain Surgeon) con reconstruccion por bloques sobre las proyecciones de atencion, recurrencia y MLP en 6 bits con group size 64, manteniendo embeddings y LM head en 8 bits y las RMSNorms en BF16. Esta asignacion mixta de precision busca preservar la calidad en las capas mas sensibles al error de cuantizacion.

## Capacidades

- Generacion de texto y conversacion multi-turno en 201 idiomas y dialectos.
- Razonamiento, codigo y matematicas, con paridad reportada frente a Qwen3 en estos dominios.
- Comprension visual: el modelo base integra un encoder de vision con fusion temprana de tokens multimodales.
- Soporte de agentes y razonamiento multi-paso, reforzado mediante RL en entornos de agentes a gran escala.
- Capacidad de tool calling / function calling heredada del modelo base (no se detalla en la informacion disponible el formato exacto).
- Multi-token prediction (MTP) entrenado con multiples pasos.
- Contexto largo de hasta 262.144 tokens nativo, extensible a 1.010.000.
- Modo thinking: la model card del modelo base menciona etiquetas think para razonamiento explicito (no confirmado en esta variante cuantizada).

## Casos de uso

- Asistente local en Mac: ejecucion de un modelo de 4B en 6 bits (3.577 GB) directamente en Apple Silicon con mlx-lm, adecuado para asistentes personales sin conexion y con privacidad de datos.
- Analisis de documentos largos: con 262.144 tokens de contexto nativo, el modelo puede resumir o extraer informacion de contratos, informes o codebases completos en una sola pasada.
- Generacion y revision de codigo: el modelo base reporta paridad con Qwen3 en codigo; puede integrarse en editores o pipelines locales para autocompletado y refactorizacion.
- Procesamiento multimodal en local: al conservar el encoder de vision del modelo base, permite describir imagenes, extraer texto de capturas o responder preguntas sobre graficos en equipos Mac.
- Atencion al cliente multilingue: los 201 idiomas y dialectos soportados permiten desplegar un unico modelo para conversaciones multi-turno en mercados diversos.
- Agentes automatizados: el soporte de razonamiento multi-paso y tool calling permite construir flujos de automatizacion (consulta de APIs, navegacion, extraccion de datos) que corren en local.
- Prototipado e investigacion: el equilibrio entre tamano (3.577 GB) y calidad (97.22 % top-1 frente a BF16) lo hace util para experimentar con tecnicas de cuantizacion y evaluar el impacto de la precision en tareas concretas.

## Benchmarks y rendimiento

Los unicos datos disponibles son las metricas de fidelidad de la cuantizacion frente al modelo BF16 de referencia (step=1024). No se han publicado en la informacion disponible resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) para esta variante cuantizada.

| Quant | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---|
| Xylolabs MLX 8-bit | 4.470 | 0.001834 | 97.71 | 0.000964 | 98.19 | no disponible |
| Xylolabs MLX 6-bit | 3.577 | 0.002671 | 97.22 | 0.002062 | 97.76 | 6/7 |
| Xylolabs MLX 4-bit | 2.416 | 0.036317 | 89.99 | 0.041188 | 90.05 | no disponible |
| Xylolabs MLX 3-bit | 2.248 | 0.095749 | 85.72 | 0.097673 | 85.25 | 6/7 |

La comparativa completa con rivales de la comunidad y baselines RTN esta en el archivo BENCHMARKS.md del repositorio.

## Requisitos de hardware

- VRAM/unified memory estimada: 3.577 GB de pesos en 6 bits, mas overhead de contexto KV; con 262.144 tokens de contexto el consumo de KV crece de forma significativa, por lo que conviene limitar la ventana en equipos con 16 GB.
- GPU recomendadas: Apple Silicon (series M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX. No es compatible de forma nativa con CUDA; para GPU NVIDIA habria que recurrir a otras cuantizaciones del modelo base.
- Cabe en consumer GPU: si, en cualquier Mac con al menos 8-16 GB de memoria unificada; para contexto largo se recomienda 32 GB o mas.
- Opciones de despliegue: mlx-lm (libreria oficial de MLX); no se indica soporte para vLLM, llama.cpp, Ollama o TGI en esta variante concreta.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-4B-MLX-6bit | 4B | 262.144 (ext. 1.010.000) | MLX 6-bit | Apache 2.0 | Cuantizacion OBS con 97.22 % top-1 frente a BF16 |
| Xylolabs/Qwen3.5-4B-MLX-8bit | 4B | 262.144 (ext. 1.010.000) | MLX 8-bit | Apache 2.0 | Mayor fidelidad (97.71 % top-1) pero 4.470 GB |
| Xylolabs/Qwen3.5-4B-MLX-4bit | 4B | 262.144 (ext. 1.010.000) | MLX 4-bit | Apache 2.0 | 2.416 GB pero caida notable (89.99 % top-1) |
| Qwen/Qwen3.5-4B (BF16) | 4B | 262.144 (ext. 1.010.000) | safetensors | Apache 2.0 | Referencia sin cuantizar; requiere mas memoria |

No se dispone en la informacion proporcionada de comparativas con modelos de otros fabricantes del mismo tamano.

## Limitaciones y advertencias

- La cuantizacion a 6 bits introduce una divergencia respecto al BF16 (KL 0.002671 en WikiText-2); en tareas sensibles a la precision exacta (matematicas complejas, codigo de produccion) conviene validar los resultados.
- El "answer check" de 6/7 en la tabla de benchmarks sugiere que al menos una respuesta de las evaluadas difiere del modelo de referencia; no se detalla cual.
- El modelo base puede presentar sesgos derivados de los datos de entrenamiento; no se documentan en la informacion disponible sesgos especificos.
- Riesgo de alucinacion inherente a los modelos de lenguaje de 4B; la cuantizacion puede amplificarlo en contextos largos.
- Aunque la model card del modelo base declara 201 idiomas, no se aportan metricas por idioma para esta variante; el rendimiento en idiomas minoritarios puede ser inferior.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la model card del modelo base para condiciones adicionales.
- Limitacion de plataforma: los pesos MLX estan pensados para Apple Silicon; no son directamente utilizables en CUDA sin conversion.
- El contexto de 262.144 tokens exige memoria KV considerable; en equipos con poca memoria unificada puede provocar swapping o errores de asignacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-4bit
- Variante 3-bit: https://huggingface.co/Xylolabs/Qwen3.5-4B-MLX-3bit
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Repositorio de la herramienta de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
