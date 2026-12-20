# Z841973620/Qwen4-35B-A3B-NVFP4

## Resumen

Qwen4-35B-A3B-NVFP4 es una cuantizacion de precision mixta del modelo huihui-ai/Huihui-Qwen4-35B-A3B-abliterated, publicada por el usuario Z841973620. Se trata de un modelo de arquitectura MoE (Mixture of Experts) con 35.000 millones de parametros totales y 3.000 millones activos por token (segun la nomenclatura A3B), disenado para tareas de image-text-to-text y conversacion, con la particularidad de ser una variante "abliterated" y "uncensored" que elimina los mecanismos de rechazo del modelo original.

La relevancia de esta publicacion radica en su esquema de cuantizacion agresivo y heterogeneo: los expertos enrutados se cuantizan a NVFP4 (weight-only FP4 con activaciones dinamicas NVFP4), las proyecciones densas a MXFP8 W8A8, la torre visual (fc2) a W4A16 NVFP4 y la tabla PLE n-gram a NVFP4, mientras que el cabezal MTP se mantiene en BF16. El resultado son aproximadamente 33,57 GiB de pesos en 11 shards, lo que permite servir el modelo con contexto de hasta 1.048.576 tokens en hardware de gama alta como DGX Spark o Jetson AGX Thor.

El modelo esta pensado para despliegue con vLLM (version 0.32.0-cu130) y aprovecha caracteristicas como decodificacion especulativa mediante cabezal MTP o el modelo Dflash2, cache KV en NVFP4 y parsing de razonamiento y tool calling nativos de la familia Qwen4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con atencion hibrida (linear_attn / self_attn), torre visual y cabezal MTP |
| Parametros totales | 35B (segun nombre del modelo; recuento no verificado por el autor) |
| Parametros activos | 3B (segun nombre A3B) |
| Longitud de contexto | 1.048.576 tokens (configurado en vLLM con `--max-model-len 1048576`) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados, tabla PLE, fc2 visual), MXFP8 W8A8-dynamic (proyecciones densas), BF16 (MTP, embeddings, router, norms, lm_head) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato de serializacion modelopt / MIXED_PRECISION con `hf_quant_config.json`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen4 MoE de 35B con 3B activos, que combina capas de atencion lineal y atencion estandar, un router de expertos (mlp.gate), shared experts y una torre visual para entrada de imagenes. Incluye un cabezal MTP (Multi-Token Prediction) que permite decodificacion especulativa, y una tabla PLE (n-gram embedding) en la primera capa de 160.003.584 filas por 128 dimensiones, que en BF16 ocuparia unos 41 GB y que aqui se cuantiza a NVFP4 (aproximadamente 11,5 GB, reduccion al 28%). La cuantizacion se realizo con modelopt 0.48.0 sin datos de calibracion: los escalas se fijan de forma determinista (global `amax/2688`, bloque `E4M3(amax/16/(6·g))`), con FP4 E2M1 de grupo 16 y escalas de grupo FP8 E4M3.

El modelo base es huihui-ai/Huihui-Qwen4-35B-A3B-abliterated, una version abliterated (sin mecanismos de rechazo) del Qwen4-35B-A3B. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original; la model card de esta cuantizacion no aporta esos datos. La innovacion tecnica destacable de esta publicacion es el esquema de cuantizacion mixta especifico para el modelo: 30.720 matrices de expertos en NVFP4, 403 modulos densos en MXFP8, 27 modulos fc2 en W4A16 NVFP4 y 206 reglas de exclusion para mantener en precision original los componentes sensibles (embeddings, router, hyper-connection, conv1d, norms, patch_embed, pos_embed).

## Capacidades

- Generacion de texto y conversacion multi-turno con contexto muy largo (hasta 1M tokens).
- Razonamiento con modo de pensamiento, soportado por el parser `qwen4` en vLLM.
- Comprension de imagenes y texto (pipeline image-text-to-text) mediante la torre visual integrada.
- Tool calling y function calling nativos (`--enable-auto-tool-choice`, `--tool-call-parser qwen4`).
- Uso en agentes y razonamiento multi-paso, con soporte de prefix caching y chunked prefill para flujos largos.
- Decodificacion especulativa mediante cabezal MTP (3 tokens especulativos) o mediante el modelo auxiliar Dflash2.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Comportamiento "uncensored": el modelo base abliterated elimina los mecanismos de rechazo, lo que permite generar contenido que los modelos alineados rechazarian.

## Casos de uso

- Atencion al cliente automatizada con contexto largo: el modelo puede gestionar conversaciones multi-turno con historial extenso gracias a su ventana de 1.048.576 tokens y al prefix caching de vLLM, manteniendo coherencia en sesiones largas sin truncar el contexto.
- Analisis de documentos e imagenes combinados: al ser image-text-to-text, permite extraer informacion de capturas, diagramas o documentos escaneados junto con texto, integrandose en pipelines de procesamiento documental.
- Generacion de codigo y asistencia en IDE: el soporte de tool calling y el modo de razonamiento permiten integrarlo en asistentes de programacion que invocan herramientas (ejecucion de tests, busqueda en repositorios) dentro de flujos multi-paso.
- Agentes autonomos con memoria extensa: la combinacion de contexto de 1M tokens, tool calling y decodificacion especulativa lo hace adecuado para agentes que acumulan trazas largas de herramientas y necesitan razonar sobre ellas.
- Investigacion sobre alineacion y seguridad: al ser una variante abliterated, sirve para estudiar el comportamiento de modelos sin mecanismos de rechazo, comparar respuestas frente a versiones alineadas y evaluar riesgos de jailbreak.
- Despliegue en hardware de borde de gama alta: con aproximadamente 33,57 GiB de pesos en NVFP4, cabe en un DGX Spark o Jetson AGX Thor y permite servir el modelo con contexto de 1M tokens en un unico nodo, algo inviable con la version BF16.
- Servicio de inferencia con vLLM en produccion: la configuracion proporcionada (max-num-seqs 8, max-num-batched-tokens 8192, cache KV en NVFP4) esta orientada a servir peticiones concurrentes con baja latencia gracias a la decodificacion especulativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos cuantizados ocupan aproximadamente 33,57 GiB en 11 shards; el repo completo en disco es de 61,9 GB. A ello hay que sumar la cache KV en NVFP4, cuya huella depende de la longitud de contexto y del numero de secuencias concurrentes.
- GPU recomendadas: el autor propone un unico DGX Spark o Jetson AGX Thor para contexto de 1M tokens. No se especifican otras GPU, pero el esquema NVFP4 requiere hardware con soporte de FP4 (generacion Blackwell o posterior) para aprovechar la cuantizacion.
- Cabe en consumer GPU: no disponible; el tamano de pesos (mas de 33 GiB) supera la VRAM de las GPU de consumo habituales, aunque podria caber en configuraciones con offload o en GPU de consumo de 48 GB si el backend lo soporta.
- Opciones de despliegue: vLLM 0.32.0-cu130-py3.12 (imagen proporcionada por el autor) con `--trust-remote-code`, cache KV en NVFP4, chunked prefill y prefix caching. Soporta decodificacion especulativa con MTP o con el modelo Dflash2 en FP8.
- Latencia y throughput estimados: no disponibles. La configuracion de vLLM sugiere un objetivo de hasta 8 secuencias concurrentes, 16 en cola y 8192 tokens por batch, con umbral de prefill largo de 1024 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4 (este) | 35B totales / 3B activos | 1.048.576 | NVFP4 + MXFP8 + BF16 mixto | apache-2.0 | Hugging Face (142 descargas) |
| huihui-ai/Huihui-Qwen4-35B-A3B-abliterated | 35B totales / 3B activos | no disponible | BF16 (modelo base) | no disponible | Hugging Face |
| Qwen4-35B-A3B-Dflash2 | no disponible | no disponible | FP8 | no disponible | Hugging Face (modelo auxiliar de decodificacion especulativa) |

La comparativa con modelos de la misma categoria (mismo tamano o misma tarea) no esta disponible en la informacion proporcionada; los unicos modelos relacionados documentados son el modelo base abliterated y el modelo auxiliar Dflash2.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. Al ser una variante abliterated, es previsible que el modelo genere contenido que los modelos alineados rechazarian, con los riesgos asociados en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones; la cuantizacion agresiva a NVFP4 en expertos y tabla PLE puede introducir degradacion adicional respecto al modelo base (el autor reporta error relativo 0,0951 y similitud coseno 0,9955 en la tabla PLE cuantizada).
- Limitaciones de contexto o idioma: la ventana de 1M tokens esta configurada en vLLM, pero no hay datos sobre el rendimiento efectivo en contextos extremos; los idiomas soportados no estan documentados.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el modelo base abliterated puede tener condiciones propias no documentadas en esta ficha; conviene revisar la licencia del modelo huihui-ai antes de uso comercial.
- Caveats para produccion: el modelo requiere `--trust-remote-code` y una version especifica de vLLM (0.32.0-cu130); la cuantizacion NVFP4 depende de hardware con soporte FP4; el recuento de parametros no esta verificado por el autor; la model card esta mayoritariamente en chino y no documenta evaluaciones de calidad ni de seguridad.
- El modelo no incluye datos de calibracion en la cuantizacion (escalas deterministas), lo que puede afectar la precision en dominios alejados de la distribucion de pesos original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Z841973620/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated
- Modelo auxiliar de decodificacion especulativa Dflash2: https://huggingface.co/Z841973620/Qwen4-35B-A3B-Dflash2
