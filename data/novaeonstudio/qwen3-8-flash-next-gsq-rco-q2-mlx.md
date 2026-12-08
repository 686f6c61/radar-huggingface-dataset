# NovaeonStudio/Qwen3.8-Flash-Next-GSQ-RCO-Q2-mlx

## Resumen

Qwen3.8-Flash-Next-GSQ-RCO-Q2-mlx es una cuantizacion de 2 bits para MLX del modelo Qwen3.8-Flash-Next, publicada por NovaeonStudio. El modelo base es un MoE de 125.000 millones de parametros con 6.000 millones activos, 512 expertos enrutados (10 por token), una tabla de embeddings n-gram de 51.000 millones de parametros (PLE) y una cabeza MTP de 4.000 millones para decodificacion especulativa. Esta version reempaqueta los expertos enrutados del GGUF GSQ-RCO `Q2_0` de ISTA-DASLab en el formato afín de 2 bits nativo de MLX, sin perdida de los codigos cuantizados, y anade el resto de componentes desde la build de 4 bits de mlx-community.

La relevancia de esta ficha esta en que permite ejecutar un modelo de 180.000 millones de parametros en un unico Mac con Apple Silicon y unos 41 GB de RAM, manteniendo la tabla n-gram mapeada en el SSD. Es una pieza pensada para el runtime oMLX, con soporte de decodificacion especulativa MTP y cuantizacion KV TurboQuant, y no para despliegues en GPU convencionales.

La licencia es la Qwen Community License 1.0, con restricciones que conviene revisar antes de un uso comercial. El repositorio ocupa 75,6 GB y acumula 707 descargas y 4 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (atencion completa + GDN linear attention), hiper-conexiones, tabla PLE n-gram y cabeza MTP |
| Parametros totales | 179.999.981.459 (125B MoE + 51B tabla PLE + 4B cabeza MTP) |
| Parametros activos | 6B por token (10 de 512 expertos enrutados) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos enrutados 2 bits grupo 64 (GSQ-RCO Q2_0); hiper-conexiones 8 bits grupo 64; router y gates 8 bits; tabla PLE 4 bits grupo 32; MTP expertos 4 bits grupo 64 y lineales 8 bits grupo 64; resto 4 bits grupo 32 |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-license-1.0 |
| Formato de pesos | safetensors (MLX), 75,6 GB en total |

## Arquitectura y entrenamiento

El modelo base combina un transformer MoE con atencion hibrida: capas de atencion completa alternadas con capas de linear attention GDN, hiper-conexiones para el flujo residual y una tabla de embeddings n-gram (PLE) de 51.000 millones de parametros que actua como memoria asociativa externa. La cabeza MTP (Multi-Token Prediction) permite decodificacion especulativa tipo Lightning MTP con profundidad adaptativa.

Esta publicacion no entrena el modelo: es una conversion de pesos. Los 144 tensores de expertos enrutados se copian bit a bit desde el GGUF GSQ-RCO `Q2_0` de ISTA-DASLab al formato afín de 2 bits de MLX (grupo 64), cambiando solo el almacenamiento de la escala de bloque de fp16 a bf16, con una diferencia relativa de escala de como maximo un 0,2 %. El autor declara haber verificado tensor a tensor contra la funcion de referencia `dequantize_row_q2_0` de llama.cpp. Las hiper-conexiones se recuantizan desde BF16 original a 8 bits para activar los kernels fusionados de oMLX, y el resto de componentes (atencion, linear attention, expertos compartidos, router, torre de vision y tabla PLE) proviene de la build de 4 bits de mlx-community. No se dispone de datos sobre el dataset de entrenamiento original ni sobre fases de RLHF o DPO.

## Capacidades

- Generacion de texto y razonamiento, con modo de pensamiento activable mediante `enable_thinking` en el chat template.
- Procesamiento de imagen y texto (pipeline `image-text-to-text`), con torre de vision incluida en los pesos.
- Codigo y matematicas: el autor cita resultados del build GSQ-RCO `Q2_0` en AIME25 y GPQA-Diamond.
- Decodificacion especulativa mediante cabeza MTP con profundidad adaptativa.
- Cuantizacion de la cache KV con TurboQuant a 8 bits.
- Despliegue con API compatible con OpenAI a traves de oMLX.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Soporte explicito de tool calling y function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente local en un Mac de sobremesa: con unos 41 GB de RAM residentes y la tabla PLE en SSD, se puede mantener un asistente conversacional privado sin conexion en un MacBook Pro M5 Max o superior.
- Analisis de documentos con imagenes: la torre de vision permite extraer informacion de capturas, diagramas o PDF rasterizados junto con texto en una misma conversacion.
- Razonamiento matematico asistido: el build de referencia mantiene 96,67 en AIME25 a 2,40 bpw, lo que lo hace util para tutoria o verificacion de problemas paso a paso con modo de pensamiento.
- Prototipado de agentes con contexto largo: la ventana de contexto no esta documentada, pero la tabla PLE y la atencion hibrida estan disenadas para reducir el coste de memoria en secuencias largas.
- Generacion de codigo en local: adecuado para entornos con requisitos de privacidad donde no se quiere enviar codigo a la nube, siempre que se valide la calidad frente a modelos especializados.
- Investigacion sobre cuantizacion de bajo bit: el repositorio incluye los scripts de conversion en `conversion/`, lo que permite reproducir el repack y estudiar el impacto del formato afín de MLX frente a GGUF.
- Evaluacion de decodificacion especulativa: la cabeza MTP y los ajustes de profundidad permiten medir ganancias de throughput en hardware Apple Silicon.

## Benchmarks y rendimiento

El autor no publica una tabla de benchmarks propia para este checkpoint. Cita, como referencia del build GSQ-RCO `Q2_0` de ISTA-DASLab, los siguientes valores:

| Benchmark | Resultado citado (build Q2_0, 2,40 bpw) |
|---|---|
| AIME25 | 96,67 |
| GPQA-Diamond | 89,39 |
| Throughput de prompt | 3,4x frente a builds IQ con lookup table |

Rendimiento de inferencia medido por el autor en un MacBook Pro M5 Max de 128 GB con oMLX 0.7.0, pensamiento desactivado, temperatura 0,7, prompt de unos 50 tokens y 600 tokens de salida:

| Configuracion | RAM residente | Decode (tok/s) | Prefill (~7k tok, tok/s) |
|---|---|---|---|
| Tabla PLE en SSD (mmap) | ~39-41 GB | no disponible en el extracto | no disponible en el extracto |
| Tabla PLE totalmente en RAM | ~71 GB | aproximadamente +20 % sobre la configuracion anterior | no disponible en el extracto |

## Requisitos de hardware

- RAM: aproximadamente 39-41 GB con la tabla n-gram en SSD mediante mmap; unos 71 GB si se mantiene totalmente residente.
- Almacenamiento: 75,6 GB de descarga y un SSD interno rapido para el modo de offload de la tabla PLE.
- GPU: el modelo esta disenado exclusivamente para Apple Silicon (MLX). No se ha validado en A100, H100 ni RTX 4090.
- Hardware probado: MacBook Pro con M5 Max y 128 GB de memoria unificada.
- Cabe en GPU de consumo: no aplica en el sentido habitual; requiere un Mac con memoria unificada suficiente, no una GPU discreta.
- Despliegue: oMLX 0.7.0 (con mlx 0.32.2 y mlx-vlm 0.7.1) es el runtime recomendado y el unico validado para este checkpoint exacto. `mlx-vlm` 0.7.1 o superior dispone de implementacion `qwen4_exp`, pero solo se valido una etapa anterior del build.
- Ajustes recomendados: `qwen4_ple_ssd_offload: true`, `mtp_enabled: true`, `turboquant_kv_enabled: true` y `turboquant_kv_bits: 8.0`.
- Latencia y throughput: no disponibles mas alla de la tabla anterior; el autor indica que la profundidad MTP adaptativa fue la configuracion mas rapida medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NovaeonStudio/Qwen3.8-Flash-Next-GSQ-RCO-Q2-mlx | 180B totales, 6B activos | no disponible | 2 bits MLX (expertos) | qwen-community-license-1.0 | Hugging Face, MLX |
| ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF | 180B totales, 6B activos | no disponible | GSQ-RCO Q2_0 (GGUF) | no disponible | Hugging Face, llama.cpp |
| mlx-community/Qwen3.8-Flash-Next-4bit | 180B totales, 6B activos | no disponible | 4 bits MLX | no disponible | Hugging Face, MLX |
| Qwen/Qwen3.8-Flash-Next | 180B totales, 6B activos | no disponible | BF16 original | qwen-community-license-1.0 | Hugging Face |

## Limitaciones y advertencias

- Solo se ha validado con oMLX 0.7.0; otros runtimes MLX pueden no cargar correctamente las hiper-conexiones de 8 bits o la cabeza MTP.
- El modo de offload de la tabla PLE a SSD exige un SSD interno rapido; un almacenamiento lento degradara gravemente el decode.
- La cuantizacion a 2 bits de los expertos, aunque preserva los codigos GSQ-RCO, puede degradar tareas sensibles no cubiertas por AIME25 o GPQA-Diamond.
- No hay informacion publicada sobre sesgos, idiomas soportados ni tasas de alucinacion de este checkpoint.
- La licencia Qwen Community License 1.0 incluye restricciones de uso comercial; es necesario revisar el texto completo antes de desplegar en produccion.
- El modelo base y los intermedios tienen sus propias condiciones; la cadena de licencias debe verificarse para uso derivado.
- No se dispone de datos de benchmarks propios del checkpoint ni de comparaciones controladas frente a la build de 4 bits.
- El pipeline declarado es `image-text-to-text`, pero no se documentan capacidades de audio ni de video.

## Enlaces

- Hugging Face: https://huggingface.co/NovaeonStudio/Qwen3.8-Flash-Next-GSQ-RCO-Q2-mlx
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- GGUF de origen: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Build de 4 bits de referencia: https://huggingface.co/mlx-community/Qwen3.8-Flash-Next-4bit
- Runtime oMLX: https://github.com/jundot/omlx
- Paper citado (arXiv 2604.18556): https://arxiv.org/abs/2604.18556
- Paper citado (arXiv 2605.00649): https://arxiv.org/abs/2605.00649
