# patrickbdevaney/MiMo-V2.6-Flash-REAP50-GGUF

## Resumen

MiMo-V2.6-Flash-REAP50-GGUF es una conversion a GGUF, realizada por el usuario patrickbdevaney, del checkpoint MiMo-V2.6-Flash-REAP50, que a su vez deriva del modelo original XiaomiMiMo/MiMo-V2.6-Flash-RL de Xiaomi (licencia MIT). Se trata de un modelo MoE multimodal (texto, imagen y audio) de aproximadamente 157.000 millones de parametros tras aplicar una poda del 50 % de los expertos enrutados: de los 256 expertos originales por capa se conservan 128, con 8 activos por token y unos 15.000 millones de parametros activos.

La propuesta es ofrecer una version "omni" de un MoE de gran tamano que quepa en maquinas con memoria unificada de 128 GB o configuraciones multi-GPU, mediante ficheros de 66-92 GB en cuantizacion MXFP4 y Q2_K. La innovacion tecnica principal es que los expertos de la variante MXFP4_MOE son un reempaquetado directo de los bloques MXFP4 del checkpoint fuente, no una recuantizacion, lo que evita una segunda perdida de precision.

Es relevante ahora porque permite experimentar con un modelo multimodal de contexto de 1.048.576 tokens en llama.cpp, pero con una advertencia critica: el autor indica explicitamente que estos ficheros nunca se han cargado, servido ni evaluado, por lo que no existen datos de calidad ni de velocidad medidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (arquitectura `mimo2` en GGUF), transformer con atencion completa y sliding-window |
| Parametros totales | ~157.000 millones tras la poda (157.356.536.128 segun metadatos del Hub) |
| Parametros activos | ~15.000 millones por token |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | MXFP4_MOE (reempaquetado), Q2_K mixto; proyectores mmproj en BF16 y Q8_0; capas MTP en BF16 y Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp), con ficheros auxiliares mmproj y MTP |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura MoE de 48 capas: la capa 0 es densa y las capas 1-47 son MoE. Incluye 9 capas de atencion completa y 39 capas de sliding-window con ventana de 128 tokens. Cada capa MoE conserva 128 expertos enrutados (frente a los 256 originales), con top-8 activos por token, gating sigmoide y sin experto compartido. El checkpoint fuente es MiMo-V2.6-Flash-RL, del que no se dispone en esta informacion de detalles sobre volumen de tokens de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO; el sufijo "RL" del nombre original sugiere entrenamiento con refuerzo, pero no se confirma en los datos disponibles.

La poda se realizo mediante la tecnica REAP (expert pruning), conservando el 50 % de los expertos por capa. Los proxies de seleccion reportados por el autor son masa enrutada retenida de 0,9935 en el peor dominio y 0,9964 de media, cifras que el propio autor aclara que no son resultados de calidad. Ademas, el modelo incorpora 3 capas MTP (multi-token prediction) como borrador para decodificacion especulativa, aunque el autor indica que no ha resuelto como cargarlas en llama.cpp. La parte multimodal se sirve mediante un proyector `mmproj` que declara un codificador de vision (imagen) y un codificador de audio.

## Capacidades

- Generacion de texto conversacional y razonamiento general.
- Entrada de imagen (image-text-to-text) mediante el proyector mmproj en BF16 o Q8_0.
- Entrada de audio mediante el mismo proyector multimodal.
- Contexto largo de hasta 1.048.576 tokens (con coste de KV cache de ~22,5 GiB en F16 o ~11,25 GiB en FP8 a 1M tokens).
- Arquitectura MoE con 8 expertos activos por token, pensada para inferencia eficiente en memoria.
- Capas MTP incluidas como borrador para decodificacion especulativa (carga no resuelta en llama.cpp).
- Video: no disponible por la ruta GGUF; `libmtmd` no tiene modalidad de video en su nucleo y el mmproj solo declara vision y audio.
- Tool calling, function calling y comportamiento de agente: no disponible en la informacion proporcionada.

## Casos de uso

- Experimentacion con modelos omni en llama.cpp: cargar el fichero MXFP4_MOE (86,06 GiB) junto al mmproj Q8_0 en una maquina con 128 GB de memoria unificada para probar entradas de imagen y audio en un MoE de ~157B, asumiendo que el usuario debe realizar su propia evaluacion al no existir datos medidos.
- Analisis de imagenes en local: usar el proyector de vision para tareas de image-text-to-text (descripcion, preguntas sobre imagenes) en entornos con GPU de gran memoria, sin depender de APIs externas.
- Procesamiento de audio en local: transcribir o interpretar audio mediante el codificador de audio del mmproj, integrado en el mismo servidor llama-server.
- Evaluacion de tecnicas de poda de expertos: comparar la calidad del modelo podado al 50 % frente al checkpoint original sin podar, para estudiar el impacto de REAP en conocimiento general e instrucciones.
- Despliegue en estaciones multi-GPU o DGX Spark: el autor publica recetas de portabilidad (no probadas) para DGX Spark, RTX 50/40/30, H100/H200/B200, Apple Silicon, AMD Strix Halo/Radeon/Instinct e Intel Arc, utiles para equipos que quieran servir el modelo en hardware heterogeneo.
- Investigacion sobre contexto largo: probar ventanas de hasta 1M tokens en tareas de recuperacion de informacion, teniendo en cuenta el coste de KV cache y que no se ha ejecutado ninguna prueba needle-in-a-haystack.
- Prototipado de decodificacion especulativa con MTP: experimentar con las 3 capas MTP incluidas como borrador, una vez se determine el mecanismo de carga en llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no existe ninguna medicion de calidad, velocidad, memoria ni contexto largo sobre estos ficheros ni sobre su checkpoint fuente; las unicas cifras son proxies de seleccion de expertos (masa retenida 0,9935 en el peor dominio y 0,9964 de media), que no constituyen resultados de calidad. Cualquier cifra de "~5 tok/s" asociada a esta publicacion era aritmetica de ancho de banda de memoria, no una medicion.

## Requisitos de hardware

- VRAM/RAM estimada (nunca cargado, segun el autor): ~97 GB de RAM+VRAM para MXFP4_MOE a 32K de contexto (pensado para 128 GB unificados); ~71 GB para Q2_K a 32K de contexto. Las estimaciones suman tamano de fichero, mmproj Q8_0 y ~3 GB de KV cache F16 a 32K mas buffers de computo.
- KV cache a contexto largo: ~22,5 GiB en F16 a 1M tokens, o ~11,25 GiB en FP8.
- Ficheros: MXFP4_MOE 92,4 GB (86,06 GiB), Q2_K 66,2 GB, mmproj BF16 2,7 GB, mmproj Q8_0 1,6 GB, MTP BF16 4,5 GB, MTP Q8_0 2,4 GB. Tamano total del repo: 169,8 GB.
- GPU recomendadas: no hay datos medidos; el autor publica recetas de portabilidad (no probadas) para DGX Spark, RTX 50/40/30-series, multi-GPU, H100/H200/B200, Apple Silicon, AMD Strix Halo/Radeon/Instinct, Intel Arc y CPU.
- GPU de consumo: no cabe en consumer GPU de gama alta individual; el objetivo es memoria unificada de 128 GB o configuraciones multi-GPU.
- Opciones de despliegue: llama.cpp con la arquitectura `mimo2` (runtime previsto, no probado) y `libmtmd` para el proyector multimodal. No se da linea de LM Studio ni Ollama.
- Latencia y throughput: no disponible; no se ha medido ninguna velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiMo-V2.6-Flash-REAP50-GGUF (este) | ~157B totales, ~15B activos (poda 50 %) | 1.048.576 | texto, imagen, audio (video no disponible en GGUF) | MIT | GGUF en Hugging Face; nunca cargado ni evaluado |
| XiaomiMiMo/MiMo-V2.6-Flash-RL (original) | ~309B totales (256 expertos por capa) | no disponible en esta informacion | omni (incluye video en safetensors) | MIT | safetensors en Hugging Face |
| patrickbdevaney/MiMo-V2.6-Flash-REAP50 (safetensors) | ~157B totales tras poda | no disponible en esta informacion | omni, con ruta de video | MIT | safetensors en Hugging Face |
| patrickbdevaney/DeepSeek-V4.1-Flash-1214-128GB-312E-IQ1M-GGUF | no disponible | no disponible | texto | no disponible | GGUF en Hugging Face (mencionado como lanzamiento mas reciente del autor) |

El autor cita tambien un estudio propio sobre GLM-5.3-Flash con poda del 50 % de expertos, donde se conservo codigo pero fallaron entre el 44 % y el 72 % de los prompts de conocimiento general e instrucciones; no se ha medido si MiMo se comporta igual.

## Limitaciones y advertencias

- Estado experimental: los ficheros nunca se han cargado, servido ni evaluado; no hay log de servicio, evaluacion de calidad, prueba needle-in-a-haystack ni velocidad medida.
- Perdida esperada de conocimiento general por la poda del 50 % de expertos; en un modelo distinto (GLM-5.3-Flash) la misma poda fallo en el 44-72 % de prompts de conocimiento general e instrucciones, y no se sabe si MiMo se comporta igual.
- Sin video en la ruta GGUF: `libmtmd` no soporta video de forma nativa y el mmproj solo declara vision y audio; el helper opcional de muestreo de frames con ffmpeg no se ha probado con este modelo.
- Carga de las capas MTP no resuelta: no se ha determinado como cargarlas en llama.cpp.
- Requisitos de memoria muy altos: ~97 GB para MXFP4_MOE a 32K de contexto; no apto para consumer GPU individuales.
- Idiomas soportados no disponibles en la informacion proporcionada.
- Riesgo de alucinacion no cuantificado: al no existir evaluaciones, no hay datos sobre sesgos ni tasa de alucinacion.
- Licencia MIT: permite uso comercial, pero el autor recomienda usar el checkpoint original sin podar si hay memoria para todos los 256 expertos, para evitar la perdida de la poda.
- Las recetas de portabilidad a otro hardware estan investigadas pero no probadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickbdevaney/MiMo-V2.6-Flash-REAP50-GGUF
- Checkpoint fuente (safetensors): https://huggingface.co/patrickbdevaney/MiMo-V2.6-Flash-REAP50
- Modelo original de Xiaomi: https://huggingface.co/XiaomiMiMo/MiMo-V2.6-Flash-RL
- Repositorio de portabilidad: https://github.com/patrickbdevaney/xiaomi-2.6-flash-REAP/tree/main/PORTING
- Estudio de poda vs cuantizacion (GLM-5.3-Flash): https://huggingface.co/patrickbdevaney/GLM-5.3-Flash-prune-vs-quant-matched-bytes
- Lanzamiento mas reciente del autor: https://huggingface.co/patrickbdevaney/DeepSeek-V4.1-Flash-1214-128GB-312E-IQ1M-GGUF
- Paper referenciado en tags: arxiv:2510.13999
