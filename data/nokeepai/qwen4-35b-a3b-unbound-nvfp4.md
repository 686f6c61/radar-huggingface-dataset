# nokeepai/Qwen4-35B-A3B-Unbound-NVFP4

## Resumen

Qwen4-35B-A3B-Unbound-NVFP4 es una cuantización en formato NVFP4 (FP4 de 4 bits con escalas por bloque) del modelo Qwen4-35B-A3B-Unbound v1.4, un ajuste "abliterated" y sin censura del Qwen4-35B-A3B de Alibaba. Lo publica nokeep labs (usuario nokeepai) bajo licencia Apache 2.0 y está pensado específicamente para servir el modelo en vLLM sobre GPUs Blackwell de NVIDIA, aprovechando las instrucciones de cuantización FP4 nativas de esa arquitectura.

El modelo base es un transformer de tipo MoE (mezcla de expertos) con 35B parámetros totales y aproximadamente 3B activos por token, según indica el propio nombre del checkpoint. La model card no detalla el número exacto de expertos ni la composición del dataset de entrenamiento. El pipeline declarado es image-text-to-text, lo que sugiere capacidades multimodales de entrada (imagen y texto), aunque el autor no ha publicado benchmarks de visión en esta build.

La relevancia de esta ficha concreta es operativa: se trata de un artefacto de despliegue de 46,88 GB en disco que reduce el peso respecto al BF16 y permite ejecutar un MoE de 35B en una sola GPU Blackwell (B200 en las pruebas del autor), con soporte de tool calling y parser de razonamiento integrado en vLLM. El autor reporta 198/218 puntos en Tool-Eval-Bench 3.2.0 sobre esta build NVFP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tag `qwen4_moe`), cuantizado con NVIDIA ModelOpt en NVFP4 |
| Parametros totales | 35B (según nombre del checkpoint; recuento no verificado por el autor) |
| Parametros activos | aproximadamente 3B por token (según nombre del checkpoint) |
| Longitud de contexto | 65.536 tokens en la configuración de ejemplo del autor (`--max-model-len 65536`); máximo nativo no disponible |
| Tipos de cuantizacion | NVFP4 (FP4 con grupos de 16 en pesos de expertos enrutados) + tablas PLE en FP8; existen variantes BF16, FP8, GGUF y MLX 4/6/8 bits del mismo modelo base |
| Idiomas soportados | no disponible (el tag `multilingual` figura en la model card, sin listado concreto) |
| Licencia | Apache 2.0 (con término de atribución para uso alojado recogido en NOTICE) |
| Formato de pesos | safetensors en layout ModelOpt, 11 shards, 124.267 tensores verificados |

## Arquitectura y entrenamiento

El checkpoint es una cuantización, no un entrenamiento nuevo. El modelo base Qwen4-35B-A3B-Unbound v1.4 parte del Qwen4-35B-A3B original y aplica un proceso de "abliteration" (eliminación de direcciones de rechazo en el espacio de activaciones) para retirar las negativas de seguridad, además de correcciones descritas por el autor: menos respuestas en idioma incorrecto, tool calls más estables y margen para responder después del bloque de razonamiento. La model card no especifica el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo original.

La innovación técnica de esta build es la cuantización NVFP4 mediante ModelOpt: los pesos de los expertos enrutados usan FP4 empaquetado con grupos de 16 y escalas, mientras que las tablas PLE se mantienen en FP8 de referencia. El autor verificó el orden de empaquetado y las escalas contra la referencia RadixArk/Qwen4-35B-A3B-NVFP4, comprobando formas y dtypes de los 124.267 tensores. El despliegue está validado en vLLM con `--trust-remote-code`, parser de tool calls `qwen3_coder` y parser de razonamiento `qwen4`. No se han publicado pruebas de decodificación especulativa ni de visión sobre esta build.

## Capacidades

- Generación de texto y razonamiento con modo "thinking" configurable mediante `reasoning_effort` (valores low y superiores en la API de vLLM).
- Tool calling y function calling, con parser dedicado (`qwen3_coder`) y soporte de `--enable-auto-tool-choice`.
- Escritura creativa y roleplay, orientación explícita del ajuste "unbound".
- Generación de código y tareas de programación (tag `coding`).
- Capacidades multilingües declaradas por tag, sin listado de idiomas.
- Entrada multimodal imagen-texto según el pipeline declarado, aunque el autor no ha publicado benchmarks de visión en esta build.
- Razonamiento multi-paso y uso como agente, gracias al modo de razonamiento y al soporte de herramientas.
- Sin censura: el modelo puede responder a solicitudes dañinas, según advierte el propio autor.

## Casos de uso

- Asistente de código en producción: el soporte de tool calling con parser `qwen3_coder` y el modo de razonamiento permiten integrarlo en pipelines de CI/CD o en IDE como agente que consulta repositorios, ejecuta tests y propone parches, con 65.536 tokens de contexto para manejar archivos grandes.
- Automatización de agentes multi-paso: la combinación de razonamiento configurable y function calling encaja en orquestadores tipo LangGraph o similares, donde el modelo decide qué herramienta invocar y encadena varias llamadas antes de responder.
- Roleplay y escritura creativa sin restricciones: el ajuste abliterated y la ausencia de negativas lo hacen adecuado para narrativa interactiva, juegos de rol y generación de ficción adulta, siempre con moderación externa si el producto es público.
- Atención al cliente con contexto largo: los 65.536 tokens permiten mantener historiales de conversación extensos y documentación de producto en el mismo prompt, con prefix caching activado para reducir latencia en turnos repetidos.
- Procesamiento de documentos con imagen: el pipeline image-text-to-text permite extraer y razonar sobre capturas, formularios o diagramas, aunque el autor no ha validado esta capacidad en la build NVFP4.
- Inferencia de bajo coste en una sola GPU Blackwell: al ocupar 46,88 GB de pesos, un B200 o una RTX 5090 con suficiente VRAM pueden servir el modelo con `--max-num-seqs 16` y `--gpu-memory-utilization 0.90`, reduciendo el coste frente a un despliegue BF16 multi-GPU.
- Investigación sobre alineación y seguridad: al ser un modelo sin censura y con licencia permisiva, sirve para estudiar comportamientos de rechazo, jailbreaks y evaluación de salvaguardas.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| Tool-Eval-Bench 3.2.0 (NVFP4) | 198/218 puntos (score redondeado 91) | 109 escenarios simulados, hard mode, seed 42, cuatro escenarios concurrentes, una B200 |
| Tool-Eval-Bench (BF16, v1.4) | 91,7% | Tres ejecuciones emparejadas sobre el checkpoint BF16 de referencia |
| Tool-Eval-Bench (BF16, v1.3) | 87,0% | Tres ejecuciones emparejadas |
| MMLU (BF16, v1.4) | 244/300 respuestas correctas | Sobre el checkpoint BF16 de referencia |
| MMLU (BF16, v1.3) | 233/300 respuestas correctas | Sobre el checkpoint BF16 de referencia |

No se han publicado resultados de HumanEval, GSM8K ni benchmarks de visión en la información disponible. El autor indica que no se evaluó decodificación especulativa ni visión en esta build.

## Requisitos de hardware

- Pesos en disco: 46,88 GB (11 shards). El repositorio completo ocupa 146,0 GB.
- VRAM estimada: los 46,88 GB de pesos más memoria para contexto, buffers temporales y peticiones concurrentes. Con 65.536 tokens de contexto y 16 secuencias simultáneas, el autor configura `--gpu-memory-utilization 0.90`, lo que en la práctica exige una GPU de 80 GB o superior.
- GPU validadas: una NVIDIA B200 en las pruebas del autor. Al ser NVFP4, requiere arquitectura Blackwell (B200, RTX 5090, GB200) para aprovechar las instrucciones FP4; en GPUs anteriores el formato no es nativo.
- GPU de consumo: una RTX 5090 (32 GB) no cabe con los pesos completos a contexto largo; sería necesario reducir contexto, número de secuencias o recurrir a las variantes GGUF o MLX del modelo base.
- Despliegue: vLLM con `--trust-remote-code`, `--enable-prefix-caching`, `--enable-auto-tool-choice`, `--tool-call-parser qwen3_coder` y `--reasoning-parser qwen4`. SGLang figura en los tags, sin comando documentado. Para otras plataformas existen GGUF, FP8 y MLX del mismo modelo base.
- Latencia y throughput: no disponibles. El autor no publica métricas de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound-NVFP4 (este) | 35B totales, ~3B activos | 65.536 en config de ejemplo | NVFP4 + FP8 PLE | Apache 2.0 | Hugging Face, vLLM en Blackwell |
| nokeepai/Qwen4-35B-A3B-Unbound (BF16) | 35B totales, ~3B activos | no disponible | BF16 | Apache 2.0 | Hugging Face |
| nokeepai/Qwen4-35B-A3B-Unbound-FP8 | 35B totales, ~3B activos | no disponible | FP8 | Apache 2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B totales, ~3B activos | no disponible | NVFP4 | no disponible | Hugging Face (referencia de verificación) |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, salvo el BF16 del mismo autor, cuyos resultados se recogen en la sección anterior.

## Limitaciones y advertencias

- El modelo está explícitamente sin censura y puede responder a solicitudes dañinas. El autor recomienda moderación independiente y aprobación humana para acciones con efectos externos.
- Riesgo de alucinación no cuantificado: no hay benchmarks de veracidad publicados.
- La cuantización NVFP4 puede degradar ligeramente la calidad frente al BF16; el autor solo compara Tool-Eval-Bench y MMLU entre versiones BF16, no entre BF16 y NVFP4.
- Requiere `--trust-remote-code` por el tokenizer personalizado; conviene revisar ese código antes de usarlo en producción.
- Solo validado en vLLM sobre Blackwell. En GPUs no Blackwell el formato NVFP4 no se aprovecha de forma nativa.
- Contexto máximo nativo no documentado; 65.536 es la configuración del ejemplo, no necesariamente el límite del modelo.
- Idiomas soportados no listados; el tag `multilingual` no concreta cobertura.
- Licencia Apache 2.0 con término adicional de atribución para uso alojado recogido en NOTICE; revisar antes de ofrecer el modelo como servicio.
- Capacidad de visión declarada por pipeline pero no validada en esta build.
- El recuento de parámetros (35B totales, 3B activos) proviene del nombre del checkpoint y no está verificado por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-NVFP4
- Modelo base BF16: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Sección "What unbound fixes": https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound#what-unbound-fixes
- Sección "What's new in 1.4": https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound#whats-new-in-14
- Informe de benchmarks: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound/blob/v1.4/docs/BENCHMARKS.md
- Changelog: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound/blob/v1.4/docs/CHANGELOG.md
- Guía de actualización: docs/UPGRADE.md (dentro del repositorio)
- Lista SHA-256: SHA256SUMS.txt (dentro del repositorio)
- Referencia NVFP4 de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Variante GGUF: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-GGUF
- Variante FP8: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-FP8
- Variantes MLX 4/6/8 bits: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-4bit, https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-6bit, https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-MLX-8bit
- Variantes Basalt, Strata y LoRA: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Basalt, https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-Strata, https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound-LoRA
- Página del autor: https://nokeep.ai/labs/models/qwen4-unbound/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
