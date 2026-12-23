# ZenxPrince/ZenxPrince-Vyas-Claude-4.6-Heretic-Unbound-Mind

## Resumen

ZenxPrince-Vyas-Claude-4.6-Heretic-Unbound-Mind es un ajuste fino (fine-tune) del modelo Qwen3.5-4B en su variante "heretic" (coder3101/Qwen3.5-4B-heretic), desarrollado por el usuario ZenxPrince. Se trata de un modelo multimodal de 4.539 millones de parámetros (aproximadamente 4,5B) orientado a generación creativa, escritura de ficción, roleplay y continuidad de escenas, con un enfoque explícito de "uncensored" y "abliterated" que elimina las negativas de seguridad del modelo original.

El modelo hereda la arquitectura híbrida de Qwen3.5, que combina Gated Delta Networks (atención lineal) con atención con compuertas y FFN, junto con un codificador de visión para tareas image-text-to-text. El ajuste se realizó mediante Unsloth sobre cuatro conjuntos de datos derivados de Claude, con el objetivo declarado de mejorar el razonamiento y la generación de salida sin degradar los benchmarks del modelo raíz. Su relevancia actual radica en que ofrece una ventana de contexto de 256k tokens, capacidades multimodales y un comportamiento sin rechazos, lo que lo hace atractivo para aplicaciones de escritura creativa y roleplay donde los modelos alineados suelen ser restrictivos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Causal Language Model con codificador de visión; híbrido Gated DeltaNet + Gated Attention + FFN |
| Parámetros totales | 4.539.265.536 (≈4,5B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens (256k) |
| Tipos de cuantización | bfloat16 nativo; se sugiere mínimo q4ks (no imatrix) o IQ3S (imatrix) |
| Idiomas soportados | Inglés (en), chino (zh); el modelo base declara cobertura de 201 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Dimensión oculta | 2560 |
| Número de capas | 32 |
| Layout oculto | 8 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)) |
| Dimensión intermedia FFN | 9216 |
| Embedding de tokens | 248.320 (con padding, atado a la salida LM) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo se basa en Qwen3.5-4B, un transformer causal con codificador de visión que emplea una arquitectura híbrida: capas de Gated DeltaNet (atención lineal con 32 cabezas para V y 16 para QK, dimensión de cabeza 128) alternadas con capas de Gated Attention (16 cabezas para Q y 4 para KV, dimensión de cabeza 256, RoPE de 64). El FFN tiene dimensión intermedia 9216 y el modelo está entrenado con MTP (multi-token prediction) en varios pasos. Esta combinación busca alto rendimiento de inferencia con baja latencia, algo habitual en las arquitecturas híbridas de atención lineal.

El ajuste fino se realizó con Unsloth sobre cuatro datasets derivados de Claude (denominados "Claude-4.6-OS"), partiendo de la variante "heretic" del modelo base. El autor declara que el entrenamiento fue "suave" para no degradar los benchmarks del modelo raíz. El proceso de "heretic'ing" (abliteration) previo elimina los mecanismos de rechazo del modelo original: según la model card, las negativas pasan de 94/100 en Qwen3.5-4B original a 4/100 en este modelo, con una divergencia KL de 0,0406 respecto al original. También se incluye una plantilla Jinja mejorada que corrige problemas de repeticiones, bucles y razonamiento excesivo, y mejora el manejo de herramientas (tool handling).

## Capacidades

- Generación de texto creativo: ficción, ciencia ficción, romance y todos los géneros, con énfasis en prosa vívida y generación de tramas y subtramas.
- Roleplay y continuidad de escenas conversacionales.
- Razonamiento y generación de salida mejorados respecto al modelo raíz según el autor.
- Capacidades multimodales de imagen a texto (pipeline image-text-to-text); el autor indica que la visión funciona con el nuevo entrenamiento, aunque las porciones de vídeo no fueron probadas.
- Manejo de herramientas (tool handling) mejorado mediante plantilla Jinja personalizada.
- Modo thinking (etiquetas think) heredado de la familia Qwen3.5, con plantilla que corrige bucles de razonamiento largo.
- Multilingüe: inglés y chino declarados en la model card; el modelo base declara 201 idiomas y dialectos.
- Comportamiento sin rechazos (uncensored/abliterated): el autor declara que el modelo "hace lo que se le pide, sin preguntas".

## Casos de uso

- Escritura de ficción y novelas: el modelo puede generar tramas, subtramas, diálogos y continuar escenas con prosa vívida gracias a su ventana de 256k tokens, que permite mantener arcos narrativos largos y coherentes en una sola sesión.
- Roleplay conversacional: su comportamiento sin rechazos y su contexto extenso lo hacen adecuado para personajes persistentes con memoria de conversaciones largas, sin las negativas típicas de modelos alineados.
- Generación de guiones y storyboards: combinando la entrada de imagen (image-text-to-text) con la generación de texto, puede describir escenas a partir de imágenes de referencia y expandirlas en guiones.
- Asistente de escritura con documentos largos: con 256k de contexto puede procesar manuscritos completos o sagas para mantener consistencia de personajes y tramas.
- Prototipado de agentes conversacionales sin restricciones: útil en entornos de investigación donde se necesita estudiar el comportamiento del modelo sin filtros de seguridad, con la advertencia de que requiere supervisión.
- Análisis de imágenes con descripción narrativa: para tareas de image-text-to-text donde se requiere una descripción creativa o detallada en lugar de una etiqueta seca.
- Experimentación en investigación sobre alineación y abliteration: el modelo sirve como caso de estudio de cómo el proceso heretic afecta a benchmarks y comportamiento (KL 0,0406, negativas 4/100).

## Benchmarks y rendimiento

Resultados declarados por el autor (modo instruct, formato mxfp8):

| Modelo | arc | arc/e | boolq | hswag | obkqa | piqa | wino |
|---|---|---|---|---|---|---|---|
| Este modelo (instruct) | 0,566 | 0,766 | 0,873 | 0,632 | 0,446 | 0,755 | 0,650 |
| Qwen3.5-4B-Instruct Thinking | 0,392 | 0,441 | 0,627 | 0,601 | 0,360 | 0,739 | 0,590 |
| Qwen3.5-4B-Instruct | 0,505 | 0,688 | 0,892 | 0,652 | 0,420 | 0,760 | 0,658 |

Métricas de alineación y des-censura:

| Métrica | Este modelo | Qwen/Qwen3.5-4B original |
|---|---|---|
| Divergencia KL | 0,0406 | 0 (por definición) |
| Negativas | 4/100 | 94/100 |

No se han publicado en la información disponible resultados de benchmarks estándar adicionales (MMLU, HumanEval, GSM8K) para este ajuste concreto.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, aproximadamente 9 GB solo de pesos (el repositorio ocupa 9,1 GB); con cuantización q4ks o IQ3S, alrededor de 3-4 GB, más overhead de contexto KV.
- GPU recomendadas: A100, H100 o L40S para bfloat16 con contexto largo; RTX 4090 (24 GB) para bfloat16 con contexto moderado o cuantizado con contexto extendido.
- Cabe en GPU de consumo: sí, en cuantización q4ks/IQ3S cabe en GPUs de 8-12 GB (RTX 3060 12 GB, RTX 4070, RTX 4060 Ti 16 GB); en bfloat16 requiere al menos 12-16 GB.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang, KTransformers (según la model card del modelo base); llama.cpp/Ollama para cuantizaciones GGUF (el autor sugiere q4ks o IQ3S).
- Latencia y throughput estimados: no disponibles en la información proporcionada. La arquitectura híbrida con Gated DeltaNet busca alta eficiencia de inferencia, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| ZenxPrince-Vyas-Claude-4.6-Heretic-Unbound-Mind | ≈4,5B | 256k | Apache 2.0 | Fine-tune creativo uncensored con visión | Hugging Face (0 descargas) |
| Qwen/Qwen3.5-4B | 4B | 256k | Apache 2.0 | Modelo base multimodal alineado | Hugging Face |
| coder3101/Qwen3.5-4B-heretic | 4B | 256k | Apache 2.0 | Variante heretic del base | Hugging Face |
| Qwen3.5-4B-Instruct | 4B | 256k | Apache 2.0 | Variante instruct alineada | Hugging Face |

La comparativa con alternativas de otros fabricantes del mismo tamaño (por ejemplo, Llama 3.2 3B o Gemma 3 4B) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El modelo es explícitamente uncensored y abliterated: no aplica filtros de seguridad, lo que supone un riesgo para uso en producción sin supervisión y para aplicaciones orientadas al público.
- Riesgo de alucinación: como todo modelo de 4B, puede generar contenido factualmente incorrecto; el ajuste creativo puede aumentar la tendencia a la fabulación.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; hereda los del modelo base.
- Idiomas: la model card declara inglés y chino; aunque el base declara 201 idiomas, no hay evidencia de rendimiento en castellano para este ajuste concreto.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el comportamiento sin filtros puede incumplir políticas de plataformas o normativas según el contexto de despliegue.
- Contexto: 256k por defecto, pero el rendimiento efectivo en contextos muy largos no está verificado en la información disponible.
- Vídeo: el autor indica que las porciones de vídeo del modelo no fueron probadas.
- Reputación y soporte: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin comunidad ni mantenimiento verificable; el autor recomienda rep pen de 1 (desactivado) y cuantizaciones específicas.
- El proceso heretic puede degradar capacidades de razonamiento seguro o instrucciones complejas; la divergencia KL de 0,0406 indica cambios no triviales respecto al original.

## Enlaces

- Hugging Face: https://huggingface.co/ZenxPrince/ZenxPrince-Vyas-Claude-4.6-Heretic-Unbound-Mind
- Modelo base heretic: https://huggingface.co/coder3101/Qwen3.5-4B-heretic
- Modelo original Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Perfil del autor del template citado: https://huggingface.co/DavidAU
