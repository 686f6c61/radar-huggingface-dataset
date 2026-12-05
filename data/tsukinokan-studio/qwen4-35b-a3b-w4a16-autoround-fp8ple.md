# TSUKINOKAN-STUDIO/Qwen4-35B-A3B-W4A16-AutoRound-FP8PLE

## Resumen

Qwen4-35B-A3B-W4A16-AutoRound-FP8PLE es una cuantizacion de 4 bits del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario independiente TSUKINOKAN-STUDIO. Se trata de un modelo de mezcla de expertos (MoE) con capacidades de vision y lenguaje, disenado para generacion de texto, razonamiento, codigo y comprension de imagenes, con una ventana de contexto nativa de 1.048.576 tokens.

La publicacion aplica AutoRound 0.17.0 con calibracion de 200 iteraciones por bloque en formato W4A16 (INT4 simetrico, group_size=128), manteniendo en BF16 los modulos sensibles: capas visuales, embeddings, lm_head, routers, expertos compartidos y la cabeza MTP de decodificacion especulativa. La tabla de lookup N-gram de aproximadamente 20 GB se almacena en FP8 y se descarga a RAM de CPU en vLLM, dejando los pesos en GPU en unos 20,09 GiB.

El resultado es un modelo que cabe en una unica GPU de 96 GB con margen amplio para cache KV, y que segun el autor alcanza 277,6 tok/s en decodificacion mono-stream y 1.541,7 tok/s con concurrencia 8 usando decodificacion especulativa MTP. Es relevante para quienes necesitan desplegar un modelo multimodal de contexto largo en hardware de una sola GPU sin renunciar a capacidades de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (vision-lenguaje), con MTP y PLE (engram) |
| Parametros totales | 26.942.564.755 (~26,9 B; el nombre comercial indica 35B-A3B) |
| Parametros activos | no disponible (el nombre sugiere ~3B activos, sin confirmar en la informacion) |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | W4A16 (INT4 simetrico, group_size=128, auto-gptq); capas sensibles en BF16; tabla PLE en FP8 |
| Idiomas soportados | en, zh, ja, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 43,6 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con capacidad multimodal (image-text-to-text). Incorpora modulos destacables: atencion lineal con `linear_attn.conv1d` e `in_proj_ba`, expertos compartidos (`mlp.shared_expert`), puertas de enrutamiento (`mlp.gate`), conexiones hipergrafo (`hyper_connection`), una tabla de embeddings N-gram tipo engram (`ple.kv_proj`, `ngram_embedding`) y una cabeza MTP (multi-token prediction) para decodificacion especulativa.

Esta version cuantizada fue calibrada con Intel AutoRound 0.17.0 durante 200 pasos de optimizacion por bloque sobre 128 muestras de 2048 tokens, combinando UltraChat-200k (96 muestras) y OpenCodeInstruct (32 muestras). Se preservaron en BF16 495 modulos sensibles (vision, embeddings, lm_head, atencion lineal, routers, expertos compartidos, hyper_connection y proyecciones PLE) y los 797 tensores `mtp.*`. La tabla `ngram_embedding` de ~20 GB se almacena en FP8 y se descarga a RAM de CPU fijada (pinned) cuando se sirve con vLLM.

## Capacidades

- Generacion de texto y conversacion multi-turno en ingles, chino, japones y otros idiomas.
- Razonamiento matematico y resolucion de problemas (verificado por el autor con comprobacion doble).
- Generacion de codigo, incluido codigo Python ejecutable.
- Comprension de imagenes (pipeline image-text-to-text, capas visuales preservadas en BF16).
- Contexto largo nativo de 1M tokens, con recuperacion verificada en Needle-in-a-Haystack a 33K y 100K.
- Decodificacion especulativa mediante cabeza MTP en BF16 (aceptacion del 80,5% en posicion 0).
- Modo de razonamiento con parser `qwen4` en vLLM.
- Capacidades multilingues segun la model card.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Analisis de documentos extensos: el modelo puede procesar contratos, informes o expedientes de hasta 1M tokens en una sola pasada, aprovechando la ventana nativa y la cache KV de 71,34 GiB libre en una GPU de 96 GB.
- Asistencia de codigo en produccion: la calibracion incluye OpenCodeInstruct y el autor verifica generacion de codigo Python ejecutable; puede integrarse en entornos de desarrollo con vLLM como backend.
- Razonamiento matematico asistido: util para tutoria, verificacion de calculos y resolucion de problemas paso a paso, con el modo de razonamiento activado mediante el parser qwen4.
- Procesamiento de imagenes con preguntas: al conservar las capas visuales en BF16, sirve para tareas de image-text-to-text como descripcion, extraccion de datos de capturas o analisis de diagramas.
- Atencion al cliente multilingue: soporta conversaciones multi-turno en ingles, chino y japones, con contexto largo para mantener historial de cliente sin truncar.
- Busqueda y recuperacion sobre corpus grandes: la verificacion Needle-in-a-Haystack a 100K tokens con recall del 100% lo hace adecuado para preguntas sobre bases documentales extensas.
- Despliegue en una sola GPU: con ~20 GiB de pesos en GPU, es viable en entornos con una RTX PRO 6000 Blackwell de 96 GB, reduciendo costes frente a configuraciones multi-GPU.

## Benchmarks y rendimiento

Datos publicados por el autor, medidos en una NVIDIA RTX PRO 6000 Blackwell (96 GB) con vLLM:

| Modo | TTFT | Decodificacion mono-stream | Decodificacion con concurrencia 8 |
|---|---|---|---|
| Estandar (cpu_offload, contexto 1M) | 43 ms | 224,2 tok/s | 1.151,4 tok/s (1.353,8 tok/s total) |
| Con MTP BF16 (num_speculative_tokens=2) | 25 ms | 277,6 tok/s (pico 303,3) | 1.541,7 tok/s (+33,9%) |

| Verificacion | Resultado | Detalle |
|---|---|---|
| Contexto nativo 1M | PASS | Cache KV para 3.286.325 tokens (3,13x concurrencia a 1M) |
| Needle-in-a-Haystack 33K / 100K | PASS (100%) | 33.487 tokens en 1,61 s; 100.303 tokens en 4,44 s |
| Matematicas, codigo y chat multilingue | PASS | Verificacion doble del autor |
| Offload de PLE a CPU | Verificado | Confirmado en logs de vLLM |

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: ~20,09 GiB de pesos en GPU en modo estandar; ~21,81 GiB con MTP activado.
- RAM de host recomendada: al menos 48 GB libres (la tabla PLE de ~20 GB se descarga a RAM fijada).
- GPU recomendada: NVIDIA RTX PRO 6000 Blackwell de 96 GB (unica configuracion verificada por el autor); con esa GPU quedan 71,34 GiB libres para cache KV.
- Cabe en GPU de consumo: no disponible en la informacion; el requisito de 96 GB y la dependencia de vLLM nightly lo alejan de GPUs consumer convencionales.
- Opciones de despliegue: vLLM >= 0.35.0rc1 nightly con soporte Qwen4, AutoRound (inc) y PLE; SGLang no soporta aun la arquitectura Qwen4ExpForConditionalGeneration segun el autor.
- Latencia y throughput: TTFT de 25-43 ms; 224-277 tok/s mono-stream; hasta 1.541,7 tok/s con concurrencia 8 y MTP.
- Nota de compatibilidad: con driver CUDA 13.0 / R580 y wheel con PTX 9.2, el autor indica emparejar con cuda-compat-13-2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-W4A16-AutoRound-FP8PLE (esta version) | ~26,9 B (safetensors) | 1M | Si | Apache 2.0 | Hugging Face, vLLM |
| Qwen/Qwen4-35B-A3B (base) | ~35B-A3B (segun nombre) | 1M (segun esta version) | Si | Apache 2.0 | Hugging Face |
| Alternativas de 4 bits de la misma familia | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo cuantizado a 4 bits: aunque las capas sensibles se mantienen en BF16, puede haber degradacion frente al modelo base en tareas exigentes no cubiertas por la calibracion.
- La calibracion se hizo sobre UltraChat-200k y OpenCodeInstruct; el rendimiento en dominios muy distintos (legal, medico, cientifico) no esta verificado.
- Riesgo de alucinacion inherente a los modelos generativos, no cuantificado en la informacion.
- Dependencia de vLLM nightly (>= 0.35.0rc1) y de soporte especifico para Qwen4, AutoRound y PLE; SGLang no es compatible actualmente.
- Requiere GPU de 96 GB para el contexto completo de 1M; el offload de PLE a CPU anade dependencia de RAM de host (>= 48 GB libres).
- Idiomas verificados: en, zh, ja; el resto de idiomas multilingues no esta detallado.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base enlazada por el autor.
- Publicacion de un usuario independiente con 32 descargas y 1 like; no es una version oficial de Alibaba Qwen.
- Los benchmarks presentados son mediciones del autor en hardware concreto y no han sido replicados de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/TSUKINOKAN-STUDIO/Qwen4-35B-A3B-W4A16-AutoRound-FP8PLE
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
