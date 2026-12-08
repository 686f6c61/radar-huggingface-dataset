# Outlier-Ai/Outlier-Lite-7B-GGUF

## Resumen

Outlier-Lite-7B-GGUF es una cuantización en formato GGUF del modelo Qwen2.5-7B-Instruct, publicada por Outlier-Ai bajo licencia Apache 2.0. Se trata de un transformer decoder-only de 7.615.616.512 parámetros (aproximadamente 7,6 mil millones) orientado a generación de texto conversacional e instrucciones, distribuido en variantes de 4, 5 y 8 bits para ejecución local en CPU, GPU de consumo y dispositivos edge mediante llama.cpp, Ollama, LM Studio o Jan. El modelo base, Qwen2.5-7B-Instruct, es conocido por su soporte nativo de function calling, su ventana de contexto de 32.768 tokens (ampliable) y su cobertura multilingüe en 15 idiomas.

La relevancia de esta ficha es limitada por su propio estado: la model card del autor lo describe explícitamente como un "research checkpoint" que precede a la línea v1.8 de Outlier y que ha sido "superseded" (reemplazado) por otros modelos de la misma familia. No se distribuye en la aplicación Outlier y el autor recomienda acudir a sus tiers actuales (Nano 4B, Lite 9B, Core 27B, Vision 35B-A3B) para uso en producción. Por tanto, debe evaluarse como artefacto de reproducibilidad histórica, no como descarga recomendada.

Aun así, conserva interés práctico: al ser una cuantización GGUF de Qwen2.5-7B-Instruct, hereda las capacidades del original (razonamiento, código, matemáticas, tool calling, multilingüismo) y ofrece un camino sencillo para inferencia offline en hardware modesto. La información disponible sobre detalles de cuantización concretos, benchmarks propios y composición del dataset de entrenamiento es escasa o inexistente en la documentación proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-7B-Instruct) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card de esta cuantización; el modelo base Qwen2.5-7B-Instruct soporta 32.768 tokens nativos (dato del modelo base, no confirmado en esta ficha) |
| Tipos de cuantizacion | 4-bit, 5-bit y 8-bit (según tags del repo); variantes GGUF concretas no detalladas |
| Idiomas soportados | en, zh, fr, es, pt, de, it, ru, ja, ko, ar, vi, th, nl, pl (15 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); repo de 10,1 GB con múltiples cuantizaciones |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-7B-Instruct: un transformer decoder-only con atención por ventanas deslizantes, RoPE, normalización RMSNorm y sesgos QKV, entrenado por Alibaba Qwen. Esta publicación no aporta información sobre el proceso de entrenamiento del modelo base (número de tokens, composición del dataset, fases de SFT/RLHF/DPO); la model card solo indica que se trata de una cuantización del original y que puede contener "adaptadores, overlays o variantes de cuantización experimentales que no llegaron al producto final". No se documentan innovaciones técnicas propias de Outlier-Ai más allá de la conversión a GGUF y la preservación de los términos de licencia originales.

El autor califica el artefacto como "research / preview" y advierte que las afirmaciones técnicas de revisiones anteriores de la tarjeta deben considerarse provisionales. No se especifica la herramienta de cuantización empleada (por ejemplo, llama.cpp `quantize`), ni los parámetros exactos (Q4_K_M, Q5_K_M, Q8_0, etc.), ni si se aplicaron calibraciones específicas. Tampoco se indica si se realizó algún tipo de fine-tuning adicional sobre el modelo base; todo apunta a una conversión directa.

## Capacidades

- Generación de texto conversacional multi-turno e instrucciones, heredadas de Qwen2.5-7B-Instruct.
- Razonamiento y matemáticas a nivel de modelo de 7B (sin cifras verificadas en esta ficha).
- Generación de código y soporte de function calling / tool calling (tag `function-calling` en el repo).
- Capacidades multilingües en 15 idiomas: inglés, chino, francés, español, portugués, alemán, italiano, ruso, japonés, coreano, árabe, vietnamita, tailandés, neerlandés y polaco.
- Ejecución local offline en CPU, GPU de consumo y dispositivos edge (tags `on-device`, `cpu`, `edge-ai`, `offline`).
- Compatibilidad con endpoints (tag `endpoints_compatible`) y con runners de GGUF: llama.cpp, Ollama, LM Studio, Jan.
- No se documentan capacidades de visión, audio ni modo "thinking" explícito en esta publicación.

## Casos de uso

- Asistente de escritorio offline: desplegar la cuantización de 4 bits con Ollama o LM Studio en un portátil para conversaciones privadas sin conexión, aprovechando que el modelo no requiere enviar datos a la nube.
- Automatización de atención al cliente en entornos air-gapped: usar la variante de 8 bits en un servidor interno con llama.cpp para gestionar conversaciones multi-turno en español, francés o alemán sin dependencia de APIs externas.
- Generación de código en pipelines locales: integrar el modelo vía function calling en un flujo de CI/CD interno para autocompletar o revisar parches, siempre que la latencia aceptable sea moderada (7B en CPU).
- Procesamiento de documentos multilingües: resumir y extraer información de textos en los 15 idiomas soportados en un equipo de sobremesa con GPU de consumo.
- Prototipado de agentes: emplear la variante de 4 bits como modelo de razonamiento barato en bucles de agente de varios pasos durante fases de desarrollo, antes de migrar a un modelo mayor.
- Educación e investigación reproducible: usar el checkpoint como referencia histórica para comparar cuantizaciones GGUF de Qwen2.5-7B-Instruct en experimentos de evaluación local.
- Edge AI en dispositivos con poca VRAM: ejecutar la variante de 4 bits en una GPU de 8 GB o en CPU con RAM suficiente para tareas de clasificación, extracción y chat ligero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas propias de esta cuantización y remite a la web del autor para benchmarks verificados, sin proporcionar cifras en el repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4-5 GB para la variante de 4 bits, 5-6 GB para 5 bits y 8-9 GB para 8 bits (estimación basada en el tamaño de pesos de un modelo de 7,6B; no confirmada por el autor).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para las variantes de 4 y 5 bits; A100 o H100 no son necesarias para este tamaño, pero permitirían mayor throughput en 8 bits.
- Cabe en GPU de consumo: sí, la variante de 4 bits en GPUs de 8 GB o más; la de 8 bits requiere 10-12 GB de VRAM para dejar margen al contexto.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan y cualquier runtime compatible con GGUF; también servidores con endpoints compatibles según el tag del repo.
- Latencia y throughput estimados: no disponibles. En CPU, un 7B en 4 bits suele situarse en el orden de decenas de tokens por segundo en hardware moderno, pero no hay cifras publicadas para esta cuantización concreta.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Outlier-Lite-7B-GGUF (esta ficha) | 7,6B | no disponible (base: 32.768) | Apache 2.0 | GGUF | Checkpoint de investigación reemplazado por el autor |
| Qwen2.5-7B-Instruct (original) | 7,6B | 32.768 tokens | Apache 2.0 | safetensors | Modelo base oficial, referencia para comparar cuantizaciones |
| Outlier-Lite-9B-MLX-4bit | no disponible | no disponible | no disponible | MLX 4-bit | Tier actual de Outlier para Mac, recomendado por el autor |
| Llama 3.1 8B Instruct | 8B | 128.000 tokens | Llama 3.1 Community License | safetensors, GGUF | Alternativa popular de tamaño similar con contexto mayor y licencia más restrictiva |

## Limitaciones y advertencias

- Modelo declarado como "superseded" y "research checkpoint": el propio autor no lo recomienda para producción y remite a sus tiers actuales.
- No se distribuye en la aplicación Outlier y puede contener adaptadores o variantes experimentales no validadas.
- No hay benchmarks publicados para esta cuantización; el rendimiento real puede diferir del modelo base.
- Riesgo de alucinación inherente a un modelo de 7B, especialmente en tareas de razonamiento complejo o datos factuales.
- La cuantización a 4 bits puede degradar ligeramente la calidad respecto al original en tareas sensibles (matemáticas, código, instrucciones largas).
- La longitud de contexto efectiva de esta variante GGUF no está documentada; debe verificarse en el runtime antes de usarla con prompts largos.
- Licencia Apache 2.0 permisiva para uso comercial, pero el autor advierte que se preservan los términos originales y que las afirmaciones técnicas previas son provisionales.
- Cobertura multilingüe heredada del modelo base; la calidad en idiomas distintos del inglés y el chino puede ser desigual.
- Sin garantías de soporte ni mantenimiento por parte de Outlier-Ai para este repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Outlier-Ai/Outlier-Lite-7B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Sitio del autor (tiers actuales): https://outlier.host/
- Outlier Nano 4B (tier actual de entrada): https://huggingface.co/Outlier-Ai/Outlier-Nano-4B-MLX-4bit
- Outlier Lite 9B: https://huggingface.co/Outlier-Ai/Outlier-Lite-9B-MLX-4bit
- Outlier Core 27B: https://huggingface.co/Outlier-Ai/Outlier-Core-27B-MLX-4bit
- Outlier Quick 26B: https://huggingface.co/Outlier-Ai/Outlier-Quick-26B-MLX-4bit
- Outlier Vision 35B-A3B: https://huggingface.co/Outlier-Ai/Outlier-Vision-35B-A3B-MLX-4bit
- DeepSeek-R1-Distill-Qwen-7B (MLX 4-bit): https://huggingface.co/Outlier-Ai/DeepSeek-R1-Distill-Qwen-7B-MLX-4bit
- Qwen3-Coder-30B-A3B (MLX 4-bit): https://huggingface.co/Outlier-Ai/Qwen3-Coder-30B-A3B-Instruct-MLX-4bit
