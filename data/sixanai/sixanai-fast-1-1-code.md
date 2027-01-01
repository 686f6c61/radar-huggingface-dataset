# SixanAI/SixanAI-Fast-1.1-CODE

## Resumen

SixanAI Fast 1.1 CODE (modelo `sixanai-fast1.1-code`) es un modelo especializado en generacion de codigo e ingenieria de software de baja latencia, desarrollado por SixanAI. Se obtiene mediante un merge lineal (alpha = 0.675) del fine-tune DoRA en BFloat16 `SixanAI-Fast-1-CODE` con el modelo base `google/gemma-4-E2B-it`, ambos de la familia Gemma 4.

El objetivo de este merge es recuperar capacidades de seguimiento de instrucciones y razonamiento matematico que el fine-tune original degradaba, manteniendo la especializacion en codigo y la identidad SixanAI. Segun la model card, el modelo mejora +11.09% en IFEval prompt strict y +7.50% en GSM8K flexible respecto a la version 1, y corrige la compatibilidad del tokenizer/processor con vLLM.

El repositorio esta marcado como archivado y superseded por `SixanAI/SixanAI-Fast-1.2-CODE`, que segun el autor mejora adicionalmente GSM8K (+10.16% strict, +4.17% flexible), IFEval (+4.25% prompt strict, +3.24% inst strict) y TruthfulQA (+3.01%). El modelo sigue disponible por compatibilidad hacia atras. El repositorio pesa 14.7 GB e incluye pesos completos en safetensors, GGUF cuantizado Q4_K_M, proyector multimodal y un Modelfile para Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de `google/gemma-4-E2B-it` (merge lineal de DoRA fine-tune) |
| Parametros totales | no disponible (no verificado; no se infiere a partir del alcance del recuento) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (evaluado con `max_model_len=4096` en benchmarks) |
| Tipos de cuantizacion | BFloat16 (pesos completos) y GGUF Q4_K_M; proyector multimodal F16 |
| Idiomas soportados | multilingual (sin lista detallada) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y GGUF (con `mmproj` F16 para vision) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Gemma 4 E2B en su variante instruct (`google/gemma-4-E2B-it`). Sobre ese base se realizo un fine-tune con DoRA (variante de LoRA) en BFloat16 orientado a codigo, dando lugar a `SixanAI-Fast-1-CODE`. Posteriormente se aplico un merge lineal de los pesos con el modelo base original con un factor alpha = 0.675, una tecnica habitual para mitigar el olvido catastrofico y recuperar capacidades generales perdidas durante el fine-tune especializado.

Segun la model card, el resultado mantiene la identidad SixanAI, recupera seguimiento de instrucciones y razonamiento matematico y corrige problemas de compatibilidad del tokenizer/processor con vLLM. No se publican en la informacion disponible detalles sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO. Los tags del repositorio indican uso de `peft` y `trl`, coherente con un ajuste mediante LoRA/DoRA supervisado.

## Capacidades

- Generacion de codigo en multiples lenguajes (el ejemplo de la model card usa Rust) y explicaciones tecnicas.
- Razonamiento matematico basico y de varios pasos (evaluado en GSM8K).
- Seguimiento de instrucciones verificable (evaluado en IFEval).
- Generacion de texto y conversacion multi-turno mediante `pipeline_tag: text-generation` y chat template.
- Capacidades multimodales (image-text-to-text) heredadas de Gemma 4 E2B, con proyector F16 disponible en GGUF para configuraciones de vision.
- Soporte multilingue segun el tag `multilingual` del repositorio (sin lista de idiomas).
- Integracion con `text-generation-inference`, transformers y Ollama mediante Modelfile incluido.
- No se documenta soporte explicito de tool calling ni de modo de razonamiento con etiquetas think en la informacion disponible.

## Casos de uso

- Asistencia a la programacion en IDE: completar funciones y explicar complejidad algorítmica, como en el ejemplo Rust de la model card, aprovechando el ajuste especifico a codigo y la baja latencia.
- Generacion de codigo en local con Ollama: el GGUF Q4_K_M (3.43 GB) permite ejecutar el modelo en portatiles o estaciones sin GPU dedicada mediante el Modelfile incluido.
- Revision y explicacion de fragmentos de codigo en pipelines de documentacion tecnica, generando descripciones y notas de complejidad.
- Prototipado rapido de utilidades matematicas o scripts, aprovechando la mejora en GSM8K (68.99% flexible) respecto a la version 1.
- Evaluacion comparativa de fine-tunes: util como referencia historica por su publicacion de metricas detalladas con `lm-evaluation-harness` y backend vLLM.
- Inferencia con vLLM/TGI: el modelo indica compatibilidad corregida con vLLM, adecuado para servicios de generacion de codigo de baja latencia en backend.
- Casos multimodales basicos (captura de pantalla a codigo o explicacion de diagramas) usando el proyector F16 con llama.cpp, aunque esta capacidad no se evalua en la model card.

## Benchmarks y rendimiento

Evaluados con `lm-evaluation-harness`, backend `vllm`, `dtype=bfloat16`, `max_model_len=4096` y `--apply_chat_template`:

| Benchmark | Metrica | Muestras | `Fast-1-CODE` (v1) | `Fast-1.1-CODE` (0.675) |
|---|---|---|---|---|
| GSM8K | strict / flexible | 1.319 | 54,51% / 61,49% | 60,42% / 68,99% |
| IFEval | prompt strict / inst strict | 541 | 62,85% / 72,18% | 73,94% / 81,41% |
| MMLU | acc | 14.042 | 54,83% | 53,33% |
| WinoGrande | acc | 1.267 | 62,43% | 62,12% |
| HellaSwag | acc / acc_norm | 10.042 | 48,49% / 61,84% | 47,80% / 60,80% |
| ARC-Challenge | acc / acc_norm | 1.172 | 45,56% / 47,35% | 44,71% / 46,76% |
| TruthfulQA (MC2) | acc | 817 | 46,77% | 47,32% |

La model card tambien describe mejoras de la version 1.2 sobre 1.1: GSM8K (+10,16% strict, +4,17% flexible), IFEval (+4,25% prompt strict, +3,24% inst strict) y TruthfulQA (+3,01%), pero no se publican los valores absolutos de 1.2. No se han publicado benchmarks de generacion de codigo (HumanEval, MBPP, SWE-bench) en la informacion disponible.

## Requisitos de hardware

- Pesos completos BFloat16: el fichero `model.safetensors` ocupa 10,25 GB, por lo que la inferencia en precision completa requiere aproximadamente 10-12 GB de VRAM segun overhead; cabe en una RTX 4090 (24 GB), A100 40/80 GB o H100.
- GGUF Q4_K_M: 3,43 GB, ejecutable en CPU o en GPUs consumer con 4-6 GB de VRAM (RTX 3060 6 GB, RTX 4060, Apple Silicon con 8 GB unificados).
- Proyector multimodal F16 (`mmproj`): 986 MB adicionales si se usa vision en GGUF.
- Opciones de despliegue documentadas: `transformers`, vLLM (con correccion de tokenizer en esta version), TGI y Ollama mediante el Modelfile incluido. El proyector GGUF sugiere compatibilidad con llama.cpp.
- Latencia y throughput: no disponibles. La model card lo describe como modelo de baja latencia pero no aporta cifras.

## Comparativa con modelos similares

| Modelo | Base | Contexto | Benchmarks destacados | Licencia | Estado |
|---|---|---|---|---|---|
| SixanAI Fast 1.1 CODE | Gemma 4 E2B | no disponible (eval. 4096) | GSM8K 68,99% flex.; IFEval 73,94% | Apache-2.0 | Archivado (superseded) |
| SixanAI Fast 1.2 CODE | Gemma 4 E2B | no disponible | Mejora +10,16% GSM8K strict sobre 1.1 | Apache-2.0 | Activo, recomendado por autor |
| SixanAI Fast 1-CODE | Gemma 4 E2B | no disponible | GSM8K 61,49% flex.; IFEval 62,85% | Apache-2.0 | Archivado |
| google/gemma-4-E2B-it | — | no disponible | no disponible en esta ficha | Apache-2.0 (segun NOTICE del repo) | Activo |

La alternativa mas directa es SixanAI Fast 1.2 CODE, que el propio autor recomienda por encima de 1.1. El modelo base `google/gemma-4-E2B-it` es la referencia de capacidades generales sin ajuste a codigo.

## Limitaciones y advertencias

- Deprecado y archivado: el autor recomienda migrar a `SixanAI/SixanAI-Fast-1.2-CODE`; este repositorio solo se mantiene por compatibilidad.
- Los benchmarks publicados son moderados (MMLU 53,33%, HellaSwag 60,80%), lo que indica un modelo pequeno con capacidad de razonamiento general limitada.
- No se publican evaluaciones especificas de generacion de codigo (HumanEval, MBPP) pese a ser un modelo de codigo, por lo que el rendimiento real en tareas de programacion no esta verificado.
- Riesgo de alucinacion en APIs, librerias y funciones de codigo no documentados en la informacion disponible; sin datos de TruthfulQA elevados (47,32%).
- No hay lista de idiomas; el tag multilingual no detalla cobertura ni calidad por idioma.
- No se documenta soporte de tool calling ni de agentes; no debe asumirse en produccion sin evaluacion propia.
- La licencia Apache-2.0 se aplica al repositorio segun su LICENSE; la model card indica padron de atribucion a Google para la arquitectura base, conviene revisar NOTICE y TERMS.md antes de uso comercial.
- El alcance del recuento de parametros no esta verificado y no debe usarse para dimensionar pesos o VRAM.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SixanAI/SixanAI-Fast-1.1-CODE
- Version 1.2 CODE (recomendada): https://huggingface.co/SixanAI/SixanAI-Fast-1.2-CODE
- Version 1 CODE (archivada): https://huggingface.co/SixanAI/SixanAI-Fast-1-CODE
- Version general Fast 1: https://huggingface.co/SixanAI/SixanAI-Fast-1
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Ficheros LICENSE, TERMS.md y NOTICE referenciados en la model card (dentro del repositorio)
