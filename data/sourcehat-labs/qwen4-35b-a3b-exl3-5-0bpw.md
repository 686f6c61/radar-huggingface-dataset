# SourceHat-Labs/Qwen4-35B-A3B-EXL3-5.0bpw

## Resumen

Qwen4-35B-A3B-EXL3-5.0bpw es una conversión cuantizada del checkpoint post-entrenado Qwen4-35B-A3B, publicada por SourceHat-Labs. Se trata de una cuantización EXL3 calibrada que reduce la precisión de los pesos seleccionados sin aplicar entrenamiento adicional ni ediciones de comportamiento. El modelo base es un Mixture-of-Experts (MoE) de Qwen con 32.742.714.003 parámetros totales según los tensores safetensors del repositorio.

La relevancia de esta release radica en su objetivo de despliegue: apunta a un presupuesto de 32 GiB de memoria, con una solicitud de texto de hasta 262.144 tokens y caché entera Q8. Los pesos de texto quedan en 5.004 bits por peso (bpw) efectivos, mientras que los expertos enrutados se almacenan a 4.039 bpw. El resto de tensores de texto (atención, cabeza de salida) conservan la precisión del modelo fuente.

La configuración nativa del modelo, con 1.048.576 tokens de contexto y su esquema RoPE, permanece inalterada. La conversión incluye además componentes auxiliares (Engram, visión y MTP) que se mantienen en sus pesos originales. El autor advierte explícitamente de que no se han evaluado el ajuste de memoria, la longitud de contexto efectiva ni la calidad de esta release.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) transformer, familia Qwen4 |
| Parametros totales | 32.742.714.003 |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens en la configuración nativa; release orientada a 262.144 tokens por solicitud de texto |
| Tipos de cuantizacion | EXL3 calibrada, 5.004 bpw efectivos en pesos de texto; expertos enrutados a 4.0 bpw antes de escalas (4.039 bpw almacenados); resto de tensores de texto en precisión fuente |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (64 ficheros, 65.501.756.584 bytes) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura Mixture-of-Experts. La conversión EXL3 mantiene intacta la topología: 40 capas objetivo con 256 expertos enrutados cada una, cuantizados a 4.039 bpw almacenados. Los tensores no expertos (atención, cabeza de salida) conservan la precisión del checkpoint fuente, y la tabla Engram se mantiene en BF16 original (128 tensores), pensada para cargarse bajo demanda desde NVMe con un loader compatible. Los pesos de visión y MTP también conservan la precisión de origen.

No se aplicó entrenamiento adicional, RLHF, DPO ni ninguna edición de comportamiento durante la conversión: es una cuantización calibrada pura. La configuración nativa de 1.048.576 tokens y el esquema RoPE no se modificaron. El autor no documenta el número de tokens de entrenamiento, la composición del dataset ni innovaciones de decodificación del modelo base en la información disponible.

## Capacidades

- Generación de texto y conversación multi-turno, según el pipeline declarado (text-generation, conversational).
- Razonamiento y procesamiento de contexto largo: la configuración nativa admite hasta 1.048.576 tokens, aunque esta release se orienta a 262.144 tokens por solicitud.
- Capacidades multimodales: el repositorio conserva los pesos de visión a precisión fuente, lo que sugiere soporte de entrada visual, aunque no se detalla en la información disponible.
- Componente MTP (multi-token prediction) conservado en precisión original, potencialmente útil para decodificación especulativa.
- Tabla Engram de 128 tensores en BF16 con carga bajo demanda desde disco.
- Soporte de tool calling, function calling, agentes y capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en servidor con 32 GiB de memoria: la release está calibrada para ese presupuesto, con caché Q8 y 262.144 tokens por solicitud, lo que permite servir un MoE de 32.700 millones de parámetros en hardware de gama media-alta sin recurrir a precisión completa.
- Procesamiento de documentos extensos: con hasta 262.144 tokens por petición se pueden analizar contratos, informes o bases de código completas en una sola pasada, aprovechando la ventana nativa del modelo base.
- Inferencia con offloading a NVMe: la tabla Engram se puede leer bajo demanda desde disco con un loader compatible, lo que reduce la huella en memoria a costa de latencia de acceso.
- Investigación en cuantización: sirve como referencia para estudiar el impacto de EXL3 a 5.004 bpw efectivos frente al checkpoint BF16 en tareas de calidad y perplexity, dado que el autor no publicó esas mediciones.
- Evaluación de decodificación especulativa: los pesos MTP conservados a precisión original permiten experimentar con multi-token prediction sobre un modelo cuantizado.
- Prototipado de asistentes conversacionales: el pipeline conversational y la licencia Apache 2.0 facilitan integrar el modelo en productos comerciales sin restricciones de licencia.
- Pruebas de pipelines multimodales: los pesos de visión intactos permiten validar flujos de imagen-texto antes de comprometerse con el modelo completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no se evaluaron el ajuste de memoria, la longitud de contexto ni la calidad de esta release.

## Requisitos de hardware

- VRAM estimada: la release apunta a 32 GiB de memoria total; el payload de pesos es de 65,50 GB, por lo que requiere offloading parcial o carga desde disco.
- GPU recomendadas: no especificadas por el autor; por presupuesto de memoria, encajan A100 40/80 GB, H100 y RTX 6000 Ada. No se confirma compatibilidad con GPUs de consumo de 24 GB.
- Cabe en consumer GPU: no confirmado; el objetivo de 32 GiB sugiere que una RTX 5090 (32 GB) podría ser el límite, pero no está verificado.
- Opciones de despliegue: se requiere un loader EXL3 que soporte Qwen4 MoE y streaming de la tabla Engram desde disco. No se mencionan vLLM, llama.cpp, Ollama ni TGI como compatibles.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-5.0bpw | 32.742.714.003 | 1.048.576 nativo; 262.144 por solicitud | EXL3 5.004 bpw efectivos | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (base) | no disponible en la información | 1.048.576 | BF16 original | Apache 2.0 (según upstream) | Hugging Face |
| Otras cuantizaciones del mismo base | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Calidad no evaluada: el autor no midió el impacto de la cuantización EXL3 en benchmarks; el rendimiento real frente al checkpoint BF16 es desconocido.
- Longitud de contexto no verificada: aunque la configuración nativa es de 1.048.576 tokens, la release se orienta a 262.144 y no se validó el comportamiento en esa ventana.
- Ajuste de memoria no confirmado: el objetivo de 32 GiB no está benchmarkeado.
- Dependencia de loader específico: requiere un EXL3 loader con soporte de Qwen4 MoE y streaming de Engram; no hay garantía de compatibilidad con stacks estándar.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; heredados del modelo base.
- Idiomas soportados: no disponibles.
- Uso comercial: la licencia Apache 2.0 lo permite, pero conviene revisar la model card upstream del modelo base para atribuciones y condiciones adicionales.
- Parámetros activos del MoE no disponibles, lo que impide estimar el coste computacional por token.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SourceHat-Labs/Qwen4-35B-A3B-EXL3-5.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint upstream concreto: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Licencia Apache 2.0: https://huggingface.co/SourceHat-Labs/Qwen4-35B-A3B-EXL3-5.0bpw/blob/main/LICENSE
