# vikasghodke/quietchip-nsfw-tiny-onnx

## Resumen

Quietchip NSFW Tiny ONNX es un clasificador de imagenes binario (seguro/NSFW) desarrollado por Vikas Ghodke para la plataforma Quietchip, un conjunto de herramientas de IA que se ejecutan integramente en el navegador del usuario. El modelo es una exportacion a ONNX del ViT tiny de Marqo (`Marqo/nsfw-image-detection-384`), comprimido a aproximadamente 11,3 MB mediante pesos en FP16 con nodos de computo en FP32, lo que permite ejecucion 100% en cliente mediante WebGPU y WebAssembly a traves de `onnxruntime-web`.

El problema que resuelve es la moderacion de contenido sensible sin enviar imagenes a un servidor: una vez cacheado por el navegador, el modelo infiere de forma offline con cero bytes transmitidos, lo que encaja en escenarios de privacidad estricta, cumplimiento de RGPD y despliegue en redes air-gapped. La arquitectura es un Vision Transformer tiny (`vit_tiny_patch16_384`) con entrada RGB de 384x384 y salida softmax de dos clases.

Es relevante ahora porque reduce el tamano de los clasificadores NSFW ViT tipicos (87 MB o mas) en torno a un 87%, manteniendo una precision reportada del 98,56% sobre el split de evaluacion de 20.000 imagenes de Marqo. La licencia Apache-2.0 y la ausencia de dependencias de servidor lo hacen apto para integrarse en productos web de moderacion en tiempo real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer Tiny (`vit_tiny_patch16_384`, patch 16x16) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 384x384 RGB) |
| Tipos de cuantizacion | pesos FP16 con Cast a FP32 en computo; exportacion ONNX Opset 17 |
| Idiomas soportados | no disponible (clasificacion de imagen, sin componente linguistico) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model.onnx`, ~11,3 MB) |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer de tamano tiny con patch embedding de 16x16 sobre imagenes de 384x384 pixeles y tres canales RGB. La entrada se espera en formato NCHW con valores en `[0, 1]` (pixel dividido por 255); la normalizacion interna a `[-1, 1]` y la capa Softmax estan incorporadas directamente en el grafo ONNX, de modo que el consumidor solo recibe probabilidades `[safe, nsfw]` que suman 1,0. Los pesos se almacenan en FLOAT16 y se convierten a FLOAT32 en los nodos de computo para evitar errores de kernels FP16 no soportados en Chrome, Safari, Firefox y navegadores moviles.

El entrenamiento original corresponde a `Marqo/nsfw-image-detection-384`, que segun la model card se entreno sobre 220.000 imagenes diversas (100.000 NSFW y 100.000 SFW) cubriendo fotografia real, ilustraciones, memes e imagenes generadas por IA. La evaluacion reportada se realizo sobre un split de 20.000 imagenes de Marqo. No se detalla en la informacion disponible si hubo RLHF, DPO u otras fases de alineacion, ni el numero exacto de tokens o pasos de entrenamiento. La innovacion tecnica principal es la compresion a FP16 con Cast explicito a FP32 y la integracion de pre/postprocesado en el grafo, que elimina codigo boilerplate en el cliente.

## Capacidades

- Clasificacion binaria de imagenes en dos clases: `safe` y `nsfw`, con probabilidades calibradas que suman 1,0.
- Deteccion de contenido explicito y desnudos en fotografia real, ilustraciones, memes e imagenes generadas por IA.
- Inferencia 100% en cliente en el navegador mediante `onnxruntime-web` con execution providers `webgpu` y `wasm`.
- Ejecucion offline tras el cacheo del modelo, con cero peticiones de red durante la inferencia.
- Compatibilidad con ONNX Runtime en Python, C++ y Node ademas del entorno web.
- Umbrales recomendados por el autor: `nsfw < 0,30` seguro, `0,30 <= nsfw < 0,70` borderline o sugestivo (revision humana), `nsfw >= 0,70` explicito.
- Entrada por lotes (`batch_size` configurable) con resolucion fija de 384x384.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades linguisticas: es exclusivamente un clasificador de vision.

## Casos de uso

- Moderacion de imagenes subidas por usuarios en foros, redes sociales o marketplaces: el clasificador se ejecuta en el navegador antes de enviar la imagen al servidor, de modo que el contenido explicito se bloquea en origen y se reduce la carga de moderacion backend.
- Aplicaciones de mensajeria y chat con envio de adjuntos: integrado en el cliente, filtra imagenes NSFW en el momento de la seleccion sin que el contenido abandone el dispositivo, lo que preserva la privacidad del usuario.
- Herramientas de control parental: un navegador o extension puede puntuar imagenes en tiempo real y ocultar contenido con `nsfw >= 0,70`, manteniendo el historial de navegacion local.
- Plataformas educativas y de trabajo colaborativo: previsualizacion de material compartido con umbral de revision humana en la banda 0,30-0,70 para evitar falsos positivos en imagenes medicas, artisticas o de natacion.
- Aplicaciones de salud y telemedicina: cribado previo de imagenes clinicas para separar contenido sensible y enrutar casos ambiguos a revision profesional, aprovechando que el modelo nunca envia datos a un servidor.
- Demos y prototipos de moderacion sin infraestructura: al pesar 11,3 MB y requerir solo `onnxruntime-web`, se puede desplegar en una pagina estatica o CDN sin GPU ni backend dedicado.
- Escenarios air-gapped o de privacidad estricta: una vez cacheado, el modelo funciona sin conexion, lo que permite su uso en entornos con restricciones de red o requisitos de residencia de datos.

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| Precision reportada | 98,56% | Sobre el split de evaluacion de 20.000 imagenes de Marqo |
| Tamano del modelo | ~11,3 MB | Frente a 87 MB o mas de los ViT NSFW estandar (~87% menor) |
| Entrada | 384x384 RGB | Formato NCHW, valores `[0, 1]` |
| Salida | `[batch_size, 2]` | Probabilidades `[safe, nsfw]` post-Softmax |

No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que se trata de un clasificador de vision y no de un modelo de lenguaje. Tampoco se detallan metricas de latencia o throughput por dispositivo.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el modelo pesa ~11,3 MB en FP16, por lo que cabe holgadamente en cualquier GPU integrada o dedicada. No se especifica el consumo exacto de memoria en runtime.
- GPU recomendadas: cualquier GPU compatible con WebGPU en el navegador (integradas Intel/AMD, Apple Silicon, GPUs moviles). En servidor, cualquier GPU NVIDIA o AMD moderna es sobrada.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo de los ultimos anos, e incluso en CPU mediante WebAssembly.
- Opciones de despliegue: `onnxruntime-web` (WebGPU y WASM), ONNX Runtime en Python, C++ y Node. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Precision reportada | Licencia | Formato |
|---|---|---|---|---|---|
| Quietchip NSFW Tiny ONNX | no disponible (ViT tiny) | 384x384 | 98,56% | Apache-2.0 | ONNX (~11,3 MB) |
| Marqo/nsfw-image-detection-384 (base) | no disponible (ViT tiny) | 384x384 | 98,56% | Apache-2.0 | PyTorch / safetensors |
| ViT NSFW estandar (referencia del autor) | no disponible | 384x384 | no disponible | variable | ~87 MB o mas |

La comparativa se limita al modelo base de Marqo y a la referencia generica de ViT NSFW de ~87 MB citada por el autor. No se dispone de datos de benchmarks de terceros para establecer comparaciones cuantitativas con alternativas como Falconsai o NSFW-detector.

## Limitaciones y advertencias

- El clasificador no distingue de forma fiable entre contenido explicito y desnudez no sexual (arte clasico, diagramas medicos, lactancia materna, natacion), por lo que se recomienda mantener siempre supervision humana en la moderacion.
- No constituye una garantia de cumplimiento legal o regulatorio; el autor lo presenta como herramienta de cribado y no como salvaguarda unica.
- La banda 0,30-0,70 se considera ambigua y el propio autor recomienda revision humana en lugar de bloqueo automatico.
- Riesgo de falsos positivos y falsos negativos inherente a la clasificacion binaria; la precision del 98,56% procede de un unico split de evaluacion y no se ha validado de forma independiente en la informacion disponible.
- El modelo esta marcado como `not-for-all-anecdotes` en los tags (contenido no apto para todas las audiencias) y debe tratarse con las precauciones habituales de modelos de seguridad.
- No se detallan sesgos conocidos ni la composicion demografica del dataset de entrenamiento, lo que limita la evaluacion de equidad.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base de Marqo debe respetarse igualmente bajo sus terminos.
- El modelo no procesa texto ni audio; su uso esta restringido a clasificacion de imagenes de 384x384.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vikasghodke/quietchip-nsfw-tiny-onnx
- Modelo base: https://huggingface.co/Marqo/nsfw-image-detection-384
- Plataforma Quietchip: https://quietchip.com
- Demo en vivo: https://quietchip.com/nsfw-checker/
- Perfil del autor en X: https://x.com/vikasfrontend
- Framework timm: https://github.com/huggingface/pytorch-image-models
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
