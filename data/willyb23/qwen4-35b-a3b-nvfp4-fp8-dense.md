# willyb23/Qwen4-35B-A3B-NVFP4-FP8-Dense

## Resumen

Qwen4-35B-A3B-NVFP4-FP8-Dense es una compilacion comunitaria del modelo Qwen4-35B-A3B de Qwen, cuantizada en precision mixta para servir con SGLang sobre GPUs NVIDIA Blackwell. El autor, willyb23, parte del checkpoint NVFP4 de RadixArk y convierte a FP8 por bloques las capas que ese build mantiene en BF16: proyecciones de atencion dispersa (q/k/v/o), proyecciones de atencion lineal y las proyecciones del experto compartido. El resultado reduce el checkpoint de 46,9 GB a 45,5 GB y libera memoria de GPU para una KV cache mayor o para activar decodificacion especulativa con ventanas de contexto mas largas.

El modelo base es un Mixture-of-Experts de Qwen con 35B parametros nominales y 3B activos por token, orientado a tareas multimodales de imagen-texto, razonamiento y generacion de codigo. Esta build no altera la arquitectura ni los pesos de los expertos enrutados (permanecen en NVFP4), solo el formato numerico de un subconjunto de capas densas. La licencia Apache 2.0 se hereda del modelo original.

Su relevancia practica es de ingenieria de despliegue: en una RTX 5090 (32 GB) permite mantener la ventana completa de 262.144 tokens con decodificacion especulativa activa, algo que el build de RadixArk no lograba con 64K. En DGX Spark (GB10) mejora el throughput de un solo flujo entre un 10% y un 12%. Es una build no oficial, sin afiliacion con Qwen, RadixArk ni NVIDIA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion dispersa, atencion lineal y capas Mamba/SSM (qwen4_moe) |
| Parametros totales | 56.823.261.843 (segun safetensors); 35B nominales, 3B activos |
| Parametros activos | 3B (aproximado, segun nomenclatura A3B) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), FP8 E4M3 por bloques 128x128 (capas densas), FP8 (tabla n-gram), BF16 (embeddings, LM head, routers, norms, cabeza MTP, vision tower) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con hf_quant_config.json para carga MIXED_PRECISION) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 256 expertos enrutados por capa a lo largo de 40 capas, combinando atencion dispersa (sparse attention), atencion lineal con backend FlashInfer y componentes Mamba/SSM. Incluye un experto compartido (shared expert) por capa, tabla de embeddings n-gram en FP8 y una cabeza de decodificacion especulativa MTP (multi-token prediction). Dispone ademas de una torre de vision para entrada imagen-texto.

Esta build no reentrena ni hace fine-tuning: es una conversion post-entrenamiento de precision. Se convirtieron 250 tensores a FP8 por bloques (escala FP32 por bloque de 128x128, `scale = max|w| / 448`), con activaciones dinamicas y sin datos de calibracion. El error relativo de pesos (norma de Frobenius) es del 2,65% de media y 2,66% maximo. El conversor reproduce exactamente los bytes FP8 de los expertos del release oficial de Qwen (27 de 27 tensores verificados) cuando se aplica al original en BF16. Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, RLHF/DPO) no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activable (parser `qwen4` en SGLang).
- Procesamiento de imagen-texto: la torre de vision se mantiene en BF16, por lo que conserva la capacidad multimodal del modelo base.
- Generacion de codigo y soporte de tool calling / function calling mediante el parser `qwen4`.
- Razonamiento multi-paso y uso en agentes, con contexto de hasta 262.144 tokens.
- Decodificacion especulativa NEXTN con drafter MTP integrado y compatible con el drafter externo DFlash2.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Atencion lineal y SSM que permiten prefill y decode eficientes con backends FlashInfer.

## Casos de uso

- Atencion al cliente automatizada: con 262.144 tokens de contexto puede mantener historiales largos de conversacion multi-turno y documentacion de producto en la misma ventana sin truncar.
- Generacion de codigo en produccion: el soporte de tool calling y el parser `qwen4` permiten integrarlo en pipelines de CI/CD para revision de parches, generacion de tests y llamadas a herramientas del repositorio.
- Analisis de documentos e imagenes: al conservar la torre de vision en BF16, sirve para extraer informacion de capturas, diagramas o PDFs renderizados junto con texto largo.
- Asistentes de razonamiento con thinking mode: util para tareas de analisis que se benefician de cadenas de razonamiento largas, con temperatura 0 para reproducibilidad.
- Despliegue en estaciones de trabajo con una sola GPU: en RTX 5090 (32 GB) permite servir la ventana completa de 262K con decodificacion especulativa, habilitando prototipos de agentes locales sin cluster.
- Servicio de alto throughput en RTX PRO 6000: con un paso de draft alcanza 1.382-1.449 tok/s agregados a 32 peticiones concurrentes, adecuado para backends de inferencia con varias sesiones.
- Edge y equipos compactos: en DGX Spark (GB10) ofrece 54,8-55,7 tok/s en un solo flujo, viable para asistentes locales en hardware de bajo consumo.
- Evaluacion comparativa de cuantizaciones: sirve como referencia para medir el impacto de FP8 por bloques frente a BF16 en calidad y velocidad con el mismo motor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible. La model card menciona una comparacion de calidad lado a lado con el checkpoint de RadixArk sobre muestras con semilla, thinking activo, temperatura 0 y limite de 8.192 tokens de salida, pero no incluye las cifras.

Rendimiento medido por el autor (tokens por segundo, prompt de 7,3K tokens, 1.024 de salida, thinking activo):

| Maquina | Checkpoint y draft | Single | @8 | @32 |
|---|---|---|---|---|
| RTX PRO 6000 | RadixArk NVFP4, 3 pasos draft | 225-238 | 748-760 | 1.157-1.167 |
| RTX PRO 6000 | esta build, 3 pasos draft | 235-244 | 774-791 | 1.212-1.221 |
| RTX PRO 6000 | RadixArk NVFP4, 1 paso draft | 230 | 813 | 1.321 |
| RTX PRO 6000 | esta build, 1 paso draft | 241-247 | 866-886 | 1.382-1.449 |
| RTX PRO 6000 | RadixArk NVFP4 + DFlash2 | 275 | 726 | 1.027 |
| RTX PRO 6000 | esta build + DFlash2 | 312 | 800 | 1.123 |
| DGX Spark | RadixArk NVFP4, 3 pasos draft | 39,5-41,3 | 125-128 | no disponible |
| DGX Spark | esta build, 3 pasos draft | 44,7-45,4 | 131-136 | no disponible |
| DGX Spark | RadixArk NVFP4, 1 paso draft | 45,4 | 150 | no disponible |
| DGX Spark | esta build, 1 paso draft | 54,8-55,7 | 159-165 | no disponible |
| RTX 5090 | RadixArk NVFP4, 3 pasos, ventana 64K, 1 peticion | 223-225 | no disponible | no disponible |
| RTX 5090 | esta build, 2 pasos, ventana 262K | 241-246 | 381-391 @4 | no disponible |

## Requisitos de hardware

- VRAM estimada: 22,0 GB de pesos en GPU en RTX PRO 6000 (frente a 23,0 GB del build de RadixArk); el checkpoint completo ocupa 45,5 GB en disco.
- GPU recomendadas: NVIDIA Blackwell obligatoria (RTX 5090, RTX PRO 6000, DGX Spark con GB10). No funciona en generaciones anteriores segun la model card.
- Cabe en GPU consumer: si, en RTX 5090 (32 GB) con ventana completa de 262K, `--mem-fraction-static 0.92`, offload de embeddings y 2 pasos de draft.
- Despliegue: SGLang con soporte Qwen4 (imagen `lmsysorg/sglang:qwen4` del 2026-12-04), flag `--trust-remote-code`, cargador `MIXED_PRECISION`. No se mencionan otras opciones (vLLM, llama.cpp, Ollama, TGI) en la informacion disponible.
- Rendimiento: 312 tok/s en un flujo con drafter DFlash2 en RTX PRO 6000 a 400 W; 1.382-1.449 tok/s agregados a 32 peticiones; 54,8-55,7 tok/s en DGX Spark con un paso de draft.
- Ajustes clave: `--qsa-indexer-dtype fp8_e4m3`, backends FlashInfer para atencion lineal, `--mamba-ssm-dtype bfloat16`, `--moe-runner-backend flashinfer_cutlass` en DGX Spark y cargas concurrentes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| willyb23/Qwen4-35B-A3B-NVFP4-FP8-Dense | 56,8B totales, 3B activos | 262.144 | NVFP4 + FP8 por bloques | Apache 2.0 | Hugging Face (build comunitaria) |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B nominales, 3B activos | 262.144 (64K en RTX 5090 con draft) | NVFP4 + FP8 n-gram | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (original) | 35B nominales, 3B activos | 262.144 | BF16 | Apache 2.0 | Hugging Face |

La ventaja de esta build frente a RadixArk es de memoria y velocidad: 3% mas de pool KV, 13% mas de velocidad single-stream con DFlash2 y ventana completa en RTX 5090. Frente al original en BF16, el ahorro de VRAM es sustancial a costa de una perdida de precision del 2,65% en los tensores convertidos. No se dispone de comparaciones de calidad con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Build no oficial: no esta afiliada ni respaldada por Qwen, RadixArk ni NVIDIA; el soporte depende del autor comunitario.
- Requiere GPU NVIDIA Blackwell y una build especifica de SGLang; no es portable a otros motores ni a hardware anterior segun la model card.
- La cuantizacion FP8 por bloques introduce un error relativo de pesos del 2,65% de media (2,66% maximo); el impacto en calidad no se cuantifica con benchmarks publicos.
- `--trust-remote-code` ejecuta codigo Python del repositorio (tokenizer y processor); el autor indica que son identicos byte a byte a los de RadixArk y publica `checksums.sha256`, pero conviene verificarlos.
- Riesgo de alucinacion inherente al modelo base; no se documentan mitigaciones especificas en esta build.
- Sesgos conocidos e idiomas soportados: no disponibles en la informacion proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero al ser una build derivada conviene revisar las condiciones del modelo base y del checkpoint de RadixArk.
- Los datos de rendimiento son mediciones del autor en sus propias maquinas; diferencias inferiores al 10% entre arranques estan dentro del ruido segun la propia model card.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que la validacion por parte de la comunidad es practicamente nula.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/willyb23/Qwen4-35B-A3B-NVFP4-FP8-Dense
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint NVFP4 de partida: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Repositorio SGLang: https://github.com/sgl-project/sglang
