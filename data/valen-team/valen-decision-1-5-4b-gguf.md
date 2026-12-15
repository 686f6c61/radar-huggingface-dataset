# Valen-Team/Valen-Decision-1.5-4B-GGUF

## Resumen

Valen-Decision-1.5-4B-GGUF es la version cuantizada en GGUF de Valen-Decision-1.5-4B, un modelo de toma de decisiones desarrollado por Valen-Team y derivado de Qwen/Qwen3.5-4B. A diferencia de un modelo generativo convencional, esta especializado en tareas de clasificacion y grounding: recibe texto, imagenes o videos y devuelve probabilidades para preguntas de tipo `choice`, `score`, `noul` y `bbox` (cajas delimitadoras), todo en un unico pase de inferencia.

El modelo incorpora atencion bidireccional por bloques y una cabeza de grounding para bbox, lo que le permite emitir probabilidades para predicados, opciones y puntuaciones junto con cajas delimitadoras en la misma pasada. Con 4.213.777.709 parametros (aproximadamente 4,2 mil millones), se posiciona como una alternativa ligera para pipelines de decision estructurada, moderacion, enrutado de tickets y cribado de imagenes, con licencia Apache 2.0.

Su relevancia actual radica en que ofrece una API de decision estructurada (endpoints `/v1/systemone` y `/v1/decisions`) sobre un runtime propio de llama.cpp (version 0.2.0), con archivos GGUF F32 y Q8_0 y un archivo de vision independiente, lo que facilita el despliegue en CPU sin GPU. Existe tambien una API HTTP gratuita y una demo web para probar los tamanos 0.8B, 2B y 4B sin descargar pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen/Qwen3.5-4B con atencion bidireccional por bloques y cabeza de grounding bbox |
| Parametros totales | 4.213.777.709 (aproximadamente 4,2B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; el ejemplo de servicio usa `-c 4096` |
| Tipos de cuantizacion | F32 y Q8_0 (texto); archivo de vision F32 (`vision-native-limits-F32.gguf`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (runtime custom de Valen, llama.cpp 0.2.0); pesos nativos en Transformers y ONNX en repos separados |
| Tamano del repo | 31.8 GB |
| Pipeline | image-text-to-text |
| Modelo base | Qwen/Qwen3.5-4B |

## Arquitectura y entrenamiento

Valen-Decision-1.5-4B se construye sobre Qwen/Qwen3.5-4B e introduce dos modificaciones clave respecto a un transformer autoregresivo estandar: atencion bidireccional por bloques (block-bidirectional attention) y una cabeza de grounding para cajas delimitadoras (bbox). El resultado es un modelo que, en un unico forward pass, devuelve probabilidades para preguntas de tipo `choice` (clasificacion entre opciones), `score` (puntuacion) y `noul` (predicado booleano), ademas de una caja delimitadora por cada pregunta `bbox`.

El modelo se publica en cinco tamanos (0.8B, 2B, 4B, 9B y 27B), cada uno en tres formatos: pesos nativos para Transformers y fine-tuning, ONNX y GGUF. La model card indica que los datos de entrenamiento de Valen-Decision-1.5 no son publicos, por lo que no se dispone de informacion sobre numero de tokens, composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. El codigo de entrenamiento si esta publicado en el repositorio de GitHub del proyecto, lo que permite fine-tuning sobre datos propios.

La version GGUF se sirve mediante un runtime custom de llama.cpp (version 0.2.0) distribuido como binario Linux x86-64 para CPU (requiere Ubuntu 22.04+, glibc 2.35+ y soporte AVX2/FMA/F16C/BMI2). El runtime expone los endpoints `/v1/systemone` y `/v1/decisions`, que aceptan el esquema nativo de Decisions y devuelven las probabilidades por candidato.

## Capacidades

- Clasificacion de texto mediante preguntas de tipo `choice`: devuelve probabilidades por cada opcion definida en los criterios.
- Puntuacion mediante preguntas de tipo `score`: asigna una puntuacion a una entrada segun instrucciones.
- Predicados booleanos (`noul`): evaluacion de condiciones sobre el estado de entrada.
- Grounding visual con cajas delimitadoras (`bbox`): localizacion de objetos o regiones en imagenes y videos.
- Procesamiento multimodal de imagen y texto (pipeline `image-text-to-text`), con archivo de vision separado.
- Salida estructurada tipada (image-text-to-typed-output): el modelo devuelve probabilidades y cajas, no texto libre.
- Evaluacion en un unico pase de todas las preguntas de una peticion.
- Soporte de estado compartido (`shared-state`) entre preguntas de la misma peticion.
- Capacidad de fine-tuning sobre datos propios gracias a la publicacion del codigo de entrenamiento.
- Capacidades multilingues: no disponibles (no se especifican idiomas soportados).
- Tool calling / function calling: no disponible.
- Modo de razonamiento o thinking: no disponible.

## Casos de uso

- Enrutado de tickets de soporte: el modelo clasifica el mensaje del cliente con preguntas `choice` (categoria, urgencia, sentimiento) en un solo pase, lo que reduce la latencia frente a un LLM generativo y permite integrarlo en un sistema de ticketing para asignar colas automaticamente.
- Cribado de imagenes de producto: usando preguntas `choice` y `bbox`, el modelo verifica si una imagen cumple requisitos (fondo blanco, producto centrado, ausencia de texto) y localiza el producto, adecuado para marketplaces que reciben miles de imagenes diarias.
- Moderacion de contenido: con preguntas `noul` y `score`, se evalua si un mensaje o imagen infringe politicas y se asigna una puntuacion de riesgo, aprovechando que las probabilidades devueltas permiten fijar umbrales de forma explicita.
- Etiquetado de video: el modelo identifica acciones y objetos en fotogramas mediante preguntas `choice` y `bbox`, pensado para pipelines de indexacion de video donde se necesita salida estructurada y no descripciones en lenguaje natural.
- Extraccion de informacion de documentos escaneados: combinando el archivo de vision con preguntas `bbox`, se localizan campos (fecha, importe, firma) en imagenes de documentos, util para digitalizacion de formularios.
- Clasificacion de sentimiento y analisis de opiniones a gran escala: el ejemplo de la model card muestra la clasificacion de sentimiento de una resena ("The film was excellent") con probabilidades por clase, adecuado para procesar resenas en lote sin coste de generacion.
- Despliegue en entornos sin GPU: al ejecutarse sobre CPU con el runtime Linux x86-64, el modelo es apto para sedes edge o servidores sin acelerador donde se requiere inferencia local y determinista.
- Fine-tuning para dominios especificos: con el codigo de entrenamiento publicado, un equipo puede ajustar el modelo 4B sobre datos propios de su dominio (por ejemplo, clasificacion de incidencias internas) manteniendo la interfaz de decision estructurada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un "Decision Index" como metrica interna que crece con el tamano del modelo, pero no se proporcionan valores numericos.

La unica tabla de rendimiento disponible compara el runtime GGUF 0.2.0 con el modelo nativo en FP32 sobre seis peticiones (texto, imagen y cuatro bbox) en CPU Linux x86-64, con recuentos de tokens identicos y un umbral de aceptacion de diferencia de probabilidad de 0,08:

| Archivo | Probabilidad (dif. max. abs.) | Caja (dif. max. abs.) | Confianza bbox (dif. max. abs.) |
|---|---:|---:|---:|
| F32 | 0,00068 | 0,0303 | 0,0261 |
| Q8_0 | 0,01868 | 0,0296 | 0,0254 |

## Requisitos de hardware

- VRAM/RAM para inferencia: el archivo Q8_0 de texto ocupa 4,20 GiB y el archivo de vision F32 ocupa 1,24 GiB; el archivo F32 de texto ocupa 15,71 GiB. El runtime de ejemplo usa `-ngl 0`, es decir, ejecucion en CPU sin capas en GPU.
- GPU recomendadas: no se especifican; el runtime publicado es exclusivamente para CPU Linux x86-64 (Ubuntu 22.04+, glibc 2.35+, AVX2/FMA/F16C/BMI2).
- Cabe en consumer GPU: no disponible (el runtime publicado no usa GPU; el modelo nativo en Transformers podria ejecutarse en GPU, pero no se dan requisitos).
- Opciones de despliegue: runtime custom de Valen para llama.cpp (version 0.2.0) con `serve` y `--mmproj` para vision; pesos nativos en Transformers; repos ONNX separados; API HTTP gratuita y Space de playground para pruebas sin descarga.
- Latencia y throughput estimados: no disponibles.
- Configuracion de ejemplo del servidor: `-c 4096 -b 4096 -ub 4096 -t 4 --parallel 1 --no-warmup`; para peticiones mayores hay que aumentar `-c`, `-b` y `-ub` conjuntamente.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas frente a modelos de la misma categoria en la informacion proporcionada. Como referencia estructural, el propio proyecto publica cinco tamanos de la misma familia:

| Modelo | Parametros | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|
| Valen-Decision-1.5-0.8B | 0,8B | nativo, ONNX, GGUF | Apache 2.0 | Hugging Face |
| Valen-Decision-1.5-2B | 2B | nativo, ONNX, GGUF | Apache 2.0 | Hugging Face |
| Valen-Decision-1.5-4B-GGUF | 4,2B | GGUF | Apache 2.0 | Hugging Face |
| Valen-Decision-1.5-9B | 9B | nativo, ONNX, GGUF | Apache 2.0 | Hugging Face |
| Valen-Decision-1.5-27B | 27B | nativo, ONNX, GGUF | Apache 2.0 | Hugging Face |

La model card indica que los tamanos mayores obtienen puntuaciones mas altas en el Decision Index, pero no se aportan valores numericos. Modelos comparables de otras familias (por ejemplo, clasificadores multimodales o modelos de grounding) no se mencionan en la informacion disponible.

## Limitaciones y advertencias

- Los datos de entrenamiento no son publicos, lo que impide evaluar sesgos o cobertura del dataset.
- No se especifican los idiomas soportados; el uso en castellano u otros idiomas distintos del ingles no esta garantizado.
- El modelo devuelve probabilidades y cajas, no texto libre; no es adecuado para generacion conversacional abierta.
- La longitud de contexto no se declara de forma explicita; el ejemplo de servicio usa 4096 tokens y las peticiones mayores requieren ajustar los parametros del runtime.
- El runtime GGUF publicado es solo para Linux x86-64 con requisitos concretos de CPU (AVX2/FMA/F16C/BMI2) y glibc 2.35+; no hay binarios para Windows, macOS ni ARM en la informacion disponible.
- La cuantizacion Q8_0 introduce diferencias de hasta 0,01868 en probabilidad y hasta 0,0296 en coordenadas de caja frente a FP32; el umbral de aceptacion del proyecto es 0,08.
- Aunque la licencia es Apache 2.0, el uso comercial debe revisar tambien las condiciones del modelo base Qwen/Qwen3.5-4B y del runtime custom.
- El modelo depende de codigo custom (`custom-code`) y de un runtime propio, lo que anade riesgo de mantenimiento frente a soluciones basadas en llama.cpp estandar.
- No se han publicado benchmarks independientes; las afirmaciones sobre el Decision Index no son verificables con los datos disponibles.
- Riesgo de alucinacion en las probabilidades: al no haber validacion externa, los umbrales de decision deben calibrarse con datos propios antes de usarse en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Valen-Team/Valen-Decision-1.5-4B-GGUF
- Modelo nativo 4B: https://huggingface.co/Valen-Team/Valen-Decision-1.5-4B
- Modelo ONNX 4B: https://huggingface.co/Valen-Team/Valen-Decision-1.5-4B-ONNX
- Repositorio GitHub (codigo de entrenamiento y runtime): https://github.com/Valen-Team/Valen
- Release del runtime GGUF 0.2.0: https://github.com/Valen-Team/Valen/releases/tag/gguf-runtime-v0.2.0
- Demo web y API gratuita: https://valen-team.github.io/
- Space de playground: https://huggingface.co/spaces/Valen-Team/Valen-API
- Guia GGUF: https://valen-team.github.io/docs/valen/gguf/
- Cookbook (tutoriales): https://valen-team.github.io/cookbook/
- Paper referenciado: arXiv:2612.19976 (segun los tags del repositorio)
- Tamanos de la familia: 0.8B (https://huggingface.co/Valen-Team/Valen-Decision-1.5-0.8B), 2B (https://huggingface.co/Valen-Team/Valen-Decision-1.5-2B), 9B (https://huggingface.co/Valen-Team/Valen-Decision-1.5-9B), 27B (https://huggingface.co/Valen-Team/Valen-Decision-1.5-27B)
