# VanModers114/East_Frisian_Whisper_Tiny

## Resumen

East Frisian Whisper Tiny es un ajuste fino de `openai/whisper-tiny` orientado al reconocimiento automatico del habla (ASR) en bajo sajon de Frisia Oriental (Oostfräisk), una variedad regional de escaso soporte en los sistemas ASR genericos. Lo publica el usuario VanModers114 en Hugging Face y se distribuye en dos formatos: un checkpoint nativo de Transformers en la raiz del repositorio y una variante ONNX cuantizada a INT8 para inferencia sin conexion.

El modelo hereda la arquitectura encoder-decoder transformer de Whisper Tiny, con 37.761.024 parametros y una ventana de audio de 30 segundos (entrada mono a 16 kHz muestreada a 480.000 muestras). El uso previsto exige el token de idioma dedicado `<|frs|>` para forzar la transcripcion en esta variedad linguistica, algo que los Whisper originales no contemplan de forma especifica.

Su relevancia es acotada pero clara: cubre una lengua regional con muy pocos recursos publicos y ofrece un camino de despliegue ligero (modelo de 0,2 GB en repositorio, ONNX INT8) para transcripcion en entornos con hardware modesto o sin acceso a red. El repositorio no registra descargas ni likes en el momento de la consulta y no declara licencia explicita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper Tiny) |
| Parametros totales | 37.761.024 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | Ventana de audio de 30 s (entrada de 480.000 muestras a 16 kHz); contexto de texto derivado de Whisper Tiny, no disponible de forma explicita |
| Tipos de cuantizacion | INT8 (directorio `onnx/int8`), ademas de pesos sin cuantizar en safetensors |
| Idiomas soportados | `frs` (bajo sajon de Frisia Oriental) |
| Licencia | no disponible |
| Formato de pesos | Safetensors (checkpoint de Transformers), ONNX (INT8) |

## Arquitectura y entrenamiento

La base es `openai/whisper-tiny`, un transformer encoder-decoder con 37,76 millones de parametros disenado originalmente para ASR multilingue. El ajuste fino se ha realizado sobre habla leida real, frases sinteticas, pronunciaciones regionales y palabras aisladas en Oostfräisk, segun declara la model card del autor. Se emplea el token de idioma `<|frs|>` para la transcripcion; el flujo de inferencia ONNX descrito implica alimentar el encoder con audio mono float32 a 16 kHz rellenado a la derecha hasta la forma `[1,480000]`, pasar el tensor `cross` resultante al decoder junto con la secuencia completa de tokens int64 iniciada por el `prefix` de `mobile.json`, aplicar supresion de tokens y decodificar de forma codiciosa hasta EOS, concatenando los bytes de los tokens antes de decodificar UTF-8.

La model card no documenta el numero de tokens de entrenamiento, la composicion exacta del dataset, el esquema de optimizacion ni el uso de tecnicas como RLHF o DPO, por lo que esos extremos quedan como no disponibles. Tampoco se especifica una innovacion tecnica propia mas alla del proceso de ajuste y la exportacion a ONNX INT8.

## Capacidades

- Reconocimiento automatico del habla en bajo sajon de Frisia Oriental (`frs`) a partir de audio mono de 16 kHz.
- Transcripcion por lotes con ventana de hasta 30 segundos por pasada, heredada de Whisper Tiny.
- Inferencia offline mediante el export ONNX INT8 del directorio `onnx/int8` (tres archivos que deben descargarse completos).
- Decodificacion codiciosa con supresion de tokens y decodificacion UTF-8 a partir de bytes de token.
- Soporte de ids de idioma de Whisper: la model card indica usar `<|frs|>` para esta variedad.
- No se declaran capacidades de traduccion, tool calling, function calling, agentes, razonamiento multi-paso ni vision. Al derivar de Whisper Tiny, no debe asumirse ninguna de ellas sin validacion previa.

## Casos de uso

- Transcripcion de entrevistas orales en bajo sajon de Frisia Oriental: el modelo convierte grabaciones de 16 kHz en texto para archivos de historia oral, con ventanas de 30 s y decodificacion codiciosa para reducir latencia.
- Digitalizacion de material didactico regional: procesado de lecturas grabadas por hablantes nativos o aprendices, aprovechando que el ajuste incluye pronunciaciones regionales.
- Subtitulado de contenido local de baja produccion: generacion de transcripciones base para videos comunitarios o divulgativos en esta variedad linguistica.
- Investigacion linguistica y dialectologia: obtencion de transcripciones de referencia para anotacion y analisis de fonetica y lexico en Oostfräisk.
- Despliegue en dispositivos de borde: la variante ONNX INT8 permite ejecutar la transcripcion sin GPU dedicada y sin conexion a internet, en aplicaciones de escritorio o sistemas embebidos.
- Archivado de palabras y listas de vocabulario aisladas: el modelo se evalua especificamente en palabras sueltas, por lo que encaja en tareas de catalogacion lexica con clips cortos.
- Evaluacion comparativa de ASR regional: util como linea base para medir mejoras posteriores en variedades de bajo sajon con WER y CER.

## Benchmarks y rendimiento

Resultados publicados en la model card del autor. Las coincidencias exactas ignoran diferencias de mayusculas y puntuacion bajo la normalizacion del proyecto. El split "real" comparte hablantes con el conjunto de entrenamiento, las palabras Tjaark se incluyeron en entrenamiento con grabaciones sinteticas separadas y las palabras retenidas miden generalizacion de vocabulario. Estas cifras no miden pronunciacion de aprendices.

| Formato | Conjunto | Exactos | WER | CER |
|---|---|---:|---:|---:|
| PyTorch | Frases reales | 18/177 | 22,99 % | 7,87 % |
| PyTorch | Palabras sinteticas retenidas | 184/499 | 66,13 % | 15,85 % |
| PyTorch | Palabras Tjaark | 44/45 | 2,22 % | 0,48 % |
| PyTorch | Frases Tjaark | 10/14 | 15,09 % | 3,19 % |
| ONNX INT8 | Frases reales | 21/177 | 23,16 % | 7,99 % |
| ONNX INT8 | Palabras sinteticas retenidas | 181/499 | 66,53 % | 15,82 % |
| ONNX INT8 | Palabras Tjaark | 44/45 | 2,22 % | 0,48 % |
| ONNX INT8 | Frases Tjaark | 10/14 | 15,09 % | 3,19 % |

La cuantizacion INT8 apenas degrada el rendimiento: el WER en frases reales pasa de 22,99 % a 23,16 % y en palabras retenidas de 66,13 % a 66,53 %, con CER practicamente identicos en el resto de conjuntos. La model card no publica comparaciones frente a otros modelos.

## Requisitos de hardware

- VRAM estimada: al tratarse de un modelo de 37,76 millones de parametros (repositorio de 0,2 GB), la inferencia en FP32 ronda 0,15 GB de pesos; en INT8 aproximadamente 0,04 GB, mas el estado de activacion de la ventana de 30 s.
- Cabe con holgura en cualquier GPU de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU sola con la variante ONNX.
- GPU recomendadas para produccion: una unica A100 o H100 esta sobredimensionada para este tamano; basta una T4, L4 o A10 para lotes moderados.
- Opciones de despliegue: Transformers (checkpoint de la raiz) y ONNX Runtime (directorio `onnx/int8`, descargando sus tres archivos). No se declara compatibilidad especifica con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma / tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| East Frisian Whisper Tiny | 37.761.024 | `frs`, ASR | no disponible | Hugging Face (VanModers114) |
| openai/whisper-tiny | 37,76 M (mismo orden) | ASR multilingue sin `frs` especifico | MIT (modelo base) | Hugging Face (openai) |
| No disponible | - | - | - | - |

No se han identificado en la informacion disponible otros ajustes de Whisper especificos para bajo sajon de Frisia Oriental con los que comparar rendimiento.

## Limitaciones y advertencias

- La licencia no esta declarada en el repositorio, por lo que el uso comercial no puede asumirse permitido; deberia verificarse con el autor o la licencia de `openai/whisper-tiny` como base.
- Las cifras de "frases reales" comparten hablantes con el entrenamiento, lo que puede sobreestimar el rendimiento en hablantes nuevos.
- El WER en palabras sinteticas retenidas es alto (66,13 %), indicando poca generalizacion de vocabulario fuera del entrenamiento.
- Las puntuaciones no miden pronunciacion de aprendices; no son un indicador valido para evaluar fluidez o acento.
- El modelo es un ajuste muy joven (creado y actualizado el mismo dia) con 0 descargas y 0 likes, sin validacion externa.
- No se documentan tecnicas de mitigacion de sesgos ni evaluacion de alucinacion; al ser un ASR de 37 M de parametros de Whisper Tiny, son esperables errores de transcripcion en audio ruidoso o con acentos no vistos.
- Sin soporte declarado de puntuacion, mayusculas consistentes ni normalizacion en la salida: las comparaciones exactas del autor ignoran esas diferencias.
- El procedimiento ONNX requiere un flujo manual concreto (padding a `[1,480000]`, `prefix` de `mobile.json`, supresion de tokens y concatenacion de bytes antes de UTF-8); no usarlo correctamente degrada o invalida la salida.
- No hay rendimiento medido de latencia ni throughput, por lo que la estimacion de carga en produccion debe hacerse con pruebas propias.

## Enlaces

- Hugging Face: https://huggingface.co/VanModers114/East_Frisian_Whisper_Tiny
- Modelo base: https://huggingface.co/openai/whisper-tiny
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados a este modelo.
