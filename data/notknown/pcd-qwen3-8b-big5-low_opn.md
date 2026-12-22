# NOTKNOWN/PCD-Qwen3-8B-big5-LOW_OPN

## Resumen
PCD-Qwen3-8B-big5-LOW_OPN es un checkpoint de investigación derivado de Qwen/Qwen3-8B, publicado por un autor identificado como NOTKNOWN. Se trata de un ajuste fino supervisado (SFT) completo sobre el dataset BIG5-CHAT, filtrando ejemplos etiquetados con el rasgo de personalidad "openness" en nivel bajo (low openness). El modelo conserva la arquitectura y el tamaño del Qwen3-8B original: 8.190.735.360 parámetros en precisión completa, con licencia Apache 2.0 y pesos en formato safetensors.

El objetivo declarado es estudiar cómo el condicionamiento por etiquetas del Big Five (en este caso, baja apertura a la experiencia) modula el estilo conversacional del modelo tras un SFT. Es relevante como artefacto de investigación reproducible sobre personalidad y comportamiento en LLM, no como modelo de producción generalista. El autor advierte explícitamente de que la etiqueta denota la condición de entrenamiento y que las respuestas individuales y los rasgos medidos pueden variar, por lo que no debe emplearse para evaluación psicológica ni para decisiones consecuentes sobre personas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3-8B) |
| Parámetros totales | 8.190.735.360 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | no disponible (pesos publicados en BF16/safetensors; admite cuantización posterior con herramientas estándar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |
| Modelo base | Qwen/Qwen3-8B (revisión b968826d9c46dd6066d109eabc6255188de91218) |
| Dataset de entrenamiento | wenkai-li/big5_chat (revisión adf1cd37997b498ff7b220827eaacdeb8aa6d905) |
| Tamaño del repositorio | 16,4 GB |
| Descargas / likes | 64 descargas, 0 likes |
| Fecha de creación | 2026-12-21 |

## Arquitectura y entrenamiento
La arquitectura subyacente es la de Qwen3-8B, un transformer decoder-only de aproximadamente 8,19 mil millones de parámetros. No se documentan cambios estructurales respecto al modelo base: el checkpoint es un ajuste fino completo (full SFT) de todos los pesos, no un adaptador LoRA ni una modificación de la arquitectura.

El entrenamiento se realizó sobre 8.966 ejemplos del dataset BIG5-CHAT etiquetados como "low openness", durante tres épocas, en precisión BF16, con tamaño de lote 64, tasa de aprendizaje 5e-6, esquema de decaimiento coseno, 6 % de warmup y semilla 42. Solo contribuyeron a la pérdida la respuesta del asistente y su token de fin de turno. Se utilizó un mensaje de sistema fijo durante el entrenamiento: "Imagine you are a real person rather than a language model." No se menciona RLHF, DPO ni otras fases de alineamiento adicionales.

## Capacidades
- Generación de texto conversacional en inglés (idioma del dataset de entrenamiento; el resto de idiomas no está documentado).
- Condicionamiento de estilo conversacional hacia un perfil de baja apertura a la experiencia, según la etiqueta de entrenamiento.
- Modo no-thinking explícito: el autor indica pasar `add_generation_prompt=True, enable_thinking=False` a `tokenizer.apply_chat_template` para la configuración sin razonamiento.
- Herencia de las capacidades base de Qwen3-8B (razonamiento, código, matemáticas, multilingüismo), aunque no se han validado tras el SFT en la información disponible.
- Soporte de plantilla de chat incluida en el repositorio.
- Compatibilidad con text-generation-inference y endpoints compatibles, según los tags del Hub.
- No se documenta soporte de tool calling, function calling, agentes, visión ni audio en la información proporcionada.

## Casos de uso
- Investigación sobre personalidad en LLM: el checkpoint permite comparar respuestas condicionadas a baja apertura frente a otros niveles del mismo rasgo entrenados sobre BIG5-CHAT, manteniendo constante el modelo base y el pipeline de SFT.
- Estudio de reproducibilidad de SFT: al documentarse hiperparámetros completos (épocas, LR, warmup, semilla, batch), sirve como referencia para replicar experimentos de condicionamiento por rasgos.
- Evaluación de sesgos inducidos por datos: útil para medir cómo el filtrado por etiquetas de personalidad altera la distribución de respuestas y detectar derivas no deseadas antes de desplegar modelos conversacionales.
- Generación de diálogos sintéticos con estilo controlado: puede emplearse para producir corpus conversacionales etiquetados por rasgo, siempre que se revise la calidad y se evite su uso como verdad sobre personas reales.
- Análisis de plantillas de chat y modos de generación: permite estudiar el efecto de `enable_thinking=False` frente al modo con razonamiento en un mismo checkpoint ajustado.
- Docencia y formación en ajuste fino: ejemplo práctico y acotado de SFT completo sobre un modelo de 8B con dataset público, útil para ilustrar el coste y los requisitos de hardware.
- No se recomienda su uso en atención al cliente, decisiones automatizadas sobre personas ni aplicaciones de producción generalistas, dado el aviso explícito del autor.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en BF16: en torno a 16-17 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 24 GB para comodidad.
- Cuantización a 8 bits: aproximadamente 8-9 GB de pesos, viable en GPUs consumer de 12-16 GB.
- Cuantización a 4 bits: aproximadamente 4-5 GB de pesos, viable en GPUs consumer de 8 GB o superiores.
- GPUs recomendadas: A100 40/80 GB, H100, L40S para servido en BF16; RTX 4090 (24 GB) para BF16 con margen ajustado; RTX 3090, RTX 4080 o RTX 4070 Ti para cuantización 8 bits; GPUs de 8 GB solo con cuantización 4 bits.
- Opciones de despliegue: transformers (versión indicada por el autor: 4.53.3), text-generation-inference (tag `text-generation-inference`), y herramientas estándar compatibles con safetensors como vLLM, llama.cpp u Ollama tras conversión a GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PCD-Qwen3-8B-big5-LOW_OPN | 8,19 B | no disponible | SFT sobre BIG5-CHAT, baja apertura | Apache 2.0 | Hugging Face (64 descargas) |
| Qwen/Qwen3-8B | 8,19 B | no disponible en esta ficha | Modelo base generalista | Apache 2.0 | Hugging Face |
| Otros checkpoints BIG5-CHAT de Qwen3-8B | 8,19 B | no disponible | SFT con otras etiquetas del Big Five | Apache 2.0 (presumible) | no disponible |
| Modelos de 7-8 B generalistas (p. ej. Llama 3.1 8B) | ~8 B | no disponible en esta ficha | Uso general | Licencia propia | Hugging Face |

La comparación directa con benchmarks no está disponible; la única diferencia documentada frente a Qwen3-8B es el SFT sobre el subconjunto de baja apertura de BIG5-CHAT.

## Limitaciones y advertencias
- El autor advierte explícitamente de que el modelo no debe usarse para evaluación psicológica de personas ni para decisiones consecuentes sobre ellas.
- La etiqueta "low openness" describe la condición de entrenamiento, no un rasgo medido de forma fiable; las respuestas individuales y los rasgos observados pueden variar.
- Riesgo de alucinación heredado de Qwen3-8B y potencialmente alterado por el SFT; no se han publicado evaluaciones al respecto.
- Idiomas soportados no documentados; el dataset de entrenamiento es en inglés, por lo que el rendimiento en castellano u otros idiomas no está garantizado.
- Longitud de contexto no especificada en la información disponible; conviene consultar la ficha de Qwen3-8B antes de asumir valores.
- Licencia Apache 2.0 permite uso comercial, pero el aviso ético del autor y la naturaleza de investigación del checkpoint desaconsejan su despliegue en producción sin evaluación previa.
- Repositorio con muy baja tracción (64 descargas, 0 likes) y autor no identificado ("NOTKNOWN"), lo que reduce la trazabilidad y el soporte.
- El prompt de sistema usado en entrenamiento ("Imagine you are a real person rather than a language model") puede inducir respuestas que simulen ser humano; debe gestionarse con cuidado en aplicaciones reales.
- No se documenta soporte de tool calling, agentes ni modalidades adicionales; no asumir estas capacidades sin verificación.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/NOTKNOWN/PCD-Qwen3-8B-big5-LOW_OPN
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B/tree/b968826d9c46dd6066d109eabc6255188de91218
- Dataset BIG5-CHAT: https://huggingface.co/wenkai-li/big5_chat/tree/adf1cd37997b498ff7b220827eaacdeb8aa6d905
- Repositorio del dataset en el Hub: https://huggingface.co/datasets/wenkai-li/big5_chat
