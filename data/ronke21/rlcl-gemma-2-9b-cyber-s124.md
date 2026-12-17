# ronke21/rlcl-gemma-2-9b-cyber-s124

## Resumen

`ronke21/rlcl-gemma-2-9b-cyber-s124` es un ajuste fino (fine-tuning) del modelo base `google/gemma-2-9b`, publicado por el usuario `ronke21` en Hugging Face. Según las etiquetas del repositorio, se trata de un modelo derivado mediante RLCL (Reinforcement Learning with Continual Learning, o una variante de aprendizaje continuo con refuerzo) orientado al dominio de ciberseguridad ("cyber"), con una fusión de adaptadores LoRA ya integrada en los pesos (`lora-merged`) y con énfasis en el estudio del olvido catastrófico (`forgetting`).

El modelo conserva la arquitectura Gemma 2 de Google (transformer decoder-only de 9.241.705.984 parámetros) y el pipeline de `text-generation`. El repositorio ocupa 18,5 GB y está sujeto a acceso restringido (gated), por lo que requiere aceptar las condiciones en Hugging Face antes de la descarga. No se ha publicado información sobre licencia, idiomas soportados, datos de entrenamiento ni resultados de benchmarks en la información disponible.

Su relevancia es principalmente experimental: sirve como caso de estudio de ajuste continuo y mitigación del olvido en un modelo de 9B aplicado a un dominio especializado, más que como un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 2), con atención por ventanas deslizantes y atención completa alternadas |
| Parametros totales | 9.241.705.984 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el base Gemma 2 9B soporta hasta 8192 tokens, pero no se confirma en esta ficha) |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se listan versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible (acceso restringido/gated en Hugging Face) |
| Formato de pesos | safetensors (librería transformers) |
| Modelo base | google/gemma-2-9b |
| Metodo de ajuste | RLCL con LoRA fusionado (lora-merged) |
| Dominio declarado | Ciberseguridad ("cyber") |
| Tamano del repositorio | 18,5 GB |
| Acceso | Restringido (gated) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Gemma 2 9B: un transformer decoder-only con normalización RMSNorm, activaciones GeGLU, atención multi-cabeza con query/key normalizadas y un esquema de atención intercalada (ventanas deslizantes de 4096 tokens alternadas con capas de atención completa). El vocabulario es de 256.000 tokens (SentencePiece), lo que aporta eficiencia multilingüe, aunque la model card no detalla los idiomas efectivamente soportados tras el ajuste.

El entrenamiento se describe únicamente mediante etiquetas: `rlcl`, `forgetting`, `lora-merged` y `cyber`. Esto sugiere un proceso de ajuste continuo con refuerzo sobre un dominio de ciberseguridad, seguido de la fusión de los adaptadores LoRA en los pesos base. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas específicas. Tampoco se documenta si el ajuste preserva las capacidades generales del base o si introduce olvido catastrófico, aunque la etiqueta `forgetting` indica que este fenómeno es parte del objeto de estudio.

## Capacidades

- Generación de texto conversacional (etiqueta `conversational`).
- Ajuste orientado a tareas de ciberseguridad, según la etiqueta `cyber` del repositorio.
- Compatible con `text-generation-inference` y con endpoints de Hugging Face (`endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (heredadas potencialmente del base Gemma 2, sin confirmar).
- Modo de razonamiento explícito (thinking mode): no disponible.
- Visión o audio: no disponible (el base Gemma 2 9B es solo texto).

## Casos de uso

- Evaluación de olvido catastrófico en aprendizaje continuo: el modelo sirve como sujeto de experimentos para medir cuánto se degradan las capacidades generales de Gemma 2 9B tras el ajuste RLCL en dominio cyber, comparando benchmarks antes y después.
- Investigación en ajuste con refuerzo aplicado a dominios especializados: útil para reproducir o comparar metodologías RLCL frente a SFT o DPO en un modelo de 9B con LoRA fusionado.
- Análisis de seguridad ofensiva/defensiva en entornos controlados: el ajuste en dominio cyber puede emplearse para generar informes técnicos, explicaciones de vulnerabilidades o resúmenes de alertas, siempre con supervisión humana y validación de licencia.
- Generación de documentación técnica de seguridad: el modelo puede redactar descripciones de CVEs, guías de hardening o resúmenes de incidentes, aprovechando el vocabulario especializado adquirido en el ajuste.
- Integración en pipelines de TGI: al ser compatible con `text-generation-inference` y endpoints de Hugging Face, puede desplegarse como servicio de generación de texto para prototipos internos.
- Base para experimentos de fusión de LoRA: el repositorio documenta el resultado de fusionar adaptadores, por lo que puede usarse como referencia para estudiar el impacto de la fusión en el rendimiento y el olvido.
- Evaluación comparativa de modelos ajustados en ciberseguridad: permite contrastar respuestas frente a otros fine-tunes del mismo base en tareas de análisis de código malicioso o explicación de protocolos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 18,5 GB de pesos, por lo que se necesitan al menos 20-24 GB de VRAM para cargar el modelo completo con overhead de activaciones y KV cache.
- VRAM estimada en cuantización de 8 bits: en torno a 10-12 GB.
- VRAM estimada en cuantización de 4 bits: en torno a 6-8 GB (no se publican versiones GGUF/AWQ/GPTQ en el repositorio, por lo que habría que generarlas).
- GPU recomendadas: A100 40GB/80GB, H100, L40S o RTX 4090 (24 GB) para FP16 con contexto moderado.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en FP16 con contexto limitado, o en GPUs de 12-16 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: transformers, text-generation-inference (TGI), endpoints de Hugging Face; llama.cpp/Ollama requerirían conversión previa a GGUF, no incluida en el repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ronke21/rlcl-gemma-2-9b-cyber-s124 | 9,24B | No disponible | No disponible | Gated en HF | Fine-tune RLCL en dominio cyber, LoRA fusionado |
| google/gemma-2-9b | 9,24B | 8192 tokens | Gemma Terms of Use | Público (gated) | Modelo base oficial de Google |
| google/gemma-2-9b-it | 9,24B | 8192 tokens | Gemma Terms of Use | Público (gated) | Versión instruida oficial |
| Mistral 7B Instruct | 7,24B | 32768 tokens | Apache 2.0 | Público | Alternativa de tamaño similar con licencia permisiva |

La comparativa se limita a los datos disponibles; no hay benchmarks publicados para el modelo ajustado que permitan medir su rendimiento frente al base o a alternativas.

## Limitaciones y advertencias

- No se ha publicado información sobre licencia; el acceso está restringido (gated) y las condiciones de uso comercial no están documentadas. Es imprescindible revisar los términos en Hugging Face antes de cualquier uso en producción.
- La etiqueta `forgetting` sugiere que el ajuste puede haber degradado capacidades generales del modelo base; no hay evaluación que cuantifique dicha degradación.
- No se documentan idiomas soportados; el ajuste en dominio cyber podría estar sesgado hacia inglés técnico.
- Riesgo de alucinación en contenidos de ciberseguridad: el modelo puede generar explicaciones plausibles pero incorrectas sobre vulnerabilidades, exploits o configuraciones, con implicaciones de seguridad.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en noviembre de 2026; no hay evidencia de validación comunitaria ni de mantenimiento.
- No se incluyen versiones cuantizadas (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware de consumo sin trabajo adicional de conversión.
- El modelo deriva de Gemma 2, por lo que hereda las restricciones de la Gemma Terms of Use del base, aunque la licencia del ajuste no esté explicitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ronke21/rlcl-gemma-2-9b-cyber-s124
- Modelo base: https://huggingface.co/google/gemma-2-9b
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
