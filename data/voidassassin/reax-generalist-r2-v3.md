# voidassassin/reax-generalist-r2-v3

## Resumen

Reax-generalist-r2-v3 es un modelo de lenguaje publicado por el usuario voidassassin en Hugging Face bajo licencia Apache 2.0 y acceso restringido (gated). Segun los metadatos del repositorio, se trata de un checkpoint en formato safetensors de aproximadamente 31.273 millones de parametros (unos 31,3 mil millones), lo que lo situa en la categoria de modelos de gran tamano tipo 30B. La etiqueta `gemma4` sugiere que deriva de la familia Gemma de Google, aunque no se confirma en la informacion disponible.

El modelo se presenta como "generalist" y con la revision "r2-v3", lo que apunta a un ajuste fino o una iteracion sobre una base previa orientada a tareas generales. El repositorio ocupa 62,6 GB, coherente con pesos en precision bf16/fp16 para 31B de parametros. No se dispone de model card publica con detalles de arquitectura, datos de entrenamiento, contexto o benchmarks.

La relevancia practica es limitada por ahora: apenas 10 descargas, 0 likes, acceso gated y ausencia de documentacion tecnica. Se trata de un artefacto de investigacion o experimento personal mas que de un modelo listo para produccion, y cualquier evaluacion seria requiere solicitar acceso y realizar validacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `gemma4` sugiere base tipo Gemma) |
| Parametros totales | 31.273.088.876 (~31,3B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos originales en safetensors, presumiblemente bf16/fp16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna (tipo de transformer, atencion, normalizacion, tokenizador) ni sobre el proceso de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO/SFT). La unica pista es la etiqueta `gemma4`, que sugiere una base derivada de la familia Gemma de Google, pero no se confirma ni la version concreta ni el grado de modificacion.

El tamano de 31,3B parametros y el repositorio de 62,6 GB son consistentes con un checkpoint denso en bf16 (2 bytes por parametro) mas posibles ficheros auxiliares. No hay evidencia de innovaciones tecnicas documentadas (atencion lineal, decodificacion especulativa, mezcla de expertos) en la informacion proporcionada.

## Capacidades

- Generacion de texto general: presumiblemente hereda las capacidades de la base, pero no se documentan.
- Razonamiento y matematicas: no confirmado.
- Generacion de codigo: no confirmado.
- Tool calling / function calling: no documentado.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas.
- Capacidades especiales (modo thinking, vision, audio): no documentadas.

## Casos de uso

Dado que no hay model card ni benchmarks, los casos de uso son hipoteticos y requieren validacion previa:

- Experimentacion en investigacion: serviria como checkpoint base para fine-tuning o para comparar tecnicas de ajuste sobre una base tipo Gemma de ~31B, siempre que se solicite acceso y se audite el comportamiento.
- Generacion de texto en prototipos internos: util para pruebas de concepto de asistentes conversacionales, asumiendo validacion manual de calidad y sesgos.
- Evaluacion comparativa de modelos 30B: puede emplearse como punto de comparacion frente a otros modelos densos de tamano similar en tareas de razonamiento y generacion.
- Fine-tuning especifico de dominio: al ser Apache 2.0, permite adaptacion a dominios concretos (legal, medico, tecnico) mediante SFT, previa verificacion de la calidad de la base.
- Generacion de codigo asistida en entornos controlados: solo si se valida su rendimiento en HumanEval o similares, que no estan publicados.
- Despliegue en infraestructura propia con vLLM o TGI: el formato safetensors y el tamano 31B permiten servirlo en GPUs de 80 GB (A100/H100) en bf16, o en GPUs de 24-48 GB con cuantizacion a 8 o 4 bits.
- Traduccion y procesamiento multilingue: solo tras verificar empiricamente el soporte de idiomas, no documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 63 GB solo para pesos, mas overhead de KV cache; requiere GPU de 80 GB (A100 80GB, H100 80GB) o multi-GPU.
- VRAM estimada en cuantizacion 8 bits: ~32 GB, viable en A100 40GB, L40S 48GB o RTX 6000 Ada 48GB.
- VRAM estimada en cuantizacion 4 bits: ~16-18 GB, viable en RTX 4090 24GB, RTX 3090 24GB o RTX 4080 16GB (con margen ajustado).
- GPUs recomendadas: A100 80GB o H100 80GB para bf16; L40S o RTX 6000 Ada para 8 bits; RTX 4090 para 4 bits.
- Opciones de despliegue: vLLM y TGI para safetensors en bf16; llama.cpp u Ollama requieren conversion previa a GGUF (no disponible en el repo).
- Latencia y throughput: no disponibles; dependen del hardware, la cuantizacion y la longitud de contexto, no documentada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| reax-generalist-r2-v3 | ~31,3B | no disponible | Apache 2.0 | Gated, 10 descargas | Sin model card ni benchmarks |
| Gemma 2 27B (Google) | 27B | 8K | Gemma license | Abierto | Base probable, con documentacion completa |
| Qwen2.5 32B | 32,5B | 128K | Apache 2.0 | Abierto | Contexto largo, benchmarks publicados |
| Mistral Small 24B | 24B | 32K | Apache 2.0 | Abierto | Alternativa densa con soporte comercial |

La comparacion es orientativa: al no existir datos de rendimiento del modelo evaluado, no es posible establecer una equivalencia real con las alternativas.

## Limitaciones y advertencias

- Ausencia total de model card: no hay informacion sobre datos de entrenamiento, sesgos, alineamiento ni evaluaciones de seguridad.
- Riesgo elevado de alucinacion y comportamientos no alineados al no documentarse RLHF/DPO.
- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face, lo que anade friccion para su uso y reproducibilidad.
- Licencia Apache 2.0 permite uso comercial, pero la falta de documentacion impide garantizar el cumplimiento de las condiciones de la base original (Gemma) si efectivamente deriva de ella.
- Idiomas soportados no confirmados: no asumir capacidades multilingues sin validacion.
- Contexto maximo desconocido: no planificar aplicaciones con ventanas largas sin verificar empiricamente.
- Popularidad muy baja (10 descargas, 0 likes): sin evidencia de comunidad, mantenimiento ni soporte.
- Fecha de creacion en los metadatos (2026-11-28) resulta anomala y conviene verificarla antes de cualquier uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/voidassassin/reax-generalist-r2-v3
