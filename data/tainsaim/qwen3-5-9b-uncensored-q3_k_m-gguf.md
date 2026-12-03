# TainSaim/Qwen3.5-9B-Uncensored-Q3_K_M-GGUF

## Resumen

Este repositorio contiene una cuantizacion en formato GGUF del modelo Felldude/Qwen3.5-9B-Uncensored, un modelo de 8.953.803.264 parametros (aproximadamente 9B) derivado de la familia Qwen3.5 y ajustado para eliminar los filtros de rechazo de contenido. La cuantizacion Q3_K_M ha sido generada por el usuario TainSaim mediante el espacio GGUF-my-repo de ggml.ai sobre llama.cpp, lo que permite ejecutar el modelo en hardware de consumo con un peso de repositorio de 4,6 GB.

El modelo mantiene la modalidad image-text-to-text declarada en el pipeline, por lo que admite entradas de imagen ademas de texto, y esta etiquetado como compatible con endpoints conversacionales. Es relevante para desarrolladores que necesitan un modelo de ~9B con capacidades multimodales ejecutable localmente, sin dependencia de infraestructura en la nube, y que busquen un comportamiento sin restricciones de contenido para tareas de investigacion o generacion creativa.

Al tratarse de una cuantizacion de terceros, no existe model card tecnica propia: la informacion sobre arquitectura, datos de entrenamiento y benchmarks debe rastrearse en el modelo base original, y buena parte de esos datos no esta disponible en la informacion proporcionada. La licencia declarada es apache-2.0, heredada del modelo Qwen subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base derivado de Qwen3.5; transformer multimodal segun pipeline image-text-to-text) |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q3_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors |
| Tamano del repositorio | 4,6 GB |
| Modalidad | image-text-to-text |
| Modelo base | Felldude/Qwen3.5-9B-Uncensored |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna en la documentacion proporcionada. El pipeline declarado (image-text-to-text) y la referencia al modelo Qwen3.5-9B sugieren una arquitectura transformer con capacidad de procesamiento de vision, pero no se confirman detalles como el numero de capas, la dimension oculta, el mecanismo de atencion ni la presencia de componentes MoE. El modelo base Felldude/Qwen3.5-9B-Uncensored es un ajuste del Qwen3.5-9B orientado a eliminar el comportamiento de rechazo (uncensored), presumiblemente mediante fine-tuning supervisado o preferencias, aunque no se detalla la metodologia.

Esta ficha corresponde exclusivamente a la cuantizacion Q3_K_M generada con llama.cpp a traves de GGUF-my-repo. La cuantizacion Q3_K_M aplica cuantizacion de 3 bits con mezcla de escalas (K-quants), lo que reduce el peso a 4,6 GB a costa de cierta perdida de precision respecto al modelo en safetensors. No se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.) en la informacion disponible.

## Capacidades

- Generacion de texto conversacional multi-turno, segun la etiqueta conversational.
- Procesamiento de imagen y texto combinados (pipeline image-text-to-text), lo que habilita tareas de descripcion de imagenes y respuesta a preguntas visuales.
- Comportamiento sin censura (uncensored): el ajuste del modelo base busca reducir los rechazos ante peticiones que un modelo alineado rechazaria.
- Compatibilidad con endpoints conversacionales (tag endpoints_compatible).
- Ejecucion local mediante llama.cpp, tanto en CLI como en servidor.
- Capacidades de razonamiento y codigo: no confirmadas en la informacion disponible; se heredarian del Qwen3.5-9B subyacente, pero no se documentan explicitamente.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (idiomas no declarados).

## Casos de uso

- Inferencia local en equipos de consumo: gracias a la cuantizacion Q3_K_M (4,6 GB), el modelo puede ejecutarse en portatiles con GPU de 8 GB de VRAM o incluso en CPU, usando llama.cpp, lo que facilita prototipado sin infraestructura cloud.
- Investigacion sobre alineacion y censura: el caracter uncensored permite estudiar el comportamiento del modelo ante peticiones sensibles y comparar con la version alineada, util en trabajos de seguridad y evaluacion de sesgos.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa que requiera tematicas adultas o controvertidas, donde los filtros de rechazo resultan un obstaculo.
- Procesamiento de imagenes con descripcion textual: al ser image-text-to-text, puede emplearse para generar descripciones de imagenes, alt-text o respuestas a preguntas visuales en pipelines locales.
- Asistente conversacional embebido: su tamano y formato GGUF permiten integrarlo en aplicaciones de escritorio o entornos edge con llama-server, gestionando conversaciones multi-turno.
- Experimentacion con cuantizacion: sirve como referencia para evaluar la perdida de calidad de Q3_K_M frente a cuantizaciones mayores (Q4, Q5, Q8) del mismo modelo base en tareas concretas.
- Despliegue en entornos sin conectividad: al ser un unico fichero GGUF, puede distribuirse y ejecutarse offline en escenarios de campo o sistemas aislados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB con la cuantizacion Q3_K_M (peso de 4,6 GB mas overhead de contexto y KV cache).
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090; tambien A100/H100 para despliegues de mayor concurrencia, aunque el modelo es pequeno para esas GPU.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas de VRAM; con contexto corto podria caber en 6 GB.
- Opciones de despliegue: llama.cpp (llama-cli y llama-server), y por compatibilidad GGUF tambien Ollama y otros runners basados en llama.cpp. vLLM y TGI no soportan GGUF de forma nativa en su configuracion estandar.
- Latencia y throughput: no disponibles; dependeran del hardware y de la longitud de contexto configurada (el ejemplo de la model card usa -c 2048).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| TainSaim/Qwen3.5-9B-Uncensored-Q3_K_M-GGUF | ~9B | no disponible | GGUF Q3_K_M | apache-2.0 | Cuantizacion de terceros, multimodal, uncensored |
| Felldude/Qwen3.5-9B-Uncensored | ~9B | no disponible | safetensors | apache-2.0 (heredada) | Modelo base sin cuantizar, mayor precision |
| Qwen/Qwen3.5-9B | ~9B | no disponible | safetensors | apache-2.0 | Modelo original alineado, con filtros de rechazo |

No se dispone de datos de rendimiento para establecer una comparacion cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Al ser una cuantizacion Q3_K_M, existe perdida de precision respecto al modelo en safetensors; tareas sensibles a la calidad (codigo, matematicas) pueden degradarse.
- El caracter uncensored implica mayor riesgo de generar contenido ofensivo, ilegal o danino; no es adecuado para aplicaciones de cara al publico sin moderacion adicional.
- Riesgo de alucinacion inherente a modelos de ~9B; no se documentan evaluaciones que lo cuantifiquen.
- Idiomas soportados no declarados; el rendimiento multilingue es incierto.
- Longitud de contexto no disponible; el ejemplo de la model card usa 2048 tokens, lo que sugiere que contextos mayores requieren configuracion manual y mas VRAM.
- La licencia apache-2.0 se hereda del modelo Qwen subyacente, pero el ajuste uncensored y la cuantizacion son de terceros; conviene verificar los terminos del modelo base antes de uso comercial.
- No hay model card tecnica propia ni garantias de mantenimiento por parte del autor de la cuantizacion.
- El repositorio tiene pocas descargas (352) y cero likes, lo que indica escasa validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TainSaim/Qwen3.5-9B-Uncensored-Q3_K_M-GGUF
- Modelo base: https://huggingface.co/Felldude/Qwen3.5-9B-Uncensored
- Modelo Qwen3.5-9B original (referencia de licencia): https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
- Espacio GGUF-my-repo: https://huggingface.co/spaces/ggml-org/gguf-my-repo
- Repositorio llama.cpp: https://github.com/ggerganov/llama.cpp
