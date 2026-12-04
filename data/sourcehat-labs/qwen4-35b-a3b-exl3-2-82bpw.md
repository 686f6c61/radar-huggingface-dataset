# SourceHat-Labs/Qwen4-35B-A3B-EXL3-2.82bpw

## Resumen

Qwen4-35B-A3B-EXL3-2.82bpw es una conversión cuantizada del checkpoint post-entrenado Qwen4-35B-A3B, publicada por SourceHat-Labs. Se trata de una cuantización EXL3 calibrada que reduce la precisión de pesos seleccionados del modelo original sin aplicar entrenamiento adicional ni modificaciones de comportamiento. El resultado es un artefacto orientado a inferencia con un presupuesto de memoria muy ajustado, pensado para ejecutarse en sistemas con 16 GiB de memoria.

El modelo base es un Mixture-of-Experts (MoE) de la familia Qwen4, con 27.959.512.211 parámetros totales según los tensores safetensors del repositorio (el nombre comercial "35B-A3B" hace referencia a la nomenclatura del checkpoint original, no al recuento exacto de parámetros almacenados). La conversión mantiene la configuración nativa de 1.048.576 tokens de contexto y RoPE sin cambios, y emplea un esquema de cuantización mixta: expertos enrutados a 2.0 bpw antes de escalas (2.039 bpw almacenados), cabeza de salida K8 y proyecciones QKV, Z y de salida de las 30 capas de atención lineal cuantizadas, mientras el resto de tensores no expertos conserva la precisión de origen.

La relevancia de esta ficha radica en su enfoque de despliegue: apunta a un objetivo de 16 GiB con 262.144 tokens totales en una sola petición de texto y caché Q6 entera, y permite leer bajo demanda la tabla Engram original en BF16 desde NVMe con un cargador compatible. Es, por tanto, un artefacto para experimentación de inferencia de bajo consumo más que una release validada en calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer con capas de atención lineal; tag `qwen4_moe` |
| Parametros totales | 27.959.512.211 (según safetensors del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens (configuración nativa sin cambios); objetivo de release: 262.144 tokens totales en una petición de texto |
| Tipos de cuantizacion | EXL3 calibrada; 2.819 bpw efectivos en pesos de texto (incluyendo escalas y tensores de texto retenidos, excluyendo Engram, visión y MTP); expertos enrutados a 2.0 bpw antes de escalas, 2.039 bpw almacenados; cabeza de salida K8; caché Q6 entera |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (64 archivos, 55.935.321.092 bytes / 55,94 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un Mixture-of-Experts con 40 capas objetivo que contienen 256 expertos enrutados cada una, y 30 capas de atención lineal con proyecciones QKV, Z y de salida. La conversión EXL3 es calibrada y afecta únicamente a la precisión de pesos seleccionados: los expertos enrutados se almacenan a 2.039 bpw, la cabeza de salida se cuantiza a K8 y las proyecciones de las capas de atención lineal también se cuantizan, mientras que el resto de tensores no expertos mantiene la precisión del checkpoint fuente.

No se aplicó entrenamiento adicional ni edición de comportamiento durante la conversión. La tabla Engram se conserva en BF16 original (128 tensores) y puede leerse desde NVMe bajo demanda con un cargador compatible. Los pesos de visión y MTP se mantienen en la precisión de origen. La configuración nativa de 1.048.576 tokens de contexto y el esquema RoPE no se modificaron. El autor no documenta la composición del dataset de entrenamiento del modelo base, el número de tokens ni si hubo RLHF o DPO; esos datos corresponden a la model card upstream de Qwen, no incluida en la información disponible.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y matemáticas: capacidades heredadas del checkpoint base Qwen4-35B-A3B; no verificadas específicamente en esta conversión.
- Generación de código: heredada del modelo base; no evaluada en esta release.
- Procesamiento de visión: los pesos de visión se conservan en la precisión de origen, por lo que la capacidad multimodal del base podría mantenerse, aunque el autor no la valida.
- Soporte de tool calling y function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas (idiomas no disponibles).
- Capacidad especial: contexto nativo de 1.048.576 tokens y tabla Engram con lectura bajo demanda desde disco.

## Casos de uso

- Inferencia de contexto largo en hardware limitado: con un objetivo de 262.144 tokens totales en una sola petición y 16 GiB de memoria, el modelo permite procesar documentos extensos, libros o bases de código completas en equipos que no podrían alojar el checkpoint BF16 original.
- Experimentación con cuantización extrema: investigadores que estudian el impacto de 2 bpw en expertos enrutados pueden usar esta release como referencia reproducible frente al modelo base.
- Despliegue en estaciones de trabajo con NVMe: la lectura bajo demanda de la tabla Engram desde disco permite separar el almacenamiento de pesos fríos del espacio en memoria, útil en entornos con RAM/VRAM escasa y almacenamiento rápido.
- Prototipado de asistentes conversacionales de contexto amplio: la ventana nativa de 1.048.576 tokens facilita conversaciones con historial muy largo sin truncado agresivo.
- Evaluación comparativa de cargadores EXL3: sirve para validar implementaciones de carga que soporten MoE Qwen4 y streaming de Engram.
- Investigación sobre degradación por cuantización: al conservar visión y MTP en precisión original y cuantizar solo partes del texto, permite aislar el efecto de la cuantización en distintas familias de tensores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no se evaluaron el ajuste de memoria, la longitud de contexto ni la calidad de esta release.

## Requisitos de hardware

- VRAM/memoria objetivo: 16 GiB según el autor, con 262.144 tokens totales en una petición de texto y caché Q6 entera.
- Peso total de los safetensors: 55,94 GB (64 archivos), por lo que se requiere almacenamiento NVMe además de la memoria de inferencia.
- GPU recomendadas: no disponible; el objetivo de 16 GiB sugiere GPUs de consumo de gama alta (por ejemplo, RTX 4080/4090 de 16-24 GB) o GPUs profesionales con al menos 16 GB, aunque el autor no especifica modelos.
- ¿Cabe en GPU de consumo? Potencialmente sí, según el objetivo de 16 GiB declarado, pero no verificado ni benchmarkeado.
- Opciones de despliegue: cargador EXL3 que soporte Qwen4 MoE y streaming de la tabla Engram nativa desde disco. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-2.82bpw (este) | 27,96 B (safetensors) | 1.048.576 nativo; objetivo 262.144 | EXL3, 2.819 bpw efectivos | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (base) | no disponible en la información | 1.048.576 | BF16 original | Apache 2.0 (según upstream) | Hugging Face |
| Otras cuantizaciones del mismo base | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otras conversiones comparables en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 2.039 bpw en expertos enrutados puede degradar la calidad de forma no medida; el autor no publicó evaluaciones de calidad.
- El ajuste de memoria y la longitud de contexto efectiva no fueron benchmarkeados; el objetivo de 16 GiB y 262.144 tokens es declarativo, no verificado.
- Requiere un cargador EXL3 específico con soporte de Qwen4 MoE y streaming de Engram; no es compatible con cargadores estándar de transformers sin adaptación.
- La tabla Engram en BF16 debe leerse desde NVMe bajo demanda, lo que introduce dependencia de almacenamiento rápido y puede afectar la latencia.
- Riesgo de alucinación y sesgos: no documentados para esta conversión; se heredan los del modelo base, no evaluados aquí.
- Idiomas soportados no especificados.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la model card upstream de Qwen para atribución y condiciones adicionales.
- Repositorio sin descargas ni likes en el momento de la consulta; no hay evidencia de validación por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/SourceHat-Labs/Qwen4-35B-A3B-EXL3-2.82bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint upstream pinneado: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Licencia: https://huggingface.co/SourceHat-Labs/Qwen4-35B-A3B-EXL3-2.82bpw/blob/main/LICENSE
