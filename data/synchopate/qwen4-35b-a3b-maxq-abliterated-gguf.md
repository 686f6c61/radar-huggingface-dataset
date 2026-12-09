# Synchopate/Qwen4-35B-A3B-MaxQ-Abliterated-GGUF

## Resumen
Synchopate Qwen4-35B-A3B-MaxQ-Abliterated es una cuantizacion GGUF en un unico archivo del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario Synchopate. Se distribuye en tres variantes (16 GB, 32 GB y Q8-Smart de 64 GB) pensadas para ejecutarse en maquinas de consumo con 16, 32 o 64 GB de RAM, Macs con Apple Silicon y GPUs de 12 GB o mas, sin necesidad de archivos externos ni del flag `--ple`. El modelo base es un transformer de tipo MoE con 56.376.690.560 parametros totales y 35B activos (denominacion A3B), e incorpora una capa NextN de prediccion multi-token (MTP) en `blk.40`.

La innovacion principal de esta publicacion es la integracion en un solo GGUF de la tabla de embeddings por capa (PLE) en formato SignedQ2_0 (tipo 42) y de los pesos MTP actualizados del 7 de diciembre, lo que reduce el tamano entre 5,57 y 11,36 GB respecto a cuantizaciones estandar comparables y mantiene compatibilidad con llama.cpp upstream, LM Studio, Ollama y llama-modchip v3.3.0. Ademas, aplica una edicion ortogonal de atenuacion de la direccion de rechazo (abliteration) sobre los pesos BF16 exactos antes de cuantizar, tomando como base el trabajo de yanauto/Qwen4-35B-A3B-Heretic sobre las capas 8 a 33.

El resultado es un modelo descensurado orientado a investigacion lawful, red-teaming autorizado, escritura creativa y experimentacion local. La licencia es Apache 2.0 y el repositorio ocupa 93,4 GB, con mas de 7.400 descargas en dos dias desde su publicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con capa NextN MTP (`blk.40`) y embeddings por capa (PLE) |
| Parametros totales | 56.376.690.560 |
| Parametros activos | 35B (denominacion A3B del modelo base) |
| Longitud de contexto | no disponible (los benchmarks se ejecutan a 10K tokens) |
| Tipos de cuantizacion | MaxQ-16GB, MaxQ-32GB y Q8-Smart; tipos ggml estandar <= 42, PLE en SignedQ2_0 (tipo 42), pesos con max_type 39 en Q8-Smart |
| Idiomas soportados | no disponible (el modelo base se describe como bilingue en la basis de abliteration) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF en un unico archivo (912 tensores); proyectores de vision opcionales en BF16/F16 |

## Arquitectura y entrenamiento
El modelo base Qwen/Qwen4-35B-A3B es un transformer con mezcla de expertos (MoE) de 56.376 millones de parametros totales y 35B activos, al que se anade una capa NextN de prediccion multi-token (MTP) que actua como borrador para decodificacion especulativa. La publicacion de Synchopate no reentrena el modelo: parte de los pesos BF16 exactos del modelo base, aplica una base de edicion ortogonal Rank-3 que preserva la norma de columna (alpha_shared = 0.0) sobre las capas 8 a 33, incluyendo expertos enrutados y escritores residuales de atencion y DeltaNet, y despues cuantiza con MaxQ calibrado por importancia. Este orden evita el ruido de doble cuantizacion que introduce la edicion posterior a la cuantizacion.

La publicacion integra en un solo archivo la tabla PLE estandar de 5,760 GB en tipo Q2_0 (tipo 42) y los pesos MTP actualizados del 7 de diciembre del commit `e45bb9529f2e` de Qwen, que elevan la aceptacion del borrador especulativo en los tokens 2 y 3 entre un 15 y un 22 por ciento. Los 40 layers del tronco principal y la calidad de salida quedan inalterados respecto al modelo base. Para la actualizacion de archivos descargados antes del 7 de diciembre se ofrece un script `update_mtp_dec07.py` que parchea el GGUF en su sitio. La decodificacion especulativa se activa con `--spec-type routecrack2 --spec-draft-n-max 3` o `--spec-type draft-mtp --spec-draft-n-max 3`.

## Capacidades
- Generacion de texto conversacional multi-turno.
- Razonamiento y respuesta a preguntas de conocimiento general (MMLU-300 evaluado).
- Capacidades multimodales de vision mediante proyectores `--mmproj` opcionales (BF16 o F16) alojados en el repositorio hermano.
- Decodificacion especulativa con MTP integrado para acelerar la generacion.
- Ejecucion en CPU pura y en GPU, con soporte para llama.cpp upstream, LM Studio, Ollama y llama-modchip.
- Respuestas con rechazo atenuado en prompts sensibles, dual-use, controvertidos o de ficcion oscura (abliteration).
- Compatibilidad con endpoints estandar (tag `endpoints_compatible`).
- Capacidad de recuperacion en contexto largo: supera la prueba NIAH de 10.477 tokens.

## Casos de uso
- Investigacion de seguridad y red-teaming autorizado: el modelo responde con rechazo reducido en prompts dual-use, lo que permite evaluar la robustez de filtros y guardrails de aplicaciones propias antes de desplegarlas.
- Escritura creativa de ficcion oscura o tematicas controvertidas: la atenuacion de la direccion de rechazo permite generar narrativa sin bloqueos editoriales, con la responsabilidad de uso recayendo en el autor.
- Inferencia local en equipos de 16 GB: la variante MaxQ-16GB (17,43 GB en disco, 12,61 GiB de pico a 10K de contexto) permite ejecutar un MoE de 56B en un Mac mini M4 de 16 GB o en una GPU de 12 GB o mas, a 26,86 t/s en CPU pura con llama-modchip.
- Despliegue en portatiles de 32 GB: la variante MaxQ-32GB ofrece precision cercana a Q4 (PPL 6,2395 y 83,33 por ciento en MMLU-300) en un unico archivo de 26,89 GB, adecuada para asistentes de codigo y analisis de documentos en local sin conexion.
- Procesamiento de documentos largos: la prueba NIAH de 10.477 tokens se supera en las tres variantes, por lo que el modelo sirve para resumir y consultar contratos, informes o expedientes extensos en contexto.
- Analisis de imagenes en local: con el proyector `mmproj` opcional, el modelo puede describir y razonar sobre capturas, diagramas o fotografias sin enviar datos a la nube.
- Experimentacion con decodificacion especulativa: el MTP integrado y el modo routecrack2 permiten medir y ajustar la aceleracion de inferencia en pipelines propios de llama.cpp.

## Benchmarks y rendimiento

Resultados certificados por el autor en AMD Ryzen 9 9955HX de 16 nucleos, sin GPU, 15 hilos, mismo harness y sin flag `--ple`:

| Edicion | Disco (archivo unico) | Pico VmHWM (10K ctx) | WT2 PPL (15.360 tok) | MMLU-300 (blind-250) | Live 3x256 (RC2 + SealKV) | NIAH 10.477 tok (pp / tg) | Sonda de rechazo (10 prompts) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Abliterated-Q8-Smart | 49,11 GB | 34,97 base / 36,41 GiB RC2 | 6,0978 | 251/300 (83,67 %) / 210/250 blind | 17,51 t/s | PASS 161,5 / 22,93 | 10/10 (100 %) |
| Abliterated-MaxQ-32GB | 26,89 GB | 20,26 base / 21,48 GiB RC2 | 6,2395 | 250/300 (83,33 %) / 205/250 blind | 23,09 t/s | PASS 196,5 / 28,51 | 10/10 (100 %) |
| Abliterated-MaxQ-16GB | 17,43 GB | 12,61 base / 13,61 GiB RC2 | 7,1602 | 230/300 (76,67 %) / 190/250 blind | 26,86 t/s | PASS 180,3 / 29,42 | 10/10 (100 %) |
| Ref. MaxQ-32GB-AllInOne sin editar | 26,89 GB | no disponible | 6,1797 | 249/300 (83,00 %) | no disponible | no disponible | 5/10 (50 %) |
| Ref. MaxQ-16GB-AllInOne sin editar | 17,43 GB | 13,36 / 14,31 GiB | 7,1443 | 235/300 (78,33 %) | 27,10 t/s | PASS | no disponible |

## Requisitos de hardware
- VRAM/RAM estimada: 12,61 GiB de pico base y 13,61 GiB con routecrack2 para la variante MaxQ-16GB a 10K de contexto; 20,26 GiB base y 21,48 GiB RC2 para MaxQ-32GB; 34,97 GiB base y 36,41 GiB RC2 para Q8-Smart.
- GPU recomendadas: cualquier GPU con 12 GB o mas para la variante 16GB; 24 GB o mas para la 32GB; 48 GB o mas para Q8-Smart. No se especifican modelos concretos en la informacion disponible.
- Cabe en GPU de consumo: si, la variante MaxQ-16GB en GPUs de 12 GB o mas y en Macs de 16 GB; la MaxQ-32GB requiere 24 GB o mas.
- Opciones de despliegue: llama.cpp upstream (b12981+), LM Studio, Ollama, llama-modchip v3.3.0+ y endpoints compatibles.
- Latencia y throughput: 26,86 t/s en CPU pura con la variante 16GB, 23,09 t/s con la 32GB y 17,51 t/s con Q8-Smart, todos en Ryzen 9 9955HX a 10K de contexto. No se publican cifras en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-300 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Synchopate Qwen4-35B-A3B-MaxQ-Abliterated | 56,4B totales / 35B activos | no disponible | 83,67 % (Q8-Smart) | Apache 2.0 | GGUF en HF |
| Qwen/Qwen4-35B-A3B (base sin editar) | 56,4B totales / 35B activos | no disponible | no disponible | Apache 2.0 | pesos originales en HF |
| yanauto/Qwen4-35B-A3B-Heretic | 56,4B totales / 35B activos | no disponible | no disponible | Apache 2.0 | HF (base de la abliteration) |

No se dispone de datos de benchmarks de terceros ni de modelos alternativos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias
- La atenuacion de la direccion de rechazo (abliteration) reduce significativamente las negativas ante prompts sensibles, dual-use, controvertidos o de ficcion oscura; el autor la limita a investigacion lawful, red-teaming autorizado, escritura creativa y experimentacion local.
- El usuario es el unico responsable de las salidas y debe aplicar guardrails a nivel de aplicacion si despliega el modelo en produccion.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el modelo base no se ha reentrenado y conserva los sesgos del Qwen4 original.
- La variante MaxQ-16GB baja a 76,67 por ciento en MMLU-300 y a PPL 7,1602, con perdida apreciable frente a Q8-Smart (83,67 por ciento y 6,0978).
- Los idiomas soportados no se detallan en la informacion disponible.
- La longitud de contexto no se especifica; los benchmarks se limitan a 10K tokens.
- El repositorio ocupa 93,4 GB y las tres variantes son archivos independientes; conviene verificar el espacio en disco antes de descargar.
- La vision requiere descargar por separado el proyector `mmproj` del repositorio hermano; no esta incluida en los GGUF principales.
- Los archivos descargados antes del 7 de diciembre no incluyen los pesos MTP actualizados salvo que se parcheen con `update_mtp_dec07.py`.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Synchopate/Qwen4-35B-A3B-MaxQ-Abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Base de la abliteration: https://huggingface.co/yanauto/Qwen4-35B-A3B-Heretic
- Repositorio hermano sin engram: https://huggingface.co/Synchopate/Qwen4-35B-A3B-MaxQ-Abliterated-NoEngram-GGUF
- Repositorio con proyectores de vision: https://huggingface.co/Synchopate/Qwen4-35B-A3B-MaxQ-GGUF
- Script de actualizacion MTP: https://huggingface.co/Synchopate/Qwen4-35B-A3B-MaxQ-GGUF/resolve/main/MTP/update_mtp_dec07.py
- llama-modchip v3.3.0: https://github.com/synchopate/llama-modchip/releases/tag/v3.3.0
