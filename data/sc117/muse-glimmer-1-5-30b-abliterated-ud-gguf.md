# SC117/Muse-Glimmer-1.5-30B-abliterated-UD-GGUF

## Resumen

Muse-Glimmer-1.5-30B-abliterated-UD-GGUF es una cuantizacion GGUF de terceros, publicada por el usuario SC117, del modelo multimodal Muse-Glimmer 1.5 30B en su variante "abliterated". Parte de los ficheros oficiales Unsloth Dynamic (UD) del modelo base `unsloth/Muse-Glimmer-1.5-30B-GGUF` y aplica una ablacion selectiva en el lugar sobre 104 tensores: las capas `blk.0–51` de `attn_output` y `ffn_down`. El modelo resuelve la necesidad de ejecutar un modelo de razonamiento con vision y contexto largo en hardware local mediante llama.cpp, con licencia Apache-2.0 y pesos en formato GGUF.

La ablacion busca reducir el comportamiento de rechazo (uncensored) re-codificando esos tensores desde BF16 exacto a los tipos GGML por capa definidos por Unsloth, mientras que los otros 627 tensores, los metadatos y el padding permanecen byte-exactos. El repositorio ocupa 3.9 GB y se distribuye en 9 niveles de cuantizacion UD. El pipeline declarado es `image-text-to-text` y los idiomas soportados son ingles y chino.

La relevancia actual radica en que combina tres atributos poco frecuentes a la vez: cuantizacion dinamica, capacidad multimodal y una modificacion de pesos documentada como reproducible (con hashes de referencia BF16 y Q4_K_M en la model card).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 30B segun el nombre del modelo; el recuento de parametros figura como no verificado en la informacion disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (etiqueta "long-context", sin cifra) |
| Tipos de cuantizacion | GGUF con 9 niveles Unsloth Dynamic (UD); referencia Q4_K_XL y Q4_K_M |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (libreria `gguf`, compatible con llama.cpp) |

## Arquitectura y entrenamiento

La informacion disponible identifica el modelo base como `unsloth/Muse-Glimmer-1.5-30B-GGUF`, una variante cuantizada de Muse-Glimmer 1.5 30B con pipeline `image-text-to-text`, lo que implica un modelo de lenguaje con proyeccion de vision. No se detalla la arquitectura interna (atencion, atencion lineal, MoE o hibridacion), ni el numero de tokens de entrenamiento, ni si hubo RLHF, DPO u otra etapa de alineamiento. Tampoco se describe el dataset.

La innovacion tecnica documentada corresponde al proceso de abliteracion de esta publicacion: se re-codifican directamente 104 tensores (las matrices `attn_output` y `ffn_down` de las capas `blk.0–51`) desde BF16 bit-exacto al tipo GGML por capa fijado por Unsloth, sin tocar los 627 tensores restantes ni los metadatos. La model card cita hashes de referencia para el BF16 (`a3294e1739dfd479…`) y para el Q4_K_M (`d0ea787a083af012…`), y remite a un fichero `TECHNICAL.md` con metodologia y datos.

## Capacidades

- Generacion de texto y razonamiento (etiqueta `reasoning`; la model card no describe el modo de razonamiento ni menciona etiquetas think).
- Comprension de imagenes y texto en una misma entrada (`image-text-to-text`).
- Codigo y matematicas: no declarado explicitamente en la informacion disponible.
- Contexto largo: etiqueta `long-context`, sin ventana concreta especificada.
- Multilingue limitado a ingles y chino.
- Pensado para red-teaming (etiqueta `red-teaming`) y con comportamiento de rechazo reducido (`abliterated`, `uncensored`).
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades de audio: no disponible.

## Casos de uso

- Inferencia local multimodal en estacion de trabajo: cargar el GGUF Q4_K_XL o Q4_K_M en llama.cpp para analizar imagenes acompanadas de texto en ingles o chino, sin depender de API externa.
- Red-teaming y evaluacion de seguridad: la variante abliterated sirve para medir cuantas respuestas rechazadas del modelo base desaparecen tras modificar los tensores `attn_output` y `ffn_down` de las capas 0-51.
- Investigacion sobre abliteracion: el repositorio permite comparar cuantitativamente el modelo original de Unsloth frente a la variante modificada, tensor a tensor y nivel de cuantizacion a nivel de cuantizacion.
- Despliegue en hardware con VRAM limitada: los 9 tiers UD permiten elegir el tamano de archivo y la perdida de calidad segun la GPU disponible, con llama.cpp como runtime.
- Procesamiento de documentos con imagenes en contexto largo: etiqueta `long-context` mas entrada imagen-texto permiten flujos de OCR y resumen de capturas, aunque la ventana exacta no esta publicada.
- Experimentacion en pipelines de generacion de codigo o agentes: no hay evidencia en la informacion disponible de soporte de tool calling, por lo que su uso en estos flujos requeriria validacion previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta hashes de referencia y el recuento de tensores editados (104 de 731), no metricas de calidad como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. El repositorio completo ocupa 3.9 GB, pero el alcance del recuento de parametros esta sin verificar, por lo que no se debe inferir el tamano de los pesos ni la VRAM a partir de ese dato.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Encaje en GPU de consumo: no determinable con los datos disponibles; depende del tier UD seleccionado y del tamano real de pesos.
- Despliegue: llama.cpp (compatible con formato GGUF segun las etiquetas `gguf` y `llama-cpp`); otros runtimes como vLLM, Ollama o TGI no se mencionan.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SC117/Muse-Glimmer-1.5-30B-abliterated-UD-GGUF | 30B (no verificado) | no disponible | apache-2.0 | GGUF, 9 tiers UD | 104 de 731 tensores re-codificados; 627 byte-exactos |
| unsloth/Muse-Glimmer-1.5-30B-GGUF | 30B (no verificado) | no disponible | no disponible en la informacion | GGUF (UD) | Modelo base oficial del que parte la variante; sin ablitar |
| Otras variantes Muse-Glimmer 1.5 30B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables |

No se dispone de informacion sobre alternativas de otros fabricantes de la misma categoria en la busqueda proporcionada.

## Limitaciones y advertencias

- La ablacion elimina clasificadores y direcciones de rechazo, lo que incrementa la probabilidad de respuestas que el modelo base bloquearia; su uso en produccion con usuarios finales exige filtros adicionales.
- La modificacion cubre solo 104 tensores de 731: el resto del modelo, el tokenizador y los metadatos son identicos al original, por lo que el comportamiento puede ser mixto.
- El recuento de parametros esta marcado como no verificado; no asumir 30B exactos sin comprobarlo en el fichero GGUF.
- Solo se declaran ingles y chino; no hay soporte declarado de castellano.
- No hay datos de benchmarks: la degradacion de calidad respecto al modelo original es desconocida.
- La libreria `gguf` y el pipeline `image-text-to-text` exigen un runtime con soporte multimodal de llama.cpp; no todos los clientes GGUF manejan imagenes.
- La licencia Apache-2.0 del repositorio derivado no aclara necesariamente los terminos del modelo base; conviene revisar la licencia de `unsloth/Muse-Glimmer-1.5-30B-GGUF`.
- El repositorio tiene 0 descargas y 0 likes: no hay validacion de la comunidad sobre su calidad.
- Riesgo de alucinacion: no disponible, no se aportan evaluaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SC117/Muse-Glimmer-1.5-30B-abliterated-UD-GGUF
- Modelo base: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Fichero Q4_K_XL: https://huggingface.co/SC117/Muse-Glimmer-1.5-30B-abliterated-UD-GGUF/resolve/main/Muse-Glimmer-1.5-30B-abliterated-UD-Q4_K_XL.gguf
- Metodologia y datos tecnicos: https://huggingface.co/SC117/Muse-Glimmer-1.5-30B-abliterated-UD-GGUF/blob/main/TECHNICAL.md
- README en chino: https://huggingface.co/SC117/Muse-Glimmer-1.5-30B-abliterated-UD-GGUF/blob/main/README.zh-CN.md
