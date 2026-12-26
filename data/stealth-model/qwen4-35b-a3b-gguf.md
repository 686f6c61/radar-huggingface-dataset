# stealth-model/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es el primer modelo de la familia Qwen 4 publicado con pesos abiertos, en una arquitectura de mezcla de expertos (MoE) en la que solo 3.000 millones de parámetros están activos por token sobre un total de unos 35.000 millones. Ese diseño permite mantener la mayor parte del modelo en memoria del sistema y obtener una velocidad de inferencia propia de un modelo de 3B, algo clave para equipos de consumo o nodos modestos. El autor del repositorio es stealth-model (Stealth Models), que distribuye cuantizaciones GGUF del modelo base Qwen/Qwen4-35B-A3B de Alibaba.

El modelo admite entradas de texto, imagen y vídeo, y una ventana de contexto de hasta 1 millón de tokens. Además, incorpora un modo de razonamiento configurable, de modo que el usuario decide el esfuerzo de cómputo dedicado a la cadena de pensamiento. El repositorio ofrece cinco cuantizaciones (tamaños Q8_K_XL a IQ3_XXS), un proyector multimodal mmproj-F16 y cabezales MTP en todos los ficheros, con configuraciones listas para llama.cpp.

La relevancia inmediata del repositorio es práctica: 34.193 descargas y una tabla de compatibilidad por memoria que cubre desde Macs de 24 GB hasta GPUs de 48 GB, pasando por GPUs de consumo (RTX 3090, 4090, 5090, RX 7900 XTX) y plataformas como Strix Halo o DGX Spark. La licencia Apache 2.0 facilita el uso comercial sin las restricciones habituales de modelos cerrados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer, con proyector multimodal de imagen y vídeo |
| Parámetros totales | 35.000 millones aprox. en el modelo nominal; 56.376.690.560 en los metadatos del Hub (incluye pesos totales del repositorio) |
| Parámetros activos | 3.000 millones por token |
| Longitud de contexto | Hasta 1.000.000 de tokens |
| Tipos de cuantización | Q8_K_XL, Q5_K_XL, Q4_K_XL, IQ4_XS, IQ3_XXS (GGUF) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), más proyector mmproj-F16.gguf |

## Arquitectura y entrenamiento

Qwen4-35B-A3B se construye sobre un transformer MoE de 35.000 millones de parámetros totales con 3.000 millones activos por token. El enrutado selectivo reduce el coste por token a la categoría de un 3B dense mientras el resto de expertos residen en memoria. La cuantización repartida en stealth-model conserva además dos componentes singulares: un cabezal MTP (multi-token prediction) embebido en cada fichero GGUF y una tabla de n-gramas que acompaña al modelo (11,5 GB en cuantizaciones 4-bit, 21,8 GB en Q8_K_XL) que llama.cpp consulta por mmap desde SSD sin cargarla en VRAM. Esa tabla, combinada con la decodificación especulativa del MTP, es lo que explica en parte las velocidades reportadas para un modelo de este tamaño.

El repo no detalla composición del dataset de entrenamiento, número de tokens vistos ni procesos de RLHF o DPO, y esos datos son "no disponible". Sí aporta métricas de fidelidad de la cuantización frente a BF16 medidas con KL divergence sobre 11 conjuntos de texto: IQ3_XXS 0,076, IQ4_XS 0,053, Q4_K_XL 0,038, Q5_K_XL 0,028 y Q8_K_XL 0,017. El proyector multimodal mmproj-F16 (0,90 GB) se suministra aparte y habilita entradas de imagen y vídeo.

## Capacidades

- Generación de texto y razonamiento multi-paso con esfuerzo de pensamiento configurable (modo de "thinking" opcional, con etiquetas think).
- Comprensión de imágenes y vídeo mediante el proyector mmproj-F16.
- Capacidad de contexto de hasta 1 millón de tokens para documentos largos, codebases o conversaciones extensas.
- Decodificación especulativa apoyada en el cabezal MTP presente en los ficheros GGUF.
- Soporte de chat conversacional vía plantilla Jinja (`--jinja` en llama-server).
- Idiomas soportados: no disponible.
- Soporte de tool calling: no documentado explícitamente en la información disponible.
- Capacidad de agentes: no documentada explícitamente; el modelo puede usarse en pipelines de razonamiento multi-paso, pero sin confirmación del autor sobre function calling.

## Casos de uso

- Asistentes sobre documentos muy largos: con hasta 1 millón de tokens de ventana, el modelo puede resumir o consultar manuales técnicos completos, expedientes o repositorios sin trocear en exceso. El coste por token sigue siendo el de un 3B activo.
- Análisis de capturas y vídeo en local: el proyector mmproj-F16 permite describir frames, extraer texto de imágenes o resumir clips desde una GPU de consumo, con la privacidad de no salir del equipo.
- Copilotos de código de bajo coste: la combinación de MoE con cuantización IQ4_XS (~20,5 GB en memoria) cabe en una RTX 4090 o 3090 y puede atender autocompletado o revisión de código sin servidor dedicado.
- Despliegue en Mac y mini-PC de gama alta: las configuraciones documentadas para Mac de 24 GB (IQ3_XXS), 36 GB (IQ4_XS) y 64 GB (Q8_K_XL), Strix Halo y DGX Spark cubren entornos de desarrollo donde no se dispone de GPU dedicada.
- Razonamiento con presupuesto variable: el modo de pensamiento configurable hace viable usar el modelo en dos perfiles, uno rápido para respuestas y otro más pausado para tareas complejas, sin cambiar de checkpoint.
- Chat conversacional multilingüe o asistencia técnica: aunque la lista de idiomas no está publicada, la plantilla de chat y el contexto largo sirven para atención al cliente con historiales largos y adjuntos de imagen.

## Benchmarks y rendimiento

El repo no publica tablas de benchmarks tipo MMLU, HumanEval o GSM8K. Los únicos datos numéricos son las métricas de KL divergence de la cuantización frente a BF16:

| Cuantización | KL divergence (mean, 11 sets de texto) | Tamaño en memoria | Descarga |
|---|---|---|---|
| Q8_K_XL | 0,017 | 40,5 GB | 62,3 GB |
| Q5_K_XL | 0,028 | 27,8 GB | 43,2 GB |
| Q4_K_XL | 0,038 | 24,7 GB | 36,2 GB |
| IQ4_XS | 0,053 | 20,5 GB | 32,0 GB |
| IQ3_XXS | 0,076 | 17,2 GB | 28,7 GB |

Como referencia de lo que se pierde por debajo de IQ3_XXS, el autor cita Q2_K_XL con 0,096 e IQ1_S con 0,301. Fuera de esto, "no se han publicado resultados de benchmarks en la información disponible" para MMLU, HumanEval, GSM8K ni comparaciones con modelos similares.

## Requisitos de hardware

- VRAM estimada según cuantización: 17,2 GB (IQ3_XXS) a 40,5 GB (Q8_K_XL) de pesos residentes, más ~0,90 GB del proyector multimodal y ~3 GB libres recomendados por el autor para llama.cpp.
- GPU de consumo: IQ4_XS (20,5 GB en memoria) cabe entera en RTX 3090, 4090 y RX 7900 XTX de 24 GB; Q5_K_XL (27,8 GB) cabe en RTX 5090 de 32 GB.
- GPU profesional: Q8_K_XL (40,5 GB) requiere 48 GB o más de VRAM (A6000, A100 40/80 GB, H100).
- Configuraciones híbridas: Q4_K_XL con GPU de 8 a 16 GB y 32 GB de RAM, con `--n-cpu-moe` de 23 a 40 según memoria y contexto (hasta 256k; en 8 GB de GPU con 256k no se carga el proyector de visión).
- Equipos Apple Silicon y plataformas unificadas: Mac de 24 GB con IQ3_XXS, Mac de 32-36 GB con IQ4_XS, Mac de 48 GB con Q5_K_XL, Mac de 64 GB, Strix Halo y DGX Spark con Q8_K_XL.
- Opciones de despliegue: llama.cpp (build posterior al 3 de diciembre de 2026, PR #33626) es el soporte oficial documentado; el modelo declara `endpoints_compatible`, por lo que debería integrarse con backends que consuman GGUF.
- Ajustes recomendados por el autor: KV cache q8_0 (`-ctk q8_0 -ctv q8_0`), `-fa on`, `--temp 1.0 --top-p 0.95 --top-k 20 --min-p 0`, `-ngl all` y carga por mmap con `--lazy-mode on`.
- Latencia y throughput: no disponibles como cifras concretas; el autor solo afirma ganancia derivada del MTP y de la tabla de n-gramas en SSD.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (este repo, GGUF) | 35B totales / 3B activos | Hasta 1M | Apache 2.0 | Hugging Face, llama.cpp | KL divergence reportada por cuantización |
| Qwen/Qwen4-35B-A3B (base BF16) | 35B / 3B activos | Hasta 1M | Apache 2.0 | Hugging Face | Referencia de cuantización |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF | 35B / 3B activos | Hasta 1M | Apache 2.0 (heredada del base) | Hugging Face | IQ3_XXS citado en la model card |
| Otros modelos de la familia Qwen 4 (27B, Flash, Plus) | No disponible | No disponible | No disponible | Anunciados como no publicados aún | No disponible |

No se han encontrado en la información proporcionada otros modelos del mismo tamaño y licencia con los que comparar directamente; la comparación con alternativas de gama MoE (Mixtral, DeepSeek o similares) no es posible sin inventar datos.

## Limitaciones y advertencias

- Idiomas: la lista de idiomas soportados no está publicada; no se puede garantizar calidad homogénea fuera de los idiomas entrenados.
- Alucinación: no hay datos publicados de evaluación de factibilidad; el modo de razonamiento configurable puede mitigar pero no elimina el riesgo.
- Cuantización y visión: el autor advierte que en cuantizaciones 4-bit y 3-bit el detalle visual se degrada aunque el razonamiento se mantiene; para tareas de imagen finas conviene Q8_K_XL o Q5_K_XL.
- Contexto largo: a 256k con GPUs de 8 GB el proyector de visión no cabe y hay que omitirlo, lo que desactiva la entrada multimodal en esa configuración.
- Licencia: Apache 2.0 permite uso comercial sin restricciones adicionales; sin embargo, el repo depende del modelo base Qwen4-35B-A3B y conviene verificar que la licencia del base no imponga cláusulas extras (la información proporcionada no las menciona).
- Dependencia de llama.cpp: para Qwen4 hay que usar un build posterior al 3 de diciembre de 2026; versiones anteriores pueden no cargar el modelo.
- Tabla de n-gramas: ocupa 11,5 GB (21,8 GB en Q8_K_XL) y, si se elimina del repositorio local, se pierde la ganancia de decodificación especulativa que documenta el autor.
- Uso en producción: las configuraciones recomendadas de llama-server están pensadas para chat interactivo; no hay benchmarks publicados de throughput en servidor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/stealth-model/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización de referencia de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Web del autor (Stealth Models): https://stealthmodels.com
- Página del autor sobre cuantizaciones: https://stealthmodels.com/quantized/qwen4-35b-a3b
- Benchmarks StealthMark: https://stealthmark.ai/
- PR de llama.cpp para Qwen 4: https://github.com/ggml-org/llama.cpp/pull/33626
