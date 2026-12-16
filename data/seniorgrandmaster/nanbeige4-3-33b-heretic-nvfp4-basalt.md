# SeniorGrandMaster/Nanbeige4.3-33B-Heretic-NVFP4-Basalt

## Resumen

Nanbeige4.3-33B-Heretic-NVFP4-Basalt es un paquete de inferencia (pack) para el motor Basalt que empaqueta el modelo Nanbeige4.3-33B en su variante Heretic (abliterada) y cuantizada en NVFP4. Lo publica el usuario SeniorGrandMaster y deriva del checkpoint de sakamakismile/Nanbeige4.3-33B-Heretic-NVFP4, que a su vez parte del modelo base Nanbeige/Nanbeige4.3-33B. El pack no recuantiza los pesos: traslada bit a bit los codigos FP4, sus escalas y el embedding de tokens, y solo redondea una vez la cabeza de salida (BF16 a FP8 E4M3).

El modelo subyacente es un transformer denso de tipo LlamaForCausalLM con 52 capas de atencion agrupada (GQA), 56 cabezas de consulta y 8 de clave/valor de 128 dimensiones, FFN SwiGLU denso de 22016 y vocabulario Metaspace de 166.912 entradas. Su contexto nativo es de 524.288 tokens, aunque en una RTX 5090 de 32 GB el limite practico con cache KV int8 ronda los 100.000 posiciones.

La relevancia del pack es doble: por un lado, es el primer checkpoint de la familia Llama que el motor Basalt puede ejecutar, gracias a la arquitectura `llama` anadida al motor; por otro, ofrece una via de despliegue NVFP4 medida en hardware consumer Blackwell (RTX 5090) con 78 tokens/s en decodificacion y carga en 7,4 s.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LlamaForCausalLM denso (transformer con GQA, 52 capas) |
| Parametros totales | 33B (aproximado, segun el nombre del modelo base) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 524.288 tokens nativos; ~100.000 posiciones practicas con KV int8 en 32 GB |
| Tipos de cuantizacion | NVFP4 (E2M1 con escala UE4M3 cada 16 y escala FP32 por matriz) en atencion y MLP; lm_head en FP8 E4M3; embedding en BF16; normas en F32 |
| Idiomas soportados | en, zh, tr (segun la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | Basalt pack (PACK.basalt, 19,47 GiB, 836 tensores, 7 secciones); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es un Llama denso convencional: 52 capas con atencion grouped-query (56 cabezas Q frente a 8 cabezas KV, anchura 128, sin compuerta de atencion), FFN SwiGLU denso de dimension intermedia 22016, RoPE completo sobre las 128 dimensiones con theta 1.2e8 y vocabulario Metaspace de 166.912 entradas. No incluye q/k norm, ni expertos enrutados, ni torre de vision, ni capa MTP. La plantilla de chat es ChatML con bloque de razonamiento (etiquetas think) y llamadas a herramientas en XML o JSON.

La variante Heretic es una abliteracion del modelo base mediante ingenieria de representaciones sobre el flujo residual: la direccion de rechazo se interviene en las capas [12, 36) con rango ARA de 50 y peso preservado de 0,9. Segun la model card del checkpoint original, la divergencia KL de primer token frente al modelo base es de 0,006947 y la tasa de rechazo baja de 99/100 a 12/100. El autor advierte que estas cifras no garantizan la calidad general de razonamiento. No se dispone de datos sobre el numero de tokens de entrenamiento ni sobre el dataset del modelo base.

En el pack, las normas se almacenan en F32 tal como las guarda el checkpoint, sin aplicar la convencion de plegar 1+w propia de la familia Qwen3.5. Las activaciones de prompt se ejecutan en W4A4 con escalado por token, y el `input_global_scale` del checkpoint se ignora intencionadamente.

## Capacidades

- Generacion de texto en ingles, chino y turco, con bloque de razonamiento activable o desactivable.
- Llamadas a herramientas (tool calling) en XML y JSON, con gramatica de llamadas implementada en el motor.
- Razonamiento multi-paso mediante el bloque de pensamiento (etiquetas think).
- Conversacion multi-turno con plantilla ChatML.
- Inferencia en precision NVFP4 sobre GPU Blackwell con cache KV int8 o fp16.
- No dispone de vision, audio, decodificacion especulativa ni capa MTP en el checkpoint publicado.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con plantilla ChatML y puede atender hilos largos gracias a la cache KV int8, que en una RTX 5090 admite unas 100.000 posiciones.
- Agentes con uso de herramientas: el soporte nativo de tool calling en XML y JSON permite integrarlo en flujos de agente que consultan APIs externas (por ejemplo, una funcion `get_weather` verificada en las pruebas de humo del pack).
- Asistentes de razonamiento en local: el bloque think permite activar o desactivar el razonamiento segun la tarea, util en estaciones de trabajo con una sola RTX 5090.
- Generacion de codigo y tareas tecnicas en ingles y chino: el modelo base es de proposito general y el pack mantiene la cabeza de salida en FP8 con perdida minima.
- Despliegue en produccion con Basalt: el comando `basalt serve` con `--kv int8 --max-context 65536` ofrece 78 tokens/s de decodificacion y 9,0k tokens/s de prefill a 16K, adecuado para servicios de baja latencia en una unica GPU.
- Evaluacion de modelos abliterados: util para investigadores que quieran medir el efecto de la ablacion sobre la tasa de rechazo (12/100 frente a 99/100) manteniendo una divergencia KL baja respecto al base.
- Procesamiento de documentos largos en turco, chino o ingles: con contexto practico de ~100K posiciones en int8, admite resumenes y analisis de documentos extensos en una sola tarjeta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos medidos por el autor en una RTX 5090 de 32 GB son:

| Metrica | Valor |
|---|---|
| Carga del pack | 19,4 GiB en 7,4 s (17,2 GiB en VRAM + 2,2 GiB en RAM paginada) |
| Decodificacion | 78 tokens/s (densa, sin drafter) |
| Prefill a 16K | 9,0k tokens/s |
| Prefill a 64K | 4,3k tokens/s |
| Pruebas de humo | 6/6 (identidad, turco con razonamiento visible, ingles, chino, sin razonamiento, llamada `get_weather`) |
| Cache KV int8 | 107,2 KiB por posicion; 65.536 bancos admiten 91.981 posiciones |

## Requisitos de hardware

- VRAM estimada: 17,2 GiB para pesos en NVFP4, mas 2,2 GiB de embedding en RAM paginada; el pack completo ocupa 19,47 GiB en disco.
- GPU recomendada: RTX 5090 de 32 GB (medida por el autor). Requiere soporte NVFP4, propio de la arquitectura Blackwell.
- Cabe en GPU consumer: si, en RTX 5090; no se han probado otras tarjetas consumer.
- Despliegue: motor Basalt 0.7.3 con `basalt serve Nanbeige4.3-33B-Heretic-NVFP4.basalt --kv int8 --max-context 65536`. No hay soporte para vLLM, llama.cpp, Ollama ni TGI con este formato.
- Latencia y throughput: 78 tokens/s de decodificacion y 9,0k tokens/s de prefill a 16K en una RTX 5090 con CUDA 13.5 y PCIe 5.0 x16.
- Contexto largo: con `--kv-resident N` el motor arranca pero relee la KV no residente en cada token (~54,5 GB por token, ~1 token/s), por lo que no es viable en la practica.
- Una sola tarjeta: los modos `gpu-mode peer` y `split` no estan soportados segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-33B-Heretic-NVFP4-Basalt | 33B denso | 524.288 nativos (~100K practicos en 32 GB) | NVFP4 + FP8 lm_head | Apache-2.0 | Pack Basalt, 34 descargas |
| Nanbeige4.3-33B (base) | 33B denso | 524.288 | BF16 original | Apache-2.0 | Hugging Face |
| Nanbeige4.3-33B-Heretic-NVFP4 (sakamakismile) | 33B denso | 524.288 | NVFP4 | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- La abliteracion reduce la tasa de rechazo de 99/100 a 12/100, lo que implica un comportamiento menos restrictivo y mayor riesgo de generar contenido inapropiado; el autor advierte que las metricas de la ablacion no garantizan la calidad general de razonamiento.
- Riesgo de alucinacion propio de un modelo de 33B sin datos de evaluacion publicados.
- La cache KV solo admite fp16 o int8; los modos nvfp4 y k8v5 se rechazan porque las cabezas Llama son de 128 dimensiones y esos modos requieren 256.
- El contexto nativo de 524.288 tokens no es alcanzable en una GPU de 32 GB: requiere ~52 GiB solo en int8.
- Sin drafter ni capa MTP en el checkpoint, por lo que no hay decodificacion especulativa; `--suffix-draft N` (busqueda en el prompt) si esta disponible.
- Solo texto: no hay codificador de vision.
- Restriccion de hardware: el formato NVFP4 exige GPU Blackwell; no es portable a tarjetas anteriores.
- El pack solo funciona con el motor Basalt 0.7.3 o superior; no hay conversion a GGUF ni safetensors publicada.
- Idiomas limitados a ingles, chino y turco segun la model card; el rendimiento en castellano no esta documentado.
- El modelo tiene solo 34 descargas y 0 likes, por lo que no hay validacion independiente de la comunidad.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/SeniorGrandMaster/Nanbeige4.3-33B-Heretic-NVFP4-Basalt
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Checkpoint Heretic NVFP4 original: https://huggingface.co/sakamakismile/Nanbeige4.3-33B-Heretic-NVFP4
- Motor Basalt: https://github.com/jesdga95/basalt
- PR de arquitectura llama en Basalt: https://github.com/jesdga95/basalt/pull/2452
- PR de vocabulario del pack: https://github.com/jesdga95/basalt/pull/2453
- Tabla de benchmarks de la comunidad: https://github.com/jesdga95/basalt/pull/2478
