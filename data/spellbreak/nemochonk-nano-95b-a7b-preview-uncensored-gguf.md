# spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Preview-uncensored-GGUF es la distribucion en formato GGUF del fine-tune sin censura de spellbreak sobre el modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview (Mistral 5 Nano Preview). Se trata de un modelo de mezcla de expertos (MoE) con 95,2 mil millones de parametros totales y 6,7 mil millones activos por token, orientado a conversacion multimodal (image-text-to-text) y razonamiento.

El modelo resulta relevante porque combina una ventana de contexto nativa de 1.048.576 tokens (1M) con soporte de decodificacion especulativa MTP y vision mediante el proyector Pixtral. El ajuste se realizo con la herramienta spellbreaker usando Zero-SFT Dual-Window Bounded-IPO, aplicando LoRA de rango 32 sobre 160 proyecciones de atencion, y se distribuye en cinco cuantizaciones verificadas tensor a tensor.

La publicacion es reciente (28 de diciembre de 2026) y cuenta con 0 descargas y 1 like en el momento de la consulta, por lo que debe considerarse una preview en fase temprana de adopcion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion dispersa (DSA), hyper-connections y soporte MTP; proyector visual Pixtral |
| Parametros totales | 95,2B (95.200 millones) |
| Parametros activos | 6,7B |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantizacion | MXFP4_MOE (4,48 BPW), BF16 (4,87 BPW), Q4_K_M (5,14 BPW), IQ3_XXS (3,36 BPW), IQ2_XXS (2,46 BPW) |
| Idiomas soportados | 47 idiomas: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | GGUF (llama.cpp b13760 o superior), con archivos auxiliares mmproj-BF16, MTP MXFP4 y LoRA F16 en GGUF |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura MoE donde cada capa enruta hacia 512 expertos almacenados en formato nativo OCP MXFP4. Incorpora atencion dispersa (DSA) con proyecciones de indexado, matrices de mezcla de hyper-connections y un cabezal de prediccion multi-token (MTP) para decodificacion especulativa. La parte multimodal se resuelve con un proyector de vision Pixtral de 3,38 GB (bit-identico al original).

El fine-tune sin censura se aplico con spellbreaker mediante Zero-SFT Dual-Window Bounded-IPO y LoRA de rango 32 sobre 160 proyecciones de atencion (q, k, v, output). Las cuantizaciones sub-MXFP4 y K-quant se calibraron con una matriz de importancia de 512 fragmentos con formato de chat (eaddario/imatrix-calibration), alcanzando un 99,90% de cobertura de expertos enrutados sobre 28.672 tensores de expertos (mediana de 2.996 activaciones por experto). Las matrices sensibles (hc_attn_mix, hc_ffn_mix, indexer.proj) se mantienen en BF16 en todas las cuantizaciones y las 160 proyecciones editadas se verifican en Q8_0 o superior.

## Capacidades

- Generacion de texto conversacional multi-turno con hasta 1M tokens de contexto.
- Razonamiento con modos low y high mediante etiquetas think (campo reasoning_content).
- Vision image-text-to-text con OCR preciso mediante proyector Pixtral.
- Aritmetica exacta verificada en pruebas (347 * 891 = 309177).
- Multilingue en 47 idiomas, incluyendo espanol, frances, aleman, japones, coreano, arabe, hindi y tailandes.
- Decodificacion especulativa nativa MTP con aceptacion del 45% al 63% (longitud media de borrador 2,35-2,90).
- Respuestas sin censura (ajuste orientado a eliminar rechazos).
- No se documenta soporte explicito de tool calling ni function calling en la informacion disponible.
- No se documenta soporte de audio en la informacion disponible.

## Casos de uso

- Analisis de documentos extensos: con 1M tokens de contexto, el modelo puede procesar libros completos, expedientes juridicos o repositorios de codigo en una sola pasada sin troceado que pierda coherencia global.
- Asistencia conversacional de dominio tecnico sin filtros: el ajuste sin censura permite respuestas directas en escenarios de investigacion de seguridad, analisis de contenido sensible o redaccion tecnica donde los modelos con filtros suelen rechazar peticiones legitimas.
- Procesamiento de imagenes con OCR: el proyector Pixtral hizo OCR preciso sobre benchmarks.png en las pruebas, por lo que sirve para digitalizar capturas, cuadros comparativos o documentos escaneados y responder preguntas sobre ellos.
- Razonamiento aritmetico y verificacion de calculos: la exactitud aritmetica comprobada y el modo de razonamiento high permiten tareas de contabilidad, calculo de tarifas o validacion de formulas en pipelines de datos.
- Despliegue en estaciones de trabajo con 32-64 GB de memoria: las cuantizaciones IQ2_XXS (29,29 GB) e IQ3_XXS (39,99 GB) caben en GPUs de 32 GB y Macs de 64 GB, habilitando inferencia local de un MoE de 95B.
- Traduccion y atencion multilingue: los 47 idiomas soportados permiten clasificacion, traduccion o resumen de contenido en entornos internacionales con un unico modelo.
- Investigacion reproducible de decodificacion especulativa: el sidecar MTP MXFP4 (3,53 GB) documenta aceptacion del borrador y permite experimentar con --spec-type draft-mtp en llama.cpp.
- Evaluacion comparativa de cuantizaciones: las cinco variantes verificadas con cobertura del 99,90% de expertos sirven como banco de pruebas para medir degradacion por cuantizacion en MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks detallados en la informacion disponible. La model card solo reporta rendimiento de inferencia: hasta 153,2 tok/s en decodificacion monoflujo con MTP sobre una RTX PRO 6000 Blackwell de 96 GB, aceptacion de borrador del 45%-63% y funcionamiento con contexto completo de 1M tokens via -fit on en las cinco cuantizaciones. No se ofrecen cifras de MMLU, HumanEval, GSM8K ni similares.

| Metrica | Valor |
|---|---|
| Decodificacion (MTP, mono-stream) | hasta 153,2 tok/s |
| Aceptacion de borrador MTP | 45%-63% (longitud media 2,35-2,90) |
| Contexto maximo probado | 1.048.576 tokens |
| Aritmetica exacta | 347 * 891 = 309177 correcto |
| MMLU / HumanEval / GSM8K | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia, segun archivo: IQ2_XXS 29,29 GB (27,28 GiB), IQ3_XXS 39,99 GB (37,25 GiB), MXFP4_MOE 53,38 GB (49,72 GiB), BF16 58,02 GB (54,04 GiB) y Q4_K_M 61,18 GB (56,98 GiB). Hay que sumar 3,38 GB del proyector de vision y 3,53 GB del borrador MTP si se cargan.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell de 96 GB (plataforma de verificacion usada por el autor, con las cinco cuantizaciones, mmproj y MTP cargados a la vez y contexto de 1M). Por tamano, las cuantizaciones IQ2_XXS e IQ3_XXS encajan en GPUs de 32 GB y 48 GB respectivamente; MXFP4_MOE y BF16 requieren 64 GB o mas.
- Caben en GPU de consumo: IQ2_XXS entra en GPUs de 32 GB (por ejemplo, RTX 5090 de 32 GB); IQ3_XXS esta pensado para GPUs de 48 GB y Macs de 64 GB. Las variantes MXFP4_MOE y superiores no caben en GPUs de consumo actuales de 24 GB.
- Opciones de despliegue: llama.cpp (b13760 o superior, con --mistral-format, --fit on, --lora y --spec-type draft-mtp), llama-server y Ollama por compatibilidad GGUF. Existen releases alternativas para vLLM con compressed-tensors NVFP4 en Blackwell/Hopper y MLX para Apple Silicon.
- Latencia y throughput: 153,2 tok/s en decodificacion monoflujo con MTP sobre RTX PRO 6000 Blackwell. No se informa latencia de prefill ni throughput por lotes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-uncensored GGUF | 95,2B totales / 6,7B activos | 1M | mistral-5-ecosystem-open-weight-license | Hugging Face, GGUF en llama.cpp |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95,2B / 6,7B | 1M | mistral-5-ecosystem-open-weight-license | Hugging Face, pesos nativos MXFP4/BF16 |
| NemoChonk-Nano-95B-A7B-Preview-uncensored (main release) | 95,2B / 6,7B | 1M | mistral-5-ecosystem-open-weight-license | MXFP4, BF16, PEFT LoRA y evaluaciones completas |
| NemoChonk-Nano-95B-A7B-Preview-uncensored-NVFP4 | 95,2B / 6,7B | 1M | mistral-5-ecosystem-open-weight-license | compressed-tensors W4A16 para vLLM |
| NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-MXFP4 / MLX-4bit | 95,2B / 6,7B | 1M | mistral-5-ecosystem-open-weight-license | Apple Silicon (MLX) |

No hay datos de benchmarks publicados para una comparacion cuantitativa con alternativas de la misma categoria; la comparativa se limita a formato, tamano y licencia. Modelos externos equivalentes (otras familias MoE de ~100B con vision y contexto de 1M): no disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Es una preview: el nombre indica estado preliminar y el repo tiene 0 descargas y 1 like en el momento de la consulta, sin evidencia de produccion.
- Ajuste sin censura: las salvaguardas eliminadas implican riesgo de contenido inapropiado, peligroso o nocivo si se despliega sin moderacion propia. Requiere politicas de uso y filtros externos en produccion.
- Licencia: mistral-5-ecosystem-open-weight-license (licencia "other"). No es una licencia Apache o MIT; conviene leer LICENSE.md antes de uso comercial, ya que puede imponer condiciones sobre entidades por encima de ciertos umbrales o usos concretos.
- Riesgo de alucinacion: no se han publicado evaluaciones de hallucinations ni de fidelidad; como todo LLM de 6,7B activos, puede generar datos inventados.
- Dependencia de la version de llama.cpp: requiere b13760 o superior con --mistral-format; versiones anteriores pueden cargar mal la arquitectura NemoChonk o el MTP.
- Presupuesto de memoria: las cuantizaciones de alta calidad (MXFP4_MOE, BF16, Q4_K_M) exigen 50-64 GB de VRAM, lo que limita su uso a GPUs de servidor; las variantes IQ2_XXS e IQ3_XXS sacrifican calidad por memoria.
- Contexto de 1M: se verifico con -fit on, pero no se aportan metricas de calidad (needle in a haystack) a longitudes extremas.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso; si se necesitan, deben validarse antes de integrarlos en pipelines.
- Idiomas de baja representacion: aunque se listan 47 idiomas, no hay evaluaciones por idioma y la calidad en lenguas de menor recursos (ga, mt, lv, or) es desconocida.
- Verificacion del autor: las pruebas (tensor, OCR, aritmetica, aceptacion MTP) fueron realizadas por el propio autor sobre un unico modelo de GPU; no hay replicacion independiente.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Release principal uncensored (MXFP4 + BF16 + PEFT LoRA + evaluaciones): https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored
- Release NVFP4 (compressed-tensors W4A16, vLLM): https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-NVFP4
- Release MLX MXFP4: https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-MXFP4
- Release MLX 4-bit: https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-4bit
- Herramienta spellbreaker: https://github.com/benthecarman/spellbreaker
- Dataset de calibracion de la matriz de importancia: https://huggingface.co/eaddario/imatrix-calibration
