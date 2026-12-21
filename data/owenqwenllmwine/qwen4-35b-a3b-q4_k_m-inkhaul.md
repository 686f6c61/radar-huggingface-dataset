# owenqwenllmwine/Qwen4-35B-A3B-Q4_K_M-inkhaul

## Resumen

Qwen4-35B-A3B-Q4_K_M-inkhaul es una copia reducida del repositorio oficial ggml-org/Qwen4-35B-A3B-GGUF, publicada por el usuario owenqwenllmwine para su uso en despliegues sobre Runpod con InkHaul. El repositorio no modifica los pesos: se limita a recopilar los ficheros GGUF correspondientes a una unica configuracion de cuantizacion (Q4_K_M, en tres particiones) junto con el proyector multimodal (mmproj) y el modulo de prediccion multi-token (mtp), ambos en Q8_0.

El modelo subyacente es Qwen4-35B-A3B, un modelo de la familia Qwen de Alibaba con 35.000 millones de parametros totales y 3.000 millones activos, lo que indica una arquitectura Mixture-of-Experts (MoE) dispersa. Los metadatos del Hub reflejan 55.518.065.792 parametros en los pesos completos, cifra que incluye componentes auxiliares (proyector de vision y cabezal MTP) ademas de los expertos del modelo base.

La relevancia de esta ficha radica en que documenta una publicacion derivada de bajo perfil (0 descargas, 0 likes en el momento de la consulta) pero con un modelo base reconocido y una licencia permisiva Apache 2.0. Es util para quien quiera inspeccionar el empaquetado GGUF exacto que consume InkHaul en Runpod, aunque la informacion tecnica detallada del modelo original no esta incluida en el repositorio derivado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) segun la nomenclatura A3B del modelo base; detalles internos no disponibles |
| Parametros totales | 35.000 millones (denominacion del modelo); 55.518.065.792 segun metadatos del Hub |
| Parametros activos | 3.000 millones (denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (pesos principales), Q8_0 (proyector multimodal y modulo MTP) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (3 particiones para el modelo, mas mmproj y mtp) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture-of-Experts con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, segun la convencion de nombres Qwen4-35B-A3B. El repositorio derivado no documenta el numero de expertos, el mecanismo de enrutamiento, la atencion utilizada (estandar, GQA o lineal) ni la ventana de contexto nativa. Tampoco se especifican los datos de entrenamiento, el numero de tokens procesados, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Un detalle tecnico relevante es la presencia de dos ficheros auxiliares en Q8_0: `mmproj-Qwen4-35B-A3B-Q8_0.gguf` (0,57 GiB), que corresponde a un proyector multimodal para entrada de imagenes, y `mtp-Qwen4-35B-A3B-Q8_0.gguf` (1,87 GiB), que corresponde a un modulo de prediccion multi-token (Multi-Token Prediction) util para decodificacion especulativa y aceleracion de inferencia. La existencia de ambos sugiere que el modelo base Qwen4-35B-A3B soporta vision y dispone de un mecanismo de decodificacion especulativa integrado, aunque el repositorio no aporta documentacion al respecto.

## Capacidades

- Generacion de texto conversacional, segun el tag `conversational` del Hub.
- Capacidad multimodal de entrada de imagen inferida por la presencia del fichero `mmproj` en Q8_0, aunque no documentada en el repositorio.
- Decodificacion especulativa mediante el modulo `mtp` (Multi-Token Prediction), que puede acelerar la generacion.
- Compatibilidad con endpoints de inferencia, segun el tag `endpoints_compatible`.
- Razonamiento, generacion de codigo, matematicas, tool calling y soporte de agentes: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Despliegue en Runpod con InkHaul: el repositorio esta disenado especificamente para que un contenedor InkHaul en Runpod descargue unicamente los ficheros de esta configuracion (33,08 GiB en total) y no el repositorio GGUF completo, reduciendo el tiempo de arranque en instancias con cache de modelo.
- Inferencia local con llama.cpp: los ficheros GGUF Q4_K_M en tres particiones pueden cargarse directamente con llama.cpp o con servidores compatibles (llama-server, Ollama, LM Studio) para servir un modelo MoE de 35B activando solo 3B por token.
- Servicio conversacional con API compatible: el tag `endpoints_compatible` permite exponer el modelo detras de una API estilo OpenAI para integrarlo en aplicaciones de chat sin reescribir el cliente.
- Aceleracion de generacion con MTP: el modulo `mtp` en Q8_0 puede habilitarse en motores que soporten decodificacion especulativa para reducir la latencia por token en tareas de generacion larga.
- Procesamiento de imagenes en local: el proyector `mmproj` en Q8_0 permite alimentar imagenes al modelo en entornos con llama.cpp si el motor y la plantilla de chat del modelo base lo soportan.
- Reproduccion reproducible de un entorno de evaluacion: al fijar la revision `3491e7cd686ae33d406931faf76db98fc6cb9c06` del repositorio oficial, este repo permite reproducir exactamente los mismos pesos en distintos nodos de computo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 33,08 GiB solo para los ficheros de pesos (Q4_K_M + mmproj + mtp), a los que hay que sumar la cache KV y el overhead del motor; en la practica se recomienda una GPU con al menos 40-48 GB de VRAM para contexto moderado.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, L40S 48 GB o A6000 48 GB; en consumer, RTX 4090 24 GB no es suficiente para cargar el modelo completo en una sola GPU, aunque puede funcionar con offload parcial a CPU o con cuantizaciones mas agresivas no incluidas en este repo.
- Cabe en consumer GPU: no en una unica GPU de 24 GB con Q4_K_M completo; si con offload parcial o reparto entre varias GPU.
- Opciones de despliegue: llama.cpp / llama-server, Ollama (requiere importar el GGUF), LM Studio, y motores compatibles con GGUF; el repo esta pensado para InkHaul sobre Runpod.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B (este repo, Q4_K_M) | 35B totales / 3B activos | no disponible | Apache 2.0 | GGUF en Hugging Face |
| ggml-org/Qwen4-35B-A3B-GGUF | 35B totales / 3B activos | no disponible | Apache 2.0 | GGUF oficial completo |
| Alternativas MoE de tamano similar | no disponible | no disponible | no disponible | no disponible |

La unica comparativa fiable en la informacion proporcionada es frente al repositorio oficial ggml-org/Qwen4-35B-A3B-GGUF, del que este repo es una copia reducida a una unica configuracion (Q4_K_M + mmproj + mtp) frente al catalogo completo de cuantizaciones del original. No se dispone de datos para comparar con otros modelos de la misma categoria.

## Limitaciones y advertencias

- Repositorio derivado de bajo perfil: 0 descargas y 0 likes en el momento de la consulta, creado el 20 de diciembre de 2026; no hay evidencia de validacion por parte de la comunidad.
- No es un modelo original: los pesos se copian sin cambios de ggml-org/Qwen4-35B-A3B-GGUF en la revision `3491e7cd686ae33d406931faf76db98fc6cb9c06`; la calidad y el comportamiento dependen integramente del modelo base.
- La model card no documenta arquitectura interna, contexto, idiomas, datos de entrenamiento ni benchmarks; cualquier evaluacion tecnica debe remitirse al repositorio oficial.
- Riesgo de alucinacion y sesgos: no disponibles en la informacion proporcionada, aunque son inherentes a cualquier LLM.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los componentes auxiliares (mmproj, mtp) en el repositorio oficial.
- El uso de `mmproj` y `mtp` requiere motores y plantillas de chat que los soporten; no todos los clientes GGUF los aprovechan.
- El repositorio ocupa 35,5 GB y esta particionado en tres ficheros; el despliegue debe descargar las tres particiones completas para cargar el modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/owenqwenllmwine/Qwen4-35B-A3B-Q4_K_M-inkhaul
- Modelo base (GGUF oficial): https://huggingface.co/ggml-org/Qwen4-35B-A3B-GGUF
- Revision fijada del modelo base: `3491e7cd686ae33d406931faf76db98fc6cb9c06`
