# unigilby/Qwen4-35B-A3B-SiOQ-7.3bpw-gfx115x

## Resumen

Qwen4-35B-A3B-SiOQ-7.3bpw-gfx115x es una cuantización mixta de precisión del modelo multimodal Qwen/Qwen4-35B-A3B (35.900 millones de parámetros totales, arquitectura MoE con atención lineal GDN), empaquetada en el formato propietario SIOQ0001 por el desarrollador unigilby mediante la herramienta TensorFold (rama sioq). No es un modelo nuevo, sino una redistribución optimizada del checkpoint base de Qwen para ejecutarse en APUs AMD Strix Halo (gfx1151, RDNA 3.5, 128 GiB de memoria unificada) a través de ROCm/HIP.

El problema que resuelve es el de la eficiencia de ancho de banda de memoria en hardware de memoria unificada: el formato SIOQ permite carga zero-copy mediante mmap, kernels GEMV específicos por ISA y una receta de cuantización por capas que preserva la fidelidad numérica en las partes sensibles (atención, lm_head, expertos compartidos) mientras comprime agresivamente los expertos enrutados del MoE. El resultado ocupa 30,66 GiB en pesos y requiere 23,23 GiB de memoria GPU activa, con una precisión efectiva de 7,3 bits por peso.

Es relevante ahora porque demuestra que un MoE de 35B con capacidades de visión y contexto largo puede servirse en hardware de consumo y semi-profesional de AMD sin GPU discreta, con decodificación especulativa integrada (MTP) y velocidades de 70-93 tok/s en un solo stream. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención lineal GDN (Gated DeltaNet) y expertos enrutados; incluye MTP (multi-token prediction) integrado |
| Parámetros totales | 35.900 millones (incluye tabla PLE) |
| Parámetros activos | no disponible (el nombre A3B sugiere ~3B activos, dato no confirmado en la información) |
| Longitud de contexto | 40.960 tokens verificados con `--context 40960`; needle PASS a 32K |
| Tipos de cuantización | Mixta: Q8_g64 afín (lm_head, hiperconexiones, self_attn, shared_expert, MTP), Q6_g64 afín (mixers GDN), Q4_g64 afín con recorte MSE (expertos MoE enrutados); precisión efectiva 7,3 bpw |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | SIOQ0001 v0.8.0 (2 shards `.sioq` alineados a página de 4 KiB); 0 archivos `.safetensors` |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con atención lineal GDN (Gated DeltaNet) en lugar de atención cuadrática completa, lo que reduce el coste computacional en contextos largos. La cuantización SiOQ aplica una receta diferenciada por tipo de capa: Q8_g64 en las partes numéricamente sensibles (cabeza de salida, hiperconexiones, atención, experto compartido y MTP), Q6_g64 en los mixers de atención lineal y Q4_g64 con recorte MSE en los expertos enrutados del MoE, donde el impacto en calidad es menor. El empaquetado incluye kernels GEMV Wave32 específicos para las instrucciones `v_cvt_f32_ubyteN` de la ISA gfx1151, atención dispersa BF16 con WMMA de 4 cabezas y `v_dot2_f32_bf16`, hiperconexiones BF16 compactas de 0 ULP y decodificación especulativa con vocabulario de borrador adaptativo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base usó RLHF o DPO. La model card del autor de la cuantización no detalla el proceso de entrenamiento del modelo original, solo el proceso de cuantización y los resultados de fidelidad numérica: divergencia KL de 0,0000145 y 97,66% de acuerdo Top-1 frente al modelo sin cuantizar en BF16, con 45,16 dB de SQNR y 11,05 veces menor KL que la variante Q6_g64.

## Capacidades

- Generación de texto conversacional y de código, con modo de razonamiento activable (`thinking=off` verificado en las pruebas; el modelo base soporta etiquetas think).
- Razonamiento matemático (96/100 en gsm8k según la suite de calidad del autor).
- Conocimiento general y respuesta a preguntas (71/100 en mmlu en la misma suite).
- Seguimiento de instrucciones (20/20 en la suite de instrucciones).
- Contexto largo (8/8 en la suite de contexto largo; needle PASS a 32K tokens).
- Capacidades multimodales de imagen a texto: el pipeline es image-text-to-text y se incluyen los ficheros de preprocesado de imagen y vídeo, aunque el comando de servicio verificado por defecto es solo texto y requiere `--vision` para activar entradas de imagen.
- Decodificación especulativa integrada mediante MTP cuantizado a Q8_g64, sin necesidad de descargar un drafter separado.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el modo thinking y el contexto de 40K lo permiten.

## Casos de uso

- Servicio de chat en hardware AMD Strix Halo: el modelo cabe en 23,23 GiB de memoria GPU activa sobre 128 GiB unificados, por lo que puede ejecutarse en un mini-PC o portátil con APU Strix Halo sin GPU discreta, sirviendo conversaciones multi-turno con contexto de hasta 40.960 tokens.
- Asistente de código en local: con 93,38 tok/s en decodificación greedy con MTP y 80,36 tok/s a temperatura 1.0 en código, es viable para autocompletado, revisión de parches y generación de tests en un flujo de desarrollo individual.
- Procesamiento de documentos largos: la ventana de 32K verificada con needle PASS y una velocidad de prefill de 1.531 tok/s a 32K permiten resumir o extraer información de contratos, informes o expedientes extensos en una sola pasada.
- Atención al cliente automatizada: el modo concurrente `c=4` ofrece 125,67 tok/s agregados (31,9-37,4 tok/s por stream), suficiente para atender varias conversaciones simultáneas en una sola máquina.
- Análisis de imágenes en local: activando `--vision`, el modelo puede describir capturas, extraer texto de imágenes o responder preguntas sobre diagramas, útil en entornos con requisitos de privacidad donde no se quiere enviar datos a la nube.
- Evaluación de calidad y regresión de cuantizaciones: la suite `quality_suite.py` de 228 ítems y las métricas de divergencia KL permiten comparar recetas de cuantización antes de desplegar en producción.
- Prototipado de agentes con contexto largo: los 40K tokens y el modo thinking permiten mantener historiales de herramientas y resultados intermedios sin truncar.

## Benchmarks y rendimiento

Resultados medidos por el autor en AMD Strix Halo (gfx1151, 128 GiB) con `--context 40960 --parallel 4`:

| Métrica | Resultado verificado | Notas |
|---|---|---|
| Decodificación T=1.0, c=1 (código / chat) | 80,36 / 70,36 tok/s | 3 semillas (101, 202, 303), top_p=0.95, top_k=20, thinking=off; pico 93,34 / 73,02 tok/s |
| Decodificación greedy T=0 con MTP (código / chat) | 93,38 / 70,30 tok/s | `--mtp-drafts 5 --mtp-confidence 0.55`; paridad exacta de 0 bytes frente a `--no-drafts` (49,95 / 50,15 tok/s) |
| Decodificación concurrente c=4 agregada | 125,67 tok/s | 4 streams, 31,9-37,4 tok/s por stream |
| Prefill en frío pp2K / pp8K / 32K | 1.785 / 1.730 / 1.531 tok/s | TTFT de 1,14 s / 4,56 s / 20,44 s; needle PASS a 32K |
| Carga en frío / RAM GPU activa | 8,5 s / 29,06 GiB GTT | Carga zero-copy SIOQ0001; 24,64 GiB en reposo, 29,06 GiB pico con prefill_step=8192 |
| Suite de calidad de 228 ítems | 195/228 (85,5%) | T=0, thinking=off; +3 puntos sobre la versión anterior y +9 sobre Q6/Q4 |
| — gsm8k / mmlu / instrucciones / contexto largo | 96/100 / 71/100 / 20/20 / 8/8 | 100% en seguimiento de instrucciones y contexto largo |
| Divergencia KL y acuerdo Top-1 | 0,0000145 / 97,66% | Ámbito exacto lm_head, KL FP64 frente a BF16 sin cuantizar, V=248.320, 256 muestras; 45,16 dB SQNR, rel_l2=0,005519 |

No se han publicado resultados de benchmarks estándar (MMLU completo, HumanEval, GSM8K oficial) en la información disponible; los datos anteriores provienen de la suite interna del autor.

## Requisitos de hardware

- VRAM estimada: 23,23 GiB de memoria GPU activa (24,94 GB); 29,06 GiB de GTT en pico con prefill_step=8192; 24,64 GiB en reposo.
- GPU objetivo: AMD Strix Halo (gfx1151, RDNA 3.5) con 128 GiB de memoria unificada. El formato y los kernels están compilados específicamente para esta ISA.
- GPU discretas (A100, H100, RTX 4090): no soportadas por esta build; los kernels HIP están especializados para gfx1151 y el formato SIOQ0001 no es compatible con vLLM, llama.cpp ni TGI.
- Cabe en GPU de consumo: sí, en APUs Strix Halo; no se indica compatibilidad con GPUs de consumo discretas.
- Opciones de despliegue: exclusivamente TensorFold (rama sioq) compilado con Zig 0.17.0 y ROCm/HIP 7.1+; comando `tensorfold-native serve` con flags verificados.
- Latencia y throughput: TTFT de 1,14 s a 2K, 4,56 s a 8K y 20,44 s a 32K; decodificación de 70-93 tok/s en un stream y 125,67 tok/s agregados con 4 streams.
- Carga del modelo: 8,5 s por HIP y 0,86 s por Vulkan con `VK_EXT_external_memory_host`.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / hardware | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-SiOQ-7.3bpw-gfx115x | 35,9B totales (MoE) | 40.960 tokens | SIOQ0001, solo AMD gfx1151 | Apache 2.0 | Hugging Face, 30 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35,9B totales (MoE) | no disponible | safetensors, BF16, GPUs convencionales | Apache 2.0 | Hugging Face |
| Variante Q6/Q4 del mismo autor | 35,9B totales | 40.960 tokens | SIOQ, gfx1151 | Apache 2.0 | Referenciada en la model card (186/228 en la suite de calidad) |
| RadixArk/Qwen4-35B-A3B-Dflash2 | 35,9B (drafter especulativo) | no disponible | no disponible | no disponible | Hugging Face, drafter opcional no adjunto al servicio MTP por defecto |

No se dispone de datos de benchmarks comparables con otras cuantizaciones del mismo modelo base ni con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Hardware exclusivo: los kernels y el formato están compilados para gfx1151 (Strix Halo). No funciona en GPUs NVIDIA, en GPUs AMD discretas ni en otras arquitecturas sin recompilación y adaptación del formato.
- Ecosistema cerrado: requiere compilar TensorFold desde la rama sioq con Zig 0.17.0 y ROCm/HIP 7.1+; no es compatible con vLLM, llama.cpp, Ollama ni TGI, lo que limita la integración en infraestructura existente.
- Visión desactivada por defecto: el comando verificado sirve solo texto; para imágenes hay que pasar `--vision`, y no se documentan resultados de calidad multimodal.
- Idiomas no declarados: la model card no especifica la cobertura lingüística; no se puede asumir un rendimiento multilingüe sin evaluarlo.
- Riesgo de alucinación: inherente al modelo base; la suite interna reporta 71/100 en mmlu, lo que indica margen de error en conocimiento factual.
- Fidelidad de cuantización: aunque la KL en lm_head es muy baja (0,0000145), la cuantización Q4_g64 en expertos enrutados puede degradar tareas específicas; la suite de calidad reporta 85,5%, con 33 ítems fallidos de 228.
- Licencia Apache 2.0: permite uso comercial, pero el autor de la cuantización no ofrece garantías; conviene verificar la licencia y los términos del modelo base Qwen4-35B-A3B.
- Madurez: 30 descargas y 0 likes en el momento de la ficha; es un artefacto reciente (creado el 10 de diciembre de 2026) sin validación independiente.
- Dependencia de flags concretos: el rendimiento verificado depende de combinaciones específicas de variables de entorno (`TF_FLASHNEXT_HIP_DRAFT_VOCAB=auto`, `TF_HIP_IU8_WMMA=0`, `TF_POLICY=prefill_step=8192`); desviarse de ellas puede alterar throughput y estabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/unigilby/Qwen4-35B-A3B-SiOQ-7.3bpw-gfx115x
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio TensorFold (rama sioq): https://github.com/gilby/TensorFold/tree/sioq
- Drafter especulativo opcional DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
