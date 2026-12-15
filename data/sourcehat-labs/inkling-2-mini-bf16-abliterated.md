# SourceHat-Labs/Inkling-2-Mini-BF16-abliterated

## Resumen

Inkling-2-Mini-BF16-abliterated es una versión "abliterated" (con las capas de rechazo eliminadas) del modelo multimodal Inkling 2 Mini de Thinking Machines, publicada por SourceHat-Labs. Se trata de un fine-tune del checkpoint original en el que se ha aplicado la técnica ARA (Arbitrary-Rank Ablation) de la herramienta Heretic sobre las proyecciones de salida de atención (`o_proj`) de las capas 2 a 20, con el objetivo de reducir la tasa de rechazo de respuestas.

El resultado es un checkpoint autónomo en BF16 (no una cuantización) que conserva la arquitectura original `Inkling2LoopForConditionalGeneration` (`model_type: inkling2_loop`), descrita como un modelo multimodal con decodificador de tres pasadas, ruta de visión y cabeza nativa MTP/DSpark. El repositorio ocupa 52,8 GB y se distribuye en 50 ficheros safetensors fragmentados con índice.

Es relevante para desarrolladores e investigadores que necesiten un modelo multimodal con menos restricciones de rechazo para tareas de investigación sobre alineación, evaluación de sesgos o generación creativa, siempre teniendo en cuenta las implicaciones éticas y legales de usar modelos abliterated en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Inkling2LoopForConditionalGeneration (`model_type: inkling2_loop`), decodificador de tres pasadas con ruta de visión y cabeza MTP/DSpark |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 (checkpoint completo; no es NVFP4/MXFP8 pese al bloque `quantization_config` heredado) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 (con Model Acceptable Use Policy del autor original) |
| Formato de pesos | safetensors (50 shards `model-*.safetensors` + `model.safetensors.index.json`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Inkling 2 Mini original de Thinking Machines: un modelo multimodal con decodificador de tres pasadas ("three-pass decoder"), ruta de visión y una cabeza nativa MTP/DSpark. El checkpoint se distribuye en BF16 y no está empaquetado en NVFP4 ni MXFP8, aunque el bloque `quantization_config` del repositorio proviene de los metadatos de la release original.

El proceso de abliteración se realizó con el modificador ARA (Arbitrary-Rank Ablation) de Heretic sobre las proyecciones `o_proj` de las capas 2 a 20. Se seleccionó el ensayo 43 de un estudio de 100 ensayos, que reporta una tasa de rechazo del 4 % frente a un 80 % de línea base, con una divergencia KL de 0,0026. Los deltas de pesos del ensayo 43 se fusionaron en los pesos BF16 originales, dando lugar a un checkpoint autónomo. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto multimodal: la arquitectura incluye una ruta de visión, por lo que se espera soporte de entrada imagen junto con texto (no detallado en la información disponible).
- Decodificador de tres pasadas: arquitectura de razonamiento iterativo en múltiples pasadas.
- Cabeza nativa MTP/DSpark: soporte de predicción multi-token, orientada a decodificación especulativa o aceleración de inferencia.
- Reducción de rechazos: la abliteración sobre `o_proj` (capas 2-20) reduce la tasa de rechazo del 80 % al 4 % según el autor, manteniendo una divergencia KL de 0,0026 respecto al modelo base.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque la arquitectura de tres pasadas sugiere razonamiento iterativo.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo la abliteración afecta a la tasa de rechazo (4 % frente al 80 % base) con una divergencia KL mínima (0,0026), útil para analizar el compromiso entre utilidad y seguridad en modelos abliterated.
- Evaluación comparativa de técnicas de abliteración: al ser un merge BF16 autónomo (no una cuantización), sirve como referencia limpia para comparar ARA frente a otras técnicas de ablación sobre el mismo modelo base.
- Generación creativa sin filtros excesivos: para proyectos de escritura o generación de contenido donde los rechazos del modelo base resultan limitantes, manteniendo la arquitectura multimodal original.
- Experimentación con decodificación multi-token: la cabeza nativa MTP/DSpark permite estudiar aceleración de inferencia mediante predicción multi-token en un modelo multimodal.
- Fine-tuning posterior: al distribuirse en BF16 completo con safetensors fragmentados, es adecuado como punto de partida para ajustes específicos de dominio sin pérdida de precisión por cuantización.
- Investigación multimodal: la ruta de visión heredada del modelo base permite experimentos con entradas imagen-texto, aunque no se detallan las capacidades concretas de visión en la información disponible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento reportado por el autor es la tasa de rechazo del 4 % (frente al 80 % de línea base) y la divergencia KL de 0,0026 respecto al modelo base.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión. El repositorio ocupa 52,8 GB en BF16, por lo que la inferencia en BF16 requiere al menos ~53 GB de VRAM más overhead de activaciones y KV cache.
- GPU recomendadas: para BF16 completo, GPUs con 80 GB de VRAM (A100 80GB, H100 80GB) o configuraciones multi-GPU. No se dispone de datos sobre cuantizaciones GGUF/INT4 para reducir requisitos.
- Cabe en consumer GPU: no en BF16 (52,8 GB de pesos). Sería necesario cuantizar, pero el repositorio solo distribuye BF16.
- Opciones de despliegue: no disponible en la información proporcionada (no se mencionan vLLM, llama.cpp, Ollama ni TGI; la arquitectura `inkling2_loop` es personalizada y puede requerir código específico).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Inkling-2-Mini-BF16-abliterated | no disponible | no disponible | Apache 2.0 | Abliterated (ARA, ensayo 43), BF16, multimodal |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | Apache 2.0 | Modelo original sin abliterar, tasa de rechazo 80 % |
| Otros modelos abliterated | no disponible | no disponible | variable | No se dispone de alternativas comparables en la información proporcionada |

La única comparación directa disponible es con el modelo base `thinkingmachines/Inkling-2-Mini`, del que este checkpoint es un fine-tune abliterated.

## Limitaciones y advertencias

- La abliteración elimina mecanismos de rechazo, lo que aumenta el riesgo de generar contenido inapropiado, dañino o sesgado; no se recomienda su uso en producción orientada al público sin filtros adicionales.
- El modelo conserva la Model Acceptable Use Policy del autor original (Thinking Machines), que puede imponer restricciones adicionales al uso comercial más allá de la licencia Apache 2.0.
- No se dispone de información sobre idiomas soportados, longitud de contexto ni capacidades concretas de visión, lo que dificulta evaluar su idoneidad para casos de uso específicos.
- El bloque `quantization_config` del repositorio está heredado de la release original y no refleja el formato real de los pesos (BF16); no debe asumirse soporte NVFP4/MXFP8.
- La arquitectura `inkling2_loop` es personalizada, por lo que puede requerir código de inferencia específico no disponible en frameworks estándar.
- El alcance del recuento de parámetros no está verificado; no se debe inferir el tamaño del modelo ni la VRAM a partir de él.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- Riesgo de alucinación: no cuantificado en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/SourceHat-Labs/Inkling-2-Mini-BF16-abliterated
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Heretic (herramienta de abliteración): https://github.com/pewdiwoldmann/heretic
- Model Acceptable Use Policy: https://thinkingmachines.ai/model-acceptable-use-policy/
