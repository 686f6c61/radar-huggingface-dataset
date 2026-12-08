# zerodigest/Qwen4-35B-A3B-Uncensored-YMQ-GGUF

## Resumen

Qwen4-35B-A3B-Uncensored-YMQ-GGUF es una familia de cuantizaciones GGUF de precisión mixta publicada por el usuario zerodigest bajo el marco YMQ-Compiler v2.0, derivada del modelo base OpenUncensored/Qwen4-35B-A3B-Uncensored. No es un modelo entrenado desde cero, sino un reempaquetado de pesos orientado a inferencia local eficiente: aplica una asignación de bits heterogénea por capas (gradiente de precisión desde Q6_K hasta IQ1_S según la variante) inspirada en AutoRound y calibrada con barridos de importance matrix.

El modelo subyacente es un MoE con arquitectura híbrida que combina atención transformer con capas Mamba/SSM, etiquetado como "35B-A3B" (aproximadamente 35 mil millones de parámetros con unos 3 mil millones activos por token). Los pesos reales en safetensors del repo suman 56.376.690.560 parámetros, un dato que conviene contrastar con la nomenclatura comercial del nombre. Incluye soporte de multi-token prediction (MTP) para decodificación especulativa.

Su relevancia práctica es doble: por un lado, permite ejecutar un MoE de esta escala en GPUs de consumo (desde 11 GB de VRAM para la variante más agresiva); por otro, la variante "Uncensored" del modelo base implica un ajuste orientado a reducir rechazos, lo que condiciona su uso responsable. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida transformer + Mamba/SSM, con multi-token prediction (MTP) |
| Parametros totales | 56.376.690.560 (safetensors del repo); nombre comercial "35B" |
| Parametros activos | ~3B (según nomenclatura A3B; no verificado en la información disponible) |
| Longitud de contexto | no disponible (se menciona caché q4_0 de 256k en ejemplos de VRAM) |
| Tipos de cuantizacion | GGUF de precisión mixta: L-TI (Q6_K/IQ4_NL/IQ3_XXS), XS-Pro (IQ4_XS/IQ3_S/IQ2_S/IQ2_XS/IQ2_XXS), XXS-TI (IQ3_XXS/IQ2_S/IQ2_XS/IQ2_XXS/IQ1_S) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tres presets: L-TI ~28 GB, XS-Pro ~24 GB, XXS-TI ~22 GB) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura híbrida que alterna bloques de atención transformer con capas de espacio de estados (Mamba/SSM), una combinación pensada para reducir el coste de atención en contextos largos manteniendo capacidad de razonamiento. La variante A3B indica un diseño de mezcla de expertos con activación dispersa, de modo que solo una fracción de los parámetros se computa por token. El repositorio añade soporte para MTP, lo que habilita motores de especulación de múltiples tokens en paralelo.

El trabajo de zerodigest no reentrena el modelo: parte de los ficheros BF16 originales y aplica el compilador YMQ v2.0, que asigna precisión por capas en espacio logarítmico y calibra con importance matrices para preservar "rutas lógicas críticas". Cada fichero GGUF incorpora además una capa ngram de predicción de siguiente token (~11 GB) que se sirve desde SSD y no consume VRAM. No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens, ni si hubo RLHF o DPO; el ajuste "uncensored" sugiere una etapa de alineación reducida o revertida (abliteración), pero el detalle no está disponible.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento y resolución de problemas de lógica.
- Generación y edición de código, con orientación declarada a entornos como RooCode y Aider.
- Matemáticas y tareas analíticas de varios pasos.
- Soporte de decodificación especulativa mediante MTP.
- Capacidad de agente y bucles multi-paso (según la model card, "estable en bucles de agente largos").
- Comportamiento "uncensored": menor tendencia a rechazar peticiones.
- Capacidades multilingües: no confirmadas en la información disponible.

## Casos de uso

- Asistencia de código en IDE: integrado en RooCode o Aider, el modelo puede generar, refactorizar y explicar código con contexto de repositorio, aprovechando el soporte MTP para reducir latencia en autocompletado agéntico.
- Agentes autónomos de varios pasos: los bucles de razonamiento largo se benefician de la arquitectura híbrida SSM y de la ventana de contexto extendida, útil en tareas de planificación y ejecución de herramientas.
- Despliegue local en estación de trabajo con GPU de 24 GB: la variante L-TI (~17 GB de VRAM) deja margen para caché de contexto y permite trabajar con un MoE de gran escala sin infraestructura cloud.
- Servicio de chat en GPU de 16 GB: XS-Pro (~13 GB) ofrece un equilibrio calidad/tamaño adecuado para asistentes conversacionales con contexto moderado.
- Prototipado en GPU de 12 GB: XXS-TI (~11 GB) permite experimentar con el modelo completo en hardware de consumo, útil para investigación y pruebas de concepto.
- Generación de contenido sin filtros editoriales: en entornos controlados de investigación sobre alineación, la variante uncensored permite estudiar comportamientos del modelo sin rechazos, con las salvaguardas adecuadas.
- Evaluación comparativa de cuantizaciones: los tres presets con perplexidades publicadas sirven para medir el impacto de la compresión en tareas reales antes de fijar una configuración de producción.

## Benchmarks y rendimiento

| Variante | Tamano | VRAM (pesos) | Perplejidad (WikiText-2, ctx 4096) |
|---|---|---|---|
| L-TI | ~28 GB | ~17 GB | 7,2388 |
| XS-Pro | ~24 GB | ~13 GB | 7,3931 |
| XXS-TI | ~22 GB | ~11 GB | 7,9107 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las perplejidades se obtuvieron con `llama-perplexity` sobre WikiText-2.

## Requisitos de hardware

- VRAM estimada: ~11 GB (XXS-TI), ~13 GB (XS-Pro), ~17 GB (L-TI) solo para pesos; con caché q4_0 de 256k, XXS-TI ronda ~14,14 GB totales.
- GPU recomendadas: RTX 4090 (24 GB) para L-TI con margen de contexto; RTX 4080/4070 Ti Super (16 GB) para XS-Pro; RTX 3060 12 GB o similar para XXS-TI.
- Cabe en GPU de consumo: sí, en las tres variantes según el perfil indicado.
- Despliegue: llama.cpp (formato GGUF nativo), y por extensión Ollama o servidores compatibles con GGUF; vLLM y TGI no soportan GGUF de forma nativa sin conversión.
- Latencia y throughput: no disponibles. La capa ngram (~11 GB) se sirve desde SSD, por lo que conviene almacenamiento NVMe para evitar cuellos de botella.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Uncensored-YMQ (este) | 56,4B totales / ~3B activos | no disponible | GGUF mixto | Apache 2.0 | Cuantización comunitaria con MTP y perplejidades publicadas |
| Modelo base OpenUncensored/Qwen4-35B-A3B-Uncensored | mismos | no disponible | safetensors/BF16 | Apache 2.0 (heredada) | Sin cuantizar; requiere mucha más VRAM |
| Otras cuantizaciones GGUF del mismo base | mismos | no disponible | GGUF estándar | Apache 2.0 | Sin gradiente de precisión por capas ni MTP declarado |

No se dispone de datos de benchmarks que permitan comparar rendimiento con alternativas de la misma categoría.

## Limitaciones y advertencias

- La variante "uncensored" reduce los rechazos y puede generar contenido inapropiado, ofensivo o inseguro; requiere filtros y políticas de uso en producción.
- Riesgo de alucinación inherente a los modelos de lenguaje; no verificado con benchmarks en esta información.
- La perplejidad aumenta de forma notable en XXS-TI (7,91 frente a 7,24 en L-TI), lo que puede degradar tareas de razonamiento complejo.
- El nombre comercial "35B" no coincide con los 56,4B parámetros reales del repo; conviene validar la configuración MoE antes de dimensionar hardware.
- Idiomas soportados no documentados; el rendimiento en castellano no está verificado.
- Aunque la licencia es Apache 2.0, el modelo base es una modificación comunitaria; revisar los términos del repositorio original antes de uso comercial.
- La capa ngram de ~11 GB depende de almacenamiento SSD rápido; en discos lentos la latencia puede dispararse.
- Proyecto mantenido por un único autor con infraestructura propia; soporte y actualizaciones no garantizados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zerodigest/Qwen4-35B-A3B-Uncensored-YMQ-GGUF
- Modelo base: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Compilador YMQ v2.0: https://github.com/minyor/ymq-compiler
- Soporte del autor (Ko-fi): https://ko-fi.com/zerodigest
