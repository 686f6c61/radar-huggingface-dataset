# zenlm/zen7-35b-a3b-nvfp4-community

## Resumen

Zen 7 35B-A3B NVFP4 (variante vanilla) es una cuantizacion NVFP4 del modelo `zenlm/zen7-35b-a3b`, publicada por el usuario zenlm y cuantizada por Jason Perlow el 13 de diciembre de 2026. Se trata de una cuantizacion post-entrenamiento fiel al checkpoint original (revision `559c0f2e3e`, del 8 de diciembre de 2026), sin fine-tuning ni modificaciones de comportamiento. El objetivo es reducir la huella de memoria del modelo para permitir su despliegue en GPUs Blackwell con el camino rapido NVFP4 de vLLM.

El modelo sigue una arquitectura de mezcla de expertos (MoE) heredada de la familia Qwen4, con 40 capas principales y 256 expertos enrutados por capa, ademas de un experto compartido, atencion lineal, torre de vision y una cabeza MTP (multi-token prediction). Incluye tambien un mecanismo de recurrencia interno denominado "Zen 7 embedded loop" que aplica tres pasadas sobre las capas intermedias.

La relevancia de esta publicacion es doble: por un lado, demuestra un flujo de cuantizacion W4A4 real (pesos y activaciones en FP4 E2M1) verificado en vLLM con kernels FlashInferExperts; por otro, documenta de forma transparente sus limitaciones, en particular que el bucle de recurrencia no fue calibrado ni probado y que no existe evaluacion formal de precision frente a los pesos BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion lineal, experto compartido, torre de vision y cabeza MTP; bucle de recurrencia interno de tres pasadas |
| Parametros totales | no disponible (el autor advierte que el recuento de parametros no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens (segun el ejemplo de servicio con `--max-model-len 262144`) |
| Tipos de cuantizacion | NVFP4 W4A4 (FP4 E2M1, grupo 16, escalas de bloque FP8 E4M3, `weight_scale_2` FP32 por tensor, `input_scale` FP32 estatico) en expertos enrutados; FP8 E4M3 en tablas PLE; BF16/byte a byte en el resto |
| Idiomas soportados | no disponible (la calibracion incluyo texto multilingue, pero no se declara lista de idiomas) |
| Licencia | Apache-2.0 (igual que el modelo fuente) |
| Formato de pesos | safetensors (11 shards, 124.267 tensores, 46,86 GB) |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion post-entrenamiento, no un modelo entrenado desde cero. La arquitectura subyacente es un MoE con 40 capas principales y 256 expertos enrutados por capa, con proyecciones gate/up y down cuantizadas a NVFP4 verdadero (30.720 tensores de pesos de expertos). Se preservan intactos la atencion, la atencion lineal, el experto compartido, las normalizaciones, el embedding de tokens, la cabeza de salida, la torre de vision y la cabeza MTP con sus expertos fusionados en BF16. Las tablas de embedding n-gram por capa (PLE), de 19 GiB, se almacenan en FP8 E4M3 con una escala escalar FP32.

La cuantizacion se realizo con NVIDIA TensorRT Model Optimizer (ModelOpt) 0.49.0rc1.dev100, commit `56e8d564`, en modo post-training con calibracion `max`, capa por capa y descarga a disco. La calibracion uso 678 secuencias de hasta 2.048 tokens: 160 muestras de uso agentico de herramientas (Nemotron-SFT-Agentic-v2), 100 de ingenieria de software (Nemotron-SFT-SWE-v2) y 418 de codigo fuente, documentacion tecnica, diffs y texto multilingue. Se verifico que los 92.160 tensores de escala de experto contienen valores finitos y distintos de cero. La cuantizacion de KV-cache esta desactivada. El nombre y la forma de los tensores siguen el layout del checkpoint NVFP4 publicado de Qwen4-35B-A3B (`RadixArk/Qwen4-35B-A3B-NVFP4`), usado solo como referencia de formato.

## Capacidades

- Generacion de texto y razonamiento, con parsers de razonamiento (`qwen4`) compatibles con vLLM.
- Llamada a herramientas y function calling: el autor valido 3 de 3 llamadas con el parser `qwen4` y `--enable-auto-tool-choice`.
- Razonamiento agentico multi-paso, respaldado por muestras de calibracion de tipo agentic tool-use.
- Generacion de codigo e ingenieria de software, con calibracion especifica sobre muestras SWE y diffs.
- Capacidades multimodales presentes en la arquitectura (torre de vision), aunque el ejemplo de servicio las desactiva explicitamente (`--limit-mm-per-prompt '{"image":0,"video":0}'`).
- Cabeza MTP (multi-token prediction) preservada en BF16, potencialmente util para decodificacion especulativa, aunque no se documenta su uso en esta variante.
- Capacidades multilingues: la calibracion incluyo texto multilingue, pero no se declara soporte formal por idioma.
- Etiquetas think para modo de razonamiento, segun el parser `qwen4` empleado en el servicio.

## Casos de uso

- Despliegue de agentes con tool calling en produccion: el checkpoint incluye parser `qwen4` para tool-call y razonamiento, y fue validado con llamadas a herramientas, por lo que encaja en orquestadores que requieren function calling fiable.
- Asistencia de codigo en pipelines de CI/CD: la calibracion con muestras SWE y diffs sugiere buen comportamiento en tareas de parcheo y revision de codigo, integrable via API compatible con OpenAI.
- Analisis de repositorios con contexto largo: con 262.144 tokens de ventana y prefix caching activado, permite procesar arboles de codigo o documentacion extensa en una sola peticion.
- Servicio de chat multi-turno con razonamiento explicito: el parser de razonamiento separa el contenido de las etiquetas think de la respuesta final, util para interfaces que muestran el proceso de razonamiento.
- Procesamiento de documentacion tecnica multilingue: la calibracion incluyo texto multilingue y documentacion, adecuado para resumen y extraccion sobre corpus tecnicos.
- Evaluacion e investigacion de cuantizacion NVFP4: al ser una cuantizacion vanilla documentada con detalle (ModelOpt, calibracion, verificacion en vLLM), sirve como referencia para estudiar el impacto de W4A4 en modelos MoE.
- Inferencia en infraestructura Blackwell con requisitos de memoria ajustados: la huella de pesos en GPU es de 22,36 GiB, lo que permite servir el modelo en una sola GPU RTX PRO 6000 Blackwell.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no se ejecuto ninguna evaluacion formal de precision frente a los pesos BF16 y que el checkpoint debe considerarse "no benchmarkeado". Los unicos datos de rendimiento documentados son operativos: huella de pesos en GPU de 22,36 GiB, tiempo de carga de 59 segundos desde NVMe local, y validacion de 3 de 3 llamadas a herramientas.

## Requisitos de hardware

- VRAM estimada: 22,36 GiB de pesos en GPU segun la verificacion del autor; las tablas PLE (19 GiB) permanecen en memoria de host.
- Memoria de host: aproximadamente 20 GiB de RAM para las tablas PLE.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (SM120), unico hardware verificado. Se requiere una GPU Blackwell para el camino rapido NVFP4; no se ha probado en otras GPU.
- GPU de consumo: no disponible; no se documenta compatibilidad con RTX 4090 u otras GPU consumer.
- Despliegue: vLLM con soporte Qwen4 (imagen `vllm/vllm-openai:qwen4`, version `0.1.dev26393+gf247de72b`). Se documenta FlashInferExperts con `w=nvfp4, a=nvfp4` en las 40 capas de expertos, sin fallback a Marlin ni emulacion.
- Parametros de servicio sugeridos: `--max-model-len 262144`, `--gpu-memory-utilization 0.85`, `--max-num-seqs 24`, `--max-num-batched-tokens 16384`, `--enable-prefix-caching`, `--trust-remote-code`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zen 7 35B-A3B NVFP4 (este) | no disponible (35B-A3B en el nombre, sin verificar) | 262.144 | NVFP4 W4A4 + FP8 PLE | Apache-2.0 | Hugging Face, 0 descargas |
| zenlm/zen7-35b-a3b (fuente BF16) | no disponible | no disponible | BF16 | Apache-2.0 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-NVFP4 | no disponible | no disponible | NVFP4 | no disponible | Hugging Face (referencia de layout) |

No se dispone de datos de rendimiento comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El bucle de recurrencia interno (tres pasadas sobre capas intermedias, en `zen7_loop_weights.safetensors`) no fue calibrado ni probado: ModelOpt y vLLM solo ejecutan una pasada, y el comportamiento bajo el motor Hanzo con ejecucion en bucle no esta verificado.
- No existe evaluacion formal de precision frente a los pesos BF16; el checkpoint esta explicitamente sin benchmarkear.
- Verificado solo en una GPU NVIDIA RTX PRO 6000 Blackwell (SM120) con vLLM; no se ha probado en otro hardware ni en otros motores de inferencia.
- Requiere una build de vLLM con soporte Qwen4 y una GPU Blackwell para el camino rapido NVFP4; en otro hardware podria caer a emulacion o no funcionar.
- El recuento de parametros no esta verificado; no deben inferirse tamano ni VRAM a partir de la etiqueta del nombre.
- Las capacidades multimodales estan desactivadas en el ejemplo de servicio; su calidad tras la cuantizacion no esta evaluada.
- Riesgo de alucinacion y sesgos: no documentados por el autor, pero inherentes a un modelo de lenguaje sin evaluacion publicada.
- La licencia Apache-2.0 se hereda del modelo fuente; las licencias de los datasets de calibracion (CC-BY-4.0, Apache-2.0, MIT, BSD) se listan por subconjunto, pero no se incluye dato de calibracion alguno en el repositorio.
- Repositorio con 0 descargas y 0 likes: sin validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zenlm/zen7-35b-a3b-nvfp4-community
- Modelo fuente: https://huggingface.co/zenlm/zen7-35b-a3b
- Checkpoint de referencia de layout: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- NVIDIA TensorRT Model Optimizer (ModelOpt): no disponible como enlace en la informacion proporcionada
- vLLM: no disponible como enlace en la informacion proporcionada
- Paper, blog o demo: no disponible en la informacion proporcionada
