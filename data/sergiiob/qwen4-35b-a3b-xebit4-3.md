# SergiioB/Qwen4-35B-A3B-XeBit4.3

## Resumen

Qwen4-35B-A3B-XeBit4.3 es una cuantizacion del modelo Qwen4-35B-A3B (Qwen) realizada por el usuario SergiioB, empaquetada en formato XeBit y optimizada para su ejecucion nativa sobre GPUs Intel Arc Xe2 (Battlemage) mediante el runtime xe-serve v0.5.0. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con vision integrada, publicado bajo licencia Apache 2.0 y orientado a tareas image-text-to-text y conversacionales.

La cuantizacion aplica una receta mixta de precision: capas densas y experto compartido en W8A16 INT8, experto enrutado gate_up en XeBit3, down_proj enrutado en XeBit4 y lm_head por fila en W8A16, alcanzando 4,29 bits efectivos por peso. El checkpoint ocupa 17,5 GiB en disco para los shards del decodificador y requiere 16,24 GiB de VRAM en GPU, con posibilidad de repartirse en 2 GPUs a 8,14 GiB por tarjeta mediante tensor parallelism.

Su relevancia actual radica en que habilita contextos verificados de hasta 448K tokens en una sola Arc Pro B65/B70 y de hasta 1M en configuracion de dos tarjetas, con velocidades medidas de 110,4 a 225,1 tok/s segun configuracion y modo de decodificacion especulativa. Es, por tanto, una pieza pensada para desplegar modelos MoE de gran contexto sobre hardware Intel Arc, un nicho poco cubierto por los runtimes habituales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con vision integrada; formato de pesos XeBit |
| Parametros totales | 35.0376B en el decodificador (excluyendo tabla PLE host/NVMe); 6.911.239.331 parametros reportados en safetensors del repo |
| Parametros activos | no disponible |
| Longitud de contexto | Verificados: 448K en 1x B65/B70; 224K en 1x B60 (256K con --no-mtp); 128K en 2x B580 (--no-mtp); 320K en 2x B50; 1M en 2x B65/B70 |
| Tipos de cuantizacion | XeBit4.3 (4,29 bpw efectivos): W8A16 INT8 denso + experto compartido, XeBit3 gate_up enrutado, XeBit4 down_proj enrutado, W8A16 por fila en lm_head |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (shards del decodificador + qwen4_vision.safetensors de 851,8 MiB + tensor_sha256_manifest.json) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture-of-Experts con capacidad multimodal de vision, disenado para entrada image-text-to-text. La cuantizacion XeBit4.3 no modifica la topologia: mantiene el decodificador MoE y anade un modulo de vision empaquetado aparte (qwen4_vision.safetensors). La receta de cuantizacion combina precisiones por modulo: capas densas y experto compartido en INT8 W8A16, gates y up_proj del experto enrutado en XeBit3, down_proj enrutado en XeBit4 y lm_head por fila en W8A16.

No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO en el modelo base. La model card si documenta innovaciones de inferencia: decodificacion especulativa MTP-2 y DFlash-2 (con drafter lossless de 0,74 GiB), una tabla PLE (ngram) alojada en host/NVMe para reducir presion de VRAM, y soporte experimental de adaptadores Looped (--loop) compatibles con sliderforthewin/Looped-Qwen4-35B-A3B. El checkpoint incluye un manifiesto SHA-256 fail-closed para verificar integridad de tensores.

## Capacidades

- Generacion de texto conversacional multi-turno con ventanas de contexto extensas (hasta 1M tokens en 2x B65/B70).
- Razonamiento y generacion de codigo, con calidad medida frente a referencia BF16 (KL 0,1915 en codigo, Top-1 90,6%).
- Vision multimodal: entrada de imagenes mediante --vision, con modulo de 851,8 MiB incluido en el repo.
- Decodificacion especulativa MTP-2 y DFlash-2 para acelerar la generacion (hasta 225,1 tok/s en 2x B70).
- Soporte de adaptadores Looped experimentales (--loop --loop-depth 2|3).
- Compatibilidad con tabla PLE ngram alojada en host/NVMe para contextos largos con poca VRAM.
- Tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional de contexto largo en estacion de trabajo Intel Arc: desplegar el checkpoint en una Arc Pro B70 con 448K tokens de contexto permite mantener conversaciones multi-turno con documentos extensos sin truncar, usando xe-serve como servidor compatible con API.
- Analisis de documentos e imagenes combinados: con --vision activado, el modelo procesa entradas image-text-to-text, adecuado para extraer informacion de capturas, diagramas o documentos escaneados junto a texto.
- Generacion de codigo en pipelines locales: la medicion de KL 0,1915 y Top-1 90,6% en codigo frente a BF16 indica que la cuantizacion preserva calidad suficiente para autocompletado y refactorizacion en entornos de desarrollo con GPU Arc.
- Procesamiento por lotes de textos muy largos: con 1M de contexto en 2x B65/B70, se pueden resumir o clasificar libros completos, expedientes o bases de conocimiento en una sola pasada.
- Servicio de inferencia en clúster pequeno de Arc: con --tp 2 y DFlash-2 se alcanzan 225,1 tok/s, suficiente para servir a varios usuarios concurrentes en un nodo de dos tarjetas.
- Evaluacion y benchmarking de cuantizaciones: el repo incluye manifiesto SHA-256 y receta reproducible, util para investigadores que comparan tiers XeBit (4.3, 4.9, 6.1, 8.6) sobre el mismo modelo base.
- Prototipado con adaptadores Looped: el soporte --loop permite experimentar con profundidad de bucle 2 o 3 sin cambiar de checkpoint.

## Benchmarks y rendimiento

| Metrica | Valor (XeBit4.3) |
|---|---|
| WikiText-2 KL vs BF16 | 0,1165 [0,105; 0,128] |
| WikiText-2 Top-1 / 5 / 10 | 85,5% / 98,9% / 99,5% |
| WikiText-2 PPL | 7,364 |
| Code KL vs BF16 | 0,1915 [0,167; 0,218] |
| Code Top-1 / 5 / 10 | 90,6% / 98,7% / 99,4% |
| Code PPL | 2,247 |
| Throughput 1x Arc Pro B70 (serial / MTP-2 / DFlash-2) | 110,4 / 172,8 / 183,3 tok/s |
| Throughput 2x Arc Pro B70 (serial / MTP-2 / DFlash-2) | 142,3 / 218,7 / 225,1 tok/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible; las cifras anteriores son mediciones de fidelidad de cuantizacion y velocidad del runtime xe-serve v0.5.0.

## Requisitos de hardware

- VRAM de inferencia: 16,24 GiB para el decodificador; 8,14 GiB por GPU en configuracion --tp 2. Vision anade 1,0 GiB y reduce aproximadamente 44K tokens de KV en 1 GPU.
- Disco: 17,5 GiB de shards del decodificador mas 851,8 MiB de vision; la tabla PLE ocupa 9,54 GiB (ngram_int8_row128.bin) o una version reducida de 9,54 GiB (ngram_lm4_row128.bin) en host/NVMe.
- GPUs verificadas: 1x Arc Pro B60 (24 GB), 1x B65/B70, 2x B580, 2x B50, 2x B65/B70. La B50 de 16 GB requiere el tier XeBit3 con --no-mtp.
- No cabe en GPUs consumer Arc de gama baja (B570 10 GB, B580 12 GB en single-card); el soporte host-RAM MoE para esas tarjetas esta previsto para xe-serve v0.6.0.
- Despliegue: exclusivamente mediante xe-serve v0.5.0+ (no es compatible con vLLM, llama.cpp, Ollama ni TGI en el formato XeBit).
- Latencia y throughput: 110,4 a 225,1 tok/s segun configuracion y modo de decodificacion (serial, MTP-2, DFlash-2).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (WT2 KL) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-XeBit4.3 | 35,04B (4,29 bpw) | 448K (1 GPU B65/B70) | 0,1165 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-XeBit4.9 | 35,04B (4,91 bpw) | 384K (1 GPU B65/B70) | 0,0749 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-XeBit6.1 | 35,04B (6,11 bpw) | 192K (1 GPU B65/B70) | 0,0660 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-XeBit8.6 | 35,04B (8,56 bpw) | 896K (2x B65/B70) | 0,0455 | Apache 2.0 | Hugging Face |

Los cuatro tiers pertenecen a la misma escalera de cuantizacion del mismo modelo base y comparten licencia y runtime. La eleccion entre ellos es un compromiso entre calidad (KL), VRAM y contexto maximo verificado. No se dispone de comparacion con modelos de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion introduce perdida de calidad medible: KL de 0,1165 en WikiText-2 y 0,1915 en codigo frente a BF16, con Top-1 del 85,5% y 90,6% respectivamente; no es equivalente al modelo sin cuantizar.
- Dependencia total del runtime xe-serve v0.5.0+ y del hardware Intel Arc Xe2; no es portable a CUDA, ROCm ni CPU con los runtimes habituales.
- Requiere descargar por separado la tabla PLE (9,54 GiB) alojada en host/NVMe, lo que anade requisitos de RAM y almacenamiento.
- El modo vision consume 1,0 GiB adicionales de VRAM y reduce el contexto disponible en 1 GPU.
- El soporte de adaptadores Looped es experimental y los deltas de KL/Top-1 frente a T=1 estan dentro del ruido del benchmark.
- Idiomas soportados no documentados; no se puede garantizar cobertura multilingue.
- No hay datos publicados sobre sesgos, tasas de alucinacion ni evaluaciones de seguridad del modelo base ni de la cuantizacion.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/SergiioB/Qwen4-35B-A3B-XeBit4.3
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime xe-serve: https://github.com/SergiioB/xe-serve
- Coleccion xe-serve Qwen4-35B-A3B: https://huggingface.co/collections/SergiioB/xe-serve-qwen4-35b-a3b-arc-pro-b50-b60-b70-6b13db5dbb20ee56eb44363f
- Tier XeBit4.9: https://huggingface.co/SergiioB/Qwen4-35B-A3B-XeBit4.9
- Tier XeBit6.1: https://huggingface.co/SergiioB/Qwen4-35B-A3B-XeBit6.1
- Tier XeBit8.6: https://huggingface.co/SergiioB/Qwen4-35B-A3B-XeBit8.6
- Tier XeBit3 (para B50): https://huggingface.co/SergiioB/Qwen4-35B-A3B-XeBit3
- Tabla PLE: https://huggingface.co/SergiioB/Qwen4-35B-A3B-PLE
- Drafter DFlash-2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Adaptador Looped: https://huggingface.co/sliderforthewin/Looped-Qwen4-35B-A3B
