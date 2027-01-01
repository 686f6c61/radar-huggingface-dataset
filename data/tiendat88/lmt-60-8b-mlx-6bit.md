# Tiendat88/LMT-60-8B-mlx-6bit

## Resumen
LMT-60-8B-mlx-6bit es una cuantización de 6 bits en formato MLX de NiuTrans/LMT-60-8B, un modelo de traducción automática multilingüe de arquitectura Qwen3. Lo publica Tiendat88 como conversión comunitaria, no afiliada a los autores originales, y está pensado para ejecutarse en equipos con chips Apple mediante mlx-lm. Ocupa 6,66 GB en el repositorio, frente a los 16,38 GB de los pesos originales.

El modelo base está etiquetado con arquitectura qwen3 y cubre 60 idiomas, entre ellos inglés, chino, español, vietnamita, árabe, japonés y yue. La relevancia de esta conversión radica en que permite desplegar un modelo de traducción de gran tamaños en portátiles y equipos Apple con memoria unificada limitada, a costa de una pérdida de fidelidad muy reducida según las métricas del autor de la cuantización.

La licencia es Apache 2.0, heredada del modelo original, y el pipeline declarado es translation. No se dispone de los detalles de entrenamiento ni de los benchmarks completos del modelo base en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3 (transformer decoder) |
| Parametros totales | no disponible (el nombre del modelo indica 8B, sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6-bit MLX (safetensors) |
| Idiomas soportados | 60 idiomas (en, zh, ar, es, de, fr, it, ja, nl, pl, pt, ru, tr, bg, bn, cs, da, el, fa, fi, hi, hu, id, ko, nb, ro, sk, sv, th, uk, vi, am, az, bo, he, hr, hy, is, jv, ka, kk, km, ky, lo, mvf, mr, ms, my, ne, ps, si, sw, ta, te, tg, tl, ug, ur, uz, yue) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX 6-bit) |

## Arquitectura y entrenamiento
La arquitectura declarada en los tags es qwen3, es decir, un transformer decoder con atención causal, cuantizado a 6 bits para su ejecución en MLX. No se proporciona en la información disponible el número exacto de capas, dimensión oculta, cabezas de atención ni la longitud de contexto entrenada. El tamaño del repositorio es de 6,7 GB.

Respecto al entrenamiento, la cuantización es una conversión comunitaria realizada por Tiendat88 sobre NiuTrans/LMT-60-8B. No consta que se haya realizado afinado posterior; se trata de una simple compresión de pesos. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni el proceso de alineación (RLHF/DPO) del modelo original, y remiten a la ficha de NiuTrans/LMT-60-8B para esa información. La evaluación de fidelidad de la cuantización se hizo sobre 13.797 tokens de texto en vietnamita procedentes de FLEURS: la perplejidad pasa de 16,18 en el original a 16,26 en la versión 6-bit, con una divergencia KL de 0,0070 y una concordancia top-1 del 94,8 %. No se han medido otras lenguas.

## Capacidades
- Traducción automática multilingüe entre 60 idiomas, incluido el vietnamita, chino, español, inglés y yue.
- Generación de texto condicionada a una plantilla de chat (`apply_chat_template`), tal como muestran los ejemplos de uso.
- Ejecución nativa en Apple Silicon mediante la librería MLX y `mlx-lm`.
- No consta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento en la información proporcionada.
- No consta modo thinking ni etiquetas think.

## Casos de uso
- Traducción en local para desarrolladores con potátiles Apple: el modelo puede ejecutarse íntegramente en un Mac con mlx-lm y traducir textos del inglés al vietnamita o al español sin depender de servicios en la nube.
- Prototipado de aplicaciones de traducción multilingüe: integrar `mlx_lm.generate` en scripts de Python para traducir ficheros de recursos, iTunes Connect, Android strings o documentación técnica entre varios de los 60 idiomas soportados.
- Traducción de documentación técnica y científica: el modelo puede procesar párrafos en contextos de investigación, con resultados comparables al modelo original según la métrica de perplejidad medida sobre FLEURS.
- Traducción de contenido de producto y comercio electrónico: descripciones, fichas y reseñas entre inglés y los idiomas europeos y asiáticos soportados, con despliegue en servidores Mac mini o Mac Studio.
- Procesamiento por lotes de conjuntos de datos: traducir datasets de instrucciones o corpus en vietnamita y otros idiomas antes de entrenar modelos secundarios, ejecutando la inferencia en lotes locales.
- Evaluación comparativa de cuantizaciones: usado por investigadores para medir el impacto de la cuantización 6-bit frente al original en tareas de traducción, replicando las métricas de perplejidad y KL sobre FLEURS.
- Asistencia en traducción de correo y documentos internos en entornos con requisitos de privacidad, al no requerir conexión externa una vez descargados los pesos.

## Benchmarks y rendimiento
La model card solo reporta métricas de fidelidad de la cuantización frente al modelo original, no benchmarks de calidad de traducción. Se muestran a continuación:

| Modelo | Tamaño | Perplejidad ↓ | KL ↓ | Concordancia top-1 ↑ |
|---|---|---|---|---|
| NiuTrans/LMT-60-8B (original) | 16,38 GB | 16,18 | – | – |
| Tiendat88/LMT-60-8B-mlx-6bit | 6,66 GB | 16,26 | 0,0070 | 94,8 % |

Estas cifras se midieron sobre 13.797 tokens de vietnamita del conjunto de test de FLEURS. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de traducción en otros idiomas en la información disponible.

## Requisitos de hardware
- VRAM/memoria unificada estimada: los pesos ocupan 6,66 GB, por lo que se recomienda al menos 8 GB de memoria unificada libre para el modelo y un margen para el contexto.
- GPU/equipos recomendados: Apple Silicon con chip M1, M2, M3 o M4; funciona en MacBook Air/Pro, Mac mini y Mac Studio.
- No está pensado para GPU NVIDIA ni AMD: la conversión es específica del backend MLX de Apple.
- Opciones de despliegue: mlx-lm (CLI `mlx_lm.generate` y Python `mlx_lm.load`/`generate`). No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato/Backend |
|---|---|---|---|---|---|
| Tiendat88/LMT-60-8B-mlx-6bit | ~8B (según nombre, sin verificar) | no disponible | 60 | apache-2.0 | MLX 6-bit |
| NiuTrans/LMT-60-8B | ~8B (según nombre, sin verificar) | no disponible | 60 | apache-2.0 | safetensors originales (16,38 GB) |
| Otros modelos de traducción de ~8B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos frente a alternativas como NLLB-200, M2M-100 o SeamlessM4T en la información proporcionada.

## Limitaciones y advertencias
- Conversión comunitaria: no está respaldada por los autores de NiuTrans/LMT-60-8B; posibles incidencias no serán cubiertas por estos.
- La evaluación de fidelidad de la cuantización solo se realizó en vietnamita; se desconoce el impacto en el resto de los 58 idiomas soportados.
- No se han publicado métricas de calidad de traducción (BLEU, COMET, chrF) para esta versión ni para el modelo base en la información disponible.
- Solo ejecutable en Apple Silicon a través de MLX; no es portable a otros backends sin reconversión.
- El nombre del modelo indica "8B" pero no se ha verificado el número exacto de parámetros en la ficha.
- La model card no documenta sesgos conocidos; al tratarse de un modelo de traducción hereda los del corpus de entrenamiento del modelo original.
- Riesgo de alucinación y de traducciones incorrectas en pares de idiomas poco representados en el entrenamiento original, especialmente en los idiomas de bajos recursos incluidos en la lista.
- No consta información sobre el contexto máximo; no debe asumirse una ventana larga.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar la ficha del modelo original para condiciones y citación.

## Enlaces
- Hugging Face: https://huggingface.co/Tiendat88/LMT-60-8B-mlx-6bit
- Modelo base: https://huggingface.co/NiuTrans/LMT-60-8B
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
