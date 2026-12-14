# redenbacher/Hy-MT3-7B-int8-convrot

## Resumen

Hy-MT3-7B-int8-convrot es una cuantización a int8 del modelo de traducción tencent/Hy-MT3-7B, publicada por el usuario redenbacher. El modelo original lo desarrolla Tencent y está especializado en traducción automática multilingüe, con soporte declarado para más de 90 idiomas. Esta variante reduce el peso de los pesos de 14 GB en bf16 a 7,5 GB (7,0 GiB en GPU) manteniendo una calidad prácticamente idéntica según las métricas publicadas por el autor de la cuantización.

La relevancia de esta ficha radica en que permite desplegar un modelo de traducción de 7B parámetros en hardware más modesto sin renunciar apenas a calidad. El autor reporta una diferencia de chrF++ de 0,07 puntos frente al modelo original en una evaluación sobre 240 frases de WMT24++, y un 86,7% de traducciones idénticas carácter por carácter.

No obstante, conviene advertir que no es un checkpoint compatible con `AutoModelForCausalLM.from_pretrained`: requiere un cargador que entienda el formato ConvRot (rotación Hadamard por grupos de 256 más cuantización int8 por fila), el mismo que usan los checkpoints int8 ConvRot de ComfyUI.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia hunyuan_v1_dense), 32 capas |
| Parámetros totales | 7B (modelo base) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | int8 tensorwise con rotación ConvRot (grupo 256) |
| Idiomas soportados | más de 90 (zh, en, es, fr, de, ja, ko, ar, hi, ru, pt, it, nl, pl, tr, vi, th, id, ms, yue, entre otros) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con tensores int8 + escalas float32 + metadatos JSON por capa |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 7B parámetros con 32 capas, identificado en la librería transformers con la arquitectura `hunyuan_v1_dense`. La cuantización afecta a las 224 proyecciones de atención y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`) de las 32 capas, además de la tabla de embeddings de tokens, que también actúa como cabeza de salida. Los pesos de normalización se conservan en bf16 original.

El procedimiento ConvRot consiste en rotar el eje de entrada de cada capa en grupos de 256 mediante una matriz de Hadamard normalizada (potencia de Kronecker de una matriz 4x4, dividida por 16), aplicar una escala por fila de salida (`max(|fila|)/127`) y redondear a int8. En inferencia, la capa rota su entrada del mismo modo y calcula `(x @ H) @ W_rot.T`; al ser H ortogonal, el resultado equivale a `x @ W.T` salvo por el error de cuantización. La tabla de embeddings se almacena igual, con una escala por token, y como cabeza de salida se usa como cualquier otra capa cuantizada.

No se dispone de información sobre el dataset de entrenamiento del modelo base (número de tokens, composición, uso de RLHF/DPO) en la documentación proporcionada. El autor de la cuantización no ha realizado entrenamiento adicional: solo ha transformado los pesos.

## Capacidades

- Traducción automática multilingüe entre más de 90 idiomas, con prompt específico de traducción.
- Traducción bidireccional con el inglés como pivote habitual, aunque el prompt permite cualquier par de idiomas soportados.
- Soporte de variantes de prompt para terminología, estilo y datos estructurados (documentadas en la model card del modelo original).
- Generación de texto condicionada a instrucciones de traducción, sin modo de razonamiento explícito.
- No se documenta soporte de tool calling, function calling, agentes ni visión en la información disponible.
- Capacidades multilingües amplias, incluyendo idiomas de bajos recursos (ceb, war, yue, bo, ug, entre otros).

## Casos de uso

- Traducción de documentación técnica: el modelo puede traducir manuales y guías manteniendo terminología consistente mediante las variantes de prompt de terminología del modelo original, con un coste de VRAM de 7 GiB que cabe en una RTX 4090.
- Localización de interfaces de producto: traducción de cadenas cortas y mensajes de UI a decenas de idiomas en un solo modelo, evitando mantener varios modelos por par de idiomas.
- Traducción de atención al cliente: procesamiento de conversaciones y correos multilingües con el prompt de traducción estándar, aprovechando la calidad reportada en español (chrF++ 64,37) y francés (61,39).
- Generación de subtítulos y transcripciones: traducción de texto ya transcrito a idiomas objetivo para distribución de contenido audiovisual.
- Investigación en traducción automática: evaluación de técnicas de cuantización int8 con rotación sobre modelos de traducción, usando las métricas chrF++ y acuerdo de tokens como referencia.
- Procesamiento por lotes en servidores modestos: decodificación de 40 secuencias simultáneas con caché de 256 tokens consume 8,6 GiB según el autor, lo que permite desplegarlo en una única GPU de 12-16 GB.
- Traducción de datos estructurados: con las variantes de prompt del modelo original, puede traducir campos JSON o tablas manteniendo la estructura.

## Benchmarks y rendimiento

Evaluación del autor sobre 240 frases fuente en inglés de WMT24++ (20 por idioma), decodificación greedy, comparadas con referencias humanas:

| Métrica | bf16 original | int8 ConvRot |
|---|---|---|
| chrF++ | 51,78 | 51,71 |
| Acuerdo de tokens | 99,24% | 99,06% |
| NLL por token | 0,0630 | 0,0631 |

chrF++ por idioma de destino (selección):

| Idioma | bf16 | int8 ConvRot |
|---|---|---|
| Español | 64,37 | 64,37 |
| Francés | 61,13 | 61,39 |
| Alemán | 54,69 | 54,68 |
| Ruso | 56,82 | 56,52 |
| Chino | 40,94 | 40,01 |
| Árabe | 39,70 | 39,43 |
| Hindi | 33,30 | 33,30 |
| Japonés | 33,57 | 34,13 |
| Coreano | 37,25 | 36,75 |

El autor advierte que con 20 frases por idioma las diferencias por idioma son ruido estadístico. El 86,7% de las traducciones int8 son idénticas carácter por carácter a las bf16. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el modelo está especializado en traducción.

## Requisitos de hardware

- VRAM estimada: 7,0 GiB solo para pesos en GPU; 8,6 GiB en pico decodificando 40 secuencias con caché de 256 tokens.
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080 (16 GB), RTX 3090 (24 GB), A100 (40/80 GB) para mayor paralelismo, L40S.
- Cabe en GPUs de consumo con 12 GB o más de VRAM, siempre que el cargador soporte el formato ConvRot.
- Opciones de despliegue: no es compatible con `AutoModelForCausalLM.from_pretrained` estándar; requiere un cargador que implemente las capas ConvRot (el mismo formato que los checkpoints int8 ConvRot de ComfyUI). No se documenta soporte en vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles de forma explícita; el autor solo reporta el pico de memoria para 40 secuencias simultáneas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Hy-MT3-7B-int8-convrot | 7B | no disponible | Apache-2.0 | safetensors int8 ConvRot | Cuantización del original; requiere cargador específico |
| tencent/Hy-MT3-7B | 7B | no disponible | Apache-2.0 | safetensors bf16 | Modelo original; 14 GB de pesos; compatible con transformers estándar |
| Alternativas de traducción de 7B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos de comparación en la información proporcionada |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- No es un checkpoint drop-in: `AutoModelForCausalLM.from_pretrained` no puede leerlo; requiere un cargador que entienda las capas ConvRot.
- Riesgo de alucinación inherente a los modelos generativos; en traducción puede producir contenido no presente en el original, especialmente en idiomas de bajos recursos.
- Sesgos heredados del modelo base y de sus datos de entrenamiento, no documentados en la información disponible.
- Diferencias de calidad por idioma: el chrF++ varía entre 33,30 (hindi) y 64,37 (español), lo que indica rendimiento desigual según el par de idiomas.
- La evaluación de calidad se basa en solo 20 frases por idioma, por lo que las diferencias por idioma no son estadísticamente significativas.
- Licencia Apache-2.0 permite uso comercial, pero el autor aclara que el repositorio no está afiliado ni respaldado por Tencent.
- Longitud de contexto no documentada; conviene consultar la model card del modelo original antes de usarlo con textos largos.
- No se documenta soporte en frameworks de inferencia populares (vLLM, llama.cpp, TGI), lo que limita su despliegue en producción sin trabajo adicional de integración.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/redenbacher/Hy-MT3-7B-int8-convrot
- Modelo base: https://huggingface.co/tencent/Hy-MT3-7B
- Dataset de evaluación WMT24++: https://huggingface.co/datasets/google/wmt24pp
- Licencia del repositorio: `LICENSE.txt` dentro del repositorio
