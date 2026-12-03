# shkim0824/mtm

## Resumen

MTM (Mixture-Trained Merging) es un snapshot de investigación publicado por el usuario shkim0824 con los modelos y datos de entrenamiento del artículo "Mixture-Trained Merging for Unified Multi-Objective Models", aceptado en NeurIPS 2026. No es un modelo único, sino una colección de fine-tunes y merges construidos sobre `allenai/Olmo-3-1025-7B` (y, para los baselines de la Tabla 1, sobre Qwen3-4B), que ilustran una técnica de fusión de modelos guiada por búsqueda bayesiana multiobjetivo.

El problema que aborda es el de unificar varios expertos de dominio (instruction following, derecho, medicina, finanzas, seguridad, matemáticas, código) en un único modelo sin degradar el rendimiento de cada especialidad. En lugar de un merge estático de pesos, MTM alterna ciclos de entrenamiento sobre mezclas de datos y de optimización de pesos de fusión, produciendo variantes como MTM-Single, MTM-Multi, MergeMix y MTM continuo (continual MTM).

Es relevante ahora porque documenta de forma reproducible una metodología de model merging con evaluación sobre benchmarks públicos (IFEval, CaseHOLD, MedQA, FinQA, BeaverTails, GSM8K, MATH-500, MBPP) y porque libera los pesos intermedios de cada etapa, algo poco habitual. El repositorio es muy grande (1031,8 GB) y se distribuye como snapshot de laboratorio, no como release pulido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de OLMo-3 y Qwen3) |
| Parametros totales | 7B (modelos OLMo-3); 4B (baselines Qwen3-4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 para los modelos (según model card); datos con la licencia de cada dataset de origen; el campo de licencia del repo figura como "other"/"mixed" |
| Formato de pesos | safetensors (bf16; ~14,6 GB por modelo OLMo, ~8,1 GB por baseline Qwen3) |

## Arquitectura y entrenamiento

Los modelos son fine-tunes completos o merges de `allenai/Olmo-3-1025-7B` en bf16, por lo que conservan la arquitectura transformer decoder-only del modelo base. La innovación no está en la arquitectura sino en el procedimiento de entrenamiento: MTM combina ciclos de entrenamiento sobre mezclas de datos de varios dominios con una optimización bayesiana (BO) de los pesos de fusión entre expertos, incluyendo una variante "merge-only BO" (γ = 0) y una variante secuencial (continual MTM) que parte de un modelo MTM de tres dominios y añade nuevos dominios sin reentrenar desde cero.

Los datos de entrenamiento incluyen destilación por rejection sampling de Qwen2.5-32B-Instruct (`distilled32/`), destilados de 72B (`distilled72/`), datos de dominio (con CoCoNot para seguridad) y subconjuntos de Dolci para las filas de OLMo de la Tabla 1. Las respuestas generadas provienen de modelos Qwen2.5. El repositorio incluye además merges TIES, DARE-TIES y SCE como baselines, y merges suaves think/no-think en los que el peso graficado es 1 menos el valor de la carpeta.

## Capacidades

- Generación de texto y ajuste a instrucciones (evaluado con IFEval).
- Razonamiento de dominio jurídico (CaseHOLD), médico (MedQA) y financiero (FinQA).
- Seguridad y moderación (BeaverTails, con datos CoCoNot).
- Razonamiento matemático (GSM8K, MATH-500) en los expertos y merges correspondientes.
- Generación de código (MBPP).
- Fusión multiobjetivo: un único modelo que agrega varios expertos de dominio.
- Merges suaves entre modo "think" y "non-think" (serie `new_past/`).
- Soporte de tool calling / function calling: no disponible.
- Capacidades multimodales o de audio: no disponibles.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación en model merging: usar los pares experto/merge del repositorio para reproducir las tablas del artículo y comparar MTM frente a TIES, DARE-TIES, SCE, MergeMix y merges lineales.
- Construcción de un modelo multi-dominio único: desplegar `mtm/outputs/mtm_5dom_N4/cycle_2/promoted` como sustituto de cinco modelos especializados, reduciendo el coste de servir cinco endpoints separados.
- Ajuste de instrucciones en producción: el experto `olmo3_if_v7distill32` y sus merges sirven para tareas de seguimiento de instrucciones evaluadas con IFEval.
- Asistencia en dominios regulados: los expertos `medical_v5distill32_1ep` y `finance_v6distill32` permiten prototipar asistentes de consulta médica o financiera, siempre con revisión humana dado el riesgo de alucinación.
- Moderación de contenido: el experto `safety_v3` y los merges que lo incorporan se pueden usar para clasificar respuestas dañinas sobre BeaverTails.
- Aprendizaje continuo de dominios: la variante `addmix_v1_2domain/cycle_2/promoted` (continual MTM) sirve como ejemplo de cómo añadir un dominio nuevo a un modelo ya fusionado sin reentrenar todos los expertos.
- Estudio de modos de razonamiento: la serie `new_past/seq_0.8_rev_0.3/` permite analizar el compromiso entre modo think y non-think ajustando el peso de fusión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card referencia las tablas del artículo (Tabla 1, Tabla 7, Tabla 10) y las figuras 3 y 4, pero no incluye los valores numéricos. Los conjuntos de evaluación empleados son IFEval, CaseHOLD, MedQA, FinQA, BeaverTails, GSM8K, MATH-500 y MBPP.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 15-16 GB por modelo OLMo de 7B (pesos de 14,6 GB más caché KV y overhead); unos 9-10 GB por baseline Qwen3-4B.
- GPU recomendadas: A100 40/80 GB o H100 para servir varias variantes en paralelo; una RTX 4090 (24 GB) es suficiente para un único modelo de 7B en bf16.
- Cabe en GPU de consumo: sí, un modelo OLMo-3 de 7B en bf16 en RTX 4090, RTX 3090 (24 GB) o RTX 4080 (16 GB, al límite); en cuantización de 8 bits o 4 bits cabría en GPUs de 12-16 GB, aunque no se publican pesos cuantizados.
- Opciones de despliegue: transformers (con `subfolder`), y por compatibilidad con OLMo-3, previsiblemente vLLM, TGI y llama.cpp/Ollama tras conversión a GGUF; no se documenta ninguna en la model card.
- Latencia y throughput: no disponibles.
- Almacenamiento: el snapshot completo ocupa 1031,8 GB, por lo que conviene descargar solo las subcarpetas necesarias mediante `subfolder`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MTM (este repo) | 7B (OLMo-3) y 4B (Qwen3) | No disponible | Merge multiobjetivo con BO | Apache-2.0 (modelos) | Hugging Face, snapshot de investigación |
| allenai/Olmo-3-1025-7B | 7B | No disponible | Modelo base fully open | Apache-2.0 | Hugging Face |
| Qwen3-4B | 4B | No disponible | Modelo base denso | Apache-2.0 | Hugging Face |
| Merges TIES / DARE-TIES / SCE | 7B / 4B | No disponible | Merges estáticos de expertos | Según base | Incluidos en este mismo repo como baselines |

## Limitaciones y advertencias

- Es un snapshot de investigación: los nombres de carpeta son los originales de los runs y el autor advierte explícitamente de que no es un release pulido.
- El campo de licencia del repositorio figura como "other"/"mixed"; aunque la model card indica Apache-2.0 para los modelos, conviene verificar la licencia de cada dataset de origen (CaseHOLD, MedQA, FinQA, IFEval-style prompts, CoCoNot, Dolci) antes de un uso comercial.
- Riesgo de alucinación inherente a los modelos de 7B, especialmente en los dominios médico y financiero, donde no deben usarse sin supervisión humana.
- No se documentan sesgos conocidos, idiomas soportados ni longitud de contexto; no se debe asumir cobertura multilingüe.
- Los conjuntos de evaluación no se realojan en el repositorio, lo que dificulta la reproducción exacta de las métricas.
- El tamaño del repo (1031,8 GB) hace inviable una descarga completa en muchos entornos; hay que seleccionar subcarpetas.
- No se publican pesos cuantizados ni instrucciones de despliegue en servidores de inferencia de alto rendimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shkim0824/mtm
- Modelo base: https://huggingface.co/allenai/Olmo-3-1025-7B
- Modelo base de los baselines Qwen: https://huggingface.co/Qwen/Qwen3-4B
- Artículo: "Mixture-Trained Merging for Unified Multi-Objective Models", NeurIPS 2026 (enlace no disponible en la información proporcionada)
- Repositorio de código: no disponible
- Demos: no disponibles
