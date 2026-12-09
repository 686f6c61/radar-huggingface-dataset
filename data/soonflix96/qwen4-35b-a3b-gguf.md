# soonflix96/Qwen4-35B-A3B-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal multimodal (texto e imagen) desarrollado por Alibaba Qwen, perteneciente a la serie abierta Qwen4. Se trata de un modelo de mezcla de expertos (MoE) de gran eficiencia: 35.000 millones de parametros totales con solo 3.000 millones activos por token, a los que se suman 20.000 millones de parametros en embeddings n-gram y 2.000 millones en un modulo MTP (multi-token prediction). La arquitectura combina atencion lineal (Gated DeltaNet) con atencion dispersa (Qwen Sparse Attention), lo que reduce drasticamente la huella de cache KV y permite una ventana de contexto nativa de 1.048.576 tokens.

El modelo esta disenado para cargas de trabajo agenticas de largo horizonte: tareas que requieren muchos pasos de razonamiento, uso de herramientas y coherencia sostenida sobre contextos muy largos. Incorpora ademas un codificador de vision, lo que lo habilita para tareas image-text-to-text, y mejoras de eficiencia de tokens que reducen el numero de rondas de interaccion y la longitud del razonamiento por ronda.

Esta ficha concreta corresponde a la publicacion `soonflix96/Qwen4-35B-A3B-GGUF`, una cuantizacion GGUF del modelo base `Qwen/Qwen4-35B-A3B` generada con la herramienta Unsloth (Dynamic v3.1), pensada para inferencia local y autoalojada. El repositorio ocupa 743,7 GB y no registra descargas ni likes en el momento de la consulta. La licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal hibrido: Gated DeltaNet (atencion lineal) + Qwen Sparse Attention + MoE, con encoder de vision y embeddings n-gram |
| Parametros totales | 35B (activos) + 20B n-gram + 2B MTP; 56.376.690.560 parametros en safetensors |
| Parametros activos | 3B por token (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens nativo |
| Tipos de cuantizacion | GGUF (Unsloth Dynamic v3.1, incluye variante de 3 bits); el resto de niveles no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de cuantizacion); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo emplea un layout hibrido de 40 capas organizado en 10 bloques de la forma 3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE). La Gated DeltaNet usa 32 cabezas de atencion lineal para V y 16 para QK, con dimension de cabeza 128. La Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV, dimension de cabeza 256, RoPE de 64 dimensiones y un indexador MQA con 4 cabezas de query y 1 cabeza de clave compartida, con un presupuesto de 512 bloques o 2048 tokens. La capa MoE contiene 256 expertos con dimension intermedia 512, de los que se activan 8 enrutados mas 1 compartido. La dimension oculta es 2048 y el vocabulario de 248.320 tokens (con padding).

Una innovacion destacable son los embeddings n-gram: 10 millones de bigramas y trigramas insertados en la capa 2, que mejoran la calidad sin coste adicional de computo ni memoria de acelerador. El modulo MTP (multi-token prediction) de una capa, entrenado con multiples pasos, habilita decodificacion especulativa opcional integrada en cada cuantizacion para acelerar la inferencia. El modelo se entrena en dos fases (pre-entrenamiento y post-entrenamiento); el detalle de volumen de tokens, composicion del dataset y tecnicas de alineacion (RLHF/DPO) no esta disponible en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento multi-paso con niveles de esfuerzo de razonamiento claramente separados y thinking mas conciso.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante encoder de vision.
- Generacion de codigo, incluido codigo para entregables visuales: desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agenticas de largo horizonte: ejecucion sostenida de tareas con multiples rondas de interaccion.
- Eficiencia de tokens mejorada: menos rondas por tarea y razonamiento mas corto por ronda.
- Contexto extremadamente largo (1.048.576 tokens) apto para documentos y sesiones de trabajo prolongadas.
- Decodificacion especulativa mediante MTP opcional para acelerar la inferencia.
- Soporte multilingue: no disponible en detalle.
- Soporte de tool calling / function calling: no confirmado explicitamente en la informacion disponible.

## Casos de uso

- Agentes de codigo de largo horizonte: el modelo puede mantener una sesion de refactorizacion o desarrollo sobre un repositorio completo gracias a su ventana de 1M tokens y a su capacidad de razonamiento multi-paso sostenido.
- Desarrollo frontend y entregables visuales: con encoder de vision y entrenamiento especifico en frontend, 3D y game development, puede generar y revisar interfaces a partir de capturas o especificaciones visuales.
- Analisis de documentos extensos: resumen, extraccion y preguntas sobre libros, expedientes o bases de conocimiento de cientos de miles de tokens sin truncamiento.
- Asistencia de conocimiento profesional: tareas de productividad sostenida (investigacion, redaccion tecnica, analisis) donde la eficiencia de tokens reduce el coste por tarea completada.
- Despliegue local y autoalojado: la cuantizacion GGUF Dynamic v3.1 y el offload del Engram a SSD permiten ejecutar una variante de 3 bits en tan solo 18 GB de RAM, util para entornos con hardware limitado.
- Procesamiento multimodal por lotes: clasificacion y descripcion de imagenes junto a texto en pipelines image-text-to-text.
- Inferencia de bajo coste en produccion: con solo 3B parametros activos por token, el coste de computo por token es bajo en comparacion con modelos densos de tamano equivalente, adecuado para servicios de alta concurrencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que los resultados de Qwen4-35B-A3B estan pendientes de finalizacion y se actualizaran en esa seccion.

## Requisitos de hardware

- VRAM/RAM estimada: la variante de 3 bits puede ejecutarse con 18 GB de RAM gracias al offload del Engram (embeddings n-gram) a SSD; el resto de niveles de cuantizacion no esta detallado.
- El repositorio completo ocupa 743,7 GB, por lo que conviene descargar solo el archivo GGUF del nivel deseado.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: la variante de 3 bits esta pensada para equipos con 18 GB de RAM, lo que sugiere viabilidad en hardware de consumo; no se especifican modelos concretos.
- Opciones de despliegue: llama.cpp y la aplicacion Unsloth Desktop (con gestion automatizada del offload del Engram). Otros motores (vLLM, TGI, Ollama) no estan confirmados para esta cuantizacion.
- Latencia y throughput: no disponible. El modelo incorpora MTP opcional para decodificacion especulativa, que acelera la inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (este) | 35B + 20B n-gram + 2B MTP | 3B | 1.048.576 | Apache 2.0 | Pesos abiertos (GGUF y base) |
| Qwen4-Max | no disponible | no disponible | no disponible | no disponible | Flagship de la serie Qwen4, no disponible como pesos abiertos |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks oficiales aun no se han publicado, por lo que no es posible validar el rendimiento real frente a alternativas.
- El repositorio no registra descargas ni likes; es una cuantizacion de terceros (soonflix96) y no una publicacion oficial de Qwen.
- El modelo base tiene 56.376.690.560 parametros en safetensors, muy por encima de los 35B nominales, debido a los embeddings n-gram y al modulo MTP; esto afecta al almacenamiento y a la gestion de memoria.
- El offload del Engram a SSD introduce dependencia de almacenamiento rapido y puede afectar a la latencia si el SSD no es suficientemente veloz.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan tasas especificas.
- Sesgos conocidos: no disponible.
- Idiomas soportados: no disponible, lo que limita la evaluacion de cobertura multilingue.
- Aunque la licencia es Apache 2.0 y permite uso comercial, conviene verificar las condiciones del modelo base y de la cuantizacion antes de produccion.
- La compatibilidad con motores de inferencia distintos de llama.cpp y Unsloth Desktop no esta confirmada.

## Enlaces

- Repositorio Hugging Face de la cuantizacion: https://huggingface.co/soonflix96/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Blog de Qwen4-35B-A3B: https://qwen.ai/blog?id=qwen4-35b-a3b
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Guia de ejecucion de Qwen4 en Unsloth: https://unsloth.ai/docs/models/qwen4
- Guia de GGUF dinamicos de Unsloth: https://unsloth.ai/docs/basics/dynamic-3.0-ggufs
- Guia de MTP (decodificacion especulativa): https://unsloth.ai/docs/models/qwen4#mtp-speculative-decoding
- Guia del Engram: https://unsloth.ai/docs/models/qwen4#mix-n-match-the-engram
- Repositorio de Unsloth: https://github.com/unslothai/unsloth/
- Aplicacion Unsloth Desktop: https://unsloth.ai/docs/desktop
- Discord de Unsloth: https://discord.gg/unsloth
