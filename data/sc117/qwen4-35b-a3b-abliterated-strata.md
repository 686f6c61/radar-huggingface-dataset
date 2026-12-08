# SC117/Qwen4-35B-A3B-abliterated-Strata

## Resumen

Qwen4-35B-A3B-abliterated-Strata es una versión "abliterated" (sin mecanismos de rechazo) del modelo Qwen4-35B-A3B de Alibaba, publicada por el usuario SC117. Se trata de un modelo de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, que además incorpora visión, decodificación especulativa mediante MTP (multi-token prediction) y un mecanismo de atención por bucle. El autor lo distribuye en el formato nativo `.strata` v1.2, trasplantando los tensores desde el modelo oficial `strata-engine/Qwen4-35B-A3B-Strata`.

La modificación "abliterated" elimina la capacidad de rechazo del modelo base mediante la ablación de direcciones de activación asociadas a comportamientos de negativa, lo que lo orienta a tareas de red-teaming, investigación de seguridad y generación sin restricciones. Según la model card, solo se modifican 52 tensores densos de escritura y 6.656 bloques `down_proj` de expertos enrutados en las capas L8–L33; el resto de los 894 tensores del tronco y los 3.584 expertos no objetivo permanecen idénticos al original.

El modelo está pensado para despliegue en local con contexto largo (hasta 1M de tokens según los tags) y soporte multilingüe limitado a inglés y chino. Su licencia Apache 2.0 permite uso comercial, aunque la naturaleza "uncensored" exige precauciones adicionales en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención por bucle (Loop), visión y MTP (multi-token prediction) |
| Parámetros totales | 20.480.395.008 (según safetensors); la model card indica 35B MoE |
| Parámetros activos | ~3B por token (MoE) |
| Longitud de contexto | Hasta 1M de tokens (según tags de la model card) |
| Tipos de cuantización | Formato nativo `.strata` con bloques FWHT-128: S8_K, S6_K, S5_K, S4_K, S2_E8P, S1.5; también disponible en UD-GGUF (8 niveles, IQ2_XS a Q8_K_XL) y GSQ-RCO-GGUF |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.strata` (nativo), GGUF (variantes UD-GGUF y GSQ-RCO-GGUF), safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos por token. Incorpora tres innovaciones destacables: atención por bucle (Loop), que permite reutilizar capas del transformer para aumentar la profundidad efectiva sin incrementar el número de parámetros; MTP (multi-token prediction), que actúa como decodificación especulativa nativa para acelerar la generación; y un módulo de visión que habilita la entrada image-text-to-text. La model card menciona además "20.5B per-layer n-gram PLE", lo que sugiere un mecanismo de embeddings posicionales o de n-gramas por capa.

La versión de SC117 aplica una ablación selectiva sobre el checkpoint oficial en formato `.strata` v1.2. Concretamente, se modifican 52 tensores densos de escritura y 6.656 bloques `down_proj` de expertos enrutados en las capas L8 a L33, re-codificándolos en bloques FWHT-128 con escalas de suavizado WSP preservadas byte a byte. El resto de tensores (842 de 894 del tronco y 3.584 expertos no objetivo) permanecen idénticos al original. No se dispone de información sobre el dataset de entrenamiento original ni sobre el proceso de RLHF/DPO aplicado por Alibaba.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de pensamiento (etiquetas think según la model card).
- Generación de código y resolución de problemas matemáticos.
- Capacidades de visión: pipeline image-text-to-text, con soporte para descripción de imágenes y razonamiento visual.
- Tool calling / function calling integrado en el modelo base.
- Soporte de agentes y razonamiento multi-paso.
- Contexto largo de hasta 1M de tokens, adecuado para documentos extensos y conversaciones prolongadas.
- Multilingüe limitado a inglés y chino.
- Modo "uncensored": ausencia de mecanismos de rechazo, orientado a red-teaming y generación sin restricciones.
- Decodificación especulativa mediante MTP para acelerar la inferencia.

## Casos de uso

- Red-teaming y auditoría de seguridad: el modelo, al carecer de mecanismos de rechazo, permite generar respuestas que otros modelos censurarían, lo que lo hace útil para identificar vulnerabilidades en sistemas de moderación y evaluar sesgos en pipelines de IA.
- Generación de código en producción: con tool calling y contexto de 1M de tokens, puede integrarse en pipelines de CI/CD para revisión de código, generación de tests y documentación técnica en repositorios grandes.
- Análisis de documentos extensos: la ventana de 1M de tokens permite procesar libros completos, expedientes legales o bases de código sin fragmentación, manteniendo coherencia entre secciones.
- Asistencia en investigación académica: razonamiento multi-paso y capacidades matemáticas para explorar hipótesis, resumir literatura y generar borradores de artículos en inglés o chino.
- Atención al cliente automatizada: conversaciones multi-turno con memoria de contexto largo, aunque requiere filtros de salida adicionales por su naturaleza sin censura.
- Generación de contenido creativo sin restricciones: guiones, narrativa y material editorial que requiera explorar temas sensibles sin bloqueos, siempre con revisión humana posterior.
- Prototipado de agentes autónomos: soporte de tool calling y razonamiento multi-paso para construir agentes que interactúen con APIs y ejecuten tareas encadenadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo en BF16 requiere aproximadamente 41 GB (20.500 millones de parámetros × 2 bytes); en cuantización de 4 bits, alrededor de 12–14 GB; en 2 bits, unos 7–8 GB. El tamaño del repo (96,9 GB) incluye múltiples variantes de cuantización.
- GPU recomendadas: A100 80GB o H100 para BF16 sin cuantizar; RTX 4090 (24 GB) para cuantizaciones de 4 bits; RTX 3090 (24 GB) también válida para 4 bits.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y GPUs con 16 GB o más usando cuantizaciones IQ3_XXS o IQ2_S de la variante GSQ-RCO-GGUF (12–16 GB de VRAM según la model card).
- Opciones de despliegue: llama.cpp (recomendado por el autor para las variantes GGUF), Strata GGUF mode, y las variantes UD-GGUF y GSQ-RCO-GGUF. La model card advierte que el formato nativo `.strata` presenta un prefill más lento y limitaciones de características en algunas plataformas, por lo que recomienda la variante UD-GGUF para velocidad nativa.
- Latencia y throughput: no disponibles. La model card menciona que el formato `.strata` nativo tiene un prefill notablemente más lento que GGUF, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-Strata | ~20,5B reales (35B MoE, ~3B activos) | 1M | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (base) | 35B MoE, ~3B activos | 1M | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-Strata (oficial) | 35B MoE, ~3B activos | 1M | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks para comparar el rendimiento relativo entre estas variantes. La diferencia principal entre el modelo base y esta versión es la ablación de los mecanismos de rechazo y el formato de pesos `.strata`.

## Limitaciones y advertencias

- Al ser un modelo "abliterated", carece de mecanismos de rechazo, lo que puede producir contenido inapropiado, ofensivo o peligroso sin filtros. No es adecuado para aplicaciones de cara al público sin moderación adicional.
- Riesgo elevado de alucinación, especialmente en contextos largos y en tareas de razonamiento complejo.
- Soporte limitado a inglés y chino; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- El formato nativo `.strata` presenta un prefill más lento y limitaciones de características en algunas plataformas, según la model card; se recomienda usar las variantes GGUF para producción.
- La ablación selectiva puede degradar capacidades del modelo base en tareas que dependían de los tensores modificados; no se han publicado evaluaciones comparativas.
- Aunque la licencia Apache 2.0 permite uso comercial, la naturaleza "uncensored" puede entrar en conflicto con políticas de contenido de plataformas y con normativas locales.
- El tamaño del repo (96,9 GB) y la multiplicidad de variantes pueden complicar la gestión de versiones en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata
- Variante UD-GGUF: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Variante GSQ-RCO-GGUF: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Variante Basalt NVFP4: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Basalt
- Modelo base Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo Strata oficial: https://huggingface.co/strata-engine/Qwen4-35B-A3B-Strata
- README en chino: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-Strata/blob/main/README.zh-CN.md
