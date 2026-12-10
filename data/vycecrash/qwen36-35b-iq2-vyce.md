# vycecrash/qwen36-35b-iq2-vyce

## Resumen

qwen36-35b-iq2-vyce es una instantánea (snapshot) sin modificaciones del repositorio `unsloth/Qwen3.6-35B-A3B-GGUF`, publicada por el usuario vycecrash con el objetivo de preservar una version concreta de los pesos que se sabe que funciona, aunque el repositorio original cambie. No se trata de un modelo nuevo ni de un ajuste fino: los pesos son identicos a los del modelo base y se redistribuyen bajo la misma licencia Apache 2.0.

El modelo subyacente es Qwen3.6-35B-A3B, desarrollado por Qwen (Alibaba). Su nombre indica una arquitectura de mezcla de expertos (MoE) con 35 mil millones de parametros totales y aproximadamente 3 mil millones de parametros activos por token, lo que lo situa en la categoria de modelos grandes pero con coste de inferencia reducido. El unico fichero incluido en este repositorio es una cuantizacion GGUF de tipo UD-IQ2_XXS, la mas agresiva de la familia IQ2, orientada a ejecucion en hardware con memoria muy limitada.

La relevancia de esta ficha es doble: por un lado, documenta una cuantizacion concreta (IQ2_XXS con imatrix) de un MoE de 35B; por otro, advierte de que se trata de un espejo de terceros con cero descargas y cero interacciones, por lo que conviene acudir al repositorio original de Unsloth o de Qwen para obtener informacion fiable, versiones actualizadas y el resto de cuantizaciones disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, segun el nombre del modelo base (35B totales, 3B activos); detalles internos no disponibles |
| Parametros totales | 34.660.610.688 (34,66 mil millones) |
| Parametros activos | aproximadamente 3 mil millones (deducido del sufijo A3B del nombre; no confirmado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF UD-IQ2_XXS (un unico fichero en el repositorio); el repositorio base de Unsloth ofrece otras cuantizaciones, no detalladas aqui |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La informacion proporcionada no incluye detalles sobre la arquitectura interna, los datos de entrenamiento ni el proceso de alineacion (RLHF, DPO u otros). El nombre del modelo base, Qwen3.6-35B-A3B, indica una arquitectura de mezcla de expertos con 35 mil millones de parametros totales y aproximadamente 3 mil millones activos por token, lo que reduce el coste computacional de la inferencia frente a un modelo denso del mismo tamano.

La unica innovacion tecnica documentada en este repositorio es el uso de una cuantizacion IQ2_XXS con imatrix (matriz de importancia), una tecnica de cuantizacion post-entrenamiento que asigna distinto numero de bits a los tensores segun su impacto en la calidad de salida. El resultado es un fichero de aproximadamente 10,8 GB que comprime un modelo de 34,66 mil millones de parametros a una tasa cercana a 2,5 bits por peso. No se dispone de informacion sobre el dataset de calibracion de la imatrix ni sobre el proceso de conversion.

## Capacidades

- Generacion de texto conversacional: la etiqueta `conversational` del repositorio indica uso previsto para dialogos multi-turno.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base Qwen3.6-35B-A3B; no se detallan en la informacion disponible.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion disponible.
- Capacidades multilingues: no disponibles.
- Modo thinking, vision o audio: no confirmado en la informacion disponible.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere que el fichero GGUF puede servirse mediante infraestructura de endpoints compatible con GGUF.

## Casos de uso

- Despliegue en hardware con memoria muy limitada: la cuantizacion IQ2_XXS reduce el modelo a unos 10,8 GB, lo que permite ejecutar un MoE de 35B en equipos con 12-16 GB de RAM o VRAM unificada, algo imposible con cuantizaciones de 4 bits o superiores.
- Preservacion de una version estable: al ser una instantanea de un commit concreto del repositorio de Unsloth, sirve para reproducir experimentos o pipelines que dependen de una cuantizacion exacta y que se romperian si el repositorio original se actualizara.
- Prototipado rapido en local: con llama.cpp u Ollama se puede levantar un servidor de chat sobre un portatil de gama alta sin GPU dedicada, aprovechando los pocos parametros activos por token del MoE para mantener una velocidad aceptable.
- Evaluacion comparativa de cuantizaciones: util para medir la degradacion de calidad de IQ2_XXS frente a Q4_K_M o Q5_K_M del mismo modelo base en tareas de razonamiento y codigo.
- Entornos aislados o air-gapped: al distribuirse como un unico fichero GGUF autocontenido, se puede transferir a maquinas sin acceso a Internet y ejecutar sin dependencias de red.
- Base para pruebas de inferencia en CPU: el formato GGUF y el bajo numero de parametros activos permiten experimentar con decodificacion especulativa o tecnicas de offloading en CPU sin requerir un clúster de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye mediciones de MMLU, HumanEval, GSM8K ni de perplejidad para esta cuantizacion concreta, y no se debe asumir que el rendimiento sea equivalente al del modelo en precision completa.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 10,8 GB para los pesos en IQ2_XXS, mas el espacio para la cache KV y el contexto, que depende de la longitud de contexto configurada (no disponible).
- GPU recomendadas: cualquier GPU con 12 GB o mas de VRAM (RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090); tambien cabe en GPUs de datacenter como A100 o H100, aunque estan sobredimensionadas para esta cuantizacion.
- Cabe en GPU de consumo: si, en modelos con 12 GB o mas de VRAM; en GPUs de 8 GB requeriria offloading parcial a RAM del sistema.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF (por ejemplo, llama-cpp-python o endpoints compatibles indicados por la etiqueta `endpoints_compatible`). vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que requeririan conversion previa.
- Latencia y throughput: no disponibles. Al tratarse de un MoE con aproximadamente 3B parametros activos, se espera un throughput superior al de un modelo denso de 35B, pero no hay mediciones publicadas en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| qwen36-35b-iq2-vyce (este) | 34,66B | ~3B (MoE) | no disponible | GGUF IQ2_XXS | Apache 2.0 | espejo de terceros, 0 descargas |
| unsloth/Qwen3.6-35B-A3B-GGUF | 34,66B | ~3B (MoE) | no disponible | multiples GGUF | Apache 2.0 | repositorio original de cuantizaciones |
| Qwen/Qwen3.6-35B-A3B | 34,66B | ~3B (MoE) | no disponible | safetensors (pesos completos) | Apache 2.0 | repositorio oficial del autor |

La comparativa se limita a las tres variantes del mismo modelo base, ya que la informacion disponible no incluye datos de rendimiento ni especificaciones de modelos alternativos de otros autores. Para comparaciones con otros MoE de tamano similar seria necesario consultar benchmarks externos, que no se han proporcionado.

## Limitaciones y advertencias

- Es un espejo de terceros, no el repositorio oficial: el autor no ha modificado los pesos, pero tampoco ofrece garantias de mantenimiento, actualizacion ni soporte.
- Cero descargas y cero interacciones: no hay evidencia de que la cuantizacion haya sido validada por la comunidad.
- La cuantizacion IQ2_XXS es la mas agresiva de la familia IQ2 y produce una degradacion notable de la calidad frente a cuantizaciones de 4 bits o superiores; no es recomendable para tareas que requieran precision alta como matematicas complejas o generacion de codigo en produccion.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni limitaciones de idioma especificas de esta cuantizacion.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar la licencia del modelo base y de los pesos originales en los repositorios de Qwen y Unsloth.
- El fichero GGUF unico puede no incluir todos los metadatos necesarios para algunos runners; conviene verificar la compatibilidad con la version de llama.cpp u Ollama utilizada.
- No se debe asumir que el rendimiento en benchmarks del modelo completo se conserva en IQ2_XXS sin medirlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/vycecrash/qwen36-35b-iq2-vyce
- Modelo base en GGUF (Unsloth): https://huggingface.co/unsloth/Qwen3.6-35B-A3B-GGUF
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
