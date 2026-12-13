# pitcany/GLM-5.3-Flash-Uncensored-FP8

## Resumen

GLM-5.3-Flash-Uncensored-FP8 es una variante "abliterated" (con la dirección de rechazo eliminada) del modelo zai-org/GLM-5.3-Flash de Z.ai, publicada por el usuario pitcany. Se trata de un modelo de mezcla de expertos (MoE) de 321.323 millones de parámetros totales, con arquitectura híbrida de atención lineal y dispersa, torre nativa de visión y vídeo, cabeza especulativa MTP y una ventana de contexto de un millón de tokens. El problema que aborda esta variante es concreto: elimina los mecanismos de rechazo del modelo original para permitir investigación en interpretabilidad, mecanismos de rechazo y red-teaming.

La innovación técnica del checkpoint es que la eliminación del rechazo se ha horneado directamente en los shards oficiales en block-FP8, manteniendo el mismo diseño de shards, el mismo `model.safetensors.index.json` y tensores con idéntico nombre, dtype y forma que el modelo base. Esto lo convierte en un reemplazo directo (drop-in) en cualquier stack que ya sirva GLM-5.3-Flash. No existe una versión BF16 upstream: block-FP8 es el formato en el que Z.ai publica el modelo, por lo que el sufijo del nombre indica la precisión propia del checkpoint, no una cuantización aplicada por el autor.

El modelo está liberado bajo licencia MIT y soporta únicamente inglés y chino. Su relevancia actual reside en que permite estudiar empíricamente el comportamiento de un modelo de gran escala sin alineación de seguridad, sobre una arquitectura de vanguardia con capacidades multimodales y de razonamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE con atención híbrida lineal + dispersa, Manifold-Constrained Hyper-Connections (mHC) de 4 vías, torre de visión y vídeo, cabeza especulativa MTP |
| Parámetros totales | 321.323.031.390 |
| Parámetros activos | 18B (MoE 288E, top-8) |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantización | Block-FP8 (formato nativo del checkpoint; sin release BF16 upstream) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (block-FP8), indexado con `model.safetensors.index.json` |
| Tamaño del repositorio | 328,4 GB |
| Librería | transformers |
| Pipeline | text-generation, image-text-to-text |

## Arquitectura y entrenamiento

El modelo base GLM-5.3-Flash emplea una arquitectura de mezcla de expertos con 288 expertos y enrutamiento top-8, de los cuales se activan aproximadamente 18B parámetros por token sobre un total de 321B. Combina atención lineal con atención dispersa y añade Manifold-Constrained Hyper-Connections de 4 vías en las conexiones residuales. Incorpora una torre nativa de visión y vídeo que habilita la entrada image-text-to-text, y una cabeza especulativa MTP (Multi-Token Prediction) para decodificación especulativa. La ventana de contexto alcanza el millón de tokens.

Esta variante concreta se genera mediante abliteration: la ortogonalización de la dirección de rechazo fuera del flujo residual, aplicada directamente sobre los shards block-FP8 oficiales. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las etapas de RLHF o DPO del modelo base en la información proporcionada. Tampoco se detalla el procedimiento exacto de abliteration más allá de la descripción de la técnica.

## Capacidades

- Generación de texto conversacional en inglés y chino.
- Razonamiento multi-paso y modo de pensamiento (etiquetas think).
- Generación de código y function calling.
- Capacidades de agente y razonamiento multi-paso.
- Comprensión de imágenes y vídeo (image-text-to-text) mediante torre nativa de visión y vídeo.
- Decodificación especulativa mediante cabeza MTP.
- Contexto extremadamente largo de hasta un millón de tokens.
- Cumplimiento de peticiones dañinas, poco éticas u ofensivas que el modelo original rechazaría, como consecuencia directa de la abliteration.

## Casos de uso

- Investigación en interpretabilidad: estudiar cómo se representa internamente la dirección de rechazo comparando este checkpoint con el modelo base original, gracias a que comparten idéntico diseño de tensores.
- Red-teaming y evaluación de robustez: generar ataques y respuestas dañinas en un entorno controlado para medir la eficacia de las capas de moderación propias antes de desplegar el modelo original.
- Estudio de mecanismos de rechazo: analizar qué comportamientos cambian tras la ortogonalización de la dirección de rechazo en un MoE de 321B, con contexto de un millón de tokens para trazas largas.
- Evaluación comparativa de seguridad: servir ambos checkpoints (base y abliterated) en el mismo stack, ya que este es drop-in, y medir diferencias de comportamiento con el mismo pipeline.
- Análisis multimodal controlado: aprovechar la torre de visión y vídeo para estudiar respuestas a entradas visuales sin filtros de seguridad.
- Experimentos de alineación y post-entrenamiento: usar el checkpoint como punto de partida o referencia en estudios sobre cómo reintroducir alineación en modelos abliterated.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint en block-FP8 ocupa 328,4 GB, por lo que requiere al menos ~330 GB de VRAM solo para los pesos, más overhead de caché KV para contexto largo.
- GPU recomendadas: múltiples A100 80GB, H100 80GB o H200; no cabe en una sola GPU de 80GB.
- No cabe en GPU consumer (RTX 4090, 24GB) ni en configuraciones de una sola tarjeta de gama alta.
- Opciones de despliegue: vLLM (el autor menciona servir con vLLM y Orca Connect), transformers; no se confirma soporte de llama.cpp u Ollama para este formato block-FP8.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| GLM-5.3-Flash-Uncensored-FP8 | 321B totales / 18B activos | 1M | MIT | Abliterated, block-FP8, visión y vídeo |
| zai-org/GLM-5.3-Flash (base) | 321B totales / 18B activos | 1M | MIT | Modelo original con alineación de seguridad |
| Otros modelos comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La alineación de seguridad ha sido sustancialmente eliminada: el modelo cumplirá peticiones dañinas, poco éticas, ofensivas o ilegales que el original rechazaría, sin guardarraíles integrados.
- Liberado estrictamente para investigación legítima: interpretabilidad, seguridad de IA, estudio de mecanismos de rechazo y red-teaming.
- El usuario asume toda la responsabilidad y liability sobre su uso y las salidas generadas; no debe desplegarse a usuarios finales ni en producción sin capas propias de seguridad, moderación y prevención de abuso.
- Riesgo de alucinación: no se han publicado evaluaciones específicas para esta variante.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está garantizado.
- El uso debe cumplir la licencia MIT heredada del modelo base y la legislación aplicable.
- Los autores y uploaders no aceptan responsabilidad alguna.
- No existe versión BF16 upstream; el checkpoint es block-FP8 nativo, lo que condiciona las opciones de cuantización posteriores.

## Enlaces

- Hugging Face: https://huggingface.co/pitcany/GLM-5.3-Flash-Uncensored-FP8
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- OrcaRouter: https://www.orcarouter.ai
- Catálogo de modelos OrcaRouter: https://www.orcarouter.ai/models
- Orca Connect: https://www.orcarouter.ai/solutions/orca-connect
- GitHub Continuum-AI-Corp: https://github.com/Continuum-AI-Corp
- Discord: https://discord.gg/yAh6Tex6kx
- X: https://x.com/OrcaRouter
- Licencia MIT: https://opensource.org/license/mit
