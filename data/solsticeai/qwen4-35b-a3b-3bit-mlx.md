# SolsticeAI/Qwen4-35B-A3B-3bit-MLX

## Resumen

Qwen4-35B-A3B-3bit-MLX es una cuantización de 3 bits en formato MLX del modelo multimodal Qwen4-35B-A3B, desarrollado originalmente por el equipo Qwen y cuantizado por SolsticeAI mediante la librería `mlx-vlm`. Se trata de un checkpoint de arquitectura `qwen4_moe` (mezcla de expertos) que procesa texto e imágenes, empaquetado específicamente para su ejecución en hardware Apple Silicon a través del framework MLX.

El modelo base es un MoE multimodal con un total de 55.964.637.075 parámetros reales según los safetensors del repo (aunque la nomenclatura "35B-A3B" sugiere aproximadamente 35 mil millones de parámetros totales y 3 mil millones activos por token; esta discrepancia no está aclarada en la información disponible). La cuantización reduce el peso de los pesos a 25,20 GB distribuidos en 5 shards, lo que facilita su despliegue en equipos con memoria unificada considerable.

La relevancia de esta ficha radica en que permite ejecutar un modelo MoE multimodal de gran tamaño en Macs con MLX, algo que no es posible con `mlx-lm` (solo `mlx-vlm` soporta esta arquitectura). No obstante, el autor advierte que no se han publicado resultados de calidad de generación para esta cuantización concreta, por lo que su evaluación en producción queda pendiente de validación empírica.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | qwen4_moe (mezcla de expertos multimodal, transformer) |
| Parámetros totales | 55.964.637.075 (según safetensors); nomenclatura "35B-A3B" |
| Parámetros activos | no disponible (la nomenclatura sugiere ~3B, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | affine 3-bit, group size 64 (pesos del LM); routers y gates de expertos compartidos en 8-bit; vision tower en BF16 |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 5 shards, 25,20 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) con capacidad multimodal, integrando una torre de visión que en esta cuantización se mantiene en BF16 para preservar la calidad de las representaciones visuales. La cuantización aplica un esquema affine de 3 bits con group size 64 sobre el modelo de lenguaje, incluyendo la tabla n-gram/engram, mientras que los routers y las compuertas de expertos compartidos se mantienen en 8-bit según los valores por defecto de `mlx-vlm`. Se conservan los 3263 tensores del layout BF16 original, excluyendo los tensores MTP.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base, ya que la model card de esta cuantización no los detalla. Tampoco se documenta ninguna innovación técnica adicional más allá de la propia cuantización. Es destacable que esta versión **no incluye drafter MTP**, por lo que no habilita decodificación especulativa.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Procesamiento de imagen y texto conjuntamente (pipeline `image-text-to-text`), gracias a la torre de visión en BF16.
- Razonamiento multimodal: descripción de imágenes, respuesta a preguntas sobre contenido visual.
- Arquitectura MoE con enrutamiento por token, orientada a eficiencia computacional.
- No se documenta soporte explícito de tool calling ni function calling en la información disponible.
- No se documenta soporte explícito de agentes o razonamiento multi-paso en la información disponible.
- No se documenta modo thinking ni capacidades de audio en la información disponible.
- Sin decodificación especulativa (no hay drafter MTP en esta cuantización).

## Casos de uso

- Asistente multimodal local en Mac: el modelo puede procesar imágenes y texto en un equipo Apple Silicon con memoria unificada suficiente, usando `mlx-vlm` para generar descripciones o responder preguntas sobre capturas, diagramas o fotografías.
- Análisis de documentos escaneados: al combinar visión y lenguaje, permite extraer y resumir información de imágenes de documentos, adecuado para flujos de trabajo offline en estaciones de trabajo Mac.
- Prototipado de aplicaciones conversacionales bilingües (inglés/chino): útil para equipos que desarrollan productos para mercados anglófono y sinófono sin depender de APIs en la nube.
- Investigación en cuantización extrema: sirve como banco de pruebas para estudiar el impacto de la cuantización 3-bit en modelos MoE multimodales, comparando con el modelo base BF16.
- Desarrollo y validación de pipelines MLX: útil para ingenieros que necesitan verificar el soporte de `qwen4_moe` en `mlx-vlm` y construir herramientas alrededor de checkpoints cuantizados.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse localmente, permite procesar datos sensibles (imágenes médicas no diagnósticas, documentación interna) sin enviarlos a servicios externos.
- Evaluación comparativa de cuantizaciones: el repo incluye la carpeta `reproduce/` con scripts y logs, lo que facilita reproducir el proceso y comparar esta variante 3-bit con otras cuantizaciones del mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que "no hay resultados de calidad de generación todavía para esta cuantización".

## Requisitos de hardware

- VRAM/memoria unificada estimada: los pesos ocupan 25,20 GB, por lo que se recomienda al menos 32 GB de memoria unificada para inferencia con margen para el contexto y la torre de visión en BF16.
- Hardware objetivo: Apple Silicon (M1/M2/M3/M4 y variantes Pro/Max/Ultra) con memoria unificada suficiente; no está pensado para GPUs NVIDIA.
- ¿Cabe en GPU de consumo? No aplica: el formato MLX está orientado a Apple Silicon. En Macs de consumo, sería viable en configuraciones con 32 GB o más (por ejemplo, Mac Studio o MacBook Pro con M3/M4 Max).
- Opciones de despliegue: `mlx-vlm` (obligatorio; `mlx-lm` no soporta `qwen4_moe`). Comandos de ejemplo: `python -m mlx_vlm.generate --model SolsticeAI/Qwen4-35B-A3B-3bit-MLX --prompt "Hello" --max-tokens 128`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-3bit-MLX (este) | 55,96 B (safetensors) | no disponible | 3-bit MLX | apache-2.0 | Hugging Face (MLX) |
| Qwen/Qwen4-35B-A3B (base) | ~35 B (nomenclatura) | no disponible | BF16 | apache-2.0 | Hugging Face |
| SolsticeAI/Qwen4-35B-A3B-GGUF | mismo base | no disponible | GGUF (varias) | apache-2.0 | Hugging Face (llama.cpp) |
| SolsticeAI/Qwen4-35B-A3B-MLX (multi-quant) | mismo base | no disponible | varias MLX | apache-2.0 | Hugging Face (MLX) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Sin resultados de calidad de generación publicados: el autor confirma que solo se verificó la completitud e integridad de los shards, no la calidad de las respuestas.
- Cuantización agresiva de 3 bits: es previsible una degradación de calidad frente al modelo base BF16, especialmente en tareas de razonamiento complejo y matemáticas, aunque no se han cuantificado.
- Idiomas limitados: solo inglés y chino; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Dependencia estricta de `mlx-vlm`: `mlx-lm` no soporta la arquitectura `qwen4_moe`, lo que limita las herramientas disponibles.
- Requiere `trust_remote_code` para el tokenizer de Qwen4 incluido en el repo.
- Sin decodificación especulativa: la ausencia de drafter MTP implica que no se puede acelerar la generación por esta vía.
- Plataforma restringida: solo Apple Silicon; no es desplegable en GPUs NVIDIA ni en servidores x86 convencionales.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no cuantificado en esta variante.
- Sesgos: no documentados en la información disponible; se heredan los del modelo base.
- Licencia Apache-2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen por si hubiera términos adicionales no reflejados aquí.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-3bit-MLX
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repo multi-quant MLX: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-MLX
- Repo GGUF: https://huggingface.co/SolsticeAI/Qwen4-35B-A3B-GGUF
- X (Twitter): https://x.com/TheSolsticeAI
- Discord: https://discord.gg/rhE9zdKyE4
- GitHub: https://github.com/Solstice-Labs
- Sitio web: https://solsticeai.ml
