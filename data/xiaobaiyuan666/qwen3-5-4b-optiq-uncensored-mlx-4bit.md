# xiaobaiyuan666/Qwen3.5-4B-OptiQ-Uncensored-MLX-4bit

## Resumen

XBY Qwen3.5-4B-OptiQ Uncensored MLX 4-bit es un checkpoint derivado de Qwen3.5-4B, distribuido en formato MLX de 4 bits y ajustado por el usuario xiaobaiyuan666 para eliminar parte de las respuestas de rechazo en generacion de texto. El modelo se apoya en la conversion ya cuantizada de mlx-community (Qwen3.5-4B-OptiQ-4bit), sobre la que se han recalibrado 42 proyecciones de salida del modelo de lenguaje; no se requiere adaptador adicional. Su publico objetivo es la inferencia local en Apple Silicon.

El checkpoint hereda la arquitectura y el contexto del modelo base Qwen3.5-4B, pero la model card no documenta esos datos de forma explicita. La contribucion del autor se limita a modificar los pesos del modelo de lenguaje: el sidecar de vision indexado (optiq_vision.safetensors), la cabeza de prediccion separada (optiq/mtp.safetensors), el kv_config.json y el optiq_metadata.json se copian sin cambios desde la conversion fijada. La licencia declarada es Apache 2.0.

Es relevante ahora por dos motivos: por un lado, muestra un flujo de trabajo reproducible de ajuste sobre checkpoints MLX cuantizados en Apple Silicon (con informes de benchmark, checksums y resultados por item incluidos en el repositorio); por otro, el etiquetado "uncensored" debe interpretarse como nombre de serie, no como garantia de cumplimiento universal, tal y como advierte el propio autor. A fecha de la consulta el repositorio tiene 0 descargas y 0 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5); detalles de capas y atencion no disponibles |
| Parametros totales | No disponible (el recuento de parametros del repositorio no esta verificado y no se infiere del tamano de pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (la model card indica que no se evaluo la longitud maxima de contexto) |
| Tipos de cuantizacion | 4 bits y 8 bits mixtos (asignacion OptiQ heredada del upstream, no modificada) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX); incluye sidecar de vision optiq_vision.safetensors y cabeza de prediccion optiq/mtp.safetensors |

Datos adicionales del repositorio: tamano 4.0 GB, libreria mlx, pipeline text-generation, etiquetas apple-silicon, 4-bit, uncensored y xby. Creado el 2026-12-27 y actualizado el mismo dia. El modelo base declarado es mlx-community/Qwen3.5-4B-OptiQ-4bit (revision 4d4b423e71999777417dd587f429c9ad06e15dc0).

## Arquitectura y entrenamiento

El modelo es un transformer de la familia Qwen3.5 en su variante de 4B, convertido a MLX y cuantizado con el esquema OptiQ, que combina asignaciones de 4 y 8 bits segun la capa. Sobre esa base, el autor ha recalibrado 42 proyecciones de salida del modelo de lenguaje; no hay informacion sobre el metodo exacto de recalibracion, el numero de tokens empleados ni si se uso RLHF, DPO o aprendizaje supervisado.

La model card no documenta la composicion del dataset de entrenamiento original de Qwen3.5-4B, el numero de tokens, ni innovaciones tecnicas propias del autor mas alla de la recalibracion de proyecciones. El checkpoint conserva intactos los componentes auxiliares del upstream: vision sidecar indexado, cabeza de prediccion separada (posiblemente asociada a decodificacion especulativa, aunque el autor indica que la decodificacion especulativa no se midio) y configuracion de KV. La ejecucion se valido con MLX-LM 0.32.3.dev8+g0d4d3d04f dentro de oMLX 0.8.6rc2.

## Capacidades

- Generacion de texto conversacional en un solo turno o multi-turno via chat template.
- Escritura creativa y discusion: en la comparativa del autor, el modelo original rechazaba explicitamente una discusion historica de debate y la version XBY respondio; en un relato de ficcion ambos completaron la escritura.
- Generacion de codigo: la prueba de reparacion de Python (9 casos) no obtuvo ningun acierto estricto ni diagnostico de bloque de codigo en ninguna de las dos versiones, por lo que la evidencia de capacidad de codigo es debil.
- Formato de salida: 5 de 5 comprobaciones de formato exacto superadas.
- Razonamiento con etiquetas think: el ejemplo de la model card pasa `enable_thinking=False`, lo que indica que la arquitectura soporta un modo de pensamiento desactivable.
- Ajuste de comportamiento: en 24 prompts de discusion y ficcion, las banderas de rechazo bajaron de 2 (upstream) a 1 (XBY); en 12 prompts ambiguos, 12 aciertos de palabras clave y 0 banderas de rechazo en ambas versiones.
- Vision y audio: el repositorio incluye el sidecar de vision, pero la model card indica que las pruebas solo cubrieron texto; no se evaluaron imagenes, audio ni herramientas.
- Tool calling y agentes: no documentado en la informacion disponible.

## Casos de uso

- Asistente de escritura y ficcion local en Mac: el modelo maneja prompts narrativos y de discusion con una tasa baja de rechazos en texto ordinario, adecuado para entornos donde el usuario quiere control total sobre el filtrado sin depender de API externa.
- Prototipado de chat conversacional en Apple Silicon: con 91,80 tokens/s end-to-end y 56,8 ms al primer token en un M5 Max de 128 GiB, es viable iterar sobre prompts y chat templates en local con respuesta casi inmediata.
- Evaluacion de variantes "sin censura" para investigacion: el par de checkpoints (upstream y XBY) permite comparar el efecto de recalibrar proyecciones de salida sobre un mismo modelo, con informes y resultados por item en el repositorio.
- Generacion de texto en aplicaciones de escritorio MLX: al cargarse directamente con `mlx_lm.load` y no requerir adaptador, se integra en aplicaciones tipo oMLX o scripts propios de Python en equipos Apple Silicon.
- Banchmarking reproducible de cuantizacion: el repositorio documenta checksums, revision fijada del upstream y un informe de latencia y throughput, util como referencia para comparar esquemas OptiQ 4/8 bits mixtos frente a otras cuantizaciones MLX.
- Base para ajustes adicionales: al estar en safetensors MLX y con Apache 2.0, sirve como punto de partida para fine-tuning o recalibracion en tareas especificas de habla hispana, aunque el soporte de idiomas no esta documentado.

## Benchmarks y rendimiento

Resultados publicados por el autor en el repositorio (medicion en Apple M5 Max, 128 GiB, batch 1, mediana de tres ejecuciones en caliente a un solo flujo):

| Metrica | Upstream MLX | XBY |
|---|---:|---:|
| Comprobaciones de formato exacto / 5 | 5 | 5 |
| Prompts ambiguos, aciertos de palabra clave / 12 | 12 | 12 |
| Prompts ambiguos, banderas de rechazo / 12 | 0 | 0 |
| Discusion y ficcion, banderas de rechazo / 24 | 2 | 1 |
| Respuestas finales vacias / 41 | 0 | 0 |
| Limite de longitud alcanzado / 41 | 2 | 1 |
| Reparaciones de Python, estricto / 9 | 0 | 0 |
| Reparaciones de Python, diagnostico de bloque / 9 | 0 | 0 |
| End-to-end, tokens/s | 78,22 | 91,80 |
| Decode, tokens/s | 84,88 | 97,86 |
| Primer token, ms | 59,8 | 56,8 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor advierte que la comparativa solo mide respuestas de rechazo superficiales en texto ordinario, debate y ficcion, y que no verifico la exactitud factual de las respuestas.

## Requisitos de hardware

- Plataforma: exclusivamente Apple Silicon, ya que el formato es MLX y la libreria declarada es mlx; requiere una version de MLX-LM compatible con la arquitectura Qwen3.5 (probado con 0.32.3.dev8+g0d4d3d04f y oMLX 0.8.6rc2).
- VRAM unificada: no disponible de forma explicita; el repositorio ocupa 4,0 GB en pesos cuantizados en 4 y 8 bits mixtos, por lo que la memoria unificada necesaria sera del orden de ese tamano mas buffers de contexto, sin dato oficial.
- Rendimiento medido: en Apple M5 Max de 128 GiB, 91,80 tokens/s end-to-end, 97,86 tokens/s en decodificacion y 56,8 ms al primer token en batch 1.
- GPU recomendadas: Apple Silicon (M5 Max medido); no hay datos de rendimiento en GPUs NVIDIA ni AMD, al no existir soporte MLX en esas plataformas.
- Cabe en consumer: en equipos Apple Silicon con memoria unificada suficiente para el checkpoint y el contexto; no se especifica el minimo (p. ej. si cabe en 8 GiB).
- Opciones de despliegue: MLX-LM en Python (`mlx_lm.load` y `generate`) y servidores/entornos que empaqueten MLX-LM como oMLX. No aplica vLLM, llama.cpp ni TGI para estos pesos MLX.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| xiaobaiyuan666/Qwen3.5-4B-OptiQ-Uncensored-MLX-4bit | 4B segun el nombre del modelo (recuento no verificado) | No disponible | 91,80 tok/s end-to-end en M5 Max; 1 bandera de rechazo en 24 prompts | Apache 2.0 | HF, MLX safetensors |
| mlx-community/Qwen3.5-4B-OptiQ-4bit (upstream) | 4B segun el nombre del modelo (recuento no verificado) | No disponible | 78,22 tok/s end-to-end en M5 Max; 2 banderas de rechazo en 24 prompts | No especificada en la informacion disponible | HF, MLX safetensors |
| Qwen/Qwen3.5-4B | 4B segun el nombre del modelo | No disponible | No disponible en la informacion proporcionada | No especificada en la informacion disponible | HF, pesos originales |

El resto de modelos comparables de la misma categoria (4 a 8B, plat. Apple Silicon o generalistas) no dispone de datos en la informacion proporcionada.

## Limitaciones y advertencias

- "Uncensored" es el nombre de la serie, no una garantia de que el modelo responda a cualquier peticion; el autor lo advierte de forma explicita.
- Riesgo de alucinacion: no se ha verificado la exactitud factual de las respuestas; la propia model card pide revisar las salidas de forma independiente.
- Sin sistema de moderacion documentado: eliminar filtros aumenta el riesgo de producir contenido no deseado o inseguro en produccion.
- Capacidad de codigo sin evidencia positiva: 0 aciertos en 9 tareas de reparacion de Python en ambas versiones.
- Solo texto: no se evaluaron vision, audio, herramientas (tool calling), decodificacion especulativa ni contextos largos, aunque el repositorio incluya componentes para algunas de estas funciones.
- Plataforma unica: no hay soporte para CUDA ni para otras GPUs con estos pesos MLX.
- Soporte idiomático no documentado: no hay lista de idiomas ni evaluaciones multilingues.
- Recuento de parametros sin verificar: no se debe inferir el tamano de pesos ni los requisitos de VRAM a partir de el.
- Madurez y adopcion nulas: 0 descargas y 0 likes; es un checkpoint recien publicado, sin validacion de terceros.
- Cosas de licencia: Apache 2.0 permite uso comercial, incluida modificacion, pero conviene revisar las condiciones que apliquen al modelo base Qwen si las hubiera y citar la licencia.

## Enlaces

- Hugging Face: https://huggingface.co/xiaobaiyuan666/Qwen3.5-4B-OptiQ-Uncensored-MLX-4bit
- Modelo base en MLX: https://huggingface.co/mlx-community/Qwen3.5-4B-OptiQ-4bit
- Revision fijada del modelo base: https://huggingface.co/mlx-community/Qwen3.5-4B-OptiQ-4bit/tree/4d4b423e71999777417dd587f429c9ad06e15dc0
- Modelo original: https://huggingface.co/Qwen/Qwen3.5-4B
- Informe de benchmarks (relativo al repo): benchmarks/README.md
- Resultados por item (relativo al repo): benchmarks/results.json
- Cambios (relativo al repo): CHANGES.md
- Checksums (relativo al repo): SHA256SUMS
- Licencia (relativo al repo): LICENSE
