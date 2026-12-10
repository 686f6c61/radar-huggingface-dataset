# Waffuru/Qwen4-35B-A3B-mlx-affine-4bit-f16

## Resumen

Waffuru/Qwen4-35B-A3B-mlx-affine-4bit-f16 es una cuantizacion de 4 bits en formato MLX affine del modelo base Qwen/Qwen4-35B-A3B, un modelo multimodal de tipo image-text-to-text con arquitectura MoE (Mixture of Experts) desarrollado por el equipo Qwen de Alibaba. Esta version concreta la publica el usuario Waffuru y su proposito es permitir la ejecucion del modelo en hardware Apple Silicon que emula BF16 (generaciones M1 a M3), cargando los pesos directamente en FP16 sin conversion en tiempo de carga.

El modelo base combina un decoder de texto con arquitectura MoE y una torre de vision, e incorpora innovaciones como Multi-Token Prediction (MTP), hyper-connections y tablas de Per-Layer N-gram Embedding (PLE). Segun los safetensors, el checkpoint cuantizado contiene 56.823.198.064 parametros totales, aunque la nomenclatura del modelo (35B-A3B) sugiere 35 mil millones de parametros totales con aproximadamente 3 mil millones activos por token; la discrepancia entre ambas cifras no se explica en la informacion disponible.

La relevancia de esta ficha radica en que ofrece una via practica para desplegar un modelo multimodal MoE de gran tamano en equipos de consumo Apple, con un peso total de unos 32,64 GB repartidos en 8 shards de safetensors, bajo licencia Apache 2.0, lo que facilita su uso comercial y su integracion en flujos de trabajo locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con MTP, hyper-connections y PLE |
| Parametros totales | 56.823.198.064 (segun safetensors); nomenclatura del modelo indica 35B-A3B |
| Parametros activos | Aproximadamente 3B (inferido de la nomenclatura A3B; no confirmado en la model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit affine (bits=4, group_size=64), escalas y sesgos en FP16; pesos no cuantizados en FP16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX), 8 shards, 2.674 tensores |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) con un decoder de texto y una torre de vision, lo que lo convierte en un modelo multimodal capaz de procesar imagenes y texto. La model card de esta cuantizacion menciona componentes especificos: proyecciones de hyper-connection, un indexador QSA, cabezas de Multi-Token Prediction (MTP) y 16 tablas de Per-Layer N-gram Embedding (PLE) por cabeza, que constituyen aproximadamente 10,2 GB del total del checkpoint. Tambien se referencian capas GDN (probablemente Gated DeltaNet u otro mecanismo de atencion lineal) con pesos conv1d y parametros A_log/dt_bias.

La cuantizacion realizada por Waffuru aplica 4-bit affine con group_size=64 a las proyecciones lineales del decoder de texto, embeddings, lm_head, expertos enrutados y compartidos del MoE, proyecciones de hyper-connection, indexador QSA, cabezas MTP y las tablas PLE. Se mantienen en FP16 las puertas del router MoE, los pesos RMSNorm (con el termino 1+w plegado), los pesos conv1d de GDN/PLE, A_log/dt_bias y toda la torre de vision. El autor verifica que los 1.992 tensores float16 son finitos, sin overflow, Inf ni NaN. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto conversacional multi-turno, con soporte de plantilla de chat (chat_template.jinja incluida).
- Procesamiento de imagenes y texto (pipeline image-text-to-text), lo que permite tareas de vision-lenguaje como descripcion de imagenes o respuesta a preguntas visuales.
- Razonamiento multi-paso y decodificacion con Multi-Token Prediction (MTP), que puede acelerar la generacion especulativa.
- Capacidades de codigo y matematicas propias del modelo base Qwen4 (no detalladas en la informacion disponible).
- Soporte de tool calling / function calling: no confirmado en la informacion disponible.
- Capacidades de agente: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Modo thinking: no confirmado en la informacion disponible.

## Casos de uso

- Asistente conversacional local en Apple Silicon: el modelo puede gestionar dialogos multi-turno en un Mac con chip M1-M3 gracias a la cuantizacion MLX de 4 bits y a la carga zero-copy en FP16, sin necesidad de GPU dedicada.
- Analisis de imagenes en local: al ser un modelo image-text-to-text, permite describir capturas de pantalla, diagramas o fotografias y responder preguntas sobre ellas sin enviar datos a la nube, util para entornos con requisitos de privacidad.
- Prototipado de aplicaciones multimodales: desarrolladores pueden integrar el modelo via la herramienta Butter (comando `wbutter generate`) para validar flujos de vision-lenguaje antes de migrar a infraestructura con BF16 nativo.
- Generacion de documentacion tecnica a partir de imagenes: el modelo puede recibir diagramas de arquitectura o esquemas y producir explicaciones textuales, aprovechando la torre de vision mantenida en FP16.
- Investigacion en eficiencia de inferencia: sirve como banco de pruebas para estudiar el impacto de la cuantizacion 4-bit affine con group_size=64 en un MoE multimodal, comparando con la variante BF16 del mismo autor.
- Despliegue en estaciones de trabajo Apple para tareas de accesibilidad: transcripcion y descripcion de contenido visual en tiempo real en entornos sin conectividad, gracias a la licencia Apache 2.0 que permite uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el checkpoint ocupa aproximadamente 32,64 GB en disco; en memoria unificada se requiere un espacio similar mas overhead de contexto y activaciones, por lo que se recomienda al menos 48 GB de memoria unificada para un uso comodo.
- GPU recomendadas: Apple Silicon M1-M3 (Apple7-Apple8) por la emulacion BF16 y la carga zero-copy en FP16; para M4/M5 y NVIDIA Ampere+ existe la variante BF16 del mismo autor.
- Cabe en GPU de consumo: si, en equipos Apple con memoria unificada suficiente (Mac Studio, MacBook Pro de gama alta); no se indica compatibilidad con GPUs NVIDIA consumer en esta variante.
- Opciones de despliegue: MLX y la herramienta Butter (`wbutter generate`); no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Waffuru/Qwen4-35B-A3B-mlx-affine-4bit-f16 | 56,8B totales (nominal 35B-A3B) | No disponible | MLX safetensors 4-bit | Apache 2.0 | Hugging Face |
| Waffuru/Qwen4-35B-A3B-mlx-affine-4bit-bf16 | Mismo modelo base | No disponible | MLX safetensors 4-bit BF16 | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B | No disponible | Safetensors sin cuantizar | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- La cuantizacion 4-bit puede degradar la calidad respecto al modelo base, especialmente en tareas de razonamiento complejo o vision; no se aportan metricas de degradacion.
- Existe una discrepancia entre los 56,8B parametros de los safetensors y la nomenclatura 35B-A3B; conviene verificar el conteo real antes de dimensionar infraestructura.
- El modelo esta disenado para hardware Apple que emula BF16; en otras plataformas puede requerir la variante BF16 o conversion manual.
- No se dispone de informacion sobre sesgos, idiomas soportados ni tasas de alucinacion del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el autor de la cuantizacion no ofrece garantias sobre el comportamiento en produccion.
- El uso de MTP y decodificacion especulativa requiere soporte en el runtime (Butter con `WBUTTER_SPEC_EXEC=1`); otros runtimes pueden no aprovecharlo.
- Solo 120 descargas y 0 likes en el momento de la consulta: comunidad pequena, sin validacion externa documentada.

## Enlaces

- Hugging Face: https://huggingface.co/Waffuru/Qwen4-35B-A3B-mlx-affine-4bit-f16
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante BF16 del mismo autor: https://huggingface.co/Waffuru/Qwen4-35B-A3B-mlx-affine-4bit-bf16
