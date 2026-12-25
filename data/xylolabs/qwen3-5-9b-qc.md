# Xylolabs/Qwen3.5-9B-QC

## Resumen

Xylolabs/Qwen3.5-9B-QC es un paquete de binarios de contexto QNN precompilados para el acelerador Hexagon HTP v68 (`soc_model=93`, `vtcm_mb=2`) que permiten ejecutar el modelo Qwen/Qwen3.5-9B sobre la plataforma Qualcomm QCS6490 DragonWing mediante ONNX Runtime con el proveedor de ejecucion `onnxruntime-qnn`. El modelo base lo desarrolla el equipo Qwen (Alibaba) y Xylolabs se encarga de la exportacion, cuantizacion y empaquetado en 8 shards mas una cabeza LM en dos partes.

El modelo resuelve un problema muy concreto: llevar un LLM de 9.000 millones de parametros a hardware de borde con NPU Hexagon, donde no es viable ejecutar el checkpoint en fp16 o bf16. Para ello se cuantiza a W4A16 con proteccion selectiva W8 en las proyecciones down y una cabeza LM W8A16, con un contexto de binarios de 1024 tokens y 4 FastRPC PDs. El resultado medido en placa es de 2,88 tok/s en prefill (`pp128`, `AR=1`) y 2,45 tok/s en decodificacion (`tg32`), con 622 MB de RSS y un pico de 50,4 C.

Es relevante ahora porque Qwen3.5 incorpora una arquitectura hibrida de Gated DeltaNet (atencion lineal) combinada con atencion GQA de RoPE parcial, y este repositorio demuestra que ese diseno se puede compilar a grafo QNN para NPU de borde. La ficha cubre tanto el paquete de Xylolabs como las caracteristicas del modelo base declaradas en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal LM hibrida: 8 x (3 x (Gated DeltaNet -> FFN) -> 1 x (Gated Attention -> FFN)), 32 capas (24 Gated DeltaNet + 8 Gated Attention con RoPE parcial); el modelo base incluye ademas un codificador de vision |
| Parametros totales | 9B |
| Parametros activos | no disponible |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.010.000 en el modelo base; los binarios QNN publicados usan `ctx=1024` |
| Tipos de cuantizacion | W4A16 con proteccion selectiva W8 en down-projection; cabeza LM W8A16 en dos partes |
| Idiomas soportados | 201 idiomas y dialectos segun la model card del modelo base; el repositorio QC no declara lista propia ("no disponible") |
| Licencia | Apache 2.0 (heredada de Qwen/Qwen3.5-9B) |
| Formato de pesos | ONNX / QNN HTP context binaries (biblioteca `onnxruntime`), 8 shards + cabeza LM; 16,0 GB de repositorio, 4.850,8 MB de binarios |

Otros datos arquitectonicos del modelo base: hidden dimension 4096, embedding y salida de 248.320 (padded), FFN intermedio de 12.288, Gated DeltaNet con 32 cabezas lineales para V y 16 para QK de dimension 128, Gated Attention con 16 cabezas Q y 4 KV de dimension 256 (RoPE dimension 64), y MTP entrenado con multi-steps.

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B combina atencion lineal recurrente (Gated DeltaNet) con atencion estandar GQA. El layout repite por bloque tres capas de Gated DeltaNet seguidas de una capa de Gated Attention con RoPE parcial, lo que reduce el coste de atencion sobre contextos muy largos manteniendo capacidad de recuperacion a distancia. Qwen describe una base multimodal de fusion temprana (lenguaje y vision entrenados de forma conjunta con tokens multimodales) que, segun la model card, iguala o supera a Qwen3 y a Qwen3-VL en razonamiento, codigo, agentes y comprension visual.

El entrenamiento del modelo base consta de preentrenamiento y postentrenamiento, con RL a escala sobre entornos de millones de agentes y distribuciones de tareas progresivamente mas complejas. La model card no detalla el numero de tokens, la composicion del dataset ni si se empleo RLHF o DPO de forma explicita, por lo que esos datos quedan como no disponibles. El repositorio QC anade archivos derivados: exportacion a ONNX, cuantizacion W4A16/W8 por shard, compilacion a grafo QNN para el HTP v68 con `soc_model=93` y `vtcm_mb=2`, y un runner en Python (`run_qwen3_5_qcs6490.py`) con soporte de benchmark (`--bench`, `--max-new`). Requiere `tokenizers<1` y `onnxruntime-qnn` 2.9.0 con QNN 2.53.0.

## Capacidades

- Generacion de texto autoregresiva, razonamiento y codigo; la model card del base cita paridad con Qwen3 en razonamiento, programacion y tareas de agente.
- Comprension visual en el modelo base (codificador de vision integrado); no se documenta si el paquete QC para QCS6490 conserva la torre de vision.
- Capacidades de agente y razonamiento multi-paso, segun las cifras de RL sobre entornos multi-agente del modelo base.
- Cobertura multilingue amplia: 201 idiomas y dialectos declarados en el modelo base.
- Prediccion multi-token (MTP) entrenada con multi-steps en el modelo base.
- Atencion de contexto largo (hasta 1.010.000 tokens extendidos en el base); en los binarios QNN publicados la ventana efectiva es de 1024 tokens (`ctx=1024`).
- Tool calling: no documentado explicitamente en la informacion disponible.
- Etiquetas think: no mencionadas en la informacion disponible.

## Casos de uso

- Inferencia en borde de Qualcomm: ejecucion local de un LLM de 9B sobre QCS6490 DragonWing mediante `onnxruntime-qnn`, pensada para dispositivos con NPU Hexagon que no pueden sostener un modelo en fp16 en CPU.
- Asistentes embebidos sin conectividad: con 2,88 tok/s de prefill y 2,45 tok/s de decode, sirve para tareas de baja tasa de generacion como resumenes cortos, etiquetado, clasificacion o reescritura de texto en campos con presupuesto termico de 50 C y 622 MB de RSS.
- Evaluacion y prototipado de cuantizacion: el repositorio publica transcript por prompt y tamanos de shard en `BENCHMARKS.md`, lo que permite comparar W4A16 con proteccion W8 frente a otras configuraciones antes de cerrar un pipeline de despliegue.
- Pipelines controlados por agentes de codigo: el quickstart esta disenado para que un agente de programacion descargue el repo y ejecute el runner con `--bench` y `--max-new 48`, util para pruebas reproducibles en integracion.
- Tareas de razonamiento y programacion con contexto limitado: siempre que la tarea encaje en 1024 tokens de contexto QNN, el modelo base aporta capacidad de codigo y razonamiento equivalente a la clase 9B de Qwen3.5.
- Base para portar a otros SoC: los scripts de exportacion y el runner son independientes del hardware final y permiten regenerar binarios para otros `soc_model` de la familia Hexagon.

## Benchmarks y rendimiento

Datos medidos en QCS6490 DragonWing (modo `burst`, ONNX Runtime 1.32.0 con `onnxruntime-qnn` 2.9.0 / QNN 2.53.0, 4-PD, `AR=1` en prefill y decode):

| Hardware | Precision | Binarios (shards + head) | Prefill (`pp128`, `AR=1`) | Decode (`tg32`) | Calidad |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W4A16 + W8 selectivo + head W8 | 4.850,8 MB | 2,88 tok/s | 2,45 tok/s | 5/5 prompts exactos |

No se han publicado en el repositorio resultados numericos de MMLU, HumanEval, GSM8K ni otros benchmarks del modelo base Qwen3.5-9B; la model card solo incluye ilustraciones de resultados sin cifras legibles. No se inventan valores.

## Requisitos de hardware

- Destino principal: Qualcomm QCS6490 DragonWing con NPU Hexagon HTP v68, `soc_model=93` y `vtcm_mb=2`.
- El paquete de binarios ocupa 4.850,8 MB en disco, sobre un repo de 16,0 GB.
- Memoria en ejecucion: 622 MB de RSS medidos con el runner de referencia.
- Termica: pico de 50,4 C en modo `burst` durante el benchmark publicado.
- No hay datos de VRAM ni de soporte en GPU de consumo (RTX 4090 y similares): los binarios QNN son especificos del HTP, no de CUDA. Para GPU o CPU conviene usar el checkpoint original Qwen/Qwen3.5-9B en safetensors con vLLM, SGLang o KTransformers, segun la model card del base.
- Opciones de despliegue: ONNX Runtime con el proveedor de ejecucion QNN y el runner incluido (`run_qwen3_5_qcs6490.py`).
- Throughput: 2,88 tok/s en prefill (`pp128`) y 2,45 tok/s en decode (`tg32`); latencia por token derivada del decode, sin mediciones de p95 publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato y destino | Licencia | Estado |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-9B-QC | 9B | 1024 en binarios QNN (262.144 nativos en el base) | Binarios QNN para QCS6490 | Apache 2.0 | Publicado (67 descargas) |
| Qwen/Qwen3.5-9B | 9B | 262.144 nativos, hasta 1.010.000 extensible | Safetensors Transformers | Apache 2.0 | Publicado |
| Otras cuantizaciones W4A16 del mismo modelo base | 9B | Segun la build | GGUF, AWQ, GPTQ generico | Apache 2.0 | No disponible como comparativa especifica de QNN |

No se dispone de resultados comparativos de calidad entre Qwen3.5-9B-QC y el checkpoint original mas alla de la prueba interna "5/5 prompts exactos", que no cuantifica degradacion general. No se muestran modelos de la misma categoria en NPU Hexagon en la informacion disponible.

## Limitaciones y advertencias

- Ventana efectiva de 1024 tokens en los binarios publicados (`ctx=1024`): cualquier tarea que supere ese limite no es posible con este paquete, pese a que el modelo base soporta 262.144 tokens.
- Lista de idiomas no disponible en el repositorio QC; la cobertura de 201 idiomas corresponde al modelo base, pero la cuantizacion W4A16 puede degradar idiomas de baja frecuencia sin datos publicados.
- Riesgo de alucinacion no evaluado en el paquete cuantizado; solo se publica una prueba de "5/5 prompts exactos", insuficiente para caracterizar la fidelidad del modelo.
- Sesgos conocidos del modelo base no documentados en la informacion disponible.
- El rendimiento de 2,45 tok/s en decode limita el uso interactivo; es una configuracion de borde para tareas de baja tasa, no para chat en tiempo real.
- Los binarios estan compilados para `soc_model=93` y `vtcm_mb=2`; usarlos en otro SoC requiere recompilacion.
- Dependencia de versiones concretas: ONNX Runtime 1.32.0, `onnxruntime-qnn` 2.9.0, QNN 2.53.0 y `tokenizers<1`; variaciones fuera de ese rango no estan verificadas.
- Licencia Apache 2.0 heredada del modelo base; el packaging, los scripts de exportacion y el runner son Copyright (c) 2026 Jiyong Youn (hletrd) y Xylolabs Inc., y el archivo NOTICE anade avisos que conviene revisar antes de un uso comercial.
- Proyecto comunitario independiente, no afiliado ni patrocinado por Qualcomm Incorporated; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-QC
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Repositorio de scripts de exportacion y cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/Qwen3.5-9B-QC/blob/main/BENCHMARKS.md
- Runner de referencia: `qwen35-9b-qc/run_qwen3_5_qcs6490.py` (incluido en el repositorio)
