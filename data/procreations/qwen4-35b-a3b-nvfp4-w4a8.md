# ProCreations/Qwen4-35B-A3B-NVFP4-W4A8

## Resumen

Qwen4-35B-A3B-NVFP4-W4A8 es una cuantizacion de alta fidelidad del modelo Qwen/Qwen4-35B-A3B, un transformer de tipo mixture-of-experts (MoE) desarrollado por Alibaba Qwen. La cuantizacion la firma ProCreations y aplica la receta `W4A8_NVFP4_FP8` de NVIDIA ModelOpt: pesos de expertos en NVFP4 (bloques de 16 elementos con escala `E4M3` y escala global `FP32`) y activaciones en FP8-E4M3. El objetivo es reducir el peso del modelo de 72,7 GB en BF16 a 26,4 GB en VRAM sin degradar apenas la calidad respecto al original.

El modelo base tiene 39.858.509.680 parametros totales (segun los safetensors del repo) y una arquitectura MoE con 40 capas de expertos enrutados. Incorpora ademas una tabla PLE (probablemente "parallel lookup embeddings" o n-gram) en FP8 que ocupa 20,5 GB adicionales en disco o RAM de host, lo que eleva el total a 46,9 GB. Esta variante concreta esta pensada para TensorRT-LLM y kernels GEMM personalizados que combinan NVFP4 con FP8; no es compatible con SGLang o vLLM estandar, que esperan el formato W4A4 NVFP4.

La relevancia de esta ficha radica en que demuestra una via practica para servir un MoE de ~40B parametros en una unica GPU de 48 GB con perdida de calidad medida (KLD medio de 4 dominios de 0,02988 frente al BF16 de referencia), muy por debajo de las alternativas NVFP4 W4A4. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), 40 capas de expertos enrutados, con MTP y vision |
| Parametros totales | 39.858.509.680 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (soportado hasta 8K en las pruebas de KLD) |
| Tipos de cuantizacion | W4A8_NVFP4_FP8 (pesos NVFP4 bloque-16, activaciones FP8-E4M3), PLE en FP8-E4M3 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible con TensorRT-LLM y kernels W4A8 personalizados) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 40 capas de expertos enrutados, 30.720 proyecciones de expertos en total, y componentes adicionales como MTP (multi-token prediction), vision y una tabla PLE en FP8. La cuantizacion se realizo con ModelOpt 0.48.0 aplicando `local_hessian` y `fp8_scale_sweep=True` sobre las 40 capas MoE, calibrado con 192 secuencias multdominio de 2048 tokens y secuencias auto-destiladas en BF16. Las escalas de activacion FP8 se calibraron a partir del `amax / 448.0` exacto de las activaciones BF16 en 128 secuencias multdominio.

La innovacion principal es el uso de activaciones FP8 en lugar de FP4: segun el autor, esto reduce el error de cuantizacion de activaciones en un ~89% frente a W4A4 NVFP4. La columna vertebral del modelo (spine), los pesos MTP y la vision se mantienen en BF16 sin perdida, y la tabla PLE se exporta en FP8-E4M3 en 128 shards. La actualizacion del 2026-12-09 sustituyo los 31 pesos `mtp.*` por la release MTP del 2026-12-07 del modelo base, sin tocar las capas 0-39 ni la PLE.

## Capacidades

- Generacion de texto y razonamiento general, con evaluacion especifica en dominios de codigo, matematicas, instrucciones y contexto largo (hasta 8K).
- Razonamiento agentico y coding agentico: el autor reporta KLD especifico para "Agentic Coding" y "Coding", lo que indica soporte para tareas de agente con herramientas.
- Razonamiento matematico: metrica KLD dedicada a "Math Reasoning".
- Capacidades de vision: el modelo conserva los pesos de vision en BF16 segun la model card.
- Multi-token prediction (MTP): incorpora los pesos MTP actualizados del modelo base, lo que habilita decodificacion especulativa.
- Soporte de contexto largo: validado hasta 8K tokens en las pruebas de KLD, con `top1_agree` del 97,15%.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Tool calling / function calling: no disponible de forma explicita, aunque el dominio "Agentic Coding" sugiere soporte.

## Casos de uso

- Despliegue de un MoE de ~40B en una GPU de 48 GB: con 26,4 GB de pesos en VRAM y 20,5 GB de PLE en host, cabe en una A6000, L40S o RTX 6000 Ada, permitiendo servir el modelo sin sharding.
- Agentes de codigo en produccion: el KLD de 0,01865 en Agentic Coding (frente a 0,02920 de NVFP4 W4A4) lo hace adecuado para pipelines de generacion y revision de codigo donde la fidelidad al BF16 importa.
- Razonamiento matematico asistido: el KLD de 0,01552 en Math Reasoning lo situa como opcion para tutoria o resolucion de problemas paso a paso con decodificacion MTP.
- Asistentes de contexto largo: con `top1_agree` del 97,15% a 8K tokens, sirve para resumen y QA sobre documentos extensos en una sola GPU.
- Backend de inferencia en TensorRT-LLM: al estar empaquetado para kernels W4A8 (`NVFP4 × FP8`), encaja en stacks de NVIDIA con TensorRT-LLM para baja latencia.
- Evaluacion comparativa de tecnicas de cuantizacion: el repo incluye metricas KLD por dominio que permiten comparar W4A8 frente a W4A4, EXL3 y FP8 oficial en el mismo modelo base.
- Prototipado de agentes multimodales: al conservar vision y MTP en BF16, se puede usar en tareas que combinen imagen y texto con prediccion especulativa.

## Benchmarks y rendimiento

Resultados de KLD (menor es mejor) y precision reportados por el autor:

| Checkpoint | Formato | Pesos (VRAM) | Agentic KLD | Coding KLD | Math KLD | General KLD | LongCtx 8K KLD | Media 4 dominios | Precision 48 prompts |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B (BF16) | BF16 | 72,7 GB | 0,00000 | 0,00000 | 0,00000 | 0,00000 | 0,00000 | 0,00000 | 60,42% (29/48) |
| Qwen4-35B-A3B-FP8 | FP8 oficial | 39,7 GB | 0,01487 | 0,01617 | 0,01253 | 0,04396 | 0,01056 | 0,02188 | 58,33% (28/48) |
| RadixArk NVFP4 | W4A4 | 26,4 GB | 0,02920 | 0,03105 | 0,02366 | 0,08090 | 0,02084 | 0,04120 | 58,33% (28/48) |
| ProCreations NVFP4 | W4A4 | 26,4 GB | 0,02797 | 0,02855 | 0,02324 | 0,07763 | 0,01948 | 0,03935 | 58,33% (28/48) |
| ProCreations NVFP4-BF16Top4 | NVFP4 + 4 capas BF16 | 31,0 GB | 0,02677 | 0,02710 | 0,02387 | 0,07598 | 0,01896 | 0,03843 | 56,25% (27/48) |
| **ProCreations NVFP4-W4A8 (este)** | **W4A8_NVFP4_FP8** | **26,4 GB** | **0,01865** | **0,01902** | **0,01552** | **0,06633** | **0,01284** | **0,02988** | **52,08% (25/48)*** |
| ProCreations EXL3 3,05bpw | EXL3 | 17,3 GB | 0,02018 | 0,02207 | 0,01749 | 0,08008 | 0,01451 | 0,03495 | 58,33% (28/48) |
| ProCreations EXL3 4,5bpw | EXL3 | 23,3 GB | 0,01220 | 0,01355 | 0,01043 | 0,05079 | 0,00881 | 0,02174 | 64,58% (31/48) |
| ProCreations EXL3 5,05bpw | EXL3 | 25,4 GB | 0,01125 | 0,01202 | 0,00959 | 0,04637 | 0,00758 | 0,01981 | 56,25% (27/48) |
| ProCreations EXL3 6,05bpw | EXL3 | 29,4 GB | 0,01018 | 0,01050 | 0,00892 | 0,04103 | 0,00719 | 0,01766 | 58,33% (28/48) |

El asterisco indica que la precision y la longitud de tokens de esta variante estan marcadas por el autor con un asterisco, probablemente por condiciones de evaluacion distintas. La verificacion de pesos reporta `cos=0,9960` frente a BF16 en los 30.720 pesos NVFP4 desempaquetados.

## Requisitos de hardware

- VRAM estimada: 26,4 GB (24,6 GiB) para los pesos en GPU mas 20,5 GB (19,1 GiB) de tabla PLE en disco o RAM de host; total 46,9 GB.
- GPU recomendadas: A6000 (48 GB), L40S (48 GB), RTX 6000 Ada (48 GB); para mayor margen, A100 80 GB o H100 80 GB.
- Cabe en GPU consumer: solo en modelos con 48 GB o mas (RTX 6000 Ada, RTX 5090 si se confirma disponibilidad de kernels); no cabe en RTX 4090 de 24 GB con la PLE completa.
- Opciones de despliegue: TensorRT-LLM y kernels GEMM W4A8 (`NVFP4 × FP8`) personalizados. No compatible con SGLang o vLLM estandar, que requieren la variante W4A4 NVFP4.
- Latencia y throughput: no disponibles en la informacion proporcionada. La longitud de tokens es 0,782x respecto a BF16 segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (KLD medio 4 dominios) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ProCreations NVFP4-W4A8 (este) | 39,86B MoE | no disponible (probado a 8K) | 0,02988 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-FP8 oficial | 39,86B MoE | no disponible | 0,02188 | Apache 2.0 | Hugging Face |
| RadixArk NVFP4 (W4A4) | 39,86B MoE | no disponible | 0,04120 | Apache 2.0 | Hugging Face |
| ProCreations EXL3 4,5bpw | 39,86B MoE | no disponible | 0,02174 | Apache 2.0 | Hugging Face |

Frente al FP8 oficial, este W4A8 ocupa un 33% menos de VRAM (26,4 GB frente a 39,7 GB) a costa de un KLD medio un 36,6% superior. Frente al NVFP4 W4A4, mejora el KLD medio un 27,5% con el mismo espacio en VRAM, aunque requiere kernels especificos.

## Limitaciones y advertencias

- Incompatibilidad de runtime: no funciona en SGLang ni vLLM estandar; requiere TensorRT-LLM o kernels W4A8 personalizados, lo que limita su portabilidad.
- Precision en 48 prompts: 52,08% (25/48), por debajo del 58,33% de las variantes NVFP4 y del 60,42% del BF16; el autor marca el dato con asterisco.
- Longitud de tokens reducida: 0,782x respecto a BF16, lo que puede afectar a tareas que dependan de la longitud de salida.
- La tabla PLE ocupa 20,5 GB adicionales en host o disco; sin ella el modelo no funciona correctamente.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; cualquier modelo generativo presenta este riesgo.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los terminos del modelo base Qwen4-35B-A3B.
- El checkpoint se actualizo el 2026-12-09 con pesos MTP nuevos; verificar la version antes de desplegar en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/ProCreations/Qwen4-35B-A3B-NVFP4-W4A8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante NVFP4 W4A4 para SGLang/vLLM: https://huggingface.co/ProCreations/Qwen4-35B-A3B-NVFP4
- Variante NVFP4 con 4 capas BF16: https://huggingface.co/ProCreations/Qwen4-35B-A3B-NVFP4-BF16Top4
- Variante EXL3 3,05bpw: https://huggingface.co/ProCreations/Qwen4-35B-A3B-EXL3-3.05bpw
- Variante EXL3 4,5bpw: https://huggingface.co/ProCreations/Qwen4-35B-A3B-EXL3-4.5bpw
- Variante EXL3 5,05bpw: https://huggingface.co/ProCreations/Qwen4-35B-A3B-EXL3-5.05bpw
- Variante EXL3 6,05bpw: https://huggingface.co/ProCreations/Qwen4-35B-A3B-EXL3-6.05bpw
