# pribeiro99/NemoChonk-Nano-95B-A7B-Preview-NVFP4-Thor

## Resumen

NemoChonk-Nano-95B-A7B-Preview-NVFP4-Thor es un paquete de despliegue y cuantizacion del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview, publicado por el usuario pribeiro99. Se trata de un transformer de arquitectura MoE (mixture of experts) con aproximadamente 95,2 mil millones de parametros totales y 6,7 mil millones activos por token, cuantizado en NVFP4 (pesos de expertos enrutados en FP4 con escalas de bloque E4M3 y multiplicadores FP32) y orientado a su ejecucion en NVIDIA Jetson Thor (SM110).

El paquete no introduce cambios en los pesos respecto al repack NVFP4 de sojufx: los pesos son identicos byte a byte. Lo que anade es una receta de servicio para Jetson Thor, sumas de verificacion (SHA256SUMS, VERIFICATION.md) y una comparativa emparejada frente a una variante abliterada. Conserva el tronco en BF16, los componentes de vision y una cabeza de prediccion multi-token (MTP) de tres tokens.

Es relevante porque documenta de forma reproducible el rendimiento real de un MoE de ~95B en hardware de borde (Jetson Thor) con cuantizacion NVFP4, incluyendo tasas de decodificacion, latencia de primer token, prefill y consumo de memoria unificada, datos poco frecuentes para modelos de este tamano en plataformas embebidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts) con tronco BF16, componentes de vision y cabeza MTP de 3 tokens |
| Parametros totales | ~95,2 mil millones |
| Parametros activos | ~6,7 mil millones |
| Longitud de contexto | 65.536 tokens (configuracion usada en las mediciones; no se especifica el maximo nativo) |
| Tipos de cuantizacion | NVFP4 en pesos de expertos enrutados (escalas de bloque E4M3, multiplicadores FP32); tronco y cabeza en BF16; activaciones BF16 |
| Idiomas soportados | no disponible |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta "other" en Hugging Face) |
| Formato de pesos | Checkpoint consolidado en cuatro shards con pesos NVFP4; safetensors no confirmado explicitamente, no disponible |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo MoE desarrollado por Mistral AI en colaboracion con NVIDIA, con ~95,2B parametros totales y ~6,7B activos. El paquete de pribeiro99 no reentrena ni reconvierte pesos: parte del repack NVFP4 de sojufx y mantiene el tronco en BF16, los modulos de vision y una cabeza de prediccion multi-token (MTP) de tres tokens, que permite decodificacion especulativa integrada. Los pesos de los expertos enrutados estan en NVFP4 con escalas de bloque E4M3 y multiplicadores FP32.

La adaptacion a Jetson Thor (SM110) emplea librerias nativas de CUDA 13.0, kernels Marlin W4A16 para expertos con squared-ReLU con clamping, y rutas Triton de atencion dispersa e indexador FP8. El despliegue se apoya en un fork de vLLM de Mistral y en la receta de sojufx para DGX Spark, adaptada a Thor. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, composicion ni si hubo RLHF o DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto autoregresiva con modo de razonamiento (reasoning) configurable, incluido un ajuste de "low reasoning effort" usado en las pruebas.
- Prediccion multi-token (MTP) de tres tokens para acelerar la decodificacion.
- Componentes de vision conservados en el checkpoint (el modelo base incluye vision; no se detalla el alcance multimodal en la informacion disponible).
- Endpoint compatible con OpenAI (`/v1/chat/completions`) mediante el servidor vLLM incluido, con identificador de modelo `mistral5-nano-nvfp4`.
- Soporte de contexto largo: se han medido ejecuciones con 65.536 tokens de contexto y prefills de ~32K tokens.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling y uso como agente: no confirmado explicitamente en la model card; no disponible.

## Casos de uso

- Inferencia en el borde con Jetson Thor: el paquete incluye receta de servicio (setup.sh, start-mistral.sh, release.sh) para desplegar un MoE de ~95B en una unica maquina aarch64 con memoria unificada (~95 GiB de pico), util para robots, vehiculos o equipos de campo sin acceso a nube.
- Servicio de chat compatible con OpenAI: el endpoint `/v1/chat/completions` permite integrar el modelo en aplicaciones existentes sin adaptar el cliente, usando el identificador `mistral5-nano-nvfp4`.
- Procesamiento de documentos largos: con 65.536 tokens de contexto y un throughput de prefill medido de ~1.320 tokens/s a ~32K, es adecuado para resumir o analizar documentos extensos en local.
- Razonamiento con presupuesto de tokens controlado: el modo de razonamiento configurable (low reasoning effort) y los limites de presupuesto permiten equilibrar profundidad de razonamiento y latencia en tareas de analisis.
- Despliegue multiusuario de baja concurrencia: con cuatro clientes concurrentes se midieron ~45 tokens/s agregados en decodificacion corta y ~71 tokens/s en decodificacion larga, suficiente para un equipo pequeno en entorno de laboratorio o industrial.
- Evaluacion comparativa de variantes: el paquete incluye una comparativa emparejada con la variante abliterada (mismo harness, misma semilla 20261218), util para decidir que checkpoint usar en produccion.
- Verificacion de integridad en produccion: SHA256SUMS y VERIFICATION.md permiten auditar los shards antes de desplegar en entornos con requisitos de trazabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Si se incluyen mediciones emparejadas de velocidad y recursos en Jetson Thor (SM110, MTP de 3 tokens, 4 secuencias activas, contexto de 65.536 tokens, tronco y cabeza BF16, expertos NVFP4):

| Metrica | Base NVFP4 | Abliterated NVFP4 |
|---|---:|---:|
| Decodificacion corta, tokens/s, media (rango) | 15,23 (14,35-15,90) | 14,59 (14,37-14,93) |
| Primer token, segundos, media (rango) | 0,819 (0,802-0,848) | 0,902 (0,817-1,067) |
| Prefill ~32K, tokens/s | 1.320 | 1.213 |
| Decodificacion corta con 4 clientes, tokens/s agregados | 45,35 | 45,42 |
| Decodificacion larga, un stream, tokens/s | 31,06 | 31,23 |
| Tokens visibles de respuesta larga, un stream | 3.826 | 3.988 |
| Fase de respuesta larga, tokens/s | 37,99 | 38,99 |
| Decodificacion larga con 4 clientes, tokens/s agregados | 71,49 | 74,97 |
| Tokens de finalizacion largos, un stream | 27.996 | 17.477 |
| Tokens de razonamiento largos, un stream | 24.167 | 13.486 |
| Memoria de sistema pico, GiB | 95,3 | 94,1 |
| Arranque en frio hasta health HTTP, segundos | 150,8 | 149,6 |

Notas de las mediciones: las siete peticiones cortas por build agotaron su presupuesto durante el razonamiento, por lo que las tasas cortas describen el inicio de la generacion. En el test largo con dos peticiones concurrentes de la variante abliterada, ambas alcanzaron el limite (una respuesta parcial y otra vacia). El muestreo uso low reasoning effort, temperatura 1,0, top-p 1,0 y min-p 0,005. Son observaciones de una sola maquina sin estimacion de incertidumbre por semillas repetidas.

## Requisitos de hardware

- VRAM/memoria: el pico de memoria de sistema medido en Jetson Thor es de ~95,3 GiB (memoria unificada CPU-GPU). El repo ocupa 66,2 GB en disco.
- GPU objetivo: NVIDIA Jetson Thor (SM110) con CUDA 13.0; la receta usa kernels Marlin W4A16, Triton de atencion dispersa e indexador FP8.
- Compatibilidad con consumer GPU: no disponible; el paquete esta orientado a Jetson Thor y no se documenta ejecucion en RTX 4090 u otras GPUs de consumo.
- Opciones de despliegue: fork de vLLM de Mistral (revision fijada 16916ca8) con la receta de sojufx adaptada a Thor; servidor OpenAI-compatible en `http://127.0.0.1:18003`. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: primer token ~0,819 s (media); decodificacion corta ~15,23 tokens/s (un stream) y ~45,35 tokens/s agregados con 4 clientes; decodificacion larga ~31,06 tokens/s (un stream) y ~71,49 tokens/s agregados con 4 clientes; prefill ~1.320 tokens/s a ~32K; arranque en frio ~150,8 s hasta health HTTP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-NVFP4-Thor (este) | ~95,2B totales / ~6,7B activos | 65.536 (configuracion medida) | ~15,23 tokens/s corto y ~31,06 tokens/s largo en Jetson Thor (un stream) | mistral-5-ecosystem-open-weight-license | Hugging Face (0 descargas, 0 likes en la fecha de la ficha) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base, revision 734979ee) | ~95,2B totales / ~6,7B activos | no disponible | no disponible | mistral-5-ecosystem-open-weight-license | Hugging Face |
| sojufx/NemoChonk-Nano-95B-A7B-Preview-NVFP4 (revision 5d2bd225) | ~95,2B totales / ~6,7B activos | no disponible | no disponible | no disponible | Hugging Face |
| mrfakename/NemoChonk-Nano-95B-A7B-Preview-abliterated (revision 99cf6624) | ~95,2B totales / ~6,7B activos | no disponible | ~14,59 tokens/s corto y ~31,23 tokens/s largo en Jetson Thor (un stream) | no disponible | Hugging Face |

Los pesos de este paquete son identicos byte a byte a los del repack de sojufx; la diferencia frente a la variante abliterada es la ausencia de ablacion direccional, con un rendimiento muy similar en las mediciones emparejadas.

## Limitaciones y advertencias

- Licencia: mistral-5-ecosystem-open-weight-license (etiqueta "other"); es necesario revisar LICENSE.md antes de cualquier uso comercial, ya que las condiciones no se detallan en la informacion disponible.
- Riesgo de alucinacion: no se han publicado evaluaciones de calidad (MMLU, HumanEval, GSM8K) que permitan estimar la tasa de alucinacion; en las pruebas cortas todas las peticiones agotaron el presupuesto durante el razonamiento, lo que indica tendencia a razonamientos extensos.
- Contexto: la ventana medida es de 65.536 tokens; no se especifica el maximo nativo del modelo base.
- Idiomas: no se dispone de lista de idiomas soportados.
- Hardware: el paquete esta pensado para Jetson Thor (SM110) con CUDA 13.0; no hay evidencia de funcionamiento en GPUs consumer ni en otras arquitecturas.
- Estabilidad en concurrencia: en el test largo con dos peticiones concurrentes de la variante abliterada, ambas alcanzaron el limite (una parcial, una vacia); conviene validar el comportamiento en carga real.
- Mediciones: son observaciones de una sola maquina, sin repeticion con semillas distintas ni estimacion de incertidumbre; el arranque en frio ronda los 150 s.
- Reputacion del paquete: 0 descargas y 0 likes en la fecha de creacion; es un paquete reciente y poco validado por la comunidad.
- Memoria: el pico de ~95 GiB de memoria unificada exige hardware con esa capacidad; no cabe en configuraciones con menos memoria.
- No se documenta soporte explicito de tool calling ni de agentes multi-paso.

## Enlaces

- Hugging Face (este paquete): https://huggingface.co/pribeiro99/NemoChonk-Nano-95B-A7B-Preview-NVFP4-Thor
- Modelo base (revision 734979ee): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview/tree/734979ee6f2e51b194a223139ce58b00f7a6dde2
- Repack NVFP4 de sojufx (revision 5d2bd225): https://huggingface.co/sojufx/NemoChonk-Nano-95B-A7B-Preview-NVFP4/tree/5d2bd225d8166ca954b4a6f949d3394c51673505
- Variante abliterada de mrfakename (revision 99cf6624): https://huggingface.co/mrfakename/NemoChonk-Nano-95B-A7B-Preview-abliterated/tree/99cf6624f70d7085c56a8a0f158afa0d65678c23
- Fork de vLLM de Mistral (revision 16916ca8): https://github.com/mistral/Mistral5-NemoChonk-Preview/tree/16916ca8d880553d3fa46e40715654c1b6d2f2c3
- Receta de sojufx para DGX Spark (revision 354e904a): https://github.com/sojufx/Mistral5-NemoChonk-Nano-NVFP4-DGX-Spark/tree/354e904aefd3199fabe2256cf8b43ddded04148d
