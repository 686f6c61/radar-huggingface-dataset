# SourceHat-Labs/Qwen4-35B-A3B-EXL3-8.0bpw

## Resumen

Qwen4-35B-A3B-EXL3-8.0bpw es una conversión cuantizada del checkpoint post-entrenado Qwen4-35B-A3B, publicada por SourceHat-Labs. Se trata de una cuantización EXL3 calibrada orientada al motor de inferencia exllamav3, que reduce la precisión de los pesos de los expertos enrutados a 8.0 bpw (bits por peso) manteniendo el resto de tensores de texto en su precisión original. El resultado es un artefacto de 81,61 GB distribuido en 64 ficheros safetensors.

El modelo base es un transformer de tipo mixture-of-experts (MoE) con 40.795.777.683 parámetros totales y 35B de parámetros nominales, del que se activan aproximadamente 3B por token (de ahí la denominación A3B). La conversión no aplica entrenamiento adicional ni ediciones de comportamiento: solo modifica la precisión de pesos seleccionados, por lo que hereda las capacidades y limitaciones del checkpoint original de Qwen.

La relevancia de esta ficha radica en que permite ejecutar un MoE de gran tamaño con una ventana de contexto nativa de 1.048.576 tokens sobre hardware más modesto que el BF16 original, a costa de una pérdida de calidad no cuantificada por el autor. El repositorio tiene 216 descargas y 1 like en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE), familia Qwen4 |
| Parametros totales | 40.795.777.683 |
| Parametros activos | aproximadamente 3B (denominacion A3B; sin desglose oficial en la informacion disponible) |
| Longitud de contexto | 1.048.576 tokens nativos de configuracion; 262.144 tokens en una sola peticion de texto segun la model card |
| Tipos de cuantizacion | EXL3 calibrada: 8.681 bpw efectivos en texto, 8.0 bpw en expertos enrutados (8.039 bpw almacenados), resto de tensores de texto en precision original |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (64 ficheros, 81.607.947.944 bytes) para exllamav3 |

## Arquitectura y entrenamiento

El modelo es un transformer MoE con 40 capas objetivo cuantizadas y 256 expertos enrutados por capa. La conversión EXL3 afecta únicamente a los pesos de los expertos enrutados (8.0 bpw antes de escalas, 8.039 bpw almacenados) y deja intactos en su precisión de origen el resto de tensores de texto, incluida la cabeza de salida y la atención. La tabla Engram se conserva en BF16 original (128 tensores) y puede leerse bajo demanda desde NVMe con un cargador compatible. Los pesos de visión y MTP también mantienen la precisión de origen.

No se aplicó entrenamiento adicional ni ediciones de comportamiento durante la conversión: es una cuantización calibrada pura. La configuración nativa del modelo y el RoPE no se modifican, y la release apunta a una mayor precisión con 262.144 tokens totales en una petición de texto y una caché Q8 entera. El autor indica explícitamente que no se han evaluado el ajuste de memoria, la longitud de contexto efectiva ni la calidad de esta release.

## Capacidades

- Generación de texto y conversación multi-turno, heredadas del checkpoint Qwen4-35B-A3B original.
- Razonamiento y matemáticas: capacidades del modelo base, no verificadas específicamente en esta cuantización.
- Generación de código: presumible en la familia Qwen4, sin datos específicos en la información disponible.
- Visión: el repositorio incluye pesos de visión a precisión original, por lo que el modelo conserva la torre visual del base.
- Tool calling y function calling: no confirmado explícitamente en la model card; depende del checkpoint base.
- Modo de razonamiento extendido: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles; los idiomas no están declarados en el repositorio.

## Casos de uso

- Procesamiento de documentos largos: con 262.144 tokens por petición y 1.048.576 de contexto nativo, el modelo puede analizar contratos, informes o bases de código extensas en una sola pasada, algo inviable en modelos de contexto corto.
- Asistentes conversacionales de dominio: el MoE activa solo unos 3B de parámetros por token, lo que reduce el coste de cómputo por inferencia frente a un denso de 40B y hace viable servir conversaciones multi-turno en producción con exllamav3.
- Análisis de repositorios y generación de código asistida: la ventana larga permite incluir múltiples ficheros como contexto; conviene validar la calidad de la cuantización en tareas de código antes de desplegar.
- RAG sobre corpus extensos: la caché Q8 entera y el contexto de 262K reducen la necesidad de trocear documentos, simplificando pipelines de recuperación aumentada.
- Investigación sobre cuantización: el artefacto sirve como referencia para medir el impacto de EXL3 a 8 bpw en un MoE de 40B con expertos a 8.0 bpw, comparándolo con el BF16 original.
- Despliegue en estaciones de trabajo con GPU única de 80 GB: el peso de 81,61 GB en disco y la caché Q8 permiten cargar el modelo en una A100 o H100 de 80 GB con streaming de la tabla Engram desde NVMe.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que no se evaluaron el ajuste de memoria, la longitud de contexto ni la calidad de esta release.

## Requisitos de hardware

- VRAM estimada: el payload de pesos es de 81,61 GB; con caché Q8 y overhead de runtime, se requiere una GPU de 80 GB como mínimo para carga completa, o streaming desde NVMe de la tabla Engram y posible offload parcial.
- GPU recomendadas: A100 80 GB, H100 80 GB, H200. En GPUs consumer de 24 GB (RTX 4090) no cabe el modelo completo; requeriría offload agresivo a RAM/NVMe con penalización severa de latencia.
- Cabe en consumer GPU: no de forma completa. Solo con offload parcial, no recomendado para producción.
- Opciones de despliegue: exclusivamente exllamav3 con soporte de Qwen4 MoE y streaming en disco de la tabla Engram nativa. No es compatible con vLLM, llama.cpp, Ollama ni TGI en el formato EXL3.
- Latencia y throughput: no disponibles; no medidos por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-8.0bpw | 40,8B totales, ~3B activos | 1.048.576 nativo / 262.144 por peticion | EXL3 8 bpw | Apache 2.0 | Hugging Face, exllamav3 |
| Qwen4-35B-A3B (base) | 40,8B totales, ~3B activos | 1.048.576 | BF16 | Apache 2.0 | Hugging Face |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La calidad de la cuantización EXL3 a 8 bpw no ha sido evaluada por el autor; puede degradar tareas sensibles como matemáticas o código frente al BF16 original.
- El ajuste de memoria y la longitud de contexto efectiva no están verificados: los 262.144 tokens por petición son una afirmación de la model card, no un resultado medido.
- La tabla Engram requiere un cargador que soporte streaming desde NVMe; sin él, el modelo no carga correctamente.
- Compatibilidad restringida a exllamav3: no se puede usar con vLLM, llama.cpp, Ollama ni TGI, lo que limita su integración en stacks estándar.
- Idiomas soportados no declarados en el repositorio; no se puede garantizar cobertura multilingüe sin consultar el modelo base.
- Riesgo de alucinación inherente al modelo base, no mitigado ni evaluado en esta conversión.
- Licencia Apache 2.0 permite uso comercial, pero el autor remite al repositorio upstream para la atribución y la model card original.
- Sesgos conocidos: no documentados en la información disponible; se heredan del checkpoint Qwen4-35B-A3B.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SourceHat-Labs/Qwen4-35B-A3B-EXL3-8.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint upstream fijado: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Licencia Apache 2.0: https://huggingface.co/SourceHat-Labs/Qwen4-35B-A3B-EXL3-8.0bpw/blob/main/LICENSE
