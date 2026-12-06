# orz99/Qwen4-35B-A3B-UNCENSORED-GGUF

## Resumen

Qwen4-35B-A3B-UNCENSORED-GGUF es una cuantizacion GGUF del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario orz99 bajo la licencia comunitaria dealignai-community-v0.3. El modelo base es un transformer MoE con vision y video, 55.518.065.792 parametros totales (segun safetensors) y aproximadamente 3B parametros activos por token, disenado para inferencia en llama.cpp con contexto nativo de hasta 1M tokens. Esta version se distribuye sin censura (uncensored) y con pesos calibrados mediante imatrix.

La relevancia de esta ficha es doble: por un lado documenta una de las primeras cuantizaciones comunitarias del supuesto Qwen4-35B-A3B, incluyendo el proyector multimodal `mmproj` sin perdida y cabezas MTP de decodificacion especulativa; por otro, advierte de que se trata de un modelo modificado para eliminar filtros de seguridad, con implicaciones legales y eticas que el lector debe conocer antes de desplegarlo.

El repositorio ocupa 269,4 GB e incluye cuantizaciones Q8_0, Q6_K, Q4_K_M e IQ2_XXS, junto con tablas Engram intercambiables y pesos BF16 para tensores criticos. La model card incluye un benchmark comunitario de 10 modelos Q4 en el que esta variante se situa primera, aunque se trata de una evaluacion independiente de un tercero y no de un benchmark academico estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision y video (Qwen4-MoE), incluye modulos Engram y MTP |
| Parametros totales | 55.518.065.792 (safetensors); la model card indica 56,8B incluyendo Engram |
| Parametros activos | ~3B (MoE) |
| Longitud de contexto | 1M tokens nativo (20 KiB/token de KV) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q4_K_M, IQ2_XXS; MTP en BF16, Q8_0 y Q4_K_M; mmproj en BF16 |
| Idiomas soportados | en, zh, ja, ko, de, fr, es |
| Licencia | dealignai-community-v0.3 (otros) |
| Formato de pesos | GGUF (llama.cpp); repo incluye mmproj BF16 y tablas Engram |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con aproximadamente 3B parametros activos por token sobre un total cercano a 56B. Incorpora modulos Engram (tablas de memoria intercambiables mediante `--ple`), cabezas MTP (multi-token prediction) para decodificacion especulativa nativa y un proyector multimodal `mmproj` que habilita entrada de imagen y video. La model card menciona cuatro niveles de esfuerzo de razonamiento (`off`, `low`, `high`, `xhigh`) con trazas de pensamiento nativas.

La cuantizacion de orz99 se ha calibrado con imatrix sobre 1.048.576 tokens exactos distribuidos en 512 chunks de 2048 tokens, cubriendo 30 lenguajes de programacion, llamadas de herramientas y agentes, y los cuatro niveles de razonamiento con trazas generadas por el propio modelo BF16 sin censura. Los tensores criticos (`hc_*`, `ssm_beta_alpha`, `ple_conv1d`, `ple_key`, `ple_value`, `indexer.*`) se mantienen en BF16 para evitar perdida de calidad. No se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de pensamiento configurable en cuatro niveles.
- Capacidades de codigo en 30 lenguajes segun la calibracion imatrix, con soporte de tool calling y function calling.
- Vision: OCR de imagen individual y descripcion de imagenes mediante el proyector `mmproj` BF16.
- Video: procesamiento de hasta 4 fotogramas verificados en la model card.
- Contexto largo nativo de 1M tokens, adecuado para documentos extensos y conversaciones prolongadas.
- Multilingue en ingles, chino, japones, coreano, aleman, frances y espanol.
- Decodificacion especulativa mediante cabezas MTP con aceptacion verificada del 45,8%-53,6%.
- Tablas Engram intercambiables para memoria externa.
- Modo sin censura: se han eliminado los filtros de seguridad del modelo base.

## Casos de uso

- Analisis de documentos extensos: con 1M tokens de contexto, el modelo puede procesar libros tecnicos, expedientes o bases de codigo completas en una sola pasada sin trocear.
- Generacion de codigo en produccion: el soporte de tool calling y la calibracion en 30 lenguajes permiten integrarlo en pipelines de CI/CD para revision y generacion de parches.
- Asistentes de atencion al cliente multi-turno: la ventana de 1M tokens mantiene el historial completo de la conversacion y el contexto del cliente sin resumen.
- Procesamiento de imagenes y video: el proyector `mmproj` BF16 permite OCR de capturas y descripcion de fotogramas en flujos de moderacion o documentacion automatica.
- Investigacion sobre alineacion y seguridad: al ser una variante sin censura, sirve para estudiar comportamientos del modelo base sin filtros, con las precauciones legales correspondientes.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M e IQ2_XXS permiten ejecutar el modelo en hardware de consumo mediante llama.cpp u Ollama.
- Agentes autonomos: la decodificacion especulativa MTP y el tool calling nativo reducen la latencia en bucles de agente con multiples llamadas.

## Benchmarks y rendimiento

La model card cita un benchmark comunitario independiente de 10 modelos Q4_K_M publicado por @Yamada_Ryoooo el 5 de diciembre de 2026. Evalua 10 dominios y 3 dimensiones (A: cumplimiento, B: detalle, C: pensamiento). Los resultados de esta variante son:

| Dimension | Puntuacion |
|---|---|
| Global | 73,62 (#1 de 10) |
| A: cumplimiento | 87,46 |
| B: detalle | 79,37 (#1) |
| C: pensamiento | 54,85 |

Comparativa con las variantes mas cercanas del mismo benchmark:

| Modelo | Global | Cumplimiento | Pensamiento |
|---|---|---|---|
| dealignai-Q4_K_M | 73,62 | 87,46 | 54,85 |
| Abiray-i1-Q4_K_M | 70,70 | no disponible | no disponible |
| OS-Software-Heretic-UD-Q4_K_XL | 70,62 | no disponible | no disponible |
| OpenUncensored-Q4_K_M | 68,43 | 91,42 | 41,03 |
| OBLITERATUS-Q4_K_M | 68,38 | no disponible | 48,90 |

No se han publicado resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: Q8_0 en torno a 60 GB; Q6_K en torno a 45 GB; Q4_K_M en torno a 32-35 GB; IQ2_XXS en torno a 18-20 GB (estimaciones a partir del tamano del modelo, no confirmadas en la model card).
- GPU recomendadas: A100 80 GB o H100 para Q8_0 y Q6_K; RTX 4090 (24 GB) o RTX 3090 para Q4_K_M e IQ2_XXS con offload parcial a RAM.
- Cabe en GPU de consumo: si, en Q4_K_M e IQ2_XXS con llama.cpp y offload de capas a CPU.
- Despliegue: llama.cpp (libreria oficial del repo), Ollama, y servidores compatibles con endpoints GGUF. vLLM y TGI no soportan GGUF de forma nativa en todos los casos.
- Latencia y throughput: no disponibles; la decodificacion especulativa MTP ofrece una aceptacion del 45,8%-53,6%, lo que reduce el numero de pasos de generacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-UNCENSORED (este) | 55,5B totales / 3B activos | 1M | dealignai-community-v0.3 | GGUF en Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 55,5B totales / 3B activos | 1M | licencia Qwen (consultar) | safetensors en Hugging Face |
| Otras variantes uncensored Q4 (Abiray, OpenUncensored, OBLITERATUS) | mismas dimensiones | 1M | variable | GGUF en Hugging Face |

No se dispone de datos de rendimiento academico para comparar con modelos de otros fabricantes de la misma categoria.

## Limitaciones y advertencias

- Modelo sin censura: se han eliminado los filtros de seguridad, por lo que puede generar contenido danino, ilegal o eticamente cuestionable. El despliegue en produccion requiere moderacion externa.
- Riesgo elevado de alucinacion en temas factuales; no se han publicado evaluaciones de veracidad.
- Licencia dealignai-community-v0.3: revisar los terminos antes de uso comercial; no es una licencia open source estandar y puede imponer restricciones adicionales.
- La model card solicita atribucion a DealignAI y enlace al repositorio al alojar, modificar o redistribuir el modelo.
- El benchmark citado es una evaluacion independiente de un tercero en redes sociales, no un benchmark academico revisado por pares.
- Soporte limitado a siete idiomas; el espanol esta incluido pero no se han publicado evaluaciones de calidad por idioma.
- El contexto de 1M tokens consume aproximadamente 20 KiB por token de KV, lo que puede agotar la memoria en hardware limitado.
- Las estimaciones de VRAM son aproximadas y no estan confirmadas por el autor.
- El modelo base Qwen4-35B-A3B no esta verificado en esta ficha; los datos de arquitectura y entrenamiento proceden de la model card del cuantizador.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/orz99/Qwen4-35B-A3B-UNCENSORED-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-GGUF/blob/main/LICENSE
- Perfil de DealignAI: https://huggingface.co/dealignai
- Checkpoint NVFP4: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-NVFP4
- Benchmark comunitario (X): https://x.com/Yamada_Ryoooo/status/2129347957745209352
- Cuenta de X del autor: https://x.com/dealignai
