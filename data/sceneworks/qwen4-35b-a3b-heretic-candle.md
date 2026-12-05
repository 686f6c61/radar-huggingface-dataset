# SceneWorks/qwen4-35b-a3b-heretic-candle

## Resumen

SceneWorks/qwen4-35b-a3b-heretic-candle es una redistribucion cuantizada del modelo aimeri/Qwen4-35B-A3B-heretic, una variante "abliterated" (es decir, con los rechazos del alineamiento atenuados) del Qwen4-35B-A3B de Alibaba. El autor, SceneWorks, publica tres variantes completas del snapshot original (q4, q8 y bf16) empaquetadas especificamente para candle-llm, el framework de inferencia en Rust del ecosistema Hugging Face, dentro del proyecto SceneWorks/inference.

El modelo es un transformer de tipo mixture-of-experts con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, segun indica el sufijo "35B-A3B". Es multimodal (pipeline image-text-to-text), por lo que acepta imagenes y texto como entrada. El repositorio ocupa 208,6 GB y contiene los pesos en formato safetensors junto con los bloques GGML (Q8_0 y Q4_K) que candle-llm lee de forma nativa.

La relevancia de esta ficha es doble: por un lado documenta una variante sin censura de un modelo grande y multimodal, y por otro lado es un ejemplo de empaquetado especifico para un runtime (candle) que no es compatible con el resto del ecosistema de inferencia (llama.cpp, vLLM, TGI). La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE) multimodal con encoder de vision y cabecera MTP |
| Parametros totales | 35 000 millones (aproximado, segun nomenclatura) |
| Parametros activos | 3000 millones (aproximado, segun nomenclatura) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4 (proyecciones, expertos, cabecera MTP y lookup table a 4 bits; embedding y head de salida a 8 bits; resto bf16), q8 (proyecciones, expertos, MTP, lookup, embedding y head a 8 bits; resto bf16), bf16 (sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16) y bloques GGML Q8_0 y Q4_K en carpetas q4/ y q8/ |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna mas alla de lo que se deduce del nombre y de la estructura del repositorio. Se trata de un transformer MoE con 35B de parametros totales y 3B activos, con un encoder de vision integrado (pipeline image-text-to-text) y una cabecera MTP (multi-token prediction). El repositorio incluye una lookup table, lo que sugiere decodificacion especulativa o algun mecanismo de prediccion de tokens auxiliar. El modelo base es aimeri/Qwen4-35B-A3B-heretic, una variante "heretic" (abliterated) del Qwen4-35B-A3B oficial de Alibaba.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo original. El autor de esta redistribucion no ha publicado detalles de entrenamiento; solo documenta el proceso de cuantizacion. El archivo DIFFERENCES_FROM_OFFICIAL.json lista cada tensor en el que la variante heretic difiere del Qwen4-35B-A3B oficial, y segun la model card ninguna diferencia afecta al encoder de vision, la lookup table ni la cabecera MTP, lo que indica que la modificacion "heretic" se concentra en las capas de lenguaje.

## Capacidades

- Generacion de texto y razonamiento multimodal: acepta imagenes y texto como entrada (image-text-to-text).
- Procesamiento de imagenes: incluye encoder de vision en bf16 en todas las variantes.
- Prediccion multi-token (MTP): cabecera auxiliar presente en el snapshot, potencialmente usable para decodificacion especulativa.
- Capacidades de codigo, matematicas y tool calling: no disponibles en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (el campo de idiomas esta vacio en el repo).
- Comportamiento "heretic": el alineamiento de rechazo esta atenuado respecto al modelo oficial, lo que amplia el rango de respuestas pero elimina salvaguardas.

## Casos de uso

- Investigacion sobre alineamiento y seguridad: la variante heretic permite estudiar como se comporta un MoE de 35B cuando se eliminan los rechazos aprendidos, comparandolo tensor a tensor con el modelo oficial gracias a DIFFERENCES_FROM_OFFICIAL.json.
- Inferencia en Rust con candle-llm: el empaquetado esta pensado para el runtime candle de SceneWorks/inference; util para equipos que quieran desplegar un modelo multimodal grande sin depender de Python.
- Analisis de documentos con imagenes: al ser image-text-to-text, puede procesar capturas, diagramas o paginas escaneadas junto con instrucciones textuales.
- Evaluacion de cuantizacion: las carpetas q4 y q8 permiten medir la degradacion de calidad frente a bf16 en un mismo snapshot, con recetas reproducibles en SOURCE_REVISION.json.
- Prototipado de agentes multimodales: la cabecera MTP y la lookup table sugieren soporte para decodificacion especulativa, util en pipelines de baja latencia.
- Generacion de contenido sin restricciones de rechazo: para casos donde el modelo oficial declina responder y se necesita una respuesta directa, con la advertencia de que se eliminan las salvaguardas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo completo ocupa 208,6 GB; la variante bf16 requiere aproximadamente 70 GB solo para pesos (35B x 2 bytes) mas overhead de activaciones y KV cache. La variante q8 ronda los 35-40 GB y la q4 los 18-22 GB, aunque no se dispone de cifras oficiales.
- GPU recomendadas: para bf16, multiples A100/H100 de 80 GB o una H100 con suficiente margen; para q8, una A100 80 GB o dos RTX 4090; para q4, una RTX 4090 de 24 GB podria ser suficiente para los pesos, con margen ajustado.
- Cabe en consumer GPU: previsiblemente la variante q4 en RTX 4090 (24 GB), aunque no confirmado por el autor.
- Opciones de despliegue: candle-llm (unico runtime garantizado por el autor); otros software pueden no cargar los bloques GGML Q8_0 y Q4_K segun advierte la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Runtime | Notas |
|---|---|---|---|---|---|
| SceneWorks/qwen4-35b-a3b-heretic-candle | 35B totales / 3B activos | no disponible | Apache-2.0 | candle-llm | Variante heretic cuantizada, multimodal |
| aimeri/Qwen4-35B-A3B-heretic | 35B totales / 3B activos | no disponible | Apache-2.0 (heredada) | no especificado | Modelo base sin cuantizar de esta ficha |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | no disponible | Modelo oficial de Alibaba, con alineamiento completo |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Variante heretic: el alineamiento de rechazo esta atenuado, por lo que el modelo puede generar contenido que el Qwen4-35B-A3B oficial rechazaria. No es adecuado para produccion sin filtros externos.
- Compatibilidad restringida: los bloques GGML Q8_0 y Q4_K estan pensados para candle-llm; otros runtimes (llama.cpp, vLLM, TGI) pueden no cargarlos.
- Idiomas no declarados: el repositorio no especifica la cobertura linguistica.
- Contexto no documentado: se desconoce la longitud maxima de contexto.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, pero inherente a modelos de este tamano sin benchmarks publicados.
- Licencia Apache-2.0: permite uso comercial, pero la responsabilidad sobre el contenido generado por la variante sin censura recae en el desplegador.
- Repositorio con 0 descargas y 0 likes: sin validacion de la comunidad; el autor no ha publicado evaluaciones.
- El campo de idiomas vacio y la ausencia de benchmarks impiden garantizar calidad en tareas concretas.

## Enlaces

- Hugging Face: https://huggingface.co/SceneWorks/qwen4-35b-a3b-heretic-candle
- Modelo base: https://huggingface.co/aimeri/Qwen4-35B-A3B-heretic/tree/589cbbc5b9ca330aaed92a76742048c4614c4059
- Modelo oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Proyecto de inferencia: SceneWorks/inference (referenciado en la model card, sin URL publica en la informacion disponible)
