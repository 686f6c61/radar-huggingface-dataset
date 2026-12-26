# Trecto/Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-BCQ-M

## Resumen

Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-BCQ-M es una cuantización en formato BCQ (tier medio, "BCQ-M") del modelo DavidAU/Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x, a su vez un fine-tune abliterado y sin censura del Qwen/Qwen4-35B-A3B de Qwen. Lo publica el usuario Trecto y no modifica los pesos en términos de calidad: solo cambia el formato de almacenamiento para hacerlo ejecutable en hardware AMD BC-250 mediante el runtime PreonStar (p36).

La arquitectura subyacente es un transformer MoE de Qwen4 con 35B de parámetros nominales y 3B activos por token, con atención híbrida (capas de atención lineal e "indexed_attention") y un cabezal MTP (multi-token prediction) para decodificación especulativa. El repo pesa 48,1 GB y los metadatos del Hub reportan 20.480.458.752 parámetros en los tensores de pesos.

Su relevancia es doble: por un lado, es un ejemplo de un ecosistema de cuantización alternativo (BCQ frente a GGUF) orientado a placas AMD BC-250 con Vulkan; por otro, hereda el carácter "uncensored/abliterated" del modelo base, lo que obliga a evaluar con cuidado su uso en producción. Licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE de Qwen4 (atención híbrida con capas de atención lineal e "indexed_attention"), con cabezal MTP para decodificación especulativa |
| Parametros totales | 35B nominales (20.480.458.752 parámetros reportados en los tensores de pesos) |
| Parametros activos | Aproximadamente 3B (sufijo A3B del modelo base) |
| Longitud de contexto | 65.536 tokens (valor usado en el ejemplo de lanzamiento con `-c 65536`); máximo nativo del modelo base no disponible |
| Tipos de cuantizacion | BCQ-M (tier medio del formato BCQ v3); PLE opcional en Q8_0; visión en q6r o q8r |
| Idiomas soportados | ar, zh, en, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi y multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | BCQ (bcq.json + shards propios), `mtp.safetensors`, `ple/ple_ngram_q8_0.gguf`, `vision/mmproj-*.safetensors`; no es GGUF |

## Arquitectura y entrenamiento

El modelo es una cuantización, no un entrenamiento nuevo. El modelo base es un fine-tune abliterado de Qwen/Qwen4-35B-A3B realizado por DavidAU, con el añadido "Turbo-Brilliance 2.0" (plantilla de chat propia con modos `{REASON:...}`) y un ajuste de pesos orientado a reducir el rechazo de instrucciones. La arquitectura de Qwen4-35B-A3B combina capas MoE con atención híbrida: 270 tensores de `linear_attn`, 90 de `self_attn`, 80 tensores de expertos y 40 de router, según la auditoría tensor a tensor incluida en la model card.

La auditoría frente al Qwen4-35B-A3B original verificó que la tabla de shards (1.466 tensores) es idéntica. Los shards 1–10 (tabla n-gram del PLE) son bit a bit iguales al original; en los shards 11–33 cambian 675 tensores (expertos, atención lineal, self-attention, expertos compartidos e hyper-connections, `embed_tokens`, proyecciones PLE) y quedan sin cambios `lm_head`, `router`, `norm_hc`, `vision` y `mtp`. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO en el fine-tune de DavidAU.

Como innovación técnica destacable, esta versión sustituye el cabezal MTP del checkpoint base (anterior al 2026-12-07) por el MTP actualizado de Qwen del 2026-12-07, empaquetado en `mtp.safetensors`. Al ser un cabezal de borrador especulativo sin efecto en la distribución de salida, el cambio es lossless y, según la model card, aporta +16,06 t/s en un benchmark A/B intercalado de 2K sobre BC-250.

## Capacidades

- Generación de texto multilingüe en 16 idiomas declarados (árabe, chino, inglés, francés, alemán, hindi, indonesio, italiano, japonés, coreano, polaco, portugués, ruso, español, tailandés y vietnamita) más etiqueta "multilingual".
- Razonamiento y modo "thinking" mediante la plantilla de chat Turbo-Brilliance 2.0 con modos `{REASON:...}`; la etiqueta think está soportada por el renderizador.
- Capacidad de visión opcional, con proyector multimodal BCQ-native (`vision/mmproj-Qwen4-35B-A3B-q6r.safetensors` o `q8r`), bit a bit idéntico al del Qwen4-35B-A3B original.
- Decodificación especulativa con MTP (multi-token prediction) usando `--mtp-draft` y `--mtp-margin` en PreonStar.
- Comportamiento "uncensored/abliterated": sigue instrucciones que el Qwen4-35B-A3B original rechaza, sin capa de seguridad añadida.
- Contexto de hasta 65.536 tokens en la configuración de ejemplo del servidor `p36-server`.
- Tool calling y uso como agente: no documentado explícitamente en la información disponible; el modelo base Qwen4 suele soportarlo, pero no hay confirmación en la model card.

## Casos de uso

- Evaluación de cuantizaciones alternativas a GGUF en placas AMD BC-250: BCQ-M es el formato nativo del runtime PreonStar (p36) con backend Vulkan; sirve para medir throughput y calidad frente a llama.cpp/GGUF en el mismo hardware.
- Investigación sobre alineación y abliteración: permite estudiar qué instrucciones acepta o rechaza un modelo abliterado frente a su versión stock, útil en trabajos de seguridad y red-teaming.
- Procesamiento por lotes de texto en entornos con recursos limitados: con 3B de parámetros activos y MTP, el modelo es adecuado para generación de documentos o resúmenes en una BC-250, aunque el hardware objetivo sea una consola/placa de gama baja.
- Tareas multilingües de cobertura amplia: los 16 idiomas declarados cubren la mayoría de lenguas europeas y asiáticas relevantes para traducción y clasificación sin modelos adicionales.
- Asistencia de código en entornos controlados: el modelo hereda la capacidad de Qwen4 para código y matemáticas, aunque la model card no publica benchmarks que lo confirmen.
- Prototipos con visión: cargando el proyector q6r (338 MiB) se pueden describir imágenes o extraer texto, con la ventaja de que el mismo fichero sirve para todos los repos BCQ de Qwen4.
- Uso de razonamiento con plantilla Turbo-Brilliance: los modos `{REASON:...}` permiten activar cadenas de razonamiento explícitas desde el cliente, útil para experimentar con prompts de tipo "thinking" en local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K y similares) en la información disponible. El único dato de rendimiento citado es que el cabezal MTP actualizado del 2026-12-07 aporta +16,06 t/s en un benchmark A/B intercalado de 2K sobre la BC-250, según la model card.

## Requisitos de hardware

- Tamaño del repo: 48,1 GB; el conjunto completo de shards BCQ-M más `ple/`, `mtp` y `vision` ocupa esa cifra, por lo que hace falta ese espacio en disco o mmap.
- VRAM estimada: no disponible de forma explícita; la placa objetivo es una AMD BC-250 con backend Vulkan. Opciones para aliviar memoria: excluir el fichero PLE Q8_0 (20,27 GiB en mmap de host) o cargarlo como `ple_ngram_q8_0.gguf` si hace falta.
- GPU recomendadas: AMD BC-250 (objetivo declarado); no hay datos de rendimiento en NVIDIA u otras GPU.
- Cabe en GPU de consumo: depende de la implementación; el requisito del runtime es PreonStar (p36) con Vulkan, no llama.cpp.
- Despliegue: solo PreonStar `p36-server` (commit `4882b3d` o posterior para bucketed head, `9c7d94e` o posterior para PLE Q8_0, `v2026.12.24` o posterior para autodetección de la plantilla Turbo-Brilliance). No es compatible con GGUF ni con vLLM, TGI o Ollama.
- Latencia y throughput: no disponibles salvo el incremento de +16,06 t/s por el MTP actualizado en BC-250.
- La imagen puede cargarse con `P36_VISION_KEEP_CACHE=1` para reutilizar caché de visión entre peticiones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| Trecto/Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-BCQ-M | 35B (3B activos) | 65.536 tokens configurados | Apache 2.0 | BCQ / PreonStar | Cuantización BCQ-M con MTP actualizado |
| Trecto/Qwen4-35B-A3B-BCQ-M | 35B (3B activos) | no disponible | Apache 2.0 | BCQ / PreonStar | Misma receta BCQ-M sobre el Qwen4 base sin abliterar |
| Trecto/Qwen4-35B-A3B-Unbound-2.0-BCQ-M | 35B (3B activos) | no disponible | Apache 2.0 | BCQ / PreonStar | Comparte `ple/`, `mtp` y `vision` bit a bit con Heavy Deckard 2.0 |
| DavidAU/Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x | 35B (3B activos) | no disponible | no disponible en la ficha | safetensors (base) | Modelo base sin cuantizar |
| Qwen/Qwen4-35B-A3B | 35B (3B activos) | no disponible | no disponible en la ficha | safetensors | Versión oficial no abliterada |

## Limitaciones y advertencias

- Sesgos y riesgo de alucinación: al ser un modelo abliterado de Qwen4, hereda los sesgos del base y pierde las capas de rechazo; no hay evaluación de sesgo en la información disponible.
- Riesgo de alucinación no cuantificado: no se publican benchmarks de veracidad ni de matemáticas/código para este modelo.
- Dependencia total del runtime: BCQ no es GGUF y solo funciona en PreonStar; no se puede cargar en llama.cpp, vLLM, Ollama, TGI ni en los servidores estándar de Hugging Face. La versión del runtime debe ser igual o posterior a `v2026.12.24` para la autodetección de la plantilla Turbo-Brilliance.
- Licencia Apache 2.0 en el repo de cuantización, pero la ficha no aclara la licencia del modelo base DavidAU; conviene verificarla antes de uso comercial.
- Advertencia de seguridad de la propia model card: no exponerlo directamente a usuarios finales sin una capa de moderación propia.
- El hardware objetivo (AMD BC-250) implica limitaciones de memoria y VRAM; el PLE Q8_0 ocupa 20,27 GiB de mmap en host y la visión suma entre 338 y 444 MiB según el proyector.
- El modelo base conserva capas de atención lineal; si el runtime no soporta `indexed_attention` correctamente, el rendimiento puede degradarse. El repo requiere la versión de `transformers` 5.26 o posterior para la nomenclatura canónica.
- Idiomas: aunque se declaran 16, no hay evaluación de cobertura por idioma; el rendimiento en lenguas de bajos recursos (tailandés, vietnamita, hindi) no está contrastado.

## Enlaces

- https://huggingface.co/Trecto/Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-BCQ-M
- https://huggingface.co/DavidAU/Qwen4-35B-A3B-Heavy-Deckard-UNCENSORED-Turbo-Brilliance-2.0-200x
- https://huggingface.co/Trecto/Qwen4-35B-A3B-BCQ-M
- https://huggingface.co/Trecto/Qwen4-35B-A3B-Unbound-2.0-BCQ-M
- https://github.com/Trecto34/PreonStar
- https://github.com/Trecto34/bcq-quant
- https://github.com/Trecto34/PreonStar/blob/main/docs/hardware/bc250.md
