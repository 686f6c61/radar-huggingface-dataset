# primitive-ai/Qwen4-35B-A3B-mixed-NVFP4-FP8-PLE-NVFP4

## Resumen

Qwen4-35B-A3B-mixed-NVFP4-FP8-PLE-NVFP4 es una compilacion cuantizada del modelo base Qwen/Qwen4-35B-A3B, publicada por primitive-ai. Se trata de una mezcla de precisiones: los expertos enrutados de las capas 10 a 29 se almacenan en FP8 con escalas por canal, mientras que las capas 0-9 y 30-39 usan NVFP4 (E2M1 con escala E4M3 por cada 16 valores y una escala global FP32). Ademas, la tabla de embeddings n-gram de 20.000 millones de parametros se cuantiza a NVFP4. El resto de componentes (atencion, expertos compartidos, routers, hiperconexiones, capa MTP, embeddings, LM head y encoder de vision) permanece en BF16.

El objetivo de esta build es reducir el peso de 113,65 GB del release BF16 a 45,0 GB, permitiendo desplegar el modelo en una unica GPU de 96 GB con una ventana de 32.768 tokens y una reserva de KV cache de 3.957.167 tokens (frente a 1.331.415 del BF16). Es relevante para quienes necesitan servir un MoE multimodal de ~38.500 millones de parametros totales en hardware de una sola tarjeta sin renunciar a tool calling, modo thinking ni decodificacion especulativa MTP.

La deriva medida respecto a BF16 es de +12,67x10^-3 nats por token, con una concordancia top-1 del 95,1%, lo que indica una degradacion acotada y cuantificable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) multimodal image-text-to-text, con capa MTP e hiperconexiones |
| Parametros totales | 38.529.968.787 (38,53 mil millones) |
| Parametros activos | 3 mil millones (A3B, segun denominacion del modelo base) |
| Longitud de contexto | 32.768 tokens (configuracion de despliegue documentada) |
| Tipos de cuantizacion | Mixta: FP8 (W8, escalas por canal, activaciones FP8 dinamicas por token) en capas 10-29; NVFP4 (W4A16, E2M1 con escala E4M3 por 16 valores y escala global FP32) en capas 0-9 y 30-39; tabla n-gram en NVFP4; resto BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), compatible con vLLM y SGLang (con parche) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos (MoE) multimodal con capacidad image-text-to-text. La build cuantizada conserva intactos en BF16 los componentes sensibles: atencion, expertos compartidos, routers, hiperconexiones, capa MTP (multi-token prediction), embeddings, LM head y encoder de vision. Solo se cuantizan los expertos enrutados y la tabla de embeddings n-gram. La eleccion de dos formatos por capas (FP8 en el rango central 10-29 y NVFP4 en los extremos 0-9 y 30-39) sugiere una estrategia de compromiso entre calidad y tamano, reservando mayor precision para las capas intermedias.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en la informacion proporcionada. La model card si documenta el uso de decodificacion especulativa MTP con 3 tokens draft y un parser de razonamiento qwen4 que separa el modo thinking. El KV cache en NVFP4 es el formato para el que Qwen entreno el modelo, segun el autor.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activable y parser de razonamiento dedicado.
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias al encoder de vision conservado en BF16.
- Tool calling y function calling con parser qwen4 y auto-tool-choice en vLLM.
- Razonamiento multi-paso y comportamiento agentico, con soporte de decodificacion especulativa MTP (3 tokens draft).
- Capacidad de abstenerse (metrica "abstain" de 66,7 en la suite del autor).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Conocimiento medido en suite de 1.170 items (puntuacion 92,4).

## Casos de uso

- Atencion al cliente automatizada: con 32.768 tokens de contexto y una KV cache de casi 4 millones de tokens en una sola tarjeta, el modelo puede gestionar conversaciones multi-turno largas y multiples sesiones concurrentes con tool calling para consultar sistemas internos.
- Generacion de codigo en produccion: el soporte de tool calling y el parser qwen4 permiten integrarlo en pipelines de CI/CD para revision de parches, generacion de tests y consulta de documentacion via funciones.
- Agentes autonomos multi-paso: la capa MTP con 3 tokens draft y el modo thinking habilitan bucles de razonamiento y accion con latencia reducida (157,8 tok/s en un solo stream, 962 tok/s a concurrencia 32).
- Analisis de documentos con imagenes: al conservar el encoder de vision en BF16, puede procesar capturas, diagramas o formularios junto con texto para extraccion estructurada.
- Asistente de investigacion con contexto largo: la ventana de 32.768 tokens y la reserva de KV cache permiten cargar articulos completos o transcripciones extensas sin truncar.
- Despliegue en una sola GPU para prototipado y evaluacion: al caber en una RTX PRO 6000 Blackwell de 96 GB, sirve para validar cargas agenticas antes de escalar a infraestructura mayor.
- Clasificacion y enrutamiento con absteccion: la metrica de abstenerse (66,7) lo hace util en triaje donde debe reconocer cuando no sabe responder.

## Benchmarks y rendimiento

Mediciones del autor sobre una RTX PRO 6000 Blackwell (96 GB), suite de conocimiento de 1.170 items y de tool calling de 200 items, temperatura 0,6 / top_p 0,95 / top_k 20 con thinking y presupuesto de 16.384 tokens, concurrencia 32. Throughput con 8K de entrada y 512 de salida.

| Build | Formato | Tamano | Deriva (x10^-3 nats/token) | Concordancia top-1 | Conocimiento | Tool calls | Abstenerse | Tok/s @1 | Tok/s @32 |
|---|---|---|---|---|---|---|---|---|---|
| Qwen4-35B-A3B BF16 (release de Qwen) | BF16 | 113,65 GB | 0 (referencia) | 100% | 92,1 | 83,1 | 66,7 | 139,0 | 700 |
| NVFP4, tabla NVFP4 | NVFP4 W4A4 + tabla NVFP4 | 37,92 GB | +34,01 | 93,5% | 92,6 | 82,1 | 68,3 | 148,2 | 1.073 |
| Esta build (mixed NVFP4/FP8, tabla NVFP4) | Mixta | 45,0 GB | +12,67 | 95,1% | 92,4 | 82,3 | 66,7 | 157,8 | 962 |

Bajo SGLang con el parche de tabla n-gram NVFP4, el conocimiento es 91,6 (frente a 92,4 en vLLM). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo ocupa 45,0 GB en disco; con KV cache NVFP4 y ventana de 32.768 tokens cabe en una GPU de 96 GB con `--gpu-memory-utilization 0.92`.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB) es la plataforma medida; A100 80 GB y H100 80 GB quedan por debajo del margen comodo para esta configuracion, aunque podrian requerir reducir contexto o concurrencia.
- No cabe en GPUs de consumo de 24 GB ni 48 GB en esta configuracion de contexto completo; requeriria recortar `--max-model-len` y `--max-num-seqs`.
- Opciones de despliegue: vLLM con la imagen `vllm/vllm-openai:qwen4` (soporte nativo); SGLang con `lmsysorg/sglang:qwen4` mas el parche `sglang/qwen4_exp.py` o el PR sgl-project/sglang#41624.
- La tabla n-gram se mantiene por defecto en memoria de host (unos 11,5 GB).
- Latencia y throughput medidos: 157,8 tok/s en un stream y 962 tok/s a concurrencia 32 en una RTX PRO 6000 Blackwell.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Esta build (primitive-ai, mixed NVFP4/FP8, tabla NVFP4) | 38,53 B totales / 3 B activos | 32.768 | Mixta NVFP4/FP8 + BF16 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B BF16 (release oficial) | 38,53 B totales / 3 B activos | 32.768 | BF16 | Apache 2.0 | Hugging Face |
| primitive-ai NVFP4 (tabla NVFP4) | 38,53 B totales / 3 B activos | 32.768 | NVFP4 W4A4 | Apache 2.0 | Hugging Face |
| primitive-ai NVFP4A16 (tabla NVFP4) | 38,53 B totales / 3 B activos | 32.768 | NVFP4 W4A16 | Apache 2.0 | Hugging Face |

No se dispone de comparativas con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Deriva respecto a BF16 de +12,67x10^-3 nats por token y concordancia top-1 del 95,1%: existe degradacion medible aunque acotada.
- La cuantizacion mixta degrada ligeramente el tool calling (82,3 frente a 83,1 en BF16) y no mejora la absteccion (66,7 igual que BF16).
- SGLang no carga el repo tal cual: requiere el parche `sglang/qwen4_exp.py` o un PR abierto; sin el, el conocimiento cae a 91,6.
- Idiomas soportados no documentados; riesgo de comportamiento degradado en lenguas distintas de las del entrenamiento original.
- Riesgo de alucinacion inherente a modelos generativos; la metrica de absteccion (66,7) indica que no siempre reconoce sus limites.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar los terminos del modelo base Qwen4-35B-A3B.
- El despliegue documentado asume una GPU de 96 GB; en hardware menor hay que recortar contexto y concurrencia, lo que afecta al rendimiento real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/primitive-ai/Qwen4-35B-A3B-mixed-NVFP4-FP8-PLE-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build con tabla FP8 de Qwen: https://huggingface.co/primitive-ai/Qwen4-35B-A3B-mixed-NVFP4-FP8
- Build NVFP4 con tabla NVFP4: https://huggingface.co/primitive-ai/Qwen4-35B-A3B-NVFP4-PLE-NVFP4
- Build NVFP4A16 con tabla NVFP4: https://huggingface.co/primitive-ai/Qwen4-35B-A3B-NVFP4A16-PLE-NVFP4
- Build NVFP4 con tabla FP8 de Qwen: https://huggingface.co/primitive-ai/Qwen4-35B-A3B-NVFP4
- PR de SGLang para tablas n-gram NVFP4: https://github.com/sgl-project/sglang/pull/41624
- Web del autor: https://primitive.com
