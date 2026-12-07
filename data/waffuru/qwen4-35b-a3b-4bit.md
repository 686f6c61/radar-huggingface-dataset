# Waffuru/Qwen4-35B-A3B-4bit

## Resumen

Waffuru/Qwen4-35B-A3B-4bit es una cuantizacion de 4 bits del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario Waffuru. Se trata de una version optimizada para MLX, el framework de inferencia de Apple para chips de la familia M, que reduce el peso del modelo original a aproximadamente 32,2 GB mediante cuantizacion afin de 4 bits con escalas y sesgos en BF16. El modelo base es un transformer MoE (mezcla de expertos) de Qwen con capacidades multimodales imagen-texto, disenado para tareas conversacionales y de generacion.

La relevancia de esta ficha radica en que permite ejecutar un modelo de gran tamano en hardware de consumo de Apple, algo impensable con los pesos originales en BF16. La cuantizacion preserva en BF16 los componentes criticos (router de expertos, RMSNorm, capa de vision, convoluciones y parametros de control) y solo cuantiza las proyecciones lineales, embeddings y tablas de expertos, lo que busca minimizar la perdida de calidad.

El modelo cuenta con 55.964.573.296 parametros totales segun los safetensors, aunque la nomenclatura "35B-A3B" sugiere 35 mil millones de parametros totales con 3 mil millones activos por token (arquitectura MoE). Esta discrepancia no se explica en la informacion disponible y conviene tratarla con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) multimodal imagen-texto |
| Parametros totales | 55.964.573.296 (segun safetensors); la nomenclatura indica 35B |
| Parametros activos | 3B (segun nomenclatura A3B; no confirmado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit affine MLX (bits=4, group_size=64, escalas/sesgos BF16); existe variante f16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (8 shards, MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) con router de compuertas, expertos enrutados y expertos compartidos. La model card de la cuantizacion menciona componentes especificos: proyecciones de hiper-conexion, proyecciones del indexador QSA, tablas de Per-Layer N-gram Embedding (PLE) por cabeza (16 tablas) y modulos GDN (probablemente Gated Delta Net) con pesos conv1d y parametros A_log/dt_bias. Tambien incluye una torre de vision (model.vision_tower.*) que se mantiene en BF16, lo que confirma su naturaleza multimodal.

La cuantizacion de Waffuru aplica 4 bits afines con group_size=64 a las proyecciones lineales del decodificador de texto, embeddings, lm_head, expertos MoE enrutados y compartidos, proyecciones de hiper-conexion, proyecciones del indexador QSA y las 16 tablas PLE. Se mantienen en BF16 el router de expertos, los pesos RMSNorm (con el truco 1+w), las convoluciones GDN/PLE, A_log (en F32), dt_bias y toda la torre de vision. No se dispone de informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Procesamiento de imagenes y texto combinados (pipeline image-text-to-text), gracias a la torre de vision integrada.
- Razonamiento y respuesta a instrucciones en formato chat (chat_template incluido).
- Arquitectura MoE con expertos enrutados y compartidos, orientada a eficiencia computacional.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades multilingues: no disponible en la informacion.
- Modo thinking: no disponible en la informacion.

## Casos de uso

- Asistente conversacional local en Mac: gracias a la cuantizacion MLX de ~32 GB, se puede ejecutar en equipos Apple con memoria unificada suficiente (por ejemplo, M4 Max con 64 GB o superior) para mantener conversaciones multi-turno sin conexion a la nube.
- Analisis de imagenes y documentos: al ser un modelo image-text-to-text, permite describir imagenes, extraer informacion de capturas o responder preguntas sobre contenido visual en un flujo local.
- Prototipado de aplicaciones multimodales en macOS: el formato MLX y la libreria Butter facilitan la integracion en herramientas nativas de Apple sin necesidad de GPU dedicada.
- Investigacion sobre cuantizacion: sirve como referencia para estudiar el impacto de cuantizar un MoE multimodal a 4 bits manteniendo componentes criticos en BF16.
- Generacion de codigo y texto tecnico: aunque no se confirman capacidades especificas de codigo, la naturaleza del modelo base Qwen sugiere utilidad en tareas de programacion; conviene validarlo empiricamente.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse localmente, los datos no salen del dispositivo, lo que resulta adecuado para prototipos con informacion sensible.
- Evaluacion comparativa de variantes de cuantizacion (bf16 vs f16) en hardware Apple M1-M3 frente a M4/M5.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 32,2 GB de pesos mas overhead de contexto y activaciones; se recomienda al menos 40-48 GB de memoria unificada para uso comodo.
- GPU recomendadas: Apple Silicon con soporte nativo BF16 (M4/M5) para la variante bf16; M1-M3 deben usar la variante f16 para evitar conversion en carga. En NVIDIA Ampere o superior tambien es adecuado el BF16, aunque MLX esta orientado a Apple.
- Cabe en GPU de consumo: si, en equipos Apple con memoria unificada de 48 GB o mas (por ejemplo, M4 Max 64 GB). No cabe en GPUs de consumo con 24 GB o menos.
- Opciones de despliegue: libreria MLX y la herramienta Butter (comando wbutter). No se mencionan vLLM, llama.cpp ni Ollama para este formato.
- Latencia y throughput: no disponible en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Waffuru/Qwen4-35B-A3B-4bit | 55,96B (nominal 35B) | no disponible | Apache 2.0 | safetensors MLX 4-bit | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B (nominal) | no disponible | Apache 2.0 | safetensors BF16 | Hugging Face |
| Waffuru/Qwen4-35B-A3B-mlx-affine-4bit-f16 | 55,96B (nominal 35B) | no disponible | Apache 2.0 | safetensors MLX 4-bit F16 | Hugging Face |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de informacion sobre modelos alternativos de la misma categoria en los datos proporcionados.

## Limitaciones y advertencias

- La cuantizacion a 4 bits puede degradar la calidad respecto al modelo original en BF16, especialmente en tareas de razonamiento complejo o generacion de codigo.
- La discrepancia entre los 55,96B parametros reales y los 35B nominales de la nomenclatura no se explica; conviene verificar el comportamiento real del modelo.
- No se dispone de informacion sobre sesgos, alucinacion o limitaciones de idioma del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los terminos del modelo base Qwen4-35B-A3B por si hubiera condiciones adicionales.
- El modelo esta optimizado para MLX y hardware Apple; en otras plataformas el rendimiento puede no ser optimo o requerir conversion.
- La variante bf16 requiere hardware con soporte nativo BF16; en M1-M3 se debe usar la variante f16 para evitar penalizacion en carga.
- No hay informacion sobre tool calling, agentes o modo thinking, por lo que no se deben asumir estas capacidades en produccion sin validacion previa.

## Enlaces

- Hugging Face: https://huggingface.co/Waffuru/Qwen4-35B-A3B-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante f16: https://huggingface.co/Waffuru/Qwen4-35B-A3B-mlx-affine-4bit-f16
- Repositorio del modelo base (revision): c06f0c19d9411aba77f8d5948f69ae825c7161cb
