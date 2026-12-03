# tr-lawintun-ict/ucsb-llm-v1-9b-sft

## Resumen

UCSB-LLM-v1-9B-SFT es un ajuste fino supervisado (SFT) del modelo `google/gemma-2-9b-it` orientado a mejorar el rendimiento en tareas de respuesta a preguntas (QA) y conversación en birmano (myanmar), manteniendo capacidad en inglés. Lo desarrolla el usuario `tr-lawintun-ict` (U La Win Tun) y se publica bajo los Términos de Uso de Gemma. El modelo parte de los 9.241.705.984 parámetros del Gemma 2 9B original y conserva su arquitectura transformer decoder-only.

La relevancia del modelo es acotada pero específica: cubre un hueco de recursos en birmano, un idioma con escasa representación en modelos abiertos de gran tamaño. El ajuste se realizó con QLoRA de 4 bits sobre Unsloth en un entorno Kaggle, y posteriormente se fusionaron los pesos LoRA en el modelo base en 16 bits, dando como resultado un checkpoint estándar de safetensors de 18,5 GB.

No se documentan detalles sobre la composición del dataset de entrenamiento, el número de tokens utilizados ni métricas de evaluación. La model card se centra en el uso mediante `transformers` con cuantización de 4 bits y en un ejemplo de prompting con contexto documental (RAG) sobre normativa de función pública birmana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2) |
| Parametros totales | 9.241.705.984 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del base Gemma 2 9B) |
| Tipos de cuantizacion | 4-bit (bitsandbytes, según ejemplo de la model card); pesos publicados en 16-bit safetensors |
| Idiomas soportados | birmano (my), inglés (en) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 2 9B: transformer decoder-only con atención por ventanas alternas y atención global, activaciones GeGLU y normalización RMSNorm, según la arquitectura pública del modelo base de Google. No se aportan detalles adicionales sobre configuración de capas, cabezas de atención ni dimensión oculta en la información disponible.

El entrenamiento consistió en un SFT con QLoRA de 4 bits usando la librería Unsloth sobre el checkpoint `unsloth/gemma-2-9b-it-bnb-4bit`, ejecutado en una GPU de Kaggle. Tras el ajuste, los pesos LoRA se fusionaron de vuelta en los pesos base en 16 bits. No se especifican el número de tokens de entrenamiento, la composición del dataset, la presencia de RLHF/DPO ni hiperparámetros (learning rate, epochs, rango de LoRA). Tampoco se documenta ninguna innovación técnica adicional más allá del propio pipeline de QLoRA con Unsloth.

## Capacidades

- Generación de texto conversacional en birmano e inglés, con foco declarado en QA y chat.
- Respuesta a preguntas con contexto documental (patrón RAG): la model card incluye un ejemplo de prompt que combina referencias legales con la pregunta del usuario.
- Comprensión de instrucciones en formato chat mediante `apply_chat_template` de `transformers`.
- Capacidad multilingüe limitada a birmano e inglés según los metadatos del modelo.
- No se documenta soporte explícito de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.
- Hereda las capacidades generales del base Gemma 2 9B it, aunque no se han publicado evaluaciones que cuantifiquen su preservación tras el ajuste.

## Casos de uso

- Atención al ciudadano sobre normativa birmana: el modelo puede responder consultas sobre leyes y reglamentos usando un prompt con fragmentos de referencia, tal como ilustra la model card con el ejemplo de la Ley de Función Pública de Myanmar.
- Asistente de consulta documental interna: integrado en un pipeline RAG que recupere artículos legales o administrativos y los pase al modelo para síntesis de respuestas en birmano.
- Chat de soporte en birmano para organizaciones locales: conversaciones multi-turno con usuarios que prefieren ese idioma y que de otro modo no tendrían cobertura en modelos abiertos de 9B.
- Traducción asistida birmano-inglés en contextos administrativos: el modelo puede reformular o resumir textos legales entre ambos idiomas, con verificación humana posterior.
- Generación de borradores de respuestas oficiales: redacción de contestaciones a consultas frecuentes sobre procedimientos administrativos, partiendo de documentos fuente.
- Prototipado de investigación en PLN para birmano: base para experimentos de ajuste adicional o evaluación en tareas de QA de bajo recurso, dado su tamaño manejable (9B) y su licencia permisiva con condiciones.
- Despliegue en entornos con recursos limitados: al ser un modelo de 9B, puede servirse cuantizado en 4 bits en una única GPU consumer de gama alta para pruebas o demos internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 18-19 GB en 16-bit (BF16), alrededor de 6-7 GB en 4-bit con bitsandbytes (sin contar overhead de activaciones y cache KV).
- GPU recomendadas: A100 40/80 GB, H100, L40S para servir en 16-bit con concurrencia; RTX 4090 (24 GB) o RTX A6000 (48 GB) para 16-bit en una sola GPU; RTX 3090/4080 para 4-bit.
- Cabe en GPU consumer: sí, en 4-bit en tarjetas con 8 GB o más (con margen ajustado); en 16-bit requiere al menos 24 GB.
- Opciones de despliegue: `transformers` con `BitsAndBytesConfig` (documentado en la model card); vLLM, TGI, llama.cpp u Ollama no están documentados explícitamente para este checkpoint, pero al ser safetensors estándar de Gemma 2 son compatibles en principio previa conversión si fuera necesario.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| tr-lawintun-ict/ucsb-llm-v1-9b-sft | 9,24 B | no disponible | my, en | Gemma Terms of Use | SFT QLoRA sobre Gemma 2 9B it, foco en birmano |
| google/gemma-2-9b-it | 9,24 B | no disponible en la información proporcionada | multilingüe (incluye en) | Gemma Terms of Use | Modelo base original; sin ajuste específico en birmano |
| Alternativas abiertas de 7-9B para birmano | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la información proporcionada |

La comparación cuantitativa con otros modelos ajustados para birmano no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El autor advierte explícitamente que las respuestas deben verificarse en contextos administrativos o de datos críticos, ya que el modelo se basa en los datos de entrenamiento.
- Riesgo de alucinación inherente a los modelos generativos; especialmente relevante en dominios legales o normativos donde una cita incorrecta puede tener consecuencias.
- No se documenta el dataset de SFT, por lo que no es posible evaluar sesgos, cobertura temática ni calidad de las etiquetas.
- Cobertura lingüística limitada a birmano e inglés; el rendimiento en otros idiomas no está garantizado.
- Licencia Gemma Terms of Use: uso comercial permitido con condiciones (incluida la política de usos prohibidos de Gemma); es necesario revisar los términos antes de desplegar en producción.
- El contexto máximo no está documentado en la model card; se asume el del base Gemma 2 9B, pero no se confirma.
- Modelo con muy baja adopción (1 like, 586 descargas en el momento de la consulta), sin evaluación independiente conocida.
- El ajuste se realizó en un entorno Kaggle con QLoRA, lo que limita la escala del dataset y puede implicar sobreajuste a dominios concretos (normativa de función pública).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tr-lawintun-ict/ucsb-llm-v1-9b-sft
- Modelo base: https://huggingface.co/google/gemma-2-9b-it
- Checkpoint QLoRA de Unsloth usado en el entrenamiento: https://huggingface.co/unsloth/gemma-2-9b-it-bnb-4bit
- Política de usos prohibidos de Gemma: https://ai.google.dev/gemma/prohibited_use_policy (referenciada en la model card como "Gemma Prohibited Use Policy")
- Términos de uso de Gemma: https://ai.google.dev/gemma/terms
