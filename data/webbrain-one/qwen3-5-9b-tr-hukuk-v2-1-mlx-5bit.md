# webbrain-one/qwen3.5-9b-tr-hukuk-v2.1-MLX-5bit

## Resumen

El modelo `webbrain-one/qwen3.5-9b-tr-hukuk-v2.1-MLX-5bit` es un ajuste fino en turco especializado en derecho (hukuk) desarrollado por webbrain-one. Se construye sobre el modelo base Qwen/Qwen3.5-9B, al que se le aplican secuencialmente un LoRA v2 y un LoRA v2.1 con DPO (Direct Preference Optimization) en precisión bf16, conservando el tokenizador y la plantilla de chat del modelo original. Está cuantizado en 5 bits afines con grupo de 64 mediante mlx-lm 0.32.2, lo que da un peso de aproximadamente 6,16 GB.

El modelo está pensado como motor por defecto de la aplicación de escritorio PekBilen en Macs con Apple Silicon, donde se ejecuta a través del motor MLX. Su propósito es resolver tareas jurídicas en turco: responder preguntas sobre legislación, redactar borradores de escritos y fundamentar respuestas con referencias a fuentes normativas. Es un modelo exclusivamente de texto (sin capa de visión) y solo soporta el idioma turco.

La relevancia actual radica en que ofrece un ajuste fino DPO orientado a reducir alucinaciones en citas judiciales, un problema crítico en dominios legales. Con 8.953.801.728 parámetros totales y una licencia de propiedad privada (`proprietary-private`), su uso está restringido a la aplicación del autor y no permite distribución no autorizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (qwen3_5_text), ajuste fino LoRA + DPO sobre Qwen/Qwen3.5-9B |
| Parametros totales | 8.953.801.728 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 5 bits afines, grupo 64 (MLX); existe variante 4 bits (5,06 GB) |
| Idiomas soportados | turco (tr) |
| Licencia | proprietary-private (propiedad privada) |
| Formato de pesos | safetensors (MLX, 2 shards) |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura Qwen3.5-9B, un transformer de texto con `model_type: qwen3_5_text`. El proceso de ajuste consistió en fusionar en bf16 primero un LoRA v2 (r 32, α 64) entrenado sobre 6.013 ejemplos generados en el formato de prompt propio de la aplicación (documentos como fuente en el prompt, reglas de la aplicación, esqueletos de escritos y pasos de plantilla), donde cada respuesta objetivo pasó por los verificadores de citas y tareas de la aplicación. Posteriormente se aplicó un LoRA v2.1 mediante DPO con 202 pares de preferencia: la respuesta rechazada era la propia respuesta del modelo v2 que no superaba la verificación (mayoritariamente citas judiciales inexistentes en la fuente) y la elegida era la que sí la superaba para el mismo prompt.

La innovación principal es el uso de DPO específicamente para penalizar alucinaciones en citas de jurisprudencia, un fallo típico en modelos legales. El tokenizador y la plantilla de chat se heredan sin cambios del modelo base. El modelo soporta un modo de razonamiento controlable mediante `enable_thinking=True|False`. No se dispone de información sobre el número total de tokens de entrenamiento ni sobre la composición completa del dataset más allá de los 6.013 ejemplos del LoRA v2.

## Capacidades

- Generación de texto jurídico en turco: respuestas sobre legislación, doctrina y jurisprudencia.
- Redacción de borradores de escritos y demandas con esqueletos y plantillas.
- Fundamento de respuestas con citas a fuentes normativas incluidas en el prompt.
- Modo de razonamiento (thinking) activable o desactivable mediante `enable_thinking`.
- Conversación multi-turno con plantilla de chat de Qwen.
- Verificación de tareas y citas integrada en el flujo de la aplicación (no como herramienta externa del modelo).
- Capacidades multilingües: limitadas al turco.
- No dispone de visión, audio ni tool calling documentado.

## Casos de uso

- Asistencia jurídica en escritorio: la aplicación PekBilen lo usa como motor local en Macs Apple Silicon para responder consultas legales sin conexión, aprovechando el formato MLX y el modo de razonamiento configurable.
- Redacción de borradores de escritos: el modelo genera esqueletos de demandas y escritos siguiendo las plantillas de la aplicación, con citas verificadas contra los documentos aportados en el prompt.
- Consulta de legislación turca: responde preguntas sobre artículos concretos (por ejemplo, el principio de buena fe del artículo 2 del Código Civil turco) con temperatura baja (0,3) y top-p 0,9 para respuestas deterministas.
- Revisión de citas jurisprudenciales: gracias al entrenamiento DPO que penaliza citas judiciales inventadas, es adecuado para tareas donde la exactitud de la referencia es crítica.
- Formación y estudio jurídico: resolución de preguntas tipo examen (evaluado con TRLawBench, 97 preguntas ÖSYM) para apoyo al estudio.
- Automatización de flujos documentales: integración en pipelines que requieren procesar documentos legales como fuente del prompt y generar respuestas con control de calidad automático.
- Despliegue local en hardware de consumo: al ocupar 6,16 GB en 5 bits, permite inferencia en Macs con 16 GB o más de memoria unificada sin depender de la nube.

## Benchmarks y rendimiento

Los resultados publicados por el autor se midieron con el motor MLX de la aplicación sobre Linux + NVIDIA (backend CUDA de MLX), no sobre Apple Silicon/Metal, con el razonamiento desactivado y 139 tareas de la aplicación (20 decisiones recientes no vistas en entrenamiento).

| Metrica | GGUF IQ4_XS | MLX 4-bit | MLX 5-bit |
|---|---:|---:|---:|
| Tareas de la aplicación (139) | 97 | 80 | no disponible |
| Mismas 125 tareas | 89 | 74 | 86 |
| Coincidencia de token más probable con bf16 (4.454 tokens) | no disponible | 95,4 % | 97,6 % |

Comparativa entre versiones del modelo (GGUF IQ4_XS, llama.cpp):

| Metrica | v1 | v2 | v2.1 |
|---|---:|---:|---:|
| Tareas de la aplicación, thinking activado | 82/139 | 96–97 | 102 |
| Tareas de la aplicación, thinking desactivado | 87/139 | 89–93 | 97 |
| Preguntas de legislación | 5/40 | 39 | 38 |
| TRLawBench (97 preguntas ÖSYM, thinking desactivado) | 44 | 46 | 47 |
| HukukBERT cloze (750 preguntas) | 47,7 % | 47,3 % | 47,7 % |

El paquete de 4 bits queda significativamente por detrás del GGUF (80 frente a 97 en 139 tareas, p = 0,006); el de 5 bits no se separa significativamente del GGUF (86 frente a 89 en 125 tareas, p = 0,65) y supera al de 4 bits (86 frente a 74, p = 0,02).

## Requisitos de hardware

- VRAM/memoria: aproximadamente 6,16 GB para los pesos en 5 bits; se recomienda un Mac Apple Silicon con 16 GB o más de memoria unificada.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4) con 16 GB o más; el autor midió en Linux + NVIDIA mediante el backend CUDA de MLX, que ocasionalmente falla en 5 bits.
- GPU de consumo: cabe en Macs de consumo con memoria unificada suficiente; no se documenta soporte para GPUs NVIDIA de consumo en producción.
- Despliegue: mlx-lm 0.32.2 con el cargador `qwen3_5` (el tipo `qwen3_5_text` no lo reconoce mlx-lm 0.32.x); no se documenta soporte para vLLM, llama.cpp u Ollama en esta variante MLX (existe una variante GGUF separada).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| qwen3.5-9b-tr-hukuk-v2.1-MLX-5bit | 8,95 B | no disponible | proprietary-private | MLX safetensors 5-bit | Ajuste legal en turco con DPO |
| Qwen/Qwen3.5-9B (base) | 9 B (aprox.) | no disponible | según modelo base | safetensors | Modelo generalista sin especialización legal |
| qwen3.5-9b-tr-hukuk-v2.1-GGUF (mismo autor) | 8,95 B | no disponible | proprietary-private | GGUF IQ4_XS | Misma calidad, orientado a llama.cpp |
| qwen3.5-9b-tr-hukuk-v2.1-MLX-4bit (mismo autor) | 8,95 B | no disponible | proprietary-private | MLX 4-bit (5,06 GB) | Menor tamaño pero peor rendimiento en tareas de la aplicación |

No se dispone de datos de benchmarks de modelos legales turcos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta turco; no se ha validado para otros idiomas.
- Riesgo de alucinación en citas judiciales y artículos legislativos, aunque el DPO busca reducirlo; el autor advierte que las salidas no sustituyen a un dictamen jurídico y que las referencias y cantidades deben verificarse en la fuente primaria.
- Licencia de propiedad privada (`proprietary-private`): prohibida la distribución no autorizada y restringido el uso comercial fuera de la aplicación del autor.
- Modelo exclusivamente de texto; no dispone de visión ni audio.
- El backend CUDA de MLX puede fallar de forma intermitente en 5 bits; las evaluaciones se hicieron en Linux + NVIDIA, no en Apple Silicon/Metal, por lo que el rendimiento en el hardware objetivo puede diferir.
- Longitud de contexto no documentada; el rendimiento en conversaciones muy largas no está validado.
- El paquete de 4 bits muestra un rendimiento claramente inferior en tareas de la aplicación, por lo que no se recomienda como sustituto del de 5 bits.
- No se documenta soporte de tool calling ni de agentes multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/webbrain-one/qwen3.5-9b-tr-hukuk-v2.1-MLX-5bit
- Variante GGUF: https://huggingface.co/webbrain-one/qwen3.5-9b-tr-hukuk-v2.1-GGUF
- Variante MLX 4-bit: https://huggingface.co/webbrain-one/qwen3.5-9b-tr-hukuk-v2.1-MLX-4bit
- Dataset de entrenamiento: https://huggingface.co/webbrain-one/hukuk-dataset-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- WebBrain: https://webbrain.one/
