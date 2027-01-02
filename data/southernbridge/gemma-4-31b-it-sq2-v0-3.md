# SouthernBridge/gemma-4-31b-it-sq2-v0.3

## Resumen

`SouthernBridge/gemma-4-31b-it-sq2-v0.3` es una redistribución cuantizada de forma agresiva de `google/gemma-4-31b-it`, un modelo de lenguaje de solo texto con arquitectura transformer y backbone de 60 capas. El autor aplica un método propio denominado Superquantization 2.0 (SQ2 v0.3) que reduce el checkpoint en BF16 de 58,25 GiB a 11,45 GiB, una compresión de 5,09×, combinando cuantización vectorial esférica, cuantización entera de 3 y 4 bits y una transformada de Walsh-Hadamard previa a la cuantización.

El objetivo del proyecto es hacer viable la inferencia de un modelo de 31B (12.052.175.164 parámetros según los metadatos del Hub) en GPU de consumo mediante colocación automática de capas entre VRAM, RAM del sistema y disco. La versión v0.3 se presenta explícitamente como una release experimental temprana, por lo que su estabilidad en tareas largas o complejas no está garantizada.

Es relevante porque demuestra una vía práctica de servir modelos grandes en hardware de 16 GB o incluso 8 GB de VRAM con decodificación greedy verosímil en inglés y ruso, aunque la model card no aporta resultados de benchmarks estandarizados que permitan compararlo objetivamente con el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, texto, backbone de 60 capas, `gemma4_text`) |
| Parametros totales | 12.052.175.164 (metadatos del Hub; el autor indica "31B" en el nombre y no publica el recuento oficial de parámetros originales) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | 262.144 tokens (declarado en la model card; no verificado con pruebas) |
| Tipos de cuantizacion | SQ2 v0.3 mixto: VQ8-2stage (cuantización vectorial esférica residual de 2 etapas, 2,625 bpw, códigos `[256, 8]` FP16) en 112 proyecciones lineales; INT3 con `group_size=128` en 216 proyecciones; INT4 con `group_size=128` en 82 proyecciones; embeddings atados en INT8 con `group_size=128`; 8-bit en los tags del Hub |
| Idiomas soportados | Inglés, ruso, multilingüe (tags del Hub y model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (23 shards de <= 0,5 GiB cada uno; repo de 12,3 GB) |

## Arquitectura y entrenamiento

La model card indica que el artefacto conserva el backbone de texto completo de Gemma 4 31B con 60 capas, vocabulario de 262.144 tokens y contexto máximo de 262.144 tokens, y que se eliminan los pesos de la torre de visión para reducir el tamaño. No se especifica la arquitectura detallada (cabezas, dimensión oculta, tipo de atención) ni datos de entrenamiento del modelo original: número de tokens, composición del dataset o fases de ajuste (RLHF/DPO) figuran como no disponibles.

La innovación técnica está en la compresión. Sobre 410 proyecciones lineales más los embeddings atados se aplica un reordenamiento ortogonal mediante block Walsh-Hadamard Transform de 128 puntos (FWHT-128) para suprimir valores atípicos por canal antes de cuantizar. Posteriormente se hace una asignación mixta por capa: 112 proyecciones pasan a VQ8-2stage (cuantización vectorial esférica antipodal con un único codebook E₈ de 4 KiB compartido por todo el modelo, a 2,625 bits por peso), 216 a INT3 simétrico con `group_size=128` y 82 a INT4 simétrico con `group_size=128`. Los embeddings atados entre `embed_tokens` y `lm_head` se cuantizan en INT8 agrupado con descompresión por filas en fragmentos. El autor reporta además que los 410/410 de las proyecciones recibieron relayout FWHT-128 en v0.3, y una puntuación de coherencia RU/EN de 1,0000, métrica propia sin definición pública.

## Capacidades

- Generación de texto conversacional en modo chat mediante `apply_chat_template`.
- Razonamiento y aritmética básica demostrada en ejemplos de la model card (resolución de un problema verbal en ruso con pasos intermedios).
- Explicación técnica en inglés, demostrada con una respuesta sobre recorte de gradientes.
- Generación coherente de código, citada de forma cualitativa en la model card ("coding coherence"), sin ejemplos ni benchmarks.
- Soporte multilingüe declarado para inglés, ruso y otros idiomas del tag `multilingual`.
- No incluye torre de visión: no hay capacidad de imagen, audio ni vídeo.
- No se documenta soporte de tool calling, function calling, uso de agentes ni modo think.
- Compatibilidad con `AutoModelForCausalLM.from_pretrained(..., trust_remote_code=True)` y `torch >= 2.2`; requiere código personalizado para deserializar los formatos VQ8/INT3/INT4.

## Casos de uso

- Asistente conversacional local en una RTX 4090 o RTX 3090: con 16 GB de VRAM las 60 capas caben íntegramente en GPU, dejando margen para la caché KV, lo que permite atender diálogos de varios turnos sin derivar capas a RAM.
- Prototipado en estaciones de trabajo con 12 GB (RTX 3060, 4070): el modo híbrido coloca unas 50 de 60 capas en VRAM y unos 2 GiB en RAM del sistema, sin offload a disco, adecuado para demostraciones y evaluación interna.
- Procesamiento de documentos largos en ruso e inglés: el contexto declarado de 262.144 tokens encaja con resumen, extracción y clasificación de contratos, actas o informes, siempre que la máquina disponga de RAM y VRAM suficientes para la caché KV a esas longitudes.
- Evaluación comparativa de técnicas de cuantización extrema: el checkpoint sirve como referencia reproducible para medir la pérdida de calidad de SQ2 frente a bitsandbytes o GGUF de los mismos tamaños, con la advertencia de que el método es experimental.
- Copiloto de código en equipos de un solo usuario: para completado de funciones, explicación de fragmentos y corrección de errores, siempre que se acepte el riesgo de alucinación derivado de la compresión de 5,09×.
- Despliegue en entornos sin GPU con CPU y disco: la colocación automática VRAM -> RAM -> disco permite cargas parciales en hosts modestos, útil para pruebas funcionales más que para producción.
- Educación y divulgación: como caso de estudio de cuantización vectorial esférica y reordenamiento Hadamard aplicado a modelos de 31B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (ni MMLU, ni HumanEval, ni GSM8K, ni comparación directa con el modelo base BF16). La model card únicamente incluye calificaciones cualitativas de muestras de salida y una puntuación de coherencia RU/EN de 1,0000 definida por el propio autor, que no equivale a un benchmark estandarizado.

## Requisitos de hardware

- VRAM para inferencia en pesos: 11,45 GiB de checkpoint; en GPU de 16 GB o más, las 60 capas caben en VRAM con margen para la caché KV (el tamaño de esta depende de la longitud de contexto y es la principal limitación a longitudes cercanas a 262.144 tokens).
- GPU recomendadas: RTX 4090, RTX 4080, RTX 3090 (16 GB o más, colocación 100 % en GPU); RTX 4060 Ti 16 GB y RTX 4060 8 GB (colocación híbrida).
- Cabe en GPU de consumo: sí, desde 8 GB (RTX 4060) con colocación híbrida VRAM + RAM + disco; el autor reporta un pico de VRAM de 6,00 GiB con `vram_budget_gb=4.6`, y una versión intermedia documentada con `ram_budget_gb=2.5` para deriva a disco.
- Sistemas de 8 GB de VRAM requieren espacio en RAM (se cita al menos 2,5 GiB para el ejemplo) y almacenamiento para shards que se cargan bajo demanda.
- Opciones de despliegue: `transformers` con `trust_remote_code=True` como vía documentada; no se documenta integración con vLLM, llama.cpp, Ollama ni TGI, y el formato no es GGUF, por lo que esas herramientas necesitarían soporte explícito del código personalizado.
- Latencia y throughput: no disponibles. El autor cualifica el modo 100 % GPU como el "más rápido" y el híbrido como "rápido", sin cifras de tokens por segundo ni de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Compresión / formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SouthernBridge/gemma-4-31b-it-sq2-v0.3 | 12.052.175.164 en pesos cuantizados (base 31B) | 262.144 (declarado) | 5,09× frente a BF16, safetensors con código propio | Apache 2.0 | Publicado en Hugging Face, 0 descargas al consultar los metadatos |
| google/gemma-4-31b-it (modelo base) | 31B (nombre del autor; recuento exacto no disponible) | 262.144 (según la model card derivada) | BF16, 58,25 GiB | No disponible en la información proporcionada | Hugging Face |
| SQ2 v0.2 (versión anterior del mismo autor) | No disponible | No disponible | 4,70×, 12,40 GiB, 25 shards | No disponible | Histórico del proyecto |
| SQ2 v0.1 (versión anterior del mismo autor) | No disponible | No disponible | 3,77×, 15,45 GiB, 31 shards | No disponible | Histórico del proyecto |

No se dispone de comparación cuantitativa con otras familias cuantizadas de tamaño similar (por ejemplo, variantes GGUF INT4 del modelo base), por lo que la comparativa de rendimiento figura como no disponible.

## Limitaciones y advertencias

- Release experimental: el autor advierte de posibles derivas, errores y comportamiento inestable en tareas complejas o de horizonte largo; no se recomienda para producción sin evaluación propia.
- Los 12.052.175.164 parámetros corresponden al artefacto cuantizado; el nombre comercial "31B" no está respaldado por un recuento publicado en la información disponible.
- Sin benchmarks: no hay evidencia numérica de calidad frente al BF16 más allá de la coherencia cualitativa reportada, con el riesgo de que la compresión de 5,09× destruya capacidades no muestreadas (matemáticas duras, código complejo, instrucciones largas).
- Riesgo de alucinación e inconsistencia en razonamiento multietapa, previsible en cuantización INT3 sobre 216 proyecciones.
- Licencia Apache 2.0: uso comercial permitido por la licencia del artefacto, pero conviene verificar las condiciones del modelo base (no disponibles en la información proporcionada) y la ausencia de garantías sobre código personalizado `trust_remote_code`.
- Requiere `transformers` con soporte de Gemma 4 y `torch >= 2.2`, además de ejecutar código del autor; auditar el `modeling_*.py` antes de desplegar en infraestructura compartida.
- El contexto máximo de 262.144 tokens es una declaración del autor y no está verificado; en GPU de 8 o 12 GB la caché KV real limita mucho las longitudes alcanzables.
- Cobertura idiomática: la model card solo respalda muestras en inglés y ruso; el soporte del resto de idiomas del tag multilingüe no está evaluado.
- Sin torre de visión: no sirve como modelo multimodal aunque el modelo base la incluyera.
- Métrica "Coherence Score (RU/EN)" definida por el autor, sin metodología pública; no debe interpretarse como validación independiente.
- Repositorio con 0 descargas y 1 like al consultar los metadatos: ausencia de comunidad, incidencias reportadas y verificación externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SouthernBridge/gemma-4-31b-it-sq2-v0.3
- Modelo base: https://huggingface.co/google/gemma-4-31b-it
- Paper, blog, repositorio de código y demo: no disponibles en la información proporcionada.
