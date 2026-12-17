# zjardyn/Qwen4-35B-A3B-Radiance-W4NL64-I8-GPTQ

## Resumen

Qwen4-35B-A3B-Radiance-W4NL64-I8-GPTQ es una conversión cuantizada del modelo base Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de la familia Qwen4 desarrollado por Alibaba. La conversión la firma el usuario zjardyn y empaqueta los pesos en un contenedor propio del formato Radiance (`.rad`), servido mediante el plugin `qwen4exp_fp8`, que corresponde a la arquitectura de Qwen3.8-Flash-Next según la model card.

El interés de esta ficha es doble: por un lado documenta una cuantización mixta agresiva (expertos en w4nl, tronco en int8, matrices de mezcla y MTP en FP8 E4M3) con métricas de fidelidad frente al checkpoint BF16; por otro, advierte de que se trata de un formato propietario y no estándar, no compatible con los runners habituales (llama.cpp, vLLM, TGI) sin el plugin correspondiente.

El repositorio ocupa 42,1 GB y el archivo único `.rad` pesa 39,2 GiB. El modelo base tiene 35.000 millones de parámetros totales y 3.000 millones activos por token, según la nomenclatura A3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer con módulos SSM y capa MTP; plugin `qwen4exp_fp8` (arquitectura Qwen3.8-Flash-Next) |
| Parametros totales | 35B (según nomenclatura del modelo base Qwen4-35B-A3B) |
| Parametros activos | 3B (según nomenclatura A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Expertos enrutados: w4nl (4 bits, grupo 64, escala FP8 E4M3 + escala2 f32, transform fwht128); tronco (attn_qg, attn_k, attn_v, attn_output): int8 simétrico grupo 128 con escala bf16; *_hc_down, *_hc_up y mtp.fc_*: FP8 E4M3; torre de visión: bf16 sin cuantizar (333 tensores) |
| Idiomas soportados | no disponible (la evaluación de fidelidad cubre 40+ fuentes multilingües, pero la model card no declara lista oficial de idiomas) |
| Licencia | qwen-license (etiquetada como "other" en Hugging Face) |
| Formato de pesos | Contenedor Radiance `.rad` (archivo único `q4m35b-w4nl64-i8-gptq.rad`, 39,2 GiB) |
| Tamano del repositorio | 42,1 GB |
| Modelo base | Qwen/Qwen4-35B-A3B |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35B parámetros totales y 3B activos por token. La receta de conversión hace referencia a módulos SSM (`blk.*.ssm_inz`), a conexiones hiper-conexión (`*_hc_down`, `*_hc_up` con rango bajo de 256) y a una cabeza de predicción multi-token (`mtp.fc_hidden`, `mtp.fc_embedding`), lo que indica una arquitectura híbrida que combina atención y capas de estado recurrente, además de decodificación especulativa mediante MTP. El checkpoint de origen incluía expertos en FP8 por bloques que esta conversión rechaza al cargar y re-codifica íntegramente.

La cuantización emplea GPTQ sobre los expertos enrutados con tabla de código w4nl, grupo de 64, transformada FWHT de 128 puntos y búsqueda de código por vecino más cercano (`rule=search`). Las proyecciones de atención se cuantizan a int8 simétrico con grupo 128 y escala bf16. Las matrices de mezcla de hiper-conexión y las de la cabeza MTP se codifican en FP8 E4M3, y la torre de visión permanece en bf16. La model card indica que el paso completo de GPTQ con descenso por coordenadas (`cd=3`) y calibración se aplica después de servir el modelo, siguiendo la receta de Flash-Next.

## Capacidades

- Generación de texto y razonamiento sobre documentos largos (la evaluación de fidelidad incluye fuentes de tipo `arxiv-long` y `pg19-long`).
- Capacidad multimodal: la torre de visión se conserva en bf16, por lo que el contenedor mantiene entrada de imagen.
- Capacidad de código: la evaluación cubre `stackv2-edu` y `the-stack-smol-xl`, con fidelidad top-1 del 97,4 % y 97,0 % respectivamente.
- Capacidad matemática: la evaluación incluye `finemath-4plus` (top-1 94,9 %).
- Decodificación especulativa mediante la cabeza MTP incluida en el checkpoint.
- Soporte multilingüe amplio en la evaluación de fidelidad (árabe, griego, italiano, francés, ucraniano, español, hindi, indonesio, vietnamita, japonés, sueco, tailandés, checo, turco, bengalí, polaco, chino, danés, alemán, neerlandés, finés, húngaro, hebreo, ruso).
- Soporte de tool calling, modo de razonamiento con etiquetas think y comportamiento de agente: no disponible en la información proporcionada para esta ficha.
- Capacidad de audio: no disponible.

## Casos de uso

- Evaluación de cuantización en pipelines de investigación: el contenedor sirve como referencia para medir la degradación de un esquema w4nl+int8+FP8 frente al BF16 con las métricas KL y top-1 ya publicadas, útil para calibrar recetas propias de cuantización.
- Sustitución de checkpoints BF16 en despliegues con el plugin `qwen4exp_fp8`: al mantener la torre de visión en bf16 y cuantizar solo el tronco, permite servir el modelo en un único archivo de 39,2 GiB con la misma interfaz que Flash-Next.
- Procesamiento de corpus técnicos y científicos: los resultados por fuente muestran top-1 superior al 95 % en `stackv2-edu`, `the-stack-smol-xl`, `arxiv` y `pubmed`, adecuado para tareas de resumen o extracción sobre documentación técnica y literatura biomédica.
- Análisis de documentos jurídicos y libros largos: las fuentes `caselaw`, `gutenberg`, `pg19` y `doab` mantienen ratios de perplejidad entre 0,996 y 1,000, lo que respalda su uso en tareas de comprensión de textos extensos.
- Evaluación comparativa de cuantizaciones: la tabla por fuente y por idioma permite identificar en qué dominios la cuantización introduce más deriva (por ejemplo, ruso con top-1 del 85,5 % o chino con 84,3 %) y decidir si el contenedor es apto para aplicaciones multilingües concretas.
- Integración en entornos de decodificación especulativa: la inclusión de la cabeza MTP permite aprovechar decodificación especulativa en el servidor `qwen4exp_fp8` para reducir latencia en generación autoregresiva.
- Prototipado de asistentes con entrada de imagen: al conservar la torre de visión en bf16, el contenedor puede usarse en tareas de pregunta-respuesta sobre imagen sin reentrenar ni reconvertir el modelo.

## Benchmarks y rendimiento

La model card publica métricas de fidelidad de la cuantización frente al contenedor BF16, no benchmarks de tareas estándar (MMLU, HumanEval, GSM8K). Se midieron 462 documentos de texto plano con 721.329 posiciones puntuadas, en modo teacher-forced, sobre diez categorías de texto y con filas de referencia `top-512 + tail`.

| Contenedor | KL media | KL mediana | KL p99 | top-1 | PPL cand / ref |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Radiance-W4NL64-I8-GPTQ | 0,0319 | 0,0085 | 0,370 | 93,1 % | 5,766 / 5,768 = 1,000 |

Extremos por fuente (peor y mejor caso):

| Fuente | Posiciones | KL media | KL mediana | p99 | top-1 | Ratio PPL |
|---|---|---|---|---|---|---|
| stackv2-edu | 74.016 | 0,0113 | 0,0007 | 0,148 | 97,4 % | 1,000 |
| the-stack-smol-xl | 38.449 | 0,0147 | 0,0004 | 0,228 | 97,0 % | 1,000 |
| arxiv | 24.708 | 0,0179 | 0,0030 | 0,248 | 95,8 % | 1,001 |
| fineweb-edu | 113.344 | 0,0335 | 0,0129 | 0,339 | 92,0 % | 1,000 |
| wikimedia | 43.130 | 0,0434 | 0,0148 | 0,494 | 91,2 % | 1,000 |
| fineweb2-hq/spa_Latn | 3.872 | 0,0476 | 0,0154 | 0,572 | 91,1 % | 1,000 |
| fineweb2-hq/cmn_Hani | 1.665 | 0,0714 | 0,0334 | 0,572 | 84,3 % | 1,001 |
| fineweb2-hq/rus_Cyrl | 6.654 | 0,0972 | 0,0353 | 0,940 | 85,5 % | 1,014 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo de pesos ocupa 39,2 GiB; con overhead de activaciones y caché KV, se necesita una GPU con al menos 48 GB de VRAM para cargar el contenedor completo en memoria. No se ha publicado una estimación oficial de VRAM.
- GPU recomendadas: A100 80 GB, H100 80 GB, H200, o GPUs de 48 GB como RTX 6000 Ada o L40S. No hay datos publicados sobre rendimiento en GPUs de consumo.
- GPU de consumo: no se ha confirmado compatibilidad con GPUs de 24 GB (RTX 4090, RTX 3090) sin offload a CPU; el tamaño del contenedor lo hace inviable en memoria unificada de 24 GB.
- Opciones de despliegue: exclusivamente el servidor `qwen4exp_fp8` con el plugin de Radiance. No hay soporte anunciado para llama.cpp, vLLM, Ollama, TGI ni otros runners estándar, ya que el formato `.rad` es propietario.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Radiance-W4NL64-I8-GPTQ | 35B totales / 3B activos | no disponible | Radiance `.rad` (39,2 GiB) | qwen-license | Hugging Face, requiere plugin `qwen4exp_fp8` |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | no disponible | safetensors | qwen-license | Hugging Face, runners estándar |
| Qwen3.8-Flash-Next | no disponible | no disponible | Radiance | no disponible | Referencia de arquitectura citada en la model card |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento en MMLU, HumanEval o GSM8K frente a alternativas de la misma categoría. La única comparación cuantitativa disponible es la fidelidad frente al BF16 del propio modelo base.

## Limitaciones y advertencias

- Formato propietario: el contenedor `.rad` solo se sirve con el plugin `qwen4exp_fp8`; no es compatible con llama.cpp, vLLM, TGI, Ollama ni transformers estándar sin conversión previa.
- Deriva de cuantización desigual por idioma: las fuentes en ruso (top-1 85,5 %), chino (84,3 %), tailandés (87,9 %) y japonés (88,4 %) muestran mayor degradación que las fuentes en inglés o código (97 % o más). Para aplicaciones multilingües en esos idiomas conviene validar con datos propios.
- La KL media global de 0,0319 y el p99 de 0,370 indican que, aunque la mediana es baja (0,0085), existe una cola de posiciones con divergencia notable respecto al BF16.
- Licencia `qwen-license` (etiquetada como "other"): las condiciones de uso comercial no están detalladas en la información proporcionada; es necesario consultar el texto completo de la licencia antes de desplegar en producción.
- Riesgo de alucinación: no se han publicado evaluaciones de alucinación ni de seguridad para este contenedor.
- Sesgos conocidos: no disponibles.
- Longitud de contexto: no disponible; la evaluación incluye fuentes de tipo `-long`, pero no se declara la ventana máxima soportada.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la receta indica que el paso completo de GPTQ con descenso por coordenadas y calibración se aplica después de servir el modelo, por lo que este contenedor corresponde a una pasada previa (v2) y no a la versión calibrada final.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zjardyn/Qwen4-35B-A3B-Radiance-W4NL64-I8-GPTQ
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Receta de conversión citada en la model card: `/rec/qwen4moe35b-w4nl64-i8-gptq-v2.recipe` (ruta interna del árbol de Radiance, sin URL pública disponible)
- Referencia de arquitectura: Qwen3.8-Flash-Next (sin URL pública disponible en la información proporcionada)
