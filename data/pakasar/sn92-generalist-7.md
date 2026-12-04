# pakasar/sn92-generalist-7

## Resumen

sn92-generalist-7 es un ajuste fino (finetune) del modelo MachinePulseAI/karpo-decision-31B, publicado por el usuario pakasar en Hugging Face. Con 31.273.088.876 parámetros (~31,3 mil millones) y pesos en formato safetensors, se presenta como un modelo de la familia "gemma4" según sus etiquetas, orientado al ecosistema de subredes de Bittensor (sn92) y con la etiqueta "reax". Su propósito declarado, a juzgar por el nombre "generalist", es actuar como modelo generalista dentro de un pipeline de agentes o validadores de esa subred.

El modelo es relevante en el contexto de la experimentación con modelos de gran tamaño sobre infraestructuras descentralizadas: parte de un checkpoint de 31B ya ajustado para toma de decisiones ("karpo-decision") y lo reajusta con licencia Apache 2.0, lo que facilita su reutilización comercial. No obstante, la información pública es extremadamente escasa: no hay model card descriptiva, no se especifican idiomas, no hay datos de benchmarks ni detalles del dataset de entrenamiento.

Se trata de un artefacto de acceso restringido (gated), con solo 6 descargas y 0 likes en el momento de la consulta, lo que sugiere un uso interno o experimental dentro de la comunidad de la subred más que un modelo de propósito general validado por la comunidad. Cualquier evaluación rigurosa debe partir de la base (karpo-decision-31B) y de la arquitectura Gemma, dado que los detalles propios del finetune no están documentados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, segun etiquetas; detalles no disponibles) |
| Parametros totales | 31.273.088.876 (~31,3 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos originales en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | MachinePulseAI/karpo-decision-31B |
| Tamano del repositorio | 62,6 GB |
| Acceso | Restringido (gated) |
| Descargas / likes | 6 / 0 |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de la familia Gemma 4, heredada del checkpoint base MachinePulseAI/karpo-decision-31B. El repositorio no documenta la configuración exacta (número de capas, dimensiones ocultas, cabezas de atención, uso de atención local/global, etc.), por lo que estos datos deben consultarse en la model card del modelo base. El tamaño de 31,3 B de parámetros y los 62,6 GB del repositorio son coherentes con pesos en precisión bf16/fp16 sin cuantizar.

No se dispone de información sobre el dataset de ajuste fino, el número de tokens utilizados, la composición de los datos ni si se emplearon técnicas de RLHF, DPO o SFT. Las etiquetas "reax", "bittensor" y "sn92" apuntan a un entrenamiento orientado a tareas de una subred de Bittensor (probablemente evaluación, razonamiento o decisión en un entorno de agentes), pero no hay documentación técnica que lo confirme. Tampoco se documentan innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base de 31B.
- Toma de decisiones y razonamiento multi-paso, según el nombre del checkpoint base ("karpo-decision").
- Posible integración en pipelines de agentes y validadores de la subred Bittensor sn92 (no confirmado por documentación).
- Capacidades multilingües: no disponibles (no se especifican idiomas).
- Soporte de tool calling / function calling: no disponible.
- Capacidades de visión o audio: no disponibles.
- Modo "thinking" explícito: no disponible.

## Casos de uso

- Evaluación de agentes en subredes Bittensor: el modelo puede emplearse como policy o evaluador dentro de la subred sn92, dado su origen y etiquetado específicos para ese ecosistema.
- Razonamiento generalista en pipelines internos: con 31,3 B de parámetros ofrece capacidad de razonamiento suficiente para tareas de clasificación, extracción y generación en entornos controlados.
- Prototipado de sistemas de decisión: al derivar de un checkpoint orientado a decisiones, sirve para experimentar con flujos de decisión automatizada antes de invertir en modelos mayores.
- Generación de texto asistida en investigación: útil como baseline de 31B con licencia Apache 2.0 para comparativas académicas.
- Fine-tuning posterior: al ser un modelo abierto con licencia permisiva, puede servir como punto de partida para ajustes específicos de dominio.
- Despliegue en infraestructura propia: los pesos safetensors permiten servirlo con frameworks estándar (vLLM, TGI) en clústeres con GPUs de 80 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16/fp16: aproximadamente 62,6 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda un mínimo de 80 GB de VRAM.
- Cuantización a 8 bits: ~32 GB de VRAM (cabe en una A100 40 GB con margen limitado o en dos RTX 4090).
- Cuantización a 4 bits: ~16-18 GB de VRAM (cabe en una RTX 4090 de 24 GB, con contexto reducido).
- GPUs recomendadas: A100 80 GB, H100 80 GB, o configuraciones multi-GPU (2x RTX 4090/3090) para precisión completa.
- Consumer GPU: sí, en cuantización 4 bits en RTX 4090/3090; en 8 bits requiere dos GPUs de 24 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp (si se generan GGUF), Ollama (previo convertido). No se publican cuantizaciones oficiales.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| sn92-generalist-7 | 31,3 B | no disponible | Apache 2.0 | Gated, 6 descargas |
| MachinePulseAI/karpo-decision-31B (base) | ~31 B | no disponible | no disponible | Consultar en HF |
| Gemma 2 27B | 27 B | 8K | Gemma license | Abierto |
| Qwen2.5 32B | 32,5 B | 128K | Apache 2.0 | Abierto |

La comparativa con Gemma 2 27B y Qwen2.5 32B es orientativa por tamaño; no hay datos de rendimiento del modelo para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Ausencia total de model card: no hay información sobre datos de entrenamiento, sesgos o evaluación.
- Riesgo elevado de alucinación no cuantificado, al no existir benchmarks publicados.
- Idiomas soportados desconocidos; no se garantiza un rendimiento adecuado en castellano.
- Longitud de contexto desconocida, lo que impide planificar su uso en tareas de contexto largo.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que puede limitar su uso automatizado en producción.
- Comunidad mínima (6 descargas, 0 likes): sin validación externa ni reportes de uso.
- Aunque la licencia es Apache 2.0, conviene verificar la licencia del modelo base (karpo-decision-31B) y de Gemma 4, que pueden imponer restricciones adicionales.
- No se publican cuantizaciones oficiales; el usuario debe generarlas y validarlas por su cuenta.

## Enlaces

- Hugging Face: https://huggingface.co/pakasar/sn92-generalist-7
- Modelo base: https://huggingface.co/MachinePulseAI/karpo-decision-31B
- Bittensor: https://bittensor.com
- Documentación de subredes de Bittensor: https://docs.bittensor.com
