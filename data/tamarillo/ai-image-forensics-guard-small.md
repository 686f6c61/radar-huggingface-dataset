# Tamarillo/ai-image-forensics-guard-small

## Resumen

Tamarillo/ai-image-forensics-guard-small es un clasificador de imagen binario desarrollado por Tamarillo que distingue imagenes generadas por IA (o manipuladas tipo deepfake) de imagenes autenticas. Se construye sobre el backbone google/siglip2-base-patch16-224, del que hereda la arquitectura de vision transformer, y se distribuye en formato ONNX (FP32 y FP16) junto con pesos safetensors para su uso directo con transformers.

El modelo esta disenado para forense de imagenes en produccion: con 92,9 millones de parametros y una resolucion de entrada de 224 px, el autor declara una latencia de 99,0 ms en CPU con cuatro hilos en FP32, y un tamano de 171,8 MB para la variante ONNX FP16. Su propuesta de valor es la licencia Apache-2.0 "clean-room", es decir, entrenado segun el autor exclusivamente con datos compatibles con uso comercial (Apache-2.0, CC0-1.0 y CC-BY), sin recurrir a CommunityForensics ni a datasets con restricciones no comerciales.

La relevancia actual radica en que los detectores de imagenes sinteticas suelen depender de datasets academicos con licencias restrictivas y de clasificadores grandes; este modelo ofrece una alternativa pequena, ejecutable en navegador o CPU de servidor, evaluada en regimen estrictamente zero-shot sobre varios conjuntos externos (OpenFake, Synthbuster, CommFor-Eval y copias recomprimidas en redes sociales).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer SigLIP 2 (base_model: google/siglip2-base-patch16-224), clasificacion de imagen binaria |
| Parametros totales | 92.885.762 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (clasificador de imagenes; entrada 224 px, patch 16) |
| Tipos de cuantizacion | no se documentan cuantizaciones especificas; se ofrecen pesos ONNX FP32 y FP16 |
| Idiomas soportados | no disponible (modelo de vision; las etiquetas de salida son artificial/human) |
| Licencia | Apache-2.0 (el autor indica entrenamiento "clean-room" con datos Apache-2.0 / CC0-1.0 / CC-BY) |
| Formato de pesos | safetensors y ONNX (declara omodel.onnx, 171,8 MB en FP16; repo de 2,9 GB) |

## Arquitectura y entrenamiento

El modelo parte de google/siglip2-base-patch16-224, un vision transformer SigLIP 2 con patches de 16x16 sobre imagenes de 224x224, adaptado como clasificador de dos clases (artificial frente a human). Los tags de la model card mencionan "effort-svd" y "distillation", lo que sugiere una fase de reduccion de rango o destilacion sobre el backbone, aunque el autor no detalla el procedimiento completo ni el numero de tokens o imagenes de entrenamiento.

Segun la model card, todas las variantes v4 se entrenaron "100% from scratch on clean-room commercial Apache-2.0 / CC0-1.0 / CC-BY data", sin usar OwensLab/CommunityForensics, datasets CC-BY-NC ni OpenRAIL-M. Los datasets listados en los metadatos del Hub son finedet/openimages, Tamarillo/ai-image-forensics-bfree-2026, LukasT9/Flux-1-Schnell-Images-1k, poloclub/diffusiondb y JoyCN/ai-generated-ecommerce-images. No se informa de fases de RLHF/DPO, que no tendrian sentido en un clasificador discriminativo. La model card menciona un parametro de calibracion de temperatura T=0,9984 extraido de calibration.json para escalar los logits en inferencia con ONNX Runtime.

## Capacidades

- Clasificacion binaria de imagenes: devuelve la etiqueta "artificial" (sintetica o generada por IA) frente a "human" (autentica), con probabilidad por clase.
- Deteccion de imagenes generadas por modelos de difusion, segun los resultados zero-shot del autor en OpenFake, Synthbuster y CommFor-Eval.
- Robustez declarada frente a recomprimido social: el autor reporta un EER de 0,17293 en el conjunto Social-Recompressed.
- Ejecucion ligera: pipeline de image-classification en transformers, ONNX Runtime sin PyTorch y demo WASM en navegador (segunda variante compacta en el espacio de demo).
- Compatibilidad con endpoints de Inference API de Hugging Face (tag endpoints_compatible).
- No se documentan capacidades de generacion de texto, tool calling, razonamiento, agentes, vision generativa, audio, OCR ni deteccion de manipulaciones por zonas o segmentacion.

## Casos de uso

- Moderacion de contenidos en plataformas: filtrar imagenes subidas por usuarios que puedan ser sinteticas antes de su publicacion, con un coste de 99 ms por imagen en CPU que permite un preprocesado en linea sin GPU.
- Verificacion en redaccion periodistica: comprobar de forma automatica imagenes recibidas de agencias o redes sociales, aprovechando la evaluacion del autor en copias recomprimidas y en OpenFake Reddit.
- Antifraude en comercio electronico: detectar imagenes de producto generadas o retocadas sinteticamente en fichas de vendedores (el autor incluye JoyCN/ai-generated-ecommerce-images entre las fuentes) y priorizar revisiones manuales.
- Analisis de redes sociales: triage de imagenes virales para marcar posibles sinteticas antes de que un analista humano las examine, usando la salida de probabilidad como score de prioridad.
- Despliegue en el navegador: la variante compacta en WebAssembly del espacio Tamarillo/ai-image-forensics-guard-demo permite hacer comprobaciones en cliente, sin enviar la imagen a un servidor, para herramientas editoriales o de verificacion.
- Integracion en pipelines de KYC o seguros: como senal adicional (no unica) para detectar imagenes de identidad o de siniestro generadas por IA, aplicando un umbral de probabilidad configurable (por ejemplo 0,50) y derivando a revision humana.
- Investigacion reproducible sobre detectores comerciales: punto de referencia con licencia Apache-2.0 limpia para comparar estrategias de deteccion zero-shot sin obligaciones no comerciales.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (metrica verified: false, no verificados por un tercero):

| Conjunto de evaluacion | Metrica | Valor |
|---|---|---|
| OpenFake Core + OpenFake Reddit + Synthbuster + Social-Recompressed (zero-shot OOD, 4Z) | Mean EER (menor es mejor) | 0,16039 |
| OpenFake Core + OpenFake Reddit + Synthbuster + Social-Recompressed (zero-shot OOD, 4Z) | Mean ROC-AUC | 0,91401 |
| OpenFake Core (OOD) | EER | 0,14350 |
| OpenFake Reddit (OOD) | EER | 0,22562 |
| Synthbuster (OOD) | EER | 0,09950 |
| Social-Recompressed (OOD) | EER | 0,17293 |
| CommFor-Eval (14+ generadores, zero-shot en v4) | EER | 0,21600 |
| CommFor-Eval (14+ generadores, zero-shot en v4) | ROC-AUC | 0,87587 |

La model card tambien declara 99,0 ms de latencia por imagen en CPU con cuatro hilos en FP32 a 224 px, y 171,8 MB para el archivo ONNX en FP16. No se han publicado resultados de benchmarks comparativos con modelos de la competencia en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia en GPU: 92,9 millones de parametros en FP32 ocupan aproximadamente 0,37 GB de pesos; en FP16, unos 186 MB mas el coste de activaciones por batch, por lo que cabe sobradamente en cualquier GPU con 4 GB o mas.
- Ejecucion en CPU viable: el autor declara 99,0 ms por imagen con cuatro hilos en FP32, lo que permite servidores sin GPU para throughput de alrededor de 10 imagenes por segundo por nucleo efectivo (estimacion derivada de la latencia declarada).
- GPUs recomendadas: para lotes grandes, GPU de gama media como RTX 4090, A10 o L4 son mas que suficientes; A100 y H100 solo tendrian sentido para volcados masivos en batch. No es necesario hardware de centro de datos para uso en linea.
- Opciones de despliegue: transformers (pipeline image-classification con transformers>=4.49.0), ONNX Runtime en CPU o GPU, SDK tamarillo-guardrails con extras onnx y vision, y exportacion a WebAssembly para navegador segun la demo oficial. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI (no aplica a un clasificador).
- Latencia y throughput: 99,0 ms por imagen declarado en CPU 4 hilos FP32 a 224 px; no se publican cifras de throughput en GPU ni de batch.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Contexto | Licencia | Evaluacion zero-shot OOD | Disponibilidad |
|---|---|---|---|---|---|---|
| Tamarillo/ai-image-forensics-guard-small | 92,9 M | 224 px | no aplica | Apache-2.0 | Total 4Z Mean EER 0,16039, ROC-AUC 0,91401 (datos del autor) | Hugging Face, ONNX, piPy tamarillo-guardrails, demo WASM |
| Tamarillo/ai-image-forensics-guard (otras variantes v4) | no disponible en la informacion | no disponible | no aplica | Apache-2.0 | no disponible en detalle | mencionado en la model card; tabla cortada |
| Detectores sobre CommunityForensics (OwensLab y similares) | no disponible | no disponible | no aplica | no disponible | no disponible | referenciados indirectamente; el autor indica que no se uso CommunityForensics por licencia |
| OpenFake / Synthbuster como baselines de evaluacion | no aplica (conjuntos) | no aplica | no aplica | no disponible | usados como conjuntos OOD por el autor | disponibles en Hugging Face y repos academicos |

No hay en la informacion proporcionada cifras comparativas directas (mismos conjuntos y mismas metricas) con modelos de terceros de la misma categoria.

## Limitaciones y advertencias

- Los benchmark son declarados por el autor con verified: false; no hay verificacion independiente en la informacion disponible.
- La metrica OOD en OpenFake Reddit (EER 0,22562) y en CommFor-Eval (EER 0,21600) muestra un rendimiento claramente inferior al de OpenFake Core (0,14350) y Synthbuster (0,09950): la robustez frente a imagenes recomprimidas o generadores no vistos es desigual.
- Al ser un clasificador binario, no genera explicaciones ni localiza zonas manipuladas; no sirve por si solo como prueba forense concluyente.
- Riesgo de falsos positivos en imagenes muy retocadas o recomprimidas de origen humano y de falsos negativos frente a generadores nuevos o adversarios que adapten su salida al detector.
- Resolucion fija de 224 px: la deteccion puede degradarse en imagenes con artefactos que solo aparecen a mayor resolucion o tras fuertes transformaciones.
- Sesgos de los datos de entrenamiento: se apoya en datasets como DiffusionDB, Flux-1-Schnell, OpenImages y ecommerce, por lo que la distribucion de generadores y dominios determina su rendimiento; no se documenta analisis de sesgo por demografia ni por tipo de contenido.
- La licencia Apache-2.0 permite uso comercial, pero esa condicion "clean-room" es una afirmacion del autor y no esta auditada en la informacion disponible.
- En los metadatos los idiomas figuran como no disponibles; no hay modelo multilingue, la salida son etiquetas en ingles (artificial/human).
- La model card menciona una demo en navegador que ejecuta el modelo compacto "tiny"; no confundir la latencia y el rendimiento de esa demo con los de este repositorio (tier "small" de 92,9 M de parametros).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tamarillo/ai-image-forensics-guard-small
- Demo en navegador (Space, WASM): https://huggingface.co/spaces/Tamarillo/ai-image-forensics-guard-demo
- SDK Python en PyPI: https://pypi.org/project/tamarillo-guardrails/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Modelo base: https://huggingface.co/google/siglip2-base-patch16-224
- Datasets citados: https://huggingface.co/datasets/finedet/openimages, https://huggingface.co/datasets/Tamarillo/ai-image-forensics-bfree-2026, https://huggingface.co/datasets/LukasT9/Flux-1-Schnell-Images-1k, https://huggingface.co/datasets/poloclub/diffusiondb, https://huggingface.co/datasets/JoyCN/ai-generated-ecommerce-images
- No se han encontrado en la busqueda web enlaces adicionales relevantes sobre el modelo (los resultados de busqueda corresponden al fruto tamarillo, sin relacion con el proyecto).
