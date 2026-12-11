# SicariusSicariiStuff/Dusk_Rainbow

## Resumen
Dusk_Rainbow es un modelo de lenguaje de 8.030 millones de parámetros derivado de Llama 3, desarrollado por SicariusSicariiStuff y publicado en agosto de 2024. Se trata de un fine-tune orientado a escritura creativa, narrativa de ficción y roleplay, construido sobre el merge EtherealRainbow-v0.3-8B de Invisietch. El modelo se entrenó con una fracción (16 millones de tokens) de los datos de prueba del proyecto LLAMA-3_8B_Unaligned, lo que le confiere un carácter explícitamente "uncensored" (nivel de censura declarado de 9,1 sobre 10).

Su relevancia radica en su enfoque en la calidad de la prosa y la adherencia a instrucciones de formato narrativo, como la longitud de párrafo, un aspecto poco trabajado en fine-tunes genéricos. El autor declara explícitamente que no se emplearon modelos de API como ChatGPT o Claude para generar los datos adicionales, con el objetivo de reducir el llamado "slop" (texto repetitivo y sesgado típico de los modelos comerciales).

Es un modelo monolingüe en inglés, con licencia Llama 3, pesos en bfloat16 y safetensors, y un tamaño de repositorio de 16,1 GB. No está pensado para tareas de razonamiento técnico, código o matemáticas, sino para generación de ficción y conversación de rol.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3) |
| Parámetros totales | 8.030.277.632 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | FP16 (original), GGUF (estáticos, iMatrix, High-Attention, iMatrix-High-Attention), EXL2 (3.0, 4.0 y 5.0 bpw) |
| Idiomas soportados | inglés (en) |
| Licencia | Llama 3 |
| Formato de pesos | safetensors (bfloat16), GGUF, EXL2 |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura estándar de Llama 3 para 8B: transformer decoder-only con atención multi-cabeza agrupada (GQA), normalización RMSNorm y activación SwiGLU. No incorpora innovaciones arquitectónicas propias; la singularidad reside en el proceso de ajuste. La base es EtherealRainbow-v0.3-8B, un merge de merges creado por Invisietch, sobre el que se aplicó un fine-tune con 16 millones de tokens de datos adicionales procedentes del proyecto LLAMA-3_8B_Unaligned.

El autor no detalla la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO. Sí especifica que los datos adicionales fueron generados sin recurrir a APIs de modelos comerciales, y que el objetivo del entrenamiento era mejorar la adherencia a instrucciones de formato narrativo (longitud de párrafo, estructura de historia) y reducir la repetición léxica. No se han publicado detalles sobre el número total de tokens de entrenamiento ni sobre la mezcla de datos.

## Capacidades
- Generación de texto narrativo y ficción: escritura de relatos, novelas y escenas descriptivas con control de longitud de párrafo.
- Roleplay y conversación de personaje: mantiene personajes consistentes en diálogos multi-turno.
- Escritura creativa sin censura: el autor declara un nivel de censura muy bajo (9,1/10), orientado a contenido adulto o sensible.
- Adherencia a instrucciones de formato: destaca en el cumplimiento de indicaciones sobre estructura y extensión de párrafos.
- Generación de texto general: tareas de escritura no especializada en inglés.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, matemáticas, código, visión ni audio.

## Casos de uso
- Escritura de ficción por entregas: el modelo mantiene coherencia narrativa y controla la longitud de párrafo, lo que facilita la producción de capítulos con formato consistente en pipelines editoriales.
- Roleplay conversacional: adecuado para personajes con personalidad definida en chats multi-turno, gracias a su ajuste específico en roleplaying y su baja censura.
- Generación de escenas de ficción adulta: su nivel de censura muy bajo permite abordar temáticas que otros modelos rechazan, útil para editoriales de nicho.
- Asistencia a guionistas y novelistas: generación de borradores de diálogo y descripciones con un estilo menos repetitivo que los fine-tunes basados en datos de API.
- Creación de contenido para juegos de rol de mesa: generación de trasfondos, descripciones de PNJ y respuestas de narrador en partidas asistidas por IA.
- Prototipado de narrativa interactiva: integración en motores de ficción interactiva donde se requiere texto variado y sin filtros moralizantes.
- Fine-tune base para proyectos de escritura: al ser un modelo de 8B con licencia Llama 3, sirve como punto de partida para ajustes posteriores en dominios narrativos específicos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El autor únicamente reporta una puntuación subjetiva de censura de 9,1 sobre 10 (donde 10 equivale a ausencia total de censura), sin métricas estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware
- VRAM estimada para inferencia en FP16: aproximadamente 16 GB solo para pesos, más overhead de contexto; se recomienda 24 GB o más.
- Cuantización GGUF Q4_K_M: en torno a 5-6 GB de VRAM, apta para GPU de consumo.
- Cuantización EXL2 4.0 bpw: aproximadamente 5 GB, orientada a ExLlamaV2.
- GPU recomendadas: RTX 4090 (24 GB) para FP16 con contexto moderado; RTX 3090, 4080 o 4070 Ti Super para cuantizaciones GGUF/EXL2; A100 o H100 para despliegue en producción a mayor escala.
- Cabe en GPU de consumo: sí, en cuantizaciones GGUF y EXL2 de 4-5 bpw en tarjetas de 8 GB o más.
- Opciones de despliegue: llama.cpp, Ollama, text-generation-webui, ExLlamaV2 (para EXL2), vLLM y TGI para FP16.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dusk_Rainbow | 8,03B | no disponible | Escritura creativa y roleplay sin censura | Llama 3 | Hugging Face |
| EtherealRainbow-v0.3-8B | 8B (aprox.) | no disponible | Merge base para fine-tunes creativos | no disponible | Hugging Face |
| LLAMA-3_8B_Unaligned | 8B (aprox.) | no disponible | Fine-tune sin censura | no disponible | Hugging Face |
| Llama 3 8B (base) | 8,03B | 8.192 tokens (estándar Llama 3) | Modelo generalista | Llama 3 | Meta y Hugging Face |

La comparativa se limita a los modelos citados en la propia model card y a la base Llama 3. No se dispone de datos de rendimiento comparativo entre ellos.

## Limitaciones y advertencias
- Sesgos conocidos: al ser un fine-tune sobre Llama 3 con datos no documentados, puede heredar sesgos del modelo base y de los datos de ajuste; no se han publicado evaluaciones de sesgo.
- Riesgo de alucinación: elevado en tareas factuales, ya que el modelo está optimizado para ficción y no para precisión factual.
- Limitaciones de idioma: solo inglés; no se garantiza un rendimiento aceptable en castellano u otros idiomas.
- Restricciones de licencia: licencia Llama 3, que impone condiciones de uso comercial, límites de usuarios mensuales para ciertos despliegues y obligaciones de atribución; revisar los términos antes de uso en producción.
- Contenido sensible: el modelo está diseñado explícitamente para baja censura, por lo que puede generar contenido adulto, violento u ofensivo sin filtros; requiere moderación adicional en entornos públicos.
- Contexto: no se especifica la longitud de contexto soportada; se asume la de Llama 3, pero no está confirmado.
- Datos de entrenamiento: la composición del dataset de 16 millones de tokens no está documentada, lo que dificulta evaluar riesgos de contaminación o sesgo.
- Sin benchmarks: no hay métricas objetivas publicadas que permitan comparar su calidad frente a alternativas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/SicariusSicariiStuff/Dusk_Rainbow
- Cuantizaciones GGUF estáticas: https://huggingface.co/SicariusSicariiStuff/Dusk_Rainbow_GGUFs
- Cuantizaciones iMatrix GGUF (bartowski): https://huggingface.co/bartowski/Dusk_Rainbow-GGUF
- Cuantizaciones High-Attention: https://huggingface.co/SicariusSicariiStuff/Dusk_Rainbow_GGUF_HA
- Cuantizaciones iMatrix-High-Attention: https://huggingface.co/SicariusSicariiStuff/Dusk_Rainbow_HA_NL
- EXL2 3.0 bpw: https://huggingface.co/SicariusSicariiStuff/Dusk_Rainbow-EXL2-3.0-bpw
- EXL2 4.0 bpw: https://huggingface.co/SicariusSicariiStuff/Dusk_Rainbow-EXL2-4.0-bpw
- Modelo base EtherealRainbow-v0.3-8B: https://huggingface.co/invisietch/EtherealRainbow-v0.3-8B
- Proyecto LLAMA-3_8B_Unaligned: https://huggingface.co/SicariusSicariiStuff/LLAMA-3_8B_Unaligned
- Merge Wingless_Imp_8B: https://huggingface.co/SicariusSicariiStuff/Wingless_Imp_8B
- Apoyo al autor (Ko-fi): https://ko-fi.com/sicarius
