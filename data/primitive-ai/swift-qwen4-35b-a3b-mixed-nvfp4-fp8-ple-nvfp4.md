# primitive-ai/Swift-Qwen4-35B-A3B-mixed-NVFP4-FP8-PLE-NVFP4

## Resumen

Swift-Qwen4-35B-A3B-mixed-NVFP4-FP8-PLE-NVFP4 es una compilacion cuantizada del modelo ukisai/Swift-Qwen4-35B-A3B, un fine-tune de Qwen4-35B-A3B realizado por UkisAI. La publica primitive-ai y combina dos formatos de cuantizacion (NVFP4 y FP8) segun la capa, ademas de una tabla de embeddings n-gram cuantizada a NVFP4. El objetivo es reducir el peso del modelo de 113,7 GB en BF16 a 45,0 GB manteniendo una fidelidad alta respecto al original.

El modelo es un transformer MoE multimodal (pipeline image-text-to-text) con 35B parametros totales y 3B activos, disenado para razonamiento, tool calling y generacion de codigo. Esta pensado para servir en una unica GPU de 96 GB, como la RTX PRO 6000 Blackwell, con ventanas de contexto de 32.768 tokens y un pool KV que admite casi 4 millones de tokens.

La relevancia actual reside en que demuestra que una cuantizacion mixta agresiva (4 bits en expertos enrutados y tabla n-gram, 8 bits en capas intermedias) puede mantener la calidad del BF16 con una deriva de solo +10,47e-3 nats por token y un 95,2% de acuerdo top-1, al tiempo que duplica el throughput y reduce el espacio de VRAM a menos de la mitad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe) con capa MTP e hiper-conexiones |
| Parametros totales | 35B (recuento sin verificar) |
| Parametros activos | 3B |
| Longitud de contexto | 32.768 tokens en la configuracion medida |
| Tipos de cuantizacion | Mixta: NVFP4 (E2M1 con escala E4M3 por 16 valores y escala global FP32) y FP8 (escalas por canal, activaciones FP8 dinamicas por token); resto en BF16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (compressed-tensors), para vLLM |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) con 35B parametros totales y 3B activos, desarrollado por Qwen y afinado por UkisAI. Incluye una capa de prediccion multi-token (MTP) para decodificacion especulativa, hiper-conexiones, expertos compartidos, routers y un codificador de vision. La variante aqui descrita no reentrena el modelo: aplica una receta de cuantizacion post-entrenamiento sobre el release BF16.

La receta mixta asigna formatos por capa: las capas 10-29 almacenan pesos en FP8 con escalas por canal y activaciones FP8 dinamicas por token; las capas 0-9 y 30-39 almacenan pesos en NVFP4 con activaciones BF16. La tabla de embeddings n-gram de 20B parametros se cuantiza a NVFP4 desde la tabla BF16 original. El resto de componentes (atencion, expertos compartidos, routers, hiper-conexiones, capa MTP, embeddings, LM head y codificador de vision) permanece en BF16 e identico byte a byte al release. No se dispone de informacion sobre el volumen de tokens de entrenamiento ni sobre el uso de RLHF/DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento con modo thinking y esfuerzo de razonamiento configurable (`reasoning_effort`, incluido "xhigh").
- Tool calling y function calling nativos, con parser `qwen4` en vLLM y soporte de `--enable-auto-tool-choice`.
- Razonamiento multi-paso y uso como agente, con separacion del razonamiento en la salida.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el codificador de vision incluido en BF16.
- Decodificacion especulativa mediante la capa MTP (3 tokens borrador), con aceptacion de 2,8-2,95 tokens por paso.
- Capacidad de abstenerse cuando no dispone de informacion suficiente (metrica "abstain" de 65,8 en la suite del autor).
- Capacidades multilingues: no disponible.

## Casos de uso

- Atencion al cliente automatizada: con 32.768 tokens de contexto y un pool KV de casi 4 millones de tokens, puede mantener conversaciones multi-turno largas y recuperar historial sin truncar.
- Generacion de codigo en produccion: el soporte de tool calling y el parser `qwen4` permiten integrarlo en pipelines de CI/CD para revision de parches, generacion de tests o llamadas a herramientas externas.
- Agentes autonomos multi-paso: la combinacion de razonamiento separado, tool calling y MTP permite cadenas de decisiones con latencia reducida (2.410 tok/s a concurrencia 32 con especulacion).
- Asistente documental multimodal: al aceptar entrada image-text-to-text, puede procesar capturas, diagramas o documentos escaneados junto con texto.
- Despliegue en una sola GPU de 96 GB: cabe en una RTX PRO 6000 Blackwell con margen para ventanas de 32K y alta concurrencia, util para equipos con hardware limitado.
- Servicio de inferencia de alto throughput: 952 tok/s a concurrencia 32 en una tarjeta lo hace adecuado para backends con muchos usuarios simultaneos.
- Razonamiento con esfuerzo configurable: permite ajustar `reasoning_effort` por peticion para equilibrar coste y calidad en tareas de analisis.

## Benchmarks y rendimiento

Datos medidos por el autor en una RTX PRO 6000 Blackwell (96 GB), con thinking activado, temperatura 0,6, top_p 0,95, top_k 20, presupuesto de 16.384 tokens y concurrencia 32. La suite de conocimiento tiene 1.170 items y la de tool calling 200 items.

| Build | Formato | Tamano | Deriva (x10^-3 nats/token) | Acuerdo top-1 | Conocimiento | Tool calls | Abstenerse | Finalizados | tok/s @1 | tok/s @32 |
|---|---|---|---|---|---|---|---|---|---|---|
| Swift-Qwen4-35B-A3B BF16 (UkisAI) | BF16 | 113,68 GB | 0 (referencia) | 100% | 92,2 | 81,5 | 64,2 | 99,7% | 138,6 | 693 |
| Esta build (mixta NVFP4/FP8) | Mixta | 45,0 GB | +10,47 | 95,2% | 92,2 | 83,1 | 65,8 | no disponible | 158,0 | 952 |

Con la configuracion completa de vLLM (parsers y MTP con 3 tokens borrador) el autor reporta 283 tok/s en un solo stream y 2.410 tok/s a concurrencia 32 sobre prompts reales con thinking activado y 384 tokens generados.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 45,0 GB en disco; en una tarjeta de 96 GB con ventana de 32.768 tokens el pool KV admite 3.957.167 tokens.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB) es la plataforma medida. No se han publicado pruebas en A100, H100 ni otras GPU.
- GPU de consumo: no hay datos que confirmen que quepa en tarjetas de 24 GB o 48 GB; el tamano del repo (45 GB) lo hace inviable en GPUs de consumo de 24 GB.
- Despliegue: imagen `vllm/vllm-openai:qwen4` con `--trust-remote-code`, `--kv-cache-dtype nvfp4`, `--attention-config.indexer_kv_dtype fp8` y `--speculative-config` con metodo MTP. En SGLang requiere la imagen `lmsysorg/sglang:qwen4` mas el overlay `sglang/qwen4_exp.py` o la PR sgl-project/sglang#41624.
- Memoria de host: la imagen de vLLM mantiene la tabla n-gram en memoria del host por defecto (unos 11,5 GB).
- Latencia y throughput: 158,0 tok/s en un solo stream y 952 tok/s a concurrencia 32 sin especulacion; con MTP, 283 tok/s y 2.410 tok/s respectivamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano | Licencia | Rendimiento |
|---|---|---|---|---|---|
| Esta build (mixta NVFP4/FP8) | 35B totales / 3B activos | 32.768 | 45,0 GB | apache-2.0 | Conocimiento 92,2; tool calls 83,1; 952 tok/s @32 |
| Swift-Qwen4-35B-A3B BF16 (UkisAI) | 35B totales / 3B activos | 32.768 | 113,68 GB | apache-2.0 | Conocimiento 92,2; tool calls 81,5; 693 tok/s @32 |
| Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | no disponible | no disponible | no disponible |
| Qwen4-35B-A3B-mixed-NVFP4-FP8-PLE-NVFP4 (primitive-ai) | 35B totales / 3B activos | no disponible | no disponible | apache-2.0 | misma receta de cuantizacion, sin datos publicados en la informacion disponible |

## Limitaciones y advertencias

- La cuantizacion introduce una deriva de +10,47e-3 nats por token respecto al BF16; el acuerdo top-1 es del 95,2%, por lo que un 4,8% de las predicciones difieren de la referencia.
- No se han publicado datos sobre sesgos del modelo base ni del fine-tune.
- Riesgo de alucinacion inherente a los modelos de lenguaje; la metrica de abstenerse (65,8) indica que no siempre reconoce sus limites.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingue.
- La integracion con SGLang requiere un overlay manual o una PR no fusionada; la imagen oficial no carga la tabla n-gram NVFP4 tal cual.
- El recuento de parametros no esta verificado; no debe usarse para inferir tamano de pesos ni VRAM.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del fine-tune de UkisAI.
- El rendimiento medido corresponde exclusivamente a una RTX PRO 6000 Blackwell; en otras GPU puede variar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/primitive-ai/Swift-Qwen4-35B-A3B-mixed-NVFP4-FP8-PLE-NVFP4
- Modelo base (UkisAI): https://huggingface.co/ukisai/Swift-Qwen4-35B-A3B
- Build de referencia de primitive-ai: https://huggingface.co/primitive-ai/Qwen4-35B-A3B-mixed-NVFP4-FP8-PLE-NVFP4
- PR de SGLang para tablas NVFP4: https://github.com/sgl-project/sglang/pull/41624
- Web del autor: https://primitive.com
