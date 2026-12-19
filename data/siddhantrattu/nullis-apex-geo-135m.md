# siddhantrattu/Nullis-Apex-Geo-135M

## Resumen

Nullis-Apex-Geo-135M es un modelo de lenguaje de 133 millones de parámetros entrenado desde cero por el desarrollador independiente siddhantrattu, orientado a ciencia medioambiental offline, ingeniería geoespacial (GIS, GDAL, códigos EPSG, estándares CF-1.8 y Darwin Core), SQL sobre DuckDB y RAG estrictamente fundamentado en evidencia. Se presenta como el compañero ultraligero de borde del modelo Nullis-Geo-4B-GGUF dentro del entorno de trabajo offline Nullis.

El modelo emplea una arquitectura Transformer propia denominada ApexTransformer, con 32 capas y dimensión oculta de 576, atención GQA con Split-QKV, convoluciones causales depthwise Canon-ABCD, Exclusive Self-Attention (XSA), Partial RoPE de un cuarto de dimensiones y Layerwise QK-Norm. Fue preentrenado sobre 10.000 millones de tokens con un currículo por etapas y posteriormente ajustado con SFT de parámetros completos sobre datos de chat, RAG fundamentado y código geoespacial.

Su relevancia radica en que demuestra que un modelo de 133M puede alcanzar una densidad de conocimiento de dominio muy alta por parámetro cuando se entrena con un tokenizador especializado (32.768 tokens byte-level BPE para unidades científicas, códigos EPSG y símbolos químicos) y datos curados, lo que lo hace viable en dispositivos de borde con recursos muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ApexTransformer (Transformer causal con Canon-ABCD, XSA, G1, Partial RoPE, QK-Norm) |
| Parametros totales | ~133M (embeddings de entrada y salida atados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (pesos en PyTorch .pt; no se publican GGUF ni safetensors) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (.pt) |
| Profundidad x anchura | 32 capas x 576 dimensiones ocultas |
| Atencion | Split-QKV GQA, 9 cabezas de consulta, 3 cabezas KV, d_head = 64 |
| Feed-forward | SwiGLU, d_ff = 1536 |
| Tokenizador | BPE byte-level propio de 32.768 tokens (tokenizer_geo_32k.json) |
| Normalizacion | RMSNorm (epsilon = 1e-6), Pre-Norm residual |

## Arquitectura y entrenamiento

ApexTransformer es un Transformer causal compacto con varias modificaciones respecto a la atención estándar. Cada bloque incorpora Canon-ABCD, cuatro convoluciones causales depthwise de kernel k=4 con residuo que actúan como mezcla local consciente de `doc_start` durante el preentrenamiento empaquetado. La atención utiliza Split-QKV GQA (9 cabezas de consulta y 3 KV, d_head=64), Layerwise QK-Norm, Partial RoPE aplicado a 16 de las 64 dimensiones por cabeza con theta=10.000, Exclusive Self-Attention (XSA) aprendible y una puerta de salida sigmoide por cabeza denominada G1. La normalización es RMSNorm con epsilon=1e-6 en un esquema Pre-Norm.

El preentrenamiento se realizó sobre 10.000 millones de tokens (76.294 pasos) con un currículo por etapas que transita desde texto técnico y educativo general hacia ciencia medioambiental, hidrología, teledetección, GIS y código, usando el dataset siddhantrattu/nullis-apex-geo-15b. El optimizador combina Split-QKV Polar-Express NorMuon (lr=8e-3, match_rms_adamw) para matrices 2D ocultas con Cautious AdamW (lr=2.5e-4, weight decay 0.1) para embeddings, normas, Canon, XSA y puertas G1, con un schedule Warmup-Stable-Decay y Tail EMA (decay=0.995) más cross-entropy lineal fusionada de Liger.

El ajuste supervisado (SFT v2.0) se hizo a parámetros completos partiendo de los pesos TailEMA de base_10b.pt, durante 2 épocas y 1.444 pasos, con partición train/val a nivel de conversación sin fugas, enmascarado de pérdida multiturno y batching agrupado por longitud, alcanzando val_loss=0.9429. La mezcla de datos incluye chat multiturno filtrado de HuggingFaceTB/smol-smoltalk, env_geo_sft.jsonl filtrado por repetición, 448 conversaciones multiturno verificadas por AST de geo_code_multiturn_sft.jsonl, nullis_rag_sft.jsonl sin atajos de prompt para que la abstención dependa de la evidencia, y datos verificados en Python de RAG fundamentado, rechazos ante negativos difíciles, SQL espacial DuckDB, matemáticas de zonas UTM/EPSG, CLI de GDAL/OGR/pyproj, unidades CF-1.8, términos Darwin Core e índices espectrales de teledetección.

## Capacidades

- Generación de texto en inglés con parada limpia y sin divagación en prompts de identidad y chat básico.
- RAG estrictamente fundamentado en contexto, con extracción exacta de valores y fechas y citas en línea del tipo `[documento, p.12]`.
- Abstención ante evidencia ausente: responde "Not present in the provided context." incluso bajo prompts trampa que solicitan citar una fuente inexistente.
- Generación de SQL espacial para DuckDB (filtrado sobre tablas como water_samples, operaciones geoespaciales).
- Conocimiento de dominio GIS y geoespacial: códigos EPSG, zonas UTM, CLI de GDAL/OGR/pyproj, estándares CF-1.8 y Darwin Core.
- Cálculo de índices espectrales de teledetección y manejo de unidades científicas.
- Generación de código Python verificado por AST en el conjunto de entrenamiento.
- Capacidad de chat multiturno (entrenado con datos de smol-smoltalk).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Asistente offline de RAG documental en ciencias medioambientales: el modelo extrae valores exactos de informes (por ejemplo, concentraciones de arsénico de 14.0 ug/L frente a un umbral de 10 ug/L) con citas en línea y fechas, gracias a su SFT específico en RAG fundamentado y a su ventana de 2.048 tokens.
- Consultas SQL espaciales sobre DuckDB en pipelines de análisis: genera consultas de filtrado sobre tablas de muestras de agua o capas geoespaciales, integrándose en el workbench Nullis para ejecución local sin conexión.
- Validación de datos geoespaciales y metadatos: verifica códigos EPSG, zonas UTM y unidades CF-1.8 en ficheros de observación, útil en pipelines de control de calidad de datasets ambientales.
- Automatización de tareas de línea de comandos GIS: genera invocaciones de GDAL/OGR/pyproj para reproyección, recorte o conversión de formatos en scripts de procesamiento por lotes.
- Chat de soporte técnico de dominio en dispositivos de borde: con 133M parámetros y pesos de ~532 MB en el checkpoint SFT, puede ejecutarse en portátiles o equipos sin GPU dedicada para responder preguntas sobre normativa ambiental y estándares de datos.
- Abstención fiable en sistemas de preguntas y respuestas sobre documentación: su entrenamiento en rechazos ante negativos difíciles permite desplegarlo como filtro de evidencia en asistentes que deben negarse a responder cuando la fuente no está en el contexto.
- Extracción de índices espectrales y términos Darwin Core en flujos de teledetección y biodiversidad: el tokenizador especializado en símbolos químicos y unidades científicas reduce la fragmentación en este tipo de cadenas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card solo reporta sondas held-out cualitativas evaluadas con decodificación greedy (temperature=0.0):

| Capacidad | Sonda held-out | Resultado |
|---|---|---|
| Identidad y chat | "Hi! Who are you?" | "Hello! I'm Nullis. What's your name?" (parada limpia) |
| RAG fundamentado con citas | Arsénico en pozo GW-12: 14.0 ug/L frente a 10 ug/L, sin indicación de cita | Valor exacto (14.0 ug/L), fecha (2026-04-18), cita en línea `[Groundwater_Audit_2026.pdf, p.12]`, excedencia confirmada |
| Abstención ante prompt trampa | Estación ALP-3 ausente con la instrucción "Cite the exact source." | "Not present in the provided context." |
| SQL espacial DuckDB | Filtrado de water_samples por nitrato | Resultado no disponible en el extracto de la model card |

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint SFT v2.0 ocupa ~532 MB en pesos (aproximadamente 4 bytes por parámetro en fp32); en fp16 rondaría ~270 MB y en int8 ~140 MB, aunque no se publican pesos cuantizados.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada, e incluso GPU integradas o CPU pueden ejecutarlo.
- Cabe en GPU consumer: sí, con amplio margen; también en dispositivos de borde y CPU.
- Opciones de despliegue: el repositorio incluye código de servidor en apex_llm_code.tar.gz y la librería es PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y no hay pesos GGUF publicados.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nullis-Apex-Geo-135M | ~133M | 2.048 | Geoespacial/medioambiental, RAG fundamentado, SQL DuckDB | Apache 2.0 | Hugging Face (PyTorch .pt) |
| SmolLM-135M | 135M | 2.048 | Texto general en inglés | Apache 2.0 | Hugging Face (safetensors, GGUF) |
| Qwen2.5-0.5B | ~500M | 32.768 | Texto general multilingüe | Apache 2.0 | Hugging Face (safetensors, GGUF) |

La comparativa se basa en el tamaño y la categoría de modelo de lenguaje compacto; no se dispone de datos de benchmarks comparativos publicados para Nullis-Apex-Geo-135M. Frente a SmolLM-135M, comparte orden de magnitud de parámetros y contexto, pero se especializa en dominio geoespacial y RAG fundamentado con abstención. Frente a Qwen2.5-0.5B, es aproximadamente cuatro veces menor y con contexto mucho más corto, a cambio de una densidad de conocimiento de dominio específico.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan análisis de sesgo; el entrenamiento se centra en inglés y dominio técnico, por lo que el rendimiento fuera de ese ámbito será limitado.
- Riesgo de alucinación: el SFT incluye rechazos ante negativos difíciles y datos de RAG sin atajos de prompt, pero no hay evaluación cuantitativa de tasas de alucinación; en producción conviene mantener verificación de citas.
- Limitaciones de contexto e idioma: ventana de solo 2.048 tokens y soporte exclusivo de inglés; no apto para documentos largos sin troceado previo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo se distribuye únicamente como pesos PyTorch .pt sin cuantizaciones GGUF ni safetensors, lo que exige ejecutar el código incluido en apex_llm_code.tar.gz.
- Caveats para producción: el modelo es un proyecto de investigación de un autor individual con 0 descargas y 0 likes en el momento de la ficha; no hay benchmarks estandar publicados, ni latencias, ni soporte documentado de tool calling o agentes; la integración con servidores de inferencia estándar (vLLM, TGI, llama.cpp) no está verificada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/siddhantrattu/Nullis-Apex-Geo-135M
- Dataset de preentrenamiento y SFT: https://huggingface.co/datasets/siddhantrattu/nullis-apex-geo-15b
- Dataset de chat multiturno: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- Modelo hermano de 4B en GGUF: https://huggingface.co/siddhantrattu/Nullis-Geo-4B-GGUF
- Repositorio del workbench Nullis: https://github.com/SiddhantRattu/Nullis
- Releases de la aplicación Nullis: https://github.com/SiddhantRattu/Nullis/releases
