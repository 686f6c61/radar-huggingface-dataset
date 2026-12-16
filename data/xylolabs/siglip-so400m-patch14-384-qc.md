# Xylolabs/siglip-so400m-patch14-384-QC

## Resumen

Xylolabs/siglip-so400m-patch14-384-QC es una cuantizacion en formato QNN (Qualcomm Neural Network) del modelo SigLIP SO400M de Google, preparada por Xylolabs para ejecutarse en la NPU Hexagon de Qualcomm. El modelo original es un codificador conjunto imagen-texto de tipo SigLIP (Sigmoid Loss for Language Image Pre-Training) con un vision transformer SO400M a resolucion 384x384 y un codificador de texto de 64 tokens, orientado a tareas de clasificacion de imagenes zero-shot.

Esta version concreta no es un modelo nuevo, sino un paquete de binarios de contexto QNN en precision W8A16 (pesos de 8 bits, activaciones de 16 bits) destinados a onnxruntime-qnn. Incluye dos componentes: el codificador de vision (932,0 MB) y el codificador de texto (450,3 MB), con un tamano total de repositorio de 1,5 GB. Es relevante porque permite desplegar SigLIP en hardware Qualcomm (por ejemplo, QCS6490 DragonWing con Hexagon HTP v68) sin necesidad de GPU dedicada, algo util en dispositivos edge, IoT industrial y sistemas embebidos.

La licencia es Apache-2.0, heredada del modelo base google/siglip-so400m-patch14-384, lo que facilita su uso comercial. El proyecto es una iniciativa comunitaria independiente, no afiliada a Qualcomm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP (vision transformer SO400M + codificador de texto) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 64 tokens de texto (maximo del codificador de texto) |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits) en binarios QNN |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | binarios de contexto QNN (onnxruntime-qnn) |
| Resolucion de imagen | 384x384 |
| Tamano del repositorio | 1,5 GB |
| Libreria | onnxruntime |
| Pipeline | zero-shot-image-classification |

## Arquitectura y entrenamiento

El modelo base google/siglip-so400m-patch14-384 es un SigLIP, una variante de CLIP que sustituye la perdida contrastiva softmax por una perdida sigmoide por pares, lo que permite entrenar con lotes mas pequenos y mejora el rendimiento en tareas de clasificacion zero-shot. La arquitectura consta de un codificador de vision tipo ViT con patch de 14x14 y resolucion de entrada 384x384 (variante SO400M, aproximadamente 400 millones de parametros en el encoder visual) y un codificador de texto transformer con una ventana maxima de 64 tokens.

Esta version de Xylolabs no ha sido reentrenada: es una cuantizacion post-entrenamiento del modelo original a W8A16 y su compilacion a binarios de contexto QNN para la NPU Hexagon. No se dispone de informacion sobre el dataset de entrenamiento original ni sobre el proceso de cuantizacion (calibracion, metodo exacto) en la documentacion proporcionada.

## Capacidades

- Clasificacion de imagenes zero-shot: asigna etiquetas de texto arbitrarias a una imagen sin entrenamiento especifico.
- Generacion de embeddings conjuntos imagen-texto para busqueda y recuperacion multimodal.
- Similitud imagen-texto para filtrado y ranking de contenido visual.
- Procesamiento de imagenes a resolucion 384x384 con patch de 14x14.
- Codificacion de texto en ingles de hasta 64 tokens.
- Ejecucion en NPU Hexagon de Qualcomm mediante onnxruntime-qnn.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto libre: es un modelo de representacion, no un modelo generativo conversacional.
- No soporta vision de video, audio ni otros idiomas distintos del ingles.

## Casos de uso

- Clasificacion automatica de imagenes en dispositivos edge: el modelo permite etiquetar imagenes en un QCS6490 sin GPU, con 0,7 FPS en el codificador de vision, adecuado para aplicaciones de inspeccion industrial o vigilancia con baja cadencia.
- Busqueda semantica de imagenes: generar embeddings de imagen y texto para indexar y recuperar activos visuales por descripcion textual en ingles.
- Moderacion de contenido visual: comparar imagenes contra etiquetas de texto predefinidas para filtrar contenido no deseado en plataformas con requisitos de privacidad (procesamiento local en NPU).
- Organizacion automatica de bibliotecas fotograficas: clasificar fotos por categorias textuales sin conexion a la nube, aprovechando la latencia baja del codificador de texto (69,89 ms, 14,3 QPS).
- Filtrado de imagenes en pipelines de datos: preetiquetar grandes volumenes de imagenes en el dispositivo antes de enviarlas a un servidor, reduciendo el ancho de banda.
- Sistemas de acceso o control basados en descripcion textual: verificar si una imagen capturada coincide con una descripcion esperada (por ejemplo, "persona con casco") en entornos industriales.
- Prototipado de aplicaciones multimodales en hardware Qualcomm: validar flujos de trabajo de vision-lenguaje en placas DragonWing antes de escalar a produccion.

## Benchmarks y rendimiento

Los datos proporcionados corresponden a las mediciones del autor en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`):

| Componente | Hardware | Precision | Binario | Latencia / Velocidad | Paridad |
|---|---|---|---|---:|---:|
| Vision (384x384) | QCS6490 DragonWing | W8A16 | 932,0 MB | 1389,02 ms (0,7 FPS) | cos 0,9966 |
| Texto (64 tokens) | QCS6490 DragonWing | W8A16 | 450,3 MB | 69,89 ms (14,3 QPS) | cos 0,9988 |

La paridad coseno respecto al modelo original es de 0,9966 para vision y 0,9988 para texto, lo que indica una degradacion minima por la cuantizacion W8A16. No se han publicado resultados de benchmarks estandar (como ImageNet zero-shot accuracy) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: los binarios QNN ocupan 932,0 MB (vision) y 450,3 MB (texto), aproximadamente 1,4 GB en total; se ejecutan en la NPU Hexagon, no en GPU.
- Hardware objetivo: Qualcomm QCS6490 DragonWing con Hexagon HTP v68 (modo `burst`). No se especifican otros SoC compatibles.
- No cabe en GPU consumer (RTX 4090, etc.) en este formato: los binarios QNN son especificos de la NPU Hexagon.
- Despliegue: onnxruntime con el proveedor onnxruntime-qnn; instalacion via `pip install onnxruntime onnxruntime-qnn numpy tokenizers pillow huggingface-hub`.
- Latencia y throughput medidos: 1389,02 ms por imagen (0,7 FPS) en el codificador de vision y 69,89 ms por consulta de texto (14,3 QPS) en QCS6490.
- No se dispone de datos de latencia en otros hardware ni de opciones de despliegue en vLLM, llama.cpp, Ollama o TGI (no aplicables a este formato).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto texto | Licencia | Formato | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/siglip-so400m-patch14-384-QC | no disponible (SO400M) | 64 tokens | Apache-2.0 | QNN (W8A16) | NPU Hexagon (QCS6490) |
| google/siglip-so400m-patch14-384 | no disponible (SO400M) | 64 tokens | Apache-2.0 | safetensors / PyTorch | GPU / CPU |
| CLIP ViT-L/14 (OpenAI) | ~428 M | 77 tokens | MIT (segun version) | safetensors / PyTorch | GPU / CPU |
| SigLIP base (google/siglip-base-patch16-384) | ~200 M | 64 tokens | Apache-2.0 | safetensors / PyTorch | GPU / CPU |

La ventaja diferencial de esta version es la ejecucion en NPU Hexagon con cuantizacion W8A16 y paridad coseno superior a 0,996, a costa de un contexto de texto limitado a 64 tokens y soporte exclusivo en ingles. El modelo original de Google ofrece mayor portabilidad (GPU/CPU) y el mismo contexto, mientras que CLIP ViT-L/14 ofrece 77 tokens de contexto pero no esta optimizado para NPU Qualcomm.

## Limitaciones y advertencias

- Solo soporta ingles: el codificador de texto no esta entrenado para otros idiomas, lo que limita su uso en entornos hispanohablantes sin traduccion previa.
- Contexto de texto muy limitado (64 tokens): no admite descripciones largas ni prompts complejos.
- Riesgo de sesgo heredado del dataset de entrenamiento original de SigLIP (no documentado en la informacion disponible).
- La cuantizacion W8A16 introduce una degradacion minima pero medible (paridad coseno 0,9966 en vision), que puede afectar a tareas de clasificacion fina.
- Dependencia de hardware Qualcomm Hexagon: no es portable a GPU o CPU sin reconvertir el modelo.
- Proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm; el soporte y mantenimiento dependen de Xylolabs.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda revisar el archivo NOTICE del repositorio.
- No es un modelo generativo: no produce texto ni respuestas conversacionales, solo embeddings y puntuaciones de similitud.
- No se dispone de informacion sobre el proceso de calibracion de la cuantizacion ni sobre posibles diferencias de precision en dominios especificos.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/siglip-so400m-patch14-384-QC
- Modelo base: https://huggingface.co/google/siglip-so400m-patch14-384
- Benchmarks detallados: https://huggingface.co/Xylolabs/siglip-so400m-patch14-384-QC/blob/main/BENCHMARKS.md
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Script de ejecucion: siglip-so400m-patch14-384-qc/run_siglip2_qc.py (incluido en el repositorio de Hugging Face)
