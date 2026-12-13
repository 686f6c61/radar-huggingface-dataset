# nvmmonkey/Qwen4-35B-A3B-Unbound-v1.3-FITQ-3.20bpw

## Resumen

Qwen4-35B-A3B-Unbound v1.3 FITQ 3.20bpw es una version cuantizada del modelo Mixture-of-Experts Qwen4-35B-A3B-Unbound v1.3, publicado por el usuario nvmmonkey. El modelo original procede de la familia Qwen4 de Alibaba (Qwen/Qwen4-35B-A3B) y fue posteriormente afinado por nokeepai bajo la denominacion "Unbound". Esta ficha describe la variante cuantizada a 3.20 bits por peso (bpw) mediante la herramienta de codigo abierto FITQ de Morrowmake, que convierte los pesos a un formato propietario optimizado para el runtime TensorFold.

El modelo conserva la arquitectura MoE del original: 35 mil millones de parametros totales con aproximadamente 3 mil millones activos por token, lo que lo situa en la gama de modelos eficientes para inferencia. La cuantizacion agresiva a 3.20 bpw reduce el repositorio a 36,2 GB, lo que permite ejecutarlo en hardware de consumo alto (por ejemplo, una RTX 3090 segun la receta publicada por el autor de FITQ). La perdida de calidad medida con `fitq eval` es un KL medio de 0.0366 frente al modelo BF16, un valor bajo que sugiere una degradacion contenida.

Este modelo es relevante para desarrolladores que necesitan desplegar un MoE de 35B en GPUs de consumo o en entornos con VRAM limitada, aceptando el coste de un formato no estandar (FITQ + TensorFold) que requiere parches especificos y no es compatible con vLLM, llama.cpp ni Ollama de forma nativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), familia Qwen4 |
| Parametros totales | 35B (aproximado, segun denominacion del modelo) |
| Parametros activos | 3B (aproximado, segun denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ 3.20 bpw (unica incluida en este repo); tabla PLE n-gram int8row |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | model.fitq (formato propietario FITQ), config y tokenizer estandar |
| Tamano del repositorio | 36,2 GB |
| Modelo base | nokeepai/Qwen4-35B-A3B-Unbound (v1.3, commit b6c586d3) |
| Modelo original | Qwen/Qwen4-35B-A3B |
| Herramienta de cuantizacion | Morrowmake/fitq 1.0.2 (commit e89c43d9) |
| Runtime requerido | TensorFold con parches Qwen4 FITQ de Morrowmake |
| Drafter recomendado | Morrowmake/Qwen4-35B-A3B-DFlash2-FITQ-8.00bpw-Morrowmake (no incluido) |
| Integridad | model.fitq.sha256 |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer Mixture-of-Experts de la familia Qwen4, con 35B parametros totales y 3B activos por token. El modelo base nokeepai/Qwen4-35B-A3B-Unbound v1.3 es un afinamiento del Qwen4-35B-A3B original; no se dispone en la informacion proporcionada de detalles sobre el dataset de afinamiento, el numero de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO en esa fase.

La innovacion tecnica de esta variante es el proceso de cuantizacion FITQ. Segun la model card, los pesos se convirtieron con el conversor Morrowmake/fitq 1.0.2 usando los ajustes por defecto: quality max con un escaneo de sensibilidad propio sobre este modelo, asignacion de sensibilidad, Hessianos H_out de dos caras, esfuerzo 2x y el corpus de calibracion incluido en fitq con mascara KL solo para el asistente. La asignacion resultante de 3.20 bpw coincide con el mapa estandar de Morrowmake para Qwen4 1.0.2 en el 78 % de las unidades y en el 99,3 % dentro de un paso de anchura. Se omitio la cabeza MTP (multi-token prediction). La tabla PLE n-gram se almacena en int8row, el estandar de FITQ.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del Qwen4-35B-A3B-Unbound v1.3 en BF16, con la degradacion medida por la cuantizacion (KL medio 0.0366).
- Codigo y matematicas: no se detallan capacidades especificas en la informacion disponible, pero se asumen las del modelo base Qwen4.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible; el modelo base Qwen4 suele ser multilingue, pero no se confirma en esta ficha.
- Decodificacion especulativa: compatible con el drafter DFlash2 recomendado (Morrowmake/Qwen4-35B-A3B-DFlash2-FITQ-8.00bpw-Morrowmake), que acelera la inferencia.
- Cabeza MTP: omitida en esta cuantizacion.

## Casos de uso

- Despliegue de un MoE de 35B en GPU de consumo: gracias a los 3.20 bpw y al repositorio de 36,2 GB, el modelo puede ejecutarse en una RTX 3090 siguiendo la receta de TensorFold publicada por Morrowmake, algo inviable con los pesos BF16.
- Experimentacion con formatos de cuantizacion extrema: util para investigadores que quieran evaluar la calidad de FITQ frente a otras tecnicas (GPTQ, AWQ, GGUF) en un MoE de gran tamano, usando el informe `eval.json` como referencia.
- Inferencia local con decodificacion especulativa: combinado con el drafter DFlash2, permite reducir la latencia en entornos de un solo usuario o estaciones de trabajo, aprovechando los 3B parametros activos por token.
- Prototipado de asistentes conversacionales: el modelo base Unbound esta orientado a conversacion; esta variante permite probar el comportamiento en local antes de escalar a la version BF16 en servidor.
- Evaluacion de robustez ante cuantizacion: el KL medio de 0.0366 y el p99 de 0.519 permiten estudiar como afecta la cuantizacion a distintas tareas y comparar con el modelo original.
- Investigacion sobre runtime TensorFold: sirve como caso de prueba para validar los parches Qwen4 FITQ y el pipeline de conversion de Morrowmake en hardware modesto.

## Benchmarks y rendimiento

La model card solo reporta la evaluacion de calidad de la cuantizacion, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Valor |
|---|---|
| KL medio (model.fitq vs BF16 v1.3) | 0.0366 |
| KL p99 | 0.519 |
| Coincidencia de asignacion bpw con mapa estandar Qwen4 1.0.2 | 78 % de unidades (99,3 % dentro de un paso) |
| Conjunto de evaluacion | fitq eval 1.0.2, held-out, tabla PLE BF16 en ambos lados |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 36,2 GB, por lo que se necesita al menos esa cantidad de VRAM (o memoria unificada) para cargar los pesos, mas overhead de runtime y cache KV.
- GPU recomendadas: RTX 3090 (24 GB) segun la receta de Morrowmake, aunque el tamano del repo sugiere que puede requerir offloading o una GPU con mas memoria; A100 40/80 GB y H100 son opciones holgadas.
- Cabe en GPU de consumo: si, en RTX 3090 con la receta TensorFold especifica; en GPUs de 24 GB puede requerir gestion de memoria adicional.
- Opciones de despliegue: exclusivamente TensorFold con los parches Qwen4 FITQ de Morrowmake. No es compatible de forma nativa con vLLM, llama.cpp, Ollama ni TGI, ya que el formato model.fitq es propietario.
- Latencia y throughput: no disponibles; se recomienda el drafter DFlash2 para decodificacion especulativa, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound v1.3 FITQ 3.20bpw (este) | 35B | 3B | no disponible | FITQ 3.20 bpw | Apache-2.0 | model.fitq |
| nokeepai/Qwen4-35B-A3B-Unbound v1.3 (BF16) | 35B | 3B | no disponible | BF16 | Apache-2.0 | safetensors |
| Qwen/Qwen4-35B-A3B (original) | 35B | 3B | no disponible | BF16 | Apache-2.0 | safetensors |

No se dispone de datos de rendimiento comparativo entre estas variantes mas alla del KL reportado. No se han identificado en la informacion proporcionada otros modelos cuantizados comparables de la misma familia.

## Limitaciones y advertencias

- Formato no estandar: requiere TensorFold y parches especificos de Morrowmake; no funciona con los runtimes habituales (vLLM, llama.cpp, Ollama, TGI), lo que limita su portabilidad.
- Perdida de calidad por cuantizacion: KL medio de 0.0366 y p99 de 0.519 frente al BF16; aceptable para muchos usos, pero no identico al original.
- Cabeza MTP omitida: se pierde la capacidad de multi-token prediction del modelo base.
- Drafter no incluido: la decodificacion especulativa requiere descargar por separado el modelo DFlash2 recomendado.
- Sin datos de benchmarks de tareas: no se puede verificar el rendimiento en MMLU, HumanEval u otras pruebas sin evaluacion propia.
- Idiomas y contexto no documentados: no se confirma la ventana de contexto ni la cobertura linguistica en esta ficha.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se han publicado evaluaciones especificas para esta variante.
- Sesgos: no documentados en la informacion proporcionada; se heredan los del modelo base Qwen4 y el afinamiento Unbound.
- Licencia Apache-2.0: permite uso comercial, pero se deben conservar LICENSE y NOTICE del modelo base.
- Modelo no oficial: no es un lanzamiento de Qwen ni de nokeepai; el autor original de la cuantizacion es nvmmonkey.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/nvmmonkey/Qwen4-35B-A3B-Unbound-v1.3-FITQ-3.20bpw
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta FITQ: https://github.com/Morrowmake/fitq
- Receta TensorFold para RTX 3090: https://github.com/Morrowmake/Qwen4-35B-A3B-RTX-3090-TensorFold
- Drafter DFlash2: https://huggingface.co/Morrowmake/Qwen4-35B-A3B-DFlash2-FITQ-8.00bpw-Morrowmake
