# YTan2000/Qwen4.0-35B-A3B-TQ

## Resumen

Qwen4.0-35B-A3B-TQ es una cuantización comunitaria en formato GGUF del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario YTan2000. El modelo base es un MoE híbrido de arquitectura Gated DeltaNet combinada con atención completa, con 40 capas, 256 expertos (8 activos más un experto compartido) y una ventana de contexto nativa de 262.144 tokens. Esta variante redistribuye los pesos en tipos de tensor propietarios (TQT, tipo 306, y FNT-512) diseñados para el motor de inferencia tqLLM.

La relevancia de esta publicación radica en que incorpora la cabeza de Multi-Token Prediction (MTP) de Qwen directamente en el GGUF, lo que permite decodificación especulativa auto-contenida sin necesidad de un modelo borrador separado ni de archivos de manifiesto adicionales. Se ofrecen dos variantes: TQ_XS (27,19 GB, unos 3,1 bpw, KLD 0,1074 frente a BF16) y TQT (31,36 GB, 4,125 bpw, KLD 0,0580 frente a BF16), pensadas para ejecutar el modelo en GPUs de 16 a 24 GB mediante offload parcial de las capas PLE a memoria del sistema.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida Gated DeltaNet + atención completa (40 capas, 256 expertos / 8 activos + 1 compartido), con capa MTP adicional (`block_count=41`, `nextn_predict_layers=1`) |
| Parametros totales | 35B (según nombre del modelo base; recuento de parámetros sin verificar según la ficha de Hugging Face) |
| Parametros activos | 3B (según la designación A3B del modelo base) |
| Longitud de contexto | 262.144 tokens nativos; ejecución verificada hasta 256K con `--qsa-from 4096` en una GPU de 24 GB |
| Tipos de cuantizacion | TQ_XS: FNT-512 (~3,1 bpw); TQT: tipo 306 (4,125 bpw); cabeza MTP: IQ4 |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

Archivos publicados:

| Archivo | Tamano | Descripcion |
|---|---:|---|
| `Qwen4-35B-A3B-TQ_XS.gguf` | 27,19 GB (25,32 GiB) | GGUF MoE FNT-512 (~3,1 bpw) con cabeza MTP IQ4 1207 integrada; KLD 0,1074 frente a BF16 |
| `Qwen4-35B-A3B-TQT.gguf` | 31,36 GB (29,21 GiB) | GGUF MoE TQT (4,125 bpw, tipo 306) con cabeza MTP IQ4 1207 integrada; KLD 0,0580 frente a BF16 |
| `Qwen4-35B-A3B-MTP1207-IQ4.gguf` | 0,51 GB | Bloque MTP 1207 aislado (IQ4, `blk.40.*`) para actualizar sin redescargar |
| `mtp-vocab/qwen4_40960.txt` | 0,24 MB (230 KiB) | Vocabulario de borrador podado de 40.960 tokens (de 248.320) para MTP |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que combina capas Gated DeltaNet con capas de atención completa, configurada como mezcla de expertos con 256 expertos por capa, 8 activos por token y un experto compartido, distribuidos en 40 capas. La ventana de contexto nativa es de 262.144 tokens. La cuantización redistribuye los pesos a 4,125 bpw (TQT) o ~3,1 bpw (FNT-512, TQ_XS), manteniendo la cabeza MTP en IQ4.

La innovación técnica principal de esta ficha es la decodificación especulativa mediante Multi-Token Prediction integrada en el propio GGUF: la capa MTP (`blk.40.*`) propone borradores que el modelo principal verifica, con paridad de texto exacto activando `--exact on`. La cabeza MTP se actualizó el 7 de diciembre de 2026 a la revisión 1207 de Qwen (commit `e45bb952`); fuera del bloque MTP, todos los tensores son idénticos byte a byte a la subida anterior, por lo que la calidad no cambia. No se dispone de información sobre el conjunto de datos de entrenamiento, el número de tokens procesados ni si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Generación de texto conversacional (`pipeline: text-generation`, etiqueta `conversational`).
- Razonamiento con modo de pensamiento desactivable (las pruebas de velocidad se hicieron con "thinking off").
- Generación de código y prosa, con incrementos de rendimiento medidos específicamente en decodificación de código (+24-27 % en GB10 con la nueva cabeza MTP).
- Contexto largo: soporte verificado de hasta 256K tokens mediante atención dispersa cuantizada (`--qsa-from 4096`).
- Decodificación especulativa auto-contenida mediante capa MTP integrada y vocabulario de borrador podado de 40.960 tokens.
- Auto-especulación en bucle con `T=2/3` mediante la función integrada de tqLLM 3.0.0.
- Interfaz de chat integrada (`tqChat`) en el motor tqLLM.
- Idiomas: únicamente inglés según la ficha de Hugging Face.

## Casos de uso

- Asistente de programación en local: la capa MTP integrada acelera la decodificación de código (hasta 161,0 tok/s en RTX 5060 Ti 16 GB con TQT, respuestas de 512 tokens), lo que hace viable un copiloto de código sin conexión.
- Análisis de documentos extensos: con 262.144 tokens de contexto nativo y ejecución verificada hasta 256K en una sola GPU de 24 GB, se pueden procesar libros técnicos o repositorios completos en una única pasada.
- Servidor de inferencia en una sola GPU de consumo: TQ_XS cabe en tarjetas de 16 GB (V100) y TQT en GB10 o Apple Silicon, con offload parcial de capas PLE en tarjetas de 16-24 GB, reduciendo el coste frente a despliegues multi-GPU.
- Procesamiento por lotes en Mac con Apple Silicon: el motor tqLLM 3.2.0 añade prefill más rápido en Mac y permite ejecutar TQT en memoria unificada.
- Experimentación con decodificación especulativa: el bloque MTP aislado (`Qwen4-35B-A3B-MTP1207-IQ4.gguf`, 0,51 GB) permite comparar cabezas de borrador y medir el impacto en velocidad sin volver a descargar los pesos principales.
- Evaluación de calidad de cuantización: las métricas KLD publicadas (0,1074 frente a 0,0580 frente a BF16) sirven para decidir entre TQ_XS y TQT según el presupuesto de VRAM y la tolerancia a la degradación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La ficha proporciona únicamente mediciones de velocidad de decodificación y divergencia KL:

| Metrica | Valor |
|---|---|
| KLD TQ_XS frente a BF16 | 0,1074 |
| KLD TQT frente a BF16 | 0,0580 |
| GB10, TQT, respuestas de 2.048 tokens, código (cabeza MTP antigua -> 1207) | 106,6 -> 135,5 tok/s |
| GB10, TQT, respuestas de 2.048 tokens, prosa (cabeza MTP antigua -> 1207) | 85,3 -> 88,8 tok/s |
| RTX 5060 Ti 16 GB, TQT, respuestas de 512 tokens, código | 129,3 -> 161,0 tok/s |
| RTX 5060 Ti 16 GB, TQT, respuestas de 512 tokens, prosa | 121,2 -> 126,5 tok/s |
| Aceleración de tqLLM 3.0.0 frente a versión anterior | hasta 2,97x en V100, 2,36x en 3090, 1,40x en 5060 Ti |

## Requisitos de hardware

- VRAM: TQ_XS ocupa 27,19 GB (25,32 GiB) y TQT 31,36 GB (29,21 GiB); ambos requieren offload parcial de capas PLE a memoria del sistema en tarjetas de 16-24 GB.
- TQ_XS cabe en V100 de 16 GB y RTX 3090 de 24 GB con offload parcial.
- TQT está orientado a GB10, Apple Silicon y GPUs de 24 GB con PLE en host.
- Existen variantes adicionales del mismo autor: TQX_M para tarjetas de 16 GB y TQX_mini para tarjetas de 8 GB (requieren tqLLM 3.8 o superior).
- Motor obligatorio: tqLLM 3.0.0 o superior (los tipos de tensor TQT `type 306` y FNT-512 `TQ_XS` no se pueden cargar con llama.cpp, Ollama ni LM Studio estándar).
- Instalación: `curl -fsSL https://tqllm.com/install.sh | bash`, `docker pull ytan2000/tqllm:latest` o `ghcr.io/turbo-tan/tqllm:latest`.
- Throughput medido: hasta 135,5 tok/s en código en GB10 y 161,0 tok/s en RTX 5060 Ti 16 GB (TQT, decodificación, greedy, thinking off).
- Para contexto largo en 24 GB: usar `--qsa-from 4096` para activar atención dispersa cuantizada más allá de 4.096 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Motor de ejecucion |
|---|---|---|---|---|---|
| Qwen4.0-35B-A3B-TQ (este) | 35B totales / 3B activos | 262.144 nativos; 256K verificado en 24 GB | TQT (4,125 bpw) y FNT-512 (~3,1 bpw) | apache-2.0 | Exclusivamente tqLLM 3.0.0+ |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | 262.144 | BF16 | no disponible en esta ficha | Motores estándar compatibles con la arquitectura base |
| Unsloth UD-IQ4_XS (mencionado) | 35B totales / 3B activos | 262.144 | GGUF IQ4_XS dinámico | no disponible en esta ficha | llama.cpp y compatibles |
| NVFP4 (mencionado) | 35B totales / 3B activos | 262.144 | NVFP4 | no disponible en esta ficha | Motores compatibles con NVFP4 |
| Qwen4-35B-A3B-TQX / TQX_M / TQX_mini | 35B totales / 3B activos | 262.144 | Variantes TQX para 16 GB y 8 GB | apache-2.0 | tqLLM 3.8+ |

La diferencia clave frente a las cuantizaciones estándar es la integración de la cabeza MTP para especulación y el requisito de tqLLM como único motor compatible; Unsloth UD-IQ4_XS y NVFP4 figuran en la model card únicamente como escalones de comparación de la cabeza MTP, sin datos de rendimiento detallados.

## Limitaciones y advertencias

- Compatibilidad restringida: los tipos de tensor propietarios no pueden cargarse con llama.cpp, Ollama ni LM Studio estándar; el despliegue exige tqLLM 3.0.0 o superior.
- Idiomas: la ficha declara únicamente inglés; no hay soporte multilingüe documentado.
- Cuantización agresiva: TQ_XS presenta un KLD de 0,1074 frente a BF16, más de diez veces superior al de TQT (0,0580), con degradación potencialmente apreciable en tareas sensibles.
- Offload a host: en tarjetas de 16-24 GB las capas PLE se descargan a memoria del sistema, lo que introduce latencia adicional no cuantificada en la ficha.
- Resolución de bugs: si se usaron versiones antiguas de los archivos (cabeza MTP anterior), los sha256 están en el historial de revisiones; conviene verificar las sumas actuales.
- Recuento de parámetros sin verificar según la propia ficha de Hugging Face.
- Riesgo de alucinación y sesgos: no hay documentación específica del modelo base en la información disponible; rigüe la política de uso responsable habitual de modelos apache-2.0.
- Para contexto largo, la atención dispersa cuantizada (`--qsa-from 4096`) degrada la atención frente a la ventana completa; no se ha publicado una evaluación separada de calidad en ese régimen.

## Enlaces

- Hugging Face: https://huggingface.co/YTan2000/Qwen4.0-35B-A3B-TQ
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante TQX: https://huggingface.co/YTan2000/Qwen4-35B-A3B-TQX
- Motor tqLLM: https://github.com/turbo-tan/tqllm
- Sitio del motor: https://tqllm.com
- Release tqLLM 3.2.0: https://github.com/turbo-tan/tqllm/releases/tag/v3.2.0
- Release tqLLM 3.0.0: https://github.com/turbo-tan/tqllm/releases/tag/v3.0.0
- Imagen Docker: https://hub.docker.com/r/ytan2000/tqllm
- Thumbnail: https://huggingface.co/YTan2000/Qwen4.0-35B-A3B-TQ/resolve/main/thumbnail.png
