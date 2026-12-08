# SergeyDanilov/qwen4-35B-4bit

## Resumen

SergeyDanilov/qwen4-35B-4bit es una versión cuantizada y con vocabulario reducido del modelo Qwen/Qwen4-35B-A3B, publicado por el usuario SergeyDanilov. El modelo original es un transformer de mezcla de expertos (MoE) desarrollado por Alibaba Qwen, y esta variante está adaptada específicamente para usuarios rusohablantes: se ha eliminado del vocabulario todo token que no pertenezca al ruso o al inglés, y los pesos correspondientes se han anulado. El resultado es un modelo que solo genera texto en ruso o inglés, aunque puede leer otros idiomas a nivel de bytes.

La cuantización aplicada es Q4_K_M en formato GGUF, lo que reduce el tamaño de los pesos de 114 GB a aproximadamente 36 GB. Esto permite ejecutar el modelo en hardware de consumo: un solo procesador, o un procesador combinado con una tarjeta gráfica de juego de 12-16 GB, dejando parte de los expertos MoE en RAM. El autor reporta velocidades de 10-12 tokens por segundo en CPU pura con 16 hilos y 31 GB de RAM.

Es relevante ahora porque demuestra una técnica práctica de poda de vocabulario para especializar modelos multilingües grandes en un par de idiomas, reduciendo requisitos de hardware sin reentrenamiento. No obstante, el modelo no ha sido verificado en modo de razonamiento (thinking), tool calling ni contexto largo, y no incluye el codificador visual del original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), base Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (según safetensors del repo); el nombre indica 35B-A3B, con 3B activos (dato no confirmado en la información disponible) |
| Parametros activos | no disponible (el nombre sugiere A3B, es decir, ~3B activos, pero no se confirma) |
| Longitud de contexto | no disponible (el ejemplo de arranque usa -c 32768, pero no se especifica el máximo soportado) |
| Tipos de cuantizacion | GGUF Q4_K_M (4 bits) |
| Idiomas soportados | Ruso (ru) e inglés (en); lectura de otros idiomas a nivel de bytes, salida restringida a ru/en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo .gguf); el repo incluye además logit_bias.json y pruned_token_ids.json |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) de Alibaba Qwen. Esta variante no ha sido reentrenada: el autor ha reducido el vocabulario eliminando todos los tokens no pertenecientes al ruso o al inglés (chino, japonés, coreano, árabe, otras lenguas cirílicas, latín con diacríticos, emojis, etc.), ha anulado sus pesos de salida y ha cuantizado los pesos restantes a Q4_K_M. Los números de token no se han modificado, por lo que los embeddings n-gram del modelo original siguen funcionando. El resultado es un archivo de 36 GB frente a los 114 GB del original.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base, ya que la model card de esta variante no los detalla. La innovación técnica destacable es la poda de vocabulario con anulación de pesos, que reduce el tamaño del embedding y de la capa de salida, y la cuantización Q4_K_M que permite ejecución en CPU o en GPU de consumo con offload parcial de expertos. El codificador visual del modelo original no está incluido en este release: es un modelo solo de texto.

## Capacidades

- Generación de texto conversacional en ruso e inglés, con formato de chat preservado del original.
- Generación de código, verificado por el autor en Python.
- Lectura de texto en otros idiomas a nivel de bytes, aunque la respuesta se produce en ruso o inglés.
- Traducción entre ruso e inglés (implícita en el funcionamiento bilingüe).
- Modo de razonamiento (thinking): no verificado por el autor.
- Tool calling / function calling: no verificado por el autor.
- Contexto largo: no verificado por el autor.
- Capacidades de agente y razonamiento multi-paso: no verificadas.
- Visión: no incluida en este release.
- Audio: no disponible.

## Casos de uso

- Atención al cliente en ruso: el modelo puede mantener conversaciones multi-turno en ruso con formato de chat preservado, adecuado para soporte automatizado en mercados rusohablantes, aunque el contexto máximo no está confirmado.
- Generación de código en entornos con hardware limitado: al caber en CPU o en GPU de 12-16 GB, permite autocompletado y generación de código Python en estaciones de trabajo sin GPU de datacenter.
- Traducción ruso-inglés: el vocabulario restringido a ambos idiomas evita derivas a otros idiomas y es adecuado para pipelines de traducción bidireccional.
- Procesamiento de documentos bilingües ru/en: lectura de texto en otros idiomas y respuesta controlada en ruso o inglés, útil para resúmenes y extracción en corpus mixtos.
- Despliegue en local para privacidad: al ejecutarse con llama.cpp en CPU, permite procesar datos sensibles sin conexión a servicios en la nube.
- Prototipado e investigación sobre poda de vocabulario: sirve como caso de estudio de especialización lingüística de modelos MoE sin reentrenamiento.
- Asistente de escritura en ruso: generación de borradores y corrección de texto con temperature 0.7, top_p 0.8, top_k 20 según recomienda el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo reporta una velocidad de 10-12 tokens por segundo en CPU pura (16 hilos, 31 GB de RAM, sin GPU). No se han verificado el modo de razonamiento, el tool calling ni el contexto largo.

## Requisitos de hardware

- VRAM estimada: el archivo GGUF Q4_K_M ocupa 36 GB; con offload completo se necesitan al menos 36 GB de VRAM, pero el autor propone dejar parte de los expertos MoE en RAM.
- GPU recomendadas: el autor cita GPU de juego de 12-16 GB combinadas con CPU y RAM (por ejemplo, con --n-cpu-moe 30). Para offload completo se requerirían GPU de 40-80 GB (A100, H100) aunque no se confirma en la información disponible.
- CPU: funciona solo en CPU; el autor reporta 10-12 tok/s con 16 hilos y 31 GB de RAM.
- Cabe en GPU de consumo: sí, parcialmente, en GPU de 12-16 GB con offload de expertos a RAM.
- Opciones de despliegue: llama.cpp (llama-server), con soporte de arquitectura Qwen4 (qwen4exp) en versión reciente; Ollama y LM Studio solo en versiones con dicha arquitectura.
- Latencia y throughput: ~10-12 tok/s en CPU (16 hilos); no se dispone de datos para GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| SergeyDanilov/qwen4-35B-4bit | 56,4B totales (MoE, ~3B activos según nombre) | no disponible | GGUF Q4_K_M | ru, en | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B-A3B (MoE) | no disponible | safetensors (114 GB) | multilingüe | Apache 2.0 | Hugging Face |
| Otras variantes cuantizadas de Qwen4-35B-A3B | 35B-A3B | no disponible | GGUF (varias) | multilingüe | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El vocabulario está restringido a ruso e inglés; no puede generar texto en otros idiomas, aunque puede leerlos a nivel de bytes.
- La anulación de pesos reduce pero no garantiza al 100% la ausencia de tokens eliminados en la salida; el autor ofrece logit_bias.json para un bloqueo absoluto, que debe pasarse manualmente en cada petición.
- No se ha verificado el modo de razonamiento (thinking), el tool calling ni el contexto largo, por lo que su uso en producción para estas funciones es arriesgado.
- No incluye el codificador visual: no procesa imágenes.
- Al no haber reentrenamiento, el modelo responde que es Qwen de Alibaba ante la pregunta "¿quién eres?", lo que puede confundir en despliegues de marca blanca.
- Riesgo de alucinación inherente al modelo base, no evaluado en esta variante.
- Licencia Apache 2.0 permite uso comercial, pero deben conservarse los archivos LICENSE y NOTICE del modelo base.
- Requiere una versión reciente de llama.cpp con soporte de arquitectura Qwen4 (qwen4exp); Ollama y LM Studio solo funcionan en versiones que ya la incluyan.
- El contexto máximo real no está documentado; el ejemplo usa 32768, pero no se confirma como límite.

## Enlaces

- Hugging Face: https://huggingface.co/SergeyDanilov/qwen4-35B-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- llama.cpp: https://github.com/ggml-org/llama.cpp
