# tomngdev/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de tipo mezcla de expertos (MoE) desarrollado por Alibaba Qwen, con 35.896.231.808 parametros totales y 3.000 millones de parametros activos por token (de ahi el sufijo A3B). El repositorio que nos ocupa, tomngdev/Qwen4-35B-A3B-GGUF, es una cuantizacion comunitaria en formato GGUF del modelo original, publicada por el usuario tomngdev, que anade un archivo de imatrix de Unsloth y una plantilla de chat personalizada. Esta pensada para su uso con llama.cpp y entornos compatibles con GGUF.

El modelo resuelve el problema de ejecutar un modelo de 35.000 millones de parametros en hardware de consumo o en servidores modestos, gracias a que solo activa una fraccion de los expertos en cada paso. Al estar cuantizado a Q4_K_XL o Q6_K_XL, el peso efectivo se reduce considerablemente frente a BF16, manteniendo una perplejidad cercana a la del modelo original segun las metricas del autor.

Es relevante ahora porque combina tres elementos: una arquitectura MoE eficiente, soporte multimodal (pipeline image-text-to-text), y una licencia Apache 2.0 permisiva para uso comercial. La cuantizacion incluye ademas decodificacion especulativa mediante MTP (multi-token prediction) cuantizado a Q8_0, lo que puede acelerar la inferencia en llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), con MTP |
| Parametros totales | 35.896.231.808 |
| Parametros activos | 3.000 millones (aproximado, segun denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q6_K_XL, Q4_K_XL (con PLE en Q8_0) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con 35.900 millones de parametros totales y aproximadamente 3.000 millones activos por token, lo que reduce el coste computacional por inferencia frente a un modelo denso del mismo tamano. Incluye un modulo MTP (multi-token prediction) que en esta cuantizacion se mantiene en Q8_0 y permite decodificacion especulativa en llama.cpp. El repositorio tambien menciona pesos PLE/Engram que deben descargarse y cargarse por separado mediante los flags `--shard` o `--ple`.

No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en la informacion proporcionada. La cuantizacion se realizo con llama-quantize usando el flag `--target-bpw`, un archivo de imatrix de Unsloth y un recipe.txt que fija que tensores se mantienen en precision alta. La plantilla de chat personalizada anade soporte para el rol `developer`, mapeo de `reasoning_effort`, fallback de `enable_thinking` a `true` y compatibilidad con el formato de pensamiento de Anthropic.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text), lo que sugiere capacidades de vision.
- Razonamiento con modo de pensamiento configurable mediante `enable_thinking` y `reasoning_effort`.
- Soporte de etiquetas think para trazas de razonamiento.
- Compatible con endpoints (tag `endpoints_compatible`).
- Soporte de decodificacion especulativa via MTP.
- Capacidades multilingues: no disponibles en la informacion.

## Casos de uso

- Asistente conversacional con contexto largo: el modelo puede mantener dialogos multi-turno gracias a su naturaleza MoE, que reduce el coste por token y permite desplegarlo en servidores con una sola GPU de 48-80 GB en cuantizacion Q4_K_XL.
- Analisis de documentos con imagenes: al ser image-text-to-text, puede procesar capturas, diagramas o documentos escaneados junto con instrucciones textuales, util para extraccion de datos en pipelines de digitalizacion.
- Generacion de codigo asistida: integrable en entornos de desarrollo mediante llama.cpp o servidores compatibles con la API de OpenAI, con modo de razonamiento activable para tareas complejas.
- Razonamiento multi-paso con trazas: el soporte de `reasoning_effort` y etiquetas think permite usarlo en tareas de analisis donde se requiere auditar el proceso de razonamiento.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_XL y Q6_K_XL permiten ejecutar el modelo en GPUs consumer de gama alta con suficiente VRAM, o en configuraciones con offloading a CPU.
- Prototipado e investigacion: al ser Apache 2.0 y estar en GGUF, es adecuado para experimentacion local sin restricciones de licencia comercial.
- Servicio de atencion al cliente: con la plantilla de chat personalizada y soporte de roles, puede gestionar conversaciones con system prompts y roles de desarrollador.

## Benchmarks y rendimiento

El autor publica metricas de calidad de cuantizacion calculadas sobre wikitext-2 (100 chunks, temperatura 1.0, top-p 0.95, top-k 20, contexto 2048):

| Quant | BPW | Mean KLD | PPL | Same top-p |
|---|---|---|---|---|
| BF16 (con PLE BF16) | - | - | - | - |
| Q6_K_XL (con PLE Q8_0) | 7.6724 | 0.0177 | 6.5910 | 94.55% |
| Q4_K_XL (con PLE Q8_0) | 5.6486 | 0.0304 | 6.6044 | 92.85% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: un modelo de 35.900 millones de parametros en Q4_K_XL ocupa aproximadamente 20-25 GB, y en Q6_K_XL en torno a 30-35 GB, mas el archivo PLE/Engram que se carga por separado.
- GPU recomendadas: A100 40/80 GB, H100, RTX 4090 (24 GB, ajustado para Q4_K_XL con offloading parcial), RTX 6000 Ada.
- Cabe en GPU consumer: si, en Q4_K_XL en GPUs de 24 GB o mas con offloading a CPU, o en GPUs de 32-48 GB sin problemas.
- Opciones de despliegue: llama.cpp (llama-server con flags `--shard` o `--ple` y `--spec-type draft-mtp`), Ollama, y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles. La decodificacion especulativa MTP puede mejorar el throughput segun el autor, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (este) | 35.9B | ~3B | no disponible | Apache 2.0 | GGUF |
| Qwen4-35B-A3B (base) | 35.9B | ~3B | no disponible | Apache 2.0 | safetensors |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- No se han documentado sesgos conocidos en la informacion disponible.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no hay evaluaciones publicadas en este repositorio.
- La longitud de contexto no esta especificada, lo que impide planificar casos de uso con ventanas largas.
- Los idiomas soportados no estan documentados.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen4-35B-A3B.
- Los pesos PLE/Engram deben descargarse y cargarse por separado; una carga incorrecta puede degradar el rendimiento.
- La plantilla de chat es personalizada y difiere de la original; puede afectar a la reproducibilidad de resultados.
- El repositorio tiene solo 1 like y 7.569 descargas, lo que sugiere una validacion comunitaria limitada.
- Las metricas de calidad son del autor y se basan en wikitext-2, no en benchmarks estandar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tomngdev/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Imatrix de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/blob/main/imatrix_unsloth.gguf_file
- Recipe: https://huggingface.co/tomngdev/Qwen4-35B-A3B-GGUF/blob/main/recipe.txt
- Plantilla de chat: https://huggingface.co/tomngdev/Qwen4-35B-A3B-GGUF/blob/main/chat_template.jinja
- Plantillas de referencia: https://huggingface.co/froggeric/Qwen-Fixed-Chat-Templates
