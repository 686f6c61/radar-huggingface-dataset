# sdworld/Qwen4-35B-A3B-H32-SF4D64

## Resumen

Qwen4-35B-A3B-H32-SF4D64 es una cuantización de muy baja precisión (2,625 bits por peso) del modelo MoE RadixArk/Qwen4-35B-A3B-NVFP4, publicada por el usuario sdworld el 14 de diciembre de 2026. El modelo emplea una arquitectura de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos, según la nomenclatura del identificador, y está diseñado específicamente para GPUs NVIDIA Blackwell (RTX 5090 `sm_120a` y DGX Spark GB10 `sm_121a`) mediante el motor de inferencia ferrite-qwen4, escrito en Rust.

El formato de cuantización H32-SF4D64 combina una transformada de Walsh-Hadamard de 32 puntos con cuantización vectorial 4D con factorización de signo (SF4D-64, 4 bits de signo y un codebook gaussiano universal Q2.6 de 6 bits) y escalas FP8 E4M3 por grupos de 64. Se aplica a las 40 capas y 30.720 matrices de expertos enrutados, logrando una reducción del 41,7 % de DRAM en la parte MoE frente a NVFP4. La calibración utiliza compensación Hessiana Block-LDLQ amortiguada (damp = 0,50) sobre 32.768 tokens diversos, con un SNR medio de salida de 17,34 dB.

Su relevancia radica en que permite ejecutar un modelo MoE de 35.000 millones de parámetros en una RTX 5090 de 32 GiB con aproximadamente 15,1 GiB de pesos en GPU, manteniendo una calidad cercana al modelo base NVFP4 (88,42 % frente a 89,55 % en q4-oracle) y mejorando el rendimiento entre un 7,1 % y un 17,6 % según el escenario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), cuantización H32-SF4D64 |
| Parametros totales | 35.000 millones (según identificador; recuento no verificado) |
| Parametros activos | 3.000 millones (según identificador; recuento no verificado) |
| Longitud de contexto | no disponible (la model card menciona configuraciones de 4×128k en pruebas) |
| Tipos de cuantizacion | 2,625 bits/peso: H_32 (Walsh-Hadamard de 32 puntos) + SF4D-64 (4 bits de signo + codebook gaussiano Q2.6 de 6 bits) + escalas FP8 E4M3 por grupos de 64 |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería ferrite-qwen4) |
| Modelo base | RadixArk/Qwen4-35B-A3B-NVFP4 |
| Tamaño del repositorio | 39,4 GB |
| Capas / matrices cuantizadas | 40 capas, 30.720 matrices de expertos enrutados |
| Calibración | Block-LDLQ Hessiano amortiguado (damp = 0,50), 32.768 tokens, SNR medio 17,34 dB |
| Hardware objetivo | NVIDIA Blackwell: RTX 5090 (sm_120a) y DGX Spark GB10 (sm_121a) |

## Arquitectura y entrenamiento

El modelo subyacente es una arquitectura MoE de tipo transformer con 35.000 millones de parámetros totales y 3.000 millones activos por token, según la nomenclatura del identificador. Esta ficha no dispone de información detallada sobre el dataset de entrenamiento original, el número de tokens, la composición del corpus ni si se aplicaron técnicas de RLHF o DPO en el modelo base.

La innovación técnica de esta versión reside en la cuantización. El pipeline H32-SF4D64 aplica primero una transformada de Walsh-Hadamard de 32 puntos sobre los pesos, después una cuantización vectorial 4D con factorización de signo (SF4D-64, con 4 bits de signo y un codebook gaussiano universal Q2.6 de 6 bits implementado mediante dos LUTs en registros de warp con `__shfl_sync` y sin memoria compartida) y finalmente escalas FP8 E4M3 por grupos de 64. La compensación de error se realiza mediante Block-LDLQ Hessiano amortiguado con damp = 0,50 sobre 32.768 tokens de calibración. El resultado son 2,625 bits por peso en las 40 capas y 30.720 matrices de expertos enrutados, lo que reduce un 41,7 % la DRAM de la parte MoE frente a NVFP4. El repositorio incluye los scripts de cuantización (`quantize_h32_sf4d.py`) y la documentación del formato (`H32_SF4D_2P6B.md`).

## Capacidades

- Generación de texto en inglés y edición de prosa: la model card reporta pruebas de rendimiento en tareas de prosa de 1k tokens y edición de 1k tokens.
- Razonamiento matemático: resultados de GSM8K-150 del 96,00 % con effort=off y del 96,67 % con effort=medium.
- Modo de esfuerzo configurable (effort=off / effort=medium), que ajusta la profundidad de razonamiento.
- Decodificación especulativa mediante DFlash2 (B=8), integrada en el motor ferrite-qwen4.
- Procesamiento de contexto largo: la model card menciona pruebas con `long_qsa` (63/64) y configuraciones de 4×128k de contexto.
- Inferencia multi-stream: rendimiento medido con 4 y 8 streams concurrentes.
- Determinismo verificado: test-rowseq sin flips en K=2..31 y test-prefilldet con 0/5 diferencias.
- Soporte de tool calling, function calling, agentes y capacidades multimodales: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en RTX 5090: con aproximadamente 15,1 GiB de pesos en GPU (unos 26,5 GiB de VRAM total con 4×128k de contexto y DFlash2), el modelo cabe en una GPU de consumo de 32 GiB, lo que permite ejecutar un MoE de 35.000 millones de parámetros en un equipo de sobremesa.
- Despliegue en DGX Spark GB10: con FERRITE_PLE_GPU=1 los pesos vivos ocupan 34,18 GiB (7,03 GiB menos que el base NVFP4), con un arranque en frío de 11,3 s, adecuado para estaciones de trabajo compactas con 121,6 GiB de memoria unificada.
- Servicio de razonamiento matemático: los resultados de GSM8K-150 (96,00-96,67 %) lo hacen apto para resolución de problemas aritméticos y tutoría matemática en producción, con el modo effort ajustable según la latencia objetivo.
- Edición y generación de prosa a alta velocidad: el rendimiento de 256,9 tokens/s en edición de 1k tokens (+9,7 % frente al base) lo hace adecuado para herramientas de reescritura y asistencia de escritura en tiempo real.
- Servidores de inferencia multi-usuario: con 222,8 tokens/s en 4 streams y 332,0 tokens/s en 8 streams (+13,4 % y +17,6 % frente al base), es adecuado para servir varios usuarios concurrentes en una sola GPU.
- Contexto largo en aplicaciones de análisis documental: las pruebas con `long_qsa` (63/64, mean|dlp| = 0,024) y las configuraciones de 4×128k sugieren viabilidad para tareas de recuperación y análisis sobre documentos extensos.
- Pipelines deterministas: los tests de determinismo (0 flips en rowseq, 0/5 diferencias en prefilldet) permiten usar el modelo en flujos donde la reproducibilidad bit a bit sea requisito.

## Benchmarks y rendimiento

Resultados publicados en la model card (DGX Spark GB10 único, ferrite-qwen4 + DFlash2 B=8):

| Benchmark | H32-SF4D64 | Base NVFP4 |
|---|---|---|
| q4-oracle | 626/708 (88,42 %) | 634/708 (89,55 %) |
| long_qsa | 63/64 (mean\|dlp\| = 0,024) | no disponible |
| GSM8K-150 (effort=off) | 96,00 % | no disponible |
| GSM8K-150 (effort=medium) | 96,67 % | 98,00 % |
| Throughput 1k prosa | 112,0 tokens/s (+7,1 %) | 104,6 tokens/s |
| Throughput 1k edición | 256,9 tokens/s (+9,7 %) | 234,2 tokens/s |
| Throughput 4 streams | 222,8 tokens/s (+13,4 %) | 196,4 tokens/s |
| Throughput 8 streams | 332,0 tokens/s (+17,6 %) | 282,3 tokens/s |

Resultado adicional: SparkModelBench (7 lanes, puntuación local) = 83,6 en un DGX Spark.

## Requisitos de hardware

- VRAM en RTX 5090 (32 GiB) con FERRITE_PLE_GPU=0: aproximadamente 15,1 GiB de pesos en GPU y unos 26,5 GiB de VRAM total con 4×128k de contexto y DFlash2; arranque en frío de 6,6 s.
- Memoria en DGX Spark GB10 (121,6 GiB) con FERRITE_PLE_GPU=1: 34,18 GiB de pesos vivos (7,03 GiB menos que el base NVFP4); arranque en frío de 11,3 s.
- GPUs soportadas: exclusivamente NVIDIA Blackwell, RTX 5090 (sm_120a) y DGX Spark GB10 (sm_121a), según la model card.
- Cabe en GPU de consumo: sí, en RTX 5090 de 32 GiB.
- Opciones de despliegue: motor ferrite-qwen4 (Rust, repositorio Qwen4_SD_RUST_Engine) con scripts `deploy.sh nvfp2-5090` y `deploy.sh nvfp2-spark`; soporte de vLLM, llama.cpp, Ollama o TGI: no disponible.
- Throughput medido: 112,0 tokens/s en prosa 1k, 256,9 tokens/s en edición 1k, 222,8 tokens/s en 4 streams y 332,0 tokens/s en 8 streams (DGX Spark GB10 único).
- Latencia: no disponible de forma explícita; el arranque en frío es de 6,6 s en RTX 5090 y 11,3 s en DGX Spark.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-H32-SF4D64 | 35B totales / 3B activos (no verificado) | no disponible (pruebas con 4×128k) | q4-oracle 88,42 %; GSM8K-150 96,00-96,67 % | no disponible | Hugging Face (33 descargas) |
| RadixArk/Qwen4-35B-A3B-NVFP4 (base) | 35B totales / 3B activos (no verificado) | no disponible | q4-oracle 89,55 %; GSM8K-150 98,00 % (effort=medium) | no disponible | Hugging Face |
| H16-NVFP2-Dual-G8 (formato legacy del mismo autor) | misma familia Qwen4-35B-A3B | no disponible | no disponible | no disponible | repositorio del motor ferrite-qwen4 |

No se dispone de datos de otros modelos comparables de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización a 2,625 bits/peso introduce una pérdida de calidad medible: q4-oracle baja de 89,55 % a 88,42 % y GSM8K-150 (effort=medium) de 98,00 % a 96,67 % respecto al base NVFP4.
- El modelo está restringido a GPUs NVIDIA Blackwell (sm_120a y sm_121a); no funciona en arquitecturas anteriores según la model card.
- Requiere el motor ferrite-qwen4 específico; no se documenta compatibilidad con vLLM, llama.cpp, Ollama u otros runtimes.
- La licencia no está disponible, por lo que no se puede confirmar el uso comercial.
- Los idiomas soportados no están disponibles; las pruebas publicadas son en inglés.
- El recuento de parámetros del identificador no está verificado y no debe usarse para inferir el tamaño de los pesos ni la VRAM.
- La longitud de contexto oficial no está disponible; las referencias a 128k provienen de configuraciones de prueba del motor.
- El modelo tiene 33 descargas y 0 likes, lo que indica una validación comunitaria muy limitada.
- No se han publicado datos sobre sesgos, tasas de alucinación ni evaluación multilingüe.
- El formato de cuantización es propietario del ecosistema ferrite-qwen4; la reproducción requiere compilar el motor desde el repositorio y ejecutar el paso de calibración `dump-moe-cal`.

## Enlaces

- Hugging Face: https://huggingface.co/sdworld/Qwen4-35B-A3B-H32-SF4D64
- Modelo base: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Motor ferrite-qwen4: https://github.com/deathbyorderfill/Qwen4_SD_RUST_Engine
- Documentación del formato H32-SF4D64: quantization/H32_SF4D_2P6B.md (en el repositorio de Hugging Face)
- Script de cuantización: quantization/quantize_h32_sf4d.py (en el repositorio de Hugging Face)
- Documentación del formato legacy H16-NVFP2-Dual-G8: quantization/NVFP2_H16_D8.md (en el repositorio de Hugging Face)
