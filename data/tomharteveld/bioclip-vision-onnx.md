# TomHarteveld/bioclip-vision-onnx

## Resumen

BioCLIP es un modelo de vision-lenguaje desarrollado por el Imageomics Institute, entrenado para representar imagenes y textos del dominio biologico (taxonomia de seres vivos). Esta ficha describe la variante `TomHarteveld/bioclip-vision-onnx`, una exportacion a ONNX del codificador de imagenes de BioCLIP con pesos cuantizados a int8, publicada por un tercero (TomHarteveld) para su uso con Transformers.js.

El artefacto no es un modelo nuevo: es un empaquetado del encoder visual de `imageomics/bioclip` en formato ONNX, pensado para inferencia en el navegador o en dispositivos moviles. Segun la model card, se emplea en una aplicacion movil ("Animal Bucket List") para sugerir especies a partir de una fotografia sin enviar la imagen a un servidor.

Su relevancia es practica: permite ejecutar zero-shot image classification sobre taxonomia biologica en local, con un peso de repositorio de unos 0,1 GB y licencia MIT. No incluye el codificador de texto ni los pesos completos del CLIP original, solo la torre de vision con proyeccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CLIP vision encoder (ViT) con proyeccion, exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; no procesa texto) |
| Tipos de cuantizacion | int8 (dtype `q8` en Transformers.js) |
| Idiomas soportados | no disponible (el encoder visual no procesa lenguaje) |
| Licencia | MIT |
| Formato de pesos | ONNX (repo de 0,1 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de BioCLIP (`imageomics/bioclip`), un modelo de la familia CLIP adaptado al dominio de la historia natural mediante entrenamiento contrastivo imagen-texto sobre datos biologicos. La model card cita el paper de Stevens et al., "BioCLIP: A Vision Foundation Model for the Tree of Life" (CVPR 2024), como referencia del modelo original, pero no detalla el numero de tokens, la composicion del dataset ni si hubo etapas de RLHF o DPO.

Esta variante concreta solo contiene el codificador de imagenes (`CLIPVisionModelWithProjection`) exportado a ONNX y cuantizado a int8. No se documenta en la informacion disponible el proceso de exportacion, la perdida de precision respecto al modelo original ni la version exacta de BioCLIP utilizada como base.

## Capacidades

- Extraccion de embeddings de imagenes en el espacio compartido de BioCLIP.
- Clasificacion zero-shot de imagenes contra etiquetas de texto precalculadas (por ejemplo, nombres de especies), siempre que los embeddings de texto se generen con el modelo complementario.
- Inferencia local en navegador o dispositivo movil mediante Transformers.js y ONNX Runtime.
- Ejecucion sin conexion: la imagen no necesita salir del dispositivo.
- No incluye generacion de texto, razonamiento, codigo ni tool calling.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponible (no procesa lenguaje de forma directa).

## Casos de uso

- Identificacion de especies en aplicaciones moviles: la app captura una foto, calcula su embedding con este encoder y lo compara contra embeddings de texto de nombres cientificos o comunes, todo en el dispositivo.
- Clasificacion de imagenes de camaras trampa: procesar lotes de fotografias de fauna en local para filtrar o etiquetar especies sin subir datos a la nube.
- Catalogacion de colecciones biologicas: generar embeddings de especimenes fotografiados para busqueda por similitud o agrupamiento.
- Herramientas educativas de campo: aplicaciones sin conexion que sugieren posibles especies a partir de una imagen y una lista de candidatas.
- Preprocesado en pipelines de ciencia ciudadana: filtrar imagenes irrelevantes antes de enviarlas a un servicio de identificacion mas costoso.
- Prototipos web con Transformers.js: demostraciones que corren enteramente en el navegador para clasificacion zero-shot de imagenes naturales.
- Investigacion en vision biologica: reutilizar el encoder int8 como extractor de caracteristicas ligero en entornos con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de precision, latencia ni comparacion con el modelo original en float32.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precision; el repositorio pesa 0,1 GB en int8, por lo que el uso de memoria es reducido.
- GPU recomendadas: no disponible. Al ser un encoder visual pequeno y cuantizado, esta pensado para CPU y ejecucion en navegador o movil.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano del artefacto, aunque no se documentan requisitos oficiales.
- Opciones de despliegue: Transformers.js con ONNX Runtime (principal caso de uso documentado); otros runtimes ONNX no estan documentados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| TomHarteveld/bioclip-vision-onnx | no disponible | no aplica | MIT | ONNX int8 | Solo encoder visual, para Transformers.js |
| imageomics/bioclip | no disponible | no aplica | MIT | safetensors (original) | Modelo completo imagen-texto, sin cuantizar |
| CLIP (OpenAI) | no disponible | no aplica | MIT | varios | Dominio general, no especializado en biologia |

Los datos de parametros y rendimiento de los modelos comparados no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Solo incluye el codificador de imagenes: para clasificacion zero-shot hace falta generar los embeddings de texto con el modelo complementario.
- La cuantizacion a int8 puede degradar la precision respecto al modelo original; no se documenta la magnitud de esa perdida.
- Modelo especializado en taxonomia biologica; su rendimiento fuera de ese dominio no esta documentado.
- No procesa texto directamente, por lo que no tiene capacidades de generacion ni de razonamiento.
- Riesgo de alucinacion: no aplica a generacion de texto, pero la clasificacion puede producir etiquetas erroneas si las clases candidatas no cubren la imagen.
- Sesgos conocidos: no disponibles; el modelo hereda los sesgos del dataset de entrenamiento de BioCLIP, no documentados aqui.
- Licencia MIT, que permite uso comercial, pero conviene verificar las condiciones del modelo base `imageomics/bioclip`.
- Artefacto publicado por un tercero, no por el equipo original de BioCLIP; no hay garantias de mantenimiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/TomHarteveld/bioclip-vision-onnx
- Modelo base: https://huggingface.co/imageomics/bioclip
- Paper de BioCLIP (Stevens et al., CVPR 2024): referencia citada en la model card, sin URL incluida en la informacion disponible.
