# redenbacher/Hy-MT3-7B-int8-convrot

## Resumen

Hy-MT3-7B int8 ConvRot es una cuantización de 8 bits del modelo de traducción Tencent Hy-MT3-7B, publicada por el usuario redenbacher. El modelo original, desarrollado por Tencent, es un transformer denso de 7.000 millones de parámetros especializado en traducción automática multilingüe con cobertura de más de 100 idiomas. Esta versión reduce el peso de los pesos de 14 GB a 8 GB y el pico de VRAM a unos 9 GiB, manteniendo una calidad de traducción prácticamente idéntica a la del modelo en bf16.

La innovación principal de esta ficha no está en la arquitectura base, sino en el método de cuantización: ConvRot aplica una rotación de Hadamard por grupos de 256 a lo largo del eje de entrada de cada proyección antes de cuantizar a int8 con escala por fila. Esto reduce el error de cuantización sin requerir calibración con datos. El resultado es un checkpoint que no es compatible con `AutoModelForCausalLM.from_pretrained` estándar y requiere un cargador que entienda las capas ConvRot.

Es relevante ahora porque permite desplegar un modelo de traducción de calidad alta en GPUs de consumo (9 GiB de VRAM) con una degradación mínima: en la evaluación del autor, el 86,7% de las traducciones son idénticas carácter a carácter a las del modelo bf16, y la diferencia media en chrF++ es de 0,01 puntos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia hunyuan_v1_dense), 32 capas |
| Parametros totales | 7.000 millones (aproximado, según nombre del modelo) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 tensorwise con rotación ConvRot (grupo de 256), escala por fila; embeddings y normas en bf16 |
| Idiomas soportados | Más de 100 (zh, en, es, fr, de, ja, ko, ar, hi, ru, pt, it, nl, pl, tr, vi, th, id, ms, etc.) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors con claves `<layer>.weight` (int8), `<layer>.weight_scale` (float32) y `<layer>.comfy_quant` (uint8 JSON) |

## Arquitectura y entrenamiento

El modelo base Hy-MT3-7B es un transformer denso de 32 capas con proyecciones de atención y MLP estándar (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`). Esta versión cuantiza las 224 proyecciones (7 por capa × 32 capas) a int8, dejando el embedding de tokens (compartido con la cabeza de salida) y todos los pesos de normalización en bf16 original. El tokenizador, la plantilla de chat, la configuración y los parámetros de generación son idénticos a los del modelo original.

El método ConvRot funciona así: para cada matriz de pesos `W` de forma `out × in`, se rota el eje de entrada en grupos de 256 mediante una matriz de Hadamard normalizada `H` (potencia de Kronecker de una matriz 4×4 con entradas ±1, dividida por 16), obteniendo `W_rot = W.reshape(out, in/256, 256) @ H`. Después se calcula una escala por fila `max(|row|)/127` y se redondea a int8. En tiempo de inferencia, la capa rota su entrada de la misma forma y calcula `(x @ H) @ W_rot.T`. Como `H` es ortogonal, el resultado equivale a `x @ W.T` salvo por el error de cuantización. No se dispone de información sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, si hubo RLHF/DPO) en la información proporcionada.

## Capacidades

- Traducción automática multilingüe entre más de 100 idiomas, con especial cobertura de lenguas de bajos recursos (cebuano, waray, gaélico escocés, etc.).
- Traducción bidireccional con el chino y el inglés como ejes principales.
- Generación de texto condicionada por prompt de traducción; el modelo sigue la instrucción "Translate the following text into {target_language}...".
- Soporte de plantilla de chat (chat template) heredada del modelo original.
- No se ha documentado soporte de tool calling, function calling, agentes ni razonamiento multi-paso en la información disponible.
- No se ha documentado soporte de visión, audio ni modo thinking en la información disponible.
- Capacidad multilingüe amplia, con evaluación específica en 12 idiomas de destino (árabe, chino, checo, francés, alemán, hindi, japonés, coreano, polaco, ruso, eslovaco y español).

## Casos de uso

- Traducción de documentación técnica en producción: el modelo puede traducir textos largos entre pares de idiomas europeos y asiáticos con una ventana de contexto suficiente para párrafos completos, y su cuantización int8 permite desplegarlo en una sola GPU de 9 GiB, reduciendo costes frente al bf16.
- Localización de interfaces y contenidos web: con más de 100 idiomas soportados, se puede usar para generar versiones localizadas de textos de producto, mensajes de error y cadenas de UI, manteniendo coherencia terminológica mediante el prompt de traducción.
- Traducción de atención al cliente multilingüe: el modelo puede traducir conversaciones multi-turno entre cliente y agente, y su plantilla de chat permite integrarlo en pipelines de soporte que ya usan `transformers`.
- Subtitulado y traducción de contenido audiovisual: para traducir subtítulos y transcripciones entre idiomas, con la ventaja de que el 86,7% de las salidas int8 coinciden carácter a carácter con las bf16, lo que reduce la necesidad de revisión humana.
- Investigación en traducción automática de bajos recursos: el modelo cubre idiomas como cebuano, waray, gaélico escocés o yidis, lo que lo hace útil para experimentos de traducción de lenguas con pocos datos paralelos.
- Despliegue en entornos con VRAM limitada: al ocupar unos 9 GiB, cabe en GPUs de consumo como la RTX 4090 (24 GB) o incluso en configuraciones más ajustadas, y permite ejecutar traducción por lotes en estaciones de trabajo sin GPU de datacenter.
- Evaluación comparativa de cuantizaciones: el checkpoint incluye métricas de chrF++, acuerdo de tokens y NLL frente al bf16, lo que lo convierte en un caso de estudio reproducible para investigar el impacto de ConvRot en modelos de traducción.

## Benchmarks y rendimiento

Evaluación del autor sobre 240 frases fuente en inglés del dataset WMT24++ (20 por idioma de destino), con decodificación greedy y referencias humanas:

| Metrica | bf16 original | int8 ConvRot |
|---|---|---|
| chrF++ | 51,78 | 51,79 |
| Acuerdo de tokens | 99,24% | 99,09% |
| NLL por token | 0,0630 | 0,0632 |

chrF++ por idioma de destino:

| Idioma | bf16 | int8 ConvRot |
|---|---|---|
| Arabe | 39,70 | 39,89 |
| Chino | 40,94 | 40,27 |
| Checo | 59,35 | 58,74 |
| Frances | 61,13 | 61,01 |
| Aleman | 54,69 | 54,71 |
| Hindi | 33,30 | 33,31 |
| Japones | 33,57 | 33,57 |
| Coreano | 37,25 | 36,70 |
| Polaco | 53,42 | 54,40 |
| Ruso | 56,82 | 56,52 |
| Eslovaco | 50,86 | 51,21 |
| Espanol | 64,37 | 64,37 |

El autor advierte que, con 20 frases por idioma, las diferencias por idioma de esta magnitud son ruido estadístico. El 86,7% de las traducciones int8 son idénticas carácter a carácter a las bf16. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, dado que el modelo está especializado en traducción.

## Requisitos de hardware

- VRAM estimada para inferencia: 9,0 GiB reservados (8,7 GiB asignados) en la prueba del autor, con lotes de 8 prompts y 40 secuencias muestreadas.
- Pesos en disco: 8,0 GB (frente a 14 GB del bf16).
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080 (16 GB), A100 (40/80 GB), H100 (80 GB); cualquier GPU con al menos 10-12 GB de VRAM libre.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 4080, RTX 3090 y modelos con 12 GB o más.
- Opciones de despliegue: requiere un cargador que entienda las capas ConvRot; no es compatible con `AutoModelForCausalLM.from_pretrained` estándar. El formato de capa es el mismo que usan los checkpoints int8 ConvRot de ComfyUI. No se ha documentado compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Hy-MT3-7B int8 ConvRot (este) | 7B | No disponible | Apache-2.0 | Safetensors int8 ConvRot | Requiere cargador específico; 9 GiB VRAM |
| tencent/Hy-MT3-7B (bf16) | 7B | No disponible | Apache-2.0 | Safetensors bf16 | Modelo base; 14 GB de pesos |
| Otros modelos de traducción de 7B | No disponible | No disponible | No disponible | No disponible | No se dispone de datos comparativos en la información proporcionada |

No se dispone de información sobre modelos alternativos comparables en la información proporcionada.

## Limitaciones y advertencias

- El checkpoint no es un drop-in para `transformers`: `AutoModelForCausalLM.from_pretrained` no puede leerlo; se necesita un cargador que implemente la rotación ConvRot.
- El formato de capa es específico de ComfyUI int8 ConvRot; la compatibilidad con otros runners no está documentada.
- Riesgo de alucinación inherente a los modelos generativos; en traducción puede producir omisiones, adiciones o cambios de sentido, especialmente en idiomas de bajos recursos.
- Sesgos conocidos: no documentados en la información proporcionada, pero heredados del modelo base y de sus datos de entrenamiento.
- Limitaciones de contexto: la longitud de contexto no está disponible en la información proporcionada.
- La evaluación se realizó con solo 20 frases por idioma, por lo que las diferencias por idioma son ruido estadístico; los resultados no deben interpretarse como una medición precisa por lengua.
- Licencia Apache-2.0 permite uso comercial, pero el autor indica que este repositorio es una versión modificada de Tencent Hy-MT3 y no está afiliado ni respaldado por Tencent.
- El modelo está especializado en traducción; no se ha documentado su rendimiento en otras tareas (código, matemáticas, razonamiento general).

## Enlaces

- Hugging Face: https://huggingface.co/redenbacher/Hy-MT3-7B-int8-convrot
- Modelo base: https://huggingface.co/tencent/Hy-MT3-7B
- Dataset de evaluación WMT24++: https://huggingface.co/datasets/google/wmt24pp
- Repositorio ComfyUI (formato de capa int8 ConvRot): no disponible en la información proporcionada
- Paper o blog del método ConvRot: no disponible en la información proporcionada
