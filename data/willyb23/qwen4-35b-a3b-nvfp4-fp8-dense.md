# willyb23/Qwen4-35B-A3B-NVFP4-FP8-Dense

## Resumen

Qwen4-35B-A3B-NVFP4-FP8-Dense es una compilacion comunitaria cuantizada del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario willyb23. No se trata de un modelo entrenado desde cero, sino de un checkpoint optimizado para servir el modelo base de Qwen con SGLang sobre GPUs NVIDIA Blackwell (arquitectura GB10, RTX 5090, RTX PRO 6000). El objetivo es reducir el peso en VRAM y acelerar la decodificacion sin recalibrar, manteniendo la calidad del modelo original.

La innovacion principal respecto a la build de referencia RadixArk/Qwen4-35B-A3B-NVFP4 es que, ademas de mantener los expertos enrutados en NVFP4 y la tabla de embeddings n-gram en FP8, convierte a FP8 por bloques las capas de atencion, los expertos compartidos y las proyecciones de atencion lineal que la build publicada conservaba en BF16. Esto reduce el checkpoint de 46,9 GB a 45,5 GB y libera VRAM para una ventana de contexto mayor y para decodificacion especulativa.

El modelo base es un MoE de Qwen con 35B de parametros nominales (A3B indica aproximadamente 3B activos) y soporte multimodal image-text-to-text. El checkpoint cuantizado declara 56.823.261.843 parametros reales en safetensors, con licencia Apache 2.0 y un tamano de repositorio de 45,5 GB. Es relevante ahora porque permite ejecutar un modelo de contexto largo (hasta 262.144 tokens) en hardware consumer Blackwell con decodificacion especulativa activada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (sparse-attention y linear-attention), torre de vision y cabeza MTP para decodificacion especulativa |
| Parametros totales | 56.823.261.843 (segun safetensors del checkpoint cuantizado); el modelo base se denomina 35B-A3B |
| Parametros activos | aproximadamente 3B (denominacion A3B del modelo base) |
| Longitud de contexto | 262.144 tokens (configurado en el comando de SGLang) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), FP8 E4M3 por bloques de 128x128 (atencion, expertos compartidos, proyecciones lineales), FP8 (tabla n-gram), BF16 (embeddings, LM head, routers, norms, cabeza MTP, torre de vision) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con hf_quant_config.json para carga MIXED_PRECISION en SGLang) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con 256 expertos enrutados por capa y 40 capas, segun se detalla en la tabla de cuantizacion de la model card. Combina capas de atencion dispersa (sparse-attention con proyecciones q/k/v/o) con capas de atencion lineal (in_proj_qkv, in_proj_z, out_proj), ademas de una torre de vision que habilita la modalidad image-text-to-text. Incluye una cabeza MTP (multi-token prediction) que se usa como drafter para decodificacion especulativa con el algoritmo NEXTN de SGLang.

Esta build no entrena el modelo: parte de RadixArk/Qwen4-35B-A3B-NVFP4 y aplica cuantizacion FP8 por bloques a 250 tensores adicionales. El esquema de bloque usa pesos FP8 E4M3 con una escala FP32 por cada bloque de 128x128 (escala = max|w| / 448), activaciones dinamicas y sin datos de calibracion. El autor verifica que el conversor reproduce exactamente los bytes de los expertos FP8 de la release oficial de Qwen (27 de 27 tensores comprobados) cuando se ejecuta sobre el original en BF16. El error relativo de pesos de los tensores convertidos (norma de Frobenius) es del 2,65 % de media y 2,66 % maximo. El archivo hf_quant_config.json declara las capas extra como FP8_PB_WO con tamano de grupo 128 y restringe exclude_modules de RadixArk para que el cargador MIXED_PRECISION de SGLang seleccione el kernel adecuado por capa.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activable (el comando de SGLang incluye --reasoning-parser qwen4).
- Procesamiento multimodal image-text-to-text mediante torre de vision (pipeline declarado image-text-to-text).
- Soporte de tool calling y function calling, con parser dedicado (--tool-call-parser qwen4).
- Razonamiento agéntico multi-paso, con ajuste de pasos de borrador especifico para cargas de coding agéntico.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Decodificacion especulativa nativa mediante cabeza MTP y compatibilidad con el drafter DFlash2 de RadixArk.
- Ventana de contexto larga de hasta 262.144 tokens en hardware Blackwell adecuado.

## Casos de uso

- Coding agéntico en produccion: el modelo soporta tool calling con parser qwen4 y decodificacion especulativa de 2 pasos; en RTX PRO 6000 un agente decodifica a 316 tok/s con 2 pasos frente a 280 con 1, lo que lo hace adecuado para pipelines de generacion y revision de codigo con llamadas a herramientas.
- Asistente de contexto largo: con 262.144 tokens de ventana en RTX 5090 (32 GB) y decodificacion especulativa activada, permite analizar repositorios completos o documentacion extensa en una sola sesion.
- Servicio multiusuario en GPU profesional: en RTX PRO 6000 alcanza 1.382-1.449 tok/s agregados con 32 peticiones simultaneas y 1 paso de borrador, lo que sirve para desplegar una API interna con varias sesiones concurrentes.
- Procesamiento de documentos con imagen: al ser image-text-to-text, puede extraer y razonar sobre contenido de capturas, formularios o diagramas combinados con texto largo.
- Despliegue en estacion de trabajo compacta: en DGX Spark (GB10) ofrece 44,7-45,4 tok/s en un solo flujo con 3 pasos y 54,8-55,7 tok/s con 1 paso, suficiente para asistentes locales de desarrollo.
- Analisis de trazas y logs extensos: la ventana de 262K tokens y el modo thinking permiten correlacionar eventos a lo largo de ficheros de log grandes en una sola pasada.
- Evaluacion de agentes con muchas peticiones cortas: con --moe-runner-backend flashinfer_cutlass y 1 o 2 pasos de borrador se obtiene el mejor rendimiento agregado en cargas concurrentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card unicamente aporta mediciones de velocidad propias, realizadas el 2026-12-05 con la misma imagen de motor y los mismos flags, variando solo el checkpoint. Prompt de 7.3K tokens, 1.024 tokens de salida, thinking activado; PRO 6000 limitada a 400 W.

| Maquina | Checkpoint y pasos de borrador | Single (tok/s) | @8 (tok/s) | @32 (tok/s) |
|---|---|---|---|---|
| RTX PRO 6000 | RadixArk NVFP4, 3 pasos | 225-238 | 748-760 | 1.157-1.167 |
| RTX PRO 6000 | esta build, 3 pasos | 235-244 | 774-791 | 1.212-1.221 |
| RTX PRO 6000 | RadixArk NVFP4, 1 paso | 230 | 813 | 1.321 |
| RTX PRO 6000 | esta build, 1 paso | 241-247 | 866-886 | 1.382-1.449 |
| RTX PRO 6000 | RadixArk NVFP4 + DFlash2 | 275 | 726 | 1.027 |
| RTX PRO 6000 | esta build + DFlash2 | 312 | 800 | 1.123 |
| DGX Spark | RadixArk NVFP4, 3 pasos | 39,5-41,3 | 125-128 | no disponible |
| DGX Spark | esta build, 3 pasos | 44,7-45,4 | 131-136 | no disponible |
| DGX Spark | RadixArk NVFP4, 1 paso | 45,4 | 150 | no disponible |
| DGX Spark | esta build, 1 paso | 54,8-55,7 | 159-165 | no disponible |

Otros datos medidos por el autor: en RTX 5090 (32 GB) la ventana completa de 262.144 tokens cabe con decodificacion especulativa activada, mientras que la build de RadixArk requeria una ventana de 64K en esa GPU. En RTX PRO 6000 (96 GB) los pesos ocupan 22,0 GB frente a 23,0 GB, con un pool KV un 3 % mayor y un 13 % mas de velocidad en un solo flujo con el drafter DFlash2 (312 frente a 275 tok/s).

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 45,5 GB en disco; en RTX PRO 6000 (96 GB) los pesos en GPU son 22,0 GB. En RTX 5090 (32 GB) cabe con --mem-fraction-static 0.92 y offload de embeddings (--ple-offload-embedding).
- GPUs recomendadas: NVIDIA Blackwell. Probado en DGX Spark (GB10), RTX 5090 (32 GB) y RTX PRO 6000 (96 GB). Requiere una build de SGLang con soporte Qwen4 (imagen lmsysorg/sglang:qwen4 publicada el 2026-12-04).
- Cabe en GPU consumer: si, en RTX 5090 de 32 GB, con la configuracion de flags indicada en la model card.
- Opciones de despliegue: SGLang con --tp 1 y carga MIXED_PRECISION; soporte de decodificacion especulativa NEXTN y del drafter DFlash2. No se mencionan otros motores (vLLM, llama.cpp, Ollama, TGI) en la informacion disponible.
- Latencia y throughput: ver tabla de benchmarks. Ajustes que importan: en coding agéntico, 2 pasos de borrador (316 tok/s frente a 310 con 3 y 280 con 1 en PRO 6000); en generacion de un solo turno, 1 paso es el mas rapido en todas las maquinas; 4 y 5 pasos fueron mas lentos en todos los casos. Para muchas peticiones, --moe-runner-backend flashinfer_cutlass.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|
| willyb23/Qwen4-35B-A3B-NVFP4-FP8-Dense | 56,8B reales (35B-A3B nominal) | 262.144 | NVFP4 + FP8 por bloques + BF16 | Apache 2.0 | Build comunitaria para SGLang; +10-12 % en DGX Spark y +13 % con DFlash2 frente a RadixArk |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B-A3B | 262.144 (64K en RTX 5090) | NVFP4 + FP8 (n-gram) + BF16 | no disponible | Build de referencia; atencion y expertos compartidos en BF16 |
| Qwen/Qwen4-35B-A3B | 35B-A3B | no disponible | BF16 (original) | Apache 2.0 | Modelo base sin cuantizar; referencia de calidad |

## Limitaciones y advertencias

- Build no oficial: no esta afiliada ni respaldada por Qwen, RadixArk ni NVIDIA; el autor lo indica explicitamente.
- Requiere GPU NVIDIA Blackwell y una build de SGLang con soporte Qwen4; no es portable a otros motores sin conversion.
- La cuantizacion introduce un error relativo de pesos del 2,65 % de media (2,66 % maximo) en los tensores convertidos; no se han publicado evaluaciones de calidad que midan el impacto en tareas downstream.
- El uso de --trust-remote-code ejecuta los ficheros Python de tokenizer y processor del repositorio; el autor afirma que son identicos byte a byte a los de RadixArk (checksums.sha256), pero conviene verificarlo antes de desplegar.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible para esta build; deben evaluarse sobre el modelo base.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingue.
- Rendimiento sensible a los flags: el numero de pasos de borrador, mem-fraction-static y el backend MoE cambian el throughput de forma significativa segun la carga.
- Licencia Apache 2.0 permite uso comercial, pero las condiciones del modelo base y de la build intermedia (RadixArk) deben revisarse por separado.

## Enlaces

- Hugging Face: https://huggingface.co/willyb23/Qwen4-35B-A3B-NVFP4-FP8-Dense
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Build de referencia NVFP4: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio SGLang: https://github.com/sgl-project/sglang
