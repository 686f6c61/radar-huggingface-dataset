# seudonym/Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit

## Resumen

Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit es un repack cuantizado en formato MLX de 4 bits del checkpoint oficial `meta-models/Muse-Glimmer-1.5-30B-INT4` de Meta, publicado por el usuario seudonym. Se trata de un modelo multimodal denso de 29,6B parámetros (transformer causal de 52 capas más un codificador visual ViT-G/14 de ~1,8B) orientado a tareas de image-text-to-text, con soporte de tool calling y decodificación especulativa mediante el drafter DFlash-2.

Su relevancia radica en que preserva de forma bit-exacta los códigos de cuantización `uint4` obtenidos por Meta mediante Quantization-Aware Distillation (QAD), evitando la degradación de perplejidad del +3,1% al +3,7% que introduce una re-cuantización PTQ ingenua. El repack reorganiza los sub-bloques de `group_size=256` a `group_size=64` para desbloquear los kernels Q4 de prefill de la Neural Accelerator (NAX) de Apple M5 en oMLX 0.8.7+ y mlx 0.32.5+, con escalas y sesgos en `bfloat16`.

El repositorio ocupa 17,40 GB (16,21 GiB) en cuatro shards safetensors y está pensado exclusivamente para Apple Silicon. Incluye el script de conversión `convert_glimmer15_mlx.py` para auditar o reproducir la conversión desde los checkpoints originales de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso (52 capas, hidden_size=6656, intermediate_size=19968, SwiGLU, gated attention, 32 Q heads / 2 KV heads, head_dim=128) + ViT-G/14 Perception Encoder (50 capas, ~1,8B) |
| Parametros totales | 29,6B (lenguaje) + ~1,8B (vision) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128K (cache KV de ~1,74 GB en BF16 completo) |
| Tipos de cuantizacion | 4-bit affine (gs=64) en el language model; vision tower con capas 4-bit (gs=32) y 8-bit (gs=32); capas no cuantizadas en bfloat16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX, `uint32` empaquetado), 4 shards, 2.872 tensores |

## Arquitectura y entrenamiento

El modelo base es un transformer causal denso de 29,6B parámetros con 52 capas, dimensión oculta de 6656, tamaño intermedio de 19968, activación SwiGLU y atención con compuertas (gated attention). La configuración de atención es híbrida 3:1, con 39 capas locales de ventana deslizante y el resto de atención completa; emplea 32 cabezas de consulta y 2 de clave/valor con `head_dim=128`. El componente visual es un Perception Encoder ViT-G/14 de 50 capas y ~1,8B de parámetros (referenciado en arXiv:2504.13181).

El checkpoint original de Meta fue entrenado con Quantization-Aware Distillation (QAD) en formato `fractional_q4` con `group_size=256`. El repack de seudonym no re-cuantiza: reinterpreta los nibbles `uint8` empaquetados de Meta como palabras `uint32` de MLX sin alterar ningún código de 4 bits, replica cada escala y sesgo fraccional a lo largo de cuatro sub-bloques `gs=64` y convierte escalas y sesgos de `float16` a `bfloat16` (error relativo RMS verificado inferior al 1%). Esta conversión es algebraica y está documentada en el script `convert_glimmer15_mlx.py`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento en modalidad conversacional multi-turno.
- Comprensión de imagen y texto (pipeline `image-text-to-text`) mediante el Perception Encoder ViT-G/14.
- Soporte de tool calling / function calling, según las etiquetas del repositorio.
- Decodificación especulativa con el drafter DFlash-2 emparejado (`seudonym/Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit`, 1,87 GB / 1,74 GiB), con poda de `DraftVocabulary` en oMLX 0.8.7+.
- Ventana de contexto de 128K tokens con cache KV de ~1,74 GB en BF16.
- Ejecución optimizada en Apple Silicon mediante kernels Q4 `gs=64` de la Neural Accelerator (NAX) de Apple M5 y `quantized_matmul` nativo de MLX.
- Capacidades multilingües: no disponible (los idiomas no están declarados en la información proporcionada).

## Casos de uso

- Asistente multimodal local en Mac con Apple Silicon: el modelo puede procesar imágenes y texto en conversaciones multi-turno con hasta 128K tokens de contexto, aprovechando los kernels NAX de M5 para el prefill y el drafter DFlash-2 para acelerar la generación.
- Automatización de flujos con tool calling: la etiqueta `tool-calling` indica soporte para function calling, lo que permite integrarlo en agentes que invocan APIs externas o herramientas locales en un entorno de escritorio.
- Análisis de documentos con imágenes: extracción y resumen de información de capturas, diagramas o páginas escaneadas combinando el Perception Encoder con el modelo de lenguaje de 29,6B.
- Prototipado de investigación en cuantización: el script `convert_glimmer15_mlx.py` y la preservación bit-exacta de códigos QAD permiten reproducir y auditar el proceso de repack como referencia para estudios de cuantización.
- Evaluación de decodificación especulativa: el emparejamiento con el drafter DFlash-2 y la poda de `DraftVocabulary` sirven para medir aceleraciones de throughput en entornos MLX.
- Despliegue en estaciones de trabajo sin GPU dedicada: al ejecutarse sobre Apple Silicon con MLX, permite inferencia local de un modelo de ~31,4B parámetros totales sin depender de CUDA.
- Generación asistida de código y texto técnico en local: el modelo de lenguaje denso de 29,6B puede usarse para tareas de generación de texto y código, aunque no se han publicado benchmarks específicos en la información disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card solo reporta métricas de fidelidad de la conversión: degradación de perplejidad del +3,1% al +3,7% evitada frente a re-cuantización PTQ ingenua, error relativo RMS inferior al 1% en escalas y sesgos, y ~0,5% de error medio relativo por redondeo a `bfloat16` (1 ULP de BF16).

## Requisitos de hardware

- VRAM/unified memory estimada: 17,40 GB (16,21 GiB) de pesos objetivo + 1,87 GB (1,74 GiB) del drafter DFlash-2 = 19,28 GB (~17,95 GiB) combinados, más ~1,74 GB de cache KV a 128K de contexto en BF16 completo.
- GPU recomendadas: Apple Silicon con Neural Accelerator, específicamente Apple M5 para los kernels Q4 `gs=64` de prefill. No se mencionan GPU NVIDIA (A100, H100, RTX 4090) porque el formato es MLX.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente (el repo combinado ronda los 19,3 GB, por lo que se requiere un Mac con al menos 24-32 GB de memoria unificada para operar con holgura).
- Opciones de despliegue: oMLX 0.8.7+, mlx-vlm, mlx 0.32.5+. No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| seudonym/Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit | 29,6B + ~1,8B vision | 128K | MLX 4-bit (gs=64) | apache-2.0 | Repack bit-exacto QAD para Apple Silicon, 17,40 GB |
| meta-models/Muse-Glimmer-1.5-30B-INT4 | 29,6B + ~1,8B vision | no disponible | INT4 `fractional_q4` gs=256 | apache-2.0 | Checkpoint oficial de Meta, base del repack |
| seudonym/Muse-Glimmer-1.5-30B-oQ6e-MLX-6bit | 29,6B + ~1,8B vision | no disponible | MLX 6-bit + BF16 vision | apache-2.0 | Hermano de 6 bits casi sin pérdida, 27,17 GB |
| seudonym/Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit | drafter de 1,87 GB | no disponible | MLX 4-bit | apache-2.0 | Drafter DFlash-2 emparejado para decodificación especulativa |

No se han proporcionado modelos comparables de otros fabricantes en la información disponible.

## Limitaciones y advertencias

- Exclusivo para Apple Silicon y el stack MLX (oMLX, mlx-vlm); no es desplegable directamente en CUDA, vLLM, llama.cpp ni Ollama.
- Requiere versiones mínimas de runtime: oMLX 0.8.7+ y mlx 0.32.5+ para aprovechar los kernels NAX y la poda de `DraftVocabulary`.
- Las escalas y sesgos se convierten de `float16` a `bfloat16`, con ~0,5% de error medio relativo (1 ULP de BF16); la model card lo describe como casi sin pérdida, pero no es una conversión exacta en esos tensores.
- La cuantización a 4 bits del language model implica una pérdida de precisión intrínseca frente al modelo en BF16, aunque se evita la degradación adicional de la re-cuantización PTQ.
- Los idiomas soportados no están declarados, por lo que no se puede garantizar cobertura multilingüe.
- No hay benchmarks publicados de MMLU, HumanEval, GSM8K ni similares en la información disponible, lo que impide validar el rendimiento real frente a alternativas.
- Riesgo de alucinación y sesgos: no disponible en la información proporcionada.
- Licencia apache-2.0, permisiva para uso comercial, pero conviene verificar las condiciones del modelo base de Meta (`meta-models/Muse-Glimmer-1.5-30B`) antes de producción.
- El recuento de parámetros del repositorio está marcado como no verificado en la información de Hugging Face; el tamaño de 29,6B proviene de la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit
- Modelo base oficial: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4
- Modelo base sin cuantizar: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter DFlash-2 emparejado: https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit
- Hermano de 6 bits: https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-oQ6e-MLX-6bit
- Colección completa: https://huggingface.co/collections/seudonym/muse-glimmer-15-30b-mlx-dflash-2-6b25cda7faec90e5a1c9dd13
- Paper del Perception Encoder: https://arxiv.org/abs/2504.13181
- Paper referenciado en las etiquetas: https://arxiv.org/abs/2609.19969
- Script de conversión: `convert_glimmer15_mlx.py` (incluido en el repositorio)
