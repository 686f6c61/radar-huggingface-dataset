# ronke21/rlcl-gemma-2-2b-cyber-s125

## Resumen

`ronke21/rlcl-gemma-2-2b-cyber-s125` es un ajuste fino (fine-tune) del modelo `google/gemma-2-2b` publicado por el usuario ronke21 en Hugging Face. Los tags indican que se ha obtenido mediante un proceso de *reinforcement learning with curriculum learning* (rlcl) orientado a un dominio "cyber", con una fusión de adaptadores LoRA (lora-merged) sobre el modelo base. El repositorio tiene 2.614.341.888 parámetros en pesos completos y ocupa 5,3 GB.

El modelo se distribuye en formato safetensors para la librería `transformers`, con pipeline de `text-generation` y compatibilidad con `text-generation-inference` y endpoints. Es relevante como ejemplo de ajuste fino ligero sobre Gemma 2 2B para tareas de ciberseguridad, aunque la información pública disponible es muy escasa: no consta licencia, idiomas ni datos de entrenamiento detallados.

El acceso al repositorio está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Gemma 2), con adaptadores LoRA fusionados |
| Parámetros totales | 2.614.341.888 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base Gemma 2 2B soporta hasta 8.192 tokens) |
| Tipos de cuantización | no disponible (pesos en safetensors; admite cuantización posterior con herramientas estándar) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Modelo base | google/gemma-2-2b |
| Librería | transformers |
| Pipeline | text-generation |
| Tamaño del repositorio | 5,3 GB |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 2 2B: un transformer decoder-only con atención por ventanas alternas y atención global, normalización RMSNorm y activaciones GeGLU, diseñado por Google DeepMind. Sobre esa base se ha aplicado un ajuste fino con adaptadores LoRA que posteriormente se han fusionado en los pesos (tag `lora-merged`), de modo que el resultado es un checkpoint estándar de `transformers` sin necesidad de cargar adaptadores por separado.

El tag `rlcl` sugiere un entrenamiento con aprendizaje por refuerzo y currículo de dificultad creciente, y `cyber` indica que el dominio objetivo es la ciberseguridad. El sufijo `s125` podría corresponder a un paso o semilla de entrenamiento, pero no se documenta. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas adicionales. El tag `forgetting` apunta a que el ajuste se ha estudiado en relación con el olvido catastrófico del modelo base, aunque no hay detalles publicados.

## Capacidades

- Generación de texto conversacional en el estilo de Gemma 2 (chat template de la familia Gemma).
- Razonamiento y generación de código heredados del modelo base Gemma 2 2B.
- Especialización probable en contenido y tareas de ciberseguridad, según el tag `cyber` del repositorio.
- Soporte de tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas (el modelo base Gemma 2 es multilingüe, pero no se confirma para este ajuste).
- Capacidades especiales (modo pensamiento, visión, audio): no disponibles.

## Casos de uso

- Asistente de análisis de incidentes de seguridad: el modelo puede generar resúmenes y explicaciones de alertas SIEM o logs de eventos, aprovechando su ajuste en dominio cyber para producir texto técnico en formato conversacional.
- Generación de explicaciones sobre vulnerabilidades: útil para redactar descripciones de CVE, impacto y mitigaciones en un formato comprensible para equipos de operaciones.
- Apoyo a la redacción de reglas de detección: puede asistir en la creación de firmas YARA, reglas Sigma o consultas KQL a partir de descripciones en lenguaje natural.
- Formación y concienciación en seguridad: generación de escenarios de phishing simulado o material didáctico controlado, siempre con revisión humana.
- Chatbot interno de consultas técnicas: despliegue en entornos con recursos limitados gracias a su tamaño de 2,6B parámetros, que cabe en GPU de consumo.
- Prototipado de pipelines de evaluación de "olvido" en investigación: el tag `forgetting` lo hace adecuado como punto de partida para estudiar cómo el ajuste en un dominio específico afecta a las capacidades generales del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 5,2 GB de pesos más overhead de activaciones y KV cache (en torno a 6-7 GB en total).
- VRAM estimada en cuantización de 8 bits: aproximadamente 2,6-3 GB.
- VRAM estimada en cuantización de 4 bits (GGUF Q4): aproximadamente 1,5-2 GB.
- GPU recomendadas: A100, H100 o L40S para despliegue en producción; RTX 4090, RTX 3090, RTX 4080 o RTX 4070 para inferencia en fp16 con holgura.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en fp16 y en tarjetas con 4-6 GB usando cuantización de 4 bits.
- Opciones de despliegue: `transformers` (librería nativa), vLLM, TGI (el repo es compatible con text-generation-inference y endpoints), llama.cpp/Ollama tras conversión a GGUF, y LM Studio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ronke21/rlcl-gemma-2-2b-cyber-s125 | 2,61B | no disponible (base: 8.192) | no disponible | gated |
| google/gemma-2-2b | 2,61B | 8.192 | Gemma Terms of Use | abierto (gated en HF) |
| google/gemma-2-2b-it | 2,61B | 8.192 | Gemma Terms of Use | abierto (gated en HF) |
| Qwen2.5-3B-Instruct | 3,09B | 32.768 | Apache 2.0 | abierto |

El modelo se compara principalmente con su base `google/gemma-2-2b` y con la versión instruct `gemma-2-2b-it`, de los que hereda arquitectura y tamaño. Frente a alternativas como Qwen2.5-3B-Instruct, el contexto es menor y la licencia no está documentada, lo que limita su uso comercial sin verificación previa.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de Gemma 2 2B, hereda los sesgos del modelo base.
- Riesgo de alucinación: presente, como en cualquier modelo de 2B parámetros; mayor en dominios técnicos especializados si el ajuste no ha sido exhaustivo.
- Limitaciones de contexto o idioma: no se especifican; el contexto efectivo puede verse reducido por el ajuste.
- Restricciones de licencia: la licencia no está disponible en la información proporcionada, por lo que no se puede garantizar el uso comercial. El modelo base Gemma 2 está sujeto a los Gemma Terms of Use.
- Acceso restringido: requiere aceptar condiciones en Hugging Face antes de la descarga.
- Riesgo de olvido catastrófico: el tag `forgetting` sugiere que el ajuste puede degradar capacidades generales del modelo base; se recomienda evaluar antes de usar en producción.
- Sin benchmarks publicados: no hay evidencia cuantitativa del rendimiento en tareas de ciberseguridad ni en benchmarks estándar.
- Repositorio con 0 descargas y 0 likes: no hay validación comunitaria ni informes de uso.

## Enlaces

- Hugging Face: https://huggingface.co/ronke21/rlcl-gemma-2-2b-cyber-s125
- Modelo base: https://huggingface.co/google/gemma-2-2b
- Documentación de Gemma 2: https://ai.google.dev/gemma/docs/gemma-2
