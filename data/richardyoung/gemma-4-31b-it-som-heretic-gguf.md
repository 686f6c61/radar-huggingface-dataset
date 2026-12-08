# richardyoung/gemma-4-31B-it-SOM-heretic-GGUF

## Resumen

`richardyoung/gemma-4-31B-it-SOM-heretic-GGUF` es una cuantización en formato GGUF de un modelo derivado de la familia Gemma 4, publicada por el usuario richardyoung. El modelo base es `richardyoung/gemma-4-31B-it-SOM-heretic`, una variante "heretic" (abliterated/uncensored) obtenida mediante técnicas de modificación de pesos orientadas a reducir los rechazos del modelo original, combinada con un ajuste denominado SOM. El repositorio ofrece los pesos en GGUF con cuantización basada en imatrix, pensados para su uso con llama.cpp y Ollama.

Con 30.697.345.596 parámetros (aproximadamente 31B), el modelo se sitúa en la gama alta de modelos densos ejecutables en hardware de consumo con cuantizaciones agresivas. La licencia declarada es Apache 2.0, aunque el acceso al repositorio está restringido (gated) y requiere aceptar condiciones en Hugging Face. El modelo está etiquetado únicamente para inglés y para generación de texto conversacional.

La relevancia de esta ficha radica en que se trata de un modelo de investigación derivado, no oficial, con fines de experimentación sobre comportamiento "uncensored". No debe confundirse con un modelo Gemma oficial de Google: es un derivado de terceros con modificaciones sustanciales de comportamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Gemma 4; detalles exactos de la arquitectura base no disponibles en la información proporcionada) |
| Parámetros totales | 30.697.345.596 (~31B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantización | GGUF con imatrix; niveles concretos (Q4_K_M, Q5_K_M, Q8_0, etc.) no detallados en la información disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp / Ollama) |

## Arquitectura y entrenamiento

El modelo es un derivado de la familia Gemma 4, por lo que se espera una arquitectura transformer decoder-only con atención multi-cabeza y mecanismos propios de la familia Gemma. Sin embargo, la información proporcionada no detalla la arquitectura exacta del modelo base, el número de capas, la dimensión oculta, el tipo de atención ni la longitud de contexto nativa.

El linaje del modelo incluye dos modificaciones principales sobre el modelo Gemma 4 instruct original: por un lado, la variante "heretic" (abliterated), que aplica técnicas de edición de pesos para eliminar direcciones de activación asociadas a rechazos, reduciendo la tasa de respuestas negativas del modelo; por otro, el sufijo SOM, cuyo significado y metodología no se detallan en la información disponible. La cuantización GGUF se ha realizado con imatrix (importance matrix), una técnica que calibra la cuantización con datos de calibración para preservar mejor la calidad en niveles bajos de bits. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento y respuesta a instrucciones heredadas del modelo Gemma 4 instruct subyacente.
- Comportamiento "uncensored": menor tasa de rechazos ante peticiones que el modelo original rechazaría, fruto de la modificación heretic/abliterated.
- Compatibilidad con llama.cpp y Ollama para inferencia local.
- Compatibilidad declarada con endpoints (tag `endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma del repositorio.
- Capacidades especiales (visión, audio, thinking mode): no disponibles en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el efecto de las técnicas de abliteration sobre la tasa de rechazos y la calidad de las respuestas, comparándolo con el Gemma 4 instruct original en el mismo hardware.
- Inferencia local en estaciones de trabajo con GPU de consumo: gracias al formato GGUF e imatrix, puede ejecutarse con llama.cpp u Ollama en equipos con 24 GB de VRAM usando cuantizaciones de 4-5 bits, sin depender de servicios en la nube.
- Generación de texto creativo sin filtros: útil para experimentación con narrativa, guiones o diálogos donde se quiere evitar la sobrerrechazo del modelo alineado, siempre con revisión humana.
- Evaluación de cuantizaciones: el repositorio sirve como banco de pruebas para medir la degradación de calidad de distintas cuantizaciones GGUF con imatrix frente a los pesos originales en bf16/fp16.
- Prototipado de asistentes conversacionales en inglés: para demos internas y pruebas de concepto donde la licencia Apache 2.0 y la ejecución local son requisitos.
- Red teaming de productos: usar el modelo como generador adversarial para probar filtros y clasificadores de seguridad de otros sistemas, aprovechando su menor tasa de rechazos.
- Fine-tuning posterior sobre GGUF: no recomendado directamente, pero el modelo base heretic (no cuantizado) puede servir como punto de partida para ajustes con LoRA en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con ~31B parámetros, una cuantización de 4 bits requiere aproximadamente 18-20 GB de VRAM (más overhead de contexto); una de 5 bits, unos 22-24 GB; una de 8 bits, unos 33-35 GB.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o L40S para cuantizaciones altas y contexto largo; RTX 4090 (24 GB) para cuantizaciones de 4-5 bits con contexto moderado; RTX 3090 (24 GB) de forma similar.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con cuantización Q4 o Q5; en GPUs de 16 GB solo con cuantizaciones de 3-4 bits y contexto reducido, con posible offload a CPU.
- Opciones de despliegue: llama.cpp, Ollama (etiqueta del repositorio), y servidores compatibles con la API de llama.cpp; vLLM y TGI no soportan GGUF de forma nativa para este caso sin conversión.
- Latencia y throughput estimados: no disponibles en la información proporcionada; dependerán del hardware y del nivel de cuantización.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| richardyoung/gemma-4-31B-it-SOM-heretic-GGUF | ~31B | no disponible | Apache 2.0 (gated) | GGUF | Derivado heretic/abliterated de Gemma 4 |
| Gemma 4 31B instruct (oficial) | ~31B | no disponible | Términos de Gemma | safetensors, GGUF oficiales | Modelo alineado, con rechazos |
| Modelos abliterated de la comunidad (p. ej. variantes Llama/Mistral) | 7B-70B | variable | variable según base | GGUF, safetensors | Misma filosofía de reducción de rechazos |

La comparación detallada con alternativas concretas no está disponible en la información proporcionada; los datos de la fila de Gemma 4 oficial y de las variantes de la comunidad son orientativos y deben verificarse en sus respectivas model cards.

## Limitaciones y advertencias

- Modelo derivado no oficial: no es un modelo Gemma publicado por Google; las modificaciones heretic pueden degradar la calidad, la coherencia y la seguridad de las respuestas.
- Riesgo elevado de contenido dañino: la abliteration reduce los rechazos, por lo que el modelo puede generar contenido que el original bloquearía; requiere supervisión humana y filtros externos en cualquier uso real.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad para esta variante.
- Idiomas: solo inglés según la etiqueta del repositorio; el rendimiento en castellano no está garantizado.
- Contexto: la longitud de contexto no está documentada en la información disponible; no asumir la del Gemma 4 original sin verificar.
- Licencia: se declara Apache 2.0, pero el acceso es restringido (gated) y el modelo base deriva de Gemma, cuyos términos pueden aplicar en cadena; verificar la compatibilidad antes de uso comercial.
- Cuantización: las versiones GGUF con imatrix pueden presentar degradación frente a los pesos originales, especialmente en niveles de 3-4 bits.
- Sin datos de benchmarks ni de evaluación de seguridad publicados para esta variante.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/richardyoung/gemma-4-31B-it-SOM-heretic-GGUF
- Modelo base: https://huggingface.co/richardyoung/gemma-4-31B-it-SOM-heretic
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com
- Página oficial de Gemma (Google): https://ai.google.dev/gemma
