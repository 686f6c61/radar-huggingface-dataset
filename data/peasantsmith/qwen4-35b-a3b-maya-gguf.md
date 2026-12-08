# peasantsmith/Qwen4-35B-A3B-Maya-GGUF

## Resumen

Qwen4-35B-A3B Maya GGUF es un repositorio publicado por el usuario peasantsmith en Hugging Face que, según su propia model card, no contiene los pesos completos del modelo, sino únicamente componentes auxiliares: las tablas de n-gramas, el proyector de visión y el borrador MTP (multi-token prediction) asociados a Qwen/Qwen4-35B-A3B. Los pesos principales del modelo base se alojan en el repositorio unsloth/Qwen4-35B-A3B-GGUF, por lo que este repo debe entenderse como un complemento y no como una distribución autónoma del modelo.

El modelo base Qwen4-35B-A3B es un modelo multimodal de tipo image-text-to-text desarrollado por el equipo Qwen (Alibaba), con una arquitectura de mezcla de expertos (MoE) de aproximadamente 35.000 millones de parámetros totales y alrededor de 3.000 millones de parámetros activos por token, de ahí la denominación A3B. La etiqueta "Maya" del repositorio sugiere una adaptación o especialización orientada al idioma maya, aunque la model card no detalla el proceso de entrenamiento ni los datos utilizados.

La relevancia de este repositorio radica en que facilita el despliegue del modelo base en formatos GGUF con soporte de decodificación especulativa mediante el borrador MTP y con capacidad de entrada de imágenes gracias al proyector de visión. No obstante, la información publicada es muy escasa y el repositorio se describe explícitamente como pendiente de actualización, lo que limita cualquier evaluación rigurosa de su rendimiento o calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) transformer multimodal, segun el modelo base Qwen/Qwen4-35B-A3B; no se detalla en la informacion disponible |
| Parametros totales | 35B (denominacion del modelo base); el campo safetensors del repo indica 2048, dato no coherente con el nombre y probablemente correspondiente a un componente auxiliar |
| Parametros activos | Aproximadamente 3B (denominacion A3B del modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF (el repo aloja tablas de n-gramas, proyector de vision y borrador MTP; los pesos cuantizados estan en unsloth/Qwen4-35B-A3B-GGUF) |
| Idiomas soportados | No disponible; la etiqueta "maya" sugiere soporte o especializacion en lengua maya, sin confirmacion en la model card |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna del modelo base Qwen4-35B-A3B mas alla de su naturaleza multimodal image-text-to-text y de la denominacion MoE con 35B totales y 3B activos. Este repositorio concreto no contiene los pesos del transformer, sino tres componentes auxiliares: las tablas de n-gramas, el proyector de vision que conecta el codificador visual con el modelo de lenguaje y el borrador MTP para decodificacion multi-token. La presencia del borrador MTP indica que el modelo base emplea decodificacion especulativa como tecnica de aceleracion de inferencia.

No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni sobre el proceso de adaptacion a la lengua maya que sugiere la etiqueta del repositorio. La model card indica unicamente que el repositorio se actualizara mas adelante.

## Capacidades

- Generacion de texto y razonamiento: heredadas del modelo base Qwen4-35B-A3B, sin detalle publicado en este repositorio.
- Procesamiento de imagenes: el pipeline image-text-to-text y la inclusion del proyector de vision confirman capacidad de entrada multimodal imagen-texto.
- Decodificacion especulativa: el borrador MTP permite acelerar la generacion mediante prediccion multi-token.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; la etiqueta "maya" apunta a un posible enfoque en lengua maya sin confirmacion.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de inferencia multimodal en local: combinando este repositorio con los pesos GGUF de unsloth/Qwen4-35B-A3B-GGUF, se puede montar un servidor de inferencia imagen-texto en hardware propio usando llama.cpp u Ollama, aprovechando el proyector de vision incluido.
- Aceleracion de la generacion con decodificacion especulativa: el borrador MTP permite configurar decodificacion especulativa en el runtime, reduciendo la latencia por token en cargas de generacion larga frente a la decodificacion autoregresiva estandar.
- Procesamiento de documentos escaneados: con la entrada de imagen y el contexto del modelo base, se pueden extraer y resumir contenidos de facturas, formularios o capturas, siempre que se valide la calidad del modelo base en esa tarea.
- Experimentacion con lenguas minoritarias: la etiqueta "maya" sugiere un uso potencial en tareas de procesamiento de lengua maya, aunque la ausencia de documentacion obliga a evaluar empiricamente el comportamiento antes de cualquier uso real.
- Investigacion sobre decodificacion especulativa: las tablas de n-gramas y el borrador MTP son utiles para estudiar y comparar estrategias de prediccion multi-token en modelos MoE multimodales.
- Prototipado de asistentes con entrada visual: para demos de chat que acepten imagenes y texto en entornos con GPU de consumo, usando cuantizaciones GGUF del modelo base junto a los componentes de este repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Como referencia orientativa para un modelo MoE de 35B totales en GGUF, las cuantizaciones de 4 bits suelen requerir del orden de 20-25 GB de VRAM o memoria unificada, pero este dato no procede de la informacion proporcionada y debe verificarse con los pesos de unsloth/Qwen4-35B-A3B-GGUF.
- GPU recomendadas: no disponible en la informacion proporcionada.
- GPU de consumo: no confirmado; un MoE de 35B con 3B activos puede ser viable en GPUs de consumo con suficiente memoria si la cuantizacion lo permite, pero no hay datos oficiales.
- Opciones de despliegue: llama.cpp y Ollama son los runtimes habituales para GGUF; la compatibilidad con vLLM o TGI no esta confirmada en la informacion disponible.
- Latencia y throughput: no disponibles. La inclusion del borrador MTP sugiere que el modelo base esta optimizado para decodificacion especulativa, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B Maya GGUF (este repo) | 35B totales / ~3B activos (modelo base) | No disponible | Apache-2.0 | GGUF parcial; pesos en unsloth/Qwen4-35B-A3B-GGUF |
| Qwen/Qwen4-35B-A3B | 35B totales / ~3B activos | No disponible | No disponible en la informacion | Repositorio oficial del modelo base |
| unsloth/Qwen4-35B-A3B-GGUF | 35B totales / ~3B activos | No disponible | No disponible en la informacion | Pesos GGUF completos |

No se dispone de informacion suficiente para comparar rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- El repositorio no contiene los pesos completos del modelo: solo tablas de n-gramas, proyector de vision y borrador MTP. No es utilizable de forma autonoma sin descargar los pesos de unsloth/Qwen4-35B-A3B-GGUF.
- La model card advierte de que el repositorio se actualizara mas adelante; la informacion actual es incompleta y puede cambiar sin aviso.
- El campo de parametros safetensors del repo indica 2048, incoherente con un modelo de 35B; probablemente refleja solo un componente auxiliar, lo que dificulta estimar requisitos reales.
- No hay documentacion sobre sesgos, riesgo de alucinacion ni evaluaciones de seguridad del modelo base ni de la adaptacion maya.
- No se detalla el proceso de adaptacion a la lengua maya: se desconoce la calidad real en ese idioma y si hubo entrenamiento especifico o solo etiquetado.
- La licencia Apache-2.0 permite uso comercial, pero al tratarse de un derivado conviene verificar tambien la licencia del modelo base Qwen/Qwen4-35B-A3B, no indicada en la informacion disponible.
- Ausencia total de benchmarks: no es posible validar el rendimiento antes de desplegarlo en produccion.
- El numero de descargas (1003) y de likes (4) es bajo, lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/peasantsmith/Qwen4-35B-A3B-Maya-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Pesos GGUF completos: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
