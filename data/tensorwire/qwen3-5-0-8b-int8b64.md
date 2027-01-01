# tensorwire/Qwen3.5-0.8B-int8b64

## Resumen

Qwen3.5-0.8B-int8b64 es una cuantizacion a 8 bits del modelo Qwen/Qwen3.5-0.8B (revision `2fc06364715b967f1860aea9cf38778875588b17`), realizada por el proyecto Tensorwire. El modelo original lo desarrolla Qwen (Alibaba Cloud) y es un modelo multimodal de tipo image-text-to-text con 24 capas de texto y una torre de vision. Esta variante no cambia la arquitectura ni los datos de entrenamiento: solo modifica el formato numerico de las matrices y la organizacion de los archivos.

La relevancia de esta ficha es practica: describe una cuantizacion propietaria (`int8b64`) que reduce el peso de las matrices lineales a enteros de 8 bits con una escala FP16 por bloque de 64 pesos, acompanada de una cabeza de prediccion multi-token (MTP) destinada a decodificacion especulativa. El repositorio ocupa 2,5 GB e incluye un archivo por cada una de las 24 capas de texto, mas el esqueleto de embeddings y cabeza de salida, la torre de vision y el manifiesto de integridad.

El punto critico para desarrolladores es que estos pesos **no son GGUF** ni tensores compatibles con `transformers` o vLLM: requieren el motor Tensorwire. Para cualquier otro runtime debe usarse el repositorio original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (24 capas de texto con atencion lineal en parte de las capas, torre de vision y cabeza MTP); segun la model card |
| Parametros totales | 0,8B (segun el nombre del modelo base); recuento sin verificar |
| Parametros activos | No aplica (no es MoE, segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8b64 (enteros con signo de 8 bits por bloques de 64 pesos, una escala FP16 por bloque); embeddings, normas de atencion/MLP y torre de vision en FP16; cuatro tensores por capa de atencion lineal en FP32 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 (Copyright 2026 Alibaba Cloud; modificaciones de Tensorwire) |
| Formato de pesos | safetensors con layout de bloques propietario (`L00000.safetensors` a `L00023.safetensors`, `skeleton.safetensors`, `vision.safetensors`, `mtp-draft-head/`) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal de 0,8B parametros con 24 capas de texto, torre de vision y una cabeza adicional de prediccion multi-token (MTP). La model card de esta cuantizacion indica que cada capa de atencion lineal contiene cuatro tensores pequenos en FP32, lo que sugiere un esquema hibrido de atencion; no se detallan mas detalles arquitectonicos en la informacion disponible. Para inferencia especulativa, el repositorio incluye `mtp-draft-head/` con la capa MTP original mas su embedding y su cabeza.

En cuanto al proceso de cuantizacion, Tensorwire convierte las matrices de las capas lineales y la cabeza de salida del modelo de texto (tambien la capa draft y su cabeza) a `int8b64`: cada fila se corta en bloques de 64 pesos, cada peso es un entero de 8 bits y cada bloque lleva una escala FP16 derivada del peso maximo del bloque. Los valores BF16 de los tensores que quedan en FP16 se truncan a FP16, lo que provoca perdida de bits en valores muy pequenos. Ademas, la matriz compartida de embedding y cabeza de salida del original se separa en dos copias y los tensores se reparten en un archivo por capa. Los archivos `config.json`, `tokenizer.json`, `tokenizer_config.json` y `chat_template.jinja` se copian sin cambios de Qwen. No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni uso de RLHF/DPO.

## Capacidades

- Generacion de texto conversacional en formato chat, con plantilla `chat_template.jinja` de Qwen.
- Procesamiento de imagen y texto (`pipeline_tag: image-text-to-text`), con torre de vision en FP16.
- Razonamiento y matematicas basicas: con advertencia explicita del autor de no usar el modelo como calculadora (59 aciertos de 100 sumas frente a 62 del original en BF16).
- Decodificacion especulativa mediante la cabeza MTP incluida en `mtp-draft-head/`, solo con el motor Tensorwire.
- Capa de atencion lineal en parte del stack, segun los cuatro tensores FP32 por capa mencionados en la model card.
- Tool calling, function calling, agentes multi-paso, thinking mode y capacidades de audio: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles (el campo de idiomas no esta informado).

## Casos de uso

- Clasificacion y etiquetado de imagenes en lote: la torre de vision en FP16 permite pasar imagen y prompt de texto y obtener una descripcion o etiqueta; el bajo numero de parametros del modelo base hace viable procesar volumenes altos en una sola GPU.
- Asistente multimodal en el borde: al ocupar 2,5 GB en disco en formato int8, se puede desplegar en estaciones de trabajo con GPU consumer para tareas de descripcion de capturas, extraccion de texto simple o resumen de imagenes de baja resolucion.
- Prototipado de pipelines conversacionales con imagen: el modelo conserva la plantilla de chat de Qwen, por lo que sirve para validar flujos de dialogo multi-turno con adjuntos visuales antes de escalar a un modelo mayor de la misma familia.
- Decodificacion especulativa con motor Tensorwire: el directorio `mtp-draft-head/` permite usar la propia cabeza MTP del modelo como draft, reduciendo el numero de pasos de decodificacion en generacion autoregresiva.
- Generacion de anotaciones para datasets de vision: con prompts plantilla se pueden pre-anotar pares imagen-texto (leyendas, preguntas y respuestas) que luego se revisan manualmente; el hecho de que sea un 0,8B reduce el coste por muestra.
- Evaluacion de cuantizaciones y comparativas internas: el formato int8b64 con escala por bloque de 64 pesos y manifiesto MD5 (`MANIFEST.md5`) permite medir perdida de calidad frente al original BF16 y verificar integridad de artefactos en un registro de modelos.
- Verificacion de integridad en produccion: `md5sum -c MANIFEST.md5` en la carpeta principal y en `mtp-draft-head/` como paso de CI para validar descargas antes de cargar los pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las puntuaciones de benchmarks de la tarjeta del modelo original pertenecen a los pesos originales y no a esta forma cuantizada. El unico dato numerico publicado es la prueba de 100 sumas: 59 respuestas correctas con esta cuantizacion int8b64 frente a 62 con los pesos originales en BF16 ejecutados en llama.cpp.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 2,5 GB en disco; el autor no publica cifras de VRAM y el recuento de parametros no esta verificado. Como orientacion, el modelo base declarado es de 0,8B, por lo que la huella de pesos debe manejarse con cautela hasta medirla con el motor Tensorwire.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- GPU consumer: no confirmado; la ausencia de datos de VRAM impide asegurar compatibilidad con tarjetas concretas.
- Opciones de despliegue: exclusivamente el motor Tensorwire. Los `.safetensors` se abren con cualquier lector safetensors, pero el layout de bloques int8b64 no lo cargan `transformers` ni vLLM. No es un GGUF y no funciona en llama.cpp, Ollama ni TGI; para esos runtimes debe usarse Qwen/Qwen3.5-0.8B.
- Latencia y throughput: no disponibles.
- Almacenamiento: 2,5 GB de repositorio, con un archivo por cada una de las 24 capas de texto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Compatibilidad |
|---|---|---|---|---|---|
| tensorwire/Qwen3.5-0.8B-int8b64 | 0,8B (base declarado) | No disponible | safetensors int8b64 propietario | Apache-2.0 | Solo motor Tensorwire |
| Qwen/Qwen3.5-0.8B | 0,8B (base declarado) | No disponible | safetensors originales de Qwen | Apache-2.0 | transformers, vLLM y demas runtimes compatibles |
| Otras cuantizaciones de Qwen3.5-0.8B (GGUF, GPTQ, AWQ) | 0,8B (base declarado) | No disponible | No disponible en la informacion | Apache-2.0 (heredada) | llama.cpp, Ollama, vLLM segun formato |

La comparativa se limita a la familia y al formato porque no hay datos de rendimiento ni de contexto publicados para esta cuantizacion. La diferencia operativa principal frente al original es el ahorro de espacio a cambio de perder compatibilidad con el ecosistema estandar y de una pequena degradacion numerica.

## Limitaciones y advertencias

- Los pesos de 8 bits son aproximados: el autor advierte de que las respuestas pueden diferir de las del modelo original.
- Precision aritmetica reducida: 59 de 100 sumas correctas frente a 62 del original en BF16; no debe usarse como calculadora ni para calculo exacto.
- El truncado de BF16 a FP16 en los tensores que permanecen en FP16 provoca perdida de bits en valores muy pequenos.
- La matriz compartida de embedding y cabeza de salida del original esta duplicada aqui, lo que anade parametros respecto al modelo base.
- Compatibilidad restringida: los tensores cuantizados usan un layout de bloques propio que `transformers` y vLLM no pueden cargar; no es GGUF. El uso en produccion queda ligado al motor Tensorwire.
- Los benchmarks publicados en la tarjeta del modelo original no son validos para esta forma cuantizada.
- No hay datos sobre sesgos, alucinacion, idiomas soportados ni longitud de contexto; aplican las limitaciones y riesgos de la tarjeta del modelo original.
- La licencia Apache-2.0 permite uso comercial, pero esta cuantizacion es trabajo de Tensorwire y no ha sido revisada por Qwen ni por Alibaba Cloud; conviene conservar el aviso de copyright de Alibaba Cloud incluido en `LICENSE`.
- Verificar la integridad de las copias con `md5sum -c MANIFEST.md5` antes de usar; el repositorio se actualizo por ultima vez el 2026-12-31 y tiene 51 descargas y 1 like, por lo que el ecosistema de pruebas es muy limitado.

## Enlaces

- Repositorio de la cuantizacion: https://huggingface.co/tensorwire/Qwen3.5-0.8B-int8b64
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Revision del modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B/tree/2fc06364715b967f1860aea9cf38778875588b17
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B/blob/2fc06364715b967f1860aea9cf38778875588b17/LICENSE
- Papers, blogs, repos y demos adicionales: no disponibles en la informacion proporcionada.
