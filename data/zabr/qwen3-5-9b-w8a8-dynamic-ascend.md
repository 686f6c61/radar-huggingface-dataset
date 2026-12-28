# zabr/Qwen3.5-9B-W8A8-Dynamic-Ascend

## Resumen

Qwen3.5-9B-W8A8-Dynamic-Ascend es un paquete de pesos cuantizados del modelo multimodal Qwen3.5-9B (desarrollado por el equipo Qwen de Alibaba) publicado por el usuario zabr, orientado especificamente a aceleradores NPU de Huawei Ascend (Atlas A2 910B y Atlas A3 910C). El modelo base resuelve tareas de comprension y generacion de texto e imagen (pipeline image-text-to-text), razonamiento, codigo y matematicas, y se distribuye ahora en formato W8A8_DYNAMIC compatible con los motores vLLM-Ascend y SGLang en modo NPU.

El checkpoint emplea una cuantizacion estandar ModelSlim AscendV1 (sin hooks ni codigo personalizado) que reduce el volumen de tensores de 17,98 GiB a 11,923 GiB (factor 1,508) y el uso de HBM de 17,85 GB a 11,83 GB, liberando 6,02 GB que se destinan a KV Cache y a ranuras de estado Mamba. En pruebas del autor en una sola die 910C, la decodificacion monopista mejora un 41,6% (de 59,18 a 83,80 tok/s) manteniendo 12/12 pruebas de generacion coherentes y una perplejidad de 8,7173 frente a 8,4111 del BF16.

Su relevancia actual radica en que inicios de 2026 el ecosistema Ascend empieza a necesitar pesos cuantizados optimizados para las capas INT8 Cube sin sacrificar la precision de los modulos sensibles de arquitecturas hibridas como Gated DeltaNet.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 24 capas Gated DeltaNet + 8 capas Full Attention (alternancia 3:1), con torre visual multimodal |
| Parametros totales | 9B (peso nominal del modelo base Qwen3.5-9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 65.536 tokens en configuracion de despliegue (context-length 65536); maxima del modelo base no disponible |
| Tipos de cuantizacion | W8A8_DYNAMIC (int8 peso y activacion con escala dinamica) para 176 capas lineales; BF16 para GDN gates, lm_head, embeddings, RMSNorm, vision y MTP |
| Idiomas soportados | zh, en |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors indexado con metadata ModelSlim AscendV1 (quant_model_description.json, quant_model_weights.safetensors.index.json) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B combina 24 capas de Gated DeltaNet (atencion lineal de estado recurrente tipo Mamba/SSM con compuertas de decaimiento) y 8 capas de Full Attention dispuestas en proporcion 3:1. Incluye una torre visual completa (model.visual.*) y una capa MTP (Multi-Token Prediction) integrada para decodificacion especulativa. Este checkpoint no modifica la arquitectura: solo sustituye los pesos de 176 capas lineales (mlp, self_attn, in_proj_qkv, in_proj_z) por versiones INT8 con escalas dinamicas por token, manteniendo en BF16 los modulos sensibles: in_proj_a, in_proj_b y out_proj de las Gated DeltaNet, lm_head, embedding, normalizaciones, torre visual y MTP.

El autor reporta una receta de "proteccion GDN": en la evaluacion con 2.047 tokens unicos sobre una perplejidad BF16 de 8,4111, este paquete obtiene 8,7173 (+3,64%), por delante de una cuantizacion ingenua de todos los modulos GDN (8,8036). No hay datos publicos sobre el dataset de entrenamiento del modelo base, procesos RLHF/DPO ni numero de tokens de preentrenamiento en la informacion disponible.

## Capacidades

- Generacion de texto multilingue en chino e ingles.
- Comprension de imagenes (pipeline image-text-to-text, torre visual preservada integra en BF16).
- Razonamiento multi-paso con modo de razonamiento explicito (etiquetas think desactivables mediante enable_thinking=false).
- Generacion de codigo y resolucion de problemas matematicos (verificados en la suite 12/12 del autor).
- Procesamiento de contextos largos: el autor verifico rendimiento estable hasta 64K tokens (65.344 evaluados) con HBM constante de 61,1 GiB.
- Decodificacion especulativa con capas MTP propias, sin necesidad de modelo borrador externo.
- Soporte de tool calling y function calling (heredado del modelo base, aunque la model card no lo detalla de forma explicita).
- Combinacion de vision y texto en una sola peticion.
- Generacion en streaming y modo greedy determinista compatible con vLLM-Ascend y SGLang NPU.
- Alto rendimiento bajo concurrencia: 379,47 tok/s agregados con B=32 segun las pruebas del autor.

## Casos de uso

- Atencion al cliente multimodal en Ascend: el modelo procesa conversaciones multi-turno con imagenes adjuntas (capturas, documentos, fotos de producto) gracias a la torre visual preservada y a la ventana de 65.536 tokens, con coste HBM reducido que deja mas KV Cache para sesiones concurrentes.
- Analisis de documentos e imagenes en produccion: extraccion de informacion de capturas o paginas escaneadas combinando prompt textual e imagen, apropiado porque el paquete conserva 100% de model.visual en BF16 sin reentrenamiento.
- Generacion de codigo asistida en pipelines CI/CD: el modelo soporta modos de razonamiento y puede integrarse en revisiones de pull requests, con 12/12 pruebas de codigo/matematicas coherentes en las verificaciones del autor.
- Motores RAG con contexto largo: los 65.536 tokens de contexto permiten casos de recuperacion aumentada sobre documentacion extensa, y la cuantizacion amplia el pool de KV Cache en +17,7% respecto a BF16.
- Inferencia de agentes autonomos con tool calling: el modelo encadena pasos y llamadas a herramientas, y la decodificacion especulativa MTP acelera tareas con muchas generaciones cortas (+41,6% en tok/s monopista).
- Servicio de chat multi-usuario en infraestructura Ascend: con B=32 concurrente y 379 tok/s agregados en una die 910C, es adecuado para despliegues en produccion con SLA moderados sobre hardware nacional.
- Sustitucion de BF16 en instalaciones 910B/910C existentes: permite doblar la densidad de despliegue sin cambios de codigo (solo flag --quantization ascend o --quantization modelslim), gracias a que el paquete cumple 100% el esquema ModelSlim AscendV1.

## Benchmarks y rendimiento

Datos del autor en una die unica Ascend 910C, SGLang NPU, contexto 65.536:

| Metrica | BF16 | Este paquete W8A8_DYNAMIC |
|---|---|---|
| Volumen de tensores en disco | 17,98 GiB | 11,923 GiB |
| HBM de pesos cargados | 17,85 GB | 11,83 GB |
| Pool KV Cache en una die | 583.040 tokens | 686.336 tokens (+17,7%) |
| Ranuras de estado Mamba | 331 | 391 (+18,1%) |
| Decode monopista (greedy) | 59,18 tok/s (TPOT 16,90 ms) | 83,80 tok/s (TPOT 11,93 ms) |
| Perplejidad en 2.047 tokens unicos | 8,4111 | 8,7173 (+3,64%) |
| Decode a 64K tokens | no disponible | 69,00 tok/s (TPOT 14,49 ms) |
| Agregado B=32 concurrente | no disponible | 379,47 tok/s (P50 TPOT 20,64 ms) |

Comparativa interna del propio autor: cuantizar tambien las compuertas GDN empeora la perplejidad a 8,8036, 20 puntos basicos peor que este paquete con proteccion selectiva. No se han publicado resultados de benchmarks publicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/HBM recomendada: 60,83 GB disponibles son suficientes en una die 910C (64 GiB HBM); el paquete consume 11,83 GB solo en pesos, con HBM total de 61,1 GiB durante el servicio a 4K-64K.
- GPU/NPU objetivo: Huawei Ascend Atlas A2 (910B) y Atlas A3 (910C). No hay soporte documentado para CUDA/RTX, A100, H100 ni consumer GPU convencionales: es un formato especifico de NPU Ascend.
- Cabida en hardware consumer: no aplica; el modelo apunta exclusivamente a aceleradores Ascend.
- Opciones de despliegue: SGLang NPU (verificado por el autor en 910C, tp-size 1, context-length 65536, mem-fraction-static 0.85) y vLLM-Ascend (--quantization ascend) sobre Ubuntu 22.04+ con glibc >= 2.34. No es compatible con llama.cpp, Ollama ni TGI de forma directa.
- Latencia y throughput: 83,80 tok/s monopista (TPOT 11,93 ms), 69,00 tok/s a 64K (TPOT 14,49 ms), 379,47 tok/s agregados con B=32 en una die 910C (datos del autor).
- Requisitos de software adicionales: CANN 9.0.0, torch 2.7.1, torch_npu 2.7.1.post4, SGLang NPU con Decode NPU Graph habilitado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Plataforma | Rendimiento / notas |
|---|---|---|---|---|---|
| Qwen3.5-9B (BF16, base) | 9B | no disponible (operado a 65.536) | Apache 2.0 | Ascend 910B/910C, GPU | Referencia de precision: PPL 8,4111; 59,18 tok/s monopista en 910C; HBM 17,85 GB |
| Este paquete (W8A8_DYNAMIC Ascend) | 9B (INT8 en 176 capas) | 65.536 | Apache 2.0 | Ascend 910B/910C | +41,6% decode, -33% HBM, PPL 8,7173 |
| Cuantizacion ingenua de Qwen3.5-9B (sin proteccion GDN) | 9B | 65.536 | Apache 2.0 | Ascend 910B/910C | PPL 8,8036, peor que la variante con proteccion selectiva |

No se dispone de comparativas con otras cuantizaciones (AWQ, GPTQ, GGUF) para Ascend ni con modelos de otros fabricantes en la misma categoria en la informacion disponible.

## Limitaciones y advertencias

- Solo funciona en NPU Ascend (910B/910C) con CANN y versiones concretas de software; no se puede cargar en GPUs NVIDIA ni en Apple Silicon con los formatos habituales (llama.cpp, GGUF).
- La ventana efectiva verificada en produccion es de 65.536 tokens; el contexto maximo del modelo base no se documenta.
- Solo idiomas zh y en: no hay garantia de buen rendimiento en castellano ni en otros idiomas.
- Riesgo de alucinacion habitual en modelos 9B; el autor no publica evaluaciones anti-alucinacion especificas.
- La cuantizacion W8A8_DYNAMIC introduce una degradacion moderada de precision (+3,64% de perplejidad); tareas sensibles (matematicas complejas, logica larga) pueden sufrir mas en este paquete que en BF16.
- Las pruebas de rendimiento del autor requirieron variables de entorno y un "shim" Python en el cliente (SGL_KERNEL_NPU_ALLOW_NO_SO=1, ASCEND_USE_FIA=1) porque su contenedor tenia glibc 2.31; los usuarios con versiones mas antiguas de glibc o CANN pueden no lograr los mismos resultados.
- vLLM-Ascend requiere glibc >= 2.34; con contenedores antiguos hay que usar SGLang NPU o actualizar el entorno.
- Repositorio recien creado (0 descargas, 0 likes); no existe validacion por terceros independientes.
- Licencia Apache 2.0 permite uso comercial sin restricciones adicionales conocidas, pero el modelo base Qwen3.5-9B mantiene sus propios terminos y conviene revisarlos antes de desplegar.
- La torre visual y MTP se mantienen en BF16, por lo que el ahorro de memoria en tareas predominantes de vision o decodificacion especulativa es menor que en generacion puramente textual.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zabr/Qwen3.5-9B-W8A8-Dynamic-Ascend
- Modelo base en Hugging Face: https://huggingface.co/Qwen/Qwen3.5-9B
- Modelo base en ModelScope: https://modelscope.cn/models/Qwen/Qwen3.5-9B
- Paquete espejo en ModelScope: https://modelscope.cn/models/zabr1314/Qwen3.5-9B-W8A8-Dynamic-Ascend
- vLLM-Ascend: no disponible
- SGLang NPU: no disponible
