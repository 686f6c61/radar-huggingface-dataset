# zouyee/gemma-4-26B-A4B-it-DSpine

## Resumen

`zouyee/gemma-4-26B-A4B-it-DSpine` es un modelo borrador (draft model) para decodificacion especulativa asociado a `google/gemma-4-26B-A4B-it`. Lo publica el usuario zouyee en Hugging Face, dentro del ecosistema del proyecto dmlx, y su proposito es acelerar la inferencia del modelo base, no sustituirlo.

Se trata de una arquitectura de bloques paralelos de causalidad adyacente, con un backbone de 5 capas de atencion de tipo GQA y una "code bridge" que conecta caracteristicas del modelo objetivo. Segun los metadatos del Hub, los pesos completos declaran 614.173.184 parametros y el repositorio ocupa 2,5 GB.

Su relevancia es hardware-especifica: requiere Apple Silicon, porque esta empaquetado para la libreria mlx y para el runtime Metal de dmlx, y sigue el contrato de checkpoint de DSpine. La ficha se ha elaborado con la informacion del Hub y la model card; cualquier dato no documentado aparece como "no disponible".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Draft model con backbone de 5 capas causales GQA; bloques paralelos de causalidad adyacente |
| Parametros totales | 614.173.184 (metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria mlx) |
| Modelo base | google/gemma-4-26B-A4B-it |
| Capas del modelo objetivo usadas | target_layer_ids = [1, 8, 15, 22, 28] |
| Dimensiones del backbone | H = 2816, I = 8448, nh = 16, nkv = 4, hd = 128 |

## Arquitectura y entrenamiento

El modelo es un borrador especulativo de bloques paralelos de causalidad adyacente. Extrae caracteristicas de cinco capas del modelo objetivo (`target_layer_ids = [1, 8, 15, 22, 28]`) mediante una "code bridge" con `code_size = 512`, `rank = 256`, `head_topk = 16` y `block_size = 8`. El backbone consta de 5 capas causales GQA con dimensiones H = 2816, I = 8448, 16 cabezas de query, 4 de key/value y `hd = 128`.

El entrenamiento se describe como 100 % on-policy sobre autogeneracion con plantilla de chat, con destilacion en dos pasadas: una primera pasada de entropia cruzada causal paralela y una segunda pasada de refinamiento con teacher forcing exacto. El numero de tokens de entrenamiento y la composicion del dataset no estan disponibles. El checkpoint esta disenado para el runtime nativo Metal de dmlx (`is_dspine=1`) y es compatible con el contrato de checkpoint de Tencent DSpine (`dspine_mlx` / `sglang_dspine`).

## Capacidades

- Generacion de borradores especulativos para el modelo base `google/gemma-4-26B-A4B-it`: propone bloques de hasta `block_size = 8` tokens que el modelo objetivo valida.
- Condicionado por caracteristicas de cinco capas del modelo objetivo mediante la code bridge.
- Decodificacion especulativa en Apple Silicon con Metal, integrada en dmlx (`is_dspine=1`).
- Compatibilidad con el contrato de checkpoints DSpine, lo que permite reutilizar infraestructura de `dspine_mlx` y `sglang_dspine`.
- Tool calling, function calling, agentes, razonamiento multi-paso, vision, audio y modo de pensamiento: no documentados para este artefacto (el modelo borrador no se presenta como un modelo autonomo).
- Capacidades multilingues: no disponibles en los metadatos.

## Casos de uso

- Aceleracion de inferencia en Mac con Apple Silicon: servir `google/gemma-4-26B-A4B-it` a traves de dmlx activando `is_dspine=1`, de modo que el borrador proponga bloques de tokens y el objetivo los verifique en paralelo, reduciendo el numero de pasos autoregresivos.
- Ejecucion local de prototipos: despliegue en portatiles o equipos de sobremesa con chip M-series que no disponen de GPU NVIDIA, aprovechando el runtime Metal nativo.
- Pruebas comparativas de decodificacion especulativa: medir la tasa de aceptacion de bloques de 8 tokens frente a decodificacion autoregresiva estandar del modelo objetivo.
- Investigacion sobre destilacion on-policy: reutilizar el pipeline de dmlx para reproducir la destilacion en dos pasadas sobre otros modelos base.
- Integracion con `sglang_dspine`: uso del checkpoint dentro de despliegues que ya consumen el contrato DSpine, evitando reescribir el servidor de inferencia.
- Evaluacion de calidad de borradores: comparar el modelo con otros borradores para infraestructuras Metal antes de decidir un despliegue en produccion.
- Experimentos de investigacion en sistemas: emplearlo como punto de partida para validar mejoras en la code bridge (rango, top-k de cabeza, tamano de bloque).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

No hay datos de tasa de aceptacion de tokens, aceleracion sobre la decodificacion autoregresiva ni latencia.

## Requisitos de hardware

- Plataforma: Apple Silicon con Metal; requisito implicito por la libreria mlx y el runtime nativo Metal de dmlx.
- Repositorio de pesos: 2,5 GB en safetensors, mas los pesos del modelo objetivo `google/gemma-4-26B-A4B-it` que tambien deben estar cargados en memoria.
- Parametros del borrador: 614.173.184 (metadatos del Hub).
- VRAM/unified memory especifica para inferencia: no disponible.
- GPU NVIDIA (A100, H100, RTX 4090) u otras tarjetas: no aplicable segun la informacion disponible, porque el checkpoint esta orientado a Metal; no se documenta soporte CUDA.
- Despliegue: dmlx con `is_dspine=1`; compatible con el contrato de `dspine_mlx` / `sglang_dspine`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Runtime | Disponibilidad |
|---|---|---|---|---|---|---|
| zouyee/gemma-4-26B-A4B-it-DSpine | Borrador especulativo DSpine | 614.173.184 | no disponible | Apache 2.0 | mlx / Metal (dmlx) | Hugging Face, 43 descargas |
| google/gemma-4-26B-A4B-it | Modelo objetivo | no disponible en la informacion | no disponible | no disponible en la informacion | no disponible | Hugging Face |
| Otros borradores especulativos DSpine | Borrador especulativo | no disponible | no disponible | no disponible | `dspine_mlx` / `sglang_dspine` | no disponible |
| Borradores especulativos estilo EAGLE / Medusa | Borrador especulativo | no disponible | no disponible | no disponible | no disponible | no disponible |

Los datos de comparacion para alternativas concretas no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Es un artefacto auxiliar: no es un modelo conversacional autonomo y no debe usarse como sustituto de `google/gemma-4-26B-A4B-it`.
- Dependencia de runtime: requiere mlx y el runtime Metal de dmlx (`is_dspine=1`); no se documenta funcionalidad en CUDA ni en servidores de inferencia convencionales.
- Acoplamiento al checkpoint y a los `target_layer_ids`: cualquier cambio en las capas del modelo objetivo invalida el borrador.
- Requiere cargar simultaneamente los pesos del modelo objetivo, de modo que el presupuesto de memoria total es la suma de ambos.
- Sesgos y riesgo de alucinacion: no documentados; el borrador carece de validacion propia y solo la verificacion del modelo objetivo puede mitigar propuestas incorrectas.
- Idiomas soportados no declarados.
- Licencia Apache 2.0 en metadatos: permite uso comercial del artefacto, pero el uso efectivo depende de la licencia del modelo base, que no se especifica en la informacion disponible.
- Publicacion de bajo perfil: 43 descargas, 0 likes, creada el 2026-12-26, sin benchmarks ni evaluaciones publicadas.
- Los tags incluyen `qwen3`, lo que no se corresponde con un modelo base Gemma; debe tratarse como un posible error de etiquetado del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zouyee/gemma-4-26B-A4B-it-DSpine
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Pipeline de destilacion y runtime Metal: https://github.com/zouyee/dmlx
- Paper de arquitectura DSpine: https://arxiv.org/abs/2609.36173
