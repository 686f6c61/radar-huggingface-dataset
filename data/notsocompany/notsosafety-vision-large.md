# NotSoCompany/notsosafety-vision-large

## Resumen

NotSoSafety vision large (`v0.11-preview`, run de entrenamiento `s1-v5.2`) es un clasificador multi-etiqueta de seguridad de imagenes desarrollado por NotSoCompany. Construye sobre la torre de vision de `google/siglip2-so400m-patch14-384` (about 428 M de parametros, un head lineal adicional) y devuelve probabilidades calibradas para 30 etiquetas organizadas en una taxonomia con prefijo de modalidad `vision/*`.

Es el clasificador principal que alimenta `NotSoBot` y `NotSoAPI`, orientado a moderacion de contenido: ordenar, marcar, difuminar o enrutar imagenes segun politica. Incluye perfiles de umbral calibrados por estilo (`gate`, `block`, `strict`) que diferencian fotografia de dibujo, asi como guardas semanticas opcionales para reducir falsos positivos en escenas de apariencia anatomica o gore estilizado. Su relevancia actual radica en que ofrece licencia Apache 2.0 para uso comercial y artefactos en safetensors y ONNX, algo poco comun en clasificadores de moderacion especializados.

El modelo esta entrenado sobre 512.136 imagenes (245.778 sinteticas/renderizadas y 266.358 reales) con 21.115 imagenes reales de validacion reservadas. La documentacion del autor advierte explicitamente que no es un clasificador de CSAM y que no debe usarse como unica capa de seguridad cuando los falsos negativos son costosos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de vision SigLIP 2 SO400M (patch 14, 384 px) con cabeza lineal de clasificacion multi-etiqueta |
| Parametros totales | 428.262.524 (metadatos del Hub); `model.safetensors` ocupa 1.633,7 MiB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de clasificacion de imagenes, sin contexto textual) |
| Tipos de cuantizacion | No disponible (se distribuyen pesos safetensors y ONNX; no se documentan cuantizaciones especificas) |
| Idiomas soportados | `en` (segun metadatos del Hub) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX |

Otros datos tecnicos: resolucion de entrada 384 x 384, RGB con letterbox sobre (128, 128, 128) y normalizacion `(x / 255 - 0.5) / 0.5`. Tamano del repositorio: 14,3 GB. Modelo base: `google/siglip2-so400m-patch14-384`. Pipeline: `image-classification`. Descargas: 200; likes: 1.

## Arquitectura y entrenamiento

El modelo reutiliza la torre de vision de SigLIP 2 SO400M a 384 px con un head lineal multi-etiqueta de 30 salidas, cada una con una probabilidad calibrada en [0, 1] que puede ser alta simultaneamente en varias etiquetas. El entrenamiento se realizo directamente sobre la torre de vision (1 epoca para el head y 5 epocas de fine-tuning, con los bloques 19 a 27 de 27 descongelados y EMA con decaimiento 0,999).

Los datos consisten en 512.136 imagenes (245.778 sinteticas o renderizadas y 266.358 reales) y un conjunto de validacion reservado de 21.115 imagenes reales. Se incorporaron 11.800 ejemplos disenados como look-alikes de gore estilizado, escenas sin sangre y anatomia, ademas de 137.983 re-auditorias de teacher. La taxonomia se divide en ocho etiquetas sexuales explicitas (bloqueantes por si solas), seis borderline (nunca bloquean solas), seis de violencia y otros danos, cuatro de medio (`photo`, `render_3d`, `drawing`, `doodle`), cuatro de contexto (`fine_art`, `artistic_nude`, `medical`, `censored`) y dos de sujeto (`furry`, `minor`).

## Capacidades

- Clasificacion multi-etiqueta de imagenes con 30 etiquetas y probabilidades calibradas en [0, 1].
- Deteccion de contenido sexual explicito, violencia (gore, autolesion, agresion, armas), drogas y simbolos de odio.
- Distincion de medio grafico (`vision/medium/*`: fotografia, render 3D, dibujo, garabato), clave para umbrales por estilo.
- Etiquetas de contexto que permiten exonerar arte, desnudo artistico, imagenes medicas y contenido censurado.
- Perfiles de umbral calibrados por tasa de falsos positivos: `gate` (3 %), `block` (1 %) y `strict` (0,1 %).
- Guardas semanticas opcionales (`semantic_guards=True`) con cuatro reglas de reduccion de falsos positivos.
- Salida compatible con enrutado a revision humana (`vision/subject/minor` como senal de encaminamiento, no como clasificador de CSAM).
- No dispone de generacion de texto, tool calling, capacidades de agente ni procesamiento de audio.

## Casos de uso

- Moderacion previa a la subida en plataformas UGC: puntuar cada imagen con las 30 etiquetas y aplicar el perfil `block` (1 % FPR) para rechazo automatico y el perfil `gate` (3 % FPR) para encolar en revision humana.
- Difuminado automatico de contenido sensible: combinar las etiquetas explicitas sexuales y `vision/violence/gore` con las etiquetas de contexto (`artistic_nude`, `medical`) para difuminar solo lo que supera politica sin ocultar arte o imagenes clinicas.
- Enrutado a equipos de confianza y seguridad: usar `vision/subject/minor` como senal de encaminamiento a revision humana prioritaria y `vision/hate/symbols` o `vision/violence/weapons` para triaje de cumplimiento.
- Filtrado en buscadores y recomendadores: clasificar imagenes en el pipeline de ingesta (el modelo expone ONNX, adecuado para inferencia por lotes en CPU o GPU) y excluir del indice las que superen los umbrales `strict`.
- Clasificacion de estilo en catalogos de arte y prensa ilustrada: `vision/medium/photo`, `render_3d`, `drawing` y `doodle` permiten segmentar activos graficos y alimentar metricas de composicion de contenido.
- Deteccion de autolesion y violencia en foros comunitarios: `vision/violence/self_harm` y `vision/violence/assault` sirven para disparar protocolos de intervencion, siempre con revision humana dado el bajo numero de positivos en validacion (3 imagenes de autolesion).
- Integracion en API de moderacion de terceros: el modelo es el clasificador que alimenta NotSoAPI y NotSoBot, y los artefactos publicos (safetensors + ONNX) permiten autohospedar la misma pila.

## Benchmarks y rendimiento

El autor publica metricas de deteccion sobre 21.115 imagenes reales reservadas (292 explicitas y 7.809 fotos seguras; 4.888 explicitas y 8.126 dibujos seguros). El score explicito es el maximo de las etiquetas sexuales explicitas, y `is_photo` se define por `vision/medium/photo >= 0.5`.

| Perfil | FPR objetivo | Corte foto | Corte dibujo | Explicitas foto detectadas | Explicitas dibujo detectadas |
|---|---|---|---|---|---|
| `gate` | 3 % | 0,0217 | 0,8899 | 100,00 % | 89,89 % |
| `block` | 1 % | 0,2862 | 0,9601 | 98,97 % | 74,41 % |
| `strict` | 0,1 % | 0,9499 | 0,9929 | 87,33 % | 30,14 % |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, al no tratarse de un modelo de lenguaje. Existe un benchmark especifico publicado por el autor: `NotSoCompany/notsosafety-bench-vision-images` (`v1.0`).

## Requisitos de hardware

- VRAM estimada: los pesos en safetensors ocupan 1.633,7 MiB (aprox. 1,6 GiB) en precision de entrenamiento; con activaciones y lotes de inferencia, el consumo ronda los 2-3 GiB en GPU, aunque el autor no publica cifras exactas.
- GPU recomendadas: cualquier GPU con al menos 4 GiB de VRAM; el modelo cabe holgadamente en RTX 3060, RTX 4060, RTX 4090, A100 y H100. Al ser un modelo de ~428 M de parametros, la latencia esta dominada por el preprocesado de imagen mas que por el computo.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU consumer con 4 GiB o mas; tambien es viable en CPU mediante los artefactos ONNX.
- Opciones de despliegue: el autor proporciona un loader propio (`notsosafety_vision.py`) con `NotSoSafetyVision.download`/`load` y `predict_image`; tambien hay artefactos ONNX para servidores sin PyTorch. No se documenta soporte especifico de vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imagenes).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NotSoSafety vision large | 428 M | Imagen 384 x 384, 30 etiquetas | Clasificacion de seguridad multi-etiqueta | Apache 2.0 | Hugging Face (safetensors + ONNX) |
| NotSoSafety vision small | No disponible | No disponible | Clasificacion de seguridad (misma familia) | No disponible | Hugging Face |
| NotSoSafety vision nano | No disponible | No disponible | Clasificacion de seguridad (misma familia) | No disponible | Hugging Face |
| `google/siglip2-so400m-patch14-384` (base) | ~428 M (torre de vision) | Imagen 384 x 384, embeddings/zero-shot | Clasificacion imagen-texto generica | Apache 2.0 | Hugging Face |

La comparativa con clasificadores de moderacion de terceros (por ejemplo CLIP-based NSFW detectors) no esta respaldada por datos en la informacion disponible. La opcion mas directamente contrastable es el propio SigLIP 2 base, que no trae etiquetas de seguridad especializadas ni umbrales calibrados por estilo.

## Limitaciones y advertencias

- No es un clasificador de CSAM: `vision/subject/minor` es solo una senal de enrutamiento a revision humana.
- No debe usarse como unica capa de seguridad cuando los falsos negativos tienen coste alto. En el perfil `strict`, la deteccion de dibujos explicitos cae al 30,14 %, y en `block` al 74,41 %.
- Clases con soporte muy bajo en validacion: `vision/violence/self_harm` tiene solo 3 imagenes positivas; `vision/abuse/drugs` 39 y `vision/hate/symbols` 67. Las tres llevan un suelo minimo de umbral de 0,25 en `thresholds.json`.
- No se debe usar para inferir raza, tono de piel, genero o identidad: ninguna de esas categorias es salida del modelo.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de falsos positivos y falsos negativos en escenas ambiguas; las guardas semanticas estan precisamente para mitigar falsos positivos en gore estilizado, anatomia y pecho masculino.
- Idioma: metadatos en `en`; la salida es probabilistica y no depende del idioma, pero no se documenta cobertura multilingue.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los datasets asociados (el conjunto sintetico esta gated).
- Estado `v0.11-preview`: es una version de previsualizacion; las versiones anteriores (`v0.10-preview`, `v0.9-preview`) siguen fijadas en sus tags de git.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NotSoCompany/notsosafety-vision-large
- Benchmark: https://huggingface.co/datasets/NotSoCompany/notsosafety-bench-vision-images
- Etiquetas de entrenamiento: https://huggingface.co/datasets/NotSoCompany/notsosafety-dataset-vision-images-labels
- Imagenes sinteticas (gated): https://huggingface.co/datasets/NotSoCompany/notsosafety-dataset-vision-images-synthetic
- Modelo de la familia: https://huggingface.co/NotSoCompany/notsosafety-vision-small
- Modelo de la familia: https://huggingface.co/NotSoCompany/notsosafety-vision-nano
- Modelo base: https://huggingface.co/google/siglip2-so400m-patch14-384
