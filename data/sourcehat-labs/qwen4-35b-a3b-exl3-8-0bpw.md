# SourceHat-Labs/Qwen4-35B-A3B-EXL3-8.0bpw

## Resumen

Qwen4-35B-A3B-EXL3-8.0bpw es una conversión cuantizada del checkpoint post-entrenado Qwen4-35B-A3B, publicada por SourceHat-Labs. Se trata de una cuantización EXL3 calibrada que reduce la precisión de los pesos de los expertos enrutados a 8.0 bits por peso (8.039 bpw almacenados) manteniendo el resto de tensores de texto en su precisión original. El modelo base es un transformer de tipo mixture-of-experts (MoE) desarrollado por Qwen, con 40.795.777.683 parámetros totales según los safetensors del repositorio.

La relevancia de esta ficha radica en que permite ejecutar un MoE de gran tamaño con una huella de pesos de 81,61 GB distribuidos en 64 ficheros safetensors, manteniendo la configuración nativa de 1.048.576 tokens de contexto y RoPE sin cambios. La conversión no aplica entrenamiento adicional ni ediciones de comportamiento: solo modifica la precisión de pesos seleccionados.

El autor advierte que no se han evaluado el ajuste de memoria, la longitud de contexto efectiva ni la calidad para esta release concreta, por lo que cualquier despliegue en producción debe validarse empíricamente. La licencia es Apache 2.0, lo que facilita el uso comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE), tag `qwen4_moe`; configuración nativa de 1.048.576 tokens con RoPE sin cambios |
| Parametros totales | 40.795.777.683 |
| Parametros activos | No disponible (el modelo base se denomina A3B, pero no se detalla el número de parámetros activos en la información proporcionada) |
| Longitud de contexto | 1.048.576 tokens en configuración nativa; la release indica 262.144 tokens totales en una única petición de texto |
| Tipos de cuantizacion | EXL3 calibrada: expertos enrutados a 8.0 bpw (8.039 bpw almacenados), pesos de texto a 8.681 bpw efectivos; resto de tensores de texto en precisión de origen |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (64 ficheros, 81.607.947.944 bytes) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 40 capas objetivo que contienen 256 expertos enrutados cada una, según detalla la model card de la conversión. La cuantización EXL3 actúa sobre los expertos enrutados de esas 40 capas, fijándolos a 8.0 bpw antes de escalas y 8.039 bpw almacenados. Los tensores no expertos (cabeza de salida, atención y otros pesos de texto) conservan la precisión del checkpoint original, con un total de 8.681 bpw efectivos incluyendo escalas y tensores de texto retenidos, excluyendo Engram, visión y MTP.

La release conserva además la tabla Engram original en BF16 (128 tensores) que un cargador compatible puede leer desde NVMe bajo demanda, así como los pesos de visión y MTP en su precisión de origen. No se aplicó entrenamiento adicional ni ediciones de comportamiento: es una conversión puramente de precisión. La model card no documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y conversación multi-turno, según el pipeline `text-generation` y los tags `conversational`.
- Razonamiento y matemáticas: no se documentan capacidades específicas en la información disponible.
- Generación de código: no se documenta explícitamente en la model card.
- Tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles; el campo de idiomas figura como no disponible.
- Capacidades especiales: la release incluye pesos de visión y MTP en precisión de origen, lo que sugiere soporte multimodal y de predicción multi-token en el modelo base, aunque la model card no detalla su funcionamiento en esta conversión.
- Tabla Engram en BF16 con 128 tensores, legible desde disco bajo demanda por un cargador compatible.

## Casos de uso

- Despliegue de un MoE de 40.000 millones de parámetros en infraestructura con suficiente VRAM o con streaming desde NVMe: la cuantización a 8.0 bpw reduce la huella frente a BF16 y permite servir el modelo con 81,61 GB de pesos en disco, adecuado para clústeres con GPUs de 80 GB o configuraciones multi-GPU.
- Procesamiento de documentos largos: la ventana nativa de 1.048.576 tokens y la release con 262.144 tokens por petición permiten analizar contratos, informes o bases de código extensas en una sola pasada sin truncar el contexto.
- Investigación sobre cuantización EXL3: el repositorio sirve como referencia para estudiar el impacto de 8.0 bpw en expertos enrutados frente a otras precisiones, con la advertencia de que no se han publicado benchmarks de calidad para esta release.
- Evaluación comparativa de cargadores EXL3: al requerir un loader que soporte Qwen4 MoE y streaming de Engram desde disco, es un caso de prueba para validar implementaciones de inferencia.
- Generación de texto conversacional en entornos con licencia Apache 2.0: útil para prototipos y productos comerciales que necesiten un modelo de gran contexto sin restricciones de licencia copyleft.
- Servicio de inferencia con caché Q8 entera: la release especifica caché Q8 entera, lo que reduce el coste de memoria del KV cache en contextos largos frente a cachés de mayor precisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que el ajuste de memoria, la longitud de contexto y la calidad no fueron evaluados para esta release.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; los pesos suman 81,61 GB, por lo que se necesita al menos esa capacidad más el espacio para caché KV Q8 y activaciones.
- GPU recomendadas: no especificadas por el autor. Por tamaño de pesos, encaja en configuraciones multi-GPU con A100 80 GB, H100 80 GB o similares; una única GPU de 80 GB no cubre los 81,61 GB de pesos.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 3090 (24 GB) sin offloading a RAM o NVMe.
- Opciones de despliegue: se requiere un cargador EXL3 que soporte Qwen4 MoE y streaming de la tabla Engram desde NVMe. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la información proporcionada.
- Latencia y throughput: no disponibles; no se han publicado mediciones para esta release.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-8.0bpw (este) | 40.795.777.683 | 1.048.576 nativo; 262.144 por petición | Apache 2.0 | safetensors EXL3 | Cuantización 8.0 bpw de expertos; sin benchmarks publicados |
| Qwen4-35B-A3B (base) | No disponible | 1.048.576 nativo | Apache 2.0 | safetensors BF16 | Checkpoint original post-entrenado; precisión completa |
| Otras cuantizaciones EXL3 del mismo base | No disponible | No disponible | Apache 2.0 | safetensors EXL3 | No se dispone de datos de otras precisiones en la información proporcionada |

No se dispone de información sobre modelos alternativos de otros autores con los que comparar parámetros, contexto o rendimiento en la información proporcionada.

## Limitaciones y advertencias

- No se han publicado benchmarks de calidad, memoria ni contexto para esta release; la model card lo declara explícitamente.
- La cuantización a 8.0 bpw en expertos enrutados puede degradar la calidad frente al checkpoint BF16 original; no hay datos que cuantifiquen esa pérdida.
- Requiere un cargador EXL3 específico con soporte de Qwen4 MoE y streaming de Engram desde disco; los runtimes estándar (llama.cpp, vLLM, Ollama) no están confirmados.
- La tabla Engram en BF16 debe leerse desde NVMe bajo demanda, lo que añade latencia y dependencia de almacenamiento rápido.
- El campo de idiomas no está disponible, por lo que no se puede garantizar cobertura multilingüe.
- Riesgo de alucinación y sesgos: no documentados para esta release; deben evaluarse en el modelo base.
- Uso comercial permitido por Apache 2.0, sujeto a atribución y a las condiciones de la licencia.
- La fecha de creación del repositorio (2026-12-04) y el estado del modelo base deben verificarse en el repositorio upstream antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SourceHat-Labs/Qwen4-35B-A3B-EXL3-8.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint upstream referenciado: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Licencia Apache 2.0: https://huggingface.co/SourceHat-Labs/Qwen4-35B-A3B-EXL3-8.0bpw/blob/main/LICENSE
