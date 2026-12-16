# nvmmonkey/Qwen4-35B-A3B-Unbound-v1.3-FITQ-3.50bpw

## Resumen

Qwen4-35B-A3B-Unbound-v1.3-FITQ-3.50bpw es una version cuantizada del modelo nokeepai/Qwen4-35B-A3B-Unbound v1.3, que a su vez deriva del Qwen/Qwen4-35B-A3B. La publica el usuario nvmmonkey en Hugging Face el 12 de diciembre de 2026 y no es una release oficial ni de Qwen ni de nokeepai. El modelo original es un Mixture of Experts (MoE) de 35.000 millones de parametros totales con 3.000 millones activos por token, segun indica el propio nombre del checkpoint.

La relevancia de esta ficha reside en que el checkpoint ha sido reconvertido al formato FITQ con 3,50 bits por peso mediante el conversor open source Morrowmake/fitq 1.0.2, lo que reduce el tamano del repositorio a 37,5 GB frente al peso BF16 del modelo base. El autor reporta una divergencia media de KL de 0,0270 (p99 de 0,385) frente al modelo v1.3 en BF16 sobre el conjunto de evaluacion incluido en fitq. Se ejecuta sobre TensorFold con los parches FITQ para Qwen4 de Morrowmake y esta pensado para hardware con memoria limitada, como una RTX 3090, segun la receta publicada por el autor de los parches.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), segun la nomenclatura Qwen4-35B-A3B |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FITQ a 3,50 bpw (tabla PLE n-gram en int8row) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | model.fitq (formato FITQ, no safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base es un Mixture of Experts de Qwen4 con 35B parametros totales y 3B activos, lo que implica enrutamiento disperso por token. Esta version concreta no ha sido reentrenada: es una cuantizacion post-entrenamiento del checkpoint nokeepai/Qwen4-35B-A3B-Unbound v1.3 (commit b6c586d3feb3d4db44548cee52ccbaa180feb518), que a su vez parte de Qwen/Qwen4-35B-A3B. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La cuantizacion se realizo con Morrowmake/fitq 1.0.2 (commit e89c43d9) usando los ajustes por defecto: escaneo de sensibilidad propio sobre este modelo con asignacion de sensibilidad, Hessianas H_out de dos lados, esfuerzo 2x y el corpus de calibracion incluido en fitq con mascara KL solo para turnos de asistente. La cabeza MTP (multi-token prediction) se ha omitido. La asignacion resultante de 3,20 bpw coincide con el mapa estandar de Morrowmake para Qwen4 1.0.2 en el 78 % de las unidades y dentro de un paso de anchura en el 99,3 %. El checkpoint incluye una tabla PLE n-gram en int8row, propia del formato FITQ estandar, y un fichero de integridad model.fitq.sha256.

## Capacidades

- Generacion de texto y razonamiento en el modelo base Qwen4-35B-A3B; no se documentan capacidades especificas en la model card de esta cuantizacion.
- Capacidad de codigo y matematicas heredada del modelo base, sin evaluacion publicada en esta ficha.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (el campo de idiomas del repo esta vacio).
- Modo thinking: no disponible.
- Vision o audio: no disponible.
- Decodificacion especulativa: el autor recomienda emparejar el modelo con el drafter DFlash2 Morrowmake/Qwen4-35B-A3B-DFlash2-FITQ-8.00bpw-Morrowmake, que no esta incluido en el repositorio.

## Casos de uso

- Inferencia local en GPU de consumo: con 3,50 bpw y 37,5 GB de pesos, el modelo puede cargarse en una RTX 3090 (24 GB) solo si el runtime FITQ/TensorFold permite descarga por capas o si se combina con memoria del sistema; el autor publica una receta especifica para RTX 3090, lo que indica que ese es el escenario objetivo.
- Servicio de chat y generacion de texto en produccion con presupuesto de VRAM ajustado: al reducir el peso a 3,50 bpw se libera memoria para cache KV y batching, manteniendo una divergencia KL media de 0,0270 frente al BF16.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia Apache-2.0 permite uso comercial y modificacion, siempre que se conserven LICENSE y NOTICE del modelo base.
- Evaluacion comparativa de tecnicas de cuantizacion: el repositorio incluye eval.json con la comparativa KL frente al BF16, util para investigar el impacto de FITQ en modelos MoE de Qwen4.
- Generacion asistida con decodificacion especulativa: emparejando el modelo con el drafter DFlash2 FITQ 8,00 bpw se puede acelerar la generacion en el mismo stack TensorFold.
- Prototipado de agentes y tool calling sobre Qwen4: aunque esta ficha no documenta capacidades de agente, el modelo base Qwen4-35B-A3B es la referencia para ese tipo de tareas y esta cuantizacion permite probarlas en hardware modesto.
- Reproduccion de experimentos de cuantizacion: el autor documenta el commit exacto del conversor y los ajustes empleados, lo que facilita reproducir o variar la asignacion de bits por unidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El unico dato de calidad reportado es la divergencia KL de fitq eval frente al modelo v1.3 en BF16:

| Metrica | Valor |
|---|---|
| KL media (fitq eval, conjunto held-out) | 0,0270 |
| KL p99 | 0,385 |
| Referencia | nokeepai/Qwen4-35B-A3B-Unbound v1.3 en BF16 con tabla PLE BF16 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 37,5 GB de pesos en 3,50 bpw, mas cache KV y overhead del runtime; no se dispone de cifra oficial de VRAM total.
- GPU recomendadas: el autor publica una receta para RTX 3090 (24 GB), lo que sugiere que el runtime FITQ/TensorFold permite ejecutarlo en esa GPU; para carga completa en VRAM se necesitarian GPUs de 48 GB o superiores (A6000, A100 80 GB, H100).
- Cabe en GPU de consumo: si, en RTX 3090 segun la receta del autor; no hay datos para RTX 4090.
- Opciones de despliegue: TensorFold con los parches FITQ para Qwen4 de Morrowmake; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato model.fitq no es compatible con ellos sin conversion.
- Decodificacion especulativa: soportada emparejando el drafter DFlash2 FITQ 8,00 bpw de Morrowmake.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| nvmmonkey/Qwen4-35B-A3B-Unbound-v1.3-FITQ-3.50bpw | 35B totales / 3B activos | no disponible | FITQ 3,50 bpw | Apache-2.0 | Esta ficha; KL media 0,0270 frente a BF16 |
| nokeepai/Qwen4-35B-A3B-Unbound v1.3 | 35B totales / 3B activos | no disponible | BF16 (safetensors) | Apache-2.0 | Modelo base de esta cuantizacion |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | safetensors | Apache-2.0 | Modelo original de Qwen |
| Morrowmake/Qwen4-35B-A3B-DFlash2-FITQ-8.00bpw-Morrowmake | no disponible | no disponible | FITQ 8,00 bpw | no disponible | Drafter DFlash2 para decodificacion especulativa, no es un modelo comparable en calidad |

## Limitaciones y advertencias

- No es una release oficial: el autor del repositorio (nvmmonkey) no es Qwen ni nokeepai; cualquier problema de calidad debe atribuirse a la cuantizacion.
- La cuantizacion a 3,50 bpw introduce degradacion medible: KL media de 0,0270 y p99 de 0,385 frente al BF16, con colas de error potencialmente relevantes en tareas sensibles.
- La cabeza MTP se ha omitido, por lo que no se puede usar multi-token prediction nativo del modelo base.
- El formato model.fitq no es estandar: requiere TensorFold y los parches FITQ de Morrowmake; no funciona directamente en vLLM, llama.cpp, Ollama ni TGI.
- El drafter DFlash2 necesario para decodificacion especulativa no esta incluido en el repositorio y debe descargarse aparte.
- No hay informacion sobre idiomas soportados, sesgos, riesgo de alucinacion ni contexto maximo en la model card; deben asumirse los del modelo base Qwen4-35B-A3B.
- Licencia Apache-2.0: uso comercial permitido, pero deben conservarse LICENSE y NOTICE del modelo base.
- El repositorio tiene solo 35 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria extensa.
- Verificar la integridad con model.fitq.sha256 antes de desplegar en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nvmmonkey/Qwen4-35B-A3B-Unbound-v1.3-FITQ-3.50bpw
- Modelo base (nokeepai): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Modelo original (Qwen): https://huggingface.co/Qwen/Qwen4-35B-A3B
- Conversor FITQ: https://github.com/Morrowmake/fitq
- Receta TensorFold para RTX 3090: https://github.com/Morrowmake/Qwen4-35B-A3B-RTX-3090-TensorFold
- Drafter DFlash2: https://huggingface.co/Morrowmake/Qwen4-35B-A3B-DFlash2-FITQ-8.00bpw-Morrowmake
