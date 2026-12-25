# willyb23/Qwen4-35B-A3B-NVFP4-FP8-Dense

## Resumen

Qwen4-35B-A3B-NVFP4-FP8-Dense es una cuantización comunitaria del modelo Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) multimodal de la familia Qwen4. Lo publica el usuario willyb23 en Hugging Face y parte de la cuantización NVFP4 de RadixArk, a la que añade capas adicionales en FP8 por bloques (proyecciones de atención dispersa, atención lineal y expertos compartidos) que las versiones publicadas mantienen en BF16.

El objetivo es reducir el tamaño del checkpoint (45,5 GB frente a 46,9 GB) y mejorar la velocidad de servicio en GPUs Blackwell (DGX Spark, RTX 5090, RTX PRO 6000), además de permitir ventanas de contexto más largas en tarjetas de 32 GB. Es relevante porque demuestra la viabilidad de servir un MoE multimodal de gran contexto en hardware de consumo y estaciones de trabajo con cuantización mixta NVFP4 + FP8 sin datos de calibración.

Se distribuye con licencia Apache 2.0, pesos en safetensors y configuración preparada para SGLang (rama principal) y vLLM (rama `vllm`). El repositorio ocupa 68,9 GB y el pipeline declarado es image-text-to-text.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con atención dispersa y atención lineal (según la model card del modelo base) |
| Parametros totales | 35B (según el nombre del modelo; la model card indica que el recuento no está verificado) |
| Parametros activos | 3B (según el nombre del modelo; no verificado) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), FP8 por bloques 128x128 E4M3 (atención dispersa, atención lineal, expertos compartidos), FP8 (tabla n-gram), BF16 (embeddings, LM head, routers, normas, cabeza MTP, torre de visión) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo base, Qwen4-35B-A3B, es un MoE con 256 expertos enrutados por capa en 40 capas, combinación de capas de atención dispersa y atención lineal (con proyecciones `in_proj_qkv`, `in_proj_z` y `out_proj`), expertos compartidos y una torre de visión que habilita la entrada imagen-texto. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La cuantización de esta versión parte de RadixArk/Qwen4-35B-A3B-NVFP4 y convierte 250 tensores (proyecciones q/k/v/o de atención dispersa, proyecciones de atención lineal y proyecciones gate/up/down de los expertos compartidos) a FP8 E4M3 por bloques con una escala FP32 por bloque de 128x128 (`scale = max|w| / 448`), activaciones dinámicas y sin datos de calibración. El error relativo de peso de los tensores convertidos (norma de Frobenius) es del 2,65 % de media y del 2,66 % máximo. El archivo `hf_quant_config.json` declara las capas añadidas como `FP8_PB_WO` con tamaño de grupo 128 y ajusta `exclude_modules`, de modo que el cargador `MIXED_PRECISION` de SGLang seleccione el kernel adecuado por capa.

## Capacidades

- Generación de texto y razonamiento, con modo de pensamiento habilitado mediante el parser `qwen4`.
- Entrada multimodal imagen-texto (pipeline `image-text-to-text`) gracias a la torre de visión incluida en el checkpoint.
- Llamada a herramientas y herramientas de función (`--tool-call-parser qwen4`, `--enable-auto-tool-choice`).
- Soporte de agentes y razonamiento en varios pasos, validado con cargas de codificación agéntica y múltiples agentes concurrentes.
- Generación de código, validada en escenarios de codificación agéntica sobre RTX PRO 6000.
- Capacidades multilingües: no disponible en la información proporcionada.
- Decodificación especulativa con el borrador integrado MTP (NEXTN) y con DFlash2.
- Atención lineal con backends FlashInfer y decodificación QSA con índice FP8 E4M3.

## Casos de uso

- Servicio de un asistente multimodal en una RTX 5090: el checkpoint permite cargar la ventana completa de 262.144 tokens junto con decodificación especulativa en 32 GB de VRAM, algo que la build NVFP4 de RadixArk no lograba (requería reducir a 64K).
- Codificación agéntica con múltiples herramientas en una estación RTX PRO 6000: con `--speculative-num-steps 2` y `--moe-runner-backend flashinfer_cutlass` se obtienen 316 tok/s en un agente y estabilidad con 32 agentes concurrentes.
- Servidor de inferencia en un DGX Spark (GB10): se logra 44,7-45,4 tok/s por flujo individual frente a 39,5-41,3 de la build de RadixArk, con `--mem-fraction-static 0.65` y backend `flashinfer_cutlass`.
- Atención sobre documentos largos (hasta 262.144 tokens): útil para análisis de contratos, informes o código con contexto extenso sin truncar, aprovechando la ventana ampliada y el tamaño reducido del KV pool.
- Pipeline de razonamiento multimodal en producción: con viñetas de imagen-texto y el parser de razonamiento `qwen4` se puede integrar en herramientas de análisis de capturas, documentos escaneados o interfaces gráficas.
- Despliegue en vLLM (imagen nightly) como alternativa a SGLang: se obtuvieron 198 tok/s con una sola petición sin borrador y respuestas correctas con llamadas a herramientas.
- Evaluación comparativa de cuantizaciones en investigación: el checkpoint sirve para medir el impacto de FP8 por bloques sin calibración frente a BF16 (error de peso del 2,65 %) en tareas reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento son de velocidad de inferencia medidos por el autor el 2026-12-05:

| Plataforma | Métrica | Esta build | Referencia |
|---|---|---|---|
| DGX Spark (GB10) | tok/s un flujo | 44,7-45,4 | 39,5-41,3 (RadixArk) |
| RTX 5090 (32 GB) | Contexto servible | 262.144 tokens con decodificación especulativa | 64K tokens (RadixArk) |
| RTX PRO 6000 (96 GB) | Peso en GPU | 22,0 GB | 23,0 GB (RadixArk) |
| RTX PRO 6000 (96 GB) | tok/s un flujo con DFlash2 | 312 | 275 |
| RTX PRO 6000 (96 GB) | tok/s agéntico, 2 pasos de borrador | 316 | 280 (1 paso) |
| RTX PRO 6000 (96 GB) | tok/s vLLM sin borrador | 198 | no disponible |

## Requisitos de hardware

- GPU NVIDIA Blackwell obligatoria (el checkpoint usa NVFP4 y kernels específicos de esta arquitectura).
- VRAM estimada: el checkpoint pesa 45,5 GB en disco; en RTX PRO 6000 ocupa 22,0 GB tras la carga. Para RTX 5090 (32 GB) es viable con `--mem-fraction-static 0.92 --ple-offload-embedding --max-mamba-cache-size 16 --max-total-tokens 270000 --max-running-requests 4 --chunked-prefill-size 2048`.
- GPUs recomendadas: RTX 5090 (32 GB), RTX PRO 6000 (96 GB), DGX Spark (GB10). No está indicado soporte en A100, H100 ni RTX 4090.
- Despliegue: SGLang con soporte Qwen4 (imagen `lmsysorg/sglang:qwen4` probada el 2026-12-04) y vLLM posterior a 0.35 mediante imagen nightly, con la rama `vllm` del repositorio.
- Latencia y throughput: 44,7-45,4 tok/s en DGX Spark, 198 tok/s en RTX PRO 6000 con vLLM sin borrador, y 312 tok/s con DFlash2 en SGLang.
- La longitud de borrador óptima depende de la carga: 1 paso en generación de un solo turno; 2 pasos en codificación agéntica; 4 y 5 pasos resultan más lentos en todas las máquinas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Velocidad / disponibilidad |
|---|---|---|---|---|---|
| willyb23/Qwen4-35B-A3B-NVFP4-FP8-Dense | 35B totales / 3B activos | 262.144 | NVFP4 + FP8 + BF16 | Apache 2.0 | 44,7-45,4 tok/s DGX Spark; 22,0 GB en RTX PRO 6000 |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B totales / 3B activos | no disponible | NVFP4 + FP8 n-gram + BF16 | no disponible | 39,5-41,3 tok/s DGX Spark; 23,0 GB en RTX PRO 6000; 275 tok/s con DFlash2 |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | BF16 (original) | no disponible | No disponible; referencia de tamaño y precisión |
| RadixArk/Qwen4-35B-A3B-Dflash2 | Borrador especulativo | no aplica | no disponible | no disponible | Acompaña a esta build en RTX PRO 6000 |

## Limitaciones y advertencias

- Esta build no está afiliada ni respaldada por Qwen, RadixArk ni NVIDIA.
- La cuantización introduce un error relativo de peso del 2,65 % de media (máximo 2,66 %); no se han publicado evaluaciones de calidad en benchmarks tras la conversión.
- Requiere GPUs NVIDIA Blackwell; no está soportada en generaciones anteriores ni se han publicado pruebas.
- Necesita `--trust-remote-code` para ejecutar los archivos Python del tokenizador y del procesador; su integridad se comprueba con `checksums.sha256` idéntico al de RadixArk.
- vLLM requiere una versión posterior a 0.35 (imagen nightly) y la rama `vllm`, por diferencias en los nombres de las escalas FP8.
- Los idiomas soportados no están documentados; no se recomienda asumir cobertura multilingüe sin validación.
- El rendimiento con decodificación especulativa depende del borrador y de la carga: 4 y 5 pasos empeoran la latencia.
- Riesgo de alucinación no cuantificado; no se han publicado evaluaciones de seguridad, sesgos ni toxicidad.
- Aunque la licencia Apache 2.0 permite uso comercial, el checkpoint depende de los términos del modelo base Qwen4 y del componente de visión incluidos.

## Enlaces

- [Hugging Face: willyb23/Qwen4-35B-A3B-NVFP4-FP8-Dense](https://huggingface.co/willyb23/Qwen4-35B-A3B-NVFP4-FP8-Dense)
- [Rama vLLM](https://huggingface.co/willyb23/Qwen4-35B-A3B-NVFP4-FP8-Dense/tree/vllm)
- [Modelo base: Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Build NVFP4 de referencia: RadixArk/Qwen4-35B-A3B-NVFP4](https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4)
- [Borrador especulativo DFlash2](https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2)
- [SGLang](https://github.com/sgl-project/sglang)
- [vLLM](https://github.com/vllm-project/vllm)
