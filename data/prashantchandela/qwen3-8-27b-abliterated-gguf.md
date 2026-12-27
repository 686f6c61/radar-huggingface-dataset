# Prashantchandela/Qwen3.8-27B-abliterated-GGUF

## Resumen

Qwen3.8-27B-abliterated-GGUF es un conjunto de cuantizaciones en formato GGUF del modelo Qwen3.8-27B al que se le ha aplicado la tecnica de abliteracion, que elimina la "direccion de rechazo" (refusal direction) de los pesos para permitir conversaciones sin los filtros de seguridad del modelo original. Lo publica el usuario Prashantchandela en Hugging Face como derivado del modelo base Qwen/Qwen3.8-27B, desarrollado por el equipo Qwen, y de la version abliterada en safetensors de douyamv.

El modelo parte de una arquitectura hibrida que combina Gated DeltaNet y Gated Attention, con 27,78 mil millones de parametros y una ventana de contexto de 262.144 tokens, extensible a mas de 1 millon. Su relevancia ahora radica en que ofrece una via de despliegue local de un modelo de 27B con contexto muy largo en multiples motores compatibles con GGUF (llama.cpp, Ollama, LM Studio), a costa de perder las salvaguardas de contenido del modelo original.

La ficha describe una publicacion con 0 descargas y 0 likes en el momento de la consulta, cuya model card se limita a listar cuantizaciones, instrucciones de uso y una advertencia legal, sin datos de entrenamiento ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida (Gated DeltaNet + Gated Attention) |
| Parametros totales | 27,78B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (extensible a 1M+) |
| Tipos de cuantizacion | Q8_0 (~28 GB), Q6_K (~21 GB), Q5_K_M (~19 GB), Q4_K_M (~16 GB), Q3_K_M (~13 GB), Q2_K (~7,9 GB) |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones); el modelo base en safetensors |

## Arquitectura y entrenamiento

La arquitectura del modelo base es hibrida, con capas de Gated DeltaNet (un mecanismo de atencion lineal o de estado recurrente de tipo delta) combinadas con capas de Gated Attention clasicas. Esta combinacion es la que permite sostener contextos largos (262.144 tokens de serie, extensibles a mas de 1M) con un coste de memoria y computo menor que una atencion completa sobre 27,78B de parametros. No se dispone de informacion sobre el numero de capas, dimensiones ocultas, numero de cabezas ni configuracion exacta de las capas delta.

No hay datos en la informacion proporcionada sobre el volumen de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF, DPO u otra alineacion. La unica modificacion documentada respecto al base es la abliteracion: se proyecta fuera la direccion de rechazo en los pesos `self_attn.o_proj` y `mlp.down_proj` de todas las capas, lo que suprime la tendencia a negarse a responder. Tras la abliteracion, los pesos se convierten a GGUF con las cuantizaciones K-quant y Q8_0 listadas. Tampoco se documenta si se aplico decodificacion especulativa o tecnicas equivalentes de aceleracion.

## Capacidades

- Generacion de texto en ingles y chino, con el razonamiento y la generacion de codigo heredados del modelo Qwen3.8-27B base.
- Procesamiento de contextos muy largos (262.144 tokens, extensible a 1M+), adecuado para documentos extensos.
- Conversacion multi-turno sin las restricciones de rechazo del modelo original en temas que normalmente se rechazan.
- Compatible con el ecosistema GGUF: llama.cpp, Ollama y LM Studio.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling, modo agente, vision, audio ni etiquetas think; estas capacidades podrian existir en el modelo base, pero no estan confirmadas para esta publicacion.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo permite estudiar el comportamiento de un LLM con la direccion de rechazo eliminada, comparandolo con el base para medir el impacto de la abliteracion en la tasa de negativas.
- Red-teaming y evaluacion de robustez: se puede usar como generador adversario para probar filtros de contenido en pipelines propios antes de desplegarlos.
- Analisis de documentos legales o tecnicos extensos: la ventana de 262.144 tokens permite cargar manuales, contratos o informes completos sin troceado agresivo.
- Procesamiento de codigo en repositorios: cubre modulos completos dentro del contexto para tareas de resumen, revision o generacion de pruebas.
- Despliegue local en estaciones de trabajo con GPU consumer: las cuantizaciones Q4_K_M (~16 GB) y Q3_K_M (~13 GB) caben en tarjetas de 16-24 GB de VRAM mediante llama.cpp u Ollama.
- Generacion de datos sinteticos sin censura para investigacion lingueistica: el modelo produce respuestas sobre temas que el base rechaza, util para construir datasets controlados.
- Experimentos academicos de cuantizacion y perdida de calidad: la escala Q2_K a Q8_0 permite medir el efecto de cada nivel de cuantizacion en tareas comparables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (Q8_0, ~28 GB): requiere GPU de 40 GB o mas (A100 40GB, L40S, H100).
- VRAM estimada para Q6_K (~21 GB): RTX 4090 24GB o A6000 48GB.
- VRAM estimada para Q5_K_M (~19 GB) y Q4_K_M (~16 GB): cabe en RTX 4080/4090 de 16-24 GB con capas parciales en CPU si es necesario.
- VRAM estimada para Q3_K_M (~13 GB) y Q2_K (~7,9 GB): cabe en GPUs consumer de 12-16 GB (RTX 3060 12GB, RTX 4070, RTX 4060 Ti 16GB).
- Opciones de despliegue: llama.cpp (`llama-cli`), Ollama (mediante `Modelfile`), LM Studio y otros motores compatibles con GGUF.
- Latencia y throughput estimados: no disponibles; la model card no proporciona mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Prashantchandela/Qwen3.8-27B-abliterated-GGUF | 27,78B | 262.144 | GGUF | Apache 2.0 | Version abliterada y cuantizada |
| douyamv/Qwen3.8-27B-abliterated | 27,78B | 262.144 | Safetensors BF16 | Apache 2.0 | Abliterado sin cuantizar, origen de esta |
| douyamv/Qwen3.8-27B-GGUF | 27,78B | 262.144 | GGUF | Apache 2.0 | Cuantizaciones del modelo sin abliterar |
| douyamv/Qwen3.8-27B-FP8 | 27,78B | 262.144 | Safetensors FP8 | Apache 2.0 | Version base en FP8 |
| Qwen/Qwen3.8-27B | 27,78B | 262.144 | Safetensors | Apache 2.0 | Modelo original de Qwen |

No se dispone de datos de rendimiento comparado entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteracion elimina los mecanismos de rechazo: el modelo puede generar contenido nocivo, ilegal o inapropiado que el original bloquearia. La model card lo limita a fines de investigacion y educacion.
- Riesgo de alucinacion no evaluado; no hay benchmarks publicados.
- Idiomas confirmados solo ingles y chino; el rendimiento en castellano no esta documentado.
- Contexto maximo de 262.144 tokens: la extension a 1M+ se menciona pero no se especifica que cuantizaciones o motores la soportan.
- Las cuantizaciones Q2_K y Q3_K_M degradan la calidad; Q2_K (~7,9 GB) es la mas agresiva.
- La licencia Apache 2.0 permite uso comercial, pero el uso responsable del contenido generado recae en el usuario; no hay clausula especifica para la version abliterada.
- La publicacion tiene 0 descargas y 0 likes y fue creada y actualizada el mismo dia, sin validacion comunitaria.
- El mantenimiento y el soporte son limitados: la cuantizacion la firma un usuario individual a partir de un tercero (douyamv).

## Enlaces

- Repositorio Hugging Face del modelo: https://huggingface.co/Prashantchandela/Qwen3.8-27B-abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.8-27B/blob/main/LICENSE
- Version abliterada en safetensors: https://huggingface.co/douyamv/Qwen3.8-27B-abliterated
- Cuantizaciones GGUF del modelo sin abliterar: https://huggingface.co/douyamv/Qwen3.8-27B-GGUF
- Version FP8: https://huggingface.co/douyamv/Qwen3.8-27B-FP8
- Equipo Qwen: https://huggingface.co/Qwen
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com/
- LM Studio: https://lmstudio.ai/
