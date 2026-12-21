# shardiolabs/Qwen4-35B-A3B-NVFP4

## Resumen

shardiolabs/Qwen4-35B-A3B-NVFP4 es un reempaquetado de compatibilidad del modelo RadixArk/Qwen4-35B-A3B-NVFP4, una variante cuantizada en NVFP4 (formato de punto flotante de 4 bits de NVIDIA) de un modelo Qwen de cuarta generación con arquitectura MoE (Mixture of Experts) de 35.000 millones de parámetros totales y 3.000 millones activos por token, segun indica el nombre del identificador. El autor, shardiolabs, no entrena ni modifica los pesos: copia byte a byte los 11 shards de safetensors del repositorio original y ajusta únicamente la configuración y el tokenizador para que el modelo cargue en versiones estándar de vLLM 0.35.0 y SGLang 1.0.0 sin necesidad de ejecutar código remoto (`trust_remote_code=False`).

El problema que resuelve es de despliegue: el modelo base declara tipos de modelo (`qwen4_moe`, `qwen4_moe_text`, `qwen4_moe_vision`) que no coinciden con el registro nativo de los motores de inferencia citados, lo que obliga a usar código personalizado o parches. Este repackaging renombra esos campos a `qwen4_exp`, `qwen4_exp_text` y `qwen4_exp_vision`, y promueve los ficheros de tokenización compatibles a la raíz del repositorio. Es relevante para equipos que quieran servir el modelo en infraestructura estándar con cuantización de 4 bits y sin dependencias de código no auditado.

La información disponible es limitada: no se publican datos de entrenamiento, benchmarks, idiomas ni pipeline. El tamaño del repositorio es de 46,9 GB y la licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (según nomenclatura `qwen4_exp`; detalles internos no disponibles) |
| Parametros totales | 35B (según identificador del modelo; no verificado en la información) |
| Parametros activos | 3B (según identificador del modelo; no verificado en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (4 bits, formato NVIDIA); tag adicional "8-bit" y "modelopt" en metadatos |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (11 shards + `model.safetensors.index.json`) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos (MoE) dentro de la familia Qwen4, con componentes separados de texto y visión según los campos `text_config` y `vision_config` del `config.json`. El identificador indica 35B parámetros totales y 3B activos por token, lo que implica un enrutamiento disperso sobre un conjunto amplio de expertos. No se dispone de información sobre número de capas, dimensión oculta, número de expertos, mecanismo de atención ni innovaciones técnicas específicas.

Los pesos están cuantizados en NVFP4 mediante NVIDIA ModelOpt (según los tags `modelopt` y `8-bit`), un formato de punto flotante de 4 bits con escalas por bloque pensado para GPUs Blackwell. No hay datos sobre el proceso de entrenamiento, volumen de tokens, composición del dataset, ni si hubo RLHF, DPO u otras etapas de alineación. El repackaging de shardiolabs no altera los pesos: los 11 shards son copia byte a byte del repositorio RadixArk en la revisión `b5e5f103d0413640b83981af5b9cb932fd0e6d53`.

## Capacidades

- Generación de texto y razonamiento (capacidad inferida de la familia Qwen4; no verificada en la información disponible).
- Procesamiento multimodal texto-visión, según la presencia de `vision_config` en la configuración.
- Ejecución en vLLM 0.35.0 y SGLang 1.0.0 sin código remoto, gracias al renombrado de tipos de modelo.
- Compatibilidad de tokenizador promovida a la raíz (`tokenizer.json`, `tokenizer_config.json`, `vocab.json`, `merges.txt`, `chat_template.jinja`).
- Soporte de tool calling, agentes, modo thinking, audio o multilingüismo: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en producción con vLLM 0.35.0: el repackaging permite cargar el modelo con `trust_remote_code=False`, lo que simplifica la auditoría de seguridad y evita mantener parches de registro de arquitectura en el servidor de inferencia.
- Servicio con SGLang 1.0.0: al coincidir los tipos de modelo con el registro nativo, se puede usar el motor de SGLang para serving de alto rendimiento con su planificador y su soporte de peticiones concurrentes.
- Inferencia cuantizada en GPUs Blackwell: el formato NVFP4 reduce el peso en memoria respecto a BF16, lo que permite servir un MoE de 35B en un número menor de GPUs siempre que el hardware soporte NVFP4 de forma nativa.
- Pipelines con código no confiable restringido: en entornos donde no se permite ejecutar `.py` remotos, la omisión de ficheros personalizados y la promoción del tokenizador estándar facilitan el cumplimiento de políticas internas.
- Evaluación comparativa de cuantizaciones: al ser copia exacta de pesos del upstream, sirve como punto de referencia para medir el impacto de NVFP4 frente a otras precisiones del mismo modelo Qwen4.
- Integración en plataformas de serving gestionadas: los motores que dependen del registro nativo de `qwen4_exp` pueden desplegar el modelo sin configuración adicional de arquitectura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 46,9 GB en safetensors NVFP4; el peso en memoria en inferencia será del orden de esa cifra más overhead de activaciones y KV cache (estimación no verificada, ya que el recuento de parámetros no está confirmado).
- GPU recomendadas: no disponible en la información; el formato NVFP4 está orientado a GPUs NVIDIA Blackwell (serie B200/GB200) con soporte nativo de ese tipo de dato.
- Compatibilidad con GPU de consumo: no confirmada; las RTX 40/50 no soportan NVFP4 de forma nativa en todos los casos, por lo que sería necesaria de-cuantización o kernels emulados.
- Opciones de despliegue: vLLM 0.35.0 y SGLang 1.0.0 (explícitamente soportados por el repackaging). No se menciona soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| shardiolabs/Qwen4-35B-A3B-NVFP4 | 35B totales / 3B activos (según ID, no verificado) | no disponible | Apache 2.0 | Hugging Face | Repackaging de compatibilidad para vLLM 0.35.0 y SGLang 1.0.0 |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B totales / 3B activos (según ID, no verificado) | no disponible | Apache 2.0 | Hugging Face | Repositorio upstream; requiere código remoto o parches para los motores citados |
| Otros modelos Qwen4 de la familia | no disponible | no disponible | no disponible | no disponible | No hay datos en la información proporcionada |

No se dispone de información sobre modelos alternativos de la misma categoría (MoE de ~35B con cuantización de 4 bits) en el material proporcionado, por lo que la comparativa se limita al upstream del propio repackaging.

## Limitaciones y advertencias

- El recuento de parámetros (35B/3B) proviene únicamente del identificador del modelo y no está verificado; no se deben inferir tamaños de pesos ni requisitos de VRAM a partir de él.
- No hay información sobre sesgos, idiomas soportados, longitud de contexto ni comportamiento en tareas concretas.
- La cuantización NVFP4 puede introducir degradación de calidad frente a BF16/FP8; no se han publicado evaluaciones que cuantifiquen esa pérdida.
- El soporte de NVFP4 depende del hardware (GPUs Blackwell) y de la versión de los motores de inferencia; fuera de vLLM 0.35.0 y SGLang 1.0.0 el comportamiento no está garantizado.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base RadixArk y de los pesos originales de Qwen4 antes de uso comercial.
- El repositorio tiene pocas descargas (59) y ningún like en el momento de la consulta, lo que reduce la evidencia comunitaria sobre su funcionamiento en producción.
- No se publican benchmarks, por lo que no hay base objetiva para comparar su rendimiento con otras cuantizaciones del mismo modelo.

## Enlaces

- Hugging Face: https://huggingface.co/shardiolabs/Qwen4-35B-A3B-NVFP4
- Repositorio upstream: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Revisión fijada del upstream: `b5e5f103d0413640b83981af5b9cb932fd0e6d53`
