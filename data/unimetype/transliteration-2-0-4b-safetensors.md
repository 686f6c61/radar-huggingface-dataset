# UnimeType/Transliteration-2.0-4B-Safetensors

## Resumen

UnimeType Transliteration 2.0 4B (v2.6) es un modelo de generacion de texto de 4.205.751.296 parametros, afinado a partir de Qwen/Qwen3.5-4B en BF16 sin cuantizar, especializado en transliteracion para metodos de entrada (IME). Lo desarrolla UnimeType y su funcion es convertir texto romanizado o escrito en ASCII a la escritura nativa de 12 idiomas: chino (pinyin), japones (romaji en modo natural y kana), hindi (hinglish), arabe (arabizi), ruso, griego, vietnamita, espanol, frances, portugues, aleman e italiano, es decir, 13 modos de salida.

El modelo resuelve el problema de tener que cambiar de teclado entre aplicaciones o a mitad de una frase: permite mantener una distribucion ASCII limpia para atajos de una tecla en Figma o Blender, comandos LaTeX en Overleaf, controles WASD en juegos o flujos de terminal e IDE, y convertir el texto romanizado in situ solo cuando se quiere la escritura nativa, preservando terminos en ingles, menciones con @, URL, fragmentos de codigo, rutas de fichero, numeros y saltos de linea.

Es relevante ahora porque es un release marcado como superseded (se conserva publico por compatibilidad hacia atras): el autor recomienda migrar a Transliteration-3.4-4B-Safetensors para los 12 idiomas y a las variantes Transliteration-3.5-zh para chino e ingles. Ademas, la version 2.6 opera con prompt de sistema vacio y un mensaje de usuario JSON compacto de una linea, lo que reduce el overhead del prefijo de prompt y mantiene compatibilidad total con los clientes de Transliteration-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (fine-tune de Qwen/Qwen3.5-4B; el tag de arquitectura es qwen3_5_text) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 safetensors en este repo; el autor publica variantes GGUF Q4_K_M y Q8_0 y MLX 6-bit en repos hermanos |
| Idiomas soportados | en, zh, ja, hi, ar, ru, el, vi, es, fr, pt, de, it (12 idiomas, 13 modos de salida) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

No se han publicado detalles de arquitectura interna en la informacion disponible, salvo que el modelo parte de Qwen/Qwen3.5-4B en BF16 sin cuantizar y que el tag de arquitectura del Hub es qwen3_5_text. El modelo es un fine-tune, no un entrenamiento desde cero, con 4.205.751.296 parametros de pesos completos segun los metadatos del Hub, y un tamano de repositorio de 25,3 GB.

La innovacion tecnica destacada es el protocolo de conversion denominado unimetype-convert-short-v3: prompt de sistema vacio (0 tokens de prefijo) y un mensaje de usuario en JSON compacto de una linea, lo que produce un coste de prompt minimo y compatibilidad directa con los clientes existentes de Transliteration-2.0. La version 2.6 se apoya en el conjunto dataset_v5.1 y anade recuperacion de erratas por teclas adyacentes en escritura a ciegas (blind-typing typo recovery), precision de glosario y la expansion de 4 a 12 idiomas. No se ha detallado en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplico RLHF o DPO.

## Capacidades

- Transliteracion determinista on-device de entrada romanizada o ASCII a escritura nativa en 12 idiomas (13 modos: chino pinyin, japones romaji natural y kana, hindi hinglish, arabe arabizi, ruso, griego, vietnamita, espanol, frances, portugues, aleman e italiano).
- Preservacion de terminos en ingles dentro del texto, menciones con @, URL, fragmentos de codigo, rutas de fichero, numeros y saltos de linea.
- Recuperacion de erratas por teclas adyacentes en escritura a ciegas (blind-typing typo recovery), introducida en la version 2.6.
- Precision de glosario y soporte de conversacion (tag conversational).
- Idoneidad para metodos de entrada (IME), indicada por los tags input-method y ime.
- No se mencionan en la informacion disponible capacidades de vision, audio, tool calling, function calling ni agentes multi-paso.
- No se menciona un modo de razonamiento ni etiquetas think en la model card.

## Casos de uso

- Metodo de entrada de escritorio: el modelo se integra en el teclado UnimeType para convertir in situ texto romanizado a escritura nativa en macOS, Windows y Linux, manteniendo la distribucion ASCII para atajos de una tecla en aplicaciones como Figma o Blender.
- Edicion de LaTeX en Overleaf: permite escribir comandos ASCII sin cambiar de teclado y transliterar solo el texto prose a la escritura nativa, gracias a la preservacion de fragmentos de codigo y rutas.
- Mensajeria multi-aplicacion: conversaciones en Slack, Mail, WhatsApp, WeChat o LINE en varios idiomas sin cambiar de teclado a mitad de frase, con los encabezados y menciones @ intactos.
- Terminal e IDE: introduccion de texto en scripts, commits o cadenas en IDEs y terminales, manteniendo el layout ASCII para comandos y rutas y convirtiendo solo el texto que deba quedar en escritura nativa.
- Inferencia local en navegador: el playground del autor ejecuta inferencia WebAssembly en el navegador; la variante 0.8B de la familia esta pensada para moviles y navegador WASM.
- Despliegue en Apple Silicon: mediante MLX 6-bit (repo UnimeType/Transliteration-2.0-4B) con huella de aproximadamente 2,6-3,5 GB segun el autor, adecuado para portatiles Mac como IME de escritorio diario.
- Juegos: los controles WASD y el chat se mantienen en ASCII y se translitera el texto del chat solo cuando el usuario lo desea.
- Evaluacion local reproducible: el toolkit del autor incluye lanzadores de un comando para Ollama, LM Studio, mlx-lm y llama.cpp, mas una evaluacion Smoke-60 de 60 casos.

## Benchmarks y rendimiento

No se publican resultados de benchmarks de este modelo concreto (4B) en la informacion disponible. Los unicos datos numericos de la model card corresponden al tier 9B de la misma familia: 92,09% de precision estricta en el conjunto v4-aligned de 708 casos (+1,27 pp por delante de DeepSeek V4.1 Flash con un prompt de sistema de produccion de unos 2.800 tokens), 90,94% en Core-5 (+0,64 pp), 76,7% en Dogfood-30 y 90,0% (18/20) en reparacion de pruebas OOD-Unseen-20. El aviso de modelo superseded cita un 74,0% para Transliteration-3.4-4B, sin detallar el conjunto de evaluacion. No se deben extrapolar estas cifras al 4B v2.6.

## Requisitos de hardware

- VRAM en BF16: con 4.205.751.296 parametros, aproximadamente 8,4 GB solo para pesos, mas margen para la cache KV (no se publica la longitud de contexto).
- Huella indicada por el autor para el tier 4B: aproximadamente 2,6-3,5 GB, cifra correspondiente a variantes cuantizadas o comprimidas (MLX 6-bit y GGUF).
- GPU recomendadas: no se especifican modelos concretos de GPU en la informacion disponible; el autor orienta el 4B a escritorio de uso diario y recomienda Apple Silicon con MLX 6-bit.
- Consumer GPU: no se publica una lista de compatibilidad; con una cuantizacion GGUF Q4_K_M el peso teorico del modelo ronda los 2,4-2,6 GB, por lo que es desplegable en GPUs consumer, aunque el autor no valida configuraciones concretas.
- Opciones de despliegue documentadas: transformers (este repo safetensors), llama.cpp, LM Studio, Ollama (Modelfiles en el repositorio de GitHub), mlx-lm en Apple Silicon y vLLM mencionado como ruta PyTorch BF16.
- Latencia y throughput: no disponible para este modelo; el unico dato de latencia citado es de 197 ms para Transliteration-3.5-zh-4B, de otro release.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado y disponibilidad |
|---|---|---|---|---|
| Transliteration-2.0-4B (este, v2.6) | 4.205.751.296 | no disponible | apache-2.0 | Superseded; disponible en BF16, GGUF y MLX |
| Transliteration-3.0-4B | no disponible | no disponible | apache-2.0 (coleccion del mismo autor) | Release vigente segun el autor, hasta +16 pp de precision ciega |
| Transliteration-3.4-4B | no disponible | no disponible | apache-2.0 | Release recomendado para 12 idiomas, 74,0% citado por el autor |
| Transliteration-3.5-zh-4B / 9B | no disponible (4B y 9B) | no disponible | apache-2.0 | Recomendado para chino e ingles; el autor cita 197 ms en el 4B |

No se dispone de modelos de terceros comparables con datos verificables en la informacion proporcionada; los cuatro releases listados pertenecen al mismo autor y carecen de especificaciones detalladas de contexto y parametros salvo el tier 9B (huella de aproximadamente 5,6-7,4 GB frente a 2,6-3,5 GB del 4B).

## Limitaciones y advertencias

- Release marcado como superseded: el propio autor recomienda migrar a Transliteration-3.4-4B-Safetensors (12 idiomas) o a Transliteration-3.5-zh-4B / 9B (chino e ingles); este repo se mantiene solo por compatibilidad y reproducibilidad.
- Licencia Apache 2.0: permite uso comercial sin restricciones de copyleft, pero debe conservarse el aviso de licencia y los cambios; no se documentan condiciones adicionales del autor.
- No se publica la longitud de contexto, por lo que no puede garantizarse el comportamiento en textos muy largos.
- La transliteracion es determinista y orientada a IME; no se documentan capacidades generales de razonamiento, codigo o tool calling, y no debe asumirse que mantenga el nivel de Qwen3.5-4B en tareas generales.
- Los datos de precision evaluados por el autor (conjuntos Core-5, Dogfood-30, OOD-Unseen-20 y el suite de 708 casos) son internos y no provienen de benchmarks academicos independientes; el riesgo de alucinacion o de transliteracion incorrecta en nombres propios, jerga o mezclas de idiomas exige evaluacion propia antes de produccion.
- La lista de idiomas del Hub (en, zh, ja, hi, ar) es mas corta que la de la model card (12 idiomas), lo que puede limitar la deteccion automatica de idioma en librerias que filtren por ese campo.
- No se indican sesgos conocidos en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/UnimeType/Transliteration-2.0-4B-Safetensors
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio de codigo e inference toolkit: https://github.com/UnimeType/transliteration
- Playground interactivo (WebAssembly): https://huggingface.co/spaces/UnimeType/Transliteration-Playground
- Descarga de la aplicacion de teclado: https://unimetype.com/download
- Metodologia de evaluacion y guia de LM Studio: https://unimetype.com/blog/how-we-evaluate-transliteration-models
- Sitio del autor: https://unimetype.com
- Release recomendado (12 idiomas): https://huggingface.co/UnimeType/Transliteration-3.4-4B-Safetensors
- Release recomendado (chino e ingles, 4B): https://huggingface.co/UnimeType/Transliteration-3.5-zh-4B-Safetensors
- Release recomendado (chino e ingles, 9B): https://huggingface.co/UnimeType/Transliteration-3.5-zh-9B-Safetensors
- Coleccion Transliteration 3.0: https://huggingface.co/collections/UnimeType/unimetype-transliteration-30-6b195ff092b85e9a6d3a7a80
- Variante MLX 6-bit del 4B: https://huggingface.co/UnimeType/Transliteration-2.0-4B
- Variante GGUF del 4B: https://huggingface.co/UnimeType/Transliteration-2.0-4B-GGUF
- Variante 0.8B (WASM y movil): https://huggingface.co/UnimeType/Transliteration-2.0-0.8B
- Variante 9B: https://huggingface.co/UnimeType/Transliteration-2.0-9B
