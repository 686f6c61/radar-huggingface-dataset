# wiltodelta/ai-image-detector

## Resumen
`wiltodelta/ai-image-detector` es un clasificador de imágenes desarrollado por Victor Kuznetsov (wiltodelta) dentro del proyecto RAIW (remove-ai-watermarks / raiw.cc). Su tarea es doble: determinar si una imagen ha sido generada por IA y, cuando la evidencia en píxeles es suficientemente fuerte, atribuir el proveedor (OpenAI/GPT-Image/DALL-E, Google/Imagen, Flux, Midjourney, Stable Diffusion, Ideogram, Firefly, Seedream, Grok) y en ocasiones la versión del modelo. Está pensado para ejecutarse en CPU con ONNX Runtime y NumPy, con un paquete de pesos de 61,3 MB y un tiempo de inferencia de referencia de unos 354 ms por imagen.

El modelo se presenta como una alternativa de código abierto (Apache-2.0) frente a detectores cerrados, con énfasis en la tasa de falsos positivos sobre imágenes reales no generadas por IA (fotografías de cámara, capturas de UI, diagramas científicos y documentos escaneados). En el benchmark abierto de 578 imágenes declarado por el autor obtiene un FPR del 0,0 % sobre 200 trampas no-AI, una precisión del 100 % y un recall global de IA del 84,9 %. La arquitectura concreta y los detalles de entrenamiento no se publican en la model card; sí se indica que es un finetune de `OwensLab/commfor-model-384` y que requiere módulos Python personalizados (`custom_code`).

La relevancia actual radica en su enfoque de clasificación abierta con abstención: cuando no puede atribuir proveedor, devuelve `unknown` con un motivo explícito (`abstained`, `feature_unavailable`), lo que permite distinguir entre "detectado como sintético pero sin atribución" y "sin evidencia". Es importante señalar que no es un verificador de SynthID ni de marcas de agua criptográficas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (clasificador de imágenes para transformers, con módulos Python personalizados y exportación ONNX; finetune de `OwensLab/commfor-model-384`) |
| Parametros totales | No disponible (el paquete de pesos ONNX ocupa 61,3 MB; tamaño del repositorio 0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (clasificación de imágenes; no se especifica la resolución de entrada) |
| Tipos de cuantizacion | No disponible (distribución en NPZ con modelo ONNX para CPU) |
| Idiomas soportados | No disponible (modelo de visión, sin dependencia declarada de idioma) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX dentro de un bundle `multi-provider-source-v12.npz`; carga también vía transformers con configuración y módulos Python personalizados |
| Pipeline | `image-classification` |
| Modelo base | `OwensLab/commfor-model-384` |
| Dataset asociado | `wiltodelta/ai-image-detector-false-positives-bench` |
| Repositorio / despliegue | Paquete `raiw-source-classify` (PyPI) y CLI; inferencia con NumPy y ONNX Runtime en CPU |

## Arquitectura y entrenamiento
La model card no describe la arquitectura interna: indica que el modelo es un finetune de `OwensLab/commfor-model-384`, que se distribuye con módulos Python personalizados (`custom_code`) para cargarse en `transformers` y que el bundle exportado contiene un modelo ONNX ejecutable en CPU con ONNX Runtime y NumPy. El repositorio de pesos pesa 0,1 GB y el fichero de pesos principal, `multi-provider-source-v12.npz`, unos 61,3 MB, lo que sitúa al modelo en la categoría de clasificadores ligeros de visión.

No se documentan en la información disponible el número de tokens o imágenes de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO (tampoco cabe esperar RLHF en un clasificador). Tampoco se publican innovaciones técnicas formales como atención lineal o decodificación especulativa. Las etiquetas del proyecto sugieren un planteamiento de clasificación abierta ("open-set-classification") y de atribución de proveedor ("provider-attribution") sobre pipelines completos de generación y exportación: renderizado, geometría, codificación, post-procesado y estado de marca de agua pueden quedar confundidos en las etiquetas.

## Capacidades
- Detección de imágenes generadas por IA a partir de píxeles, con salida de puntuación sintética (`synthetic_detected`).
- Atribución de proveedor cuando la evidencia es fuerte: OpenAI (GPT-Image, DALL-E), Google (Imagen), Flux, Midjourney, Stable Diffusion, Ideogram, Firefly, Seedream y Grok.
- Atribución de versión o subfamilia de versión en algunos casos (`version_subfamily`).
- Clasificación abierta con abstención explícita: devuelve `label: "unknown"` y `reason: "abstained"` cuando detecta IA pero no puede nombrar proveedor; `reason: "feature_unavailable"` cuando no puede evaluar la imagen.
- Procesamiento de una sola imagen o de carpetas completas mediante CLI, con salida JSON.
- Ejecución en CPU (ONNX Runtime), incluido el modo sin conexión si se descarga previamente el bundle de pesos.
- Integración con la librería `transformers` mediante el ID del modelo y sus módulos personalizados.
- No verifica ni decodifica marcas de agua criptográficas o invisibles (SynthID incluido); devuelve `watermark_truth="unknown"`.

## Casos de uso
- **Moderación de contenido generado en plataformas**: etiquetar imágenes subidas por usuarios antes de publicarlas, con ejecución en CPU a 354 ms por imagen, lo que permite procesar lotes en servidores sin GPU y añadir un aviso de "sintética" cuando `synthetic_detected` sea verdadero.
- **Atribución de fuente en estudios de desinformación**: cuando el detector reconoce proveedor y versión, el analista obtiene una pista sobre la herramienta empleada, útil para correlacionar campañas con un pipeline concreto, siempre que se acepte que la etiqueta puede estar confundida por post-procesado o reescalado.
- **Control de calidad en pipelines editoriales**: comprobar si las ilustraciones recibidas de terceros proceden de generadores de imágenes, usando el FPR declarado del 0,0 % sobre capturas, diagramas y fotografías para evitar falsas alarmas con material legítimo.
- **Investigación forense de imágenes**: combinar la puntuación sintética con el resto de evidencias (metadatos, credenciales de contenido firmadas) para priorizar muestras; el modelo está pensado como señal complementaria, no como prueba de autoría.
- **Detección sobre imágenes reencodadas o redimensionadas**: el benchmark declara un recall del 79,4 % sobre 253 imágenes de IA transcodificadas procedentes de arenas, además del 96,0 % sobre 125 imágenes nativas, lo que lo hace útil incluso cuando la imagen ha perdido parte de su información original.
- **Integración en herramientas de código abierto de eliminación de marcas de agua**: forma parte del proyecto `remove-ai-watermarks` y puede invocarse desde scripts para anotar automáticamente colecciones de imágenes con su etiqueta de origen.
- **Evaluación comparativa de detectores**: su publicación como paquete Apache-2.0 y su inclusión en un leaderboard abierto de 20 detectores facilitan reproducir comparativas frente a otros modelos en el mismo banco de 578 imágenes.
- **Uso sin conexión en entornos aislados**: instalando el paquete y copiando `multi-provider-source-v12.npz`, se puede fijar la ruta con `RAIW_SOURCE_CLASSIFY_WEIGHTS` y ejecutar la clasificación sin acceso a red.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados de forma independiente). Benchmark `raiw-open-578`: 200 imágenes no generadas por IA usadas como trampas (fotografías de cámara, capturas de UI, diagramas científicos y documentos escaneados) más 378 imágenes de IA, nativas y transcodificadas.

| Metrica | Valor | Conjunto |
|---|---:|---|
| Non-AI False Positive Rate (200 traps) | 0,0 % | raiw-open-578 |
| Precision | 100 % | raiw-open-578 |
| Overall AI Recall | 84,9 % | raiw-open-578 (378 imágenes) |
| Native AI Recall | 96,0 % | raiw-open-578 (125 imágenes) |
| Transcoded Arena AI Recall | 79,4 % | raiw-open-578 (253 imágenes) |
| ROC-AUC (Native) | 0,9996 | Sealed Locked Test (4.421 parents) |
| Native Synthetic Recall | 97,16 % | Sealed Locked Test (4.421 parents) |

Comparativa parcial publicada en la model card (benchmark abierto de 578 imágenes):

| Modelo | Licencia | Pesos | CPU ms | Non-AI FPR | AI Recall | Proveedor + versión |
|---|---|---:|---:|---:|---:|---|
| `wiltodelta/raiw-source-classify` (= este modelo) | Apache-2.0 | 61,3 MB | 354 ms | 0,0 % | 84,9 % (96,0 % nativo) | 10 familias + versión |
| `s-gehring/detectra-openfake` | CC-BY-NC-4.0 (no comercial) | 29 MB | 305 ms | 0,0 % | 91,5 % | No |
| `OwensLab/commfor-model-384` | MIT | 83 MB | 260 ms | 0,0 % | 57,1 % | No |

El resto de la matriz de 20 modelos está en el leaderboard interactivo indicado en los enlaces. No se han publicado resultados de MMLU, HumanEval, GSM8K ni de otras tareas de texto, ya que el modelo es de clasificación de imágenes.

## Requisitos de hardware
- **VRAM para inferencia**: no requiere GPU; la inferencia se ejecuta en CPU con ONNX Runtime y NumPy.
- **Tiempo de referencia en CPU**: 354 ms por imagen según la tabla del autor, con un paquete de pesos de 61,3 MB; el modelo base declarado en la misma tabla tarda 260 ms y el detector `detectra-openfake`, 305 ms.
- **GPU recomendadas**: no se especifican; el proyecto está orientado a CPU y también se carga con `transformers`, por lo que puede ejecutarse en GPU si el entorno lo permite, sin cifras publicadas de throughput.
- **Cabe en GPU de consumo**: sí, por tamaño de pesos (decenas de MB), aunque el despliegue documentado es en CPU.
- **Opciones de despliegue**: paquete `raiw-source-classify` en PyPI con CLI (`raiw-source-classify image.jpg --json`), modo offline con la variable `RAIW_SOURCE_CLASSIFY_WEIGHTS`, librería `transformers` con auto-class y módulos personalizados, y ejecución de ejemplo en Google Colab. No se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- **Almacenamiento**: repositorio de 0,1 GB; bundle de pesos principal `multi-provider-source-v12.npz` de 61,3 MB.
- **Latencia y throughput**: no se publican valores de throughput agregado; solo el tiempo por imagen en CPU mencionado arriba.

## Comparativa con modelos similares

| Aspecto | `wiltodelta/ai-image-detector` (raiw-source-classify) | `OwensLab/commfor-model-384` | `s-gehring/detectra-openfake` |
|---|---|---|---|
| Tarea | Detección + atribución de proveedor/versión | Detección de imágenes de IA | Detección de imágenes de IA |
| Licencia | Apache-2.0 | MIT | CC-BY-NC-4.0 (uso no comercial) |
| Tamaño de pesos | 61,3 MB | 83 MB | 29 MB |
| Tiempo en CPU por imagen | 354 ms | 260 ms | 305 ms |
| Non-AI FPR (200 trampas) | 0,0 % | 0,0 % | 0,0 % |
| AI Recall (378 imágenes) | 84,9 % (96,0 % nativas) | 57,1 % | 91,5 % |
| Atribución de proveedor | 10 familias + versión | No | No |
| Relación con este modelo | Finetune de `commfor-model-384` | Base del anterior | Alternativa independiente |

Lectura de la tabla: frente a su modelo base, este detector sube el recall de IA del 57,1 % al 84,9 % y añade atribución de proveedor. Frente a `detectra-openfake`, cede unos 6,6 puntos de recall pero ofrece atribución y una licencia Apache-2.0 que permite uso comercial, mientras que la alternativa usa CC-BY-NC-4.0. El tiempo por imagen es ligeramente superior al de ambos.

## Limitaciones y advertencias
- **No es un verificador de marcas de agua**: no decodifica ni verifica SynthID ni marcas criptográficas o invisibles; `watermark_truth` es siempre `unknown`. Que la etiqueta sea `unknown` no implica ausencia de SynthID, y una etiqueta de proveedor no demuestra su presencia.
- **Etiquetas potencialmente confundidas**: las etiquetas describen pipelines completos de generación y exportación (renderizado, geometría, codificación, post-procesado y estado de marca de agua), por lo que estas variables pueden mezclarse en la predicción.
- **Atribución no fiable tras reescalado o reencodado**: una imagen redimensionada puede seguir puntuando como sintética aunque el proveedor se devuelva como `unknown`; el recall cae del 96,0 % en nativas al 79,4 % en transcodificadas.
- **Falsos negativos posibles**: la propia model card advierte de que un resultado negativo puede pasar por alto imágenes generadas por IA.
- **Abstención frecuente**: que aparezcan a la vez `synthetic_detected: true` y `label: "unknown"` con `reason: "abstained"` es un comportamiento esperado, no un error.
- **Resultados no verificados**: las cifras del model-index figuran con `verified: false`, es decir, son declaraciones del autor; el benchmark se basa en conjuntos definidos por el propio proyecto (578 imágenes abiertas y 4.421 "parents" en el test sellado).
- **No autentica metadatos**: la estimación proviene de los píxeles y no puede probar quién creó la imagen; las afirmaciones de origen firmadas deben comprobarse con credenciales de contenido aparte.
- **Fallos de evaluación**: si `reason` es `feature_unavailable`, el clasificador no ha podido evaluar la imagen, lo que debe tratarse como ausencia de resultado, no como negativo.
- **Licencia**: Apache-2.0 para los pesos de este modelo; sin embargo, las comparaciones con modelos de terceros en el mismo benchmark están sujetas a sus licencias propias, como la CC-BY-NC-4.0 de `detectra-openfake`.
- **Documentación incompleta**: no se publican arquitectura interna, número y composición de datos de entrenamiento ni sesgos medidos; el uso en producción debe acompañarse de validación propia sobre el dominio objetivo.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/wiltodelta/ai-image-detector
- Modelo base: https://huggingface.co/OwensLab/commfor-model-384
- Dataset de falsos positivos: https://huggingface.co/datasets/wiltodelta/ai-image-detector-false-positives-bench
- Pesos de la versión `raiw-source-classify`: https://huggingface.co/wiltodelta/raiw-source-classify/tree/main
- Modelo relacionado en Hugging Face: https://huggingface.co/wiltodelta/raiw-source-classify
- Paquete en PyPI: https://pypi.org/project/raiw-source-classify/
- Releases con pesos en GitHub: https://github.com/wiltodelta/raiw-source-classify/releases
- Repositorio GitHub alternativo: https://github.com/wiltodelta/raiw-source-classify
- Proyecto remove-ai-watermarks: https://github.com/wiltodelta/remove-ai-watermarks
- Página del proyecto: https://wiltodelta.com/projects/raiw-source-classify/
- Web del autor: https://wiltodelta.com/
- Sitio raiw.cc: https://raiw.cc
- Leaderboard de 20 detectores: https://huggingface.co/spaces/wiltodelta/ai-image-detector-leaderboard
- Demo en Colab: https://colab.research.google.com/github/wiltodelta/raiw-source-classify/blob/main/demo.ipynb
