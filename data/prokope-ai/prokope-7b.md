# ProKope-AI/ProKope-7B

## Resumen
ProKope-7B es un modelo de lenguaje de 7.615.616.512 parámetros (aproximadamente 7,6 mil millones), desarrollado por ProKope-AI y distribuido en Hugging Face bajo acceso restringido. Está orientado a generación de texto y razonamiento, con etiquetas que declararon evaluación en conjuntos como GSM8K, MMLU-Pro, GPQA, MuSR, BBH e IFEval. Su base arquitectónica es Qwen2, según la etiqueta `qwen2` del repositorio.

El modelo se publica en formato `safetensors` y es compatible con `transformers`, Text Generation Inference y endpoints compatibles. El repositorio ocupa 15,2 GB, lo que es coherente con pesos en precisión de 16 bits para un modelo de 7,6B parámetros. Su licencia es propietaria (`prokope-proprietary`), no abierta, y el acceso requiere aceptar condiciones en el Hub.

Es relevante ahora por su enfoque explícito en razonamiento y evaluación con benchmarks de alta dificultad (GPQA, MuSR, BBH, MMLU-Pro), aunque la información pública disponible es muy limitada: no se detallan datos de entrenamiento, longitud de contexto, cuantizaciones oficiales ni resultados numéricos de benchmark en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen2 (según etiqueta `qwen2`) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (`en`) |
| Licencia | `prokope-proprietary` (licencia propietaria, acceso restringido) |
| Formato de pesos | `safetensors` |

## Arquitectura y entrenamiento
La arquitectura se corresponde con la familia Qwen2, un transformer causal decoder-only, según la etiqueta declarada en el repositorio. El tamaño de pesos (7.615.616.512 parámetros) y el tamaño del repositorio (15,2 GB) indican pesos almacenados en precisión de 16 bits. No se dispone de información sobre número de capas, dimensión de atención, número de cabezas, uso de GQA, contexto máximo nativo ni estrategias de decodificación especulativa.

No hay información pública en la información proporcionada sobre el corpus de entrenamiento, número de tokens, composición del dataset, fases de alineación (SFT, RLHF, DPO) ni innovaciones técnicas específicas. Las etiquetas del Hub mencionan evaluación en GSM8K, MMLU-Pro, GPQA, MuSR, BBH e IFEval, lo que sugiere un enfoque en razonamiento complejo e instrucciones, pero sin cifras publicadas en esta ficha.

## Capacidades
- Generación de texto conversacional en inglés.
- Razonamiento multi-paso orientado a tareas de dificultad alta, con evaluación declarada en BBH, GPQA y MuSR.
- Razonamiento matemático, con evaluación declarada en GSM8K.
- Seguimiento de instrucciones, con evaluación declarada en IFEval.
- Conocimiento general y de dominio, con evaluación declarada en MMLU-Pro.
- Compatibilidad con `transformers`, Text Generation Inference y endpoints compatibles (según etiquetas).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso
- Evaluación comparativa de razonamiento: el modelo puede utilizarse como candidato en pipelines internos de evaluación sobre GSM8K, BBH, GPQA o MMLU-Pro para comparar su comportamiento frente a modelos abiertos de tamaño similar. Es adecuado si el equipo necesita un modelo de 7,6B con foco declarado en razonamiento.
- Asistentes conversacionales en inglés: puede desplegarse como modelo de chat en inglés mediante `transformers` o TGI para aplicaciones de atención interna o prototipado. La ausencia de datos de contexto publicado obliga a validar el contexto efectivo antes de usarlo en conversaciones largas.
- Generación de respuestas con instrucciones estrictas: el uso de IFEval como referencia sugiere utilidad en tareas donde se requiere cumplir formatos y restricciones de salida. Conviene verificar empíricamente el cumplimiento antes de producción.
- Prototipado de pipelines de razonamiento en investigación: serviría como baseline en experimentos de prompting, cadenas de razonamiento o comparación de estrategias de decodificación, dado su tamaño manejable en una sola GPU de 24 GB en 16 bits (con solapamiento) o en cuantización.
- Despliegue en infraestructura controlada: al ser un modelo con licencia propietaria y acceso restringido, encaja en escenarios donde el equipo acepta condiciones específicas y necesita un modelo pequeño y controlado para experimentación interna.
- Evaluación de robustez y alucinación: puede emplearse en estudios internos sobre consistencia de respuestas en inglés y comportamiento en preguntas de alta dificultad, aprovechando su etiqueta de evaluación en GPQA y MuSR.
- Integración en endpoints compatibles con TGI: las etiquetas indican compatibilidad con `text-generation-inference` y endpoints, lo que permite servirlo tras una API HTTP estándar en entornos internos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. Las etiquetas del repositorio indican que el modelo ha sido evaluado en GSM8K, MMLU-Pro, GPQA, MuSR, BBH e IFEval, pero no se proporcionan cifras numéricas en la información disponible.

## Requisitos de hardware
- VRAM estimada en FP16/BF16: aproximadamente 15-16 GB solo para pesos, más memoria para KV cache y activaciones; en la práctica, entre 18 y 22 GB según longitud de contexto y batch.
- VRAM estimada en cuantización de 8 bits: aproximadamente 8-9 GB de pesos, más overhead; alrededor de 10-12 GB en total.
- VRAM estimada en cuantización de 4 bits: aproximadamente 4-5 GB de pesos, más overhead; alrededor de 6-8 GB en total. No se ofrecen cuantizaciones oficiales en la información disponible, por lo que serían conversiones propias.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A10G para despliegue en producción con TGI; RTX 4090 (24 GB) para FP16/BF16 con contexto moderado y batch pequeño.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en FP16/BF16 con contexto moderado; en GPUs de 8-12 GB solo con cuantización de 4 u 8 bits.
- Opciones de despliegue: `transformers`, Text Generation Inference (TGI) y endpoints compatibles según etiquetas. `llama.cpp`, Ollama o vLLM no están confirmados en la información disponible; requieren conversión a GGUF o verificación de soporte.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ProKope-7B | 7.615.616.512 | No disponible | Propietaria (`prokope-proprietary`) | Acceso restringido (gated) | Base Qwen2, foco en razonamiento, solo inglés |
| Qwen2-7B | 7,6B aprox. | 32.768 tokens (referencia de familia) | Apache 2.0 (referencia de familia) | Abierto | Modelo base de la familia en la que se basa la etiqueta |
| Llama 3.1 8B | 8,03B | 131.072 tokens | Llama 3.1 Community License | Abierto con condiciones | Multilingüe, ampliamente soportado en vLLM/Ollama |
| Mistral 7B v0.3 | 7,24B | 32.768 tokens | Apache 2.0 | Abierto | Referencia común en el segmento 7B |

Nota: los datos de Qwen2-7B, Llama 3.1 8B y Mistral 7B v0.3 son referencias generales de familia; no provienen de la información proporcionada sobre ProKope-7B y deben verificarse antes de usarse en una decisión técnica.

## Limitaciones y advertencias
- Licencia propietaria (`prokope-proprietary`) con acceso restringido: el uso comercial y la redistribución están sujetos a las condiciones que el usuario debe aceptar en Hugging Face; revisar el texto completo antes de cualquier despliegue.
- Solo inglés declarado: no hay evidencia de soporte multilingüe; no usar en producción para castellano u otros idiomas sin validación.
- Longitud de contexto no publicada: no se puede asumir una ventana concreta; validar empíricamente antes de diseñar aplicaciones con contexto largo.
- Sin resultados numéricos de benchmark publicados en la información disponible: el rendimiento real en GSM8K, MMLU-Pro, GPQA, MuSR, BBH e IFEval no puede verificarse.
- Sin datos de entrenamiento ni de alineación: se desconoce la composición del dataset, los posibles sesgos heredados y el grado de mitigación de alucinaciones.
- Riesgo de alucinación inherente a modelos de 7,6B en tareas de razonamiento abierto; aplicar verificación externa en casos sensibles.
- Sin cuantizaciones oficiales publicadas: cualquier conversión a GGUF, AWQ o GPTQ es responsabilidad del usuario y puede degradar el rendimiento.
- Metadatos de popularidad muy bajos (4 descargas, 0 likes en el momento de la consulta): poca validación comunitaria y escasa evidencia de robustez en producción.
- Compatibilidad con motores de inferencia distinta de `transformers` y TGI no confirmada en la información disponible.

## Enlaces
- Hugging Face: https://huggingface.co/ProKope-AI/ProKope-7B
- Repositorio de la familia Qwen2 (referencia de arquitectura): https://huggingface.co/Qwen
- Text Generation Inference: https://github.com/huggingface/text-generation-inference
