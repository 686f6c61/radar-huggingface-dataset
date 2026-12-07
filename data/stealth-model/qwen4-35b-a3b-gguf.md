# stealth-model/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es el primer modelo de la familia Qwen 4 con pesos abiertos, desarrollado por Alibaba. Se trata de un modelo de arquitectura Mixture of Experts (MoE) con 56.376 millones de parámetros totales, de los cuales solo unos 3.000 millones se activan por token, lo que permite ejecutarlo en hardware de consumo distribuyendo los expertos entre VRAM y RAM del sistema. El modelo acepta entradas de texto, imagen y vídeo, y admite una ventana de contexto de hasta 1 millón de tokens.

Esta ficha cubre la cuantización GGUF publicada por Stealth Models, que ofrece cinco archivos optimizados para llama.cpp con distintos compromisos entre calidad y requisitos de memoria, desde IQ3_XXS (28,7 GB) hasta Q8_K_XL (62,3 GB). Cada archivo incluye la cabeza de predicción multi-token (MTP) de Qwen y una tabla n-grama que llama.cpp lee bajo demanda desde el SSD, de modo que no consume VRAM.

La relevancia de esta publicación radica en que hace accesible un modelo MoE multimodal de 56B en GPUs consumer de 8 a 48 GB de VRAM, con configuraciones documentadas de `--n-cpu-moe` para cada combinación de GPU y RAM, y con soporte de razonamiento configurable (`reasoning_effort`) y decodificación especulativa mediante MTP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer multimodal (texto, imagen, vídeo) |
| Parametros totales | 56.376.690.560 (~56,4B) |
| Parametros activos | ~3B por token (40 capas de expertos) |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | IQ3_XXS, IQ4_XS, Q4_K_XL, Q5_K_XL, Q8_K_XL (GGUF); mmproj-F16 para visión |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), dividido en dos partes por archivo; proyector multimodal mmproj-F16.gguf |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture of Experts con 40 capas de expertos. Del total de 56,4B parámetros, solo aproximadamente 3B se activan por token, lo que reduce el coste computacional de inferencia de forma drástica frente a un modelo denso del mismo tamaño. Incorpora una cabeza de predicción multi-token (MTP) que habilita decodificación especulativa (`--spec-type draft-mtp`). El modelo es multimodal nativo: procesa texto, imágenes y vídeo mediante un proyector de visión separado (mmproj-F16, 0,90 GB). Dispone de un modo de razonamiento configurable con niveles `low`, `high` (por defecto), `xhigh` y `off`.

Los detalles sobre el número de tokens de entrenamiento, la composición del dataset y las etapas de alineación (RLHF/DPO) del modelo base no están disponibles en la información proporcionada. La cuantización GGUF de Stealth Models incluye una tabla n-grama (11,5 GB, o 21,8 GB en Q8_K_XL) que llama.cpp lee por filas bajo demanda desde el SSD, sin coste de VRAM. Las divergencias KL medias respecto a BF16 sobre 11 conjuntos de texto son: IQ3_XXS 0,076; IQ4_XS 0,053; Q4_K_XL 0,038; Q5_K_XL 0,028; Q8_K_XL 0,017.

## Capacidades

- Generación de texto y razonamiento con esfuerzo configurable (`reasoning_effort`: low, high, xhigh, off).
- Comprensión de imágenes y vídeo mediante el proyector multimodal mmproj-F16.
- Procesamiento de contexto largo de hasta 1M tokens.
- Decodificación especulativa mediante la cabeza MTP integrada en todos los archivos.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado explícitamente en la información disponible.
- Compatible con endpoints (`endpoints_compatible`) según los tags del repositorio.
- Integración con llama.cpp mediante plantilla Jinja (`--jinja`).

## Casos de uso

- **Inferencia local en GPU consumer**: un usuario con una RTX 4090 (24 GB) puede ejecutar IQ4_XS con todos los expertos en GPU (`--n-cpu-moe 0`), obteniendo un MoE de 56B con solo 20,5 GB en memoria y sin necesidad de RAM adicional para expertos.
- **Análisis de documentos largos**: con 1M tokens de contexto, el modelo puede procesar libros completos, bases de código extensas o expedientes legales en una sola pasada, manteniendo coherencia a lo largo de toda la ventana.
- **Descripción y análisis de vídeo**: gracias al proyector mmproj-F16, se puede usar para generar descripciones, resúmenes o responder preguntas sobre contenido audiovisual en pipelines de moderación o accesibilidad.
- **Razonamiento con coste controlado**: el parámetro `reasoning_effort` permite usar `low` u `off` para tareas de clasificación o extracción rápida, y `high` o `xhigh` para problemas matemáticos o de planificación, ajustando latencia y calidad por petición.
- **Despliegue en Mac Apple Silicon**: en un Mac de 36 GB, IQ4_XS corre íntegramente en GPU con `sudo sysctl iogpu.wired_limit_mb=20480` si es necesario, lo que permite desarrollo local sin GPU dedicada.
- **Servicio en DGX Spark o AMD Strix Halo**: con Q8_K_XL (40,5 GB en memoria) se obtiene la calidad más cercana a BF16 en hardware compacto de 64 GB o más, adecuado para prototipos en producción con llama-server.
- **Ajuste fino de prompts y evaluación**: la tabla de divergencia KL documentada por tamaño permite elegir conscientemente el compromiso calidad/memoria para experimentación reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato cuantitativo de rendimiento son las divergencias KL medias respecto a BF16 sobre 11 conjuntos de texto:

| Cuantizacion | Divergencia KL media (menor es mejor) |
|---|---|
| IQ3_XXS | 0,076 |
| IQ4_XS | 0,053 |
| Q4_K_XL | 0,038 |
| Q5_K_XL | 0,028 |
| Q8_K_XL | 0,017 |
| Q2_K_XL (referencia, no incluida) | 0,096 |
| IQ1_S (referencia, no incluida) | 0,301 |

## Requisitos de hardware

- **VRAM estimada (solo pesos del modelo en memoria)**: IQ3_XXS 17,2 GB; IQ4_XS 20,5 GB; Q4_K_XL 24,7 GB; Q5_K_XL 27,8 GB; Q8_K_XL 40,5 GB. Añadir 0,90 GB para el proyector de visión.
- **GPU recomendadas por archivo**: 8-16 GB GPU + 32 GB RAM → Q4_K_XL; 24 GB GPU (RTX 3090, 4090, RX 7900 XTX) → IQ4_XS; 32 GB GPU (RTX 5090) → Q5_K_XL; 48 GB o más → Q8_K_XL.
- **Cabe en GPU consumer**: sí, desde una GPU de 8 GB con 32 GB de RAM del sistema (Q4_K_XL con `--n-cpu-moe 38` a 128k de contexto) hasta 48 GB de VRAM con Q8_K_XL íntegro.
- **Mac Apple Silicon**: 24 GB → IQ3_XXS; 32-36 GB → IQ4_XS; 48 GB → Q5_K_XL; 64 GB o más → Q8_K_XL.
- **Opciones de despliegue**: llama.cpp (llama-server), versión del 3 de diciembre de 2026 o posterior (PR #33626). Requiere `--jinja`, `-fa on`, caché KV de 8 bits (`-ctk q8_0 -ctv q8_0`).
- **Configuración de memoria**: `--n-cpu-moe` indica cuántas de las 40 capas de expertos permanecen en RAM del sistema. Tabla de referencia a 128k/256k de contexto: 8 GB GPU → 38/40; 12 GB → 31/33; 16 GB → 23/26; 24 GB → 0/1 (IQ4_XS); 32 GB → 0/0 (Q5_K_XL).
- **Latencia y throughput**: no disponibles en la información proporcionada. La RAM rápida es determinante cuando los expertos residen en RAM del sistema.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la información proporcionada. La comparación cuantitativa con alternativas de la misma categoría (otros MoE multimodales de ~50B o cuantizaciones GGUF del mismo modelo base) no está disponible. Como referencia interna, el propio repositorio compara sus cinco cuantizaciones entre sí mediante divergencia KL, pero no con modelos externos.

## Limitaciones y advertencias

- **Sesgos**: no documentados en la información disponible; el modelo base Qwen puede heredar sesgos de sus datos de entrenamiento, no especificados.
- **Alucinación**: riesgo no cuantificado en la información disponible; como todo LLM, puede generar contenido plausible pero incorrecto, especialmente con `reasoning_effort` en `off` o `low`.
- **Idiomas**: la lista de idiomas soportados no está disponible; no se puede garantizar cobertura multilingüe más allá de lo que indique la model card del modelo base.
- **Licencia**: Apache 2.0, lo que permite uso comercial sin restricciones adicionales conocidas, pero conviene verificar la licencia del modelo base Qwen4-35B-A3B por si difiere.
- **Dependencia de versión**: requiere llama.cpp del 3 de diciembre de 2026 o posterior; versiones anteriores no soportan Qwen 4.
- **Configuración delicada**: `reasoning_effort` debe enviarse como campo de nivel superior en la petición, no solo dentro de `chat_template_kwargs`, o llama-server devuelve error. Los valores de `--n-cpu-moe` se derivaron de las cabeceras GGUF, no de pruebas empíricas, y asumen ~3 GB de VRAM libres para buffers y proyector.
- **Tabla n-grama**: el segundo archivo de cada cuantización (11,5 GB, o 21,8 GB en Q8_K_XL) debe residir en SSD; sin él, el modelo no funciona según lo documentado.
- **Calidad en cuantizaciones bajas**: por debajo de IQ3_XXS la divergencia KL crece rápidamente (Q2_K_XL 0,096; IQ1_S 0,301), por lo que no se recomienda bajar de IQ3_XXS.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/stealth-model/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Sitio de Stealth Models: https://stealthmodels.com
- PR de soporte Qwen 4 en llama.cpp: https://github.com/ggml-org/llama.cpp/pull/33626
