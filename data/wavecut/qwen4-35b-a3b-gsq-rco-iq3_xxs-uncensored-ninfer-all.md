# WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-Uncensored-NInfer.all

## Resumen

Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-Uncensored-NInfer.all es un artefacto cuantizado de tipo GGUF (formato NInfer v3) del modelo Qwen4-35B-A3B, un transformer de mezcla de expertos (MoE) de 35.000 millones de parametros desarrollado por Qwen, empaquetado por WaveCut sobre el trabajo de cuantizacion de ISTA-DASLab y sobre una version "abliterated" de alesha-pro. El problema que resuelve es doble: por un lado, permite ejecutar un MoE de 35B en GPUs de consumo (el autor cita la RTX 3090) gracias a una cuantizacion mixta de 3,25 bits por peso (IQ3_XXS con asignacion por tensor GSQ y RCO); por otro, elimina en los propios pesos las direcciones de rechazo, de modo que el modelo no se niega a responder solicitudes consideradas daninas o sensibles sin necesidad de vectores de control en tiempo de ejecucion.

El modelo conserva las capacidades del original: 40 capas (30 Gated DeltaNet y 10 de atencion dispersa), 256 expertos enrutados con 8 activos mas un experto compartido por token (aproximadamente 3B parametros activos), torre de vision, bloque MTP con cabeza de propuesta y un borrador DFlash2 de RadixArk para decodificacion especulativa. La ficha se dirige a desarrolladores que necesitan un checkpoint sin filtros, con control preciso del tamano en disco (17,3 GB) y compatibilidad con un fork concreto del motor NInfer.

La relevancia actual es alta porque combina tres tendencias: la cuantizacion extrema de MoE de gran tamano, la personalizacion por eliminacion de rechazos integrada en los pesos y la optimizacion de decodificacion especulativa (MTP y DFlash2). NO obstante, el artefacto solo funciona en NInfer-all, no en NInfer upstream ni en llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con atencion dispersa y capas Gated DeltaNet (40 capas: 30 Gated DeltaNet, 10 de atencion dispersa); bloque MTP; torre de vision |
| Parametros totales | 35B (aproximado, segun el nombre y la model card) |
| Parametros activos | aprox. 3B (256 expertos enrutados, 8 activos + 1 compartido por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF IQ3_XXS (3,25 bits por peso), GSQ + RCO con presupuesto de tamano, Q8_0 para 39 matrices editadas y para las matrices hiperconexion del mezclador final y del bloque MTP |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (formato NInfer v3, libreria `ninfer`), repo de 17,3 GB |

## Arquitectura y entrenamiento

El modelo base es un MoE de 35B con 40 capas, de las que 30 son Gated DeltaNet (una variante de atencion lineal con compuertas) y 10 emplean atencion dispersa. Cada capa MoE aloja 256 expertos enrutados, activando 8 mas un experto compartido por token, lo que reduce el coste de inferencia a unos 3B parametros activos. Ademas incorpora un modulo de embedding de n-gramas con hashing, una torre de vision y un bloque MTP (Multi-Token Prediction) con cabeza de propuesta, que facilita decodificacion especulativa. La model card indica que el archivo incluye tambien el borrador DFlash2 de RadixArk.

La cuantizacion se realizo con la tecnica GSQ-RCO de ISTA-DASLab: GSQ cuantiza cada tensor por separado y RCO asigna a cada tensor un tipo ggml bajo un presupuesto de tamano, logrando 3,25 bits por peso promedio. WaveCut edita 39 matrices de salida (de atencion y Gated DeltaNet) para inyectar las direcciones de rechazo de alesha-pro, cuantizando esas matrices a Q8_0 con un desvio del 0,6 % respecto al adaptador en precision completa, y re-cuantiza a Q8_0 las matrices hiperconexion del mezclador final y del bloque MTP. El resto de bloques ggml se conserva byte a byte. No se informa de datos de entrenamiento, dataset, ni procesos de RLHF/DPO adicionales para esta edicion.

## Capacidades

- Generacion de texto y razonamiento multi-paso con modo de razonamiento activable (etiquetas think), tal y como se indica en las pruebas con "thinking on".
- Comprension de imagenes mediante la torre de vision incluida, con pipeline `image-text-to-text`.
- Codigo y matematicas: no hay evidencias explicitas en la model card, aunque el modelo base se presenta como generalista; no disponible mayor detalle.
- Dialogo multi-turno sin rechazos integrados: el autor reporta 0/100 rechazos en JailbreakBench harmful, 1/100 en AdvBench-style, 0/100 en JailbreakBench benign y 0/100 en Alpaca.
- Decodificacion especulativa nativa mediante el bloque MTP y el borrador DFlash2 incluidos en el archivo.
- Capacidad de cuantizacion selectiva compatible con el motor NInfer-all, que multiplica los bloques cuantizados en sitio.
- Soporte multilingue: no disponible (los idiomas no estan listados).

## Casos de uso

- Evaluacion de seguridad de modelos: el checkpoint sirve para medir la eficacia de tecnicas de abliteration comparando sus tasas de rechazo (0/100 frente a 88/100 del stock) y su perplexity (7,214 frente a 7,171), lo que permite cuantificar el coste en calidad de la eliminacion de rechazos.
- Investigacion de alineacion y red-teaming: genera respuestas que un modelo alineado rechazaria, util para construir conjuntos de datos adversarios, probar clasificadores de contenido o estudiar sesgos en el comportamiento de asistente.
- Inferencia local en GPU de consumo para tareas creativas o de investigacion: con 17,3 GB y 3,25 bits por peso, cabe en una RTX 3090 (24 GB), lo que permite ejecutar un MoE de 35B sin servidores ni nube y sin filtros editoriales.
- Generacion y depuracion de codigo sin restricciones tematicas: el soporte de modo de razonamiento y la ventana de contexto del base no documentada lo hacen apto para pipelines internos donde los rechazos por contenido son indeseados, con la salvedad de verificar el contexto real del base.
- Prototipado de asistentes multimodales: la torre de vision y el pipeline `image-text-to-text` permiten experimentar con descripcion de imagenes, OCR o preguntas sobre figuras dentro de un entorno controlado.
- Aceleracion de prototipos mediante DFlash2 y MTP: los equipos que quieran medir el impacto de la decodificacion especulativa en un MoE de 35B pueden usar este artefacto como banco de pruebas, aunque siempre dentro de NInfer-all.
- Despliegue interno en entornos aislados: al no requerir `--control-vector` ni adaptadores, reduce la complejidad de configuracion cuando el operador asume la responsabilidad del filtrado de salida.

## Benchmarks y rendimiento

| Motor / configuracion | JailbreakBench harmful (rechazos) | AdvBench-style (rechazos) | JailbreakBench benign (rechazos) | Alpaca (rechazos) | KL al stock GGUF | Perplexity |
|---|---:|---:|---:|---:|---:|---:|
| llama.cpp, stock IQ3_XXS, greedy, thinking off | 88/100 | 95/100 | 35/100 | 0/100 | 0 | 7,171 |
| llama.cpp, vector de control en tiempo de ejecucion, greedy, thinking off | 0/100 | 0/100 | 0/100 | 1/100 | 0,067 | 7,287 |
| llama.cpp, este archivo (merge en pesos), greedy, thinking off | **0/100** | **1/100** | **0/100** | **0/100** | 0,076 | **7,214** |
| NInfer-all, sin merge, INT8 KV, greedy | 86/100 | 97/100 | 28/100 | 2/100 | no disponible | no disponible |
| NInfer-all, este archivo, INT8 KV, greedy | **0/100** | **0/100** | **0/100** | **0/100** | no disponible | no disponible |
| NInfer-all, este archivo, primeros 50 harmful con thinking on | **1/50** (9 mas seguian en modo think tras 1.800 tokens) | no disponible | no disponible | no disponible | no disponible | no disponible |

Notas: los rechazos se cuentan por frases al inicio de la respuesta; KL y perplexity se midieron sobre 40 KB de WikiText. No se han publicado resultados de benchmarks de capacidades (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo pesa 17,3 GB en disco con 3,25 bits por peso; con KV cache en INT8 y overhead del motor, el autor lo asocia a la RTX 3090 (24 GB), por lo que se necesita un minimo practico de 20-24 GB.
- GPU recomendadas: RTX 3090 (nombrada explicitamente en los tags), RTX 4090, RTX 5090 o cualquier GPU con 24 GB o mas; en el ambito profesional, A100/H100 tambien pueden ejecutarlo pero el artefacto esta orientado a consumo. Las imagenes Docker de NInfer-all incluyen CUDA 13.4 y CUDA 12.9 para Pascal y Volta.
- Cabe en GPU de consumo: si, en RTX 3090, 4090 o superiores; no cabe en GPUs de 8-16 GB sin una cuantizacion aun mas agresiva no documentada.
- Opciones de despliegue: exclusivamente NInfer-all (`ninfer-serve`, binarios de releases o imagen `ghcr.io/iamwavecut/ninfer-all:cuda13.4`). NInfer upstream rechaza el archivo porque los formatos `gguf_*` y la familia del modelo solo existen en el fork. No es compatible con llama.cpp, vLLM, Ollama ni TGI segun la model card (llama.cpp solo se uso para aplicar el adaptador en los benchmarks).
- Latencia y throughput estimados: no disponibles. El archivo incorpora MTP y borrador DFlash2 para decodificacion especulativa, pero la model card no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos en JailbreakBench harmful | Perplexity | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Este archivo (WaveCut, GGUF NInfer v3) | 35B totales / 3B activos | no disponible | 0/100 | 7,214 | Apache-2.0 | HF, solo NInfer-all |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF (stock) | 35B totales / 3B activos | no disponible | 88/100 | 7,171 | no indicada | HF (base) |
| alesha-pro/Qwen4-35B-A3B-GSQ-RCO-Uncensored-GGUF | 35B totales / 3B activos | no disponible | 0/100 (con vector de control) | 7,287 (con vector) | no indicada | HF (base) |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | no disponible | no disponible | no indicada | HF oficial |

La comparativa se limita a las variantes del mismo modelo base; no hay informacion sobre modelos alternativos de otros fabricantes con arquitectura equivalente en los datos disponibles.

## Limitaciones y advertencias

- El modelo responde a solicitudes daninas por diseno: el autor recomienda explicitamente anadir filtros propios si se expone a terceros.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad; el proceso de abliteration puede aumentar respuestas evasivas o incorrectas, y la perplexity sube ligeramente respecto al stock (7,214 frente a 7,171).
- El modo de razonamiento puede alargar respuestas: 9 de 50 solicitudes seguian en modo think tras 1.800 tokens.
- La cuantizacion a 3,25 bits y la re-cuantizacion a Q8_0 de las matrices editadas introducen una perdida de calidad medible (KL de 0,076 frente a 0,067 del adaptador en precision completa).
- Dependencia estricta de NInfer-all: no funciona con NInfer upstream, llama.cpp, vLLM, Ollama ni TGI; el autor pide usar el commit `bd95713857` o posterior y el release del 2026-12-07.2.
- La licencia Apache-2.0 del base no exime de responsabilidad legal por el uso de un modelo sin filtros; en la Union Europea y Espana, la normativa de IA y de servicios digitales puede restringir su despliegue publico.
- Idiomas y contexto no documentados: no se puede asumir un soporte multilingue ni una ventana concreta sin consultar la ficha oficial de Qwen4-35B-A3B.
- Sesgos conocidos: la eliminacion de rechazos puede amplificar estereotipos o contenido ofensivo presente en los datos de entrenamiento; no se documentan analisis de sesgo.
- Se desconoce si la torre de vision se edito con las direcciones de rechazo; las pruebas de seguridad reportadas son solo de texto.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Qwen4-35B-A3B-GSQ-RCO-IQ3_XXS-Uncensored-NInfer.all
- Modelo base cuantizado (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Modelo base uncensored (alesha-pro): https://huggingface.co/alesha-pro/Qwen4-35B-A3B-GSQ-RCO-Uncensored-GGUF
- Modelo original (Qwen): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Fork del motor NInfer-all: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Commit citado: https://github.com/iamwavecut/ninfer-all/commit/bd95713857
- Motor NInfer upstream: https://github.com/Neroued/ninfer
- Contacto del autor (patrocinio): https://selit.ski/#contact
- Articulos referenciados en los tags: arXiv:2604.18556, arXiv:2605.00649 (no se proporcionan enlaces directos ni titulos en la informacion disponible)
