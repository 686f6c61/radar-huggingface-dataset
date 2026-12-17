# Xylolabs/gemma-4-26B-A4B-it-GGUF

## Resumen

`Xylolabs/gemma-4-26B-A4B-it-GGUF` es la cuantización en formato GGUF del modelo `google/gemma-4-26B-A4B-it`, la variante Mixture-of-Experts (MoE) de 26.000 millones de parámetros totales y 4.000 millones activos de la familia Gemma 4 de Google DeepMind. El modelo original es multimodal (texto e imagen), con ventana de contexto de hasta 256K tokens y soporte para más de 140 idiomas, y está diseñado para tareas de razonamiento, generación de código y agentes autónomos con function calling nativo.

Este repositorio concreto distribuye los pesos de texto en GGUF para su uso con llama.cpp, omitiendo la torre de visión. Incluye cuantizaciones desde Q2_K hasta Q8_0, un fichero de calibración imatrix y sidecars mmproj para entrada multimodal. Es relevante porque permite ejecutar un MoE de 26B con solo 4B de parámetros activos en GPU de consumo (24 GB con Q4_K_M) manteniendo una divergencia KL baja respecto al modelo BF16, algo habitual en despliegues locales de agentes y asistentes con contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), segun modelo base Gemma 4 |
| Parametros totales | 25.233.142.046 (~26B) |
| Parametros activos | ~4B (indicado por el sufijo A4B) |
| Longitud de contexto | Hasta 256K tokens en el modelo original; 32K recomendado en las configuraciones de hardware del repositorio |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, Q3_K_M, Q2_K |
| Idiomas soportados | Mas de 140 idiomas segun la model card del modelo base |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); sidecars imatrix y mmproj (BF16, Q8_0) |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-26B-A4B-it` pertenece a la familia Gemma 4 de Google DeepMind, que combina variantes densas y MoE. La variante 26B A4B es MoE: 26.000 millones de parámetros totales con aproximadamente 4.000 millones activos por token, lo que reduce el coste computacional por token frente a un denso de tamaño equivalente. La familia Gemma 4 se entrenó con soporte nativo de system prompt, modos de razonamiento configurables (etiquetas think) y multimodalidad extendida (texto, imagen con aspect ratio y resolución variables, vídeo y audio en las variantes E2B, E4B y 12B). No se dispone en la información proporcionada del número exacto de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO.

Este repositorio es una cuantización de terceros (Xylolabs) del modelo instruction-tuned. Se generó con llama.cpp y un fichero imatrix de 113,89 MB para calibración, y omite la torre de visión en los pesos GGUF principales; la entrada multimodal se habilita pasando un fichero mmproj (`mmproj-gemma-4-26B-A4B-it-BF16.gguf` o `Q8_0`) con `llama-mtmd-cli`. La model card publica métricas de fidelidad respecto al BF16 (KL divergence y top-1 agreement) para cada cuantización, con KL de 0,0078 en Q8_0 (chat-template) y 0,0206 en Q4_K_M, lo que indica pérdida mínima en cuantizaciones de 4 bits.

## Capacidades

- Generación de texto y razonamiento con modos de pensamiento configurables (etiquetas think).
- Generación de código y tareas de programación, con mejoras notables en benchmarks de coding según la model card del modelo base.
- Function calling nativo y capacidades agénticas (agentes autónomos, razonamiento multi-paso).
- Multimodalidad: entrada de imagen con soporte de aspect ratio y resolución variables (mediante mmproj en este repo); vídeo y audio en las variantes E2B, E4B y 12B del modelo base.
- Capacidades multilingües en más de 140 idiomas.
- Soporte nativo de system prompt.
- Ventana de contexto de hasta 256K tokens en el modelo base (32K recomendado en las configuraciones de hardware del repo).

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo (hasta 256K tokens en el modelo base, 32K en las configuraciones recomendadas) y function calling para consultar sistemas de tickets o CRM.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para revisión de código, generación de tests o explicación de errores, con la ventaja de un MoE de 4B activos que reduce el coste por token.
- Agentes autónomos multi-paso: el razonamiento configurable y el function calling nativo permiten orquestar flujos de agentes con planificación y uso de herramientas.
- Asistente local en estación de trabajo: con Q4_K_M (17,7 GB) cabe en una GPU de 24 GB y permite ejecutar un modelo de 26B MoE con contexto de 32K en local mediante llama.cpp u Ollama.
- Procesamiento de documentos con imagen: usando el sidecar mmproj se pueden hacer consultas sobre capturas, diagramas o documentos escaneados combinando texto e imagen.
- Traducción y atención multilingüe: el soporte de más de 140 idiomas lo hace adecuado para sistemas de traducción o asistentes multilingües.
- Análisis de código en repositorios grandes: la ventana de contexto extendida permite cargar ficheros completos o varios módulos para tareas de refactorización y resumen.

## Benchmarks y rendimiento

La model card del repositorio publica métricas de fidelidad de la cuantización respecto al BF16 (KL divergence y top-1 agreement), no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.):

| Cuantizacion | Tamano | Chat-template KL | Top-1 | WikiText-2 KL | Top-1 | Raw chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 26,860 GB | 0,007752 | 96,991% | 0,734945 | 74,824% | 0,656015 | 77,490% | 0,959860 | 72,059% | 7/7 |
| Q6_K | 23,172 GB | 0,008201 | 97,065% | 0,761321 | 74,304% | 0,657585 | 76,882% | 1,044788 | 70,902% | 7/7 |
| Q5_K_M | 19,882 GB | 0,012776 | 96,673% | 0,894163 | 72,637% | 0,704299 | 76,275% | 1,189361 | 68,922% | 7/7 |
| Q4_K_M | 17,725 GB | 0,020625 | 95,572% | 0,995949 | 70,216% | 0,893623 | 73,863% | 1,197674 | 67,745% | 7/7 |
| Q4_K_S | 16,440 GB | 0,021641 | 95,377% | 1,025057 | 70,010% | 0,919036 | 72,667% | 1,276607 | 67,078% | 7/7 |
| IQ4_XS | 14,965 GB | 0,030095 | 94,154% | 1,213326 | 67,284% | 1,059041 | 71,686% | 1,475098 | 63,824% | 7/7 |
| Q3_K_M | 14,386 GB | 0,061478 | 92,490% | 1,425497 | 63,765% | 1,345543 | 67,843% | 1,786277 | 60,373% | 7/7 |
| Q2_K | 11,872 GB | 0,169775 | 86,840% | 2,265193 | 53,529% | 2,124483 | 58,647% | 2,955757 | 48,333% | 7/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 11,9 GB (Q2_K) y 26,9 GB (Q8_0) según la cuantización.
- Configuraciones recomendadas por el autor:
  - 24 GB: `gemma-4-26B-A4B-it-Q4_K_M.gguf` (17,7 GB), contexto de 32K.
  - 32 GB: `gemma-4-26B-A4B-it-Q6_K.gguf` (23,2 GB), contexto de 32K.
  - 48 GB: `gemma-4-26B-A4B-it-Q8_0.gguf` (26,9 GB), contexto de 32K.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB (RTX 3090, RTX 4090) con Q4_K_M; en 16 GB con IQ4_XS (14,965 GB) o Q3_K_M (14,386 GB) con margen limitado.
- GPU recomendadas: RTX 3090/4090 (24 GB) para Q4_K_M; A6000/A40 (48 GB) o A100/H100 para Q8_0 y contextos largos.
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja -ngl 99 -c 32768`), y por compatibilidad de formato GGUF también Ollama o LM Studio. Para multimodal, `llama-mtmd-cli` con fichero mmproj.
- Versión mínima de llama.cpp: commit `caea914e9d05153aa32b96a846dca543e7cb16be` o posterior.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Gemma 4 26B A4B it (GGUF, este repo) | 26B totales / ~4B activos (MoE) | Hasta 256K (32K recomendado en GGUF) | Apache 2.0 | Hugging Face, GGUF para llama.cpp |
| Gemma 4 31B (denso) | 31B | Hasta 256K | Apache 2.0 | Hugging Face |
| Gemma 4 12B | 12B | 256K | Apache 2.0 | Hugging Face |
| Gemma 4 E4B | Tamano efectivo E4B | 128K | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La cuantización omite la torre de visión en los pesos GGUF principales; la entrada de imagen requiere cargar el sidecar mmproj con `llama-mtmd-cli`.
- Las cuantizaciones bajas (Q2_K, Q3_K_M) degradan notablemente la fidelidad: KL de 0,17 en Q2_K y top-1 de 48,3% en held-out, por lo que no son recomendables para producción.
- El modelo es instruction-tuned; en texto plano (raw chat) la divergencia KL es mayor (0,65-2,12 según cuantización) que con la plantilla de chat, por lo que conviene usar siempre la plantilla de chat correcta.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se publican tasas de alucinación en la información disponible.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0 en este repositorio; el modelo base Gemma 4 también se distribuye bajo Apache 2.0 según la model card citada, aunque conviene revisar los ficheros LICENSE y NOTICE del repositorio.
- El tamaño del repositorio es de 252 GB por incluir todas las cuantizaciones; para descarga conviene seleccionar solo el fichero GGUF necesario.
- La información de idiomas del repo aparece como "no disponibles" en los metadatos de Hugging Face, aunque la model card del modelo base indica más de 140 idiomas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-it-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Model card del modelo base (commit): https://huggingface.co/google/gemma-4-26B-A4B-it/blob/4d7ae4984b7db7de8f8457170b3f1a419ee76d52/README.md
- Colección Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación: https://ai.google.dev/gemma/docs/core
- Informe técnico (arXiv): https://arxiv.org/abs/2607.02770
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Página de Gemma en Google DeepMind: https://deepmind.google/models/gemma/
- Repositorio de herramientas Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
