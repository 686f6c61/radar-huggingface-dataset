# Plebestrian/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-D8H-GGUF

## Resumen

Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-D8H-GGUF es una cuantizacion GGUF personalizada del modelo abliterado SC117/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO, derivado a su vez del fine-tune Swift-Qwen4-35B-A3B de UkisAI sobre Qwen4-35B-A3B. La publica el usuario Plebestrian como proyecto de aficionado y combina dos modificaciones: la abliteracion de SC117 (eliminacion del comportamiento de rechazo mediante edicion de 78 tensores en capas 8-33) y la sustitucion de las capas densas, la cabeza de salida y la capa MTP por variantes en Q8_0 (la receta "D8H").

El objetivo declarado es el rendimiento en GPU Tesla P100 de 16 GB. En esa tarjeta, con Strata 0.2.38 y contexto de 256k, el autor reporta aproximadamente 102 tokens/s en promedio (chat ~100, relato ~85, codigo nuevo ~117, edicion de un fichero de 30k tokens ~106) y unas 1.130 tokens/s de lectura de prompt. El repositorio ocupa 97,0 GB e incluye, ademas del modelo y sus shards, un Q8_0 reconstruido de referencia.

La relevancia es acotada: es una optimizacion muy especifica para hardware Pascal sin `dp4a` ni tensor cores. En GPUs mas modernas el autor recomienda usar directamente los quants abliterados de SC117 o versiones de mayor precision (en una RX 6600 XT este D8H resulta ~8,5% mas lento que el IQ3_S de SC117). Con 5.703 descargas y 1 like en el momento de la consulta, es una pieza de nicho, no un modelo generalista. El modelo es MoE de 35B con ~3B activos segun su nombre, aunque el peso completo reportado por el Hub es de 56.376.690.560 parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capas recurrentes/SSM (`ssm_out`), atencion clásica (`attn_output`), shared experts, routed experts y una capa MTP (`blk.40`) para decodificacion especulativa |
| Parametros totales | 56.376.690.560 segun metadatos del Hub (la denominacion comercial indica 35B); incluye tabla PLE por capa en BF16 |
| Parametros activos | aproximadamente 3B (segun el sufijo A3B del nombre; no hay ficha tecnica oficial en el repo) |
| Longitud de contexto | 256k tokens (configuracion citada en las pruebas del autor) |
| Tipos de cuantizacion | Mezcla GSQ-RCO: IQ3_S como base, Q8_0 en proyecciones densas (attn_qkv_gate, attn_q, attn_output, ssm_out), Q8_0 en `output.weight`, Q8_0 en `blk.2.ffn_down_exps`, Q8_0 en `blk.40`, tabla PLE en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Other con nombre `mixed-per-file`; fichero de licencias por archivo en LICENSES/README.md. El autor remite a Apache 2.0 secciones 7 y 8 para la exencion de garantias |
| Formato de pesos | GGUF en dos shards por variante (D8H y Q8_0); el D8H ocupa 17,8 GB + 41 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen4-35B-A3B: un transformer disperso (MoE) en el que cada bloque combina proyecciones de atencion, proyecciones recurrentes tipo SSM (`ssm_out`), expertos compartidos y expertos enrutados por `ffn_down_exps`. El nombre del fichero confirma que conviven capas de atencion y recurrentes, y que existe una capa MTP (multi-token prediction) en el bloque 40 empleada para decodificacion especulativa. La denominacion D8H indica que las capas densas y la cabeza se llevan a Q8_0 frente a los bits bajos del IQ3_S original.

No hay informacion disponible sobre el dataset de entrenamiento, numero de tokens, composicion, ni si hubo RLHF o DPO en Swift-Qwen4-35B-A3B ni en Qwen4. Lo que si esta documentado es el proceso de post-procesado. Primero, UkisAI publica Swift-Qwen4-35B-A3B como un fine-tune de Qwen4-35B-A3B orientado a razonar con menos tokens. Despues, se cuantiza con el tipo de asignacion GSQ-RCO de ISTA-DASLab, copiando los tensores no modificados de los ficheros publicados por ISTA. Sobre esa cuantizacion, SC117 aplica abliteracion editando 78 tensores en las capas 8-33: 26 `ssm_out`/`attn_output`, 26 proyecciones down de expertos compartidos y 26 de expertos enrutados, con dos direcciones por capa y tipo de tensor, aplicadas a fuerzas 1,75 y 1,50.

Plebestrian reconstruye las versiones Q8_0 de esos tensores partiendo del BF16 original de Swift y aplicando la edicion de SC117, verifica el metodo contra el LoRA publicado por SC117 para Qwen4 regular y sustituye 74 proyecciones densas, la cabeza de salida (de Q6_K a Q8_0), `blk.2.ffn_down_exps` (de IQ2_S a Q8_0) y la capa MTP (de Q4_K a Q8_0). Como los routers, el embedding de tokens y los expertos no editados son identicos byte a byte a los GSQ-RCO de ISTA, el orden de expertos se mantiene y el perfil de expertos y el vocabulario de borrador del Qwen4 D8H son reutilizables. El autor advierte que en dos tensores de baja precision (`blk.27.attn_output` y `blk.33.ssm_out`) las direcciones estimadas pueden desviarse unos 20 grados, lo que dejaria la edicion de esos dos tensores aproximadamente un 45-50% incorrecta.

## Capacidades

- Generacion de texto conversacional multiturno, con soporte nativo de contexto largo (hasta 256k tokens en la configuracion probada).
- Razonamiento con modo de pensamiento mas corto que Qwen4 estandar, por el fine-tune Swift; el autor pide no reproducir las etiquetas think en prompts de salida si se quiere controlar el formato.
- Generacion de codigo y edicion de ficheros grandes: el autor mide tareas de escritura de codigo nuevo y de edicion de un fichero de 30k tokens.
- Escritura creativa y relatos largos, medidos especificamente por el autor (~85 t/s en relato).
- Decodificacion especulativa mediante la capa MTP incluida en el bloque 40, cuantizada a Q8_0.
- Comportamiento sin rechazo (abliterado): el modelo puede responder a peticiones que otros modelos rechazan.
- Capacidades de tool calling, agentes, vision, audio y multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia en servidores con Tesla P100 de 16 GB: es el escenario para el que se construyo la receta; con Strata 0.2.38 y 256k de contexto rinde ~102 t/s de media, lo que permite servir un MoE de ~35B en hardware Pascal sin `dp4a`.
- Edicion de codigo sobre ficheros de 30k tokens: el modelo lee prompts largos a ~1.130 t/s y edita a ~106 t/s, adecuado para tareas tipo refactor de fichero completo sin trocear manualmente.
- Generacion de codigo en lotes sin GPU moderna: en casos donde solo hay P100, el D8H supera al IQ3_S de SC117 un 18% en escritura de codigo y un 17% en edicion de ficheros largos.
- Escritura creativa asistida de relatos largos: ~85 t/s en tareas de narracion con contexto extendido, util en entornos con restricciones de memoria de 16 GB.
- Investigacion sobre abliteracion y alineacion: el repo publica tanto el D8H como un Q8_0 reconstruido de referencia, con medidas de tasa de rechazo y divergencia KL, lo que sirve para estudiar el efecto de retirar el comportamiento de rechazo.
- Evaluacion de cuantizacion mixta GSQ-RCO: el paquete permite comparar IQ3_S con Q8_0 en capas densas y medir el impacto en divergencia KL (~5% mas cerca de un Q8_0 abliterado segun el autor).
- Despliegue en entornos sin tensor cores: para GPUs muy antiguas o aceleradores que solo aprovechan kernels de bajo bit mal optimizados, la mezcla D8H evita los cuellos de botella de las capas densas en baja precision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Las unicas metricas son mediciones de velocidad y divergencia del autor, realizadas en una sola maquina:

| Metrica | Valor (D8H, P100 16 GB, Strata 0.2.38, contexto 256k) |
|---|---|
| Velocidad media de generacion | ~102 t/s |
| Chat | ~100 t/s |
| Relato | ~85 t/s |
| Codigo nuevo | ~117 t/s |
| Edicion de fichero de 30k tokens | ~106 t/s |
| Lectura de prompt (30k tokens) | ~1.130 t/s |
| Mejora frente al IQ3_S abliterado de SC117 | +18% global (chat +15%, relato +24%, codigo +18%, edicion +17%) |
| Divergencia KL frente a Q8_0 abliterado | ~5% mejor que el IQ3_S base |
| Rendimiento en RX 6600 XT | ~8,5% mas lento que el IQ3_S de SC117 |

## Requisitos de hardware

- VRAM estimada: el D8H ocupa 17,8 GB + 41 GB en disco (58,8 GB en total por los dos shards del modelo; el repo completo son 97,0 GB incluyendo el Q8_0 de referencia). El autor lo ejecuta en una Tesla P100 de 16 GB, lo que implica offloading o carga por capas y no una residencia completa en VRAM.
- GPU objetivo: Tesla P100 de 16 GB; es la configuracion sobre la que se hicieron todas las mediciones.
- GPU recomendadas: para uso general, el autor recomienda GPUs con `dp4a` o tensor cores usando los quants abliterados de SC117 o versiones de mayor precision; este D8H no esta optimizado para ellas.
- GPU de consumo: no hay datos de RTX 4090, 3090 u otras. El unico dato de consumo es una RX 6600 XT, donde el D8H es ~8,5% mas lento que el IQ3_S de SC117.
- Opciones de despliegue: Strata 0.2.38 (y posteriores, incluida `68d642db5`, que anade soporte de proyecciones `ffn_down_exps` IQ2_S) es el motor usado y el que aprovecha la capa MTP y el perfil de expertos; el formato GGUF permite teoricamente llama.cpp y Ollama, pero no hay pruebas publicadas en el repo.
- Latencia y throughput: ~102 t/s de generacion media y ~1.130 t/s de lectura de prompt en P100 con contexto 256k; latencia por token no reportada de forma desglosada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Plebestrian/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-D8H-GGUF | 56.376.690.560 en pesos (denominado 35B-A3B) | 256k | ~102 t/s medios en P100 16 GB | Other (`mixed-per-file`) | Hugging Face, 5.703 descargas, 1 like |
| SC117/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF | mismo modelo base, IQ3_S | no disponible | 18% mas lento que este D8H en P100; ~8,5% mas rapido en RX 6600 XT | no disponible (visible: `other`) | Hugging Face |
| ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF | mismo modelo base, GSQ-RCO sin abliterar | no disponible | no disponible | no disponible | Hugging Face |
| Plebestrian/Qwen4-35B-A3B-GSQ-RCO-IQ3_S-D8H-P100-GGUF | Qwen4-35B-A3B regular con la misma receta D8H | no disponible | misma metodologia de optimizacion para P100; composicion de expertos compartida | no disponible | Hugging Face |

## Limitaciones y advertencias

- Modelo abliterado: se elimina el comportamiento de rechazo editando 78 tensores, por lo que puede responder a peticiones que otros modelos rechazan. El autor declina cualquier responsabilidad sobre contenido generado, danoso o ilegal, y remite a Apache 2.0 secciones 7 y 8.
- Reconstruccion parcial: los tensores Q8_0 de una parte de la abliteracion (26 tensores densos) son una reconstruccion del autor, no la edicion original de SC117. Ni SC117 ni UkisAI elaboraron ni aprobaron estos ficheros.
- Error conocido de abliteracion: en `blk.27.attn_output` y `blk.33.ssm_out` las direcciones estimadas pueden estar ~20 grados desplazadas, lo que supone que la edicion de esos tensores sea aproximadamente un 45-50% incorrecta.
- Mediciones en una sola maquina: todas las cifras de velocidad y divergencia provienen de una unica configuracion (P100 16 GB, Strata 0.2.38, 256k), por lo que no son extrapolables.
- Codigo no revisado: los scripts y el parche de Strata son en su mayor parte "vibe coded" con Claude y no se han revisado linea a linea, segun el propio autor.
- Licencia no estandar: `other` con nombre `mixed-per-file`; hay que revisar LICENSES/README.md porque las condiciones pueden variar entre ficheros, y esto afecta al uso comercial.
- Riesgo de alucinacion: no cuantificado; la model card no incluye evaluaciones de fidelidad ni de seguridad, solo tasa de rechazo del Q8_0 de referencia.
- Sin datos de idiomas, tool calling, agentes ni evaluaciones de capacidad; no conviene asumir esas funciones sin verificacion propia.
- Incompatibilidad de optimizacion: el D8H empeora el rendimiento frente al IQ3_S en GPUs con kernels modernos, como muestran los datos de la RX 6600 XT.
- El repositorio ocupa 97,0 GB e incluye un Q8_0 reconstruido sin pruebas de capacidad propias; su tasa de rechazo si esta medida.

## Enlaces

- Ficha del modelo: https://huggingface.co/Plebestrian/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-D8H-GGUF
- Base abliterada de SC117: https://huggingface.co/SC117/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Modelo base Swift: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Cuantizacion Swift GSQ-RCO: https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B-GSQ-RCO-GGUF
- Qwen4 D8H regular del mismo autor: https://huggingface.co/Plebestrian/Qwen4-35B-A3B-GSQ-RCO-IQ3_S-D8H-P100-GGUF
- Metodologia y pruebas: TESTING.md (en el repositorio)
- Ajuste de rendimiento en P100: https://huggingface.co/Plebestrian/Qwen4-35B-A3B-GSQ-RCO-IQ3_S-D8H-P100-GGUF/blob/main/TUNING-P100.md
- Licencias por fichero: https://huggingface.co/Plebestrian/Swift-Qwen4-35B-A3B-abliterated-GSQ-RCO-D8H-GGUF/blob/main/LICENSES/README.md
- Motor de inferencia Strata: https://github.com/Niko1221/Strata
