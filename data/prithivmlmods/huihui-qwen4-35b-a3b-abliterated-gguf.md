# prithivMLmods/Huihui-Qwen4-35B-A3B-abliterated-GGUF

## Resumen

Huihui-Qwen4-35B-A3B-abliterated-GGUF es la conversion a formato GGUF del modelo Huihui-Qwen4-35B-A3B-abliterated, una variante sin censura (abliterated) del Qwen4-35B-A3B de Alibaba creada por el usuario huihui-ai mediante ortogonalizacion de direcciones de rechazo en las capas 3 a 31 (indices 0-based). Esta ficha corresponde a la conversion GGUF publicada por prithivMLmods, que ofrece multiples niveles de cuantizacion calibrados con importance matrix (imatrix) para ejecucion local con llama.cpp, vLLM, SGLang y Docker Model Runner.

El modelo mantiene la arquitectura multimodal image-text-to-text de tipo Mixture-of-Experts del Qwen4 original: 35.000 millones de parametros en el nucleo con 3.000 millones activos por token, 20.000 millones de parametros en embeddings de n-gramas, una capa MTP (Multi-Token Prediction) de 2.000 millones y una ventana de contexto nativa de 1 millon de tokens. Segun los metadatos del Hub, el checkpoint completo pesa 56.376.690.560 parametros y el repositorio GGUF ocupa 831,8 GB.

Su relevancia actual radica en que combina tres elementos poco habituales: un modelo MoE multimodal de gran contexto, una version abliterated sin filtros de rechazo y un formato GGUF con decodificacion especulativa integrada (MTP) y cuantizacion NVFP4 para hardware NVIDIA Blackwell. Esta pensado estrictamente para entornos de investigacion controlados donde se elimina el filtrado de seguridad estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal image-text-to-text, con atencion dispersa Qwen (QSA), Gated DeltaNet y capa MTP; arquitectura híbrida qwen4exp |
| Parametros totales | 35B en el nucleo (56.376.690.560 parametros segun metadatos del Hub, incluyendo embeddings de n-gramas y capa MTP) |
| Parametros activos | 3B por token |
| Longitud de contexto | 1.000.000 tokens (nativa) |
| Tipos de cuantizacion | BF16, NVFP4, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL, Q3_K_L (y otras variantes Q_K) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (shards BF16 safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos multimodal con 35B de parametros totales y 3B activos por token, disenada para procesar texto e imagenes (pipeline image-text-to-text). Incluye una ventana de contexto nativa de 1 millon de tokens, atencion dispersa Qwen (QSA), componentes Gated DeltaNet (gates de estado SSM) y una capa de Multi-Token Prediction (MTP) de 2B que habilita decodificacion especulativa sin modelo draft separado. El checkpoint base se distribuye como 33 shards en BF16 safetensors y requiere `trust_remote_code=True` en Transformers.

La variante abliterated de huihui-ai se obtiene ortogonalizando las direcciones de rechazo en las capas 3 a 31 (indices 0-based) sin emplear TransformerLens, lo que reduce la tasa de rechazos del modelo original. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Las conversiones GGUF emplean calibracion con importance matrix (imatrix) y overrides `--tensor-type` especificos para la arquitectura hibrida: los pesos sensibles de Hyper-Connection (`output_hc_*`, `hc_*`), los expertos compartidos siempre activos (`ffn_*_shexp`) y las proyecciones de embedding por capa (`ple_key`, `ple_value`) se mantienen en Q8_0; los gates de estado Gated DeltaNet (`ssm_beta_alpha`) en BF16; los embeddings de tokens (`token_embd`) en Q4_K; la tabla de embeddings de n-gramas por capa (`per_layer_token_embd`) en IQ4_NL con `blk.1.ple_conv1d` en F16; y la cabeza MTP (`blk.40`) se conserva intacta en Q4_K para no degradar la decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto de hasta 1M de tokens.
- Comprension de imagenes (image-understanding) mediante codificador de vision integrado; pipeline image-text-to-text.
- Razonamiento con niveles de esfuerzo configurables (`reasoning_effort` desde `xhigh` hasta `low`/`off`), con etiquetas think.
- Generacion de codigo y matematicas (capacidades esperadas del Qwen4 base; sin datos especificos en la informacion disponible).
- Decodificacion especulativa integrada mediante Multi-Token Prediction (MTP), sin necesidad de modelo draft externo.
- Soporte de streaming via Hugging Face Transformers (`trust_remote_code=True`).
- Comportamiento sin censura: tasa reducida de rechazos por abliteration (uso restringido a investigacion).
- Capacidades multilingues limitadas al ingles segun la model card.

## Casos de uso

- Investigacion sobre seguridad y alineacion: evaluar el efecto de la abliteration en la tasa de rechazos y en la calidad de las respuestas frente a la version original no abliterated, usando los distintos niveles de cuantizacion para comparar degradacion numerica.
- Analisis de imagenes en pipelines de investigacion: el modelo acepta entrada image-text-to-text, por lo que puede emplearse para describir, clasificar o extraer informacion de imagenes en entornos controlados con hardware Blackwell o GPU de gran VRAM.
- Procesamiento de documentos largos: la ventana de 1M tokens permite analizar manuales tecnicos, expedientes o corpus extensos en una sola pasada, util en tareas de resumen y extraccion de informacion.
- Despliegue local con llama.cpp u Ollama: las cuantizaciones IQ4_NL e IQ4_XS (31-32 GB) permiten ejecutar el modelo en estaciones con 32-48 GB de VRAM o con descarga parcial a RAM, usando `llama-server` para exponer una API compatible con OpenAI.
- Aceleracion de inferencia en NVIDIA Blackwell: la variante NVFP4 (46 GB) esta disenada para maximizar eficiencia en RTX Pro 6000, RTX 50-series, B200 y B300 cuando el motor de inferencia soporta FP4.
- Generacion asistida con decodificacion especulativa: la cabeza MTP conservada en Q4_K permite acelerar la generacion en llama.cpp sin cargar un modelo draft adicional, adecuada para entornos con latencia critica.
- Evaluacion comparativa de cuantizaciones: los distintos tamanoes (26,3 GB en IQ3_XXS hasta 113 GB en BF16) permiten estudiar el compromiso entre precision y huella de memoria en la arquitectura hibrida qwen4exp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: BF16 ~113 GB; NVFP4 ~46 GB; IQ4_NL ~32,3 GB; IQ4_XS ~31,3 GB; Q3_K_L ~30,4 GB; IQ3_M ~28,1 GB; IQ3_S ~27,9 GB; IQ3_XS ~27,1 GB; IQ3_XXS ~26,3 GB. A estas cifras hay que anadir el overhead de contexto KV, especialmente con ventanas de 1M tokens.
- GPU recomendadas: NVIDIA Blackwell (RTX Pro 6000, RTX 50-series, B200, B300) para la variante NVFP4; GPU de 48-80 GB (A100 80GB, H100, H200) para cuantizaciones de 4 bits con contexto amplio.
- Cabe en GPU de consumo: las cuantizaciones de 3 bits (26-28 GB) pueden ejecutarse en RTX 4090 (24 GB) solo con descarga parcial a RAM o reduciendo el contexto; las de 4 bits (31-32 GB) requieren al menos 32 GB de VRAM o descarga a RAM.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), vLLM, SGLang, Docker Model Runner, Hugging Face Transformers con `trust_remote_code=True`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Huihui-Qwen4-35B-A3B-abliterated-GGUF (este) | 35B MoE (3B activos) | 1M | Apache 2.0 | Multimodal, abliterated, GGUF con MTP/NVFP4 |
| Qwen4-35B-A3B (base original, Alibaba) | 35B MoE (3B activos) | 1M | Apache 2.0 (segun model card) | Version no abliterated, con filtros de seguridad |
| Huihui-Qwen4-35B-A3B-abliterated (BF16 safetensors) | 35B MoE (3B activos) | 1M | Apache 2.0 | Mismo modelo en 33 shards BF16, sin cuantizar |
| Otras variantes abliterated de modelos MoE de ~30-40B | no disponible | no disponible | no disponible | No se dispone de datos concretos en la informacion proporcionada |

No se dispone de resultados de benchmarks que permitan comparar el rendimiento numerico frente a estas alternativas.

## Limitaciones y advertencias

- La abliteration elimina o reduce los filtros de rechazo del modelo original: puede generar contenido inapropiado, peligroso o ilegal. Uso restringido a investigacion controlada.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se han publicado evaluaciones de fidelidad para esta variante.
- Idiomas soportados limitados al ingles segun la model card; el rendimiento en castellano no esta documentado.
- Las cuantizaciones de 3 bits (IQ3_*) pueden degradar la calidad y la estabilidad numerica; las recomendadas por el autor son IQ4_NL e IQ4_XS.
- La variante NVFP4 requiere hardware NVIDIA Blackwell y motores de inferencia compatibles con FP4; en otro hardware no es utilizable.
- El modelo requiere `trust_remote_code=True` en Transformers, lo que implica ejecutar codigo remoto.
- La ventana de 1M tokens exige gran cantidad de memoria KV; el uso practico con contexto completo puede superar la VRAM disponible.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de filtros de seguridad traslada al desplegador toda la responsabilidad sobre el contenido generado.
- El repositorio GGUF ocupa 831,8 GB y contiene multiples archivos; descargar solo la cuantizacion necesaria.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/prithivMLmods/Huihui-Qwen4-35B-A3B-abliterated-GGUF
- Modelo base (abliterated, BF16): https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated
- Archivo BF16 GGUF: https://huggingface.co/prithivMLmods/Huihui-Qwen4-35B-A3B-abliterated-GGUF/blob/main/Huihui-Qwen4-35B-A3B-abliterated.BF16.gguf
- Variante NVFP4: https://huggingface.co/prithivMLmods/Huihui-Qwen4-35B-A3B-abliterated-GGUF/blob/main/NVFP4-46GB/Huihui-Qwen4-35B-A3B-abliterated.NVFP4.gguf
- Directorio de cuantizaciones IQ: https://huggingface.co/prithivMLmods/Huihui-Qwen4-35B-A3B-abliterated-GGUF/tree/main/IQ-GGUF
