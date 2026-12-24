# RadixArk/GLM-5.4-INT8

## Resumen

GLM-5.4-INT8 es la version cuantizada a 8 bits del checkpoint multimodal GLM-5.4 de zai-org, publicada por RadixArk. Se trata de un modelo de tipo mezcla de expertos (MoE) con 753.985.860.610 parametros y una torre de vision integrada, destinado a generacion de texto y comprension imagen-texto en contexto conversacional. La cuantizacion emplea el esquema W8A8 per-channel INT8 en formato `compressed-tensors`, con activaciones dinamicas simetricas por token.

El modelo resuelve el problema del coste de memoria y de ancho de banda del checkpoint original en FP8 por bloques de 128 (704,99 GiB), manteniendo en BF16/FP32 los componentes sensibles a precision: torre de vision, embeddings, normalizaciones, compuertas de enrutamiento de expertos y `lm_head`. La relevancia actual radica en su longitud de contexto nativa de 1.048.576 tokens, su arquitectura de bucle con 106 segmentos efectivos y el soporte nativo de SGLang con decodificacion especulativa EAGLE y parsers de razonamiento y de llamadas a herramientas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con bucle (GlmLoopForConditionalGeneration), atencion MLA y indexadores dispersos DSA; 78 capas fisicas mas 1 capa de borrador NextN/MTP integrada |
| Parametros totales | 753.985.860.610 |
| Parametros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | W8A8 per-channel INT8 (pesos INT8 simetricos por canal de salida con `weight_scale` FP32 de forma `[N, 1]` y activaciones INT8 dinamicas simetricas por token); torre de vision, embeddings, normas, compuertas y `lm_head` conservados en BF16/FP32 |
| Idiomas soportados | no disponible |
| Licencia | MIT, heredada del modelo base zai-org/GLM-5.4 |
| Formato de pesos | safetensors (142 shards, formato `pt`), metadatos `compressed-tensors` con `quant_method: "compressed-tensors"` y `format: "int-quantized"` |

Datos adicionales de la ficha: tamano del repositorio 757,6 GB; carga tensorial de 705,54 GiB (705,55 GiB en disco); 59.044 proyecciones lineales cuantizadas; 892 tensores preservados en alta precision; 256 expertos enrutados por capa MoE.

## Arquitectura y entrenamiento

El modelo es un transformer multimodal con mezcla de expertos y mecanismo de bucle. Cuenta con 78 capas fisicas y una capa de borrador NextN/MTP integrada, lo que da lugar a 106 segmentos efectivos de bucle. Cada capa MoE dispone de 256 expertos enrutados; hay 76 capas MoE en total (75 capas de tronco, de la 3 a la 77, mas 1 capa de borrador MTP en la posicion 78). La atencion usa MLA (multi-head latent attention) y se apoya en indexadores dispersos DSA para la seleccion de contexto disperso, lo que resulta coherente con la ventana nativa de 1.048.576 tokens.

La cuantizacion cubre las 59.044 proyecciones lineales: 58.368 proyecciones de expertos enrutados (76 capas x 256 expertos x 3 matrices `gate_proj`, `up_proj`, `down_proj`) y 676 proyecciones no enrutadas (capas MLP densas 0 a 2, proyecciones `q`, `kv` y `o` de la atencion MLA, proyecciones de los indexadores DSA y todos los `shared_experts`). Se aplica cuantizacion simetrica por canal de salida con `scale = clamp(absmax / 127, finfo(fp32).eps)` y redondeo al mas cercano limitado a `[-127, 127]`. Una auditoria estructural reporta 142 de 142 shards verificados, 0 claves `_scale_inv` residuales y 0 valores no finitos tras descompresion y recuantizacion en FP32.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni sobre fases de RLHF o DPO. Tampoco se detallan innovaciones de entrenamiento adicionales a las estructurales ya descritas.

## Capacidades

- Generacion de texto conversacional con plantilla de chat propia (`chat_template.jinja`).
- Comprension multimodal imagen-texto: el checkpoint va etiquetado con el pipeline `image-text-to-text` e incluye torre de vision y fusionador (`model.visual.*`) en precision original.
- Contexto muy largo de hasta 1.048.576 tokens, con atencion MLA y indexadores dispersos DSA disenados para prellenado extenso.
- Razonamiento en modo estricto: la configuracion de despliegue de SGLang activa `--reasoning-parser auto`, lo que indica soporte de bloques de pensamiento, aunque la model card no detalla la sintaxis concreta.
- Llamadas a herramientas y funciones: soportadas en SGLang mediante `--tool-call-parser auto`.
- Decodificacion especulativa con EAGLE y capa de borrador NextN/MTP integrada.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` del Hub).

## Casos de uso

- Analisis de repositorios completos: con 1.048.576 tokens de contexto y prellenado con paralelismo de contexto (`--enable-prefill-cp --cp-strategy interleave`), el modelo puede indexar un monorepo entero o una coleccion de documentos tecnicos sin trocear.
- Atencion al cliente multimodal de largo recorrido: gestion de conversaciones multi-turno con historial extenso e imagenes adjuntas (capturas, facturas, fotos de producto), manteniendo la precision de la torre de vision al estar en BF16.
- Agente con herramientas en produccion: el soporte de `tool-call-parser` y el parser de razonamiento permiten orquestar agentes que encadenan busquedas, ejecucion de codigo y llamadas a APIs con trazas de pensamiento separadas.
- Revision de documentacion tecnica y legal: extraccion y comparacion de clausulas o especificaciones a lo largo de miles de paginas, aprovechando el contexto nativo sin recuperacion por fragmentos.
- Analisis de imagenes medicas o industriales asistido: la torre de vision sin cuantizar permite inspeccion visual de equipos, tableros o imagenes de calidad junto a informes textuales largos.
- Inferencia de alto rendimiento en cluster: despliegue con SGLang, `--tp-size 16 --ep-size 16 --attn-dp-size 16 --enable-dp-lm-head` y KV cache en bfloat16, reduciendo el coste por token frente al checkpoint FP8 de origen.
- Evaluacion comparativa de cuantizacion: util como referencia para medir la perdida de calidad de W8A8 per-channel frente al modelo base por bloques de 128 en tareas de razonamiento y vision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el peso INT8 ocupa 705,54 GiB, por lo que se requiere un conjunto de GPUs con al menos esa capacidad agregada, mas margen para la KV cache, las activaciones y los 892 tensores BF16/FP32 preservados.
- GPU recomendadas: clusters de H100 de 80 GB en configuracion de 16 GPUs (por ejemplo, 8 nodos de 2 GPU o 2 nodos de 8 GPU) para TP=16 y EP=16 segun el ejemplo oficial de SGLang. No cabe en A100 de 40 GB ni en GPUs de consumo.
- GPU de consumo: no es viable. Ni siquiera 4 x RTX 4090 (96 GB totales) cubririan el checkpoint.
- Opciones de despliegue: SGLang es el runtime documentado (`--quantization w8a8_int8`, `--tp-size 16`, `--ep-size 16`, `--attn-dp-size 16`, `--enable-dp-lm-head`, `--kv-cache-dtype bfloat16`). Parametros de decodificacion especulativa recomendados: `--speculative-algorithm EAGLE --speculative-num-steps 2 --speculative-eagle-topk 1 --speculative-num-draft-tokens 3`. Para contexto largo: `--enable-prefill-cp --attn-cp-size 16 --cp-strategy interleave`. La model card no menciona vLLM ni llama.cpp; el formato `compressed-tensors` es compatible con librerias que lo soporten, pero no se documentan.
- Latencia y throughput: no disponible. La decodificacion especulativa con 2 pasos, top-k 1 y 3 tokens de borrador sugiere optimizacion de la latencia de generacion, pero no se publican medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| RadixArk/GLM-5.4-INT8 | 753.985.860.610 | 1.048.576 | W8A8 per-channel INT8 | MIT (heredada) | 705,54 GiB, 142 shards, vision en BF16 |
| zai-org/GLM-5.4 | no disponible | 1.048.576 | FP8 por bloques de 128 | MIT | 704,99 GiB, checkpoint base |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de otros modelos MoE multimodales de este orden de magnitud en la informacion proporcionada |

Los metadatos del Hub indican una longitud de contexto nativa identica en ambos checkpoints, y el autor del quant reporta conservar byte a byte el tokenizador, la plantilla de chat y los archivos de configuracion del modelo base.

## Limitaciones y advertencias

- Licencia: el repositorio no declara campo de licencia en el Hub, si bien la model card afirma heredar la licencia MIT de zai-org/GLM-5.4. Conviene verificar la licencia del modelo base antes de un uso comercial.
- Idiomas soportados: no declarados en la ficha del Hub; no se puede asumir cobertura multilingue sin evaluarla.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni de tasas de alucinacion para esta version cuantizada.
- Precisión numerica: la cuantizacion W8A8 introduce error en las proyecciones lineales; las tareas sensibles a precision (matematicas, vision de detalle) pueden degradarse respecto al checkpoint FP8 original, y no hay datos publicados que cuantifiquen esa perdida.
- Requisitos de infraestructura: 705,54 GiB de pesos y 142 shards implican un despliegue exclusivamente multi-GPU de datacenter; el checkpoint no es ejecutable en hardware de consumo.
- Ecosistema limitado: el unico runtime documentado es SGLang con la ruta `w8a8_int8`; no se ofrecen recetas para vLLM, TGI, llama.cpp ni Ollama.
- Repositorio reciente: subido el 23 de diciembre de 2026 con 0 descargas y 3 likes en el momento de la consulta, por lo que apenas existe validacion comunitaria de la calidad del quant.
- Uso de `--trust-remote-code`: la receta oficial lo requiere, lo que implica ejecutar codigo del autor del modelo; conviene revisarlo en despliegues controlados.
- Especificidad del despliegue: las recetas de contexto largo dependen de `--enable-prefill-cp` y `--cp-strategy interleave` con CP=16, de modo que configuraciones menores no estan validadas.

## Enlaces

- Repositorio del checkpoint: https://huggingface.co/RadixArk/GLM-5.4-INT8
- Modelo base: https://huggingface.co/zai-org/GLM-5.4
- Documentacion de SGLang (runtime recomendado): no disponible en la informacion proporcionada
- Papers, blogs, demos y repositorios adicionales: no disponible
