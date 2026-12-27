# olnnn/Qwen4-35B-A3B-EMEANS

## Resumen
Qwen4-35B-A3B-EMEANS es una familia de cuantizaciones GGUF en formato propietario "E-Means" del modelo base Qwen4-35B-A3B, publicada por el usuario olnnn (repositorio olnnn). Se trata de un transformer de mezcla de expertos (MoE) con 56.378.232.736 parámetros totales y 3B parámetros activos, distribuido en tres variantes de compresión (EM-SMP, EM-Q4 y EM-Q6) diseñadas para maximizar la fidelidad numérica respecto a BF16 al tiempo que reducen el tamaño en disco y permiten un ajuste automático de VRAM/RAM en GPUs de consumo.

La relevancia del proyecto reside en su apuesta por formatos de cuantización especializados (E-Means) con kernels propios: los archivos no funcionan en llama.cpp estándar y requieren el motor llama.cpp-emeans (release v0.6.0-emeans). El autor añade además LAD (Look-Ahead Drafter), un sustituto de 104 MB para la cabeza MTP del modelo base que acelera la decodificación especulativa sin pérdida de calidad verificada.

El repositorio ocupa 175,9 GB, está etiquetado como apache-2.0 y cuenta con 14.806 descargas y 2 likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer; 256 expertos intactos |
| Parámetros totales | 56.378.232.736 (metadatos del Hub) |
| Parámetros activos | 3B |
| Longitud de contexto | Hasta 396K tokens con caché KV q8_0 y auto-ajuste (según el autor); contexto de entrenamiento no disponible |
| Tipos de cuantización | E-Means EM-SMP (mixta Q3/Q4 + Q8 dense, 22,08 GiB), EM-Q4 (uniforme 4 bits, 25,54 GiB), EM-Q6 (uniforme 6 bits, 33,23 GiB) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (tipos nativos E-Means, no compatibles con llama.cpp estándar); LAD en safetensors |

## Arquitectura y entrenamiento
El modelo subyacente es Qwen4-35B-A3B, un transformer MoE de 56,38B parámetros totales con 3B activos por token y 256 expertos. El autor no documenta detalles sobre el conjunto de entrenamiento del modelo base (número de tokens, composición del dataset ni si se aplicaron RLHF, DPO u otras técnicas de alineamiento); toda esa información no está disponible en la model card.

La contribución técnica del repositorio es el método E-Means, consistente en tablas de búsqueda (LUT) de cuantización con kernels específicos implementados en llama.cpp-emeans, junto con caché LRU de expertos en GPU y verificación especulativa MTP ajustada. El componente LAD sustituye la cabeza blk.40 (MTP) del modelo original: las capas blk.0–39 permanecen idénticas byte a byte y la verificación especulativa comprueba cada token propuesto contra los logits exactos del modelo base, lo que el autor describe como una ampliación matemáticamente sin pérdida. La aplicación del parche LAD tarda aproximadamente dos segundos.

## Capacidades
- Generación de texto y conversación multi-turno (el repositorio está etiquetado como conversational).
- Razonamiento y modo think, con las etiquetas think propias del modelo al que se hace referencia en la documentación del autor.
- Generación de código, con pruebas en HumanEval, HumanEval+ y MBPP.
- Decodificación especulativa mediante MTP con el borrador LAD.
- Cuantizaciones con yuxtaposición de precisión mixta (EM-SMP) para maximizar el ajuste en VRAM limitada.
- Compatibilidad con endpoints del Hub (etiqueta endpoints_compatible).
- Capacidades multilingües, de tool calling, agentes, visión, audio o matemáticas: no disponibles en la información proporcionada.

## Casos de uso
- Asistente de programación local en GPUs de consumo: con EM-Q4 y LAD se obtienen 67,87 tok/s en una RX 6700 XT de 12 GB sobre un prompt de código de ~8.750 tokens; el modelo permite autocompletado y refactorización sin salir del equipo.
- Despliegue en GPUs de 24 GB con residencia total en VRAM: EM-SMP (22,08 GiB) cabe al 100% en una NVIDIA L4 y alcanza 77,46 tok/s con LAD MTP-2 y 828–836 tok/s de prefill a 8k.
- Contexto largo en aplicaciones de análisis de documentos: el autor reporta ajuste automático de contexto hasta 396K tokens con caché KV q8_0, útil para resumir o consultar repositorios y corpus extensos.
- Generación de código en pipelines internos: integrable como servidor GGUF compatible con endpoints del Hub y verificable frente a HumanEval (95,7%) y MBPP (88,1%) en la versión EM-SMP.
- Sustitución de cuantizaciones estándar en usuarios con VRAM limitada: LAD acelera incluso cuantizaciones de llama.cpp estándar (Unsloth UD-IQ3_S sube de 20,27 a 30,04 tok/s, +48,2%).
- Experimentación en investigación de cuantización: las variantes EM-Q4 (KLD 0,1476; 85,60% de coincidencia Top-1) y EM-Q6 (KLD 0,0525; 90,80%) permiten medir el compromiso entre tamaño y fidelidad frente a BF16.
- Evaluación de decodificación especulativa: LAD (104 MB) es un banco de pruebas ligero para medir aceptación de borradores MTP en un MoE de 56B con solo 3B activos.

## Benchmarks y rendimiento

Calidad (referencia frente a BF16 sin comprimir, según el autor):

| Variante | Tamaño en disco | Precisión | Mean KLD | Coincidencia Top-1 |
|---|---:|---|---:|---:|
| EM-Q6 | 33,23 GiB | Uniforme 6 bits | 0,0525 | 90,80% |
| EM-Q4 | 25,54 GiB | Uniforme 4 bits | 0,1476 | 85,60% |
| EM-SMP | 22,08 GiB | Mixta Q3/Q4 + Q8 dense | 0,1770 | 83,05% |

Calidad de código reportada para EM-SMP: WikiText-2 PPL 7,980; HumanEval 95,7%; HumanEval+ 90,2%; MBPP 88,1%.

Rendimiento en RX 6700 XT (12 GB, 384 GB/s), prompt de código de ~8.750 tokens, 256 tokens generados, KV q8_0:

| Variante / motor | Prefill (pp8k) | Sin MTP | MTP de Qwen estándar | MTP con LAD | Ganancia LAD |
|---|---:|---:|---:|---:|---:|
| EM-SMP | 640,8 tok/s | 53,92 tok/s | 58,23 tok/s | 69,01 tok/s (71,32 en modo think) | +28,0% |
| EM-Q4 | 572,1 tok/s | 47,02 tok/s | 48,27 tok/s | 67,87 tok/s | +44,3% |
| EM-Q6 | 429,6–481,2 tok/s | 31,72 tok/s | 40,98 tok/s | 48,65 tok/s | +53,4% |
| Unsloth UD-IQ3_S (llama.cpp estándar) | 214,4 tok/s | 20,27 tok/s | 25,68 tok/s | 30,04 tok/s | +48,2% |

Rendimiento en NVIDIA L4 (24 GB, 300 GB/s), mismas condiciones:

| Variante | Prefill (pp8k) | Sin MTP | MTP de Qwen estándar (MTP-2) | MTP con LAD (MTP-2) | Ganancia LAD |
|---|---:|---:|---:|---:|---:|
| EM-SMP (100% VRAM) | 828,6–836,4 tok/s | 45,53 tok/s | 62,13 tok/s | 77,46 tok/s | +70,1% |
| EM-Q4 (87,4% VRAM) | 297,0 tok/s | 41,31 tok/s | 41,01 tok/s | 46,87 tok/s | +13,5% |
| EM-Q6 (59,4% VRAM) | 215,7 tok/s | 34,60 tok/s | 36,26 tok/s | 38,58 tok/s | +11,5% |

A contextos largos en RX 6700 XT, el autor reporta 56,84 tok/s a 32k de código y 51,91 tok/s a 32k de prosa con LAD v5.1. No se han publicado resultados de benchmarks estándar de MMLU, GSM8K u otros en la información disponible.

## Requisitos de hardware
- VRAM estimada: EM-SMP 22,08 GiB, EM-Q4 25,54 GiB y EM-Q6 33,23 GiB de pesos; el autor reporta contexto auto-ajustado de 396K con KV q8_0 en 12 GB para las tres variantes.
- GPUs validadas: AMD RX 6700 XT (12 GB) y NVIDIA L4 (24 GB). No se reportan mediciones en A100, H100 ni RTX 4090.
- Ajuste en GPU de consumo: EM-SMP y EM-Q4 caben en una GPU de 12 GB con desalojo de expertos a NVMe/CPU; EM-SMP es la opción diseñada para residir al 100% en VRAM en 24 GB.
- Despliegue: exclusivamente con llama.cpp-emeans v0.6.0-emeans (binarios Windows y Linux para AMD, NVIDIA y CPU). Los GGUF estándar de este repositorio no se ejecutan en llama.cpp corriente.
- Latencia y throughput: 67,87 tok/s (EM-Q4) y 69,01 tok/s (EM-SMP) en RX 6700 XT; 77,46 tok/s (EM-SMP) en L4; prefill de 828–836 tok/s a 8k en L4.

## Comparativa con modelos similares

| Modelo / formato | Tamaño en disco | Prefill pp8k (RX 6700 XT) | Throughput (no MTP) | Compatibilidad | Licencia |
|---|---|---:|---:|---|---|
| Qwen4-35B-A3B EM-SMP (este repositorio) | 22,08 GiB | 640,8 tok/s | 53,92 tok/s | Solo llama.cpp-emeans | apache-2.0 |
| Qwen4-35B-A3B EM-Q4 (este repositorio) | 25,54 GiB | 572,1 tok/s | 47,02 tok/s | Solo llama.cpp-emeans | apache-2.0 |
| Strata Balanced (Q4-Lite 0.1.75.1) | 31,81 GiB (2 archivos) | 240,4 tok/s | 32,30 tok/s | Motor Strata | no disponible |
| Unsloth UD-IQ3_S (Qwen4-35B-A3B) | 28,60 GB (2 shards) | 214,4 tok/s | 20,27 tok/s | llama.cpp estándar | apache-2.0 |

Las variantes E-Means rinden entre 1,5 y 2,9 veces más en prefill y entre 1,7 y 2,7 veces más en generación que UD-IQ3_S en la misma GPU, a costa de requerir un motor binario específico y de un tamaño en disco algo mayor en el caso de EM-Q4.

## Limitaciones y advertencias
- Dependencia de motor: los archivos GGUF usan tipos E-Means propietarios y no cargan en llama.cpp estándar, Ollama, vLLM ni TGI; requieren llama.cpp-emeans v0.6.0-emeans, lo que añade riesgo de mantenimiento y de seguridad de la cadena de suministro en producción.
- Requiere descarga y ejecución de binarios de terceros (prebuilt para Windows y Linux) publicados en un repositorio GitHub personal; conviene verificar builds antes de usar en entornos sensibles.
- Idiomas soportados no documentados en el repositorio: la calidad multilingüe no está verificada por el autor.
- Riesgo de alucinación del modelo base sin evaluar de forma independiente; las mediciones de calidad son del autor y se basan en KLD, coincidencia Top-1 y tres benchmarks de código.
- Benchmarks medidos con un único prompt (~8.750 tokens) y 256 tokens generados, sobre una sola RX 6700 XT y una L4; no hay datos en A100, H100 ni RTX 4090.
- El contexto de 396K depende de configuración de KV q8_0 y del ajuste automático de memoria; el contexto de entrenamiento real del modelo base no está documentado.
- Licencia apache-2.0 declarada, pero debe verificarse con la del modelo base Qwen/Qwen4-35B-A3B antes de uso comercial.
- Repositorio con solo 2 likes y autor individual: mantenimiento y soporte comunitario limitado.
- El borrador LAD modifica blk.40 del modelo; aunque el autor lo presenta como sin pérdida, es un componente externo adicional a la cuantización y debe tratarse con cautela en validaciones.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/olnnn/Qwen4-35B-A3B-EMEANS
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Archivo EM-Q4: https://huggingface.co/olnnn/Qwen4-35B-A3B-EMEANS/resolve/main/Qwen4-35B-A3B-EM-Q4.gguf
- Archivo EM-Q6: https://huggingface.co/olnnn/Qwen4-35B-A3B-EMEANS/resolve/main/Qwen4-35B-A3B-EM-Q6.gguf
- Archivo EM-SMP: https://huggingface.co/olnnn/Qwen4-35B-A3B-EMEANS/resolve/main/Qwen4-35B-A3B-EM-SMP.gguf
- LAD safetensors: https://huggingface.co/olnnn/Qwen4-35B-A3B-EMEANS/resolve/main/LAD/Qwen4-35B-A3B-LAD-v5.1.safetensors
- Script de parcheo LAD: https://huggingface.co/olnnn/Qwen4-35B-A3B-EMEANS/resolve/main/LAD/patch_lad.py
- Motor llama.cpp-emeans v0.6.0-emeans: https://github.com/olsn-bit/llama.cpp-emeans/releases/tag/v0.6.0-emeans
