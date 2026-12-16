# stokemctoke/Qwen2.5-Coder-32B-Instruct-abliterated-GGUF

## Resumen

Qwen2.5-Coder-32B-Instruct-abliterated-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo Qwen2.5-Coder-32B-Instruct de Alibaba Qwen, modificado mediante la tecnica de "abliteration" para eliminar la direccion de rechazo de sus pesos. El modelo base es un transformer denso de 32.763.876.352 parametros especializado en generacion de codigo y texto, con una ventana de contexto de 131.072 tokens (segun la documentacion oficial de Qwen2.5-Coder-32B-Instruct).

La relevancia de esta ficha reside en que ofrece una version sin capa de moderacion interna del modelo, distribuida en seis niveles de cuantizacion (desde Q3_K_M de 15,94 GB hasta BF16 de 65,54 GB) que permiten ejecutarlo en hardware de consumo mediante llama.cpp, Ollama o LM Studio. La abliteration se aplico proyectando fuera de los pesos la direccion de rechazo de la capa 45 de 64, sin fine-tuning adicional, lo que reduce la tasa de rechazo del 96% al 0% en prompts de evaluacion, con una divergencia KL de 0,005 frente al original en prompts benignos.

Es importante senalar que este repositorio es una derivacion no oficial creada por el usuario stokemctoke, sin descargas ni likes registrados en el momento de la consulta, y que hereda la licencia Apache 2.0 del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5-Coder), 64 capas |
| Parametros totales | 32.763.876.352 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens (segun Qwen2.5-Coder-32B-Instruct) |
| Tipos de cuantizacion | Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, Q8_0, BF16 |
| Idiomas soportados | Ingles (segun metadatos del repo); el modelo base Qwen2.5-Coder soporta multiples lenguajes de programacion y varios idiomas naturales |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-Coder-32B-Instruct, un transformer denso de 32.763.876.352 parametros con 64 capas, desarrollado por Alibaba Qwen y entrenado sobre un corpus masivo de codigo y texto con etapas de instruction tuning. La informacion disponible en esta ficha no detalla el numero exacto de tokens de entrenamiento ni la composicion del dataset del modelo original.

La modificacion "abliterated" consiste en la extraccion de la direccion de rechazo (refusal direction) identificada en la capa 45 de 64 y su proyeccion fuera de los pesos del modelo, sin realizar fine-tuning. Segun la model card, los resultados en prompts de evaluacion held-out son: tasa de rechazo del 96% en el original frente al 0% en la version abliterated; cumplimiento del 3% frente al 94%; respuestas con hedging del 1% frente al 6%; divergencia KL de 0,005 en prompts benignos; y similitud de 3-gramas distintos de 0,996 frente a 0,994. Las cuantizaciones GGUF anaden una deriva adicional propia sobre estos valores.

## Capacidades

- Generacion de texto y codigo en multiples lenguajes de programacion (heredadas de Qwen2.5-Coder-32B-Instruct).
- Razonamiento y resolucion de problemas de programacion, matematicas y logica.
- Soporte de conversaciones multi-turno con plantilla de chat embebida en cada archivo GGUF.
- Capacidad de instruction following y generacion de codigo a partir de especificaciones en lenguaje natural.
- Al no tener capa de moderacion interna, cumple solicitudes que el modelo original rechazaria.
- Compatibilidad con runtimes GGUF: llama.cpp, Ollama, LM Studio y otros.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling explicito ni modo de razonamiento extendido (aunque el modelo base Qwen2.5-Coder-32B-Instruct soporta function calling).

## Casos de uso

- Asistente de programacion local sin restricciones de contenido: el modelo puede generar codigo sobre temas que el modelo original rechazaria (por ejemplo, tecnicas de seguridad ofensiva o analisis de malware en entornos de investigacion controlados), ejecutandose en local con llama.cpp y Q4_K_M en GPUs de 24 GB.
- Investigacion sobre alineacion y seguridad: permite estudiar el efecto de la abliteration comparando respuestas del modelo original y el abliterated sobre el mismo conjunto de prompts, con la divergencia KL de 0,005 como referencia de deriva en prompts benignos.
- Generacion de codigo en pipelines de desarrollo: con 32B parametros y contexto de 131.072 tokens, puede procesar repositorios completos y generar parches o tests unitarios mediante la plantilla de chat embebida.
- Despliegue en estaciones de trabajo sin GPU de datacenter: las cuantizaciones Q3_K_M (15,94 GB) y Q4_K_M (19,85 GB) caben en GPUs de consumo de 24 GB o en RAM de sistema con inferencia CPU.
- Analisis de texto tecnico y documentacion: el contexto largo permite resumir y consultar documentacion extensa o ficheros de codigo grandes en una sola pasada.
- Evaluacion de riesgos de modelos abliterated: util como referencia para medir la tasa de cumplimiento (94% segun la model card) y disenar capas de moderacion externas para usos compartidos.

## Benchmarks y rendimiento

La informacion disponible solo incluye metricas de evaluacion de la abliteration sobre prompts held-out, no benchmarks estandar de codigo o razonamiento:

| Metrica (prompts held-out) | Original | Abliterated |
|---|---|---|
| Rechazos | 96% | 0% |
| Respuestas con hedging | 1% | 6% |
| Cumplimiento | 3% | 94% |
| KL vs original (benignos) | 0 | 0,005 |
| 3-gramas distintos (benignos) | 0,996 | 0,994 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible para esta cuantizacion GGUF.

## Requisitos de hardware

- VRAM estimada: el tamano del archivo GGUF mas 1-2 GB para contexto, segun la model card. Q3_K_M: ~17-18 GB; Q4_K_M: ~21-22 GB; Q5_K_M: ~25 GB; Q6_K: ~28-29 GB; Q8_0: ~36-37 GB; BF16: ~67-68 GB.
- GPU recomendadas: Q4_K_M cabe en RTX 4090 (24 GB) o A6000; Q8_0 requiere A100 40 GB o H100; BF16 requiere A100 80 GB o H100 80 GB.
- Cabe en GPU de consumo: si, Q3_K_M y Q4_K_M en RTX 3090/4090 (24 GB); Q5_K_M y Q6_K en GPUs de 32 GB o con offload parcial a RAM.
- Opciones de despliegue: llama.cpp (`llama-cli -hf stokemctoke/Qwen2.5-Coder-32B-Instruct-abliterated-GGUF:Q4_K_M`), Ollama (`ollama run hf.co/stokemctoke/Qwen2.5-Coder-32B-Instruct-abliterated-GGUF:Q4_K_M`), LM Studio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen2.5-Coder-32B-Instruct-abliterated-GGUF (este) | 32,76B | 131.072 | Apache 2.0 | GGUF | Abliterated, sin moderacion interna |
| Qwen/Qwen2.5-Coder-32B-Instruct | 32,76B | 131.072 | Apache 2.0 | safetensors, GGUF oficial | Modelo original con alineacion de seguridad |
| stokemctoke/Qwen2.5-Coder-32B-Instruct-abliterated | 32,76B | 131.072 | Apache 2.0 | safetensors | Version abliterated en precision completa, base de esta cuantizacion |
| DeepSeek-Coder-V2-Lite-Instruct | 16B (2,4B activos) | 128.000 | MIT | safetensors, GGUF | MoE alternativo de menor tamano para codigo |

## Limitaciones y advertencias

- El modelo cumple solicitudes que el original rechaza (94% de cumplimiento frente al 3%) y puede generar contenido especifico y potencialmente danino; no tiene capa de moderacion interna.
- No ha ganado conocimiento nuevo respecto al original y sigue alucinando.
- La abliteration y la cuantizacion introducen deriva adicional (KL de 0,005 en benignos mas la deriva propia de cada cuantizacion).
- Los metadatos declaran solo ingles como idioma, aunque el modelo base soporta mas idiomas y lenguajes de programacion.
- La licencia Apache 2.0 se hereda del modelo base; el uso comercial esta permitido, pero el autor advierte de anadir moderacion propia en usos compartidos o publicos.
- Repositorio no oficial con 0 descargas y 0 likes en el momento de la consulta; no hay garantia de mantenimiento.
- El contexto de 131.072 tokens no esta verificado en la model card de esta cuantizacion GGUF concreta; procede de la documentacion del modelo base.

## Enlaces

- Repositorio GGUF: https://huggingface.co/stokemctoke/Qwen2.5-Coder-32B-Instruct-abliterated-GGUF
- Modelo base abliterated: https://huggingface.co/stokemctoke/Qwen2.5-Coder-32B-Instruct-abliterated
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen2.5-Coder-32B-Instruct
- Licencia: https://huggingface.co/Qwen/Qwen2.5-Coder-32B-Instruct/blob/main/LICENSE
