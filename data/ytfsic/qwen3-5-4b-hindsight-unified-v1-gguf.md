# ytfsic/Qwen3.5-4B-Hindsight-Unified-v1-GGUF

## Resumen

Qwen3.5-4B-Hindsight-Unified-v1-GGUF es una cuantizacion GGUF del modelo afinado ytfsic/Qwen3.5-4B-Hindsight-Unified-v1, un fine-tune de Qwen/Qwen3.5-4B orientado especificamente a tareas de memoria de agentes: extraccion de hechos, extraccion de entidades y consolidacion de memoria con salida estructurada en JSON. Lo desarrolla el usuario ytfsic y se distribuye bajo licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

El modelo hereda la arquitectura Qwen3.5 con atencion hibrida DeltaNet (tag hybrid-deltanet) y cuenta con 4.205.751.296 parametros totales. Esta publicado en formato GGUF con cuantizaciones generadas mediante imatrix, pensado para su despliegue en llama.cpp, Ollama y LM Studio, lo que facilita su ejecucion en hardware de consumo. El modelo es bilingue ingles-portugues.

Es relevante ahora porque cubre un nicho concreto dentro de los pipelines de agentes: la capa de memoria persistente. El propio autor advierte en la model card que esta version v1 presenta problemas de calidad en las memorias generadas (JSON valido pero contenido inexacto) y recomienda migrar a la version v2 basada en LFM3 1.7B, por lo que esta ficha debe leerse como referencia de una version descatalogada para nuevas instalaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Qwen3.5 con atencion hibrida DeltaNet (tag hybrid-deltanet) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con cuantizaciones generadas mediante imatrix (niveles concretos no disponibles) |
| Idiomas soportados | Ingles (en) y portugues (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 13,7 GB) |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.5-4B, un transformer de 4.200 millones de parametros con atencion hibrida DeltaNet, segun la etiqueta hybrid-deltanet de la model card. Sobre esa base, el autor ha aplicado un fine-tune orientado a tareas de Hindsight: extraccion de hechos, extraccion de entidades y consolidacion de memoria, con enfasis en la produccion de salida estructurada en JSON valido.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card unicamente documenta que el autor evaluo la estructura de la salida en la v1 y que, en pruebas posteriores, detecto que el modelo podia devolver JSON valido con memorias inexactas, lo que motivo el rediseno de la version v2 con evaluacion conjunta de estructura y calidad de respuesta (200 prompts de sintesis Hindsight en ingles y portugues, todos estructuralmente validos en Q8_0).

## Capacidades

- Generacion de texto conversacional (pipeline text-generation).
- Extraccion de hechos (fact extraction) a partir de conversaciones o documentos.
- Extraccion de entidades (entity extraction).
- Consolidacion de memoria (memory consolidation) para agentes con memoria persistente.
- Salida estructurada en JSON, orientada a escritura programatica en almacenes de memoria.
- Capacidades bilingues en ingles y portugues.
- Integracion con llama.cpp, Ollama y LM Studio mediante formato GGUF.
- Soporte de tool calling y modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Memoria de agentes conversacionales: el modelo extrae hechos y entidades de cada turno y los consolida en un almacen persistente, de modo que el agente recupere contexto entre sesiones sin reenviar todo el historial.
- Construccion de bases de conocimiento personalizadas: a partir de transcripciones o documentos, genera registros JSON con entidades y relaciones que se indexan en un sistema de recuperacion.
- Sincronizacion de memorias entre sesiones: consolida memorias duplicadas o contradictorias antes de escribirlas, reduciendo el ruido en el almacen.
- Preprocesado para RAG: convierte texto libre en hechos estructurados que alimentan un indice vectorial o una base de datos relacional.
- Asistentes en portugues e ingles: al ser bilingue, cubre flujos de atencion al cliente o productividad en ambos idiomas con la misma instancia.
- Prototipado local en hardware de consumo: al ser un GGUF de 4B, permite probar el pipeline completo de memoria en un portatil con Ollama o LM Studio antes de escalar a produccion.
- Enriquecimiento de CRM: extrae nombres, fechas e importes de correos o notas y los estructura para su insercion en el sistema, con revision humana previa dada la advertencia del autor sobre exactitud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una evaluacion interna de la version v2 (200 prompts, 200 respuestas Q8_0 estructuralmente validas, preferencia de un juez automatico de 105 frente a 44 del modelo frontier y 51 empates), que no corresponde a esta version v1 ni constituye un benchmark estandar.

## Requisitos de hardware

- VRAM estimada: no disponible con precision al no detallarse los niveles de cuantizacion; para un modelo de 4,2B en GGUF, las cuantizaciones de 4 bits suelen requerir del orden de 3 GB y las de 8 bits en torno a 5 GB, sin contar el contexto.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: previsiblemente si, dado el tamano del modelo y el formato GGUF, aunque el fabricante no lo confirma.
- Opciones de despliegue: llama.cpp, Ollama y LM Studio (segun los tags de la model card).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-Hindsight-Unified-v1-GGUF | 4,2B | no disponible | Memoria de agentes, JSON estructurado | Apache 2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-4B | 4,2B | no disponible | Modelo base generalista | Apache 2.0 | Hugging Face |
| ytfsic/LFM3-1.7B-Hindsight-Unified-v2-GGUF | 1,7B | no disponible | Memoria de agentes, sucesor recomendado | Ver licencia de v2 | GGUF en Hugging Face |

La comparativa con modelos de terceros de la misma categoria no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- El autor declara explicitamente que la v1 puede devolver JSON valido con memorias inexactas y que ya no la recomienda para escritura de memoria; recomienda migrar a la v2.
- Riesgo de alucinacion en hechos extraidos: la model card aconseja revisar nombres, fechas e importes antes de escribirlos en memoria.
- Cobertura linguistica limitada a ingles y portugues; el castellano no figura entre los idiomas soportados.
- Longitud de contexto no documentada, lo que impide planificar su uso con historiales largos.
- Niveles de cuantizacion no detallados en la informacion disponible.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene verificar la licencia de la version v2 antes de adoptarla, ya que el autor remite a un fichero LICENSE distinto.
- Modelo descatalogado para nuevas instalaciones: la pagina se mantiene solo para que los enlaces antiguos sigan funcionando.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ytfsic/Qwen3.5-4B-Hindsight-Unified-v1-GGUF
- Modelo base del fine-tune: https://huggingface.co/ytfsic/Qwen3.5-4B-Hindsight-Unified-v1
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen3.5-4B
- Version recomendada v2: https://huggingface.co/ytfsic/LFM3-1.7B-Hindsight-Unified-v2-GGUF
- Coleccion de formatos de v2: https://huggingface.co/ytfsic/collections/ytfsic/hindsight-unified-v2-6b1da37e09012bdd9f220a5c
