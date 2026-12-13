# prithivMLmods/Huihui-Qwen4-35B-A3B-abliterated-GGUF

## Resumen

Huihui-Qwen4-35B-A3B-abliterated-GGUF es una conversión cuantizada en formato GGUF del modelo Huihui-Qwen4-35B-A3B-abliterated, un derivado "abliterado" (con las direcciones de rechazo ortogonalizadas) del Qwen4-35B-A3B de Alibaba. El autor de la conversión es prithivMLmods, mientras que el modelo base abliterado lo produce huihui-ai. El modelo original es un Mixture-of-Experts multimodal (image-text-to-text) de 35B parámetros con 3B activos por token, que incorpora una ventana de contexto nativa de 1M tokens, una capa MTP (Multi-Token Prediction) de 2B para decodificación especulativa y embeddings n-gram de 20B.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: una arquitectura MoE multimodal con contexto de un millón de tokens, una modificación abliterada que elimina los mecanismos de rechazo del modelo original, y una colección de cuantizaciones GGUF calibradas con importance matrix (imatrix) pensadas para inferencia local en llama.cpp, vLLM y SGLang. Los tags del repositorio mencionan además compatibilidad con cuantización NVFP4 y hardware NVIDIA Blackwell (sm120, GB202, B200, B300), si bien no se detallan cifras de rendimiento asociadas.

El modelo se distribuye bajo licencia Apache 2.0 y está orientado, según el autor, a entornos controlados de investigación y experimentación donde el filtrado de seguridad estándar ha sido eliminado. El repositorio ocupa 785,8 GB e incluye tanto el checkpoint BF16 como múltiples variantes GGUF.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts multimodal (image-text-to-text) con atención dispersa Qwen (QSA), capa MTP y arquitectura híbrida `qwen4exp` (incluye Gated DeltaNet según los tipos de tensor descritos) |
| Parámetros totales | 56.376.690.560 (según safetensors); el autor describe 35B de núcleo + 20B de embeddings n-gram + 2B de capa MTP |
| Parámetros activos | 3B por token |
| Longitud de contexto | 1.000.000 tokens (ventana nativa) |
| Tipos de cuantización | BF16, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, IQ4_XS, IQ4_NL, Q3_K_M, Q3_K_L (lista parcial en la model card); tags mencionan también NVFP4 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (BF16 e cuantizados); el modelo base se publica como Safetensors BF16 en 33 shards |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal con 35B parámetros de núcleo y 3B activos por token, al que se añaden 20B de embeddings n-gram y una capa MTP de 2B. La arquitectura se etiqueta como `qwen4exp` e incorpora atención dispersa Qwen (QSA), capas de Hyper-Connection con pesos de enrutamiento (`output_hc_*`, `hc_*`), expertos compartidos siempre activos (`ffn_*_shexp`), proyecciones de embedding por capa (`ple_key`, `ple_value`), compuertas de estado Gated DeltaNet (`ssm_beta_alpha`) y una tabla de embeddings n-gram por capa (`per_layer_token_embd`). Dispone de un codificador de visión para comprensión de imágenes y de una ventana de contexto nativa de 1M tokens.

La modificación abliterada, realizada por huihui-ai, ortogonaliza las direcciones de rechazo en las capas indexadas de la 3 a la 31, sin emplear TransformerLens. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original. La capa MTP integra decodificación especulativa directamente en los pesos (predice varios tokens futuros en una sola pasada), lo que evita depender de un modelo draft separado. Las cuantizaciones GGUF emplean calibración con importance matrix y overrides `--tensor-type` específicos: los pesos sensibles de enrutamiento Hyper-Connection, los expertos compartidos y las proyecciones de embedding por capa se mantienen en Q8_0; las compuertas Gated DeltaNet en BF16; los embeddings de tokens en Q4_K; la tabla de embeddings n-gram por capa en IQ4_NL (con `blk.1.ple_conv1d` en F16); y la cabeza MTP (`blk.40`) en Q4_K.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 1M tokens.
- Comprensión de imágenes (pipeline image-text-to-text, con codificador de visión).
- Razonamiento con niveles de esfuerzo controlables mediante `reasoning_effort` (desde `xhigh` hasta `low`/`off`).
- Decodificación especulativa integrada mediante Multi-Token Prediction (MTP), sin modelo draft externo.
- Generación en streaming a través de Hugging Face Transformers con `trust_remote_code=True`.
- Comportamiento "uncensored": las direcciones de rechazo han sido eliminadas mediante abliteración.
- Capacidades multilingües limitadas al inglés según la model card.
- No se documenta en la información disponible soporte explícito de tool calling, function calling ni flujos de agentes multi-paso.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el efecto de la abliteración sobre las respuestas de rechazo en un MoE multimodal de gran escala, comparando su comportamiento con el Qwen4 original en entornos controlados.
- Procesamiento de documentos extensos con imágenes: gracias a su ventana de 1M tokens y su codificador de visión, puede analizar informes, manuales técnicos o expedientes completos que combinen texto e imágenes en una sola pasada.
- Inferencia local en estaciones de trabajo: las variantes IQ4_XS (31,3 GB) e IQ4_NL (32,3 GB) permiten ejecutar el modelo en llama.cpp o llama-server sobre hardware con suficiente memoria unificada o VRAM, sin depender de la nube.
- Aceleración de la generación en local: la capa MTP incluida en los GGUF permite decodificación especulativa autónoma, reduciendo la latencia por token en comparación con la decodificación autorregresiva estándar.
- Experimentación con cuantización de precisión mixta: los overrides por tipo de tensor y la calibración imatrix sirven como caso de estudio para preservar la estabilidad numérica en arquitecturas híbridas MoE.
- Despliegue en infraestructura Blackwell: los tags indican compatibilidad con NVFP4 y GPUs sm120 (B200, B300, RTX Pro 6000), lo que permite probar inferencia en FP4 sobre hardware de nueva generación.
- Evaluación comparativa de calidad entre cuantizaciones: la colección de variantes (de IQ3_XXS a BF16) facilita medir la degradación de calidad frente al tamaño de archivo en una misma familia de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada según cuantización: BF16 requiere 113 GB; IQ4_NL, 32,3 GB; IQ4_XS, 31,3 GB; Q3_K_L, 30,4 GB; Q3_K_M, 28,9 GB; IQ3_M, 28,1 GB; IQ3_S, 27,9 GB; IQ3_XS, 27,1 GB; IQ3_XXS, 26,3 GB. Hay que sumar la memoria para el contexto KV, que crece con la ventana utilizada.
- GPU recomendadas: los tags apuntan a NVIDIA Blackwell (sm120, GB202, B200, B300, RTX Pro 6000) para las variantes NVFP4; para GGUF cuantizados se requiere una GPU con VRAM suficiente o memoria unificada (por ejemplo, Apple Silicon con 32 GB o más para las variantes de 4 bits).
- ¿Cabe en GPU de consumo? Las variantes IQ3 e IQ4 (26-32 GB) pueden caber en GPUs de consumo de gama alta con 32 GB o más de VRAM, o en sistemas con memoria unificada; el BF16 no cabe en ninguna GPU de consumo actual.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), vLLM, SGLang, Docker Model Runner y Hugging Face Transformers con `trust_remote_code=True`.
- Latencia y throughput: no disponibles en la información proporcionada; la decodificación especulativa vía MTP debería reducir la latencia por token, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Huihui-Qwen4-35B-A3B-abliterated-GGUF | 56,4B (35B núcleo + 20B n-gram + 2B MTP) | 3B | 1M | Apache 2.0 | GGUF | Abliterado, multimodal, MTP integrado |
| Qwen4-35B-A3B (original) | 35B núcleo | 3B | 1M | no disponible en la información | Safetensors | Modelo base sin abliterar; filtrado de seguridad estándar |
| Huihui-Qwen4-35B-A3B-abliterated (Safetensors) | 56,4B | 3B | 1M | Apache 2.0 | Safetensors BF16 (33 shards) | Misma modificación abliterada, sin cuantizar |

No se dispone de datos de benchmarks que permitan comparar el rendimiento relativo frente a estas u otras alternativas.

## Limitaciones y advertencias

- Modelo abliterado: se han eliminado los mecanismos de rechazo, por lo que puede generar contenido que el modelo original bloquearía. El autor lo restringe a entornos controlados de investigación.
- Riesgo de alucinación: no se documentan evaluaciones de fidelidad factual; al ser un derivado cuantizado, la degradación adicional de las variantes de 3 bits puede aumentar los errores.
- Idiomas: solo se declara inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Contexto de 1M tokens: la memoria KV necesaria para explotar la ventana completa puede exceder con creces la VRAM disponible en GPUs de consumo.
- Cuantizaciones de 3 bits (IQ3_XXS, IQ3_XS): el propio autor las describe como de menor calidad; no se recomiendan para producción sensible a la precisión.
- Licencia Apache 2.0: permite uso comercial, pero la ausencia de filtrado de seguridad traslada al desplegador la responsabilidad sobre el contenido generado.
- Compatibilidad NVFP4 y Blackwell: solo está indicada mediante tags, sin datos de rendimiento ni validación publicada en la información disponible.
- El repositorio ocupa 785,8 GB, lo que exige planificación de almacenamiento si se descargan varias variantes.

## Enlaces

- Repositorio GGUF: https://huggingface.co/prithivMLmods/Huihui-Qwen4-35B-A3B-abliterated-GGUF
- Modelo base abliterado: https://huggingface.co/huihui-ai/Huihui-Qwen4-35B-A3B-abliterated
- Modelo original de Alibaba: https://huggingface.co/Qwen/Qwen4-35B-A3B (referenciado en la model card)
- Archivo BF16 GGUF: https://huggingface.co/prithivMLmods/Huihui-Qwen4-35B-A3B-abliterated-GGUF/blob/main/Huihui-Qwen4-35B-A3B-abliterated.BF16.gguf
- Variante IQ4_NL: https://huggingface.co/prithivMLmods/Huihui-Qwen4-35B-A3B-abliterated-GGUF/blob/main/IQ-GGUF/Huihui-Qwen4-35B-A3B-abliterated.IQ4_NL.gguf
- Variante IQ4_XS: https://huggingface.co/prithivMLmods/Huihui-Qwen4-35B-A3B-abliterated-GGUF/blob/main/IQ-GGUF/Huihui-Qwen4-35B-A3B-abliterated.IQ4_XS.gguf
