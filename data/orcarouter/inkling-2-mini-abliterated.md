# orcarouter/Inkling-2-Mini-abliterated

## Resumen

Inkling-2-Mini-abliterated es una variante "abliterated" (sin censura) del modelo multimodal Inkling-2-Mini desarrollado por Thinking Machines. La publica el usuario orcarouter, que actúa como distribuidor de pesos afinados sobre el modelo base. Se trata de un modelo de arquitectura MoE (mezcla de expertos) con capacidad image-text-to-text, es decir, acepta imágenes y texto como entrada y genera texto. El repositorio contiene 26.386.412.544 parámetros totales en formato safetensors, con un tamaño de repo de 53,5 GB, lo que sugiere pesos en precisión de 16 bits.

El modelo base es thinkingmachines/Inkling-2-Mini, y esta versión aplica la técnica de abliteration, que elimina direcciones de activación asociadas a rechazos de seguridad para producir un modelo sin las restricciones habituales de alineamiento. Está pensado para tareas de red teaming, evaluación de seguridad y experimentación con modelos sin censura. La licencia es Apache 2.0 y el acceso está restringido (gated) en Hugging Face, requiriendo aceptar condiciones.

Es relevante ahora porque combina tres características poco frecuentes en un mismo paquete: arquitectura MoE con 26,4 mil millones de parámetros totales, multimodalidad (image-text-to-text) y una variante sin alineamiento de seguridad. Todo ello bajo licencia Apache 2.0, lo que facilita su uso comercial, aunque con las advertencias propias de un modelo abliterated.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos), multimodal image-text-to-text, tag `inkling2_loop` |
| Parámetros totales | 26.386.412.544 (26,4 B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors, presumiblemente bf16/fp16) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | thinkingmachines/Inkling-2-Mini |
| Acceso | Restringido (gated) |
| Tamaño del repo | 53,5 GB |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

La información disponible indica que Inkling-2-Mini emplea una arquitectura MoE (mezcla de expertos) con capacidad multimodal de tipo image-text-to-text. El tag `inkling2_loop` sugiere alguna forma de mecanismo de bucle o iteración interna en la arquitectura, aunque no se dispone de detalles técnicos sobre su funcionamiento. El modelo base fue desarrollado por Thinking Machines; esta variante concreta es un fine-tune de tipo abliterated publicado por orcarouter.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La técnica de abliteration consiste en identificar y eliminar las direcciones de activación responsables de los comportamientos de rechazo, de modo que el modelo deja de negarse a responder ante determinadas peticiones. No se especifican los detalles del proceso de abliteration aplicado ni el volumen de datos usado en el ajuste.

## Capacidades

- Generación de texto conversacional en inglés.
- Procesamiento multimodal: acepta imágenes junto con texto (pipeline image-text-to-text).
- Arquitectura MoE con 26,4 mil millones de parámetros totales.
- Comportamiento sin censura (abliterated): no aplica los rechazos típicos del modelo base alineado.
- Orientado a red teaming y evaluación de seguridad (tag `ai-red-team`).
- Compatible con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según los tags del repositorio.

## Casos de uso

- Red teaming de sistemas de IA: el modelo permite generar respuestas que un modelo alineado rechazaría, lo que facilita la evaluación de filtros de seguridad, clasificadores de contenido y mecanismos de defensa en pipelines de producción.
- Investigación en alineamiento y seguridad: comparar el comportamiento del modelo base con esta variante abliterated permite estudiar qué direcciones de activación codifican los rechazos y cómo afecta su eliminación a otras capacidades.
- Evaluación de robustez de guardrails: usar el modelo como generador adversarial para probar si los sistemas de moderación detectan contenido que el modelo base habría bloqueado.
- Análisis de sesgos y contenido dañino: al eliminar los rechazos, el modelo puede emplearse para aflorar sesgos latentes que el alineamiento ocultaba, útil en auditorías de modelos.
- Experimentación multimodal controlada: con entrada image-text-to-text, permite probar cómo responde un modelo sin censura ante imágenes y texto combinados en entornos de laboratorio aislados.
- Desarrollo de clasificadores de contenido: generar ejemplos etiquetados de respuestas no filtradas para entrenar detectores de contenido dañino o de jailbreak.
- Pruebas de pipelines de inferencia: al ser compatible con endpoints y estar en safetensors, sirve para validar despliegues con vLLM o TGI en configuraciones MoE multimodales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 53 GB solo para pesos (26,4 B × 2 bytes), más overhead de activaciones y caché KV; se recomienda al menos 64-80 GB de VRAM para inferencia cómoda en precisión completa.
- En cuantización de 8 bits: en torno a 27-30 GB de VRAM, viable en una A100 40 GB o dos RTX 4090.
- En cuantización de 4 bits: en torno a 14-16 GB de VRAM, potencialmente viable en una RTX 4090 (24 GB) o RTX 3090, aunque la naturaleza MoE y multimodal puede incrementar los requisitos reales.
- GPU recomendadas: A100 80 GB, H100 80 GB para precisión completa; A100 40 GB o 2× RTX 4090 para 8 bits; RTX 4090/3090 para 4 bits.
- No se dispone de datos confirmados sobre si cabe en GPU de consumo en precisión completa; por tamaño de pesos, no cabría en una única GPU de consumo a 16 bits.
- Opciones de despliegue: transformers (librería declarada), vLLM y TGI como opciones habituales para MoE; llama.cpp/Ollama solo si se generan cuantizaciones GGUF, no disponibles en la información proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros totales | Contexto | Modalidad | Licencia | Acceso |
|---|---|---|---|---|---|
| Inkling-2-Mini-abliterated | 26,4 B (MoE) | no disponible | image-text-to-text | Apache 2.0 | Gated |
| thinkingmachines/Inkling-2-Mini (base) | 26,4 B (MoE) | no disponible | image-text-to-text | no disponible | no disponible |
| orcarouter/Qwen3.8-27B-Uncensored | 27 B (aprox.) | 262K (según descripción) | visión y tool calling | no disponible | no disponible |

La comparativa se limita a los datos disponibles. El modelo base comparte arquitectura y tamaño, pero se diferencia en el alineamiento de seguridad (el base mantiene rechazos; esta variante los elimina). El modelo Qwen3.8-27B-Uncensored de orcarouter es una alternativa de tamaño similar con contexto de 262K declarado, visión y tool calling, aunque no se dispone de sus especificaciones completas ni de benchmarks comparables.

## Limitaciones y advertencias

- Modelo abliterated: elimina los mecanismos de rechazo, por lo que puede generar contenido dañino, ilegal o inseguro sin filtros; no debe desplegarse en aplicaciones de cara al público sin capas adicionales de moderación.
- Riesgo elevado de alucinación: no se han publicado evaluaciones de fidelidad factual; la eliminación de direcciones de activación puede degradar la coherencia y la calidad de las respuestas.
- Idiomas: solo inglés según los tags del repositorio; no se garantiza un rendimiento adecuado en castellano ni en otros idiomas.
- Longitud de contexto: no disponible; no se puede planificar su uso en tareas de contexto largo sin verificación previa.
- Licencia Apache 2.0: permite uso comercial, pero el despliegue de un modelo sin censura puede contravenir normativas locales de contenido y obligaciones de moderación; la responsabilidad recae en el desplegador.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar la automatización de descargas en pipelines.
- Sin datos de benchmarks: no es posible comparar su rendimiento con alternativas de forma objetiva.
- Sin información sobre parámetros activos ni sobre el proceso de entrenamiento: dificulta estimar costes reales de inferencia y evaluar la calidad del ajuste.
- Al ser un fine-tune de la comunidad sobre un modelo de terceros, no hay garantías de soporte ni de mantenimiento por parte del desarrollador original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/orcarouter/Inkling-2-Mini-abliterated
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- OrcaRouter (sitio principal): https://www.orcarouter.ai/
- Documentación de OrcaRouter: https://docs.orcarouter.ai/introduction
- Obtención de API key de OrcaRouter: https://docs.orcarouter.ai/getting-started/get-api-key
- Modelo relacionado en Ollama: https://ollama.com/orcarouter/Qwen3.8-27B-Uncensored
