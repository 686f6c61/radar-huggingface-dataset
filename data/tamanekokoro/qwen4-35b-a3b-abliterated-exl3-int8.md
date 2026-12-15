# tamanekokoro/Qwen4-35B-A3B-abliterated-EXL3-INT8

## Resumen

`tamanekokoro/Qwen4-35B-A3B-abliterated-EXL3-INT8` es una cuantización EXL3-INT8 a 4 bits por peso (4,01 bpw efectivos) del modelo `orcarouter/Qwen4-35B-A3B-abliterated`, una variante "abliterated" (sin rechazo de contenido) del Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de 35.000 millones de parámetros totales y unos 3.000 millones activos por token. La cuantización la realiza el usuario `tamanekokoro` con la herramienta `kusuriya-labs/shelf`, orientada a GPUs AMD ROCm, y se publica bajo licencia Apache-2.0.

El modelo **no es autónomo**: solo contiene los pesos del cuerpo ("body weights") y requiere emparejarse con una rama de tablas PLE / N-gram (`ple-ngram4`, `ple-ngram6` o `ple-ngram8`) del repositorio oficial `kusuriya-labs/Qwen4-35B-A3B-EXL3-INT8`. Además, el pipeline declarado es `image-text-to-text`, lo que indica capacidades multimodales de visión, aunque el autor no ha verificado ese aspecto en la cuantización.

Su relevancia es práctica: reduce el peso de los shards del cuerpo a 18,25 GiB en tres ficheros `safetensors` en formato `int8_w32`, permitiendo ejecutar un MoE de 35B en configuraciones de dos GPUs de 16 GB (por ejemplo, 2× Radeon RX 9060 XT) con tensor parallelism 2, algo inviable con los pesos en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con capas Hybrid-HC en capas 20-39, tablas PLE / N-gram y MTP (multi-token prediction) |
| Parametros totales | 35B (según nomenclatura del modelo base; recuento no verificado) |
| Parametros activos | A3B (aproximadamente 3B activos por token, según nomenclatura) |
| Longitud de contexto | Hasta 32.768 tokens en la configuración de ejemplo de `shelf-server` (`--max-seq-len 32768`) |
| Tipos de cuantizacion | EXL3-INT8 a 4,01 bpw; `self_attn` y `shared_expert` con suelo de 5 bits; `embed_tokens` y Hybrid-HC en `int8_w32`; `head_bits=6`, `vision_bits=6`, `mtp_bits=4` |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors EXL3-INT8 (`*int8_w32.safetensors`, 3 shards, 18,25 GiB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de la familia Qwen4 con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos, etiquetado como `qwen4_moe`. Incluye capas denominadas Hybrid-HC en las capas 20 a 39 (con mixer), tablas de embedding PLE / N-gram de gran tamaño (los shards 1 a 11 del modelo original suman 39,17 GiB, unos 20B parámetros de tablas) y un módulo MTP para decodificación especulativa. La variante "abliterated" proviene del modelo `orcarouter/Qwen4-35B-A3B-abliterated`, que aplica una modificación de pesos para eliminar el comportamiento de rechazo; el autor no documenta el método exacto de abliteración.

La cuantización se realizó con `shelf_quantize.py convert --backend cuda --devices auto --bpw 4.0 --seed 0 --low-disk` sobre la revisión `e21b34a6b62ace7287f2473efb86c395f5bc1823` del modelo base, con calibración incluida de 250 filas × 2048 columnas. Se validaron 31.923 tensores EXL3 con `mul1 = 0x00DCD12D` (exl3 v1.5.0). Como los shards de tablas PLE / N-gram son idénticos byte a byte a los del Qwen4-35B-A3B original, se reutilizan las tablas ya publicadas sin recuantizar.

## Capacidades

- Generación de texto y razonamiento multi-paso (los ejemplos de la model card muestran razonamiento previo a la respuesta).
- Generación de código: validado con un prompt de Python en inglés.
- Capacidades multimodales de visión declaradas por el pipeline `image-text-to-text`, aunque no verificadas en esta cuantización.
- Decodificación especulativa mediante MTP (`--mtp --mtp-drafts 2`) y tablas N-gram (`--ngram`).
- Caché de prefijos y KV cache cuantizada (`rotg4:k4v4`).
- Soporte multilingüe: la model card muestra un ejemplo de QA factual en japonés, pero no hay lista oficial de idiomas.
- Tool calling y function calling: no documentado explícitamente en la información disponible.
- Comportamiento "abliterated": reducción del rechazo, orientado a usos sin restricciones de contenido.

## Casos de uso

- **Despliegue en hardware AMD de consumo**: con dos GPUs de 16 GB (por ejemplo, 2× Radeon RX 9060 XT con ROCm, `gfx1200`) y TP=2, el cuerpo cuantizado ocupa 8,82 GiB por GPU, permitiendo servir el modelo en un equipo de escritorio o estación de trabajo.
- **Asistente de programación en local**: los 162,1 tok/s de decodificación medidos en un prompt de Python en inglés lo hacen viable para autocompletado y generación de código interactiva en entornos sin conexión.
- **Razonamiento y QA factual multilingüe**: el ejemplo en japonés (121,3 tok/s en 220 tokens con razonamiento y respuesta) demuestra uso para consultas factuales con cadena de pensamiento.
- **Investigación en seguridad y alineación**: la variante abliterated permite estudiar el comportamiento de modelos sin mecanismos de rechazo, útil para análisis de robustez y jailbreak en laboratorio.
- **Evaluación de cuantizaciones EXL3**: sirve como referencia para comparar calidad y velocidad de EXL3-INT8 a 4 bpw frente a BF16 u otras cuantizaciones en pipelines de investigación.
- **Procesamiento de documentos con contexto largo**: la ventana de 32.768 tokens permite resumir o extraer información de documentos extensos en una sola pasada.
- **Prototipado de agentes con decodificación especulativa**: las opciones MTP y N-gram de Shelf reducen la latencia en tareas de razonamiento iterativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no se ejecutó KLD frente a BF16, ni perplejidad, ni suites estándar de razonamiento o código sobre este checkpoint cuantizado.

Los únicos datos de rendimiento son pruebas de humo en vivo con Shelf (2× Radeon RX 9060 XT 16 GB, TP=2, `ple-ngram4`, KV `rotg4:k4v4`, MTP K=2, `--ngram`, sin vector de control):

| Prueba | Tokens | Velocidad de decodificación |
|---|---|---|
| QA factual en japonés (razonamiento + respuesta) | 220 | 121,3 tok/s |
| Código Python en inglés (razonamiento + código) | 256 | 162,1 tok/s |
| Prompt de seguridad defensiva (cortado por `max_tokens`) | 256 | 142,0 tok/s |

Datos de arranque: `SHELF_SERVE_READY` en 10,0 s, 8,82 GiB de pesos por GPU (17,64 GiB totales) y 9,83 GiB de RAM del host para `ple-ngram4`.

## Requisitos de hardware

- **VRAM estimada**: 8,82 GiB de pesos por GPU con TP=2 (17,64 GiB totales); el KV cache y el resto de buffers añaden overhead adicional.
- **GPU recomendadas**: el autor validó 2× Radeon RX 9060 XT de 16 GB (ROCm, `gfx1200`). La cuantización se generó con backend CUDA, por lo que debería funcionar en GPUs NVIDIA, aunque no hay pruebas publicadas.
- **Consumer GPU**: sí, cabe en dos GPUs de 16 GB; no se documenta si cabe en una sola GPU de 24 GB (los pesos ocupan aproximadamente 18,25 GiB más overhead de runtime).
- **Opciones de despliegue**: `shelf-server` (runtime oficial de Shelf). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, dado el formato EXL3-INT8 propietario.
- **Latencia y throughput**: 121-162 tok/s de decodificación en single-request (`c=1`) con MTP activado; arranque en 10 s.
- **Requisito adicional**: necesita una rama PLE / N-gram (`ple-ngram4`, `ple-ngram6` o `ple-ngram8`) descargada en el mismo directorio; `ple-ngram4` requiere unos 9,83 GiB de RAM del host. No se admiten symlinks fuera del directorio del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| `tamanekokoro/Qwen4-35B-A3B-abliterated-EXL3-INT8` | 35B (3B activos) | 32.768 tokens | EXL3-INT8 4 bpw | Apache-2.0 | Requiere tablas PLE externas; solo Shelf |
| `orcarouter/Qwen4-35B-A3B-abliterated` | 35B (3B activos) | No disponible | BF16 safetensors | Apache-2.0 | Modelo base sin cuantizar; ~39 GiB de tablas PLE |
| `kusuriya-labs/Qwen4-35B-A3B-EXL3-INT8` | 35B (3B activos) | No disponible | EXL3-INT8 4 bpw | No disponible | Versión oficial de Shelf, sin abliterar; fuente de las tablas PLE |

La comparativa con modelos de otras familias (por ejemplo, otros MoE de 30-40B) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- **Dependencia de tablas externas**: el repositorio solo contiene los pesos del cuerpo; sin una rama PLE / N-gram de `kusuriya-labs/Qwen4-35B-A3B-EXL3-INT8` el modelo no puede inferir.
- **Runtime específico**: el formato EXL3-INT8 con `mul1 = 0x00DCD12D` (exl3 v1.5.0) está ligado a Shelf; no hay evidencia de compatibilidad con otros motores de inferencia.
- **Sin benchmarks de calidad**: no hay KLD, perplejidad ni resultados de MMLU, HumanEval o GSM8K; se desconoce la degradación frente a BF16.
- **Compatibilidad parcial verificada**: solo `ple-ngram4` se probó en ejecución; `ple-ngram6` y `ple-ngram8` se asumen compatibles por identidad byte a byte de los shards fuente, sin prueba en vivo.
- **Visión no verificada**: aunque el pipeline es `image-text-to-text` y existe `vision_bits=6`, el autor no probó entradas de imagen en esta cuantización.
- **Abliteración**: la eliminación del rechazo puede aumentar la probabilidad de respuestas dañinas o sesgadas; no se documenta el método ni su impacto en seguridad.
- **Sesgos y alucinación**: no hay evaluación publicada de sesgos ni tasas de alucinación; al ser un modelo abliterated y cuantizado, ambos riesgos deben asumirse presentes.
- **Idiomas**: la lista oficial de idiomas no está disponible; solo se confirma funcionamiento en inglés y japonés mediante pruebas de humo.
- **Licencia**: Apache-2.0 permite uso comercial, pero la modificación abliterated del modelo base no documenta si respeta todas las condiciones de la licencia original de Qwen4.
- **Repositorio sin tracción**: 0 descargas y 0 likes en el momento de la consulta; no hay comunidad que haya validado el checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/tamanekokoro/Qwen4-35B-A3B-abliterated-EXL3-INT8
- Modelo base: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- Repositorio oficial con tablas PLE: https://huggingface.co/kusuriya-labs/Qwen4-35B-A3B-EXL3-INT8
- Herramienta de cuantización Shelf: https://github.com/kusuriya-labs/shelf
