# unreal36/Apex-Qwen4-35B-A3B

## Resumen

Apex-Qwen4-35B-A3B es un ajuste fino (post-entrenamiento completo en BF16) del modelo multimodal Qwen/Qwen4-35B-A3B, publicado por el usuario Karl (`unreal36`) bajo licencia Apache 2.0. El modelo base es un Mixture-of-Experts (MoE) de 35B parámetros totales con aproximadamente 3B activos por token, equipado con una torre de visión nativa (Qwen4VL) y capacidad de procesamiento image-text-to-text. El ajuste busca mejorar el razonamiento, la generación de código, el grounding de interfaces gráficas (GUI) y el comportamiento agéntico, además de reducir fugas de idiomas CJK y bucles de repetición.

El autor distribuye pesos en múltiples formatos y ecosistemas de hardware (BF16, MXFP8 y NVFP4 en formato `.basalt` para Blackwell, FP8, GGUF, MLX), junto con un borrador especulativo DFlash 2 re-alineado y un gemelo "Abliterated" con preservación de normas. La relevancia del modelo radica en que ofrece mejoras medibles sobre el modelo base en tareas de visión, matemáticas y ciencia, manteniendo el soporte de contexto largo (hasta 262K tokens según el autor) y un rendimiento de decodificación elevado en GPU de consumo como la RTX 5090.

Hay que señalar que el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y que el autor es un particular, no el equipo oficial de Qwen. Los datos de rendimiento proceden exclusivamente de la model card del autor, sin verificación independiente disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (vision-language) con torre de visión Qwen4VL nativa y borrador especulativo DFlash 2 |
| Parametros totales | 56.823.261.843 (según metadatos del Hub); el autor indica 35B totales / 3B activos |
| Parametros activos | ~3B (MoE) |
| Longitud de contexto | Hasta 262.144 tokens según el autor (2 × 262K en configuración dual-slot); NIAH verificado a 128K y 244K |
| Tipos de cuantizacion | BF16, MXFP8, NVFP4 (`.basalt`), FP8, GGUF, MLX |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers), `.basalt` (Blackwell MXFP8/NVFP4), GGUF, MLX |

## Arquitectura y entrenamiento

El modelo es un Mixture-of-Experts multimodal con torre de visión nativa Qwen4VL, diseñado para entrada image-text-to-text. El ajuste se realizó en BF16 completo sobre el modelo base Qwen/Qwen4-35B-A3B, con el objetivo declarado de mejorar grounding de GUI, razonamiento, código y comportamiento agéntico. El autor menciona el uso de "hyper-connection residual taps" en las capas 19, 23, 27, 31 y 35 para destilar el borrador especulativo DFlash 2 de 395M parámetros, entrenado sobre 2.160 rollouts on-policy de Apex, con una reducción de pérdida de validación del 23,0% (de 1,67788 a 1,29113).

Entre las innovaciones técnicas destacadas están el borrador especulativo DFlash 2 re-alineado (con tasas de aceptación del 77%–94% y hasta 776,9 tok/s en decodificación single-stream sobre RTX 5090 en MXFP8), el soporte de `reasoning_effort` escalable (`off`, `low`, `high`, `xhigh`), y la compatibilidad con formatos de cuantización de nueva generación para Blackwell (MXFP8 y NVFP4). No se detallan en la información disponible el número exacto de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo de esfuerzo de razonamiento configurable (`off`, `low`, `high`, `xhigh`) mediante etiquetas think.
- Generación de código y resolución de problemas de programación (HumanEval, MBPP+, LiveCodeBench en el harness del autor).
- Matemáticas avanzadas (AIME 2025, MATH-500) y ciencia de nivel doctoral (GPQA Diamond).
- Visión multimodal: grounding de interfaces gráficas (ScreenSpot), OCR de diapositivas y comprensión de hasta 4 imágenes simultáneas según las pruebas del autor.
- Soporte de tool calling / function calling, con pruebas de 35 herramientas en un mismo prompt.
- Comportamiento agéntico: computer-use, automatización de escritorio Windows y navegador (verificado con el agente Hermes `pcagent`).
- Contexto largo: 128K tokens verificados en NIAH y hasta 244.414 tokens en pruebas de estrés, con 0,0 GiB de spill a SSD.
- Capacidades multilingües limitadas al inglés (el autor reporta reducción de fugas CJK, pero el modelo no declara soporte multiidioma).

## Casos de uso

- Automatización de escritorio y agentes computer-use: el modelo puede interpretar capturas de pantalla y emitir coordenadas de grounding (por ejemplo, `bbox [672,805,875,890]` con precisión de 1/1000 en la prueba del autor), lo que permite controlar interfaces gráficas en tareas multi-paso sin intervención humana.
- Generación de código en producción: con soporte de tool calling y un 93,8% en HumanEval-80 en MXFP8 según el autor, puede integrarse en pipelines de CI/CD para autocompletar, revisar o reparar código, y en flujos agénticos que ejecutan comandos en terminal.
- Atención al cliente automatizada con contexto largo: su ventana de hasta 262K tokens permite gestionar conversaciones multi-turno con historial extenso y documentación adjunta sin truncar el contexto.
- Análisis de documentos y OCR: la torre de visión Qwen4VL permite extraer texto verbatim de diapositivas e imágenes (348 tok/s en la prueba del autor), útil para digitalización de archivos y extracción de datos estructurados.
- Razonamiento científico y matemático asistido: con un 79,80% en GPQA Diamond y 56,67% en AIME 2025 (BF16, según el autor), es adecuado para asistentes de investigación que requieran cadenas de razonamiento verificables con el modo `reasoning_effort` ajustable.
- Despliegue local en estaciones de trabajo con GPU de consumo: los formatos MXFP8 y NVFP4 `.basalt` permiten ejecutar el modelo en una RTX 5090 de 32 GB con 28,3 GiB de VRAM y 5,5 GiB de RAM DDR5, lo que habilita prototipado y agentes locales sin infraestructura de servidor.
- Evaluación de seguridad y robustez en agentes: el autor reporta pruebas de inyección de prompt y anti-sycophancy con 10/10 en un test de 35 herramientas, lo que lo hace candidato para validar esquemas de herramientas y políticas de TTL-LRU en entornos controlados.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (suite oficial sin contaminación, 2.009 tareas, BF16, seed=42):

| Benchmark | Tareas | Qwen4-35B-A3B (BF16) | Apex-Qwen4-35B-A3B (BF16) | Delta |
|---|---:|---:|---:|---:|
| ScreenSpot GUI Grounding (Vision) | 80 | 55,00% | 73,75% | +18,75% |
| AIME 2025 | 30 | 50,00% | 56,67% | +6,67% |
| GPQA Diamond | 198 | 74,24% | 79,80% | +5,56% |
| LiveCodeBench (`test6`, harness local) | 100 | 6,00% | 9,00% | +3,00% |
| MBPP+ | 378 | 76,72% | 78,57% | +1,85% |
| MATH-500 | 500 | 66,40% | 68,00% | +1,60% |
| MMLU-Pro | 294 | 79,25% | 79,93% | +0,68% |
| 128K Long-Context NIAH | 15 | 100,00% | 100,00% | 0,00% |
| IFEval | 250 | 43,20% | 42,40% | -0,80% |
| HumanEval+ | 164 | 90,85% | 89,63% | -1,22% |

El autor advierte que LiveCodeBench se evaluó con un harness local que solo califica problemas stdin/stdout (ítems 1–25) y no es directamente comparable con la tabla oficial. También reporta reducción de fugas CJK (de 9 a 3) y de bucles de repetición en MMLU-Pro (de 9 a 4).

Resultados locales en RTX 5090 (32 GB) con MXFP8 `.basalt`:

| Suite local | Stock MXFP8 | Apex MXFP8 | Delta / Velocidad |
|---|---:|---:|---|
| Zero-Contam 10 Showdown | 4/10 (40,0%) · 22,6 s | 7/10 (70,0%) · 19,3 s | +30,0% · 1,17× más rápido |
| HumanEval-80 | 70/80 (87,5%) | 75/80 (93,8%) | +6,3% |
| AI90-40 Execution Suite | 29/40 (72,5%) · 298,2 s | 31/40 (77,5%) · 172,4 s | +5,0% · 1,73× más rápido |
| HF-200 Combined | 172/200 (86,0%) · 343,8 s | 174/200 (87,0%) · 220,1 s | +1,0% · 1,56× más rápido |
| Full-Spectrum 40 | 38/40 · 123,0 s · 1 bucle | 37/40 · 55,7 s · 0 bucles | 2,21× más rápido |

Rendimiento del borrador DFlash 2 en RTX 5090 MXFP8: 776,9 tok/s en decodificación single-stream (aceptación del 92%, 6,1 tokens/ventana) y 730 tok/s combinados en dual-slot concurrente.

## Requisitos de hardware

- VRAM estimada: en BF16, el repositorio ocupa 290,8 GB, por lo que la inferencia completa requiere múltiples GPUs de alta capacidad; en MXFP8 `.basalt`, 48,1 GiB de pesos y 28,3 GiB de VRAM en uso real con 2 × 262K de contexto sobre RTX 5090.
- GPU recomendadas: NVIDIA RTX 5090 (32 GB, Blackwell) para MXFP8/NVFP4; GPUs Blackwell de centro de datos (B200, etc.) para MXFP8/NVFP4; A100/H100 para FP8 o BF16 en configuraciones multi-GPU.
- Cabe en GPU de consumo: sí, en RTX 5090 de 32 GB con cuantización MXFP8/NVFP4 y spill a SSD nulo según el autor; también en GPUs con 24 GB mediante GGUF o cuantizaciones más agresivas (no se detallan niveles concretos).
- Opciones de despliegue: transformers, vLLM (compatible con endpoints), llama.cpp (GGUF), MLX (Apple Silicon), y el runtime `.basalt` para Blackwell. El autor no detalla explícitamente Ollama ni TGI, aunque los formatos GGUF y compatibilidad con endpoints sugieren soporte.
- Latencia y throughput: hasta 776,9 tok/s single-stream en RTX 5090 MXFP8 con DFlash 2; 24K tok/s de prefill en contexto de 244K; escalado por `reasoning_effort` con latencias típicas de 0,07–0,11 s para consultas simples y 445–722 tok/s en tareas de código y matemáticas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Apex-Qwen4-35B-A3B | 35B totales / ~3B activos (MoE) | Hasta 262K | 73,75% ScreenSpot, 79,80% GPQA, 93,8% HumanEval-80 (MXFP8) | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos (MoE) | No disponible en la información | 55,00% ScreenSpot, 74,24% GPQA, 87,5% HumanEval-80 (MXFP8) | Apache 2.0 | Hugging Face (modelo base) |
| Apex-Qwen4-35B-A3B-Abliterated | 35B totales / ~3B activos (MoE) | No disponible | No disponible | Apache 2.0 | Hugging Face (gemelo del autor) |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada. La comparativa se limita al modelo base y al gemelo "Abliterated" del mismo autor.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al ser un ajuste sobre Qwen4, hereda los sesgos del modelo base, no evaluados por el autor.
- Riesgo de alucinación: no se han publicado tasas de alucinación; el autor reporta reducción de bucles de repetición (de 9 a 4 en MMLU-Pro), pero no métricas de factualidad.
- Limitaciones de contexto o idioma: el modelo solo declara inglés (`en`); aunque el autor reporta reducción de fugas CJK, no hay soporte multilingüe verificado. El contexto de 262K está declarado por el autor pero solo verificado en NIAH hasta 244K en pruebas propias.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin restricciones copyleft, pero el modelo base Qwen4-35B-A3B debe verificarse por separado (no se detalla su licencia en la información disponible).
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes, y el autor es un particular sin verificación independiente; todos los benchmarks son autoinformados y algunos usan harnesses locales no comparables con tablas oficiales (LiveCodeBench). El tamaño del repo (290,8 GB) y la dependencia de formatos propietarios `.basalt` para Blackwell pueden complicar el despliegue en infraestructura estándar. La discrepancia entre los 56,8B parámetros de los metadatos del Hub y los 35B declarados por el autor debe resolverse antes de planificar recursos.

## Enlaces

- Hugging Face: https://huggingface.co/unreal36/Apex-Qwen4-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Gemelo Abliterated: https://huggingface.co/unreal36/Apex-Qwen4-35B-A3B-Abliterated
- Resultados de benchmarks del autor: ./benchmarks/ (referenciado en la model card, no se proporciona URL directa)
- Imagen de benchmarks: ./Apex_Qwen4_35B_A3B_Benchmarks.png (referenciada en la model card, no se proporciona URL directa)
