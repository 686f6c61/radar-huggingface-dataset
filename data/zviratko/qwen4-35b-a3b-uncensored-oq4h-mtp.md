# zviratko/Qwen4-35B-A3B-Uncensored-oQ4h-mtp

## Resumen

Qwen4-35B-A3B-Uncensored-oQ4h-mtp es una cuantizacion de 4 bits en formato oQh (trellis-coded) del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, publicada por el usuario zviratko. El modelo base es a su vez una version "abliterated" del Qwen/Qwen4-35B-A3B original de Alibaba, en la que se han eliminado los rechazos mediante ablacion direccional sobre 78 tensores residual-writer de las capas 8 a 33. Esta ficha corresponde exclusivamente al artefacto cuantizado para Apple Silicon.

Se trata de un modelo MoE de tipo vision-language con 28.080 millones de parametros totales en safetensors (la nomenclatura comercial habla de 35B y 3B activos, con 256 expertos y 8 activos por token, 40 capas y contexto de 1M de tokens segun la ancestria documentada). La cuantizacion preserva la torre de vision en BF16 y la cabeza de prediccion multi-token (MTP), que ha sido sustituida por la version actualizada de Qwen de diciembre de 2026 ("1207").

La relevancia de esta publicacion es doble: por un lado, demuestra un pipeline de cuantizacion trellis-coded calibrado con imatrix que acerca el modelo de 4 bits al BF16 original mas que la variante oQ4e con el mismo consumo de memoria (21,9 GiB residentes); por otro, el formato requiere un runtime especifico (oMLX con soporte oQh v2), por lo que no es cargable en mlx-lm ni mlx-vlm estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atencion hibrida (DeltaNet + atencion dispersa con indexer), torre de vision y cabeza MTP |
| Parametros totales | 28.080.351.963 (segun safetensors); nomenclatura comercial 35B |
| Parametros activos | 3B (8 de 256 expertos por token) |
| Longitud de contexto | 1M tokens (segun ancestria del modelo base) |
| Tipos de cuantizacion | oQ4h trellis-coded (t5/t6), affine 4/6/8 bits segun modulo, vision tower en BF16 |
| Idiomas soportados | en (declarado); calibracion multilingue con checo y codigo |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (trellis-coded oQh v2), libreria mlx |

## Arquitectura y entrenamiento

El modelo original Qwen4-35B-A3B es un MoE con 256 expertos y 8 activos, 40 capas, atencion hibrida que combina proyecciones DeltaNet con atencion dispersa guiada por un indexer, torre de vision para entrada image-text-to-text y una cabeza de prediccion multi-token (MTP) para decodificacion especulativa. Incluye ademas una tabla de embeddings n-gram por capa (PLE) de 12,8 GB en disco.

La version "Uncensored" aplica ablacion direccional sobre 78 tensores residual-writer en las capas 8 a 33, eliminando los rechazos del modelo alineado; el resto de tensores, incluida la cabeza MTP, es byte-identico a los ficheros de Qwen. Sobre esa base, esta publicacion aplica una cuantizacion oQ4h con calibracion imatrix (dataset `oqe_code_multilingual`, 128 muestras de 512 tokens, cobertura del 99,96% de los expertos), rotacion de Hadamard y codificacion trellis: code t5 en 23 capas y t4 en 17 para los expertos enrutados, t6 para atencion, DeltaNet, indexer, expertos compartidos y PLE key/value, affine 4 bits para la tabla PLE, affine 8 bits para mixers y matrices pequenas, y affine 6 bits para `lm_head`. La cabeza MTP se cuantiza en affine (expertos 4 bits, experto compartido 8 bits, resto 8 bits). El build se realizo con una build de desarrollo de oMLX del 10 de diciembre de 2026 sobre un M5 Max de 128 GB, apoyado en dos GPUs CUDA alquiladas (RTX PRO 6000 y RTX 4090), con un tiempo total de 2 h 34 min.

## Capacidades

- Generacion de texto y razonamiento multi-turno con ventana de contexto de hasta 1M tokens.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante torre de vision preservada en BF16.
- Razonamiento matematico y resolucion de problemas tipo GSM8K y MMLU-Pro.
- Generacion de codigo, con calibracion especifica sobre muestras de codigo multilingue.
- Decodificacion especulativa mediante cabeza MTP, que acelera la generacion al predecir varios tokens por paso.
- Modo thinking configurable (`reasoning_effort`), desactivable para respuestas directas.
- Capacidades multilingues limitadas: el modelo declara solo ingles, aunque la calibracion incluyo checo y codigo.
- Al no estar alineado con rechazos, responde a peticiones que el modelo base rechazaria (comportamiento "uncensored").

## Casos de uso

- Inferencia local en Apple Silicon: el modelo cabe en 21,9 GiB residentes con offload de la tabla PLE a SSD, por lo que es viable en Macs con 32 GB o mas de memoria unificada usando oMLX 0.8.6 o superior.
- Asistente de codigo en estacion de trabajo: con calibracion orientada a codigo multilingue y contexto de 1M tokens, permite analizar repositorios completos y generar parches sin salir del equipo.
- Procesamiento de documentos con imagenes: la torre de vision en BF16 permite extraer informacion de capturas, diagramas y PDFs renderizados en pipelines image-text-to-text.
- Investigacion sobre alineacion y robustez: la variante abliterated sirve para estudiar como la ablacion direccional afecta a la distribucion de salidas y a la calidad en tareas neutras.
- Evaluacion de cuantizaciones: el autor publica metricas de KL y accuracy frente a BF16, lo que lo convierte en un banco de pruebas util para comparar esquemas trellis-coded frente a affine.
- Generacion de texto largo con contexto extenso: resumen de conversaciones, actas o documentacion tecnica de decenas de miles de tokens aprovechando la ventana de 1M.
- Prototipado de agentes con decodificacion especulativa: la cabeza MTP reduce la latencia en bucles multi-step donde el throughput importa.

## Benchmarks y rendimiento

Datos publicados por el autor, medidos en el mismo Mac con la misma build de oMLX (PLE SSD offload, KV cache Affine8, MTP activo, thinking off, temperatura 0):

| Variante | GSM8K (200) | MMLU-Pro (200) | Memoria residente | Throughput (4 req. paralelas) |
|---|---|---|---|---|
| BF16 | 198 | 178 | 68,4 GiB | 144 tok/s |
| oQ8e | 197 | 184 | 37,1 GiB | 200 tok/s |
| oQ5e | 195 | 180 | 25,6 GiB | 244 tok/s |
| oQ4e | 197 | 184 | 21,6 GiB | 258 tok/s |
| oQ4h (este modelo) | 198 | 181 | 21,9 GiB | 226 tok/s |

Cercania al BF16 (40 prompts, greedy, 200 tokens, KL sobre top-20 log-probabilidades):

| Variante | Primer token distinto (mediana) | KL medio top-20 | KL peor 1% posiciones | Cambio log-prob token elegido, p90 |
|---|---|---|---|---|
| oQ8e | 15,5 | 0,012 | 0,21 | 0,075 |
| oQ5e | 13 | 0,021 | 0,31 | 0,114 |
| oQ4e | 4,5 | 0,096 | 1,25 | 0,136 |
| oQ4h (este modelo) | 10 | 0,052 | 0,49 | 0,146 |

El autor senala que ninguna variante se separa estadisticamente del BF16 en accuracy (McNemar p = 0,61 para oQ4h) y que oQ4h es aproximadamente un 12% mas lento que oQ4e, posiblemente por la ausencia de INT8 prefill en oQh.

## Requisitos de hardware

- Memoria: 21,9 GiB residentes en oMLX con offload de la tabla PLE a SSD; el repo ocupa 35,2 GB en disco, de los cuales 12,8 GB son la tabla PLE y 0,9 GB la torre de vision.
- Plataforma: exclusivamente Apple Silicon; el autor lo construyo y valido en un M5 Max de 128 GB. No hay soporte documentado para CUDA en inferencia.
- GPU consumer: no aplica en el sentido habitual; requiere Mac con memoria unificada suficiente (32 GB o mas recomendable para margen).
- Runtime: oMLX 0.8.6 o superior con soporte oQh v2 (trellis-coded). mlx-lm y mlx-vlm estandar no pueden cargarlo.
- Throughput medido: 226 tok/s con 4 peticiones en paralelo en el hardware del autor.
- No disponible: latencia por token individual, requisitos para despliegue en servidor y soporte en vLLM, llama.cpp, Ollama o TGI (no compatible con esos runtimes).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (oQ4h) | 28,08B totales / 3B activos | 1M | safetensors oQh (mlx) | apache-2.0 | Hugging Face, requiere oMLX |
| OpenUncensored/Qwen4-35B-A3B-Uncensored | 35B / 3B activos | 1M | safetensors BF16 | apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B | 35B / 3B activos | 1M | safetensors BF16 | apache-2.0 | Hugging Face |
| Variantes oQ4e / oQ5e / oQ8e del mismo autor | mismas | 1M | safetensors oQh | apache-2.0 | Hugging Face |

La comparativa se limita a la familia Qwen4-35B-A3B porque la informacion disponible no incluye otros modelos de referencia. Frente a las variantes oQe, oQ4h ofrece mejor fidelidad al BF16 con memoria practicamente identica a oQ4e, a costa de un 12% menos de throughput.

## Limitaciones y advertencias

- El modelo es "uncensored": se ha eliminado la alineacion de rechazos, por lo que puede producir contenido que el modelo original bloquearia. Requiere moderacion externa en produccion.
- La ablacion direccional puede degradar sutilmente capacidades no medidas; el autor solo reporta GSM8K y MMLU-Pro.
- Riesgo de alucinacion inherente al modelo base, agravado por la ausencia de alineacion.
- Idioma declarado: solo ingles. El soporte multilingue no esta garantizado pese a la calibracion con checo.
- Compatibilidad muy restringida: solo oMLX 0.8.6+ con oQh v2; no funciona en mlx-lm, mlx-vlm, llama.cpp, Ollama, vLLM ni TGI.
- Las metricas de accuracy publicadas (200 preguntas) no permiten separar estadisticamente las cuantizaciones; no deben interpretarse como equivalencia probada con BF16.
- Los resultados de throughput y memoria corresponden a un unico equipo (M5 Max, 128 GB); no se han validado en otros Macs.
- El modelo se publico el 10 de diciembre de 2026 y no registra descargas ni likes; no hay validacion independiente de la comunidad.
- La licencia apache-2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado sin alineacion recae en el desplegador.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zviratko/Qwen4-35B-A3B-Uncensored-oQ4h-mtp
- Modelo base cuantizado: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Commit de Qwen con la cabeza MTP actualizada: https://huggingface.co/Qwen/Qwen4-35B-A3B/commit/e45bb9529f2e6c3f4c2c91984926a3e1619f296d
- Runtime oMLX: https://github.com/jundot/omlx
- Pull request de soporte oQh v2: jundot/omlx#6211
- Pull request de helpers CUDA de busqueda: jundot/omlx#6304
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
