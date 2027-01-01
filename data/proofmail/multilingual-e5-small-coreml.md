# proofmail/multilingual-e5-small-coreml

## Resumen

`proofmail/multilingual-e5-small-coreml` es una conversion a Core ML del modelo de embeddings de frases `intfloat/multilingual-e5-small`, comprimida a 4 bits para ejecutarse en dispositivos Apple, incluidos iPhone, sin conexion de red. El autor es el usuario `proofmail` y el artefacto se publica bajo licencia MIT, heredada del modelo original. Su proposito es llevar la busqueda semantica y la similitud de frases a un entorno local y sin dependencias de servidor.

El modelo resuelve el problema de ejecutar un encoder multilingue de recuperacion densa en hardware de Apple con un consumo de memoria minimo: el paquete distribuido (`search-model-1.aar`, 62 MB) contiene el modelo Core ML y el vocabulario del tokenizador, con una ventana fija de 64 tokens y una salida de vectores de 384 dimensiones. Es relevante para desarrolladores que necesitan similitud de frases o busqueda offline en aplicaciones iOS/macOS, donde no cabe cargar un runtime de Python ni un modelo en formato safetensors o GGUF.

La arquitectura subyacente es un transformer de la familia E5 (encoder denso), cuantizado a 4 bits durante la conversion. El repositorio ocupa aproximadamente 0,1 GB y el modelo no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder denso (familia E5), convertido a Core ML y comprimido a 4 bits |
| Parametros totales | no disponible (el modelo base E5-small tiene del orden de 118 M, dato no confirmado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 64 tokens (ventana fija de entrada: `ids` y `mask` de forma 1 x 64) |
| Tipos de cuantizacion | 4 bits (compresion del modelo Core ML); pesos en precision mixta interna no especificada |
| Idiomas soportados | no disponible en la model card; hereda el caracter multilingue del modelo base |
| Licencia | MIT |
| Formato de pesos | Apple Archive (`.aar`) con `search.mlpackage` (Core ML) y `vocab.bin` (tokenizador en formato binario personalizado) |

## Arquitectura y entrenamiento

Se trata de un modelo de embeddings de frases basado en un transformer encoder, derivado de `intfloat/multilingual-e5-small`. La conversion a Core ML expone dos entradas: `ids` (Int32, 1 x 64) y `mask` (Float32, 1 x 64), y una salida `vector` de tipo Float32 de forma 1 x 384, que corresponde a la media (mean pooling) de los tokens. El modelo comprime los pesos a 4 bits para reducir el tamano del paquete a 62 MB.

No se dispone de informacion sobre el procedimiento de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO u otras tecnicas) en la informacion proporcionada. Si se describe el formato del tokenizador: `vocab.bin` almacena en little endian el numero de piezas (UInt32), y por cada pieza su longitud en bytes (UInt8), su score (Float32) y su texto en UTF-8. El autor indica que debe anteponerse el prefijo `query: ` a cada texto de entrada y que los textos se truncan a 64 tokens.

## Capacidades

- Generacion de embeddings de frases para similitud semantica (pipeline `sentence-similarity`).
- Recuperacion densa y busqueda semantica offline sobre corpus pequenos (ventana de 64 tokens por fragmento).
- Ejecucion local en dispositivos Apple, sin conexion de red, mediante Core ML.
- Multilingue: el modelo base es multilingue, aunque la model card no detalla la lista de idiomas.
- Entrada con prefijo `query: ` obligatorio para cada texto.
- No dispone de tool calling, generacion de texto, vision, audio ni modo de razonamiento (es un encoder de embeddings, no un modelo generativo).

## Casos de uso

- Busqueda semantica en apps iOS offline: el modelo genera vectores de 384 dimensiones que pueden indexarse en un almacen local (`MLIndex` o busqueda por producto escalar) para recuperar notas, contactos o documentos sin conexion.
- Clasificacion de textos por similitud con prototipos: comparar el embedding de una consulta con embeddings de etiquetas precalculadas para asignar categorias en el dispositivo.
- Deduplicacion de contenido local: detectar mensajes o registros duplicados o casi duplicados comparando embeddings de fragmentos de hasta 64 tokens.
- Filtrado de spam o contenido no deseado en el cliente: usar la distancia coseno frente a un conjunto de ejemplos etiquetados para decisiones rapidas y privadas en el dispositivo.
- Recomendacion de articulos o notas relacionadas: precalcular embeddings de fragmentos y recuperar los mas cercanos a la consulta del usuario en una app de lectura.
- Autocompletado de busqueda o sugerencia de etiquetas: obtener el vector de una consulta corta y mostrar las entradas cercanas del indice local.
- Agrupacion (clustering) de encuestas o feedback en campo: procesar respuestas breves en el dispositivo y agruparlas por similitud antes de sincronizar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el paquete distribuido ocupa 62 MB (repositorio de 0,1 GB) y debe caber en memoria del dispositivo Apple.
- GPU recomendadas: Apple Neural Engine, GPU Apple Silicon o CPU de dispositivos Apple; el uso de GPU NVIDIA no aplica porque el formato es Core ML.
- Cabe en consumer GPU: no es su objetivo; esta pensado para iPhone y Mac con hardware Apple.
- Opciones de despliegue: Core ML (integrable en apps Xcode), paquete `search.mlpackage`; no es compatible directamente con vLLM, llama.cpp, Ollama ni TGI, que requieren formatos como GGUF o safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada; con ventana de 64 tokens y 4 bits se espera baja latencia en dispositivos Apple, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| proofmail/multilingual-e5-small-coreml | no disponible | 64 tokens | Core ML (`.mlpackage` en `.aar`) | MIT | Hugging Face, 0 descargas en la consulta |
| intfloat/multilingual-e5-small (base) | no disponible en la ficha | mayor (contexto completo del modelo E5) | safetensors/PyTorch (segun modelo base) | MIT | Hugging Face |
| Otras variantes Core ML de E5 | no disponible | no disponible | Core ML | no disponible | no disponible |

La comparativa se limita al modelo base documentado en la propia model card; no hay datos de rendimiento ni de otras alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- Ventana de contexto muy reducida: los textos se truncan a 64 tokens, por lo que documentos largos deben fragmentarse.
- Requiere anteponer el prefijo `query: ` a cada texto; omitirlo degrada la calidad de los embeddings.
- El tokenizador no viene en formato estandar (Hugging Face) sino como `vocab.bin` con un formato binario propio, lo que condiciona la integracion.
- Formato especifico de Core ML: no se puede cargar en PyTorch, vLLM, llama.cpp ni Ollama sin conversion inversa.
- Riesgo de sesgos y alucinacion: no aplica alucinacion generativa, pero los embeddings pueden reflejar sesgos del modelo base; no hay analisis publicado en la informacion disponible.
- Restricciones de licencia: MIT permite uso comercial, pero conviene verificar la licencia del modelo base y de los datos de entrenamiento.
- La compresion a 4 bits puede reducir la precision de la similitud frente al modelo base en precision completa; no hay evaluaciones publicadas.
- Cero descargas y likes en el momento de la consulta: el artefacto no ha sido validado por la comunidad.
- Es un modelo de embeddings, no generativo: no puede usarse para generacion de texto ni dialogos.

## Enlaces

- Hugging Face: https://huggingface.co/proofmail/multilingual-e5-small-coreml
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
