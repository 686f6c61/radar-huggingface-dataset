# nightmedia/Qwen3.8-27B-MindMeld

## Resumen

Qwen3.8-27B-MindMeld es un modelo de lenguaje de 27.781 millones de parámetros fruto de un merge de múltiples modelos de la familia Qwen3.5/Qwen3.6/Qwen3.8, desarrollado por nightmedia, un laboratorio independiente con sede en Montana (EE. UU.). El modelo combina tres merges previos (Qwen3.6-27B-Seven, Qwen3.8-27B-Brainwaves y schneewolflabs/B1-27B) y, a su vez, integra el linaje de más de una quincena de modelos participantes, incluyendo variantes orientadas a escritura creativa, razonamiento, código y versiones "uncensored" o "heretic".

El modelo se distribuye con licencia Apache 2.0, soporta cuatro idiomas (inglés, chino, japonés y español) y está etiquetado como image-text-to-text, aunque la model card no documenta explícitamente un codificador visual. Su pipeline declarado y sus tags apuntan a un uso orientado a razonamiento con cadena de pensamiento larga (long-CoT), escritura creativa y roleplay, con ventanas de contexto que el autor cita como 256k y hasta 1M de tokens.

La relevancia de este modelo es doble: por un lado, ejemplifica la práctica del merge de modelos (mergekit) como técnica para combinar capacidades de especializaciones dispares; por otro, incluye datos de cuantización propios (mxfp8, qx86-hi, qx64-hi, mxfp4) con métricas de perplejidad, memoria pico y throughput, lo que facilita evaluar su despliegue en hardware limitado. No obstante, se trata de un modelo experimental con solo 59 descargas y 3 likes en el momento de la ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5/Qwen3.6/Qwen3.8, según tags); detalles exactos no disponibles |
| Parametros totales | 27.781.427.952 (27,78 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 256k y 1M tokens citados en tags; no confirmado en model card |
| Tipos de cuantizacion | bf16, mxfp8, qx86-hi, qx64-hi, q6-hi, mxfp4, MLX (qx64-hi-mlx) |
| Idiomas soportados | en, zh, ja, es |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers); se menciona MLX para cuantización qx64-hi-mlx |

Otros datos: tamaño del repositorio 55,6 GB; pipeline image-text-to-text; creado el 2026-09-24 y actualizado el 2026-09-25.

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de la pertenencia a la familia Qwen3.5/Qwen3.6/Qwen3.8 y del uso de mergekit para combinar pesos. El modelo es un merge de tres modelos base (nightmedia/Qwen3.6-27B-Seven, nightmedia/Qwen3.8-27B-Brainwaves y schneewolflabs/B1-27B), que a su vez proceden de un conjunto de al menos 17 modelos participantes con especializaciones diversas: escritura creativa (Wichtel, Tess-4, Fable), código (MusaCoder), razonamiento y cadenas de pensamiento largas, destilación de Claude 4.6 y variantes sin censura (Heretic, Uncensored).

No se especifican en la model card el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. Los tags mencionan SFT y LoRA, lo que sugiere que algunos de los modelos participantes se ajustaron con instrucciones y adaptadores de bajo rango, pero no hay cifras concretas. La innovación técnica destacable es la propia estrategia de merge multi-fuente y la publicación de métricas de cuantización propias (perplejidad, memoria pico y tokens por segundo) para distintas precisiones, incluyendo formatos de bloques como mxfp4 y mxfp8.

## Capacidades

- Generación de texto conversacional e instruccional en inglés, chino, japonés y español.
- Razonamiento con cadena de pensamiento larga (long-CoT), con etiquetas think según los tags de razonamiento.
- Generación de código, con soporte declarado para casos de uso de programación.
- Matemáticas y STEM, según los tags del modelo.
- Escritura creativa: ficción, ciencia ficción, generación de tramas y subtramas, continuación de escenas, narración vívida y roleplay.
- Destilación de estilo Claude 4.6 (tag claude-distillation) en parte del linaje.
- Capacidad multimodal declarada por el pipeline image-text-to-text, aunque no se documenta el codificador visual ni los formatos de imagen admitidos.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita, aunque el long-CoT lo hace plausible.
- Ventana de contexto extendida (256k y 1M tokens citados en tags).

## Casos de uso

- Escritura de ficción larga y novelas por entregas: el modelo está entrenado y fusionado con especializaciones en narrativa, generación de tramas y continuación de escenas, y su contexto extendido permite mantener coherencia argumental y de personajes a lo largo de decenas de miles de tokens.
- Roleplay y simulación de personajes: los tags de roleplaying y la destilación de estilos conversacionales (Claude 4.6) lo orientan a diálogos multi-turno con personalidad consistente, útil en prototipos de agentes conversacionales o videojuegos narrativos.
- Asistencia a la escritura técnica y creativa en español: al declarar soporte de español, puede emplearse para redacción, reescritura y corrección de estilo en equipos hispanohablantes, aunque la calidad relativa frente al inglés no está documentada.
- Generación de código en entornos de desarrollo: los tags de coding y el linaje con MusaCoder permiten usarlo como asistente de programación en tareas de autocompletado y explicación de código, integrándolo vía transformers o endpoints compatibles.
- Razonamiento matemático y STEM como apoyo educativo: con long-CoT puede desglosar problemas paso a paso, útil en herramientas de tutoría o generación de explicaciones didácticas.
- Despliegue en hardware de consumo mediante cuantización: las variantes mxfp4 (21,30 GB de memoria pico) y qx64-hi (27,03 GB) permiten ejecutar el modelo en estaciones con 32-64 GB de memoria unificada o GPU, como un MacBook Pro de 128 GB, que es precisamente el hardware del laboratorio autor.
- Investigación sobre merges de modelos: sirve como caso de estudio reproducible para analizar cómo el merge multi-fuente afecta a benchmarks y perplejidad en distintas cuantizaciones.

## Benchmarks y rendimiento

La model card incluye resultados de benchmarks de conocimiento y razonamiento para distintas cuantizaciones del modelo (valores normalizados entre 0 y 1):

| Cuantización | ARC | ARC/e | BoolQ | HSWAG | OBKQA | PIQA | Wino |
|---|---|---|---|---|---|---|---|
| bf16 | 0,742 | 0,897 | 0,913 | 0,840 | 0,514 | 0,834 | 0,791 |
| mxfp8 | 0,743 | 0,899 | 0,911 | 0,835 | 0,516 | 0,836 | 0,792 |
| q8-hi | 0,744 | 0,894 | 0,912 | 0,840 | 0,514 | 0,834 | 0,791 |
| qx86-hi | 0,743 | 0,896 | 0,910 | no disponible | no disponible | no disponible | no disponible |
| q6-hi | 0,741 | 0,896 | 0,909 | no disponible | no disponible | no disponible | no disponible |
| qx64-hi | 0,747 | 0,899 | 0,907 | no disponible | no disponible | no disponible | no disponible |
| mxfp4 | 0,739 | 0,891 | 0,916 | 0,827 | 0,522 | 0,826 | 0,790 |

Métricas de eficiencia por cuantización:

| Cuantización | Perplejidad | Memoria pico | Tokens/s |
|---|---|---|---|
| bf16 | 3,693 ± 0,022 | 60,75 GB | 235 |
| mxfp8 | 3,733 ± 0,023 | 34,74 GB | 186 |
| qx86-hi | 3,697 ± 0,022 | 33,25 GB | 187 |
| qx64-hi | 3,713 ± 0,023 | 27,03 GB | 190 |
| mxfp4 | 3,813 ± 0,023 | 21,30 GB | 191 |

No se han publicado resultados de MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM estimada en bf16: 60,75 GB de memoria pico; requiere GPU de 80 GB (A100, H100) o memoria unificada de al menos 64-128 GB.
- VRAM estimada en mxfp8: 34,74 GB; encaja en A100 40 GB, L40S 48 GB o dos RTX 4090 de 24 GB.
- VRAM estimada en qx86-hi: 33,25 GB; similar al caso anterior.
- VRAM estimada en qx64-hi: 27,03 GB; viable en una RTX 4090 de 24 GB solo con margen ajustado, mejor en A6000 48 GB o memoria unificada de 32 GB o más.
- VRAM estimada en mxfp4: 21,30 GB; cabe en una RTX 4090 de 24 GB y en Mac con 32 GB de memoria unificada.
- Throughput medido: 235 tokens/s en bf16, 186 en mxfp8, 187 en qx86-hi, 190 en qx64-hi y 191 en mxfp4 (condiciones de medida no especificadas).
- Opciones de despliegue: transformers (librería declarada), endpoints compatibles, MLX para la variante qx64-hi-mlx. No se confirma soporte de vLLM, llama.cpp, Ollama o TGI.
- El laboratorio autor ejecuta el modelo en un MacBook Pro de 128 GB, lo que confirma viabilidad en memoria unificada Apple.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.8-27B-MindMeld | 27,78B | 256k-1M (según tags) | Apache 2.0 | Merge experimental, 59 descargas |
| nightmedia/Qwen3.8-27B-Brainwaves | 27B (aprox.) | no disponible | no disponible | Modelo base del merge |
| schneewolflabs/B1-27B | 27B (aprox.) | no disponible | no disponible | Modelo base del merge |
| nightmedia/Qwen3.6-27B-Seven | 27B (aprox.) | no disponible | no disponible | Modelo base del merge |

No se dispone de datos de benchmarks comparativos con modelos externos de la misma categoría (por ejemplo, Qwen3 oficial de 27B) en la información proporcionada, por lo que la comparativa se limita a los modelos del propio linaje.

## Limitaciones y advertencias

- Modelo experimental con muy baja adopción (59 descargas, 3 likes); no hay validación independiente de sus capacidades.
- El pipeline declarado es image-text-to-text, pero la model card no documenta codificador visual, resolución de imagen ni formatos admitidos; la capacidad multimodal no está verificada.
- El contexto de 256k y 1M tokens aparece solo en tags, sin confirmación en la model card ni pruebas de degradación a larga distancia.
- El linaje incluye variantes "uncensored" y "heretic", lo que puede aumentar el riesgo de contenido inapropiado o de menor alineación de seguridad en producción.
- Riesgo de alucinación no cuantificado; no se publican evaluaciones de veracidad ni de sesgos.
- Los benchmarks publicados (ARC, BoolQ, HSWAG, PIQA, Wino) son de conocimiento general y no cubren código, matemáticas ni calidad conversacional.
- Las métricas de perplejidad y throughput se midieron en condiciones no especificadas (hardware, prompts, longitud), por lo que no son directamente comparables con otras publicaciones.
- La licencia Apache 2.0 permite uso comercial, pero al ser un merge de modelos de terceros conviene verificar las licencias de todos los modelos participantes antes de un despliegue comercial.
- Soporte multilingüe declarado para en, zh, ja y es, sin datos de calidad por idioma; el español podría tener un rendimiento inferior al inglés.
- No se confirma soporte de tool calling ni de despliegue en vLLM, llama.cpp u Ollama.

## Enlaces

- Hugging Face: https://huggingface.co/nightmedia/Qwen3.8-27B-MindMeld
- Modelo base: https://huggingface.co/nightmedia/Qwen3.6-27B-Seven
- Modelo base: https://huggingface.co/nightmedia/Qwen3.8-27B-Brainwaves
- Modelo base: https://huggingface.co/schneewolflabs/B1-27B
- Modelo participante: https://huggingface.co/nbeerbower/Wichtel-Qwen3.6-27B
- Modelo participante: https://huggingface.co/trohrbaugh/Qwen3.8-27B-heretic-ara
- Modelo participante: https://huggingface.co/DavidAU/Qwen3.8-27B-Cold-Fusion-GAIN-V1.1
- Modelo participante: https://huggingface.co/DavidAU/Qwen3.6-27B-V1.1-FF711-Darker-Hero-GAIN-H2.0
- Modelo participante: https://huggingface.co/nightmedia/Qwen3.8-27B-Cold-Fusion-FF711-Darker-Hero-GAIN-B
- Modelo participante: https://huggingface.co/migtissera/Tess-4-27B
- Modelo participante: https://huggingface.co/nbeerbower/CHUD-Qwen3.6-27B
- Modelo participante: https://huggingface.co/nbeerbower/Elster-Qwen3.6-27B
- Modelo participante: https://huggingface.co/MooreThreads/MusaCoder-27B
- Modelo participante: https://huggingface.co/DavidAU/Qwen3.5-27B-Claude-4.6-OS-INSTRUCT
- Modelo participante: https://huggingface.co/DavidAU/Qwen3.6-27B-Heretic2-Uncensored-Finetune-Thinking
- Modelo participante: https://huggingface.co/armand0e/Qwen3.6-27B-Fable-5-Experimental
- Modelo participante: https://huggingface.co/DavidAU/Qwen3.5-27B-Polar-Rev1-Uncensored-Heretic
- Modelo participante: https://huggingface.co/DavidAU/Qwen3.6-27B-F451-AND-TRI-Polar-Ultra-Pro-Writer-Uncensored-Heretic
- Modelo participante: https://huggingface.co/nightmedia/Qwen3.6-27B-Architect-Polaris2-Fable-B
- Modelo participante: https://huggingface.co/nightmedia/Qwen3.6-27B-Architect-Polaris-Fable-F451
