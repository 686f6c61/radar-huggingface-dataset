# risyasin/Bilge-9B-Instruct-v0.1

## Resumen

Bilge-9B-Instruct-v0.1 es un modelo de lenguaje conversacional bilingüe (turco e inglés) de 9.031 millones de parámetros, derivado del modelo base Bilge-9B-base desarrollado por TÜBİTAK BİLGEM. Lo publica el usuario risyasin en Hugging Face el 26 de diciembre de 2026 bajo la licencia comunitaria bilge-community-1.0. Resuelve el problema de disponer de un asistente de chat instructivo de calidad en turco, un idioma con menos recursos que el inglés, manteniendo además competencia en inglés.

Arquitectura Qwen3 (`Qwen3ForCausalLM`) con 36 capas, dimensión oculta de 4096, 32 cabezas de atención y 8 cabezas KV, y una ventana de contexto nativa de 40.960 tokens con tokenizer BPE de 144.000 entradas. Es relevante ahora porque, según la model card, la cadena de ajuste instructivo provoca mejoras de hasta +49 puntos porcentuales frente al modelo base en benchmarks en turco (TLB), y porque ofrece distribución práctica vía Ollama con cuantización Q4_K_M además de los pesos FP16 en safetensors.

Es un modelo solo de texto, sin capacidades de visión, audio ni tool calling declaradas en esta versión. El repositorio ocupa 18,1 GB y combina pesos FP16 con el paquete GGUF para Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3 (`Qwen3ForCausalLM`), transformer decoder-only |
| Parametros totales | 9.031.693.312 (9,03 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens nativa (Ollama por defecto: 32.768) |
| Tipos de cuantizacion | FP16 safetensors (HF), BF16 recomendado en transformers, GGUF Q4_K_M (Ollama) |
| Idiomas soportados | Turco (tr), inglés (en) |
| Licencia | bilge-community-1.0 (licencia "other", archivo LICENSE en el repo) |
| Formato de pesos | safetensors (HF), GGUF (Ollama) |
| Capas | 36 |
| Dimensión oculta | 4096 |
| Cabezas de atención | 32 (8 KV) |
| Vocabulario | 144.000 tokens BPE |
| Formato de chat | ChatML (`<\|im_start\|>` / `<\|im_end\|>`) |
| Tokens especiales | bos=0 (`<\|im_start\|>`), eos=1 (`<\|im_end\|>`), pad=2 (`<\|pad\|>`) |
| Modelo base | BILGEM-AI/Bilge-9B-base |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Qwen3 estándar (`Qwen3ForCausalLM`): transformer decoder-only con atención agrupada (GQA, 32 cabezas de consulta y 8 de clave/valor), 36 capas y dimensión oculta 4096. El tokenizer BPE de 144.000 entradas está optimizado para turco e inglés.

El entrenamiento descrito en la model card es una cadena de ajuste instructivo sobre Bilge-9B-base: etapa SFT bilingüe, seguida de pulido de identidad, reparación de código y pulido final, todo mediante QLoRA y posteriormente fusionado en los pesos finales. Los datos combinan conjuntos públicos de chat en turco e inglés con ejemplos generados por el proyecto (identidad, restricciones, código y matemáticas), excluyendo los prompts de evaluación. No se indica el número total de tokens ni si hubo RLHF/DPO; la información de alineación disponible se limita a SFT con QLoRA. Los pesos publicados corresponden al candidato final de la cadena de fusión.

## Capacidades

- Generación de texto y conversación multi-turno en turco e inglés.
- Razonamiento y respuesta a preguntas generales (evidencia en TLB: ARC Challenge TR 70,3 %, HellaSwag TR 69,0 %).
- Matemáticas elementales y resolución de problemas aritméticos sencillos (GSM8K TR 17,1 %).
- Generación y reparación de código, según se indica en las etapas de entrenamiento ("code repair").
- Comprensión lectora y sentido común (PIQA TR 70,3 %).
- Seguimiento de instrucciones y formatos (mejora marcada frente al base en tasa de salida parseable).
- Identidad propia: se presenta como Bilge, desarrollado por BILGEM AI.
- Multilingüismo limitado a turco e inglés; responde en el idioma del usuario.
- Sin tool calling, function calling, agentes, visión, audio ni salida estructurada formal declarada en esta versión.

## Casos de uso

- Atención al cliente en turco: con 40.960 tokens de contexto nativo puede mantener conversaciones largas con historial extenso y responder en el idioma del cliente; el formato ChatML con bloque system permite fijar la personalidad del asistente.
- Preguntas frecuentes y soporte técnico en inglés: el modelo alterna fluidamente entre tr y en, útil en organizaciones bilingües que atienden a usuarios turcófonos y anglófonos.
- Generación asíncrona de resúmenes de documentos en turco: la ventana de 40.960 tokens permite resumir informes de decenas de páginas sin dividir en fragmentos.
- Educación y tutorización: respuestas explicativas en turco para resolución de problemas aritméticos y de sentido común, casos donde TLB mide 17,1 % en GSM8K y 69,0 % en HellaSwag.
- Prototipos y demos de chat en local: el paquete Ollama (`ollama run risyasin/bilge-9b-instruct-v0.1`) con Q4_K_M permite levantar un asistente en un portátil con GPU consumer sin infraestructura compleja.
- Evaluación de modelos en turco: sirve como referencia instructiva de 9 B para investigadores que midan mejoras de instrucción bilingüe con el Turkish LLM Benchmark.
- Asistente de programación básica: la etapa de reparación de código del entrenamiento sugiere capacidad para corregir fragmentos cortos en inglés/turco, aunque sin tool calling no puede ejecutar código.

## Benchmarks y rendimiento

Resultados del Turkish LLM Benchmark (TLB). La columna instruct corresponde al run completo con GGUF F16 y prompts v1.3.0; la del base es una ejecución previa reducida con Q8_0 y 120 ejemplos por tarea, por lo que no es una comparación controlada directa.

| Benchmark | bilge-9b-base | bilge-9b-instruct-v0.1 | Cambio |
|---|---:|---:|---:|
| ARC Challenge (TR) | 30,0 % | 70,3 % (823/1.171) | +40,3 pp |
| GSM8K (TR) | 0,8 % | 17,1 % (225/1.318) | +16,2 pp |
| HellaSwag (TR) | 20,0 % | 69,0 % (1.069/1.550) | +49,0 pp |
| PIQA (TR) | 34,2 % | 70,3 % (1.291/1.837) | +36,1 pp |

Intervalos de confianza al 95 % del run instruct: ARC 67,6–72,8 %; GSM8K 15,1–19,2 %; HellaSwag 66,6–71,2 %; PIQA 68,1–72,3 %. El base solo cubrió el subtask `wikihow` de HellaSwag (20,0 %, n=120); el instruct obtiene 59,4 % (281/473) en ese subtask, un cambio de +39,4 pp. El base tenía tasas altas de salidas no parseables (ARC 42/120, HellaSwag 64/120, PIQA 49/120), por lo que parte de la brecha refleja cumplimiento de formato más que capacidad pura. Los runs usaron F16 GGUF; el paquete Q4_K_M de Ollama es una cuantización distinta y no está evaluada con estos números.

## Requisitos de hardware

- VRAM estimada en inferencia: unos 18 GB para FP16/BF16 (9,03 B a 2 bytes por parámetro); en Q4_K_M ronda 5,5–6 GB.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o H200 para FP16 y producción con contextos largos; RTX 4090 24 GB y RTX 5090 para FP16 en local (requiere planificación de memoria por el contexto de 40.960 tokens).
- GPU consumer: en Q4_K_M cabe en GPUs de 8 GB (RTX 3060 8 GB, RTX 4060 Ti 8 GB, RTX 4070) y en Mac con Apple Silicon de 16 GB unificados.
- Opciones de despliegue: transformers >= 5 (BF16 recomendado), Text Generation Inference (el repo es endpoints-compatible), Ollama (`ollama run risyasin/bilge-9b-instruct-v0.1`), llama.cpp (nativo desde el PR 34408; versiones previas usan el pre-tokenizer `llama3`).
- Latencia y throughput: no disponibles en la model card; dependen de cuantización y runtime. El paquete Ollama fija `num_ctx=32768`, `num_predict=1024`, `temperature=0.6`, `top_p=0.9`.
- Nota de precisión: la model card advierte que cargar en FP16 puede cambiar el comportamiento en algunos prompts; usar BF16 con transformers >= 5.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bilge-9B-Instruct-v0.1 | 9,03 B | 40.960 | tr, en | bilge-community-1.0 | HF + Ollama, 0 descargas, 0 likes al publicarse |
| BILGEM-AI/Bilge-9B-base | 9,03 B | no disponible en la informacion | tr, en | bilge-community-1.0 | HF (modelo base, sin ajuste instructivo) |
| Modelos Qwen3 de tamano ~9 B | no disponible en la informacion | no disponible en la informacion | multilingüe | no disponible en la informacion | no disponible en la informacion |

No hay datos de benchmarks en la model card frente a otros modelos externos; la única comparación publicada es frente a Bilge-9B-base en TLB (tabla anterior). No se dispone de comparativas controladas con alternativas de la misma categoría, por lo que no se puede afirmar superioridad ni equivalencia frente a otros modelos de 8–9 B.

## Limitaciones y advertencias

- Es un modelo solo de texto: no soporta visión, audio, tool calling, function calling, agentes ni salida estructurada formal en esta versión.
- Rendimiento matemático bajo: GSM8K TR 17,1 % indica que no es fiable para aritmética compleja.
- Riesgo de alucinación presente como en cualquier LM; la model card no documenta mitigaciones específicas.
- Idiomas limitados a turco e inglés; otros idiomas no están entrenados ni evaluados.
- Licencia bilge-community-1.0: hay que leer el archivo LICENSE del repositorio antes de uso comercial; no es una licencia permisiva estándar (MIT, Apache, etc.).
- Diferencia de contexto: los pesos HF tienen 40.960 tokens, pero el paquete Ollama por defecto fija 32.768; no asumir 40.960 en despliegues Ollama sin ajustar.
- Q4_K_M no evaluado: los benchmarks son con F16 GGUF; la cuantización Q4 puede degradar resultados.
- Pre-tokenizer en llama.cpp: el paquete Ollama usa el pre-tokenizer `llama3` porque la versión 0.40.14 es anterior al soporte nativo de Bilge (PR 34408); usar runtime con soporte nativo para pre-tokenización exacta.
- Cargar en FP16 con transformers puede cambiar el comportamiento; la model card recomienda BF16 y transformers >= 5.
- Modelo recién publicado (26-12-2026) con 0 descargas y 0 likes; no hay validación independiente de la comunidad.
- Sin system prompt por defecto en la plantilla ChatML; hay que pasar uno explícitamente para fijar personalidad.
- La comparación con el modelo base en TLB no es un head-to-head controlado (distintos prompts, tamaños y versiones).

## Enlaces

- Hugging Face: https://huggingface.co/risyasin/Bilge-9B-Instruct-v0.1
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia: https://bilge.gov.tr/license
- Ollama: https://ollama.com/risyasin/bilge-9b-instruct-v0.1
- Run de evaluación instruct (TLB): https://tlb.v.inat.fi/runs/run-4dce9e4cd418
- Run de evaluación base (TLB): https://tlb.v.inat.fi/runs/run-362b6885ff92
- PR de soporte nativo en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/34408
