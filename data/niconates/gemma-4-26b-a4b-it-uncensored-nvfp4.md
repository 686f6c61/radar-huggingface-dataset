# niconates/Gemma-4-26B-A4B-it-Uncensored-NVFP4

## Resumen

Gemma-4-26B-A4B-it-Uncensored-NVFP4 es una cuantizacion de 4 bits en formato NVFP4 del modelo TrevorJS/gemma-4-26B-A4B-it-uncensored, un derivado "abliterated" (con los mecanismos de rechazo eliminados) del Gemma 4 26B-A4B instruct de Google. El trabajo de cuantizacion y empaquetado lo firma el usuario niconates (bajo la marca AEON-7), y esta pensado especificamente para servir el modelo con vLLM sobre hardware Blackwell de NVIDIA, incluyendo el DGX Spark (GB10, arquitectura Grace-Blackwell, sm_121a).

El modelo es un transformer disperso de tipo mixture-of-experts (MoE) con 25.805.936.206 parametros totales y aproximadamente 4.000 millones de parametros activos por token (de ahi el sufijo A4B). Es multimodal (image-text-to-text), con ventana de contexto larga y soporte de razonamiento tipo thinking, tool calling y function calling. La cuantizacion NVFP4 reduce el repo a unos 16,5 GB, lo que permite ejecutarlo en equipos con memoria unificada limitada como el DGX Spark.

Su relevancia actual radica en el empaquetado de produccion: incluye una receta completa de vLLM con decodificacion especulativa DFlash, cache KV en FP8, prefix caching y chunked prefill, ademas de un contenedor Docker publicado. No obstante, el modelo tiene 0 descargas y 0 likes en el momento de redactar esta ficha, y su licencia Gemma impone restricciones de uso comercial que conviene revisar antes de adoptarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer disperso mixture-of-experts (MoE), multimodal (vision-language), con sliding-window attention |
| Parametros totales | 25.805.936.206 |
| Parametros activos | ~4B (sufijo A4B; valor exacto no disponible) |
| Longitud de contexto | 262.144 tokens (configurado en la receta de vLLM) |
| Tipos de cuantizacion | NVFP4 (4 bits nativo), pesos en compressed-tensors; cache KV FP8 opcional (no recomendado con DFlash) |
| Idiomas soportados | Ingles (en) |
| Licencia | Gemma |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE disperso de la familia Gemma 4, con atención de ventana deslizante (sliding-window attention) y dimensiones de cabeza heterogeneas, lo que obliga a usar el backend `triton_attn` para el cuerpo del modelo en vLLM. Incorpora una torre de vision (vision tower) que se mantiene en BF16 mediante una lista de ignorados en el `config.json` (`re:.*embed_vision.*`, `re:.*vision_tower.*`). La variante "uncensored" o "abliterated" procede del modelo de TrevorJS, que elimina los comportamientos de rechazo del Gemma 4 instruct original; no se dispone de detalles sobre el proceso exacto de abliteracion ni sobre el dataset empleado.

La cuantizacion se realizo con llmcompressor en formato NVFP4 (4 bits nativo de NVIDIA), disenada para GPUs Blackwell. La receta de despliegue anade decodificacion especulativa DFlash con un drafter separado (z-lab/gemma-4-26B-A4B-it-DFlash), con tamano de bloque entrenado de 16 tokens y `num_speculative_tokens=10` en la configuracion de produccion del autor. Tambien se habilitan chunked prefill, prefix caching y un parser de razonamiento `gemma4` que separa la salida de `enable_thinking` en el campo `reasoning_content`. No se han publicado datos sobre el numero de tokens de entrenamiento ni sobre la composicion del dataset.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles.
- Razonamiento con modo thinking (salida separada mediante el parser `gemma4`).
- Generacion de codigo y tareas de programacion (etiqueta `coding`).
- Vision-language: entrada de imagen y texto (pipeline image-text-to-text).
- Tool calling y function calling nativos (`--enable-auto-tool-choice`, `--tool-call-parser gemma4`).
- Flujos agenticos y razonamiento multi-paso (etiquetas `agentic`, `reasoning`).
- Contexto largo de hasta 262.144 tokens.
- Comportamiento sin rechazos (refusal-removed), lo que permite respuestas sobre temas que el modelo original declinaria.
- Compatibilidad con API OpenAI (`openai-api`, `openai-compatible`).
- Optimizado para decodificacion especulativa DFlash y despliegue en vLLM.

## Casos de uso

- Puerta de enlace agentica: la receta por defecto esta pensada para un chat de contexto completo grande junto con muchos subagentes de corta duracion, gracias a `--max-num-seqs 64` y prefix caching. Adecuado para orquestadores que lanzan tareas paralelas.
- Asistente de codigo en produccion: el soporte de tool calling y el parser `gemma4` permiten integrarlo en pipelines de CI/CD o en IDE mediante la API compatible con OpenAI.
- Procesamiento de documentos con imagenes: la torre de vision en BF16 permite extraer informacion de capturas, diagramas o formularios en flujos de digitalizacion.
- Analisis de repositorios o expedientes largos: con 262.144 tokens de contexto puede resumir o consultar colecciones extensas de texto en una sola pasada.
- Despliegue en el borde (edge): los 16,5 GB en NVFP4 y las etiquetas `dgx-spark`, `on-device` y `aarch64` lo hacen viable en estaciones Grace-Blackwell con memoria unificada.
- Generacion de contenido sin filtros: para investigacion sobre seguridad, red teaming o analisis de sesgos, donde se necesita un modelo que no rechace peticiones.
- Servicio de inferencia de baja latencia: la decodificacion especulativa DFlash con 10 tokens especulativos acelera la generacion en GPUs Blackwell.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: unos 16,5 GB solo para pesos; con cache KV, overhead de vLLM y margen de trabajo, el autor configura `--gpu-memory-utilization 0.65` sobre el DGX Spark (128 GB de memoria unificada).
- GPU recomendadas: NVIDIA Blackwell (sm_121a), en particular DGX Spark / GB10 Grace-Blackwell; el contenedor esta compilado desde fuente para esa arquitectura.
- GPU de consumo: no hay confirmacion de funcionamiento en RTX 4090 u otras arquitecturas no Blackwell, ya que NVFP4 y el contenedor estan orientados a sm_121a.
- Despliegue: vLLM 0.24.0 mediante la imagen `ghcr.io/aeon-7/aeon-vllm-ultimate:latest`; requiere `compressed-tensors`, backend `flashinfer_cutlass` para lineales, `cutlass` para MoE y `triton_attn` para atencion.
- Decodificacion especulativa: drafter `z-lab/gemma-4-26B-A4B-it-DFlash` con `attention_backend: flash_attn` y `num_speculative_tokens=10`.
- Latencia y throughput: no disponibles; el autor menciona que la flota de produccion usa n=10, pero no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-it-Uncensored-NVFP4 (este) | 25,8B totales / ~4B activos | 262.144 | NVFP4 | Gemma | Multimodal, abliterated, receta vLLM Blackwell |
| TrevorJS/gemma-4-26B-A4B-it-uncensored | 25,8B totales / ~4B activos | no disponible | BF16 (presumible) | Gemma | Modelo base sin cuantizar del que deriva este |
| Gemma 4 26B-A4B instruct (Google) | 25,8B totales / ~4B activos | no disponible | BF16 | Gemma | Version original con rechazos; referencia de calidad |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se garantiza calidad en castellano ni en otros idiomas.
- Al ser una variante abliterated, puede generar contenido danino, ofensivo o inexacto sin filtros; requiere moderacion externa en produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje, agravado por la ausencia de rechazos.
- La licencia Gemma impone condiciones de uso comercial y restricciones de redistribucion que deben revisarse.
- La cuantizacion NVFP4 puede degradar ligeramente la calidad frente al modelo en BF16; no se han publicado evaluaciones de la perdida.
- El despliegue esta fuertemente acoplado a un contenedor concreto y a hardware Blackwell sm_121a; no hay garantia de funcionamiento en otras GPUs o versiones de vLLM.
- No se debe activar `--kv-cache-dtype fp8` con DFlash, ya que el drafter no causal requiere KV en BF16.
- El modelo tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo dia (2026-12-11); no hay evidencia de validacion por la comunidad.
- El uso de `flex_attention` en el drafter provoca fallos en la imagen actual; solo `flash_attn` esta validado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/niconates/Gemma-4-26B-A4B-it-Uncensored-NVFP4
- Pesos y documentacion del autor (AEON-7): https://huggingface.co/AEON-7/Gemma-4-26B-A4B-it-Uncensored-NVFP4
- Modelo base: https://huggingface.co/TrevorJS/gemma-4-26B-A4B-it-uncensored
- Drafter DFlash: https://huggingface.co/z-lab/gemma-4-26B-A4B-it-DFlash
- Contenedor vLLM para DGX Spark: https://github.com/AEON-7/vllm-ultimate-dgx-spark
- Imagen Docker: ghcr.io/aeon-7/aeon-vllm-ultimate:latest
