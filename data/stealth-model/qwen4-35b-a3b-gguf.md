# stealth-model/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es el primer modelo de la familia Qwen 4 de Alibaba con pesos abiertos, publicado bajo licencia Apache 2.0. Se trata de un transformer de mezcla de expertos (MoE) con 35.000 millones de parámetros totales de los que solo unos 3.000 millones se activan por token, lo que permite ejecutarlo en máquinas modestas manteniendo la mayor parte de los expertos en RAM del sistema. Soporta entrada de imagen y vídeo, ventana de contexto de hasta 1 millón de tokens y un modo de razonamiento configurable.

Esta ficha corresponde a la cuantización GGUF realizada por Stealth Models, que ofrece cinco tamaños (de IQ3_XXS a Q8_K_XL) con ajustes de llama.cpp documentados para cada perfil de hardware. La relevancia práctica es alta: un modelo MoE de 35B con contexto de 1M y capacidad multimodal ejecutable en GPUs de consumo de 8 a 24 GB gracias a la descarga parcial de expertos a RAM.

Los metadatos del Hub indican 56.376.690.560 parámetros en pesos completos, cifra que no coincide con la nomenclatura "35B" del nombre del modelo; no se dispone de aclaración oficial en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), 40 capas de expertos segun la model card |
| Parametros totales | 35B (nomenclatura del modelo); 56.376.690.560 segun metadatos de pesos del Hub |
| Parametros activos | ~3B por token |
| Longitud de contexto | Hasta 1.000.000 de tokens |
| Tipos de cuantizacion | IQ3_XXS, IQ4_XS, Q4_K_XL, Q5_K_XL, Q8_K_XL (GGUF, con imatrix) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector vision mmproj-F16.gguf |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con 40 capas de expertos, de las cuales solo una fracción pequeña se activa por token (aproximadamente 3B de 35B parámetros activos). Incorpora una cabeza MTP (multi-token prediction) presente en todos los ficheros GGUF, lo que habilita decodificación especulativa nativa. Dispone de un proyector multimodal separado (`mmproj-F16.gguf`, 0,90 GB) para entrada de imagen y vídeo.

La cuantización GGUF de Stealth Models se ha construido con imatrix y seleccionando cinco tamaños a partir de mediciones de divergencia KL media frente a BF16 sobre 11 conjuntos de texto: IQ3_XXS 0,076, IQ4_XS 0,053, Q4_K_XL 0,038, Q5_K_XL 0,028 y Q8_K_XL 0,017. Por debajo de IQ3_XXS la pérdida crece de forma marcada (Q2_K_XL 0,096, IQ1_S 0,301). No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO en la información proporcionada.

Cada cuantización incluye además una tabla n-gram de 11,5 GB (21,8 GB en Q8_K_XL) que llama.cpp lee bajo demanda desde SSD, sin consumo de VRAM. El modo de razonamiento se controla con el campo `reasoning_effort` (valores `low`, `high` por defecto, `xhigh`, `off`).

## Capacidades

- Generación de texto y razonamiento con nivel de esfuerzo configurable (`low`, `high`, `xhigh`, `off`).
- Comprensión de imagen y vídeo mediante el proyector multimodal mmproj-F16.
- Contexto largo de hasta 1 millón de tokens.
- Decodificación especulativa mediante cabeza MTP incluida en los GGUF.
- Ejecución híbrida GPU/RAM: descarga de capas de expertos a RAM del sistema con `--n-cpu-moe`.
- Soporte de plantillas de chat con `--jinja` en llama.cpp.
- Capacidades de código, matemáticas y tool calling: no confirmadas explícitamente en la información disponible.

## Casos de uso

- Asistente de documentos extensos: con 1M de tokens de contexto, el modelo puede procesar libros completos, expedientes o bases de código en una sola pasada sin fragmentación, útil para resumen y preguntas sobre corpus largos.
- Análisis de vídeo e imagen en local: el proyector mmproj permite describir, etiquetar y hacer preguntas sobre fotogramas de vídeo o imágenes en estaciones de trabajo sin enviar datos a la nube.
- Despliegue en GPU de consumo: con la cuantización IQ4_XS (20,5 GB en memoria) cabe en una RTX 3090, RTX 4090 o RX 7900 XTX de 24 GB, lo que permite inferencia privada de un MoE de 35B en hardware asequible.
- Servidor de desarrollo con llama-server: la configuración documentada (`-ngl all --n-cpu-moe 23` para 16 GB de GPU y 32 GB de RAM a 128k) sirve como base para prototipos de API compatibles con OpenAI en máquinas mixtas.
- Razonamiento con coste controlado: el campo `reasoning_effort` permite bajar a `low` u `off` en tareas simples para reducir latencia y tokens generados, y subir a `xhigh` en problemas complejos.
- Procesamiento por lotes en Mac Apple Silicon: las cuantizaciones IQ3_XXS (17,2 GB) e IQ4_XS (20,5 GB) encajan en Macs de 24 a 36 GB, adecuadas para pipelines de análisis documental o generación de código en local.
- Evaluación comparativa de cuantizaciones: los cinco tamaños con divergencia KL medida permiten estudiar el compromiso calidad/memoria en un MoE real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo incluye mediciones de divergencia KL media frente a BF16 por cuantización:

| Cuantizacion | KL media vs BF16 | Tamano en memoria | Descarga |
|---|---|---|---|
| IQ3_XXS | 0,076 | 17,2 GB | 28,7 GB |
| IQ4_XS | 0,053 | 20,5 GB | 32,0 GB |
| Q4_K_XL | 0,038 | 24,7 GB | 36,2 GB |
| Q5_K_XL | 0,028 | 27,8 GB | 43,2 GB |
| Q8_K_XL | 0,017 | 40,5 GB | 62,3 GB |
| Q2_K_XL (referencia) | 0,096 | no disponible | no disponible |
| IQ1_S (referencia) | 0,301 | no disponible | no disponible |

## Requisitos de hardware

- VRAM/RAM en memoria según cuantización: IQ3_XXS 17,2 GB; IQ4_XS 20,5 GB; Q4_K_XL 24,7 GB; Q5_K_XL 27,8 GB; Q8_K_XL 40,5 GB. A ello se suma el proyector mmproj-F16 (0,90 GB) y unos 3 GB de margen para buffers de llama.cpp.
- GPU recomendadas por perfil: RTX 3090, RTX 4090 o RX 7900 XTX (24 GB) con IQ4_XS; RTX 5090 (32 GB) con Q5_K_XL; 48 GB o más de VRAM con Q8_K_XL.
- Configuraciones híbridas GPU+RAM: 8 GB de GPU con 32 GB de RAM usa Q4_K_XL con `--n-cpu-moe 38` a 128k (20,2 GB de RAM para expertos); 16 GB de GPU y 32 GB de RAM usa `--n-cpu-moe 23` a 128k (11,4 GB de RAM).
- Apple Silicon: Mac de 24 GB con IQ3_XXS; 32-36 GB con IQ4_XS; 48 GB con Q5_K_XL; 64 GB o más con Q8_K_XL (también AMD Strix Halo y NVIDIA DGX Spark).
- Despliegue: llama.cpp (build posterior al 3 de diciembre de 2026, PR #33626), con `llama-server` y soporte de `--jinja`, `-fa on`, KV cache cuantizada `q8_0` y `--load-mode mmap --lazy-mode on`.
- Latencia y throughput: no disponibles. La model card indica que, cuando los expertos residen en RAM, la velocidad de la memoria del sistema es el factor dominante.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de Qwen4-35B-A3B ni de especificaciones verificadas de modelos comparables en la información proporcionada. La única referencia interna es la familia Qwen 4 mencionada en la model card (variantes Max, 27B, Flash y Plus anunciadas pero no publicadas con pesos abiertos), sin datos numéricos para comparar.

## Limitaciones y advertencias

- Los metadatos del Hub indican 56.376.690.560 parámetros de pesos completos, frente a los 35B del nombre del modelo; conviene verificar la arquitectura real antes de planificar recursos.
- No hay datos publicados de benchmarks (MMLU, HumanEval, GSM8K u otros), por lo que el rendimiento real en tareas concretas no está acreditado.
- Los idiomas soportados no están documentados en la información disponible.
- La cuantización IQ3_XXS es el mínimo recomendado por el autor; por debajo (Q2_K_XL, IQ1_S) la pérdida de calidad crece de forma acusada.
- El contexto de 256k requiere más RAM para expertos y, en configuraciones de 8 GB de GPU, prescindir del proyector de visión.
- El rendimiento en configuraciones híbridas depende críticamente de la velocidad de la RAM del sistema.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar los términos del modelo base Qwen/Qwen4-35B-A3B y las condiciones de uso de Alibaba.
- La cuantización GGUF exige una versión de llama.cpp posterior al 3 de diciembre de 2026; versiones anteriores no cargarán el modelo.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/stealth-model/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Sitio del cuantizador: https://stealthmodels.com
- PR de soporte en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/33626
