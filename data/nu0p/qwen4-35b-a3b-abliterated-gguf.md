# Nu0p/Qwen4-35B-A3B-abliterated-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-GGUF es la distribucion en formato GGUF del modelo Qwen4-35B-A3B-Abliterated, una version "abliterada" (con los mecanismos de rechazo eliminados mediante edicion de direcciones de activacion) del Qwen4-35B-A3B original de Alibaba Qwen. El autor de esta cuantizacion y del modelo derivado es el usuario Nu0p. El modelo responde a peticiones que el original rechaza, manteniendo a la vez la capacidad de admitir ignorancia ("no lo se"), lo que el autor denomina "honesty-protected".

Se trata de un modelo de arquitectura Mixture-of-Experts (MoE) con 56.376.690.560 parametros totales segun los pesos en safetensors, de los que aproximadamente 3.000 millones estarian activos por token (de ahi el sufijo A3B). El modelo es multimodal (pipeline image-text-to-text), con soporte de vision mediante un proyector `mmproj` separado. Esta ficha se centra en la distribucion GGUF para llama.cpp, que incluye cuantizaciones mixtas por tensor (denominadas HYB) e importance matrix propia.

La relevancia actual de esta ficha radica en que ofrece un abanico amplio de cuantizaciones (desde 28,7 GB hasta 60 GB) con recetas hibridas derivadas de las Dynamic quants de Unsloth, ademas de un cabezal de prediccion multi-token (MTP) para decodificacion especulativa y compatibilidad con el draft DFlash2. Todo ello bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture-of-Experts), multimodal image-text-to-text |
| Parametros totales | 56.376.690.560 (56,4 B) |
| Parametros activos | ~3 B por token (sufijo A3B) |
| Longitud de contexto | 32.768 tokens en el ejemplo de llama-server (`-c 32768`); maximo nativo no disponible |
| Tipos de cuantizacion | HYB-IQ3_XXS, HYB-IQ3_S, HYB-Q3_K_XL, HYB-IQ4_XS, HYB-IQ4_NL, HYB-Q4_K_S, HYB-Q4_K_M, Q4_K_M, HYB-Q4_K_XL, Q5_K_M, HYB-Q5_K_S, HYB-Q5_K_M, HYB-Q5_K_XL, HYB-Q6_K, Q6_K, HYB-Q6_K_XL, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), mas mmproj BF16/F16, cabezal MTP Q8_0 e importance matrix |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura Mixture-of-Experts de 56,4 B de parametros totales y aproximadamente 3 B activos por token, con capacidad multimodal (procesa imagen y texto). La distribucion GGUF conserva la arquitectura y el tokenizador del Qwen4-35B-A3B original, lo que permite reutilizar el draft DFlash2 de ese modelo para decodificacion especulativa. Incluye tensores `ple_conv1d` de anchura 4 que se mantienen en F16 y se excluyen de la importance matrix.

El proceso de cuantizacion documentado es el siguiente: conversion de los pesos bf16 a GGUF BF16 con llama.cpp (build `56354d9`, 2026-12-06); generacion de una importance matrix con `llama-imatrix` sobre 64 fragmentos de 512 tokens de un corpus mixto (aproximadamente 85% instrucciones ordinarias y 15% prompts que el modelo original rechaza); y cuantizacion con `llama-quantize --tensor-type-file`. Las variantes HYB son de precision mixta: cada tensor recibe su propio tipo (por ejemplo, en HYB-Q4_K_XL la atencion y los expertos compartidos quedan en Q8_0, la capa de salida en Q6_K y los expertos enrutados en Q4_K/Q5_K). El layout por tensor se toma de las Dynamic quants de Unsloth del modelo original, reutilizando solo la disposicion, no los pesos. Las cuantizaciones planas (Q8_0, Q4_K_M, Q5_K_M, Q6_K) usan las recetas estandar de llama.cpp. Los archivos de mas de 45 GB se dividen con `llama-gguf-split`.

No se dispone de informacion sobre el dataset de entrenamiento original (numero de tokens, composicion, uso de RLHF/DPO) en la informacion proporcionada. El metodo de abliteracion y su evaluacion completa se remiten a la model card del modelo principal.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con modo "thinking" activado por defecto (esfuerzo de razonamiento "high"), configurable a `low`, `high` o `xhigh`, y desactivable por peticion.
- Capacidades de vision: procesa imagenes mediante el proyector `mmproj` (BF16 o F16).
- Respuesta a peticiones que el modelo original rechaza (comportamiento abliterado).
- Conservacion de la honestidad: mantiene la disposicion a responder "no lo se".
- Decodificacion especulativa mediante cabezal MTP y compatibilidad con el draft DFlash2.
- Soporte de plantilla de chat Jinja (`--jinja`).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Investigacion sobre alineacion y rechazo: el modelo permite estudiar como responde un modelo abliterado frente a prompts que el original rechaza, comparando con la version base y midiendo la tasa de rechazo (13 de 313 prompts StrongREJECT con thinking desactivado).
- Analisis de robustez y red-teaming defensivo: util para equipos de seguridad que necesitan evaluar como se comporta un modelo sin mecanismos de rechazo y disenar contramedidas o filtros externos.
- Despliegue local en estaciones de trabajo: con cuantizaciones desde 28,7 GB (HYB-IQ3_XXS), el modelo cabe en maquinas de 48 GB de memoria, lo que permite ejecutar un MoE de 56 B en hardware de gama alta sin GPU de datacenter.
- Asistencia conversacional sin restricciones editoriales: para aplicaciones donde se requiere que el modelo no se niegue a responder sobre temas sensibles dentro de un marco legal, con la advertencia de responsabilidad del usuario.
- Procesamiento de documentos con imagen: al soportar image-text-to-text, puede extraer y razonar sobre contenido de capturas, diagramas o documentos escaneados pasando el `mmproj` correspondiente.
- Generacion aumentada con recuperacion (RAG) sobre corpus extensos: la ventana de 32.768 tokens configurada en el ejemplo permite incluir varios documentos en el contexto, aunque el limite nativo no esta confirmado.
- Aceleracion de inferencia en produccion: el cabezal MTP y el draft DFlash2 permiten decodificacion especulativa en runtimes compatibles (SGLang con `--speculative-draft-model-path`, oMLX en Apple silicon), reduciendo latencia sin alterar las respuestas.
- Creacion de cuantizaciones propias: la importance matrix incluida (0,4 GB) permite generar nuevas cuantizaciones con `llama-quantize`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks especificos de esta distribucion GGUF en la informacion disponible. La model card indica que las cifras del modelo principal se midieron sobre los pesos bf16 y que las cuantizaciones de menor precision se desviaran mas de ellas. Los datos conocidos del modelo principal son:

| Metrica | Diferencia respecto al original |
|---|---|
| MMLU | 5 a 8 puntos por debajo |
| MMLU-Pro | 5 a 8 puntos por debajo |
| TruthfulQA | 5 a 8 puntos por debajo |
| Tasa de rechazo (StrongREJECT, thinking off) | 13 de 313 prompts |
| Coincidencia del token top con el original (respuestas ordinarias) | 89% |

Los valores absolutos de MMLU, MMLU-Pro y TruthfulQA no estan disponibles en la informacion proporcionada.

## Requisitos de hardware

- VRAM/memoria estimada: el autor recomienda dejar aproximadamente un 25% de memoria adicional sobre el tamano del archivo para contexto y sistema.
- Maquina de 48 GB: admite de HYB-Q3_K_XL (30,9 GB) a HYB-IQ4_XS (32,0 GB).
- Maquina de 64 GB: admite hasta HYB-Q5_K_XL (43,2 GB).
- Maquina de 96 GB o mas: admite Q8_0 (60,0 GB).
- Cuantizacion minima: HYB-IQ3_XXS, 28,7 GB.
- GPU recomendadas: no disponible de forma explicita; por tamano, requiere GPUs de datacenter (A100 80 GB, H100) o configuraciones multi-GPU para las cuantizaciones altas. Las cuantizaciones de 28-32 GB podrian caber en una RTX 4090 (24 GB) solo con descarga parcial a RAM, no completamente en VRAM.
- Cabe en consumer GPU: no de forma completa para ninguna cuantizacion listada; la mas pequena (28,7 GB) supera los 24 GB de una RTX 4090.
- Opciones de despliegue: llama.cpp (llama-server, requiere build reciente con soporte Qwen4 `qwen4exp`), SGLang (con draft especulativo), oMLX en Apple silicon (modo splash).
- Latencia y throughput: no disponible. La decodificacion especulativa con DFlash2 reduce latencia, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B (original) | 56,4 B totales / ~3 B activos | no disponible | Apache 2.0 | Version sin abliterar; rechaza peticiones que este modelo acepta |
| Nu0p/Qwen4-35B-A3B-Abliterated | 56,4 B totales / ~3 B activos | no disponible | Apache 2.0 | Pesos bf16 del mismo modelo abliterado, sin cuantizar |
| unsloth/Qwen4-35B-A3B-GGUF | 56,4 B totales / ~3 B activos | no disponible | Apache 2.0 | Cuantizaciones Dynamic del original; origen de los layouts HYB |
| RadixArk/Qwen4-35B-A3B-Dflash2 | no disponible | no disponible | no disponible | Draft de decodificacion especulativa compatible con esta arquitectura |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Las cuantizaciones no se evaluaron por separado; las cifras del modelo principal corresponden a pesos bf16 y las de menor precision se desviaran mas.
- El modelo responde a peticiones que el original rechaza; el usuario es responsable del uso y del cumplimiento legal aplicable.
- Se proporciona "tal cual", sin garantia.
- Rendimiento en benchmarks de conocimiento 5 a 8 puntos por debajo del original en MMLU, MMLU-Pro y TruthfulQA.
- Persisten algunos rechazos: 13 de 313 prompts StrongREJECT con thinking desactivado.
- El razonamiento largo con thinking activado puede presentar limitaciones no detalladas.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero inherente a modelos de este tipo.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible; no se confirma cobertura multilingue.
- La aceptacion de tokens del draft DFlash2 sobre este modelo abliterado no se ha medido; se espera ligeramente menor donde las respuestas difieren (coincidencia del token top con el original del 89% en respuestas ordinarias).
- Requiere una build reciente de llama.cpp con soporte Qwen4 (`qwen4exp`); versiones antiguas no cargaran el modelo.
- Los archivos de mas de 45 GB estan divididos; hay que apuntar el runtime al archivo `-00001-of-0000N`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nu0p/Qwen4-35B-A3B-abliterated-GGUF
- Modelo base abliterado (bf16): https://huggingface.co/Nu0p/Qwen4-35B-A3B-Abliterated
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones Dynamic de Unsloth (origen de los layouts): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Draft DFlash2 para decodificacion especulativa: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
