# tensorwire/Qwen3.5-9B-int8b64

## Resumen
Qwen3.5-9B-int8b64 es una version cuantizada a 8 bits del modelo multimodal Qwen3.5-9B de Qwen (Alibaba Cloud), publicada por Tensorwire. Se trata de un checkpoint de 9.000 millones de parametros con capacidad image-text-to-text (entrada de imagen y texto, salida de texto) y 32 capas de texto, mas una torre de vision. El autor original del modelo es Qwen; Tensorwire solo ha modificado el formato numerico y la disposicion de los ficheros.

La relevancia practica de esta ficha es limitada para la mayoria de desarrolladores: los pesos usan un formato propietario de bloques int8 con escala FP16 por bloque de 64, un diseno de layout de ficheros por capa y un motor de ejecucion propio (Tensorwire). No son compatibles con transformers, vLLM ni llama.cpp, aunque los ficheros tengan extension `.safetensors`. El formato incluye una capa de multi-token prediction (MTP) del propio modelo para decodificacion especulativa.

La ficha recoge exclusivamente la informacion disponible en la model card y los metadatos del repositorio (14,8 GB). No se dispone de los resultados de benchmarks, idiomas soportados ni especificaciones completas del modelo base original en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con 32 capas de texto, torre de vision y capa MTP para decodificacion especulativa; presencia de capas de linear-attention segun la model card |
| Parametros totales | 9B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8b64: enteros con signo de 8 bits en bloques de 64 pesos con una escala FP16 por bloque; embedding, normas y torre de vision en FP16; cuatro tensores por capa de linear-attention en FP32 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Ficheros `.safetensors` con layout propietario de Tensorwire: 32 ficheros `L00000` a `L00031` (uno por capa), `skeleton.safetensors`, `vision.safetensors` y carpeta `mtp-draft-head/`; no compatible con GGUF ni con loaders estandar |
| Tamano del repositorio | 14,8 GB |
| Libreria | tensorwire |
| Modelo base | Qwen/Qwen3.5-9B (revision `c202236235762e1c871ad0ccb60c8ee5ba337b9a`) |

## Arquitectura y entrenamiento
El modelo base Qwen3.5-9B es un transformer multimodal con 32 capas de texto y una torre de vision, y una capa de multi-token prediction que se usa para decodificacion especulativa. La model card de la version cuantizada menciona capas de linear-attention, pero no detalla su configuracion ni el numero de cabezas, dimensiones ocultas o funcion de activacion. No hay informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

La intervencion de Tensorwire se limita a tres cambios: cuantizar a int8b64 las capas lineales y la cabeza de salida del modelo de texto (y tambien la capa draft y su cabeza), usando como escala el mayor peso de cada bloque; truncar a FP16 los tensores que estaban en BF16 (con perdida de bits en valores muy pequenos); y reorganizar los tensores en un fichero por capa. El embedding, las normas de atencion y MLP y la torre de vision quedan en FP16. Cada fila de una matriz de pesos almacena primero todos sus enteros y despues sus escalas. No hay informacion sobre el impacto de la cuantizacion en calidad, mas alla de la advertencia del autor de que las respuestas pueden diferir del modelo original.

## Capacidades
- Generacion de texto conversacional a partir de entradas de imagen y texto (pipeline `image-text-to-text`).
- Comprension de imagenes y descripcion o razonamiento visual, segun la tarea image-text-to-text declarada.
- Razonamiento multimodulo enunciado en el nombre del modelo (Qwen3.5), aunque no hay detalle de modo thinking ni de etiquetas think en la informacion disponible.
- Decodificacion especulativa mediante la capa MTP incluida en `mtp-draft-head/`, solo con el motor Tensorwire.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Comprobacion de integridad de la descarga mediante `MANIFEST.md5`.

## Casos de uso
- Evaluacion y comparacion de cuantizacion int8: usar este checkpoint junto con el original Qwen/Qwen3.5-9B para medir la degradacion de calidad en tareas de descripcion de imagenes y VQA dentro del motor Tensorwire. Es el caso mas realista dado el formato propietario.
- Analisis de documentos con imagenes en un entorno controlado: extraer texto de capturas, formularios o graficos y generar resumenes estructurados, siempre que el despliegue se haga con el motor Tensorwire y no con vLLM o transformers.
- Atencion al cliente con soporte visual: gestionar conversaciones multi-turno en las que el usuario adjunta capturas de error o productos; la idoneidad depende de la longitud de contexto, que no se especifica.
- Generacion asistida de codigo a partir de capturas de pantalla o diagramas: el pipeline image-text-to-text permite convertir imagenes de interfaz o diagramas en fragmentos de codigo, aunque no se documenta tool calling.
- Prototipado de asistentes de accesibilidad: describir imagenes o leer pantallas en alto volumen una vez validado el rendimiento del motor Tensorwire, con la ventaja de un peso de 14,8 GB en disco.
- Verificacion de integridad en pipelines de distribucion de modelos: usar `MANIFEST.md5` y `chain-freeze.json` para auditar la correspondencia entre tensores cuantizados y formas originales antes de mover pesos entre entornos.
- Benchmark interno de decodificacion especulativa: medir el incremento de throughput que aporta la capa MTP del modelo frente a decodificacion autoregresiva estandar con el motor Tensorwire.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card advierte explicitamente de que las puntuaciones que aparecen en la tarjeta del modelo original pertenecen a los pesos originales y no a esta forma cuantizada.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible. El repositorio ocupa 14,8 GB en disco, pero no se debe derivar de ese dato un requisito de VRAM, ya que la model card indica que el recuento de parametros no esta verificado y el formato mezcla int8b64, FP16 y FP32.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Encaje en GPU de consumo: no determinable con los datos disponibles.
- Opciones de despliegue: exclusivamente el motor Tensorwire. Los `.safetensors` abren en cualquier lector safetensors, pero los tensores cuantizados usan un layout de bloques propietario que transformers y vLLM no pueden cargar; no es un GGUF para llama.cpp ni compatible con Ollama o TGI.
- Latencia y throughput estimados: no disponible. La inclusion de la capa MTP sugiere que el motor Tensorwire puede aplicar decodificacion especulativa, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Compatibilidad | Licencia |
|---|---|---|---|---|---|
| Qwen3.5-9B-int8b64 (este) | 9B (no verificado) | No disponible | int8b64 propietario en `.safetensors` | Solo motor Tensorwire | Apache-2.0 |
| Qwen/Qwen3.5-9B (original) | 9B | No disponible | BF16/FP16 safetensors | transformers, vLLM y otros loaders estandar | Apache-2.0 |
| Otras cuantizaciones de Qwen3.5-9B | 9B | No disponible | No disponible | No disponible | No disponible |

Las dos primeras filas son el mismo modelo en dos formas; la diferencia relevante para produccion es que la version de Tensorwire exige un motor no estandar y puede alterar las respuestas frente al original. No se dispone de datos de otros modelos comparables (contexto, benchmarks ni licencia) en la informacion proporcionada.

## Limitaciones y advertencias
- Los pesos int8b64 se aproximan a los originales pero no son identicos: las respuestas pueden diferir del modelo Qwen3.5-9B sin cuantizar.
- Los benchmarks del modelo original no son aplicables a esta version.
- El truncado de BF16 a FP16 pierde precision en valores muy pequenos.
- No es un GGUF y no se puede cargar con llama.cpp, Ollama, transformers ni vLLM; requiere el motor Tensorwire.
- No es un trabajo revisado por Qwen ni por Alibaba Cloud: la model card declara explicitamente que Tensorwire realizo los cambios y que Qwen y Alibaba Cloud no los han revisado.
- Licencia Apache-2.0, la misma que el modelo original; el texto completo y el aviso de copyright de 2026 de Alibaba Cloud estan en el fichero LICENSE del repositorio.
- Riesgo de alucinacion, sesgos conocidos y limitaciones de idioma: no disponibles de forma especifica; aplican las advertencias de la model card del modelo original.
- El modelo base es multimodal, por lo que su comportamiento depende de la calidad de la torre de vision, que aqui se conserva en FP16 sin cuantizar.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin evidencia comunitaria de uso en produccion.
- Verificar siempre la descarga con `md5sum -c MANIFEST.md5` en la carpeta principal y de nuevo en `mtp-draft-head/`.

## Enlaces
- Repositorio del modelo cuantizado: https://huggingface.co/tensorwire/Qwen3.5-9B-int8b64
- Modelo base original: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia del modelo base (revision `c202236235762e1c871ad0ccb60c8ee5ba337b9a`): https://huggingface.co/Qwen/Qwen3.5-9B/blob/c202236235762e1c871ad0ccb60c8ee5ba337b9a/LICENSE
