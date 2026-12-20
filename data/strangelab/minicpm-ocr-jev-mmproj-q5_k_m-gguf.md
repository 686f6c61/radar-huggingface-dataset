# strangelab/MiniCPM-OCR-Jev-mmproj-Q5_K_M-GGUF

## Resumen

MiniCPM-OCR-Jev-mmproj-Q5_K_M-GGUF es una cuantizacion en formato GGUF publicada por el usuario strangelab sobre el modelo base openbmb/MiniCPM-OCR-Jev, un modelo multimodal de tipo image-text-to-text desarrollado por OpenBMB y orientado a la evaluacion de calidad de regiones OCR. El paquete combina el decodificador Q4_K_M oficial de OpenBMB con un proyector de vision cuantizado a Q5_K_M, lo que reduce el tamano de descarga a 1.534.774.944 bytes (aproximadamente 1,5 GB) frente a los 1.945.777.664 bytes del par Q4_K_M + proyector F16 original.

El modelo no transcribe texto por si mismo en este flujo: actua como un modelo de decision que puntua una transcripcion candidata frente a la imagen original y frente a una segunda imagen con el texto renderizado, devolviendo una probabilidad (`prob_1`) que permite priorizar regiones OCR para revision humana. Es relevante porque permite ejecutar localmente, con llama.cpp, un filtro de calidad de OCR que reduce el volumen de revision manual en pipelines de digitalizacion de documentos.

El modelo base cuenta con 1.881.829.184 parametros de pesos completos segun los metadatos del Hub, soporta ingles y chino, y se distribuye bajo licencia Apache 2.0. La ficha se centra en la variante cuantizada Q5_K_M del proyector de vision, no en el modelo base completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal image-text-to-text (decodificador MiniCPM-OCR-Jev + proyector de vision), no se detalla la arquitectura interna en la informacion disponible |
| Parametros totales | 1.881.829.184 (pesos completos segun metadatos del Hub) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible como especificacion oficial; el ejemplo de despliegue usa `-c 32768` |
| Tipos de cuantizacion | Decodificador Q4_K_M y proyector de vision Q5_K_M (GGUF) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El paquete es una cuantizacion derivada de openbmb/MiniCPM-OCR-Jev. Segun la model card, el decodificador Q4_K_M es identico al publicado por OpenBMB en su release GGUF, mientras que el proyector de vision Q5_K_M se cuantizo a partir del proyector F16 de OpenBMB usando el cuantizador de llama.cpp b13548. No se proporcionan detalles sobre la arquitectura interna del transformer, el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La innovacion tecnica destacable de esta variante es la reduccion del tamano del proyector de vision manteniendo un comportamiento de decision comparable: el par Q4_K_M + Q5_K_M ocupa 411 MB menos que el par Q4_K_M + F16 y 164 MB menos que el par IQ3_XS de OpenBMB, con resultados de aceptacion automatica similares en el conjunto de evaluacion JevOCRBench (180 paginas). El flujo de inferencia requiere dos imagenes de entrada (la region original y el texto candidato renderizado a imagen) y devuelve una puntuacion de probabilidad junto con un campo de error.

## Capacidades

- Evaluacion de calidad OCR: puntua una transcripcion candidata contra la imagen original y su renderizado, devolviendo `prob_1` para priorizar regiones.
- Clasificacion de decision (decision-model): aceptacion automatica frente a envio a revision humana.
- Procesamiento multimodal image-text-to-text con dos imagenes de entrada.
- Manejo de texto y formulas: la model card menciona ejemplos de texto Putnam, formulas y tablas con puntuaciones medidas (0.00250, 0.97081 y 0.00097).
- Soporte multilingue limitado a ingles y chino.
- Integracion con llama.cpp mediante `llama-server` y el servicio de scoring de OpenBMB.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision general, audio ni modo thinking.

## Casos de uso

- Revision priorizada de OCR en digitalizacion de documentos: el modelo puntua cada region transcrita y permite enviar a revision humana solo las de baja confianza, reduciendo el volumen de revision manual. En JevOCRBench, con 88 de 180 registros revisados, acepto automaticamente 71 correctos y 21 incorrectos.
- Control de calidad en pipelines de extraccion de formularios: integrar el score service de OpenBMB en un flujo que renderice el texto extraido y lo compare con la imagen original antes de aceptar el campo.
- Validacion de transcripciones de texto cientifico y formulas: los ejemplos de Putnam y formulas de la model card muestran que el modelo distingue transcripciones correctas (0,97081) de incorrectas (0,00250 y 0,00097).
- Filtrado previo en sistemas de archivo documental: usar el modelo como primera etapa para descartar regiones claramente correctas y concentrar el esfuerzo humano en las dudosas.
- Despliegue local en estaciones de trabajo: al ocupar aproximadamente 1,5 GB en GGUF, puede ejecutarse con llama.cpp en equipos Apple Silicon o GPUs consumer sin infraestructura cloud.
- Evaluacion de proveedores OCR: comparar las puntuaciones del modelo sobre las salidas de distintos motores OCR para decidir cual produce menos errores en un dominio concreto.
- Ajuste de umbrales de aceptacion: la model card recomienda fijar la capacidad de revision y validar la politica de umbral sobre documentos propios, ya que el umbral no es universal.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados):

| Modelo / par | Descarga | Aceptaciones incorrectas (180 registros) | Aceptaciones correctas | Enviados a revision |
|---|---:|---:|---:|---:|
| OpenBMB Q4_K_M + proyector F16 | 1.945.777.664 bytes | 23 | 69 | 88 |
| OpenBMB Q4_K_M + proyector Q5_K_M (este par) | 1.534.774.944 bytes | 21 | 71 | 88 |

Conjunto de evaluacion: JevOCRBench, 180 paginas fuente no tocadas, reservadas antes del cribado principal. En un cribado separado de 240 registros, ambos pares Q4 aceptaron 112 correctos y 21 incorrectos con 107 revisiones; las decisiones individuales cambiaron. El par compacto acepto cuatro registros incorrectos adicionales cuando su umbral ajustado redujo las revisiones humanas en el cribado de 240 registros. La model card advierte de que estos datos no establecen un umbral de confianza universal ni requisitos de memoria en tiempo de ejecucion.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repo ocupa 1,5 GB y el par de archivos suma 1.534.774.944 bytes, por lo que la inferencia requiere al menos ese espacio mas el contexto (el ejemplo usa `-c 32768`).
- Backend probado: llama.cpp b13548 en un Mac con Apple Silicon, con el servicio de scoring de OpenBMB en el puerto 18501 y `llama-server` en el puerto 18499.
- GPU recomendadas: no disponible; la model card solo documenta el backend probado en Apple Silicon.
- Cabe en GPU consumer: previsiblemente si, dado el tamano de 1,5 GB, aunque no se documenta una prueba concreta en GPU consumer.
- Opciones de despliegue: llama.cpp (`llama-server` con `--mmproj`), y el servicio de scoring de OpenBMB como backend.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (JevOCRBench, 180 registros) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este par (Q4_K_M + Q5_K_M) | 1.881.829.184 (pesos completos) | no disponible | 21 aceptaciones incorrectas, 71 correctas, 88 revisiones | Apache 2.0 | GGUF en Hugging Face |
| OpenBMB Q4_K_M + F16 | 1.881.829.184 (pesos completos) | no disponible | 23 aceptaciones incorrectas, 69 correctas, 88 revisiones | Apache 2.0 | GGUF en Hugging Face |
| OpenBMB IQ3_XS | no disponible | no disponible | no disponible | Apache 2.0 | GGUF en Hugging Face |

La comparativa se limita a las variantes del mismo modelo base documentadas en la model card; no se dispone de datos de modelos de terceros comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks del model-index estan marcados como `verified: false`; son datos declarados por el autor.
- El modelo no es un OCR completo en este flujo: puntua transcripciones candidatas, no genera la transcripcion.
- Los umbrales de confianza no son universales; la model card recomienda fijar la capacidad de revision y validar la politica sobre documentos propios.
- En el cribado de 240 registros, el par compacto acepto cuatro registros incorrectos adicionales al reducir las revisiones humanas.
- Riesgo de alucinacion y sesgos conocidos: no documentados en la informacion disponible.
- Idiomas limitados a ingles y chino; no se documenta soporte para castellano.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los archivos derivados deben mantener las atribuciones correspondientes.
- Requiere dos imagenes de entrada y un servicio de scoring especifico de OpenBMB; no es un despliegue generico de chat.
- Los fallos del servicio deben mantenerse en la cola de revision, segun la model card.

## Enlaces

- Hugging Face: https://huggingface.co/strangelab/MiniCPM-OCR-Jev-mmproj-Q5_K_M-GGUF
- Modelo base: https://huggingface.co/openbmb/MiniCPM-OCR-Jev
- Release GGUF de OpenBMB: https://huggingface.co/openbmb/MiniCPM-OCR-Jev-gguf/tree/6bd2b4b932bbab92de97cea4cc6a754db96fc848
- Dataset de evaluacion: https://huggingface.co/datasets/openbmb/JevOCRBench
- Documentacion de despliegue en llama.cpp de OpenBMB: https://github.com/OpenBMB/MiniCPM-OCR/blob/f8f866102ccfc8b8f8bd5e38549a92624e0cd0dd/docs/llamacpp_deploy_jev_en.md#2-score-service
- Release de llama.cpp b13548: https://github.com/ggml-org/llama.cpp/releases/tag/b13548
