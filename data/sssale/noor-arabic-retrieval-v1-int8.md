# Sssale/noor-arabic-retrieval-v1-int8

## Resumen

`Sssale/noor-arabic-retrieval-v1-int8` es una conversion a ONNX con precision numerica reducida del modelo de recuperacion de frases en arabe `omarelshehy/Arabic-Retrieval-v1.0`, que a su vez deriva de AraBERT (`aubmindlab/bert-base-arabertv02`). No se trata de un modelo nuevo ni reentrenado: los pesos son los del autor original y solo se han cambiado el formato de fichero y la precision numerica. El repositorio publica dos variantes cuantizadas, una de 4 bits por bloques (`pack/model_quantized.onnx`, 118,29 MB) y otra con int8 dinamico (`onnx/model_quantized.onnx`, 135,78 MB).

El modelo resuelve la tarea de *sentence similarity* y recuperacion de pasajes en arabe: genera embeddings de frases que se comparan por similitud coseno para localizar fragmentos relevantes ante una consulta. Su interes practico radica en que reduce el tamano del repositorio a 0,3 GB y permite ejecutar inferencia en dispositivos modestos, incluidos moviles Android arm64, con una deriva de similitud coseno medida de 0,986 de mediana (minimo 0,942) en la version de 4 bits frente al export fp32.

La licencia es la AraBERT Software License Agreement, heredada del modelo base, y la model card del proyecto incluye el aviso legal correspondiente de la American University of Beirut. El repositorio acumula 124 descargas y 0 *likes* en la fecha de consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT (base), exportada a ONNX |
| Parametros totales | no disponible (derivado de un BERT base con vocabulario AraBERT) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (limitada por la arquitectura BERT base de origen) |
| Tipos de cuantizacion | 4 bits por bloques (block size 16, asimetrica, activaciones en float32) en `pack/model_quantized.onnx`; int8 dinamico per-channel en `onnx/model_quantized.onnx`; export fp32 de referencia sin publicar como fichero de inferencia |
| Idiomas soportados | arabe (`ar`) |
| Licencia | AraBERT Software License Agreement (`other`, `license_name: arabert`) |
| Formato de pesos | ONNX (`pack/model_quantized.onnx`, `onnx/model_quantized.onnx`) y `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo original es un encoder BERT base afinado para recuperacion de frases en arabe, construido sobre AraBERT v02 (`aubmindlab/bert-base-arabertv02`). Esta version concreta no fue reentrenada: el proceso consistio en exportar los safetensors oficiales a ONNX en fp32 (con similitud coseno de 1,0000 frente a la referencia PyTorch en el conjunto de comprobacion) y aplicar despues dos esquemas de cuantizacion.

En la version 2 (`pack/model_quantized.onnx`) se cuantizaron todos los pesos `MatMul` a 4 bits mediante `MatMulNBits` con tamano de bloque 16, esquema asimetrico y `accuracy_level=0`, usando ONNX Runtime 1.28.0; las activaciones permanecen en float32 y la tabla de embeddings de tokens se almacena en uint8 con una escala y un punto cero por fila. En la version 1 (`onnx/model_quantized.onnx`) se aplico `quantize_dynamic` con QUInt8, per-channel y `reduce_range=False`, lo que produjo una deriva media de similitud coseno de 0,967 (minimo 0,918) frente a la referencia PyTorch. La version 2 mejora la consistencia entre dispositivos: sobre 435 preguntas en arabe frente al fp32, la mediana de coseno es 0,986 y el minimo 0,942; ademas, el mismo fichero genero los mismos vectores en x64 (ONNX Runtime 1.28.0) y en un telefono Android arm64 (1.28.2), con coseno minimo de 1,000000, mientras que la version 1 presentaba diferencias entre dispositivos (minimo 0,967). No se proporcionan datos sobre tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO del modelo original.

## Capacidades

- Generacion de embeddings de frases en arabe para similitud semantica (`pipeline_tag: sentence-similarity`).
- Recuperacion de pasajes e implementacion de buses vectoriales por similitud coseno.
- Compatibilidad con *text-embeddings-inference* y con los *endpoints* estandar de Hugging Face (`endpoints_compatible`).
- Ejecucion en CPU y en dispositivos arm64 mediante ONNX Runtime, incluida verificacion en telefono Android.
- Compatible con aplicaciones que usan el empaquetado `pack` del autor (ficheros `azkar.nmvi` y `muyassar.nmvi` mencionados en la model card).
- No soporta tareas generativas: al ser un encoder BERT no produce texto, codigo ni razonamiento multi-paso.
- Soporte multilingue: unicamente arabe (`ar`).

## Casos de uso

- Busqueda semantica de documentacion en arabe: indexar pasajes como vectores y recuperar los fragmentos mas cercanos a la consulta del usuario mediante similitud coseno.
- Busqueda de respuestas en corpus religiosos: el autor indica que `pack/azkar.nmvi` y `pack/muyassar.nmvi` contienen vectores de pasajes generados con este modelo, lo que sirve de ejemplo de aplicacion real en aplicaciones de escritorio o movil.
- Deteccion de duplicados y near-duplicates en articulos arabes: comparar embeddings de pares de frases y fijar un umbral de coseno para marcar contenido repetido.
- Agrupacion (*clustering*) de tickets o comentarios de clientes en arabe: agrupar por proximidad de embeddings para enrutar incidencias sin depender de palabras clave.
- RAG en local o en edge: el fichero de 4 bits ocupa 118,29 MB y permite construir una etapa de recuperacion sobre dispositivos Android o portatiles sin GPU, reduciendo la latencia de red.
- Filtrado previo en pipelines multilingues: usar este modelo solo para el tramo en arabe y delegar el resto de idiomas en otros sistemas, aprovechando que el coste de inferencia es bajo.
- Prototipos con *text-embeddings-inference*: el tag `text-embeddings-inference` permite desplegar el modelo en un servidor compatible con la API de endpoints de Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros). El autor solo reporta metricas de fidelidad de la cuantizacion respecto al export fp32:

| Metrica | pack/model_quantized.onnx (4 bits) | onnx/model_quantized.onnx (int8) |
|---|---|---|
| Coseno mediano vs. fp32 | 0,986 | 0,967 |
| Coseno minimo vs. fp32 | 0,942 | 0,918 |
| Consistencia entre x64 y arm64 | 1,000000 (minimo) | 0,967 (minimo) |
| Tamano del fichero | 118,29 MB | 135,78 MB |
| SHA-256 | `6dce005ef2e434f7de42a1ffb4d11a25f0c96b91f7c878c4021d5d3b2702cf79` | `1033f545dc22867a57b915074cb07c0197ffaed97a65e599184d746c756432fa` |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el fichero de pesos ocupa 118,29 MB (4 bits) o 135,78 MB (int8), por lo que cabe en memoria de CPU con margen amplio.
- GPU recomendadas: no disponible; el modelo esta pensado para ONNX Runtime y la model card menciona ejecucion en x64 y en un telefono Android arm64, sin referencias a GPU.
- Cabe en GPU de consumo: si, al tratarse de un modelo BERT base cuantizado; no se especifica que tarjetas han sido validadas.
- Opciones de despliegue: ONNX Runtime 1.28.x (usado en la conversion), *text-embeddings-inference* y endpoints compatibles de Hugging Face.
- Latencia y throughput: no disponibles. Solo se documenta la verificacion de vectores identicos entre x64 y arm64 con la version 2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Sssale/noor-arabic-retrieval-v1-int8` (este) | no disponible (BERT base) | no disponible | sin benchmarks; coseno mediano 0,986 vs. fp32 | AraBERT License | ONNX, 0,3 GB de repo |
| `omarelshehy/Arabic-Retrieval-v1.0` | no disponible (BERT base) | no disponible | no disponible | Apache-2.0 | safetensors oficiales |
| `aubmindlab/bert-base-arabertv02` | no disponible (BERT base) | no disponible | no disponible | AraBERT License | safetensors |
| Alternativas de embeddings en arabe de otros autores | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica diferencia documentada frente al modelo original es el formato (ONNX frente a safetensors) y la precision numerica, con una deriva de coseno mediana de 0,986 en la variante de 4 bits.

## Limitaciones y advertencias

- No es un modelo nuevo ni reentrenado: los pesos pertenecen al autor original (`omarelshehy/Arabic-Retrieval-v1.0`) y a AraBERT; cualquier evaluacion de calidad debe remitirse a esas fuentes.
- La cuantizacion introduce una deriva medible frente al fp32 (minimo 0,942 en la variante de 4 bits), por lo que los umbrales de similitud deben recalibrarse en el dominio de uso.
- La version int8 dinamica puede producir salidas distintas segun la arquitectura de CPU; el autor recomienda verificar en el dispositivo objetivo.
- El modelo solo soporta arabe; no se garantiza comportamiento en otros idiomas ni en texto mixto.
- Al ser un encoder BERT, no genera texto ni razona: no debe emplearse para tareas de QA generativa o summarization.
- Licencia AraBERT: el aviso legal indica que el software se distribuye "AS IS", sin garantias de comerciabilidad, idoneidad para un proposito concreto ni de no infraccion de derechos de terceros; conviene revisar el texto completo de `LICENSE` antes de uso comercial.
- Los ficheros de la version 1 y la version 2 comparten nombre (`model_quantized.onnx`); solo el SHA-256 los distingue, lo que facilita descargar la variante equivocada.
- Los vectores de `pack/muyassar.nmvi` no se recalcularon con la version 2 y siguen correspondiendo a la version 1, lo que puede introducir inconsistencias si se mezclan indices.
- Riesgo de alucinacion en recuperacion: al ser un modelo de embeddings, las respuestas erroneas se manifiestan como pasajes irrelevantes; conviene combinar con filtros lexicales o re-ranking.
- No se han publicado evaluaciones de sesgo ni datasets de entrenamiento, por lo que no se puede auditar la composicion del corpus original.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Sssale/noor-arabic-retrieval-v1-int8
- Modelo original: https://huggingface.co/omarelshehy/Arabic-Retrieval-v1.0
- Modelo base AraBERT: https://huggingface.co/aubmindlab/bert-base-arabertv02
- Repositorio AraBERT (licencia): https://github.com/aub-mind/arabert/blob/6fcebaebc97844d4b498900daa6314257f22c042/arabert/LICENSE
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0.txt
- Cita AraBERT (LREC 2020): Antoun, W., Baly, F., Hajj, H., "AraBERT: Transformer-based Model for Arabic Language Understanding", LREC 2020 Workshop, 2020.
