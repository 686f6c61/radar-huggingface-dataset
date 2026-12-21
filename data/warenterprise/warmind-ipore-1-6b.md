# warenterprise/WARMIND-IPORE-1.6B

## Resumen

WARMIND IPORÉ 1.6B es un modelo de lenguaje autorregresivo de tipo decoder-only Transformer desarrollado por WAR Enterprise (Brasil), publicado en diciembre de 2026 como research preview. Se trata de un proyecto de preentrenamiento desde cero centrado en portugués (con variante brasileña), que incluye un Transformer implementado internamente, un tokenizador SentencePiece propio de 65.536 tokens y fases posteriores de ajuste supervisado (SFT) y destilación por secuencias. No se inicializó a partir de ningún checkpoint preentrenado de terceros.

El modelo cuenta con aproximadamente 1.577 millones de parámetros únicos (1.711.417.344 parámetros según los metadatos del Hub, con embeddings atados contados una vez en la cifra del informe), 32 capas de decoder, anchura oculta de 2.048 y atención con grouped-query attention (16 cabezas Q / 4 KV). La longitud de secuencia arquitectónica es de 4.096 tokens, aunque el límite operativo depende del runtime publicado.

Su relevancia radica en ser un ejemplo poco común de modelo de 1,6B entrenado íntegramente en portugués con recursos modestos (4 × NVIDIA L4 de 24 GB en BF16 con FSDP), publicado con informes técnicos detallados y bajo licencia Apache 2.0. Es un modelo de investigación, no un asistente certificado para producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Decoder-only causal Transformer |
| Parámetros totales | ~1.577 millones únicos (1.711.417.344 según metadatos del Hub) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (arquitectónica); límite operativo según runtime |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Portugués (pt, variante brasileña) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch / safetensors |

Detalles adicionales de arquitectura: 32 capas de decoder, anchura oculta 2.048, 16 cabezas Q y 4 cabezas KV (GQA), feed-forward de 5.632 con SwiGLU, RMSNorm, QK normalization y RoPE con theta 500.000. Vocabulario de 65.536 tokens SentencePiece.

## Arquitectura y entrenamiento

El modelo es un Transformer causal decoder-only denso con las técnicas estándar de la familia Llama/Qwen: RMSNorm, QK normalization, RoPE con theta elevado (500.000), SwiGLU en el feed-forward y grouped-query attention para reducir el coste de KV cache. El tokenizador SentencePiece fue entrenado sobre un corpus de 968.918 registros seleccionados (500.000 de portugués general, 200.000 de gobierno/ley, 200.000 de ciencia/medicina, 41.631 de matemáticas y 27.287 de libros de dominio público), que no constituye la mezcla completa de preentrenamiento.

El preentrenamiento procesó 29.710.264.064 tokens (no únicos) en 113.308 pasos, con secuencia de 4.096, microbatch 1 por GPU, acumulación de gradiente 16 y gradient checkpointing, sobre 4 × NVIDIA L4 de 24 GB en BF16 con FSDP. Existe un checkpoint CPT posterior en el paso 120.294 cuyo linaje exacto no está reconciliado en la documentación pública. Tras el preentrenamiento se realizaron experimentos de SFT (con pérdidas de 2,6681 y 2,5457 en una cualificación de dos pasos; SFT V1 alcanzó al menos el paso 640) y de destilación por secuencias (runs de 20K y Profile100K con reducciones relativas de pérdida de validación del 26,83 % y 28,51 % respectivamente). No se documenta RLHF ni DPO.

## Capacidades

- Generación de texto en portugués (variante brasileña), con especial énfasis en dominios como derecho, medicina, ciencia y matemáticas según la composición del corpus.
- Modelo base de investigación: no es un asistente conversacional afinado para instrucciones en producción.
- Capacidad de continuación de texto y modelado de lenguaje autorregresivo.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al portugués; no se documenta soporte de otros idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Investigación en preentrenamiento de modelos en portugués: el modelo sirve como referencia reproducible de un pipeline completo (tokenizador propio, preentrenamiento desde cero, SFT y destilación) con informes técnicos detallados, útil para estudiar el efecto de la escala y de la mezcla de datos en un idioma concreto.
- Experimentos de destilación por secuencias: los runs documentados (20K y Profile100K) permiten reproducir y comparar metodologías de destilación sobre un modelo base de 1,6B con curvas de pérdida publicadas.
- Generación de texto en portugués para dominios técnicos: con 4.096 tokens de contexto, puede usarse para completar documentos legales, científicos o médicos en tareas de continuación y resumen experimental, siempre con revisión humana.
- Base para fine-tuning específico de dominio: al estar bajo Apache 2.0 y en safetensors, puede adaptarse con LoRA o SFT a tareas concretas de portugués brasileño (atención al cliente, extracción de información) partiendo de un modelo ya entrenado en ese idioma.
- Evaluación de tokenizadores SentencePiece: el tokenizador de 65.536 tokens entrenado sobre corpus portugués puede analizarse de forma independiente para estudiar eficiencia de tokenización en portugués frente a tokenizadores multilingües.
- Docencia y formación en IA: el proyecto documenta decisiones de arquitectura, hardware y curvas de pérdida, lo que lo hace adecuado como material didáctico para cursos de entrenamiento de LLM con recursos limitados (4 × L4).
- Prototipado de bajo coste en inferencia: con 1,6B parámetros, puede desplegarse en GPU consumer para experimentos de generación de texto en portugués sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta pérdidas de validación internas (protocolos RPD2 y RPD8), que no equivalen a precisión en tareas:

| Métrica (protocolo RPD2, contexto 512) | Paso 5.000 | Paso 81.600 |
|---|---:|---:|
| Pérdida de validación ponderada | 3,9219 | 2,1275 |
| Perplejidad | 50,4963 | 8,3941 |
| Portugués general | 3,7419 | 2,1558 |
| Ciencia | 3,4453 | 2,1406 |
| Matemáticas | 4,7500 | 2,0781 |
| Código | 4,7031 | 2,8281 |
| Derecho | 6,0469 | 1,4023 |
| Medicina (muestra pequeña provisional) | 4,1563 | 1,3086 |

El diagnóstico RPD8 (ocho registros por dominio) reportó pérdida de validación global de 2,3536 en el paso 60.000 y 2,3356 en el 81.600. El autor advierte explícitamente de que estos protocolos no deben mezclarse y de que la pérdida no es precisión de tarea ni evidencia de competencia clínica o legal.

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, aproximadamente 3,2 GB solo para pesos (1,6B × 2 bytes), más la KV cache. Con contexto de 4.096 y GQA (4 cabezas KV), la KV cache es reducida, por lo que la inferencia completa cabe holgadamente en 8 GB.
- GPU recomendadas: cualquier GPU con 8 GB o más en BF16/FP16. El entrenamiento histórico usó 4 × NVIDIA L4 de 24 GB con FSDP.
- Cabe en GPU consumer: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, etc. En cuantización de 4 bits podría caber en GPUs de 6-8 GB, aunque no se documentan cuantizaciones oficiales.
- Opciones de despliegue: el repo se publica en PyTorch/safetensors; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI. Al ser un Transformer estándar con RoPE y GQA, la conversión a GGUF o su carga en vLLM debería ser viable, pero no está verificada por el autor.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WARMIND IPORÉ 1.6B | ~1,58B (1,71B en Hub) | 4.096 | Portugués | Apache 2.0 | Hugging Face |
| WARMIND-200M V2 (mismo autor) | 203.263.872 | No disponible | Portugués | No disponible en la información | Hugging Face |
| Modelos de ~1-2B multilingües (p. ej. Qwen, Gemma, Llama de esa escala) | ~1-2B | 8K-128K típicamente | Multilingüe | Variables | Hugging Face |

La comparación con modelos de la misma escala de terceros no puede hacerse con datos de rendimiento porque el autor no publica benchmarks de tareas. Frente al WARMIND-200M V2 del mismo autor, IPORÉ multiplica por 7,76 la escala de parámetros, aunque el propio autor advierte de que esto no implica una mejora proporcional de calidad.

## Limitaciones y advertencias

- Es un research preview, no un asistente certificado para producción; el autor lo indica explícitamente.
- Riesgo de alucinación: al ser un modelo base de 1,6B entrenado con ~29,7B tokens (no únicos), la fiabilidad factual es limitada y no se han medido tasas de alucinación.
- Sesgos conocidos: no documentados, pero el corpus incluye fuentes gubernamentales y legales brasileñas que pueden introducir sesgos institucionales.
- Limitación de idioma: solo portugués; no se documenta soporte de castellano ni de otros idiomas.
- Limitación de contexto: 4.096 tokens arquitectónicos, con límite operativo dependiente del runtime; insuficiente para tareas de contexto largo.
- Licencia Apache 2.0: permite uso comercial, pero el estado de research preview y la ausencia de evaluaciones de seguridad desaconsejan su despliegue directo en aplicaciones sensibles (médicas, legales) sin supervisión humana.
- Linaje de checkpoints no reconciliado: el checkpoint CPT del paso 120.294 y la curva completa de SFT V1 no están recuperados, lo que dificulta la reproducibilidad exacta.
- Las métricas publicadas son pérdidas de validación con muestras pequeñas (2 u 8 registros por dominio), no benchmarks independientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/warenterprise/WARMIND-IPORE-1.6B
- Familia WARMIND: https://huggingface.co/warenterprise
- WARMIND-200M V2: https://huggingface.co/warenterprise/WARMIND-200M-V2
- Artículo oficial de lanzamiento (PT-BR): https://warenterprise.com/noticias/warmind-ipore-1-6b
- Sitio web oficial: https://warenterprise.com/
- Informe técnico en portugués (ruta en el repo): ipore-research/TECHNICAL-REPORT-PT-BR.md
- Informe técnico en inglés (ruta en el repo): ipore-research/TECHNICAL-REPORT-EN.md
