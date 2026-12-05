# positron-ai/Ministral-3-14B-Instruct-2512

## Resumen

Ministral-3-14B-Instruct-2512 es un modelo de lenguaje de 13.945.031.680 parámetros (aproximadamente 14B) desarrollado originalmente por Mistral AI. Esta ficha documenta la réplica (mirror) publicada por positron-ai en Hugging Face, que reproduce byte a byte el repositorio upstream en la revisión `29439f81c2be264d8d393273f99e7db9c0961120`. El modelo pertenece a la familia Ministral 3, orientada a instrucciones y despliegue eficiente, y se distribuye bajo licencia Apache-2.0.

El repositorio de positron-ai no es un modelo nuevo ni una variante entrenada: es una fuente de descarga fijada para CI interna, pensada para aislar los pipelines de integración continua de los cambios, el gating y los límites de tasa del repositorio original de Mistral AI. Las únicas modificaciones respecto al upstream son el `README.md` propio y un fichero `LICENSE` con el texto Apache-2.0; el resto de ficheros son idénticos byte a byte, verificado mediante SHA-256 de LFS y SHA-1 de git blob.

Por tanto, cualquier evaluación, uso en producción o atribución de resultados debe referirse al repositorio canónico `mistralai/Ministral-3-14B-Instruct-2512`, no a esta réplica. La información técnica disponible en esta fuente es limitada: se conocen el tamaño, el formato de pesos (safetensors en bf16 y una variante fp8), la licencia y la existencia de un tokenizador Tekken, pero no se detallan la longitud de contexto, la composición del dataset ni resultados de benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Mistral 3; detalles no disponibles en la informacion proporcionada) |
| Parametros totales | 13.945.031.680 (~14B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Pesos bf16 (safetensors) y variante fp8 segun tags del repositorio; otras cuantizaciones no disponibles |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (4 shards + fichero consolidado), tokenizer.json y tekken.json |

## Arquitectura y entrenamiento

La informacion disponible no describe en detalle la arquitectura interna del modelo. Por el nombre y la familia (Mistral 3) se trata de un transformer decoder-only de aproximadamente 14B parámetros, pero no se confirman en la fuente el número de capas, la dimensión oculta, el tipo de atención ni si incorpora innovaciones como atención lineal o decodificación especulativa.

Tampoco se documentan en esta réplica el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. El repositorio incluye un `chat_template.jinja`, un `SYSTEM_PROMPT.txt` y un tokenizador Tekken (`tekken.json`), lo que confirma que el modelo está preparado para uso conversacional con plantilla de chat, pero los detalles de entrenamiento deben consultarse en la model card upstream, preservada como `README.upstream.md`.

## Capacidades

- Generación de texto e instrucciones conversacionales, con plantilla de chat incluida (`chat_template.jinja`) y prompt de sistema (`SYSTEM_PROMPT.txt`).
- Tokenizador Tekken, el tokenizador propio de Mistral, con vocabulario multilingüe amplio (fichero `tekken.json` de ~16,7 MB).
- Capacidad de seguir instrucciones en formato chat multi-turno.
- Soporte de tool calling y function calling: no confirmado en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion proporcionada.
- Capacidades multilingües: no disponibles de forma explícita; el tokenizador Tekken sugiere cobertura amplia, pero no se detalla.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la informacion proporcionada.

## Casos de uso

- Integración continua y pruebas de regresión: el repositorio está pensado como fuente de descarga fijada y anónima para pipelines de CI, de modo que los tests no dependan de la disponibilidad o el gating del repositorio upstream de Mistral AI.
- Despliegue de un asistente conversacional genérico: al ser un modelo instruct de ~14B con plantilla de chat, puede servir para atención al cliente o asistentes internos, siempre que se validen contexto y calidad con evaluaciones propias.
- Generación y revisión de código en entornos de desarrollo: un modelo instruct de este tamaño es adecuado para autocompletado y explicación de código, aunque no se confirman benchmarks específicos de programación.
- Procesamiento de documentos y resumen: con pesos en bf16 o fp8, puede desplegarse en infraestructura con GPU de 24-80 GB para tareas de extracción y resumen, sujeto a validar la longitud de contexto real.
- Experimentación e investigación: útil como base para fine-tuning o evaluación comparativa dentro de la familia Mistral 3, dado que la licencia Apache-2.0 permite uso comercial y modificación.
- Réplica reproducible en entornos aislados: para equipos que necesitan una copia verificable (hashes SHA-256/SHA-1) de los pesos en infraestructura propia sin depender de la red de Hugging Face hacia el repositorio original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de esta réplica indica explícitamente que no reporta resultados de evaluación y que ninguno debe atribuirse a este repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 28 GB solo para pesos (13,945B × 2 bytes), más overhead de KV cache y activaciones; en la práctica se recomienda 32-40 GB.
- VRAM estimada en fp8: aproximadamente 14 GB para pesos, más overhead; viable en GPU de 24 GB con contexto moderado.
- GPU recomendadas: A100 40/80 GB, H100 80 GB para bf16 con contexto largo; L40S o RTX 6000 Ada (48 GB) para bf16 ajustado; RTX 4090 (24 GB) solo en fp8 o cuantizaciones de 4-8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con cuantización fp8 o inferior; en bf16 completo no cabe en 24 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama (previa conversión a GGUF), así como transformers con safetensors. La variante fp8 requiere soporte de FP8 en el runtime (por ejemplo, vLLM con GPU Hopper/Ada).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Ministral-3-14B-Instruct-2512 (esta replica) | ~14B | no disponible | Apache-2.0 | Hugging Face (mirror CI) |
| Mistral-Nemo-Instruct-2407 | 12B | 128K | Apache-2.0 | Hugging Face |
| Qwen2.5-14B-Instruct | 14,7B | 32K (128K en variantes) | Apache-2.0 | Hugging Face |
| Gemma-2-9B-it | 9B | 8K | Gemma license | Hugging Face |

La comparativa se limita a parámetros, contexto y licencia; no se dispone de datos de rendimiento comparativo en la informacion proporcionada. El contexto de Ministral-3-14B no aparece documentado en esta réplica, por lo que la comparación de ventana queda incompleta.

## Limitaciones y advertencias

- Esta réplica no es un modelo entrenado por positron-ai: es un mirror de CI. No debe citarse como fuente canónica ni atribuirle evaluaciones.
- No se reportan sesgos conocidos en la informacion disponible; como todo modelo instruct, puede reproducir sesgos presentes en sus datos de entrenamiento originales.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se documentan mitigaciones específicas en esta fuente.
- Longitud de contexto e idiomas soportados no confirmados; validar antes de usarlo en producción con documentos largos o idiomas distintos del inglés.
- La licencia Apache-2.0 permite uso comercial y modificación, pero conviene revisar la model card upstream para condiciones adicionales de uso aceptable.
- El repositorio incluye una variante fp8; verificar compatibilidad con el runtime y precisión frente a bf16 antes de desplegar.
- No usar este repositorio como `bf16_source` para procesamiento de pesos: la fuente canónica es el repositorio de Mistral AI.

## Enlaces

- Réplica en Hugging Face: https://huggingface.co/positron-ai/Ministral-3-14B-Instruct-2512
- Repositorio upstream: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512
- Revisión upstream fijada: `29439f81c2be264d8d393273f99e7db9c0961120`
- Model card upstream preservada en el repositorio: `README.upstream.md`
- Papers, blogs, repos y demos adicionales: no disponibles en la informacion proporcionada.
