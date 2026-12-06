# richardyoung/Qwen3.5-4B-JSpace-heretic

## Resumen

Qwen3.5-4B-JSpace-heretic es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.5-4B publicado por el usuario richardyoung en Hugging Face. Se trata de una variante "heretic" / "abliterated" / "decensored", es decir, un modelo al que se le ha aplicado una tecnica de ablacion de direcciones de rechazo para reducir los comportamientos de negativa aprendidos durante el alineamiento, manteniendo la arquitectura y capacidades del modelo base. El pipeline declarado es image-text-to-text, lo que indica que hereda capacidades multimodales del modelo original.

El modelo cuenta con 4.539.265.536 parametros reales (segun los pesos en safetensors) y un tamano de repositorio de 9,1 GB, lo que sugiere pesos en precision bf16/fp16. La licencia declarada en los metadatos es apache-2.0, aunque el acceso al repositorio esta restringido (gated) y requiere aceptar condiciones en Hugging Face. El modelo se distribuye en formato transformers/safetensors y es compatible con endpoints.

Su relevancia radica en que ofrece una alternativa sin los filtros de rechazo tipicos del modelo base, orientada a investigadores que necesitan estudiar comportamiento del modelo sin capas de negativa, o a desarrolladores que requieren generacion sin bloqueos en dominios creativos o de analisis. No obstante, la informacion publica disponible es muy limitada: no se detallan datos de entrenamiento, hiperparametros del ajuste ni resultados de evaluacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (hereda la de Qwen3.5-4B; detalles no disponibles) |
| Parametros totales | 4.539.265.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo en safetensors bf16/fp16; no se listan GGUF ni otras) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (metadatos); acceso restringido (gated) |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base Qwen/Qwen3.5-4B, un transformer de aproximadamente 4.500 millones de parametros. El ajuste "heretic" se realiza tipicamente mediante tecnicas de ablacion de direcciones (direction ablation) o edicion de pesos orientadas a eliminar la direccion de rechazo en el espacio de activaciones, sin reentrenamiento completo. Esto preserva las capacidades generales del modelo base mientras reduce la probabilidad de respuestas de negativa ante solicitudes que el modelo original rechazaria.

No se dispone de informacion sobre el numero de tokens empleados en el ajuste, la composicion del dataset, ni si se aplico RLHF, DPO u otra fase de alineamiento posterior. Tampoco se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.). El tag arxiv:2611.17846 aparece en los metadatos, pero no se ha podido verificar su contenido en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo base.
- Procesamiento image-text-to-text (entrada de imagenes y texto, segun el pipeline declarado).
- Razonamiento y generacion de codigo, presumiblemente heredados de Qwen3.5-4B (no verificado en esta ficha).
- Capacidad multilingue: no disponible (los idiomas no estan declarados en los metadatos).
- Comportamiento "decensored": reduce las negativas de rechazo respecto al modelo base.
- Soporte de tool calling / function calling: no disponible (no documentado en la informacion).
- Soporte de agentes y razonamiento multi-paso: no disponible (no documentado).
- Modo thinking explicito: no disponible.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: el modelo permite estudiar como la ablacion de direcciones de rechazo afecta al comportamiento en dominios sensibles, comparandolo con el modelo base en experimentos controlados.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa que aborde temas adultos o controvertidos, donde el modelo base tenderia a rechazar la solicitud.
- Analisis de contenido sensible: clasificacion o resumen de textos que incluyen lenguaje explicito o temas delicados (moderacion, forense digital) sin que el modelo se niegue a procesarlos.
- Evaluacion de robustez de filtros: uso como referencia para medir la eficacia de clasificadores de seguridad externos frente a modelos abliterated.
- Prototipado de asistentes conversacionales: dado su tamano de ~4,5B, puede desplegarse en una sola GPU consumer para pruebas de dialogo multi-turno.
- Experimentos multimodales: al ser image-text-to-text, permite probar tareas de descripcion de imagenes o VQA en entornos de investigacion donde se requiere ausencia de filtros de negativa.
- Destilacion o generacion de datos sinteticos: produccion de datasets de entrenamiento en dominios donde el modelo base rechazaria generar ejemplos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 9-10 GB solo para pesos, mas overhead de activaciones y KV cache (estimacion orientativa; no confirmada por el autor).
- En cuantizacion 8 bits: ~5 GB; en 4 bits: ~3 GB (estimaciones, no se ofrecen cuantizaciones oficiales en el repo).
- GPU recomendadas: RTX 3090/4090 (24 GB) para bf16 con contexto moderado; A100/H100 para despliegues de produccion o contextos largos.
- Cabe en GPU consumer: si, en tarjetas con 12-16 GB o mas en cuantizacion, o 24 GB en bf16.
- Opciones de despliegue: transformers (soporte nativo declarado); vLLM, llama.cpp, Ollama y TGI no estan confirmados en la informacion disponible (no se listan pesos GGUF).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3.5-4B-JSpace-heretic | 4,54B | no disponible | apache-2.0 (gated) | Variante abliterated/decensored |
| Qwen/Qwen3.5-4B (base) | ~4,5B | no disponible | segun modelo base | Modelo original alineado, con filtros de rechazo |
| Otras variantes heretic/abliterated de la familia Qwen | variable | variable | variable | Existen multiples fine-tunes comunitarios con el mismo objetivo |

No se dispone de datos de rendimiento comparativo (benchmarks) para establecer diferencias cuantitativas con alternativas.

## Limitaciones y advertencias

- La ablacion de rechazo puede degradar capacidades generales del modelo base; no se han publicado evaluaciones que cuantifiquen esta perdida.
- Riesgo elevado de generar contenido danino, sesgado o inexacto al haberse reducido los filtros de seguridad; requiere moderacion externa en produccion.
- Riesgo de alucinacion inherente a modelos de ~4,5B, potencialmente agravado por el ajuste.
- Idiomas soportados no declarados; el rendimiento fuera del ingles/chino (idiomas tipicos de Qwen) es incierto.
- Longitud de contexto no documentada; no asumir la del modelo base sin verificacion.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face, lo que puede limitar la redistribucion o el uso automatizado.
- La licencia apache-2.0 figura en los metadatos, pero el acceso gated y la naturaleza del ajuste aconsejan revisar los terminos del modelo base Qwen3.5-4B antes de uso comercial.
- No se ofrecen cuantizaciones oficiales (GGUF, AWQ, GPTQ); el despliegue eficiente requerira conversion propia.
- Modelo con muy pocas descargas (69) y sin likes: no hay validacion comunitaria significativa.

## Enlaces

- Hugging Face: https://huggingface.co/richardyoung/Qwen3.5-4B-JSpace-heretic
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Referencia arXiv en metadatos: arxiv:2611.17846 (no verificada en la informacion disponible)
