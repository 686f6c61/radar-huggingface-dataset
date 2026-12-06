# nmonti917/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NEO-CODER-MAX-MTP-GGUF

## Resumen

El modelo `nmonti917/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NEO-CODER-MAX-MTP-GGUF` es una cuantización GGUF publicada por el usuario nmonti917 a partir del fine-tune de DavidAU `Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU`, que a su vez deriva de la familia Qwen 3.8 de 27B. Se trata de un modelo de lenguaje de aproximadamente 26.900 millones de parámetros, distribuido exclusivamente en formato GGUF (cuantizaciones regulares y MTP, con variantes "Turbo Brilliance 50x V2 AGI") y con un tamaño de repositorio de 492,8 GB que agrupa múltiples archivos de pesos.

El fine-tune se presenta como un modelo "multi-stage" orientado a razonamiento, generación de código, escritura creativa y roleplay, con un ajuste específico para reducir el consumo de tokens de razonamiento (hasta la mitad o una décima parte respecto al Qwen 3.8 27B original) manteniendo el detalle de salida. La model card declara además que el modelo ha sido "abliterated"/"uncensored" (eliminación de mecanismos de rechazo) y que supera a los modelos base Qwen 3.8 27B, Qwen 3.6 27B, Qwen 3.6-35B-A3B y Qwen 3.5 27B en siete benchmarks críticos, si bien estas cifras proceden exclusivamente del autor y no se han verificado de forma independiente.

Es relevante ahora porque combina un tamaño de 27B (desplegable en hardware de consumo con cuantización de 4 bits) con etiquetas de razonamiento, tool calling y soporte multilingüe en 16 idiomas. No obstante, la ausencia de benchmarks independientes, la nomenclatura promocional y la publicación por un tercero (nmonti917) en lugar del autor original exigen cautela antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen 3.8), fine-tune multi-stage; el autor menciona "MTP" (multi-token prediction) en las variantes de cuantización |
| Parametros totales | 26.895.998.464 (~26,9B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF: cuantizaciones regulares y MTP (con y sin imatrix), ademas de variantes "Turbo Brilliance 50x V2 AGI" (TBrill); se mencionan Q4KS y 8 bit |
| Idiomas soportados | ar, zh, en, fr, de, hi, id, it, ja, ko, pl, pt, ru, es, th, vi |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repositorio de 492,8 GB con multiples archivos); el modelo base se distribuye en bfloat16 |

## Arquitectura y entrenamiento

La información disponible indica que se trata de un transformer decoder-only de la familia Qwen 3.8 con aproximadamente 26,9B parámetros, sometido a un proceso de fine-tune "multi-stage" y "multi-state merge" descrito por el autor como "Cold Fusion" y "Fable Fusion 711". El entrenamiento se habría realizado con Unsloth sobre datasets propios del autor (`DavidAU/Polar-STRICT-Datasets` y `DavidAU/F451-STRICT-Datasets`), e incluye una fase de "abliteration" (eliminación de rechazos) etiquetada como "Heretic"/"Uncensored". No se especifican en la información proporcionada el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO.

La innovación técnica que el autor destaca es la reducción del consumo de tokens de razonamiento ("TURBO"): según la model card, el modelo emplea entre la mitad y una décima parte de los tokens de pensamiento del Qwen 3.8 27B original en sus tres modos de operación, manteniendo el detalle de salida. También se mencionan variantes "MTP" (multi-token prediction) en las cuantizaciones y un sistema "Turbo Brilliance 50x V2 AGI" orientado a "enfocar y amplificar" el rendimiento reduciendo el uso de tokens. Estas afirmaciones proceden únicamente del autor y no se han verificado de forma independiente.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (etiquetas think), en tres modos de operación según la model card.
- Generación de código: el sufijo "NEO-CODER" y las etiquetas "coder" indican ajuste específico para programación.
- Escritura creativa, ficción, narrativa y roleplay en "todos los géneros", según las etiquetas del autor.
- Soporte de tool calling / function calling: la model card remite a la pestaña "community" para resultados de terceros sobre tool calling.
- Capacidades multimodales declaradas: el pipeline es `image-text-to-text` y las etiquetas incluyen "image-text-to-text", aunque no se detalla la arquitectura de visión.
- Multilingüe: 16 idiomas declarados (árabe, chino, inglés, francés, alemán, hindi, indonesio, italiano, japonés, coreano, polaco, portugués, ruso, español, tailandés y vietnamita).
- Modo "uncensored"/"abliterated": el modelo ha sido ajustado para eliminar rechazos, lo que afecta a su comportamiento en contenidos sensibles.
- Compatibilidad con endpoints (`endpoints_compatible` en las etiquetas).

## Casos de uso

- Generación de código en producción: el ajuste "NEO-CODER" y el soporte declarado de tool calling permiten integrarlo en asistentes de IDE o pipelines de CI/CD para autocompletado, generación de tests y revisión de parches, con cuantización de 4 bits para reducir requisitos de VRAM.
- Escritura creativa y narrativa: el ajuste específico en ficción y "todos los géneros" lo hace adecuado para generar borradores de relatos, guiones o novelas por capítulos, manteniendo coherencia en contextos largos (siempre que se confirme la ventana de contexto).
- Roleplay y personajes conversacionales: las etiquetas "roleplaying" y "creative writing" sugieren uso en motores de personajes para videojuegos o plataformas de chat, con la advertencia de que el modo "uncensored" requiere moderación externa.
- Razonamiento con bajo consumo de tokens: la reducción de tokens de pensamiento (hasta 1/10 según el autor) lo hace útil en entornos con límites de coste o latencia, como agentes que deben encadenar muchos pasos.
- Asistencia multilingüe: con 16 idiomas declarados, puede emplearse en atención al cliente o traducción asistida en mercados europeos y asiáticos, aunque la calidad por idioma no está verificada.
- Procesamiento de documentos con imagen y texto: el pipeline `image-text-to-text` permitiría, en principio, tareas de OCR o descripción de imágenes combinadas con texto, si bien la información disponible no detalla esta capacidad.
- Experimentación e investigación: al ser GGUF y licencia Apache 2.0, es adecuado para pruebas locales en hardware de consumo con llama.cpp u Ollama, y para estudiar técnicas de abliteration y reducción de tokens de razonamiento.

## Benchmarks y rendimiento

La model card cita resultados del autor (no verificados de forma independiente):

| Benchmark | Resultado declarado | Notas |
|---|---|---|
| ARC-C (8 bit) | 735 | "144 puntos por encima de Qwen 3.8 27B" según el autor |
| ARC-C (4 bit) | 719 | "por encima de 718 arc-c en 4 bit" |
| ARC-E | 880 | "zona de inteligencia de OpenAI, Claude y Gemini" según el autor |
| Comparativa global | Supera los 7 benchmarks críticos de Qwen 3.8 27B, Qwen 3.6-35B-A3B, Qwen 3.6 27B y Qwen 3.5 27B | Afirmación del autor sin tabla detallada en la información disponible |

No se han publicado en la información disponible resultados independientes de MMLU, HumanEval, GSM8K u otros benchmarks estándar. Las cifras anteriores proceden exclusivamente de la model card del autor y deben tratarse con cautela.

## Requisitos de hardware

- VRAM estimada: para ~26,9B parámetros, una cuantización Q4 requiere aproximadamente 15-17 GB de VRAM; Q5 en torno a 18-20 GB; Q8 alrededor de 28-30 GB; bfloat16 completo unos 54 GB.
- GPU recomendadas: RTX 4090 (24 GB) para Q4/Q5; RTX 3090 (24 GB) para Q4; A100 40/80 GB o H100 para Q8 y bfloat16; configuraciones multi-GPU para precisión completa.
- Cabe en GPU de consumo: sí, en Q4 en tarjetas de 16-24 GB (RTX 4080, 4090, 3090); en Q8 requiere 32 GB o más.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF; para mayor throughput, vLLM o TGI con los pesos originales en bfloat16 (no incluidos en este repositorio).
- Latencia y throughput: no disponibles en la información proporcionada; el autor afirma que el modelo es "más rápido" que el Qwen 3.8 27B base gracias a la reducción de tokens de pensamiento, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (nmonti917, GGUF) | ~26,9B | no disponible | Apache 2.0 | GGUF | Fine-tune "uncensored" con reducción de tokens de razonamiento; benchmarks solo del autor |
| Qwen 3.8 27B (base) | ~27B | no disponible | Apache 2.0 (según familia Qwen) | safetensors, GGUF | Modelo base de referencia; el autor afirma que este fine-tune lo supera en 7 benchmarks |
| Qwen 3.6 27B | ~27B | no disponible | Apache 2.0 (según familia Qwen) | safetensors, GGUF | Generación anterior; citado como referencia por el autor |
| Qwen 3.6-35B-A3B | 35B totales / 3B activos (MoE) | no disponible | Apache 2.0 (según familia Qwen) | safetensors, GGUF | Alternativa MoE con menor coste de inferencia por token activo |

No se dispone de datos independientes que permitan comparar rendimiento real entre estos modelos; las afirmaciones de superioridad proceden del autor del fine-tune.

## Limitaciones y advertencias

- Los benchmarks citados (ARC-C 735, ARC-E 880) proceden exclusivamente de la model card del autor y no han sido verificados de forma independiente; deben tomarse como indicativos.
- El modelo ha sido "abliterated"/"uncensored": se han eliminado los mecanismos de rechazo, lo que implica riesgo de generar contenido dañino, ofensivo o ilegal sin filtros. No es adecuado para aplicaciones orientadas al público sin moderación externa.
- Riesgo de alucinación inherente a los modelos de ~27B, agravado por el ajuste hacia escritura creativa y roleplay.
- La longitud de contexto no se especifica en la información disponible; no debe asumirse una ventana concreta sin verificarla.
- La calidad multilingüe en los 16 idiomas declarados no está verificada; el ajuste parece centrado en inglés.
- El repositorio pesa 492,8 GB y agrupa múltiples archivos; es necesario seleccionar la cuantización adecuada y verificar la integridad de cada archivo.
- La publicación la realiza el usuario nmonti917, no el autor original (DavidAU); conviene contrastar con el repositorio de origen antes de confiar en la procedencia.
- Aunque la licencia es Apache 2.0, deben revisarse las obligaciones de atribución y las posibles restricciones heredadas del modelo base Qwen.
- El uso de etiquetas promocionales ("AGI", "Turbo Brilliance 50x") no constituye evidencia técnica; trátese como marketing del autor.

## Enlaces

- Hugging Face: https://huggingface.co/nmonti917/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NEO-CODER-MAX-MTP-GGUF
- Modelo base en Hugging Face: https://huggingface.co/DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU
- Perfil del autor original: https://huggingface.co/DavidAU
- Colecciones del autor original: https://huggingface.co/DavidAU/collections
- FAQs del autor original: https://huggingface.co/DavidAU/support
- Variante Turbo Brilliance 27B Heretic v2: https://huggingface.co/DavidAU/Qwen3.8-27B-Ultimate-Heretic-Uncensored-Turbo-Brilliance-50x-AGI-NEO-GGUF
- Variante Turbo Brilliance 27B no-Heretic v1: https://huggingface.co/DavidAU/Qwen3.8-27B-Turbo-Brilliance-50X-Reasoning-Instruct-NEO-MAX-MTP-GGUF
- Variante 180B QNext Heretic v1: https://huggingface.co/DavidAU/Qwen3.8-Flash-Next-Abliterated-Uncensored-Turbo-Brilliance-50x-Reasoning-Instruct-GSQ-RCO-GGUF
- Variante 180B QNext no-Heretic v1: https://huggingface.co/DavidAU/Qwen3.8-Flash-Next-Turbo-Brilliance-50x-Reasoning-Instruct-GSQ-RCO-GGUF
- Colección Turbo Brilliance AI Constructs: https://huggingface.co/collections/DavidAU/turbo-brilliance-ai-constructs-50x-reasoning-instruct
