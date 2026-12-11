# Xylolabs/Qwen2.5-7B-Instruct-Tensix-BFP4-MLP

## Resumen

Qwen2.5-7B-Instruct-Tensix-BFP4-MLP es una versión cuantizada del modelo Qwen2.5-7B-Instruct de Alibaba Qwen, adaptada por Xylolabs para ejecutarse en aceleradores Tenstorrent Tensix mediante el stack tt-metal/ttnn/tt-forge. El modelo conserva la arquitectura y los pesos del original, pero aplica cuantización de bloque en coma flotante (block floating point, BFP) sobre las capas MLP en formato bfloat4_b, mientras que la atención se mantiene en bfloat8_b y el resto de tensores en bf16. El resultado es un checkpoint de aproximadamente 6,26 GB empaquetado, frente a los cerca de 15 GB que ocuparía el modelo en bf16.

La relevancia de esta ficha es doble. Por un lado, demuestra la viabilidad de ejecutar un modelo de 7.600 millones de parámetros en hardware NPU no convencional (Tenstorrent) con pérdida de calidad controlada: la divergencia KL media respecto a bf16 es de 0,0470 sobre 16.104 posiciones de texto en inglés y coreano. Por otro, sirve como referencia práctica para quienes quieran desplegar LLMs en aceleradores Tensix evitando GPUs, con licencia Apache 2.0 y pesos en safetensors compatibles con transformers y con el runtime ttnn.

El modelo hereda del base Qwen2.5-7B-Instruct sus capacidades de generación de texto, razonamiento, código y matemáticas, así como su ventana de contexto de 32.768 tokens (ampliable a 131.072 en el original). No obstante, esta variante está pensada para inferencia en inglés y con el stack de Tenstorrent, no como sustituto generalista del modelo original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), cuantización block floating point (BFP) en MLP (bfloat4_b) y atención (bfloat8_b) |
| Parámetros totales | 7.615.616.512 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del base Qwen2.5-7B-Instruct) |
| Tipos de cuantización | bfloat4_b (MLP), bfloat8_b (atención), bf16 (resto); carpetas bfp4/, bfp4-packed/, bfp8/, bfp8-packed/ |
| Idiomas soportados | en (declarado en la model card); el base soporta multilingüe, pero esta variante no lo declara |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (incluye variantes empaquetadas como tiles Tensix) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-7B-Instruct: un transformer decoder-only con atención de múltiples cabezas con RoPE, normalización RMSNorm y capas MLP con activación SwiGLU. Sobre esa base, Xylolabs aplica una cuantización post-entrenamiento de tipo block floating point: cada bloque de valores comparte un exponente y almacena mantisas de 4 u 8 bits. En la variante BFP4, las matrices MLP usan bfloat4_b y las de atención bfloat8_b; en BFP8, ambas usan bfloat8_b. El resto de tensores (embeddings, normas, cabezas) permanece en bf16.

No se detalla en la información disponible el proceso de calibración ni el dataset empleado para la cuantización, más allá de que la métrica KL se evalúa sobre WikiText-2 test y Wikipedia en coreano. Tampoco se especifica si hubo ajuste fino posterior a la cuantización (QAT) o si es puramente PTQ. La innovación técnica principal es el empaquetado en tiles Tensix (carpetas *-packed), que almacena los pesos directamente en el formato que espera el runtime ttnn, eliminando la conversión en tiempo de carga. El repositorio incluye scripts de empaquetado (pack_tensix.py) y verificación (verify_grid.py).

## Capacidades

- Generación de texto conversacional multi-turno, con plantilla de chat compatible con apply_chat_template de transformers.
- Razonamiento y resolución de problemas de matemáticas y lógica, heredados del base Qwen2.5-7B-Instruct.
- Generación de código en múltiples lenguajes, aunque la model card no detalla benchmarks específicos para esta variante cuantizada.
- Soporte de tool calling y function calling, según las capacidades del modelo base.
- Capacidades multilingües del base (incluido español), aunque la model card de esta variante solo declara inglés.
- Ejecución en aceleradores Tenstorrent Tensix mediante ttnn y tt-forge, además de inferencia estándar con transformers en GPU/CPU.
- Modo de razonamiento extendido no confirmado en esta variante; el base Qwen2.5-Instruct no incluye etiquetas think nativas.

## Casos de uso

- Despliegue en clústeres con NPUs Tenstorrent: el modelo está empaquetado en tiles Tensix y puede cargarse con tensix-runner o tt-transformers, lo que permite servir inferencia sin GPUs NVIDIA en entornos con hardware Tenstorrent.
- Prototipado de asistentes conversacionales en inglés: con 32.768 tokens de contexto y plantilla de chat, sirve para construir chatbots multi-turno con historial largo en aplicaciones de soporte interno.
- Evaluación de cuantización BFP en producción: la carpeta bfp4/ ofrece un punto de comparación directo con bfp8/ (KL 0,0470 frente a 0,00158) para decidir el equilibrio entre tamaño (6,26 GB frente a 9,11 GB) y fidelidad.
- Generación de código en pipelines de CI/CD: al heredar las capacidades del base, puede integrarse en herramientas de revisión automática o generación de tests, siempre que el entorno de ejecución soporte el formato cuantizado.
- Investigación en eficiencia de hardware: útil para estudiar el impacto de la cuantización de bloque en la calidad del modelo, con métricas KL publicadas y scripts de verificación reproducibles.
- Educación y demos en entornos con recursos limitados: el tamaño reducido (6,26 GB) permite cargar el modelo en una sola GPU consumer de 8-12 GB o en un nodo Tensix de gama baja.
- Fine-tuning ligero sobre la variante cuantizada: aunque no es el caso de uso principal, el formato safetensors y la licencia Apache 2.0 permiten adaptaciones posteriores, siempre que se respete la compatibilidad con el runtime.

## Benchmarks y rendimiento

La model card solo publica la divergencia KL media respecto a bf16 sobre 16.104 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

| Variante | Formatos | Tamaño empaquetado (GB) | KL media a BF16 |
|---|---|---|---|
| bfp4/ | MLP bfloat4_b; atención bfloat8_b; resto bf16 | 6,262 | 0,0470 |
| bfp4-packed/ | Igual que bfp4/, en tiles Tensix | 6,269 | 0,0470 |
| bfp8/ | Atención y MLP bfloat8_b; resto bf16 | 9,114 | 0,00158 |
| bfp8-packed/ | Igual que bfp8/, en tiles Tensix | 9,121 | 0,00158 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,3 GB en bfp4 y 9,1 GB en bfp8, más overhead de activaciones y KV cache (que crece con la longitud de contexto).
- GPU recomendadas: RTX 4090, RTX 3090, A100, H100 para la ruta transformers estándar; el modelo cabe en GPUs consumer de 8-12 GB en bfp4.
- Cabe en GPU consumer: sí, en bfp4 en tarjetas con 8 GB o más; en bfp8 se recomienda 12 GB o más.
- Opciones de despliegue: transformers con dtype bfloat16 y device_map auto; ttnn para Tensix; tt-transformers con tt-metal v0.81.1 y --use_hf_rope; tensix-runner 1cd8d64 o posterior para las carpetas *-packed.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-Tensix-BFP4-MLP (este) | 7,62 B | 32.768 | BFP4/BFP8 para Tensix | Apache 2.0 | Hugging Face, 194 descargas |
| Qwen/Qwen2.5-7B-Instruct | 7,62 B | 32.768 (hasta 131.072) | bf16 original | Apache 2.0 | Hugging Face, ampliamente usado |
| Variantes GGUF/AWQ de Qwen2.5-7B-Instruct | 7,62 B | 32.768 | 4-8 bits (GGUF, AWQ) | Apache 2.0 | Hugging Face, ecosistema amplio |
| Llama-3.1-8B-Instruct | 8,03 B | 131.072 | bf16, GGUF, AWQ | Llama 3.1 Community License | Hugging Face, muy extendido |

La comparativa se limita a modelos de tamaño y tarea similares; no se dispone de datos de rendimiento comparativo (MMLU, HumanEval) para esta variante cuantizada en la información proporcionada.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una divergencia KL media de 0,0470 frente a bf16, notablemente superior a la de BFP8 (0,00158); puede degradar tareas sensibles a precisión como matemáticas o código.
- La model card declara únicamente inglés como idioma soportado; el multilingüismo del base no está garantizado en esta variante.
- El modelo está optimizado para el stack Tenstorrent (tt-metal, ttnn, tt-forge); fuera de ese hardware, la ruta recomendada es transformers estándar, con posible pérdida de las ventajas de empaquetado.
- Riesgo de alucinación inherente al base Qwen2.5-7B-Instruct, no mitigado por la cuantización.
- Sesgos conocidos del modelo base (sesgos de género, culturales y de dominio) que se heredan sin cambios.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar la licencia del modelo base y de cualquier componente adicional.
- El repositorio ocupa 40,4 GB por incluir las cuatro variantes; conviene descargar solo la carpeta necesaria con el flag --include.
- No se han publicado benchmarks estándar para esta variante, por lo que la evaluación de calidad debe basarse en la métrica KL y en pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio de código tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Runtime tensix-runner: https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Paper de referencia (arXiv:2407.10671): https://arxiv.org/abs/2407.10671
- Benchmarks completos: BENCHMARKS.md en el repositorio del modelo
