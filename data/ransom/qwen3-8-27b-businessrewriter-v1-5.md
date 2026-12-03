# Ransom/Qwen3.8-27B-BusinessRewriter-v1.5

## Resumen

Qwen3.8-27B BusinessRewriter-v1.5 es un ajuste fino (finetune) del modelo base Qwen/Qwen3.8-27B, desarrollado por el usuario Ransom, orientado a la reescritura editorial de textos de negocio. Su propósito es eliminar los clichés típicos de los modelos de lenguaje (muletillas como "delve" o "evolving landscape"), el abuso de viñetas en negrita y el tono corporativo rígido, sustituyéndolos por prosa humana concreta y directa, preservando íntegramente cifras, nombres, fechas y afirmaciones lógicas del texto original. El modelo se distribuye con licencia Apache-2.0 y está entrenado exclusivamente en inglés.

El modelo parte de una arquitectura híbrida Qwen3_5ForConditionalGeneration, que intercala capas Gated DeltaNet con capas de atención completa (Gated Full Attention) y MLPs SwiGLU. Cuenta con 27.320.697.856 parámetros totales (unos 27,3 mil millones), según los pesos en safetensors del repositorio, que ocupa 171,7 GB e incluye formatos MLX, safetensors y GGUF. El autor documenta un proceso de post-entrenamiento en tres etapas (CPT, SFT y DPO) con métricas de evaluación sobre 30 pasajes de negocios de autores no vistos durante el entrenamiento.

La relevancia del modelo radica en su enfoque medible: no se limita a un prompt de sistema, sino que modifica los pesos para corregir distribuciones estadísticas del texto (variación de longitud de frase, diversidad léxica, densidad de clichés) y reducir la hallucinación de cifras nuevas. Está pensado para equipos que necesitan generar o editar documentación corporativa, correos de dirección o borradores de marketing con un registro que suene humano y verificable.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3_5ForConditionalGeneration (Gated DeltaNet + Gated Full Attention + SwiGLU MLP) |
| Parámetros totales | 27.320.697.856 (27,3 mil millones) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (el repo incluye MLX, safetensors y GGUF; no se detallan los niveles concretos) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, MLX, GGUF |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura híbrida en la que se intercalan tres capas Gated DeltaNet por cada capa de Gated Full Attention, junto con MLPs SwiGLU. El autor señala que un LoRA estándar aplicado solo a la atención dejaría sin adaptar aproximadamente el 75 % de la mezcla de secuencias, por lo que el ajuste cubre las 12 familias de proyecciones lineales (`in_proj_qkv/z/a/b`, `out_proj`, `q/k/v/o_proj`, `gate/up/down_proj`), con 233,5 M de parámetros adaptados (0,85 % del total) en BF16 completo, usando `enable_thinking=False` y `completion_only_loss=True`.

El corpus de entrenamiento se construyó a partir de 103 obras de no ficción de negocios auditadas (93 para entrenamiento y 10 para evaluación con autores estrictamente no solapados), 385 párrafos analíticos cortos de 80 a 170 palabras y 50 borradores de negocios modernos sin clichés en 10 formatos corporativos habituales. Los pares de entrada (texto con clichés) y salida (texto limpio) se sintetizaron por retro-traducción con un 75 % de DeepSeek-V4.1-Flash y un 25 % de GLM-5.3-Flash, cubriendo cinco arquetipos de "slop", y se filtraron con comprobaciones deterministas de fuga de cifras y citas más una puerta de cero alucinaciones, dando 1.274 pares SFT verificados.

El post-entrenamiento consta de tres etapas: E1, CPT suave con r=32, α=64, unos 9,1 M de tokens y LR 6e-6 (eval_loss de 2,385 a 2,341); E2, SFT por retro-traducción con 1.274 pares, 3 épocas y LR 1,5e-5 (eval_loss 0,5701, 86,4 % de precisión de token); y E3, DPO anti-cliché con r=16, α=32, β=0,1, LR 2e-6 y 94 pares de contraste, anclado por KL al modelo fusionado de E2, con 86,7 % de precisión de recompensa en 3 min 25 s. La auditoría iterativa detectó seis fallos silenciosos, entre ellos la invención de citas directas (que bajó de 8/30 a 2/30 tras purgar pares con fugas) y la trampa de la decodificación greedy, que eleva la densidad de clichés de 0,43 a 1,39 por cada 1.000 palabras.

## Capacidades

- Reescritura editorial de prosa de negocios: transforma borradores con clichés de LLM en texto directo y concreto.
- Preservación de datos: mantiene cifras, nombres, fechas y afirmaciones lógicas del original, con verificación de no invención de números.
- Eliminación de formato inflado: reduce el abuso de viñetas en negrita y encabezados de informe robóticos (0,0 % de "Markdown bloat" en la evaluación).
- Ajuste de cadencia humana: aproxima la variación de longitud de frase (CV 0,515 frente a 0,567 humana) y la diversidad léxica (MATTR-50 0,816 frente a 0,818 humana).
- Generación de texto conversacional y de tipo text-generation, compatible con endpoints.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés.
- Modo thinking: el autor indica que se entrena con `enable_thinking=False`; no se documenta un modo de razonamiento explícito.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Reescritura de correos de dirección y comunicaciones internas: el modelo convierte borradores con tono corporativo rígido en mensajes directos, conservando las cifras y los compromisos mencionados, lo que encaja con su métrica de 0,0 % de invención de números en la evaluación.
- Limpieza de documentación de producto y notas de versión: permite pasar textos generados por otros modelos por un proceso de edición que elimina muletillas y viñetas redundantes sin alterar especificaciones técnicas ni fechas.
- Preparación de borradores de marketing y publicaciones para LinkedIn: el autor incluye ejemplos de este formato, y el modelo está ajustado para evitar la inercia de clichés en textos cortos.
- Edición de informes trimestrales y memorandos financieros: al preservar cifras y afirmaciones lógicas, resulta adecuado para reescribir secciones narrativas de informes donde la exactitud numérica es crítica.
- Post-procesado de salidas de otros LLM en pipelines editoriales: puede integrarse como etapa de "de-slopification" tras la generación automática, con decodificación por muestreo calibrado (temperature 0,7, top_p 0,92, min_p 0,06, repetition_penalty 1,05) para evitar la trampa de la decodificación greedy.
- Armonización de estilo en equipos de contenido: sirve para unificar el registro de textos redactados por distintas personas o herramientas antes de su publicación, manteniendo la diversidad léxica cercana a la humana.
- Adaptación de material formativo y artículos de blog corporativo: reescribe textos densos en jerga hacia prosa llana y autoritativa, útil para documentación dirigida a audiencias no técnicas.

## Benchmarks y rendimiento

Evaluación sobre 30 pasajes de negocios de autores estrictamente no vistos, con muestreo Min-P calibrado idéntico (temperature=0,7, top_p=0,92, min_p=0,06, repetition_penalty=1,05):

| Métrica | Slop de entrada | Base Qwen3.8-27B | v1.5 solo SFT | v1.5 SFT + DPO | Línea base humana |
|---|---:|---:|---:|---:|---:|
| Frases cliché / 1.000 palabras ↓ | 4,73 | 1,23 | 0,64 | 0,43 (−65 % vs Base) | 0,38 |
| Inflado de Markdown (%) ↓ | 23,3 % | 6,7 % | 0,0 % | 0,0 % | 10,0 % |
| Variación de longitud de frase (CV) → humano | 0,562 | 0,437 | 0,503 | 0,515 | 0,567 |
| Diversidad léxica (MATTR-50) → humano | 0,812 | 0,854 | 0,818 | 0,816 | 0,818 |
| Alucinación de números nuevos ↓ | — | 6,9 % | 0,0 % | 0,0 % | 0,0 % |
| Citas directas inventadas (de 30) ↓ | — | — | 4/30 | 2/30 (−75 % vs v1) | 0/30 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 27,3 mil millones de parámetros, en BF16 requeriría del orden de 55 GB solo para pesos, y en cuantizaciones de 8 y 4 bits bajaría aproximadamente a 27 GB y 14 GB respectivamente (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: no especificadas por el autor; por tamaño, un despliegue en BF16 encajaría en A100 80 GB o H100, y las cuantizaciones ligeras podrían caber en RTX 4090 (24 GB) o RTX 3090.
- ¿Cabe en GPU de consumo? No confirmado; probablemente solo con cuantización GGUF agresiva, dado el tamaño del modelo.
- Opciones de despliegue: el repositorio incluye pesos MLX (librería declarada), safetensors y GGUF, lo que sugiere compatibilidad con MLX en Apple Silicon y con llama.cpp/Ollama para los GGUF; no se documenta compatibilidad con vLLM o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B BusinessRewriter-v1.5 | 27,3 mil M | No disponible | Reescritura editorial de negocios (SFT + DPO) | Apache-2.0 | Hugging Face (MLX, safetensors, GGUF) |
| Qwen/Qwen3.8-27B (base) | 27,3 mil M | No disponible | Modelo generalista | No disponible en la información | Hugging Face |
| DeepSeek-V4.1-Flash | No disponible | No disponible | Generación general (usado para sintetizar pares) | No disponible | No disponible |
| GLM-5.3-Flash | No disponible | No disponible | Generación general (usado para sintetizar pares) | No disponible | No disponible |

No se dispone de datos de benchmarks comparativos frente a alternativas especializadas en reescritura editorial en la información proporcionada.

## Limitaciones y advertencias

- Idioma: entrenado y evaluado únicamente en inglés; su comportamiento en castellano u otros idiomas no está validado.
- Alucinación de citas: aunque se redujo un 75 % respecto a la versión v1, todavía se detectaron 2 citas directas inventadas de 30 pasajes en la evaluación; requiere revisión humana en textos con citas textuales.
- Decodificación: la decodificación greedy (argmax) provoca eco del texto de entrada y dispara la densidad de clichés de 0,43 a 1,39 por 1.000 palabras; es necesario usar muestreo calibrado.
- Sesgos: no se documentan auditorías de sesgo demográfico o cultural en la información disponible.
- Dominio: ajustado a formatos corporativos concretos (correo de dirección, LinkedIn, informes); su rendimiento fuera de ese registro no está medido.
- Contexto: la longitud máxima de contexto no se especifica, lo que impide planificar usos con documentos largos.
- Licencia: Apache-2.0 permite uso comercial, pero el modelo base Qwen3.8-27B podría tener condiciones adicionales no detalladas en la información disponible; conviene verificar la licencia del modelo base antes de producción.
- Tamaño del repositorio: 171,7 GB, lo que exige almacenamiento y ancho de banda considerables para su descarga y despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/Ransom/Qwen3.8-27B-BusinessRewriter-v1.5
- Documentación técnica del autor: `how-it-was-built.html` dentro del repositorio de Hugging Face (HTML autocontenido con diagramas SVG, auditorías de corpus y comparativas antes/después)
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B

Nota: los resultados de la búsqueda web recibidos (vídeos de Lil Tecca y la serie de televisión "Ransom") no guardan relación con este modelo y no se incluyen como enlaces relevantes.
