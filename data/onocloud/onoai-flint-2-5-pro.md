# onocloud/onoai-flint-2.5-pro

## Resumen

OnoAI Flint 2.5 Pro es un modelo de generación de texto desarrollado por OnoCloud, un ajuste fino (fine-tuning) del modelo base Qwen2.5-3B-Instruct de Alibaba. Con 3.085.938.688 parámetros totales (aproximadamente 3,09 mil millones), se posiciona como un modelo compacto orientado a despliegues empresariales con requisitos de hardware moderados. El modelo se distribuye bajo la licencia propietaria "onocloud-sovereign-license" y requiere acceso restringido (gated) en Hugging Face, lo que sugiere un enfoque hacia clientes empresariales con condiciones de uso controladas.

La propuesta del modelo gira en torno a los conceptos de "soberanía" y despliegue empresarial que aparecen en sus etiquetas (sovereign, enterprise, onocloud), así como un supuesto soporte para árabe e inglés según los tags, aunque el campo de idiomas declarado en la model card solo indica inglés. El modelo se ofrece en formatos safetensors y GGUF, lo que facilita tanto la inferencia con transformers como el despliegue cuantizado en entornos de recursos limitados.

Por su tamaño y su base Qwen2.5-3B-Instruct, Flint 2.5 Pro resulta relevante para equipos que necesitan un modelo conversacional ligero, desplegable en una única GPU de consumo, con soporte de tool calling heredado del modelo base y la posibilidad de ejecutarse en local. La escasez de documentación pública y de benchmarks publicados limita, sin embargo, la evaluación independiente de su rendimiento real frente al modelo original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Qwen2, según tag `qwen2`) |
| Parámetros totales | 3.085.938.688 (~3,09 B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base Qwen2.5-3B-Instruct soporta hasta 32.768 tokens, pero no se confirma para este fine-tuning) |
| Tipos de cuantización | GGUF disponible (niveles concretos no especificados); safetensors en precisión original no detallada |
| Idiomas soportados | inglés (campo oficial); los tags mencionan árabe (`ar`) e inglés (`en`) |
| Licencia | onocloud-sovereign-license (licencia propietaria, acceso restringido) |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo es un fine-tuning del checkpoint unsloth/Qwen2.5-3B-Instruct, que a su vez es una versión optimizada del Qwen2.5-3B-Instruct de Alibaba. La arquitectura subyacente es un transformer decoder-only con atención por ventanas deslizantes combinada con atención completa global, mecanismo característico de la familia Qwen2, e incluye componentes como RMSNorm, activación SwiGLU y embeddings rotatorios (RoPE). El modelo base incorpora además sesgos de atención (QKV bias), una particularidad de Qwen2.

No se dispone de información pública sobre el proceso de entrenamiento del fine-tuning: no se especifican el número de tokens utilizados, la composición del dataset, si se aplicaron técnicas de RLHF, DPO o SFT, ni las innovaciones técnicas introducidas por OnoCloud. La etiqueta `sovereign` y la orientación empresarial sugieren un ajuste orientado a dominios concretos o a requisitos de despliegue controlado, pero no hay documentación que lo confirme. Tampoco se detalla si se modificó la longitud de contexto del modelo base ni si se alteró el tokenizador.

## Capacidades

- Generación de texto y conversación multi-turno, heredadas del modelo base Qwen2.5-3B-Instruct.
- Razonamiento y matemáticas básicas propias de un modelo de 3B parámetros (capacidad limitada en comparación con modelos mayores).
- Generación de código, con soporte razonable para lenguajes populares gracias al entrenamiento del modelo base.
- Tool calling / function calling: el modelo base Qwen2.5-Instruct soporta llamadas a funciones, aunque no se confirma explícitamente para este fine-tuning.
- Capacidades multilingües: inglés confirmado; árabe mencionado en los tags pero no verificado en la documentación.
- Formato de instrucciones: se desconoce si mantiene la plantilla ChatML de Qwen2.5 o introduce un formato propio.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito (thinking mode).

## Casos de uso

- Asistente conversacional en local para equipos de desarrollo: con ~3 B parámetros, el modelo cabe en GPUs de consumo y permite prototipar chatbots internos sin depender de APIs externas, algo coherente con la orientación "soberana" del modelo.
- Despliegue en entornos con requisitos de soberanía de datos: la licencia propietaria y el acceso controlado permiten a organizaciones mantener los datos y los pesos dentro de su infraestructura, evitando el envío de información sensible a terceros.
- Generación de código asistida en IDE: el modelo base Qwen2.5-3B-Instruct tiene competencia aceptable en autocompletado y explicación de código, y el formato GGUF permite integrarlo en herramientas locales tipo llama.cpp u Ollama.
- Procesamiento de texto en inglés para tareas de resumen y extracción: clasificación de documentos, resumen de correos o extracción de entidades en pipelines por lotes donde el coste por token y la latencia importan.
- Atención al cliente automatizada de baja complejidad: con contexto multi-turno y una ventana de contexto presumiblemente amplia (heredada del base), puede gestionar FAQs y derivaciones, siempre con supervisión humana.
- Evaluación y experimentación en investigación: al ser un fine-tuning sobre un modelo abierto conocido, sirve para estudiar el impacto del ajuste fino en dominios específicos comparándolo con el checkpoint original.
- Despliegue en dispositivos con recursos limitados: la disponibilidad de GGUF permite ejecutarlo en portátiles con GPU modesta o incluso en CPU, para demos y pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. No se dispone de datos de MMLU, HumanEval, GSM8K ni de comparaciones oficiales con el modelo base Qwen2.5-3B-Instruct.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6-7 GB en FP16/BF16 (3,09 B parámetros × 2 bytes más overhead); en cuantización de 8 bits, unos 3,5-4 GB; en 4 bits (GGUF Q4), unos 2-2,5 GB.
- GPU recomendadas: A100, H100 o L40S para despliegues de producción con concurrencia; RTX 4090, RTX 3090 o RTX 4080 para desarrollo y despliegues de un solo usuario.
- Cabe en GPU de consumo: sí. Una RTX 3060 de 12 GB, una RTX 4060 Ti de 16 GB o incluso GPUs con 8 GB en cuantización de 4 bits pueden ejecutarlo.
- Opciones de despliegue: transformers (formato safetensors), llama.cpp y Ollama (formato GGUF), vLLM y TGI (compatibles con la arquitectura Qwen2, aunque no verificados para este checkpoint). La etiqueta `endpoints_compatible` sugiere compatibilidad con Hugging Face Inference Endpoints.
- Latencia y throughput: no disponibles. Como referencia orientativa de la arquitectura, un modelo de 3 B en una RTX 4090 puede superar decenas de tokens por segundo en FP16, pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| OnoAI Flint 2.5 Pro | ~3,09 B | no disponible | onocloud-sovereign-license (propietaria) | Restringida (gated) |
| Qwen2.5-3B-Instruct | ~3,09 B | 32.768 tokens (128K con RoPE scaling configurado) | Apache 2.0 | Pública |
| Llama 3.2 3B Instruct | ~3,21 B | 128.000 tokens | Llama 3.2 Community License | Pública (con registro) |
| Phi-3.5-mini-instruct | ~3,8 B | 128.000 tokens | MIT | Pública |

La comparativa se limita a parámetros, contexto y licencia, ya que no hay benchmarks publicados de Flint 2.5 Pro que permitan comparar rendimiento. Frente al modelo base Qwen2.5-3B-Instruct, la principal diferencia es la licencia: Flint 2.5 Pro es propietario y de acceso restringido, mientras que el original es Apache 2.0 y de descarga libre. Llama 3.2 3B y Phi-3.5-mini son alternativas con licencias más permisivas y contextos documentados más amplios.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados. Al derivar de Qwen2.5-3B-Instruct, hereda los sesgos de los datos de entrenamiento del modelo base, pero no se ha publicado ninguna evaluación al respecto.
- Riesgo de alucinación: inherente a los modelos de 3 B parámetros, especialmente en tareas de razonamiento complejo, datos factuales y matemáticas. No hay evaluaciones publicadas que lo cuantifiquen.
- Limitaciones de contexto e idioma: el contexto máximo no está documentado; el soporte de árabe figura en los tags pero no en la model card, por lo que debe validarse antes de usarlo en producción. El inglés es el único idioma confirmado.
- Restricciones de licencia: la licencia onocloud-sovereign-license es propietaria y el acceso está restringido (gated). Es imprescindible revisar los términos antes de cualquier uso comercial; no se puede asumir permiso de redistribución ni de uso comercial sin aceptar las condiciones en Hugging Face.
- Caveats para producción: la documentación pública es mínima (sin model card detallada, sin benchmarks, sin formato de prompt documentado), lo que dificulta la integración fiable. El número de descargas (141) y la ausencia de likes indican una adopción muy baja y escasa validación comunitaria.
- Fecha de creación futura (2026-11-21): el registro del repositorio presenta una fecha posterior a la actual, lo que puede indicar un error de metadatos o un repositorio planificado; conviene verificar la integridad del checkpoint antes de usarlo.

## Enlaces

- Hugging Face: https://huggingface.co/onocloud/onoai-flint-2.5-pro
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-3B-Instruct
- Modelo original de Alibaba: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Página del autor en Hugging Face: https://huggingface.co/onocloud
