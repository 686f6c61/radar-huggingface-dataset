# SixanAI/SixanAI-Fast-1.1-CODE

## Resumen

SixanAI-Fast-1.1-CODE es un modelo especializado en generación de código y tareas de ingeniería de software, desarrollado por SixanAI. Se construye como un merge lineal (alpha = 0.675) entre la versión anterior SixanAI-Fast-1-CODE, afinada con DoRA en BFloat16, y el modelo base google/gemma-4-E2B-it. El objetivo es recuperar capacidades de seguimiento de instrucciones y razonamiento matemático que se degradaron en la versión 1, manteniendo la identidad SixanAI y corrigiendo la compatibilidad del tokenizer y del processor con vLLM.

El modelo está orientado a baja latencia y alto throughput en entornos de codificación, con soporte para clasificación multilenguaje y pipeline de text-generation. La ficha se publica el 25 de diciembre de 2026 y el repositorio ocupa 14,7 GB, con pesos en safetensors y una cuantización GGUF de 4 bits (Q4_K_M, 3,43 GB) lista para inferencia local en CPU o GPU. La licencia es Apache 2.0, con un aviso de atribución a Google LLC por la arquitectura y pesos iniciales de Gemma 4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Gemma 4 E2B (fine-tune DoRA + merge lineal) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card; evaluado con max_model_len=4096 en lm-evaluation-harness |
| Tipos de cuantizacion | BFloat16 (pesos completos), GGUF Q4_K_M (4 bits), proyector multimodal F16 |
| Idiomas soportados | Multilingue (sin listado detallado en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BFloat16), GGUF (Q4_K_M y mmproj F16) |

## Arquitectura y entrenamiento

SixanAI-Fast-1.1-CODE parte de google/gemma-4-E2B-it y aplica un fine-tune con DoRA (variante de LoRA que descompone la magnitud y la dirección de las actualizaciones de pesos) entrenado con la librería TRL sobre BFloat16. La versión 1.1 se obtiene mediante un merge lineal de esos pesos con el modelo base a un coeficiente alpha = 0.675, una técnica de interpolación de modelos que busca combinar las capacidades específicas del fine-tune con las capacidades generales del base.

El resultado es un modelo especializado en generación de código cuya evaluación se realiza con lm-evaluation-harness usando el backend de vLLM, dtype BFloat16 y max_model_len = 4096, aplicando la plantilla de chat. No se detallan en la model card el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO adicionales. La versión 1.1 introduce mejoras sobre la v1 en seguimiento de instrucciones y matemáticas, además de corregir la compatibilidad de tokenizer y processor con vLLM.

## Capacidades

- Generación de código en múltiples lenguajes (el ejemplo de la model card usa Rust para una búsqueda binaria).
- Razonamiento matemático, evaluado en GSM8K con métrica flexible al 68,99%.
- Seguimiento de instrucciones formateadas, evaluado en IFEval.
- Generación de texto conversacional con plantilla de chat (apply_chat_template).
- Capacidad multimodal: el repositorio incluye un proyector multimodal F16 (imgtext-to-text en el pipeline), aunque la model card se centra en código.
- Soporte multilenguaje declarado en los metadatos (etiqueta "multilingual"), sin listado de idiomas.
- Compatibilidad con vLLM y con text-generation-inference, según los tags del repositorio.
- No se menciona soporte explícito de tool calling, function calling, agentes o modo thinking en la información disponible.

## Casos de uso

- Asistente de programación en editor o IDE: el modelo genera funciones completas a partir de una descripción en lenguaje natural; el ejemplo oficial (búsqueda binaria en Rust) ilustra el flujo con plantilla de chat y temperatura baja (0,2).
- Generación de código en pipelines de CI/CD: la compatibilidad con vLLM y text-generation-inference permite desplegarlo como endpoint que responda a peticiones de generación revisiones o parches en pull requests.
- Razonamiento matemático en tutorías automatizadas: el 68,99% en GSM8K flexible lo hace viable para problemas aritméticos de nivel escolar-competitivo explicados paso a paso.
- Inferencia local en portátiles o equipos sin GPU dedicada: la cuantización Q4_K_M (3,43 GB) y el Modelfile de Ollama permiten ejecutarlo en portátiles modestos.
- Evaluación automatizada de instrucciones: el 73,94% en IFEval prompt strict permite usarlo como modelo de referencia en pipelines internos de validación de prompts.
- Prototipado de aplicaciones multimodales ligeras: el proyector F16 (986 MB) habilita entradas imagen-texto con el mismo checkpoint cuantizado.
- Educación o generación de ejemplos de código en múltiples lenguajes: el soporte multilingüe declarado facilita asistencia en idiomas distintos del inglés.

## Benchmarks y rendimiento

Evaluados con lm-evaluation-harness sobre backend vLLM, dtype bfloat16, max_model_len = 4096 y aplicando la plantilla de chat:

| Benchmark | Metrica | Muestras | Fast-1-CODE (v1) | Fast-1.1-CODE (0.675) |
|---|---|---|---|---|
| GSM8K | strict / flexible | 1.319 | 54,51% / 61,49% | 60,42% / 68,99% |
| IFEval | prompt strict / inst strict | 541 | 62,85% / 72,18% | 73,94% / 81,41% |
| MMLU | acc | 14.042 | 54,83% | 53,33% |
| WinoGrande | acc | 1.267 | 62,43% | 62,12% |
| HellaSwag | acc / acc_norm | 10.042 | 48,49% / 61,84% | 47,80% / 60,80% |
| ARC-Challenge | acc / acc_norm | 1.172 | 45,56% / 47,35% | 44,71% / 46,76% |
| TruthfulQA (MC2) | acc | 817 | 46,77% | 47,32% |

La v1.1 mejora claramente en GSM8K e IFEval, cae ligeramente en MMLU/WinoGrande/HellaSwag/ARC y mejora mínimamente en TruthfulQA. No se publican comparativas con modelos externos de Gemma 4 en la información disponible.

## Requisitos de hardware

- Pesos completos en BFloat16 (10,25 GB): requiere al menos 16-24 GB de VRAM para inferencia con overhead razonable; GPU como RTX 4090, A5000, L40S, A100 o H100.
- Cuantización GGUF Q4_K_M (3,43 GB): cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4060 Ti 16 GB o incluso en inferencia CPU con llama.cpp.
- Modelfile incluido para Ollama, que facilita despliegue local con un solo comando (ollama create / ollama run).
- Opciones de despliegue soportadas: transformers, vLLM (compatibilidad corregida en v1.1), llama.cpp, Ollama y text-generation-inference (por tags).
- Latencia y throughput estimados: no disponibles en la información proporcionada.
- El proyector multimodal F16 (986 MB) añade requisito adicional de memoria solo si se usa la capacidad imagen-texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SixanAI-Fast-1.1-CODE | no disponible | no disponible (evaluado a 4096) | Apache 2.0 | Hugging Face (SixanAI/SixanAI-Fast-1.1-CODE) | Derivado de Gemma 4 E2B-it; 53,33% MMLU, 60,42% GSM8K strict |
| SixanAI-Fast-1-CODE (v1) | no disponible | no disponible | Apache 2.0 | Hugging Face (archivado) | Versión previa; 54,83% MMLU, 54,51% GSM8K strict |
| SixanAI-Fast-1 (general) | no disponible | no disponible | Apache 2.0 | Hugging Face | Variante no especializada en código |
| google/gemma-4-E2B-it | no disponible en esta ficha | no disponible | Apache 2.0 (según tags) | Hugging Face | Modelo base no disponible como cifras comparativas en la model card |

No se han incluido otros modelos de código de tamaño comparable en la información proporcionada, por lo que la comparativa con alternativas externas queda como no disponible.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos específicos en la model card; al derivar de un modelo base general multilingüe, cabe esperar los sesgos heredados del mismo (no cuantificados aquí).
- Alucinación: como modelo de generación de código, puede producir APIs, librerías o firmas inexistentes; el ejemplo concreto no incluye mitigaciones documentadas.
- Contexto: no se especifica la ventana máxima oficial; las evaluaciones usan 4096 tokens y no se garantiza comportamiento estable más allá.
- Idioma: la etiqueta es "multilingual" pero no se ha publicado listado de idiomas ni calidad por idioma; el foco declarado es inglés/código.
- Licencia: Apache 2.0 con aviso de atribución a Google LLC por la arquitectura y pesos base de Gemma; revisar LICENSE, TERMS.md y NOTICE antes de uso comercial.
- Caveat de producción: la versión 1.1 corrige la compatibilidad de tokenizer y processor con vLLM; quienes migren desde la v1 deben verificar su pipeline. La v1 está archivada.
- El tamaño de parámetros no está verificado en el repositorio; no asumir VRAM a partir de los 10,25 GB de safetensors sin probar en la infraestructura destino.
- El modelo es un merge lineal de un fine-tune DoRA; no hay evidencia en la información disponible de evaluación específica en benchmarks de código (HumanEval, MBPP), pese a su etiqueta "coding".

## Enlaces

- Hugging Face: https://huggingface.co/SixanAI/SixanAI-Fast-1.1-CODE
- Versión anterior (archivada): https://huggingface.co/SixanAI/SixanAI-Fast-1-CODE
- Modelo general de la misma familia: https://huggingface.co/SixanAI/SixanAI-Fast-1
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Repositorio TRL (mencionado en la model card): https://github.com/huggingface/trl
- Repositorio lm-evaluation-harness (mencionado): https://github.com/EleutherAI/lm-evaluation-harness
- Repositorio vLLM (mencionado): https://github.com/vllm-project/vllm
- Ollama (mencionado): https://ollama.com
