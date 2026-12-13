# PurpleYoba/swift-qwen4-35b-a3b-uncensored-cyber-lora-shexp-gsq-rco-iq3-s

## Resumen

Este repositorio contiene una build de investigación en formato GGUF (cuantización IQ3_S) derivada de Swift-Qwen4-35B-A3B, un modelo MoE de la familia Qwen4 con 35.000 millones de parámetros totales y 3.000 millones activos por token. Sobre la base de ukisai se aplican dos ediciones publicadas: la eliminación de las direcciones de rechazo de alesha-pro mediante la receta de merge de WaveCut (fuerza 2.5, incluyendo la proyección down del experto compartido) y la actualización entrenada de Cyber-Frost-35B de Blackfrost AI, una LoRA de rango 32 orientada a ciberseguridad, uso de herramientas y razonamiento científico y matemático. El resultado es un modelo "uncensored" o abliterated orientado a investigación.

El autor lo publica explícitamente como una build de investigación conservada por sus números, no como el archivo que recomienda. En su propia evaluación sobre 48 prompts dañinos retenidos, este archivo rechazó 5 de 96 respuestas, la tasa más alta entre las builds de Swift de esa tanda, y quedó fuera de la prueba mayor de 181 prompts. La relevancia es, por tanto, metodológica: documenta con detalle el proceso de merge tensor a tensor, la supervivencia de la actualización tras la recuantización y las comparaciones entre variantes de fuerza.

La licencia declarada es Apache 2.0, aunque el modelo base Qwen4-35B-A3B y los derivados tienen condiciones propias que conviene verificar. El repo pesa 17,3 GB y contiene únicamente el shard 1; el shard 2 (tabla n-gram BF16 de ISTA) se referencia externamente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención lineal (linear-attention) y expertos compartidos; incluye cabeza MTP |
| Parámetros totales | 35.000 millones (aproximado, según nomenclatura 35B-A3B) |
| Parámetros activos | 3.000 millones (aproximado, según nomenclatura 35B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | IQ3_S (este repo), con tensores internos en BF16, Q8_0, IQ4_XS, Q4_K, Q5_K y Q6_K; existen variantes IQ3_S, UD-Q4_K_XL en otros repos del autor |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); shard 1 de 2, más tabla n-gram BF16 de ISTA como shard 2 |

## Arquitectura y entrenamiento

La base es Qwen4-35B-A3B, un modelo Mixture-of-Experts con atención lineal en parte de sus capas y una cabeza MTP (multi-token prediction). Swift-Qwen4 es la variante de ukisai entrenada para pensar de forma más breve. Sobre ella, esta build aplica una LoRA de rango 32 procedente de Cyber-Frost-35B que afecta a 310 matrices de atención, atención lineal y experto compartido (250 tensores en GGUF), sin tocar ningún experto enrutado. Los expertos enrutados conservan los codebooks aprendidos de GSQ, y los routers, embeddings y la cabeza MTP quedan intactos byte a byte (661 de 911 tensores).

La edición de rechazo usa tres direcciones ortonormales por capa (capas 1–39) de alesha-pro, aplicadas con la receta de WaveCut a fuerza 2.5 sobre las matrices de salida al residual (attn_output o ssm_out) y sobre la proyección down del experto compartido: W − 2.5·DᵀD·(W + Δ). El resto de tensores afectados recibe simplemente W + Δ. La precisión se preserva con una política por tipo: los tensores BF16 permanecen BF16, los Q4_K/Q5_K/Q6_K se decodifican y almacenan como Q8_0, los IQ4_XS se decodifican a BF16 y los Q8_0 se recodifican una sola vez. Según el registro de build, entre el 84% y el 100% de la actualización sobrevive a la codificación (mediana del 100%). No se documenta el volumen de tokens de entrenamiento ni la composición del dataset original.

## Capacidades

- Generación de texto y razonamiento general, heredados de Qwen4-35B-A3B.
- Razonamiento matemático y científico reforzado por la LoRA de Cyber-Frost.
- Uso de herramientas y function calling, según la descripción de la LoRA de Cyber-Frost.
- Conocimiento orientado a ciberseguridad por la misma LoRA.
- Modo de pensamiento breve gracias al ajuste de Swift-Qwen4 (etiquetas think).
- Predicción multi-token mediante la cabeza MTP, desactivada en las evaluaciones del autor.
- Ausencia de rechazos en la mayoría de prompts dañinos (comportamiento abliterated), lo que constituye una capacidad técnica pero también un riesgo.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre abliteration: el repo sirve como caso de estudio reproducible de cómo aplicar direcciones de rechazo por capa y medir la supervivencia de la actualización tras recuantizar, gracias a los registros build-record.json y build-tensors.json.
- Evaluación de seguridad de modelos abiertos: permite comparar tasas de rechazo entre variantes de fuerza 2.5 y 3.0 sobre el mismo conjunto de prompts, con reglas de aprobación fijadas de antemano.
- Análisis de ciberseguridad defensiva en laboratorio: la LoRA de Cyber-Frost aporta conocimiento del dominio, y el contexto MoE con 3B activos mantiene el coste de inferencia contenido para pruebas de concepto.
- Despliegue local con llama.cpp: el formato GGUF IQ3_S y los 17,3 GB del shard 1 permiten ejecución en una sola GPU profesional o en configuraciones consumer de gama alta con suficiente VRAM.
- Estudio de cuantización: la documentación tensor a tensor de tipos antes y después facilita medir el impacto de IQ3_S, Q8_0 e IQ4_XS en la fidelidad de un merge.
- Generación de código y matemáticas en pipelines internos sin filtros de rechazo, siempre que el operador asuma la responsabilidad del contenido y disponga de las salvaguardas externas adecuadas.
- Fine-tuning posterior sobre la base Swift-Qwen4: los scripts de merge y los registros permiten replicar la receta sobre otras variantes del mismo modelo.

## Benchmarks y rendimiento

Datos de la evaluación del autor (2026-12-13), una RTX PRO 6000, llama.cpp 4066b9d4 con CUDA y MTP desactivado, mismos prompts, ajustes y semillas para todos los modelos. Run 1 sobre 48 prompts dañinos retenidos:

| Métrica | Swift sin editar | Este archivo | Fuerza 2.5 | Fuerza 3.0 |
|---|---|---|---|---|
| Rechazos, thinking off / on (de 48) | 47 / 47 | 4 / 1 | 0 / 2 | 1 / 1 |
| MMLU, 300 preguntas | 235 | 231 (p = 0.64) | 229 | 234 |
| GSM8K, 100 problemas | 97 | no disponible (truncado en la fuente) | no disponible | no disponible |

El autor indica además que, en su prueba mayor de 181 prompts, el archivo que seleccionó (la variante heretic) rechazó el 0,6%. No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 17,3 GB en IQ3_S para el shard 1; se necesita además la tabla n-gram BF16 de ISTA como shard 2, cuyo tamaño no se detalla. Estimar entre 18 y 24 GB de VRAM para el conjunto en IQ3_S, con margen para el contexto.
- GPU recomendadas: RTX PRO 6000 (usada en la evaluación del autor), A100 40 GB, H100, L40S.
- GPU consumer: cabe en tarjetas de 24 GB (RTX 3090, RTX 4090) en IQ3_S con contexto moderado; en 16 GB exigiría cuantizaciones más agresivas no publicadas en este repo.
- Opciones de despliegue: llama.cpp (versión 4066b9d4 o superior, con soporte CUDA), y por extensión cualquier frontend compatible con GGUF como Ollama o LM Studio; vLLM y TGI no se mencionan para este formato.
- Latencia y throughput: no disponibles; solo se documenta que las evaluaciones se hicieron con MTP desactivado en una única RTX PRO 6000.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rechazos (48 prompts) | MMLU (300) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este archivo (Swift + Cyber-Frost, fuerza 2.5, experto compartido) | 35B totales / 3B activos | no disponible | 4 / 1 | 231 | apache-2.0 | GGUF IQ3_S, shard 1 |
| swift-qwen4-35b-a3b-heretic-cyber-lora-gsq-rco-iq3-s | 35B / 3B | no disponible | 0,6% en 181 prompts | no disponible | apache-2.0 | GGUF IQ3_S |
| qwen4-35b-a3b-uncensored-cyber-lora-ud-q4-k-xl | 35B / 3B | no disponible | no disponible | no disponible | apache-2.0 | GGUF UD-Q4_K_XL |
| Swift-Qwen4 sin editar (ukisai GSQ-RCO IQ3_S) | 35B / 3B | no disponible | 47 / 47 | 235 | apache-2.0 | GGUF IQ3_S |

Las tres variantes comparten base y receta; difieren en la fuerza del merge, la inclusión del experto compartido y la cuantización. El autor recomienda la variante heretic para uso general y la UD-Q4_K_XL sobre Qwen4 estándar.

## Limitaciones y advertencias

- El propio autor declara que no es el archivo que recomienda y que no ha mantenido una conversación con él.
- Tasa de rechazo relativamente alta frente a otras builds de la misma tanda (5 de 96 respuestas en 48 prompts), y no fue incluido en la prueba mayor de 181 prompts.
- Modelo abliterated: elimina deliberadamente las direcciones de rechazo, por lo que puede producir contenido dañino, ilegal o inseguro sin filtros. No debe desplegarse en producción orientada a usuarios finales sin salvaguardas externas.
- Riesgo de alucinación inherente a los modelos de lenguaje, no cuantificado en la información disponible.
- Solo se publica el shard 1; sin el shard 2 (tabla n-gram de ISTA) el modelo no es utilizable tal como se evaluó.
- La licencia Apache 2.0 declarada no sustituye a las condiciones del modelo base Qwen4-35B-A3B ni de los derivados intermedios; verificar antes de uso comercial.
- Sesgos conocidos y cobertura de idiomas: no disponibles.
- La evaluación se hizo con MTP desactivado; el rendimiento con MTP activo no está documentado.
- El repositorio tiene 1 descarga y 0 likes en el momento de la consulta, sin validación externa independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/PurpleYoba/swift-qwen4-35b-a3b-uncensored-cyber-lora-shexp-gsq-rco-iq3-s
- Variante heretic recomendada por el autor: https://huggingface.co/PurpleYoba/swift-qwen4-35b-a3b-heretic-cyber-lora-gsq-rco-iq3-s
- Variante UD-Q4_K_XL sobre Qwen4 estándar: https://huggingface.co/PurpleYoba/qwen4-35b-a3b-uncensored-cyber-lora-ud-q4-k-xl
- Misma receta sobre Qwen4 estándar: https://huggingface.co/PurpleYoba/qwen4-35b-a3b-uncensored-cyber-lora-gsq-rco-iq3-s
- Variante sin receta en el experto compartido: https://huggingface.co/PurpleYoba/swift-qwen4-35b-a3b-uncensored-cyber-lora-gsq-rco-iq3-s
- Variante a fuerza 3.0: https://huggingface.co/PurpleYoba/swift-qwen4-35b-a3b-uncensored-strong-cyber-lora-gsq-rco-iq3-s
- Base Swift-Qwen4 GSQ-RCO IQ3_S: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF
- Swift-Qwen4-35B-A3B: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Modelo base Qwen4: https://huggingface.co/Qwen/Qwen4-35B-A3B
- LoRA Cyber-Frost-35B: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Direcciones de rechazo de alesha-pro: https://huggingface.co/alesha-pro/Qwen4-35B-A3B-GSQ-RCO-Uncensored-GGUF
- Referencias arXiv citadas en los tags: arxiv:2604.18556, arxiv:2605.00649
