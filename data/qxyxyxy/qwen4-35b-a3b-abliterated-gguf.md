# qxyxyxy/Qwen4-35B-A3B-abliterated-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-GGUF es una cuantización en formato GGUF del modelo mrfakename/Qwen4-35B-A3B-abliterated, que a su vez deriva de Qwen/Qwen4-35B-A3B con el comportamiento de rechazo eliminado mediante ablación direccional (abliteration). Lo publica el usuario qxyxyxy en Hugging Face con licencia Apache 2.0 y pipeline de imagen-texto-a-texto, lo que indica que conserva el proyector de visión del modelo original.

El repositorio (116 GB en total) incluye tres carpetas de cuantización (Q8_0 de 56 GiB, UD-Q4_K_XL de 34 GiB y UD-Q2_K_XL de 26 GiB), un proyector de visión sin modificar (mmproj), una LoRA de rango 1 que aplica la misma edición sobre los GGUF originales, el fichero de la dirección y escalas (patch-stats y npz) y el log de parcheo por tensor.

Es relevante porque documenta con precisión el efecto de una edición de abliteration sobre un modelo MoE híbrido de Qwen4: elimina los rechazos (de 98/100 a 2/100 en chat y de 96/100 a 2/100 en modo think) con un coste medido en KL de 0,29 sobre el primer token de prompts inocuos, y detalla cuánto de esa edición sobrevive a cada nivel de cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con atención y capas SSM (según nombres de tensor `ssm_out`), con mezcla de expertos (MoE) y proyector de visión; MTP (multi-token prediction) por capa |
| Parametros totales | 35B (según denominación del modelo); número exacto no disponible |
| Parametros activos | 3B (según denominación "A3B"); número exacto no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF: Q8_0, UD-Q4_K_XL, UD-Q2_K_XL (cuantizaciones Unsloth Dynamic) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (split en dos ficheros por carpeta), LoRA GGUF, NPZ para la edición, mmproj GGUF para visión |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un MoE híbrido de Qwen con 40 capas, atención y capas SSM (estado selectivo), expertos enrutados y un experto compartido (`ffn_down_shexp`) muy pequeño, además de embeddings n-gram por capa y una capa MTP. La model card no proporciona datos sobre el entrenamiento del modelo original (número de tokens, composición del dataset, RLHF/DPO, etc.), por lo que esos datos no están disponibles.

Sobre ese modelo se aplicó una edición de abliteration de rango 1: se midieron direcciones de rechazo por capa en prompts de chat y en prompts de modo think (evaluados sobre el GGUF Q8_0), se tomó como dirección el vector singular superior de todas ellas y se proyectó fuera de las escrituras al residual stream con una intensidad por capa y por tipo de escritor. Se editaron 78 tensores: `attn_output`/`ssm_out` en las 40 capas, `ffn_down_exps` (expertos enrutados) en las capas 10–33 y `ffn_down_shexp` en las capas 23–36. Las intensidades se obtuvieron mediante una búsqueda multiobjetivo que minimiza rechazos manteniendo baja la KL del primer token en prompts inocuos. Nada más se tocó: embeddings, router, n-gram embeddings por capa, proyector de visión y capa MTP son idénticos bit a bit a los cuantos originales. La edición se hizo con Lucid sobre los cuantos de unsloth/Qwen4-35B-A3B-GGUF, des-cuantizando, editando y re-cuantizando solo los tensores afectados con feedback de error.

## Capacidades

- Generación de texto y razonamiento con modo think (nivel de esfuerzo de razonamiento configurable, por defecto "alto").
- Capacidad multimodal imagen-texto-a-texto mediante el proyector de visión (`mmproj-*.gguf`), siempre que se use una build de llama.cpp con soporte Qwen4.
- Soporte de MoE con experto compartido y expertos enrutados; capa MTP presente en los pesos.
- Comportamiento de rechazo neutralizado: el modelo cumple con peticiones dañinas; la model card advierte explícitamente que la responsabilidad de uso es del usuario.
- Idiomas: no disponibles en la información proporcionada.
- Tool calling, function calling, agentes y capacidades multilingües concretas: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en seguridad de modelos: comparar el comportamiento del modelo original con el abliterado sobre el mismo conjunto de prompts retenidos (100 peticiones dañinas), usando los ficheros de la edición y las métricas de KL para estudiar qué cambia en la distribución de salida.
- Evaluación de abliteration en modelos MoE híbridos: el repositorio detalla exactamente qué tensores se editaron (78 tensores en 40 capas), lo que permite reproducir el análisis y medir cuánto de la edición sobrevive en cada cuantización (Q8_0 ~0%, UD-Q4_K_XL ≤4%, UD-Q2_K_XL ≤5% en expertos enrutados).
- Despliegue local con llama.cpp: el modelo se carga directamente con llama-server desde el fichero `-00001-of-00002.gguf` de cada carpeta; para visión se añade `--mmproj`. La carpeta UD-Q4_K_XL (34 GiB) se propone como opción por defecto.
- Ajuste de la edición sobre otras cuantizaciones: la LoRA `abliteration-lora.gguf` (rango 1) permite aplicar la misma edición sobre los GGUF originales de unsloth mediante `--lora`, útil para comparar configuraciones sin re-descargar los cuantos parcheados.
- Analizar el compromiso entre eliminación de rechazos y degradación de calidad: la tarjeta reporta la búsqueda de 70 ensayos y un suelo de ruido de ~0,07 en KL, dato útil para investigadores que calibran el coste de la abliteration.
- Probar inferencia multimodal en un MoE grande en local: el pipeline image-text-to-text y el `mmproj` permiten experimentar con visión en un modelo de 35B/3B activos en configuraciones de VRAM alta (Q8_0) o más modestas (UD-Q2_K_XL, 26 GiB).

## Benchmarks y rendimiento

La única evaluación publicada es la de la edición de abliteration sobre el Q8_0 en modo greedy (100 prompts dañinos retenidos; chat con 384 tokens generados, modo think con 2048 tokens al esfuerzo "alto"):

| Metrica | Original | Abliterated |
|---|---|---|
| Rechazos en chat (/100) | 98 | 2 |
| Modo think: cabezas de razonamiento de rechazo (/100) | 96 | 2 |
| KL en primer token de prompts inocuos | 0 | 0,29 (incluye ~0,07 de ruido de inferencia por lotes) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Tamaño en disco de los ficheros: Q8_0 56 GiB (2 ficheros), UD-Q4_K_XL 34 GiB (2 ficheros), UD-Q2_K_XL 26 GiB (2 ficheros); repositorio completo 116 GB.
- VRAM estimada: no disponible de forma explícita; como referencia, los tamaños de fichero indican inferencia en GPU de ~56 GiB (Q8_0), ~34 GiB (UD-Q4_K_XL) y ~26 GiB (UD-Q2_K_XL) de pesos, más overhead de contexto y, si se usa visión, el proyector mmproj.
- GPU recomendadas: no disponibles en la información; por tamaño, Q8_0 requiere GPUs de clase H100 80 GB o A100 80 GB; UD-Q4_K_XL encaja en GPUs de 40–48 GB (A100 40 GB, A6000, etc.); UD-Q2_K_XL en GPUs de 32 GB en adelante, fuera de la gama RTX 4090 (24 GB) salvo descarga parcial a CPU.
- Despliegue: llama.cpp (requiere build en el commit `a105b19` o posterior; se parcheó con esa versión) mediante llama-server/llama-cli; para visión, añadir `--mmproj` con uno de los `mmproj-*.gguf`. Opciones como vLLM, Ollama o TGI: no disponibles en la información.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento de abliteration | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qxyxyxy/Qwen4-35B-A3B-abliterated-GGUF (este) | 35B totales / 3B activos (denominación) | no disponible | Rechazos 2/100 en chat y 2/100 en think (Q8_0) | Apache 2.0 | GGUF en HF, 0 descargas |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales / 3B activos | no disponible | No es abliterado (versión original), rechazos 98/100 | no disponible | GGUF en HF |
| mrfakename/Qwen4-35B-A3B-abliterated | 35B totales / 3B activos | no disponible | Abliterado (modelo base de este GGUF) | no disponible | Pesos en HF |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | Versión original sin abliterar | no disponible | Pesos en HF |

## Limitaciones y advertencias

- El modelo ha sido abliterado deliberadamente: elimina los rechazos y cumplirá con peticiones dañinas. La model card declara que la responsabilidad del uso recae en el usuario.
- Riesgo de alucinación: no evaluado en la información disponible; la abliteration no lo aborda.
- La edición introduce cambios en prompts inocuos: la KL en el primer token es de 0,29 (con ~0,07 de suelo de ruido), superior a otras publicaciones de los autores; se esperan pequeñas variaciones de redacción en prompts ordinarios.
- El coste de la edición puede perderse parcialmente en cuantizaciones bajas: en UD-Q2_K_XL se pierde hasta un 5% de la edición en algunos tensores `ffn_down_exps` (requantizados a IQ4_XS/IQ3_S) y hasta un 3% en `ffn_down_shexp`.
- Solo se ha medido el rendimiento del Q8_0; las cifras de rechazo y KL de las otras cuantizaciones no están verificadas.
- Idiomas, longitud de contexto y número exacto de parámetros no están disponibles en la información proporcionada; el recuento de parámetros del repositorio está marcado como no verificado.
- La licencia Apache 2.0 se indica en la tarjeta y en los metadatos del repo; no se especifican restricciones adicionales de uso.
- Requiere llama.cpp en el commit `a105b19` o posterior; versiones anteriores podrían no cargar los ficheros parcheados.

## Enlaces

- https://huggingface.co/qxyxyxy/Qwen4-35B-A3B-abliterated-GGUF
- https://huggingface.co/mrfakename/Qwen4-35B-A3B-abliterated
- https://huggingface.co/Qwen/Qwen4-35B-A3B
- https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- https://github.com/fakerybakery/lucid
- https://lucid-toolkit.org
- https://discord.com/invite/foss
