# seudonym/Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit

## Resumen

Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit es un repack cuantizado en formato MLX de 4 bits del checkpoint oficial `meta-models/Muse-Glimmer-1.5-30B-INT4` de Meta, publicado por el usuario seudonym. El modelo base es un transformer denso causal de 29,6B parámetros con 52 capas que incorpora un codificador de percepción visual ViT-G/14 de ~1,8B parámetros, lo que le permite procesar entradas de imagen y texto (pipeline `image-text-to-text`).

La particularidad de este repack es que preserva de forma bit-exacta los códigos de cuantización `uint4` entrenados por Meta mediante Quantization-Aware Distillation (QAD), evitando la degradación de perplejidad del +3,1 % al +3,7 % que introduce una re-cuantización PTQ ingenua. Para ello, el script `convert_glimmer15_mlx.py` realiza un reempaquetado algebraico desde el formato `fractional_q4` con `group_size=256` de Meta hacia el formato afín nativo de MLX con `group_size=64`, lo que desbloquea los kernels Q4 de prefill del Neural Accelerator (NAX) de Apple M5 y la poda `DraftVocabulary` de DFlash-2 en oMLX 0.8.7+.

El resultado ocupa 17,40 GB (16,21 GiB) en cuatro shards safetensors y está pensado para ejecutarse en Apple Silicon con `mlx-vlm` u oMLX, con una ventana de contexto de hasta 1M+ tokens y un borrador especulativo DFlash-2 opcional de 1,87 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso causal (52 capas, hidden_size=6656, intermediate_size=19968, SwiGLU, gated attention, 32 cabezas Q / 2 KV, head_dim=128) + ViT-G/14 Perception Encoder (50 capas) |
| Parametros totales | 29,6B (lenguaje) + ~1,8B (vision) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 1M+ tokens (max_position_embeddings: 1048576); atención híbrida 3:1 con 39 capas locales de ventana deslizante 2048 y 13 capas globales |
| Tipos de cuantizacion | 4-bit afín MLX (gs=64) en el LM; 4-bit (gs=32) y 8-bit (gs=32) en capas del vision tower; capas sin cuantizar en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 4 shards, 17,38 GB, 2872 tensores) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso causal de 29,6B parámetros con 52 capas, `hidden_size=6656`, `intermediate_size=19968`, activación SwiGLU, atención con compuertas (gated attention) y configuración GQA de 32 cabezas de consulta frente a 2 de clave/valor con `head_dim=128`. La atención sigue un patrón híbrido 3:1: 39 capas locales con ventana deslizante de 2048 tokens y 13 capas globales de atención completa, con RoPE θ=500.000 aplicado solo en las capas locales. El vocabulario es de 202.048 tokens. El componente visual es un Perception Encoder ViT-G/14 de ~1,8B parámetros y 50 capas (referencia arXiv:2504.13181).

El checkpoint original de Meta fue entrenado con Quantization-Aware Distillation (QAD) en formato `fractional_q4` con `group_size=256`, según la fórmula w = (q + offset) · scale con q en {0,…,15}. Este repack no re-cuantiza desde BF16: reinterpreta los nibbles `uint8` empaquetados de Meta directamente como palabras `uint32` de MLX (sin alterar ningún código de 4 bits), replica cada scale y bias fraccional de `gs=256` sobre 4 sub-bloques consecutivos de `gs=64`, y convierte scales y biases de FP16 a BF16 (redondeo medio relativo ~0,5 %, 1 ULP de BF16, error RMS relativo verificado < 1 %). En el vision tower se preservan los códigos `int4_affine` (gs=32) de Meta y los `int8` simétricos se desplazan sin pérdida con +128. Las 718 tensores restantes (RMSNorms, compuertas de atención, adaptador y proyección de visión, patch embedder, normas) se copian en BF16 sin re-cuantizar. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en modalidad conversacional multi-turno.
- Comprensión de imagen y texto combinados (pipeline `image-text-to-text` mediante Perception Encoder ViT-G/14).
- Soporte de tool calling / function calling, según las etiquetas del repositorio.
- Decodificación especulativa mediante el borrador DFlash-2 emparejado (1,87 GB / 1,74 GiB), con poda `DraftVocabulary` en oMLX 0.8.7+.
- Contexto largo de hasta 1M+ tokens gracias a la atención híbrida 3:1 con ventana local de 2048 y capas globales.
- Ejecución optimizada en Apple Silicon con kernels Q4 `gs=64` del Neural Accelerator (NAX) de Apple M5 y `quantized_matmul` nativo en BF16.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente visual conversacional en local: el modelo acepta imágenes y texto y mantiene conversaciones multi-turno con hasta 1M+ tokens de contexto, adecuado para análisis de documentos extensos con figuras o capturas de pantalla en un Mac con Apple Silicon.
- Automatización de atención al cliente con soporte de imágenes: puede gestionar hilos largos de conversación e interpretar capturas o fotos enviadas por el usuario gracias al Perception Encoder y a la ventana de contexto extendida.
- Generación y revisión de código con tool calling: las etiquetas del repositorio indican soporte de llamadas a funciones, lo que permite integrarlo en flujos de agentes que consultan herramientas externas o ejecutan pasos encadenados.
- Procesamiento de documentos técnicos con contexto largo: la combinación de 1M+ tokens y atención híbrida permite resumir o responder preguntas sobre manuales, papers o informes extensos sin truncar el contenido.
- Inferencia especulativa de baja latencia en Apple M5: el emparejamiento con el borrador DFlash-2 y los kernels NAX `gs=64` reducen la latencia de prefill y decodificación en equipos con Neural Accelerator.
- Despliegue local con privacidad de datos: al ejecutarse con `mlx-vlm` u oMLX sobre Apple Silicon, permite procesar información sensible sin enviar datos a servicios en la nube.
- Evaluación e investigación de cuantización: el script `convert_glimmer15_mlx.py` incluido permite auditar y reproducir la conversión desde los checkpoints de Meta, útil para estudiar el impacto de QAD frente a PTQ.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de fidelidad de la conversión: degradación de perplejidad evitada del +3,1 % al +3,7 % respecto a una re-cuantización PTQ ingenua, error RMS relativo verificado < 1 % en scales y biases, y ~0,5 % de redondeo medio relativo al pasar scales de FP16 a BF16.

## Requisitos de hardware

- Peso objetivo: 17,40 GB (16,21 GiB) en cuatro shards safetensors; con el borrador DFlash-2 (1,87 GB / 1,74 GiB) el total combinado es de 19,28 GB (~17,95 GiB).
- Caché KV: ~1,74 GB a 128K de contexto en BF16 completo.
- Plataforma objetivo: Apple Silicon con `mlx-vlm` u oMLX 0.8.7+ y `mlx 0.32.5+`; los kernels Q4 `gs=64` del Neural Accelerator requieren Apple M5.
- VRAM/unified memory estimada: no disponible de forma explícita; por el tamaño de pesos y caché KV, se necesita un equipo con al menos ~20 GB de memoria unificada para pesos más borrador, más margen para activaciones y contexto.
- GPU recomendadas: no disponible para GPUs NVIDIA/AMD; el formato MLX está orientado a Apple Silicon.
- Opciones de despliegue: `mlx-vlm`, oMLX 0.8.7+, y el borrador DFlash-2 para decodificación especulativa. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / plataforma | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit (este) | 29,6B + ~1,8B vision | 1M+ tokens | MLX 4-bit, Apple Silicon | Apache 2.0 | Repack QAD bit-exacto con kernels NAX M5 y DFlash-2 |
| meta-models/Muse-Glimmer-1.5-30B-INT4 | 29,6B + ~1,8B vision | 1M+ tokens | Checkpoint original de Meta, `fractional_q4` gs=256 | No disponible en la información | Fuente del repack; no optimizado para MLX |
| meta-models/Muse-Glimmer-1.5-30B | 29,6B + ~1,8B vision | 1M+ tokens | BF16 sin cuantizar | No disponible en la información | Modelo base completo, mayor huella de memoria |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se documenta; como modelo generativo de 30B, debe asumirse riesgo estándar en producción.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingüe.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el checkpoint INT4 de Meta se listan sin licencia explícita en la información disponible, por lo que conviene verificar los términos upstream antes de desplegar.
- El repack está orientado exclusivamente a Apple Silicon (MLX); no es directamente utilizable en vLLM, llama.cpp ni GPUs NVIDIA sin conversión adicional.
- Los kernels NAX `gs=64` y la poda `DraftVocabulary` requieren Apple M5 y oMLX 0.8.7+ / `mlx 0.32.5+`; en hardware anterior se pierde parte de la optimización.
- La conversión de scales y biases de FP16 a BF16 introduce ~0,5 % de redondeo medio relativo (1 ULP de BF16), aunque el error RMS relativo verificado es < 1 %.
- El modelo no tiene descargas ni likes registrados en el momento de la ficha (0/0), lo que indica que es un repack reciente sin validación comunitaria extensa.
- El recuento de parámetros no está verificado por la plataforma; el tamaño de pesos y la VRAM no deben inferirse únicamente del alcance del recuento.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit
- Borrador DFlash-2 emparejado: https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit
- Checkpoint base INT4 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Checkpoint base BF16 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Paper del Perception Encoder: https://arxiv.org/abs/2504.13181
- Paper de referencia sobre cuantización KV: https://arxiv.org/abs/2609.19969
- Script de conversión incluido en el repositorio: `convert_glimmer15_mlx.py`
