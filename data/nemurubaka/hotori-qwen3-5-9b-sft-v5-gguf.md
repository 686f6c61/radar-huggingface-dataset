# nemurubaka/hotori-qwen3.5-9b-sft-v5-gguf

## Resumen

Hotori Qwen3.5-9B SFT-v5 (GGUF) es una exportación cuantizada del modelo afinado `nemurubaka/hotori-qwen3.5-9b-sft-v5`, fusionado sobre la base `Qwen/Qwen3.5-9B` y publicado en formato GGUF para su uso con llama.cpp. Lo desarrolla el usuario nemurubaka y está orientado a generación de código y conversación, con especial énfasis en coherencia en código largo (el autor menciona la arquitectura Gated DeltaNet de Qwen3.5 como factor relevante). El modelo cuenta con 9.197.093.888 parámetros totales y se distribuye bajo licencia Apache 2.0.

La relevancia práctica de esta publicación es que ofrece dos cuantizaciones listas para desplegar en GPU de consumo y de gama media: `Q8_0` (9,11 GiB, prácticamente sin pérdida) y `Q4_K_M` con imatrix (5,43 GiB), ambas con configuraciones de llama-server documentadas y métricas de rendimiento medidas en hardware NVIDIA concreto (Tesla T4 y L4). El autor reporta resultados del benchmark propio "Hotori Eval-50 R4" y de pruebas estándar como HumanEval, MultiPL-E C++, IFEval y GSM8K sobre el padre en bf16.

Se trata de un modelo de 9B parámetros con ventana de contexto utilizable al menos hasta 16.384 tokens según la configuración recomendada por el autor (`-c 16384`). No se documentan en la información disponible los idiomas soportados ni detalles del dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.5 (el autor menciona Gated DeltaNet); detalles completos no disponibles |
| Parametros totales | 9.197.093.888 |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | 16.384 tokens en la configuración recomendada por el autor; máximo nativo no disponible |
| Tipos de cuantizacion | Q8_0 (8,50 BPW) y Q4_K_M con imatrix (5,06 BPW) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning (SFT) de `Qwen/Qwen3.5-9B` fusionado en la base, es decir, se parte de los pesos de Qwen3.5-9B y se aplica un ajuste supervisado sobre ellos. La model card cita explícitamente la arquitectura Gated DeltaNet de Qwen3.5 como la razón por la que la cuantización Q8_0 "preserva la coherencia en código largo", lo que sugiere que el modelo base incorpora mecanismos de atención lineal o híbridos propios de esa familia. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset de SFT ni si hubo etapas de RLHF o DPO.

La innovación destacable de esta publicación es la ingeniería de cuantización: el autor proporciona Q4_K_M generada con imatrix (matriz de importancia) y Q8_0 casi sin pérdida, con comandos de llama-server listos para usar (`-ngl 99 -c 16384 -fa on --jinja --reasoning-format deepseek`). El flag `--reasoning-format deepseek` indica soporte de modo de razonamiento con etiquetas think en la salida. También se documentan pruebas específicas de generación de código largo (un "Hotori 3D Ray Tracer" de 160×90 en formato PPM, iteraciones R1–R4) para medir la estabilidad sintáctica en generaciones de más de 200 líneas.

## Capacidades

- Generación de texto conversacional multi-turno, con formato compatible con endpoints (`endpoints_compatible` en los tags).
- Generación de código: el autor reporta HumanEval 94,0% y MultiPL-E C++ 95,0% sobre el padre en bf16.
- Razonamiento matemático: GSM8K 70,3% reportado sobre el padre.
- Seguimiento de instrucciones: IFEval 75,0% reportado sobre el padre.
- Modo de razonamiento con etiquetas think, activable mediante `--reasoning-format deepseek` en llama-server.
- Generación de código largo y coherente (pruebas de 220–225 líneas sin errores de parseo en Q8_0).
- Soporte de plantilla Jinja (`--jinja`) para formateo de chat.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no documentado explícitamente en la información disponible.

## Casos de uso

- Asistencia de código en local sobre GPU de 8 GB: con Q4_K_M (5,43 GiB) el modelo cabe en una RTX 3060/4060 de 8 GB y permite autocompletado y edición de código sin conexión, con decodificación de ~30 tok/s según las mediciones en T4.
- Servidor de código en producción con GPU de 12–16 GB: Q8_0 en una L4 o RTX 4080 ofrece 2.950 tok/s de prompt processing (pp512) y ~28 tok/s de decodificación, adecuado para asistentes de código interactivos con baja latencia de prefill.
- Generación de programas completos de cientos de líneas: las pruebas del autor con el ray tracer (220–225 líneas sin errores de parseo en Q8_0) lo hacen apto para tareas de generación de archivos únicos o módulos pequeños donde la coherencia sintáctica a lo largo de la generación es crítica.
- Razonamiento matemático de nivel escolar y problemas de varios pasos: GSM8K 70,3% permite usarlo para tutores automáticos o resolución de ejercicios con explicación del razonamiento mediante etiquetas think.
- Evaluación e investigación de cuantizaciones: la publicación incluye dos cuantizaciones con métricas comparadas (VRAM, pp512, tg128, decodificación en código largo), lo que la convierte en un caso de estudio útil para medir el impacto de Q4_K_M frente a Q8_0 en tareas de código.
- Despliegue embebido o en estaciones de trabajo modestas: el formato GGUF con llama.cpp permite ejecutarlo en CPU o en GPU de gama baja, útil para prototipos y demos sin infraestructura cloud.
- Conversación general con contexto de 16K: suficiente para pegar varios archivos de código o documentación en el prompt y hacer preguntas sobre ellos en una sola sesión.

## Benchmarks y rendimiento

Resultados reportados por el autor sobre el padre en bf16 (no sobre las cuantizaciones GGUF):

| Benchmark | Hotori SFT-v5 (bf16) | Referencia indicada por el autor |
|---|---:|---|
| Hotori Eval-50 R4 | 60,0% (NL 80,0%) | No disponible |
| MultiPL-E C++ | 95,0% | +2,5 pp vs Base |
| IFEval | 75,0% | No disponible |
| GSM8K | 70,3% | No disponible |
| HumanEval | 94,0% | No disponible |

Rendimiento medido en GPU con llama.cpp b12864, CUDA 12.8, `-ngl 99 -fa 1`:

| Métrica | Q4_K_M (Tesla T4, 15 GB) | Q8_0 (NVIDIA L4, 24 GB) |
|---|---:|---:|
| VRAM (`-c 16384 -fa on`) | 5.821 MiB (~5,7 GiB) | 9.106 MiB (~8,9 GiB) |
| Prompt pp512 | 1.099,5 tok/s | 2.954,0 tok/s |
| Prompt pp2048 | 1.088,6 tok/s | 2.943,6 tok/s |
| Decode tg128 | 33,70 tok/s | 28,47 tok/s |
| Decode tg512 | 30,77 tok/s | 28,43 tok/s |
| Decode código largo (3K–5,7K tok) | 25,9–26,7 tok/s | 26,4–27,3 tok/s |
| Ray tracer 160×90 PPM (R1–R4) | 118–145 líneas, errores de parseo y `math::sqrt` alucinado | 220–225 líneas, cero errores de parseo |

## Requisitos de hardware

- VRAM estimada: ~5,7 GiB para Q4_K_M con contexto de 16K y flash attention; ~8,9 GiB para Q8_0 en las mismas condiciones (mediciones del autor).
- GPU recomendadas: Q8_0 en L4 (24 GB), RTX 4080/4090 (16–24 GB) o A100/H100 si se busca mayor throughput; Q4_K_M en Tesla T4 (15 GB) o RTX 3060/4060 de 8 GB.
- Cabe en GPU de consumo: sí, Q4_K_M en 8 GB y Q8_0 en 12–16 GB según el autor.
- Opciones de despliegue: llama.cpp (`llama-server` con `-ngl 99 -c 16384 -fa on --jinja --reasoning-format deepseek`), descarga directa desde Hugging Face con `-hf`. Otros runners (Ollama, vLLM, TGI) no están documentados en la información disponible; vLLM y TGI no soportan GGUF de forma nativa completa.
- Latencia y throughput: medidos por el autor; decodificación de ~28–34 tok/s y prefill de ~1.100 tok/s (T4) a ~2.950 tok/s (L4) en pp512/pp2048.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / licencia | Notas |
|---|---|---|---|---|
| Hotori Qwen3.5-9B SFT-v5 GGUF | 9,2B | 16K (config. recomendada) | GGUF, Apache 2.0 | HumanEval 94,0%, GSM8K 70,3% (bf16) |
| Qwen3.5-9B (base) | ~9B | No disponible | Safetensors, licencia de Qwen | Base del fine-tuning; MultiPL-E C++ 2,5 pp por debajo |
| Otras variantes GGUF de Qwen3.5-9B | ~9B | Depende del export | GGUF, licencia de Qwen | No disponible en la información proporcionada |
| Modelos de código de ~7–9B (p. ej. familias Qwen-Coder) | 7–9B | 32K–128K típicamente | Safetensors/GGUF | No disponible en la información proporcionada; no se aportan cifras comparables |

## Limitaciones y advertencias

- La model card solo publica benchmarks del padre en bf16; no hay mediciones de HumanEval/GSM8K/IFEval para las cuantizaciones GGUF, por lo que el impacto real de Q4_K_M en calidad no está cuantificado más allá de la prueba cualitativa del ray tracer.
- La prueba de código largo muestra degradación clara en Q4_K_M (118–145 líneas con errores de parseo y alucinación de `math::sqrt`), lo que desaconseja esa cuantización para generación de archivos largos.
- El benchmark "Hotori Eval-50 R4" es propio del autor y no es un estándar reproducible externamente; sus cifras no son comparables con otros modelos.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinación.
- Riesgo de alucinación en APIs y símbolos de lenguajes: el propio autor reporta la invención de `math::sqrt` en Q4_K_M.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de Qwen3.5-9B conviene revisar la licencia del modelo base por si impone condiciones adicionales.
- El contexto máximo nativo no está documentado; la configuración probada es de 16.384 tokens, y superarla puede degradar la calidad.
- El repositorio tiene 0 likes y ~984 descargas, con fecha de creación muy reciente; no hay validación comunitaria independiente.
- No se documenta soporte de tool calling ni de agentes multi-paso, lo que limita su uso en pipelines agénticos sin verificación previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nemurubaka/hotori-qwen3.5-9b-sft-v5-gguf
- Modelo padre (safetensors): https://huggingface.co/nemurubaka/hotori-qwen3.5-9b-sft-v5
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- llama.cpp (repositorio): https://github.com/ggml-org/llama.cpp
