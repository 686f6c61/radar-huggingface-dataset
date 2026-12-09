# sorryhyun/qwen4-35b-a3b-dismembered

## Resumen

Qwen4-35B-A3B dismembered es una redistribucion del checkpoint base Qwen/Qwen4-35B-A3B, publicada por el usuario sorryhyun, que trocea el modelo original en cuatro carpetas con distintos esquemas de cuantizacion para poder servirlo en una unica GPU consumer de 16 GB (RTX 50-series). No se trata de un fine-tune ni de un modelo nuevo: los valores de los tensores densos son identicos al checkpoint original, y el autor lo declara explicitamente como base_model con relacion finetune.

El modelo subyacente es un transformer MoE con 35B parametros totales y 3B activos por token, e incorpora componentes poco habituales: capas GDN (gated delta network, atencion lineal) en 30 capas, atencion clasica con un indexer en 10 capas, shared experts, un modulo PLE (probabilistic lookup embedding) con tabla de n-gramas y un modulo MTP (multi-token prediction). El repositorio pesa 29,9 GB y separa los expertos enrutados en NVFP4 (17,3 GiB), las proyecciones densas en int8 con rotacion ConvRot (3,9 GiB), el lm_head en int8 (0,5 GiB) y el resto en bf16 (6,2 GiB).

Su relevancia es practica: demuestra una via para ejecutar un MoE de 35B en hardware de consumo mediante cuantizacion mixta y carga por partes, orquestada por la herramienta easy-qwen4 del mismo autor. Es un artefacto de despliegue, no un modelo evaluado de forma independiente: no hay benchmarks, idiomas declarados ni pipeline publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido: 30 capas GDN (atencion lineal) + 10 capas de atencion clasica con indexer, shared experts, PLE y MTP |
| Parametros totales | 35B (heredado del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (heredado del nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (e2m1, escala e4m3 por bloque de 16, layout ModelOpt) para expertos enrutados; int8 con rotacion ConvRot (256) y escalas por fila para proyecciones densas y lm_head; bf16 para el resto |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (indexados con experts.safetensors.index.json y model.safetensors.index.json) |

## Arquitectura y entrenamiento

La arquitectura corresponde integramente al checkpoint Qwen/Qwen4-35B-A3B; este repositorio no aporta entrenamiento ni ajuste alguno. Segun los nombres de tensores de la model card, el modelo combina 30 capas con proyecciones GDN (in_proj_qkv, in_proj_z, out_proj) y 10 capas con atencion clasica (q/k/v/o_proj) mas un indexer.index_qk_proj, sobre un MLP MoE con expertos enrutados (gate_up_proj y down_proj) y shared experts en las 40 capas. Se anaden proyecciones PLE (key_proj/value_proj), buffers PLE, mezcladores de hyper-connection, conv1d, router y shared_expert_gate, ademas de un modulo MTP de 29 tensores, probablemente para decodificacion especulativa.

El trabajo tecnico de este repositorio es la cuantizacion y el troceado. Los expertos enrutados se almacenan en NVFP4 con escalas e4m3 por bloque de 16 en layout ModelOpt (17,3 GiB). Las 262 proyecciones densas (GDN, atencion, shared expert y PLE) se cuantizan a int8 aplicando una rotacion ConvRot de 256 elementos y escalas por fila, esquema denominado int8ck (3,9 GiB). El lm_head va en int8 con escalas por fila (0,5 GiB). El resto de tensores se mantiene en bf16 sin cambios (6,2 GiB). La tabla de n-gramas PLE no se incluye y se toma del checkpoint Qwen/Qwen4-35B-A3B-FP8. No se dispone de informacion sobre volumen de tokens, composicion del dataset ni etapas de RLHF/DPO del modelo base.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Qwen4-35B-A3B; no se documentan capacidades especificas en este repositorio.
- Procesamiento de vision: el repositorio incluye vision.safetensors (333 tensores, 0,83 GiB), lo que indica que el modelo base es multimodal.
- Codigo y matematicas: no disponible de forma especifica; depende del modelo base.
- Tool calling / function calling: no disponible.
- Agentes y razonamiento multi-paso: no disponible; la presencia de modulo MTP sugiere soporte de decodificacion especulativa, no de agentes.
- Capacidades multilingues: no disponible.
- Capacidades especiales: modulo MTP (multi-token prediction) y mecanismo PLE de lookup de n-gramas; no se documenta modo thinking.

## Casos de uso

- Despliegue de un MoE de 35B en una RTX 50-series de 16 GB: el troceado en NVFP4 + int8 + bf16 permite cargar el modelo por partes con easy-qwen4, algo inviable con el checkpoint bf16 completo.
- Laboratorio de cuantizacion: el repositorio sirve como referencia para evaluar el impacto de NVFP4 en expertos y de int8 con ConvRot en proyecciones densas, comparando contra el checkpoint original.
- Prototipado de inferencia multimodal local: al conservar vision.safetensors, permite experimentar con entrada de imagen y texto en hardware consumer.
- Investigacion sobre atencion lineal: las 30 capas GDN y las 10 capas con indexer permiten estudiar el comportamiento de arquitecturas hibridas en contextos largos.
- Pruebas de decodificacion especulativa: el modulo MTP incluido permite experimentar con generacion multi-token en un entorno de un solo GPU.
- Educacion y divulgacion: util para explicar la estructura interna de un MoE (router, shared experts, expertos enrutados) inspeccionando los tensores por separado.
- Servicio de bajo volumen en estacion de trabajo: con 16 GB de VRAM y throughput limitado, adecuado para demos internas, no para produccion de alta concurrencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de calidad, latencia ni throughput, ni comparaciones con el checkpoint original o con la variante FP8.

## Requisitos de hardware

- VRAM estimada: el autor indica que el objetivo es una unica tarjeta RTX 50-series de 16 GB; la suma de partes cuantizadas es de aproximadamente 22,2 GiB en disco (17,3 + 3,9 + 0,5 + 6,2 GiB), por lo que la carga debe hacerse por partes y no todas residen simultaneamente en VRAM.
- GPU recomendadas: RTX 50-series de 16 GB (objetivo declarado). Para el checkpoint bf16 completo se necesitarian GPUs de mayor memoria (A100 80 GB, H100); no se documenta el requisito exacto.
- Cabe en GPU consumer: si, en RTX 50-series de 16 GB mediante easy-qwen4; no se garantiza en generaciones anteriores sin soporte de NVFP4.
- Opciones de despliegue: easy-qwen4 (herramienta del autor, con `make download` para descargar y componer las partes). No se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sorryhyun/qwen4-35b-a3b-dismembered | 35B totales / 3B activos | no disponible | NVFP4 + int8 + bf16 | apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | bf16 | no disponible | Hugging Face |
| Qwen/Qwen4-35B-A3B-FP8 | 35B totales / 3B activos | no disponible | FP8 | no disponible | Hugging Face |

## Limitaciones y advertencias

- No es un modelo nuevo ni un fine-tune: cualquier sesgo, alucinacion o limitacion de idioma del checkpoint Qwen4-35B-A3B se hereda sin cambios.
- Riesgo de alucinacion: no evaluado en este repositorio; sin benchmarks no puede caracterizarse.
- Dependencia de herramienta externa: el modelo solo es funcional con easy-qwen4 y con la tabla PLE extraida de Qwen/Qwen4-35B-A3B-FP8; no es un checkpoint autonomo.
- Compatibilidad limitada: NVFP4 requiere soporte hardware especifico (RTX 50-series); no se documenta funcionamiento en otras GPUs ni en frameworks estandar.
- Sin datos de idioma ni de contexto: no se puede verificar el soporte multilingue ni la ventana de contexto real.
- Licencia apache-2.0 declarada por el autor, pero el modelo base Qwen4-35B-A3B podria tener condiciones adicionales no verificadas en este repositorio.
- Cero descargas y cero likes en el momento de la consulta: sin validacion de la comunidad ni informes de calidad.
- Fecha de creacion futura (2026-12-07) en los metadatos: tratar con cautela cualquier dato temporal asociado.

## Enlaces

- Hugging Face: https://huggingface.co/sorryhyun/qwen4-35b-a3b-dismembered
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint FP8 (origen de la tabla PLE): https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Repositorio easy-qwen4: https://github.com/sorryhyun/easy-qwen4
- Documentacion de cuantizacion: https://github.com/sorryhyun/easy-qwen4/blob/main/quant.md
