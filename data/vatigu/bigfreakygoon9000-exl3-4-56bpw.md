# Vatigu/BigFreakyGoon9000-EXL3-4.56bpw

## Resumen

BigFreakyGoon9000-EXL3-4.56bpw es una cuantizacion en formato EXL3 (4,56 bits por peso) del ajuste fino BigFreakyGoon-9000 publicado por UltimateIntent, que a su vez deriva de Qwen/Qwen3.8-Flash-Next. La prepara y empaqueta el usuario Vatigu en Hugging Face y esta pensada para su uso con la libreria exllamav3 y servidores compatibles como TabbyAPI.

El modelo esta orientado a generacion de texto creativo, roleplay, storytelling y contenido ERP/NSFW, con el ajuste fino y la abliteracion realizados por UltimateIntent. El repositorio pesa 127,8 GB repartidos en diez shards safetensors mas una tabla de embeddings n-gram de 48,3 GiB que forma parte del modelo y debe cargarse junto con los pesos cuantizados. La pipeline declarada es image-text-to-text, aunque la model card no detalla capacidades de vision.

Su relevancia practica es acotada: es una cuantizacion experimental, sin benchmarks medidos en exllamav3 y sin evaluaciones de rechazo ni de capacidad. La licencia es Qwen Community License 1.0, con condiciones de redistribucion y uso derivado que deben revisarse antes de producir.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (deriva de Qwen/Qwen3.8-Flash-Next; la card no describe la arquitectura) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (la card solo muestra una cache de ejemplo de 8192 tokens en exllamav3) |
| Tipos de cuantizacion | EXL3 a 4,56 bpw (bits por peso); tabla n-gram en safetensors sin cuantizar indicada como 48,3 GiB |
| Idiomas soportados | Ingles (en) |
| Licencia | Qwen Community License 1.0 (`license: other`, `license_name: qwen-community-1.0`) |
| Formato de pesos | Safetensors (EXL3, diez shards `model-0000N-of-00010.safetensors`) + `ngram_embedding.safetensors` + `quantization_config.json` |

## Arquitectura y entrenamiento

No hay informacion en la card sobre el numero de parametros, la arquitectura interna, los datos de entrenamiento ni el proceso de alineacion. Lo que si se documenta es la cadena de derivacion: el modelo base es Qwen/Qwen3.8-Flash-Next, sobre el que UltimateIntent aplico un ajuste fino y una abliteracion; a partir del repositorio UltimateIntent/BigFreakyGoon9000-GGUF, Vatigu genero esta cuantizacion EXL3 a 4,56 bpw.

Un elemento tecnico destacable es la inclusion explicita de `ngram_embedding.safetensors`, una tabla de lookup parametrica n-gram de unas 48 GiB que forma parte del modelo y que exllamav3 puede transmitir desde disco mediante la variable de entorno `EXL3_NGRAM_STREAM=1` si la RAM del host es limitada. El modelo no carga sin `quantization_config.json`, que contiene las tablas de cuantizacion EXL3.

## Capacidades

- Generacion de texto conversacional en ingles.
- Roleplay y escritura creativa, incluyendo storytelling y contenido ERP/NSFW segun las etiquetas del autor.
- Soporte de etiquetas think segun la plantilla de chat incluida (`chat_template.jinja`), aunque la model card no describe el modo pensamiento.
- Capacidad multimodal declarada a nivel de pipeline (`image-text-to-text`), sin detalle sobre el tipo de entrada de imagen ni su comportamiento.
- No se documenta tool calling, function calling, uso como agente ni razonamiento multi-paso.
- No se documenta soporte multilingue mas alla del ingles.

## Casos de uso

- Escritura creativa asistida: generacion de narrativa y relatos en ingles con el modelo servido en exllamav3 o TabbyAPI, aprovechando que el ajuste fino esta orientado a storytelling.
- Roleplay conversacional: interacciones multi-turno con plantilla de chat propia (`chat_template.jinja`) para personajes o escenarios ficticios.
- Generacion de guiones o dialogos para prototipos de ficcion interactiva, siempre que el contenido encaje con la licencia y la politica de uso del proyecto.
- Investigacion sobre abliteracion y cuantizacion: analisis de como un ajuste fino sin rechazo se comporta tras cuantizacion EXL3 a 4,56 bpw, comparandolo con el repositorio GGUF de origen.
- Pruebas de despliegue con EXL3: validacion de integracion de modelos EXL3 en TabbyAPI, incluida la carga de la tabla n-gram y el streaming desde disco con `EXL3_NGRAM_STREAM=1`.
- Experimentos de evaluacion interna de seguridad y sesgos: uso controlado en laboratorio para medir alucinacion, deriva tematica y contenido inapropiado antes de cualquier despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se ejecuto ningun benchmark en exllamav3 para esta cuantizacion y que no se realizo ninguna evaluacion de rechazo, suavizado ni capacidades sobre el modelo.

## Requisitos de hardware

- El repositorio ocupa 127,8 GB e incluye diez shards de pesos EXL3 mas una tabla n-gram de aproximadamente 48,3 GiB.
- La card menciona un total de 119 GiB para los pesos cuantizados y diez shards; el tamaño del repo en Hugging Face es de 127,8 GB, probablemente por los ficheros adicionales.
- VRAM estimada: no disponible con precision porque no se publican parametros totales; el propio repositorio y la tabla n-gram implican requisitos muy superiores a los de una GPU de consumo.
- No cabe en GPU de consumo (RTX 4090 de 24 GB, etc.) dado el volumen de pesos y de la tabla n-gram.
- GPU recomendadas: no disponibles en la informacion; por volumen de memoria serian necesarios sistemas multi-GPU de gama alta tipo A100/H100 o superiores, sin que el autor lo confirme.
- Opciones de despliegue: exllamav3 y TabbyAPI (la unica via documentada). El repositorio es incompatible con llama.cpp u Ollama, que usan GGUF; el modelo GGUF original esta en UltimateIntent/BigFreakyGoon9000-GGUF.
- Latencia y throughput: no disponibles para EXL3. Existen cifras de velocidad para el pack en formato basalt del mismo modelo en el repositorio hermano, pero la card advierte que no son transferibles entre motores.

## Comparativa con modelos similares

No se ha proporcionado informacion sobre modelos comparables en la busqueda. Se puede comparar solo con el repositorio del que deriva:

| Modelo | Formato | Tamano | Licencia | Notas |
|---|---|---|---|---|
| Vatigu/BigFreakyGoon9000-EXL3-4.56bpw | EXL3 4,56 bpw, safetensors | 127,8 GB de repo, tabla n-gram de 48,3 GiB | Qwen Community License 1.0 | Cuantizacion EXL3, motor exllamav3/TabbyAPI, sin benchmarks |
| UltimateIntent/BigFreakyGoon9000-GGUF | GGUF | No disponible | Qwen Community License 1.0 | Ajuste fino y abliteracion originales; compatible con llama.cpp |
| Vatigu/BigFreakyGoon9000-EXL3-4.56bpw-Basalt | Pack basalt | No disponible | Qwen Community License 1.0 | Mismos pesos en formato basalt, con cifras de velocidad medidas |
| Qwen/Qwen3.8-Flash-Next | No disponible | No disponible | Qwen Community License 1.0 | Modelo base sin ajuste fino |

## Limitaciones y advertencias

- El modelo esta etiquetado como `experimental`, `erp` y `not-for-all-audiences`; produce contenido NSFW y debe usarse de forma legal.
- Es una cuantizacion, no el modelo original; el autor advierte de que no se ejecuto ninguna evaluacion de rechazo, suavizado ni de capacidades.
- Riesgo de alucinacion y deriva no medido; no hay datos de fiabilidad.
- Solo ingles documentado.
- La licencia es Qwen Community License 1.0, no MIT; la redistribucion y las obras derivadas tienen condiciones que deben revisarse en el fichero `LICENSE` incluido.
- El modelo no carga sin `quantization_config.json` y la tabla n-gram es imprescindible; con RAM de host limitada hay que activar el streaming desde disco.
- Los parametros reales, la longitud de contexto y la arquitectura interna no estan documentados en la card.
- No hay soporte documentado de tool calling, agentes ni vision real, a pesar de la etiqueta de pipeline `image-text-to-text`.
- El modelo base es un nombre de Qwen que no se ha podido verificar fuera del repositorio; conviene comprobar su disponibilidad y condiciones en Hugging Face.

## Enlaces

- Repositorio EXL3: https://huggingface.co/Vatigu/BigFreakyGoon9000-EXL3-4.56bpw
- Modelo GGUF original: https://huggingface.co/UltimateIntent/BigFreakyGoon9000-GGUF
- Licencia: https://huggingface.co/UltimateIntent/BigFreakyGoon9000-GGUF/blob/main/LICENSE
- Repositorio hermano en formato basalt: https://huggingface.co/Vatigu/BigFreakyGoon9000-EXL3-4.56bpw-Basalt
- Modelo base de Qwen (referenciado por el autor): https://huggingface.co/Qwen/Qwen3.8-Flash-Next
