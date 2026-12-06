# WithinUsAI/GOD.Queen.447m

## Resumen

GOD.Queen.447m es un modelo de lenguaje causal publicado por WithinUsAI en Hugging Face, con 447.251.456 parámetros (aproximadamente 447 millones) y entrenado desde cero según declara el autor. La model card lo etiqueta como base model con capacidades de razonamiento, modo thinking y conversación, e incorpora en sus tags referencias a atención con grouped-query attention (GQA), RoPE con extensión YaRN y una ventana de contexto declarada de 131.072 tokens. El repositorio ocupa 2,7 GB y los pesos están en formato safetensors, consumibles con la librería transformers.

El modelo se presenta como una propuesta de arquitectura propia ("Original-Design", "Custom-Code", "Custom-Framwork" en los tags) con mecanismos que el autor denomina self-evolving, self-refinement, adaptive-compute, fast-memory, meta-learning y replay, si bien no se aporta documentación técnica que detalle su implementación. Es relevante ahora por su contexto declarado de 128K tokens en un tamaño compacto, lo que lo situaría en la franja de modelos pequeños de contexto largo, aunque la ausencia de benchmarks, de model card detallada y de licencia explícita limita seriamente su evaluación.

El acceso es restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos. El repositorio no registra descargas ni likes en el momento de redactar esta ficha y no se han publicado resultados de evaluación en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (causal-lm) con grouped-query attention y RoPE extendido mediante YaRN; el autor menciona módulos propios de adaptive-compute, fast-memory y meta-learning sin documentar |
| Parametros totales | 447.251.456 (447 M) |
| Parametros activos | no disponible (no se declara que sea MoE) |
| Longitud de contexto | 131.072 tokens (según tag context-131072) |
| Tipos de cuantizacion | no disponible (no se publican GGUF ni cuantizaciones oficiales; al ser safetensors es cuantizable con herramientas externas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Tamano del repositorio | 2,7 GB |
| Acceso | restringido (gated), requiere aceptar condiciones |
| Fecha de publicacion | 2026-12-06 |

## Arquitectura y entrenamiento

La información disponible describe un transformer causal con grouped-query attention y RoPE con extensión YaRN para alcanzar los 131.072 tokens de contexto. Los tags del repositorio añaden etiquetas de diseño propio: self-evolving, self-refinement, adaptive-compute, fast-memory, meta-learning y replay, junto con "From-Scratch" y "Custom-Framwork". No se detalla en la información proporcionada cómo se implementan estos mecanismos, qué proporción de parámetros ocupan ni en qué capas se integran.

Tampoco se publican datos sobre el corpus de entrenamiento: número de tokens, composición del dataset, mezcla de idiomas, uso de RLHF, DPO u otras técnicas de alineación. La model card menciona capacidades de razonamiento y modo thinking, lo que sugiere entrenamiento orientado a cadenas de razonamiento, pero sin cifras ni metodología verificable. Al tratarse de un modelo declarado como base model, es probable que no haya pasado por un proceso de alineación conversacional completo, aunque esto no puede confirmarse con la información disponible.

## Capacidades

- Generación de texto causal en formato de modelo base, apto para fine-tuning posterior.
- Razonamiento y modo thinking: los tags incluyen reasoning y thinking, lo que indica soporte de cadenas de razonamiento internas (etiquetas think), sin documentación sobre su formato exacto.
- Conversación: etiqueta conversational, aunque al ser un base model la calidad de diálogo multi-turno no está verificada.
- Contexto largo: ventana declarada de 131.072 tokens mediante YaRN, útil para documentos extensos o historiales largos.
- Mecanismos declarados de auto-refinamiento (self-refinement) y cómputo adaptativo (adaptive-compute), sin especificación técnica pública.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado más allá de la etiqueta reasoning.
- Capacidades multilingües: no disponibles; no se declara ningún idioma.
- Visión o audio: no disponibles; el modelo es exclusivamente de texto.

## Casos de uso

- Fine-tuning para dominios verticales: con 447 M de parámetros y pesos safetensors, es viable ajustarlo en una sola GPU consumer para tareas como clasificación de textos largos o extracción de información en documentos de hasta 128K tokens.
- Procesamiento de documentos extensos: la ventana de 131.072 tokens permite resumir contratos, informes o expedientes completos sin truncar, siempre que se valide empíricamente la calidad en contextos largos.
- Base para investigación en arquitecturas propias: los tags de adaptive-compute, fast-memory y meta-learning lo convierten en un objeto de estudio para quienes quieran inspeccionar implementaciones no convencionales, sujeto a la licencia (no disponible).
- Generación de código asistida en local: al ser un modelo pequeño, puede desplegarse en estaciones de trabajo sin GPU de datacenter para autocompletado o generación de fragmentos, previa evaluación de su calidad real.
- Prototipado de asistentes conversacionales: su tamaño reducido permite iterar rápidamente en entornos de desarrollo con Ollama o llama.cpp tras convertir los pesos, aunque no hay cuantizaciones oficiales.
- Experimentación con razonamiento en modo thinking: útil para estudiar el comportamiento de cadenas de razonamiento en modelos pequeños y comparar con alternativas de tamaño similar.
- Despliegue en entornos con restricciones de hardware: 447 M de parámetros caben en GPUs de 8 GB en fp16 (aproximadamente 0,9 GB de pesos) o incluso en CPU, lo que facilita pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada en fp16: aproximadamente 0,9 GB solo para pesos; con overhead de activaciones y KV cache para 128K tokens, el consumo crece de forma significativa (el KV cache con GQA a contexto máximo puede requerir varios GB, dependiendo del número de cabezas y capas, dato no disponible).
- VRAM estimada en fp32: aproximadamente 1,8 GB para pesos.
- Cuantización a 8 bits: en torno a 0,45 GB de pesos; a 4 bits, en torno a 0,25 GB, mediante herramientas externas como bitsandbytes o GPTQ, ya que no hay cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4070, RTX 4090) es suficiente para inferencia a contextos moderados; para contexto completo de 128K se recomienda una GPU con al menos 24 GB (RTX 4090, A10, L4) o A100/H100 en entornos de servidor.
- Cabe en GPU consumer: sí, en la práctica totalidad de GPUs con 8 GB o más para contextos cortos.
- Opciones de despliegue: transformers (soporte nativo), vLLM y TGI tras verificar compatibilidad de la arquitectura, llama.cpp/Ollama previa conversión a GGUF (no publicada oficialmente). El tag endpoints_compatible sugiere compatibilidad con Inference Endpoints de Hugging Face.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| WithinUsAI/GOD.Queen.447m | 447 M | 131.072 | no disponible | gated en HF | Arquitectura propia no documentada, sin benchmarks |
| Qwen2.5-0.5B | 494 M | 32.768 | Apache 2.0 | abierta en HF | Modelo pequeño con benchmarks publicados y amplio ecosistema |
| SmolLM2-360M | 362 M | 8.192 | Apache 2.0 | abierta en HF | Entrenado con corpus público documentado, cuantizaciones oficiales |
| TinyLlama-1.1B | 1.100 M | 2.048 | Apache 2.0 | abierta en HF | Mayor tamaño, contexto corto, amplia comunidad |

La comparación se basa en datos públicos de los modelos alternativos; para GOD.Queen.447m no hay benchmarks ni licencia que permitan una comparación de rendimiento rigurosa. La principal ventaja declarada frente a las alternativas es la ventana de contexto de 128K; la principal desventaja es la falta de transparencia y de ecosistema.

## Limitaciones y advertencias

- Ausencia total de benchmarks: no hay evidencia publicada de calidad en MMLU, HumanEval, GSM8K ni tareas de contexto largo.
- Licencia no disponible: no puede determinarse si el uso comercial está permitido; en la práctica, esto bloquea su adopción en producción hasta que el autor la especifique.
- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que añade fricción para despliegues automatizados y CI/CD.
- Idiomas no declarados: no se puede asumir un buen rendimiento en castellano ni en ningún otro idioma.
- Arquitectura no documentada: los mecanismos de self-evolving, adaptive-compute y meta-learning no están descritos; el comportamiento en producción es impredecible sin auditoría del código.
- Riesgo de alucinación: al ser un modelo base de 447 M sin alineación documentada, la probabilidad de generar contenido factualmente incorrecto es alta.
- Contexto largo no verificado: la ventana de 131.072 tokens es una declaración del autor; la calidad de recuperación en contextos largos (needle-in-a-haystack) no está medida.
- Sesgos: no disponibles; no se documenta la composición del corpus, por lo que no pueden evaluarse sesgos de género, raza o idioma.
- Sin cuantizaciones oficiales ni GGUF: el despliegue en CPU o en GPUs de gama baja requiere conversión manual.
- Repositorio sin tracción: cero descargas y cero likes en el momento de la ficha, lo que reduce la probabilidad de que la comunidad haya detectado errores o problemas de seguridad.
- Fecha de creación futura (2026-12-06): conviene verificar la consistencia de los metadatos del repositorio antes de confiar en ellos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WithinUsAI/GOD.Queen.447m
- Perfil del autor: https://huggingface.co/WithinUsAI
- Paper, blog, repositorio de código o demo: no disponibles en la información proporcionada.
