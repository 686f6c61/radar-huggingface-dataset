# SixanAI/SixanAI-Fast-1.1

## Resumen

SixanAI-Fast-1.1 es un modelo de lenguaje de propósito general orientado a instrucciones y razonamiento, desarrollado por SixanAI y derivado de google/gemma-4-E2B-it. Se obtiene mediante un merge lineal con alpha = 0.85 entre la versión previa SixanAI-Fast-1 (a su vez afinada desde unsloth/gemma-4-E2B-it-unsloth-bnb-4bit) y el modelo base oficial. El resultado recupera capacidad de seguimiento de instrucciones respecto a la versión 1 y corrige problemas de compatibilidad de tokenizer y processor con vLLM.

El modelo se posiciona como una opción de baja latencia para inferencia en producción, con pesos en safetensors (BFloat16, 10,25 GB) y también en GGUF cuantizado a 4 bits (3,43 GB, Q4_K_M), además de un proyector multimodal en F16. La ficha en Hugging Face lo etiqueta como image-text-to-text y text-generation, con soporte multilingüe y licencia Apache 2.0.

Es relevante ahora porque muestra un patrón de trabajo típico del ecosistema open source: fusión de pesos (model merging) para equilibrar capacidades sin reentrenamiento completo, con artefactos listos para Ollama y vLLM. La información pública del modelo es limitada (0 descargas, 1 like, sin documentación de sesgos ni límites de contexto), por lo que algunos datos técnicos deben considerarse no disponibles.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de google/gemma-4-E2B-it (detalles internos no disponibles) |
| Parametros totales | No disponible (el repo indica "recuento de parámetros sin verificar"; no se debe inferir tamaño a partir de pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la ficha; la evaluación se realizó con max_model_len = 4096 en vLLM |
| Tipos de cuantizacion | BF16 (safetensors), GGUF Q4_K_M, proyector multimodal F16 |
| Idiomas soportados | Multilingüe (sin listado de idiomas específicos) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y GGUF (incluye Modelfile para Ollama) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E2B-it y se construye mediante model merging lineal con alpha = 0.85, valor elegido tras un barrido sobre 0.35, 0.50, 0.675, 0.85, 0.865, 0.88 y 0.90. La rama afinada proviene de SixanAI-Fast-1, que a su vez derivaba de unsloth/gemma-4-E2B-it-unsloth-bnb-4bit. No se documenta el volumen de tokens de entrenamiento, la composición del dataset ni el uso de técnicas de RLHF, DPO o similares.

La innovación técnica destacable es el propio proceso de fusión: buscar un punto intermedio que preserve las mejoras de la versión afinada en tareas de razonamiento y matemáticas (GSM8K, ARC-Challenge, HellaSwag) mientras recupera el seguimiento de instrucciones del modelo base (IFEval) y arregla la compatibilidad de tokenizer y processor con vLLM. No hay información pública sobre decodificación especulativa, atención lineal u otras optimizaciones internas.

## Capacidades

- Generación de texto conversacional con plantilla de chat (apply_chat_template).
- Seguimiento de instrucciones (evaluado con IFEval: 70,61% prompt strict y 77,46% inst strict).
- Razonamiento matemático y aritmético de problemas de texto (GSM8K: 67,93% strict / 74,75% flexible).
- Razonamiento de sentido común y conocimiento general (HellaSwag 55,89%, ARC-Challenge 41,21%, WinoGrande 63,54%, MMLU 40,89%).
- Capacidad multimodal declarada (tag image-text-to-text y proyector F16-mmproj incluido), aunque no hay documentación detallada de tareas de visión.
- Soporte multilingüe, sin lista explícita de idiomas.
- Compatibilidad con endpoints de inferencia (tag endpoints_compatible) y vLLM.
- Variante dedicada en la misma familia llamada SixanAI-Fast-1.1-CODE, orientada a programación, depuración, SQL y explicaciones técnicas.
- No se documenta soporte explícito de tool calling, function calling ni agentes multi-paso.

## Casos de uso

- Respuestas rápidas en dominio general: el modelo está diseñado para baja latencia y una ventana de evaluación de 4096 tokens, adecuado para chatbots de soporte y asistentes conversacionales de turnos cortos.
- Generación de contenido multilingüe: el soporte multilingüe declarado permite redactar resúmenes, correos o artículos para distintos mercados en una sola pasada.
- Razonamiento matemático de texto: los valores de GSM8K (cerca del 68% strict) lo hacen útil para resolver y explicar problemas aritméticos en aplicaciones educativas.
- Despliegue local en portátil o sobremesa: con GGUF Q4_K_M de 3,43 GB y Modelfile incluido, puede ejecutarse con Ollama para prototipos y asistentes locales sin GPU dedicada.
- Evaluación de pipelines con vLLM: la corrección de compatibilidad de tokenizer y processor permite usarlo en servicios HTTP estándar y en pruebas comparativas con lm-evaluation-harness.
- Integración en pipelines de CI/CD como generador de documentación, changelogs y resúmenes de diffs, aprovechando su formato de pesos y soporte en transformers.
- Prototipado multimodal: el proyector F16-mmproj permite experimentar en tareas imagen-texto, aunque la ficha no detalla cuáles.

## Benchmarks y rendimiento

Evaluados con lm-evaluation-harness, backend vLLM, dtype=bfloat16, max_model_len=4096 y --apply_chat_template:

| Benchmark | Metrica | Muestras | gemma-4-E2B-it | Fast-1 (v1) | Fast-1.1 (0.85) |
|---|---|---|---|---|---|
| GSM8K | strict / flexible | 1.319 | 48,52% / 65,73% | 68,01% / 74,68% | 67,93% / 74,75% |
| IFEval | prompt strict / inst strict | 541 | 77,63% / 84,41% | 63,77% / 71,58% | 70,61% / 77,46% |
| ARC-Challenge | acc_norm | 1.172 | 36,60% | 42,24% | 41,21% |
| HellaSwag | acc_norm | 10.042 | 44,61% | 56,37% | 55,89% |
| WinoGrande | acc | 1.267 | 60,77% | 62,83% | 63,54% |
| TruthfulQA (MC2) | acc | 817 | 53,28% | 50,94% | 50,94% |
| MMLU (overall) | acc | 14.042 | 25,84% | 44,14% | 40,89% |

Lectura: frente a Fast-1, la versión 1.1 recupera 6,84 puntos en IFEval prompt strict y 5,88 en inst strict, mejora WinoGrande en 0,71 puntos, mantiene GSM8K y pierde 3,25 puntos en MMLU. Frente al modelo base, mejora claramente GSM8K, ARC-Challenge, HellaSwag, WinoGrande y MMLU, aunque cae en IFEval (especialmente prompt strict, -7,02 puntos) y en TruthfulQA (-2,34 puntos).

## Requisitos de hardware

- VRAM para BF16: el archivo safetensors ocupa 10,25 GB; con activaciones y KV cache es razonable prever al menos 12 GB de VRAM. La ficha no publica cifras oficiales.
- VRAM para Q4_K_M GGUF: los pesos pesan 3,43 GB; caben con holgura en GPUs consumer de 8 GB (RTX 3060 8 GB, RTX 4060, RTX 4070 y superiores) y en Apple Silicon con 16 GB o más.
- Proyector multimodal F16: añade 986 MB si se usa la ruta image-text-to-text.
- GPU recomendadas: RTX 4090 para BF16 en local; A100 y H100 para despliegues concurrentes con vLLM. La ficha no especifica recomendaciones oficiales.
- Opciones de despliegue: transformers (BF16), Ollama (con Modelfile incluido y Q4_K_M), vLLM (compatibilidad de tokenizer y processor corregida) y llama.cpp-compatible vía GGUF.
- Latencia y throughput: no se publican mediciones; la afirmación de "ultra-low latency" del autor no está respaldada con cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SixanAI-Fast-1.1 | No disponible | No disponible (evaluado a 4096) | Apache 2.0 | Hugging Face, GGUF, Modelfile Ollama |
| google/gemma-4-E2B-it | No disponible | No disponible | Apache 2.0 | Hugging Face, oficial |
| SixanAI-Fast-1 (v1) | No disponible | No disponible | Apache 2.0 | Hugging Face, archivado |
| SixanAI-Fast-1.1-CODE | No disponible | No disponible | Apache 2.0 | Hugging Face |

Rendimiento comparado con el modelo base (xFast'/gemma-4-E2B-it', según benchmarks del autor): +19,4 puntos en GSM8K strict, +10,5 en ARC-Challenge, +11,3 en HellaSwag, +2,77 en WinoGrande, +15,05 en MMLU; pero -7,02 en IFEval prompt strict y -2,34 en TruthfulQA. No hay datos de modelos externos de referencia disponibles en la información proporcionada.

## Limitaciones y advertencias

- MMLU de 40,89% y ARC-Challenge de 41,21% indican un conocimiento general y razonamiento académico limitados; no es adecuado para tareas de alta exigencia factual sin verificación.
- TruthfulQA empeora respecto al modelo base (50,94% frente a 53,28%), lo que sugiere mayor riesgo de respuestas verosímiles pero falsas.
- IFEval del modelo base es superior (77,63% prompt strict frente a 70,61%): si la prioridad es seguir instrucciones complejas con fidelidad estricta, conviene evaluar gemma-4-E2B-it antes de elegir.
- No se documentan sesgos, idiomas exactos, límite de contexto oficial ni evaluación de seguridad; la ficha recomienda revisar TERMS.md (guías de uso responsable) antes de producción.
- La etiqueta image-text-to-text no va acompañada de diseño detallado ni benchmarks de visión: la ruta multimodal es experimental.
- Licencia Apache 2.0 permite uso comercial, pero persisten avisos de atribución a Google LLC y a SixanAI/SixanAI-Fast-1 en NOTICE y TERMS.md.
- El recuento de parámetros no está verificado y el modelo tiene 0 descargas al momento de la ficha; el soporte de la comunidad es prácticamente nulo.
- No hay documentación de soporte de tool calling ni agentes, por lo que no debe asumirse en diseños de orquestación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SixanAI/SixanAI-Fast-1.1
- Versión previa archivada: https://huggingface.co/SixanAI/SixanAI-Fast-1
- Variante de programación: https://huggingface.co/SixanAI/SixanAI-Fast-1.1-CODE
- Modelo base: https://huggingface.co/google/gemma-4-E2B-it
- Base afinada (Unsloth): https://huggingface.co/unsloth/gemma-4-E2B-it-unsloth-bnb-4bit
- Licencia Apache 2.0: https://huggingface.co/SixanAI/SixanAI-Fast-1.1/blob/main/LICENSE
- Términos de uso responsable: https://huggingface.co/SixanAI/SixanAI-Fast-1.1/blob/main/TERMS.md
- Aviso de atribución: https://huggingface.co/SixanAI/SixanAI-Fast-1.1/blob/main/NOTICE
