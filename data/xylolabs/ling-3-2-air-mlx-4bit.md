# Xylolabs/Ling-3.2-air-MLX-4bit

## Resumen

Ling-3.2-air-MLX-4bit es una cuantización de 4 bits en formato MLX del modelo Ling-3.2-air, desarrollado originalmente por inclusionAI (equipo vinculado a Ant Group). La conversión la firma Xylolabs, que publica variantes de 3, 4, 6 y 8 bits para el ecosistema MLX de Apple. El modelo base es un transformer híbrido lineal-MoE de 124.000 millones de parámetros totales con 5.500 millones activos por token, pensado para automatización de flujos de trabajo, razonamiento sobre documentos profesionales y tareas agénticas.

La relevancia de esta versión concreta está en que comprime el modelo original hasta 72,7 GB (4,68 bits por peso) manteniendo una divergencia KL media de 0,041 frente a BF16 y un 91,4 % de coincidencia top-1 en WikiText-2. Es una opción práctica para ejecutar un MoE de 124B en hardware Apple Silicon con memoria unificada amplia, o en GPUs con backend MLX CUDA, sin renunciar a la mayor parte de la calidad del modelo completo.

El modelo base comparte arquitectura multimodal nativa con Ling-3.0-flash-VL, pero esta conversión es solo de texto: se han omitido los pesos de visión y de MTP (decodificación especulativa). La licencia es MIT tanto en el original como en la cuantización.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Hybrid-linear MoE (35 capas KDA + 7 Gated MLA, proporción 5:1; 2 capas densas) |
| Parámetros totales | 124.414.211.552 (124B) |
| Parámetros activos | 5.5B |
| Longitud de contexto | 256K (receta recomendada en SGLang para el modelo base) |
| Tipos de cuantización | 4 bits MLX (4,68 bpw); existen variantes 3, 6 y 8 bits del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), librería mlx-lm >= 0.32.2 |
| Expertos enrutados | 512 (8 activados) + 1 compartido |
| Cabezas de atención | 32 |
| Hidden size | 2560 |
| Tamaño de experto intermedio | 768 |
| Tamaño denso intermedio | 6144 |
| Vocabulario | 157.184 |
| Tamaño del repo | 72,7 GB |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura híbrida que combina 35 capas de atención lineal KDA (Kimi Delta Attention) con 7 capas de Gated MLA en una proporción 5:1, más 2 capas densas. La componente MoE tiene 512 expertos enrutados con 8 activos por token y un experto compartido, lo que da lugar a los 5,5B de parámetros activos sobre un total de 124B. El vocabulario es amplio (157.184 tokens), coherente con un modelo orientado a documentación profesional y multilingüismo.

La model card del modelo base no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Sí se documenta una innovación relevante en la receta de despliegue: soporte de decodificación especulativa MTP (NEXTN) en SGLang, aunque los pesos MTP se han omitido en esta cuantización MLX. La conversión de Xylolabs aplica recortes SwiGLU en las capas 34 a 41 mediante `bailing_moe_v3_clamped.py`, lo que exige cargar con `--trust-remote-code`.

## Capacidades

- Generación de texto y razonamiento multi-paso, con puntuación de 23 en el Artificial Analysis Intelligence Index v5.0.1.
- Automatización de flujos de trabajo: AutomationBench-AA sube del 15,7 % al 61 % respecto al modelo anterior.
- Razonamiento sobre documentos profesionales: GDP.pdf con tasa all-pass del 16 % y Harvey LAB-AA v1.1 con 87,7 % de criterios superados.
- Tareas de terminal y agentes de línea de comandos: Terminal-Bench 4.0 con 27 % de éxito (antes 0 %).
- Análisis cuantitativo de datos y trabajo legal especializado.
- Capacidades multimodales nativas en el modelo base (visión), no incluidas en esta conversión de solo texto.
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Automatización de flujos de trabajo administrativos: el modelo está optimizado para encadenar acciones multi-paso (AutomationBench-AA al 61 %), por lo que encaja en orquestadores que ejecutan tareas secuenciales sobre APIs y formularios.
- Análisis de contratos y documentación legal: con 87,7 % de criterios superados en Harvey LAB-AA v1.1, puede revisar cláusulas y extraer obligaciones, siempre con verificación humana por la tasa de alucinación documentada.
- Procesamiento de informes financieros y PDF extensos: la ventana de 256K permite cargar documentos completos y hacer preguntas cruzadas sobre tablas y anexos.
- Agentes de terminal y DevOps: el 27 % en Terminal-Bench 4.0 lo hace viable para asistentes que interpretan salidas de shell y proponen comandos correctivos en pipelines.
- Asistente de análisis cuantitativo: puede generar scripts de tratamiento de datos y explicar resultados estadísticos en cuadernos o entornos de BI.
- Inferencia local en Mac Studio con memoria unificada: al ocupar 72,7 GB en 4 bits, cabe en equipos de 96 GB o 128 GB y permite prototipado sin depender de la nube.
- Despliegue en clústeres con backend MLX CUDA: Xylolabs reporta mediciones en H200, de modo que sirve para servir el modelo en infraestructura NVIDIA con la pila MLX.

## Benchmarks y rendimiento

Evaluación de la cuantización frente a BF16 (medida en NVIDIA H200 con MLX CUDA, mlx 0.32.5):

| Variante | Tamaño | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | KL media | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| MLX 4-bit | 72,742 GB | 0,060078 | 91,42 % | 0,028995 | 94,41 % | 0,034585 | 93,30 % | 0,041219 | 40/40 |
| MLX 3-bit | 57,642 GB | 0,158470 | 85,41 % | 0,069223 | 91,07 % | 0,081186 | 88,94 % | 0,102960 | 40/40 |
| MLX 6-bit | 102,941 GB | 0,018666 | 95,15 % | 0,012296 | 96,45 % | 0,017765 | 95,75 % | 0,016242 | 40/40 |
| MLX 8-bit | 131,001 GB | 0,014297 | 96,11 % | 0,010946 | 96,73 % | 0,015656 | 95,75 % | 0,013633 | 40/40 |

Resultados del modelo base publicados por inclusionAI:

| Benchmark | Ling-3.2-air | Referencia anterior |
|---|---:|---:|
| AutomationBench-AA | 61 % | 15,7 % |
| GDP.pdf (all-pass) | 16 % | 8,4 % |
| AA-Briefcase v1.1 (Elo) | 1340 | 987 |
| Terminal-Bench 4.0 | 27 % | 0 % |
| Artificial Analysis Intelligence Index v5.0.1 | 23 | no disponible |
| Harvey LAB-AA v1.1 (criterios) | 87,7 % | no disponible |
| Harvey LAB-AA v1.1 (all-pass tras control de alucinación) | 0,8 % | no disponible |

No se han publicado resultados de MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM/disco: 72,7 GB de pesos en 4 bits; en inferencia hay que sumar caché KV y overhead del runtime.
- Memoria unificada en Apple Silicon: encaja en equipos de 96 GB o 128 GB (Mac Studio M2/M3 Ultra); en 64 GB no es viable.
- GPU NVIDIA: la medición oficial se hizo en H200 con backend MLX CUDA; el modelo base recomienda 4 GPU de clase 141 GB (H20-3e o H200) para la receta de 256K con SGLang.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 3090; se requeriría multi-GPU o las variantes de menor tamaño del modelo base.
- Despliegue: `mlx_lm.generate` con `--trust-remote-code` y mlx-lm >= 0.32.2; para el modelo base, imagen SGLang `lmsysorg/sglang:dev-Ling-3.0-flash-VL` con decodificación especulativa MTP.
- Throughput y latencia: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---:|---|---|---|---|
| Ling-3.2-air-MLX-4bit | 124B | 5,5B | 256K | 4 bits MLX | MIT | Hugging Face |
| Ling-3.2-air (BF16) | 124B | 5,5B | 256K | BF16 | MIT | Hugging Face, ModelScope |
| Ling-3.2-air-MLX-3bit | 124B | 5,5B | 256K | 3 bits MLX | MIT | Hugging Face |
| Ling-3.2-air-MLX-8bit | 124B | 5,5B | 256K | 8 bits MLX | MIT | Hugging Face |

No se dispone de datos de otros modelos de la misma categoría (MoE de ~100B con atención híbrida) en la información proporcionada para una comparación cruzada fiable.

## Limitaciones y advertencias

- Solo texto: los pesos de visión y MTP están omitidos, por lo que no se puede usar como modelo multimodal ni aprovechar la decodificación especulativa del original.
- Requiere `--trust-remote-code` para cargar `bailing_moe_v3_clamped.py`; conviene auditar ese código antes de usarlo en producción.
- Riesgo de alucinación documentado: en Harvey LAB-AA v1.1 la tasa all-pass cae del 8,3 % al 0,8 % tras el control de alucinaciones, lo que indica que el modelo genera material no sustentado con frecuencia en tareas legales.
- Idiomas soportados no especificados; no hay garantía de calidad fuera de los idiomas del entrenamiento original.
- La ventana de 256K corresponde a la receta del modelo base; el rendimiento real en contextos largos con esta cuantización no está medido.
- Licencia MIT permite uso comercial, pero el aviso NOTICE debe conservarse.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria.
- La fecha de creación del repositorio (2026-12-12) es posterior a la de la mayoría de modelos de referencia; verificar compatibilidad con versiones recientes de mlx-lm.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-4bit
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
- Variante 3 bits: https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-3bit
- Variante 6 bits: https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-6bit
- Variante 8 bits: https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-8bit
- Benchmark completo: https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-4bit/blob/main/BENCHMARKS.md
- Repositorio de herramientas Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- ModelScope del modelo base: https://www.modelscope.cn/models/inclusionAI/Ling-3.2-air
- Ling-3.0-flash-VL (arquitectura compartida): https://huggingface.co/inclusionAI/Ling-3.0-flash-VL
