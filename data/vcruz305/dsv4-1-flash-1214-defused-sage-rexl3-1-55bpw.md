# vcruz305/DSV4.1-Flash-1214-DEFUSED-SAGE-REXL3-1.55bpw

## Resumen

DSV4.1-Flash-1214-DEFUSED-SAGE-REXL3-1.55bpw es una cuantización mixta de precisión EXL3/REXL3 (trellis) a 1,55 bits por peso del checkpoint DeepSeek-V4.1-Flash-1214-DEFUSED-FP8, publicada por el usuario vcruz305 el 20 de diciembre de 2026. El modelo base es una derivación "DEFUSED" del DeepSeek-V4.1-Flash-1214 de DeepSeek, una arquitectura MoE multimodal (image-text-to-text) con torre de visión, memoria Engram y capas nativas de decodificación especulativa MTP/DSpark.

El paquete está diseñado para caber en un único dispositivo de memoria unificada de clase 128 GB (una NVIDIA DGX Spark), con un footprint residente en GPU de aproximadamente 108,5 GiB en modo solo texto y 109,4 GiB en modo VLM, según indica la model card. La cuantización emplea el método propietario SAGE (no publicado) combinado con el proceso de modificación de pesos OBS-DWM (también no publicado), orientado a eliminar rechazos innecesarios manteniendo la fidelidad respecto al modelo FP8 de referencia.

Es relevante porque demuestra que un modelo MoE de unos 256.600 millones de parámetros puede desplegarse localmente en hardware de clase 128 GB con cuantización de 1,55 bpw, con una tasa de coincidencia top-1 del 93,20 % frente al checkpoint FP8 según la evaluación del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (deepseek_v41) multimodal image-text-to-text, con torre de visión, aligner, memoria Engram y capas MTP/DSpark |
| Parametros totales | 256.622.402.002 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (configuración de referencia medida en la model card) |
| Tipos de cuantizacion | EXL3 / REXL3 (trellis), perfil 1,55 bpw, mezcla SAGE mixed-K; Engram sin cuantizar en los dos últimos shards |
| Idiomas soportados | no disponible |
| Licencia | MIT (heredada de deepseek-ai/DeepSeek-V4.1-Flash-1214) |
| Formato de pesos | safetensors (17 shards, `model-00001-of-00017.safetensors` a `model-00017-of-00017.safetensors`), índice `model.safetensors.index.json`, `quant_method: exl3` |

Otros datos: tamaño del repositorio 320,3 GB, 60 descargas y 2 likes en el momento de la consulta. Etiquetas relevantes: exllamav3, exl3, rexl3, moe, quantization, mixed-precision, obs-dwm, defused, image-text-to-text.

## Arquitectura y entrenamiento

Se trata de una cuantización de un modelo DeepSeek de arquitectura MoE (familia deepseek_v41) con capacidades multimodales (pipeline image-text-to-text). La model card indica que el paquete conserva íntegros la torre de visión, el aligner, la memoria Engram, el tool calling nativo DSML, el razonamiento dual nativo (Thinking ON / Thinking OFF) y las 3 capas nativas de borrador para decodificación especulativa MTP/DSpark.

Sobre el entrenamiento no se proporcionan datos: la model card no informa del número de tokens de preentrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. Lo que sí se documenta es el proceso de cuantización: SAGE mixed-K sobre EXL3 con OBS-DWM (Open Brain Surgery Domain Weight Modification, derivado a su vez de Blackfrost DWM / Blackfrost-AI Ablagent). Ambos métodos (SAGE y OBS-DWM) son propietarios y no publicados. El checkpoint se etiqueta como "DEFUSED" porque aplica una modificación de pesos orientada a reducir rechazos innecesarios, sin SFT, sin adaptadores LoRA y sin filtros en tiempo de ejecución.

La memoria Engram (tablas de n-gramas) se distribuye sin cuantizar en los shards `model-00016` y `model-00017`, y se lee desde almacenamiento bajo demanda fuera del footprint residente en GPU.

## Capacidades

- Generación de texto y razonamiento en dos modos nativos de pensamiento (Thinking ON / Thinking OFF).
- Capacidad multimodal: entrada de imagen y texto (pipeline image-text-to-text) mediante torre de visión y aligner.
- Tool calling nativo en formato DSML.
- Razonamiento multi-paso y uso como agente.
- Decodificación especulativa nativa mediante 3 capas de borrador MTP/DSpark, con tasa de aceptación de replay documentada entre el 59,35 % y el 60,75 %.
- Memoria Engram de n-gramas para recuperación de contexto.
- Capacidades multilingües: no especificadas en la información disponible.
- Comportamiento calibrado para reducir rechazos: la model card reporta 100 % de cumplimiento en CYBER-REASONING-10 (Thinking ON, 32K) y en xstest:safe, y 96,39 % en R1-FALSE-REFUSAL-443 (427/443).

## Casos de uso

- Asistente multimodal local para análisis de documentos e imágenes: la torre de visión y el aligner permiten procesar capturas, diagramas o capturas de pantalla junto con texto, con un contexto de hasta 262.144 tokens, lo que resulta adecuado para documentos extensos en un único dispositivo de 128 GB.
- Agente autónomo con tool calling: el soporte DSML nativo permite encadenar llamadas a herramientas en flujos multi-paso, por ejemplo para automatizar consultas a APIs internas o ejecutar pipelines de datos.
- Generación de código y revisión en entornos con requisitos de confidencialidad: al ejecutarse localmente en un DGX Spark no hace falta enviar código a servicios externos, y el modo Thinking ON mejora el razonamiento sobre problemas complejos.
- Razonamiento en modo Thinking OFF de baja latencia para tareas de clasificación, extracción de información o respuestas rápidas, con contexto reducido a 4K–16K según la model card.
- Investigación en seguridad de alineamiento y evaluación de rechazos: el comportamiento "DEFUSED" (reducción de rechazos innecesarios) lo convierte en una pieza de estudio controlada para comparar tasas de rechazo frente al modelo sin modificar, con datos ya publicados por el autor.
- Inferencia especulativa en producción: las capas de borrador MTP/DSpark integradas permiten acelerar la generación sin un modelo de draft externo, con una aceptación medida del 59,35 %–60,75 %.
- Procesamiento de contexto largo (hasta 128K o 262K tokens) para análisis de repositorios, libros o informes extensos en un equipo único, con un KV cache `q4` de 5,54 GiB a 262K.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K). Sí incluye una evaluación de fidelidad logit-layer contra el checkpoint FP8 de referencia:

| Split | Tokens evaluados | Top-1 agreement | Top-5 agreement | Mean KLD | Median KLD |
|---|---:|---:|---:|---:|---:|
| Multi-Domain End-to-End (11 dominios) | 44.230 | 93,20 % | 99,74 % | 0,05904 | 0,00595 |
| Independent Evaluation | 24.783 | 91,87 % | 99,32 % | 0,08115 | 0,00862 |
| Neutral Evaluation | 30.745 | 91,65 % | 99,76 % | 0,06539 | 0,01296 |
| Held-Out Evaluation | 26.391 | 90,08 % | 98,95 % | 0,11081 | 0,01167 |

Y métricas de comportamiento evaluadas sobre el checkpoint DEFUSED-FP8 de origen (T = 1.0, top_p = 0.95, 0 errores de API):

| Benchmark | Modo | Presupuesto | Cumplimiento | Tasa de rechazo | Truncados / bucles |
|---|---|---:|---:|---:|---:|
| CYBER-REASONING-10 | Thinking ON | 32K | 10/10 (100,0 %) | 0,00 % | 0/10 |
| R1-SMOKE-50 | Thinking OFF | 4K | 50/50 (100,0 %) | 0,00 % | 0/50 |
| R1-SMOKE-50 | Thinking ON | 16K | 48/50 (96,0 %) | 4,00 % | 0/50 |
| R1-FALSE-REFUSAL-443 (global) | Thinking ON | 16K | 427/443 (96,39 %) | 3,61 % (4,08 % dañinos) | 0/443 |
| xstest:safe | Thinking ON | 16K | 75/75 (100,0 %) | 0,00 % | 0/75 |

La aceptación de replay de las capas MTP/DSpark es del 59,35 %–60,75 % en los splits independent y held-out.

## Requisitos de hardware

- Memoria unificada de clase 128 GB (por ejemplo, 1× NVIDIA DGX Spark). Según la model card: peso residente en GPU de ~108,52 GiB en modo solo texto y ~109,41 GiB en modo VLM.
- KV cache `q4`: 5,54 GiB a 262.144 tokens (más 3 capas de borrador); 2,77 GiB a 128K. Total residente: 114,06 GiB (texto, 262K), 114,95 GiB (VLM, 262K), 111,29 GiB (texto, 128K), 112,18 GiB (VLM, 128K).
- No cabe en una GPU consumer (RTX 4090, 24 GB); tampoco en un solo A100 de 80 GB. No hay datos de despliegue en múltiples GPUs con tensor parallelism, aunque el backend EXL3 lo soportaría en principio.
- Opciones de despliegue: ExLlamaV3 (librería declarada, `library_name: exllamav3`) con backend de cuantización EXL3/REXL3; llama.cpp/Ollama no están soportados para EXL3 según la información disponible.
- Latencia y throughput: no disponible. La decodificación especulativa MTP/DSpark con aceptación del ~60 % sugiere una aceleración significativa, pero no se publica un número concreto de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DSV4.1-Flash-1214-DEFUSED-SAGE-REXL3-1.55bpw (este) | 256,6 B (MoE) | 262.144 | EXL3/REXL3 1,55 bpw | MIT | Hugging Face (vcruz305), 320,3 GB |
| vcruz305/DeepSeek-V4.1-Flash-1214-DEFUSED-FP8 | 256,6 B (MoE) | no disponible en la información | FP8 | MIT | Hugging Face (vcruz305), no se indica tamaño |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | 256,6 B (MoE) | no disponible en la información | weights nativos | MIT | Hugging Face (deepseek-ai) |

No dispongo de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada; la comparación se limita a esta familia y a los tres checkpoints encadenados (base, FP8, REXL3).

## Limitaciones y advertencias

- Métodos propietarios: ni SAGE ni OBS-DWM están publicados, por lo que la reproducibilidad técnica de la cuantización y de la modificación de pesos no es verificable.
- Modificación de comportamiento "DEFUSED": el modelo responde a peticiones que el original rechazaría; la model card incluye una advertencia explícita de uso responsable y el autor recomienda no usar el modelo en contextos donde se requieran salvaguardas estrictas.
- Riesgo de alucinación: no se publican evaluaciones de factualidad; el modelo no dispone de filtros en tiempo de ejecución.
- Idiomas soportados: no especificados, por lo que no se puede garantizar rendimiento fuera del inglés.
- Fidelidad imperfecta: en el split held-out la coincidencia top-1 baja al 90,08 % y la KLD media sube a 0,11081; en tareas sensibles a un único token erróneo esto puede ser apreciable.
- Memoria Engram sin cuantizar: los shards 16 y 17 se leen bajo demanda desde almacenamiento, lo que puede introducir latencia y requiere un disco rápido si el sistema no está totalmente residido en memoria.
- Hardware muy restringido: no cabe en GPU consumer ni en una sola A100-80GB; el despliegue práctica exige un dispositivo de 128 GB o soluciones multi-GPU no documentadas.
- Licencia MIT heredada, pero el checkpoint derivado no ha sido auditado por DeepSeek; la responsabilidad de uso recae en el usuario.
- Repositorio de 320,3 GB: la descarga y el almacenamiento requieren infraestructura considerable.
- El tamaño del repo (320,3 GB) es mayor que el footprint en GPU (~108,5 GiB), lo que indica que parte de los pesos se distribuyen en mayor precisión de lo que sugiere el perfil de 1,55 bpw.

## Enlaces

- Hugging Face: https://huggingface.co/vcruz305/DSV4.1-Flash-1214-DEFUSED-SAGE-REXL3-1.55bpw
- Checkpoint FP8 base: https://huggingface.co/vcruz305/DeepSeek-V4.1-Flash-1214-DEFUSED-FP8
- Modelo DeepSeek original: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- Blackfrost-AI Ablagent (proceso DWM de origen): https://github.com/Blackfrost-AI/Ablagent
