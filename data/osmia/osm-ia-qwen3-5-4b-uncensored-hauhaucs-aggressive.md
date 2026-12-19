# OSMIA/OSM-IA-Qwen3.5-4B-Uncensored-HauhauCS-Aggressive

## Resumen

OSM-IA-Qwen3.5-4B-Uncensored-HauhauCS-Aggressive es una re-subida (reupload) realizada por el usuario OSMIA del modelo Qwen3.5-4B-Uncensored-HauhauCS-Aggressive publicado por HauhauCS. Se trata de un ajuste del modelo base Qwen3.5-4B de Alibaba (familia Qwen) en el que se han eliminado los mecanismos de rechazo (refusals) del modelo original, manteniendo, segun el autor, las capacidades intactas. El modelo se distribuye unicamente en formato GGUF, con cuantizaciones desde BF16 hasta Q4_K_M, y con un codificador de vision separado (mmproj) para entrada multimodal.

Arquitectura relevante: 4B parametros densos, 32 capas, arquitectura hibrida que combina Gated DeltaNet (atencion lineal) con atencion softmax completa en proporcion 3:1, contexto nativo de 262K tokens extensible a 1M con YaRN, soporte nativo de texto, imagen y video, y prediccion multi-token (MTP). La licencia declarada es Apache 2.0.

Es relevante ahora porque es un ejemplo de la tendencia de modelos "uncensored" derivados de modelos frontier de codigo abierto, y porque la arquitectura Qwen3.5 introduce atencion lineal hibrida que reduce el coste de contexto largo. No obstante, el repositorio no tiene descargas ni likes y la informacion tecnica disponible proviene unicamente de la model card del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: Gated DeltaNet (atencion lineal) + atencion softmax completa (ratio 3:1) |
| Parametros totales | 4.205.751.296 (~4,2B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 262K nativos, extensible a 1M con YaRN |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q4_K_M |
| Idiomas soportados | Ingles, chino, multilingue (201 idiomas segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (unico formato distribuido) |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-4B emplea una arquitectura hibrida que intercala capas de Gated DeltaNet (una forma de atencion lineal con estado recurrente) y capas de atencion softmax estandar en proporcion 3:1. Esta combinacion permite manejar contextos muy largos (262K nativos, 1M con YaRN) con un coste computacional subcuadratico en las capas lineales. El modelo es denso (4,2B parametros), con 32 capas, vocabulario de 248K tokens y soporte nativo multimodal (texto, imagen y video) mediante un codificador de vision separado (mmproj). Incluye soporte de prediccion multi-token (MTP).

El ajuste "Uncensored-HauhauCS-Aggressive" es un fine-tuning o modificacion sobre el modelo base orientado a eliminar los rechazos (refusals). La model card afirma "0/465 refusals" y que no hubo cambios en datasets ni capacidades, aunque no se proporcionan detalles sobre el metodo de entrenamiento (tipo de dataset, uso de RLHF/DPO, numero de tokens de ajuste). Tampoco se especifican los datos de entrenamiento del modelo base Qwen3.5-4B en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en modo thinking y non-thinking (temperaturas recomendadas distintas para cada modo).
- Razonamiento y cadenas de pensamiento (thinking mode por defecto, segun la model card).
- Capacidad multimodal nativa: entrada de texto, imagen y video mediante el codificador mmproj.
- Soporte multilingue amplio (201 idiomas segun la model card; tags oficiales: en, zh, multilingual).
- Prediccion multi-token (MTP) para acelerar la generacion.
- Contexto largo: 262K tokens nativos, extensible a 1M con YaRN.
- Eliminacion de rechazos: el modelo no rechaza prompts (variante "Aggressive"), aunque puede anadir avisos breves al final de la respuesta.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible explicitamente, aunque el thinking mode sugiere capacidad de razonamiento multi-paso.
- Capacidades de codigo y matematicas: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar el comportamiento de modelos sin mecanismos de rechazo, comparando respuestas con el Qwen3.5-4B original en tareas sensibles.
- Analisis de contenido multimodal: gracias al codificador de vision (mmproj) y al contexto de 262K tokens, puede procesarse documentacion extensa con imagenes o video para extraccion de informacion.
- Procesamiento de documentos largos: el contexto nativo de 262K tokens (y 1M con YaRN) permite resumir o analizar libros, expedientes o bases de codigo completas sin fragmentacion.
- Generacion de contenido creativo sin restricciones: escritura de ficcion, guiones o contenido editorial donde los filtros de seguridad del modelo base resultan limitantes.
- Asistencia conversacional multilingue: con 201 idiomas declarados y vocabulario de 248K tokens, puede atender consultas en ingles, chino y otros idiomas.
- Despliegue local en hardware consumer: las cuantizaciones Q4_K_M (2,6 GB) y Q6_K (3,3 GB) permiten ejecutar el modelo en GPUs consumer mediante llama.cpp, LM Studio, Jan o koboldcpp.
- Experimentacion con arquitecturas hibridas de atencion lineal: util para investigadores que quieran evaluar el rendimiento de Gated DeltaNet en tareas de contexto largo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo declara "0/465 refusals" como metrica de censura, sin datos de MMLU, HumanEval, GSM8K ni comparativas cuantitativas.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: BF16 ~7,9 GB; Q8_0 ~4,2 GB; Q6_K ~3,3 GB; Q4_K_M ~2,6 GB. A estos valores hay que sumar el codificador de vision mmproj (~645 MB en BF16) si se usa entrada multimodal.
- GPU recomendadas: para BF16, GPUs con 16 GB o mas (RTX 4090, A100, H100). Para Q4_K_M, cabe en GPUs consumer de 6-8 GB (RTX 3060, RTX 4060, etc.).
- Cabe en GPU consumer: si, en cuantizaciones Q4_K_M y Q6_K.
- Opciones de despliegue: llama.cpp, LM Studio, Jan, koboldcpp. Para produccion y alto throughput, la model card recomienda vLLM, SGLang o KTransformers.
- Latencia y throughput estimados: no disponible.
- Nota: la model card advierte que la arquitectura Qwen3.5 es nueva (released 2026-03-02) y que el soporte en llama.cpp es reciente, por lo que se requiere una build actualizada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| OSM-IA-Qwen3.5-4B-Uncensored-HauhauCS-Aggressive | 4,2B densos | 262K (1M YaRN) | Si (texto, imagen, video) | Apache 2.0 | GGUF |
| Qwen3.5-4B (base) | 4,2B densos | 262K (1M YaRN) | Si | Apache 2.0 | No disponible en esta ficha |
| Qwen3.5-9B-Uncensored-HauhauCS-Aggressive | ~9B (segun nombre) | No disponible | No disponible | No disponible | GGUF (segun enlace) |

La comparativa con otros modelos de la misma categoria (modelos uncensored de ~4B) no esta disponible en la informacion proporcionada. El modelo base Qwen3.5-4B es el referente directo; la variante de 9B del mismo autor se menciona en la model card pero sin especificaciones detalladas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. Al ser un modelo derivado de Qwen3.5, hereda los sesgos del modelo base, pero no se documentan.
- Riesgo de alucinacion: no documentado; al ser un modelo de 4B parametros, el riesgo de alucinacion es inherentemente mayor que en modelos de mayor tamano.
- Limitaciones de contexto o idioma: la model card recomienda mantener al menos 128K de contexto para preservar las capacidades de thinking. Los tags oficiales solo listan en y zh, aunque la card declara 201 idiomas; la calidad en idiomas distintos del ingles y chino no esta verificada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al ser un modelo "uncensored" el usuario asume la responsabilidad sobre el contenido generado y su conformidad con la normativa aplicable (por ejemplo, la AI Act en la UE).
- Caveats para produccion: el repositorio es una re-subida de terceros (OSMIA) sin descargas ni likes; no hay garantia de mantenimiento ni de integridad de los pesos. La model card indica que el modelo puede anadir avisos breves al final de las respuestas (por ejemplo, "This is general information, not legal advice..."), lo que puede requerir post-procesado. La arquitectura Qwen3.5 es nueva y el soporte en runtimes es reciente, lo que implica riesgo de incompatibilidades.
- El modelo no rechaza prompts, lo que puede generar contenido inapropiado o danino; no es adecuado para despliegues orientados al publico sin filtros adicionales.

## Enlaces

- Repositorio Hugging Face (re-subida): https://huggingface.co/OSMIA/OSM-IA-Qwen3.5-4B-Uncensored-HauhauCS-Aggressive
- Modelo original de HauhauCS: https://huggingface.co/HauhauCS/Qwen3.5-4B-Uncensored-HauhauCS-Aggressive
- Variante 9B de HauhauCS: https://huggingface.co/HauhauCS/Qwen3.5-9B-Uncensored-HauhauCS-Aggressive
- Perfil de HauhauCS: https://huggingface.co/HauhauCS
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Discord del autor: https://discord.gg/hKrYsatX9X
