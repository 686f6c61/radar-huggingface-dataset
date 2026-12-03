# Serveurperso/Olala-v1.0-mini-7A1B-GGUF

## Resumen

Olala-v1.0-mini-7A1B es el primer modelo de lenguaje abierto publicado por OVHcloud, un modelo híbrido de 6.773.124.288 parámetros totales (aproximadamente 6,8 mil millones) con unos 1.000 millones de parámetros activos por token, arquitectura de mezcla de expertos (MoE) y una ventana de contexto de 32K tokens. Este repositorio concreto, publicado por el usuario Serveurperso, contiene las cuantizaciones GGUF del modelo base para su uso con llama.cpp, e incluye el soporte de la nueva arquitectura `olala` añadido al conversor de ggml-org.

El interés del modelo reside en su diseño: en lugar de proponer una capa nueva, OVH combina en un modelo pequeño varias ideas recientes ya validadas en otros modelos, como Mamba-3, atención diferencial, atención de producto tensorial, un MoE latente con 256 expertos (6 activos por token) y un flujo residual geodésico sobre esfera. El resultado es un modelo con solo 7 de sus 36 capas provistas de caché KV, lo que reduce drásticamente el coste de memoria en contextos largos.

La relevancia de esta ficha es doble: por un lado, documenta las cuantizaciones disponibles y su calidad medida con divergencia KL frente al modelo BF16; por otro, describe los problemas técnicos encontrados en llama.cpp (valores de activación gigantes que provocaban NaN en las primeras cuantizaciones) y cómo se resolvieron. El modelo está pensado para generación de texto conversacional y razonamiento con canales internos (analysis, tools, final).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-3 + atención diferencial + MoE latente (36 bloques: 29 capas Mamba-3 y 7 capas de atención) |
| Parámetros totales | 6.773.124.288 (6,8B) |
| Parámetros activos | Aproximadamente 1.000 millones por token (6 expertos activos de 256, más un experto compartido) |
| Longitud de contexto | 32K tokens |
| Tipos de cuantización | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo emplea una pila híbrida en la que cuatro capas Mamba-3 se intercalan con una capa de atención (29 capas Mamba-3 + 7 de atención). Las capas Mamba-3 usan actualizaciones con valores complejos y múltiples entradas y salidas por cabeza (rango 4), sin convolución corta. Las capas de atención combinan atención diferencial (dos mapas softmax restados para cancelar la atención sobre contexto irrelevante) y atención de producto tensorial (queries, keys y values construidos como productos de bajo rango, rango 4), lo que reduce el tamaño de la caché KV. Solo 7 de las 36 capas tienen caché KV.

La mezcla de expertos es latente: los expertos enrutados operan en un espacio latente de 384 dimensiones en lugar del estado oculto de 1536, lo que permite tener 256 expertos con 6 activos por token más un experto compartido a ancho completo. Los expertos usan activación ReLU al cuadrado. El enrutador es sigmoide con un sesgo por experto para equilibrar la carga sin pérdida auxiliar, siguiendo el enfoque de DeepSeek-V3. El flujo residual es geodésico: cada bloque rota el estado residual sobre una esfera en lugar de sumarle su salida, según la propuesta nGPT.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en la información proporcionada. El autor de la cuantización documenta que el modelo "piensa en canales" (analysis, tools, final) y que llama.cpp todavía no tiene un parser dedicado, por lo que las marcas de canal aparecen en la salida en bruto.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de contexto de 32K tokens.
- Razonamiento en modo "thinking" mediante canales internos (analysis, tools, final); el modelo separa el análisis del resultado final.
- Soporte de tool calling mediante el canal `tools`, aunque requiere un parser externo porque llama.cpp no lo interpreta de forma nativa.
- Razonamiento multi-paso y uso como agente, gracias a la separación de canales y al contexto largo.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documentan capacidades de visión, audio ni otras modalidades.

## Casos de uso

- Asistente conversacional de atención al cliente: el modelo gestiona diálogos multi-turno con hasta 32K tokens de contexto, y su bajo número de capas con caché KV (7 de 36) mantiene el consumo de memoria estable en conversaciones largas.
- Razonamiento con trazas auditables: el canal `analysis` permite separar el razonamiento interno de la respuesta final, útil en entornos donde se requiere revisar el proceso de decisión.
- Agentes con tool calling: el canal `tools` permite estructurar llamadas a funciones, integrándolo en orquestadores propios que parseen las marcas de canal.
- Generación de código asistida en pipelines de CI/CD: el modelo puede integrarse vía llama-server con `--jinja` para tareas de revisión, generación de parches o explicación de errores, siempre que se gestione el parseo de canales.
- Despliegue en hardware de gama media: con cuantización Q4_K_M (4,67 GB) cabe en GPUs de consumo, lo que permite prototipado local y entornos de desarrollo sin GPU de datacenter.
- Procesamiento de documentos largos: la ventana de 32K y la arquitectura híbrida permiten resumir o extraer información de documentos extensos con menor coste de memoria que un transformer denso equivalente.
- Investigación en arquitecturas híbridas: sirve como banco de pruebas para estudiar el comportamiento de Mamba-3, atención diferencial y MoE latente en un modelo pequeño y abierto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor de la cuantización sí publica métricas de calidad de cuantización (divergencia KL frente a BF16) y de rendimiento en inferencia:

| Fichero | Tamaño | KLD media | KLD mediana | KLD 90% | KLD 99% | Mismo token top |
|---|---|---|---|---|---|---|
| BF16 | 13,59 GB | referencia | | | | |
| Q8_0 | 7,27 GB | 0,0032 | 0,0008 | 0,0056 | 0,0332 | 98,1% |
| Q6_K | 6,30 GB | 0,0085 | 0,0031 | 0,0178 | 0,0758 | 96,5% |
| Q5_K_M | 5,13 GB | 0,0218 | 0,0085 | 0,0478 | 0,2087 | 94,4% |
| Q4_K_M | 4,67 GB | 0,0632 | 0,0279 | 0,1440 | 0,4941 | 90,6% |

Las métricas KL se calcularon sobre la documentación de llama.cpp (230 KB, `-c 4096`, 12 fragmentos). En una RTX PRO 6000, todas las cuantizaciones generan entre 123 y 127 tokens por segundo y procesan unos 5.000 tokens de prompt por segundo.

## Requisitos de hardware

- VRAM estimada: BF16 requiere unos 14 GB; Q8_0 unos 7,5 GB; Q6_K unos 6,5 GB; Q5_K_M unos 5,3 GB; Q4_K_M unos 4,9 GB (sin contar la caché KV, que es reducida por las 7 capas de atención).
- GPU recomendadas: RTX PRO 6000 (medición oficial), A100, H100 para despliegues de producción; RTX 4090, RTX 4080 o similares para Q4_K_M y Q5_K_M.
- Cabe en GPU de consumo: sí, con Q4_K_M y Q5_K_M en GPUs de 8 GB o más; Q6_K y Q8_0 requieren 8-12 GB.
- Opciones de despliegue: llama.cpp (llama-server, llama-cli), y por tanto integrable en Ollama y otros frontends basados en llama.cpp. No se documenta soporte en vLLM ni TGI en la información disponible.
- Latencia y throughput: 123-127 tokens/s de generación y ~5.000 tokens/s de procesamiento de prompt en RTX PRO 6000, según el autor de la cuantización.

## Comparativa con modelos similares

No se dispone de datos de benchmarks que permitan una comparación rigurosa con modelos de la misma categoría. A modo de referencia estructural, se compara con alternativas de tamaño y filosofía similares:

| Modelo | Parámetros totales | Activos | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| Olala-v1.0-mini-7A1B | 6,8B | ~1B | 32K | Apache 2.0 | Híbrido Mamba-3 + atención diferencial + MoE latente |
| Jamba (referencia de layout) | no disponible | no disponible | no disponible | no disponible | Híbrido Mamba/atención citado como inspiración |
| Nemotron-H / Nemotron 3 (referencia) | no disponible | no disponible | no disponible | no disponible | Híbrido Mamba/atención y MoE latente citados como inspiración |
| DeepSeek-V3 (referencia de enrutador) | no disponible | no disponible | no disponible | no disponible | Enrutador sigmoide con sesgo por experto |

No se han publicado comparaciones de rendimiento con modelos de la misma categoría en la información disponible.

## Limitaciones y advertencias

- El modelo piensa en canales (analysis, tools, final) y llama.cpp no tiene parser dedicado: las marcas de canal aparecen en la salida en bruto, lo que exige post-procesado para uso en producción.
- Las primeras cuantizaciones producían NaN tras unos pocos tokens debido a valores gigantes en capas concretas (la entrada de `ssm_out` alcanza 3e17 en las capas 1 y 7, y los expertos enrutados de las capas 0, 1, 3, 5 y 19 están muy por encima del resto); las cuantizaciones publicadas incorporan la corrección, pero conviene validar cualquier cuantización propia.
- No se dispone de información sobre sesgos conocidos, riesgo de alucinación ni evaluación de seguridad del modelo.
- Idiomas soportados no disponibles: no se puede garantizar un rendimiento adecuado en castellano sin evaluación previa.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base OVHaiLLM/Olala-v1.0-mini-7A1B por si añade restricciones adicionales.
- El repositorio ocupa 73,9 GB, por lo que la descarga completa no es trivial; conviene descargar solo el fichero de cuantización necesario.
- No hay datos publicados de benchmarks estándar (MMLU, HumanEval, GSM8K), por lo que la evaluación de capacidades debe hacerse de forma empírica.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Serveurperso/Olala-v1.0-mini-7A1B-GGUF
- Modelo base: https://huggingface.co/OVHaiLLM/Olala-v1.0-mini-7A1B
- Pull request de llama.cpp con la arquitectura `olala`: https://github.com/ggml-org/llama.cpp/pull/33432
- Datos de KLD: https://huggingface.co/Serveurperso/Olala-v1.0-mini-7A1B-GGUF/tree/main/kld_data
- Script de gráficas: https://huggingface.co/Serveurperso/Olala-v1.0-mini-7A1B-GGUF/blob/main/assets/make_charts.py
- Paper Mamba-3: https://arxiv.org/abs/2603.15569
- Paper Differential Transformer: https://arxiv.org/abs/2410.05258
- Paper Tensor Product Attention: https://arxiv.org/abs/2501.06425
- Paper LatentMoE: https://arxiv.org/abs/2601.18089
- Paper Primer (ReLU al cuadrado): https://arxiv.org/abs/2109.08668
- Paper DeepSeek-V3 (enrutador sigmoide): https://arxiv.org/abs/2412.19437
- Paper nGPT (residual geodésico): https://arxiv.org/abs/2410.01131
