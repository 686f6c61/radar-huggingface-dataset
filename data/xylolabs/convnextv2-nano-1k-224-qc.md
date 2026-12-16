# Xylolabs/convnextv2-nano-1k-224-QC

## Resumen

`Xylolabs/convnextv2-nano-1k-224-QC` es una compilación cuantizada en binarios de contexto QNN del modelo `facebook/convnextv2-nano-1k-224`, una red convolucional ConvNeXt V2 de la familia "nano" entrenada para clasificación de imágenes en ImageNet-1K con entrada fija de 1x3x224x224. Lo publica Xylolabs como proyecto comunitario independiente, no afiliado a Qualcomm, y su objetivo es ejecutar la inferencia directamente sobre la NPU Hexagon (HTP v68) de los SoC Qualcomm mediante el backend `onnxruntime-qnn`.

La relevancia de esta ficha es práctica: no se trata de un modelo nuevo entrenado desde cero, sino de un artefacto de despliegue edge con precisión estática W8A16 (pesos a 8 bits, activaciones a 16 bits), pensado para visión por computador de baja latencia en dispositivos como el QCS6490 DragonWing. El autor reporta 51,69 FPS con una latencia mediana de 19,346 ms y una similitud coseno de 0,988940 frente al modelo FP32 de referencia, con un binario de 23,92 MB.

ConvNeXt V2 es una arquitectura puramente convolucional (no transformer) que incorpora capas convolucionales depthwise de 7x7, normalización LayerNorm y el mecanismo de autoencoder enmascarado Fully Convolutional Masked Autoencoder (FCMAE) introducido en el paper original de ConvNeXt V2. El tamaño "nano" lo sitúa en el rango de decenas de millones de parámetros, adecuado para inferencia en tiempo real en hardware embebido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt V2 (CNN pura con convoluciones depthwise 7x7, LayerNorm y FCMAE en entrenamiento) |
| Parametros totales | no disponible en la informacion proporcionada (variante "nano" de ConvNeXt V2) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija 1x3x224x224) |
| Tipos de cuantizacion | W8A16 estatico (pesos 8 bits, activaciones 16 bits), compilado como binario de contexto QNN para HTP v68 |
| Idiomas soportados | no disponible (modelo de clasificacion de imagenes, no linguistico) |
| Licencia | Apache-2.0 (heredada de facebook/convnextv2-nano-1k-224) |
| Formato de pesos | ONNX con contexto QNN (`*_w8a16_htpv68_ctx.onnx`), mas fichero de evaluacion `*_eval.npz` y script `run_edge_vision_qc.py` |

## Arquitectura y entrenamiento

ConvNeXt V2 es una red neuronal convolucional moderna que combina las convenciones de diseño de los transformers (parches grandes, LayerNorm, GELU, menos capas activadas) con convoluciones depthwise de kernel 7x7. El entrenamiento original de `facebook/convnextv2-nano-1k-224` emplea el esquema FCMAE (Fully Convolutional Masked Autoencoder) seguido de fine-tuning supervisado sobre ImageNet-1K; el número exacto de tokens o imágenes vistas y la composición completa del dataset no están disponibles en la información proporcionada.

Esta versión concreta no reentrena el modelo: toma los pesos de la variante `nano-1k-224` de Facebook y los cuantiza de forma estática a W8A16, compilando el grafo a un binario de contexto QNN que se ejecuta sobre el Hexagon Tensor Processor v68 en modo `burst`. La innovación destacable es el propio pipeline de compilación a QNN con cuantización W8A16 que preserva una similitud coseno de 0,988940 respecto a FP32, un valor alto para una red convolucional cuantizada a 8 bits en pesos.

## Capacidades

- Clasificación de imágenes de ImageNet-1K (1000 clases) con resolución fija 224x224 y lote de tamaño 1.
- Extracción de características visuales intermedias (útil como backbone para tareas downstream de visión).
- Inferencia en NPU Qualcomm Hexagon (HTP v68) mediante `onnxruntime-qnn`.
- Ejecución offline en dispositivos edge sin dependencia de GPU ni de servicios en la nube.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un clasificador de visión puro.
- No dispone de modo "thinking", visión generativa, audio ni generación de texto.

## Casos de uso

- Clasificación de imágenes en tiempo real en dispositivos edge con SoC Qualcomm: el modelo procesa frames 224x224 a ~51 FPS en QCS6490, lo que permite clasificar flujos de cámara en directo sin salir del dispositivo.
- Puerta de acceso o control de calidad industrial basado en cámara: se integra en el pipeline de captura del dispositivo y clasifica cada frame en menos de 20 ms, suficiente para decidir aceptar o rechazar una pieza en una línea de producción.
- Detección previa de contenido en aplicaciones móviles: al ejecutarse en la NPU Hexagon libera CPU y GPU, permitiendo filtrar o etiquetar imágenes en segundo plano con bajo consumo energético.
- Backbone congelado para fine-tuning ligero: al ser una ConvNeXt V2 nano con licencia Apache-2.0, se puede usar como extractor de características para clasificadores personalizados en dominios concretos (por ejemplo, flora o defectos de fabricación) entrenando solo la cabeza.
- Clasificación de imágenes en dispositivos IoT con presupuesto térmico estricto: el binario de 23,92 MB y la ejecución en NPU reducen el consumo frente a inferencia en CPU, adecuado para equipos alimentados por batería.
- Prototipado y validación de pipelines de despliegue QNN: el repositorio incluye un script `run_edge_vision_qc.py` con evaluación sobre `eval.npz`, útil para comparar latencias y precisión antes de integrar el modelo en una aplicación mayor.
- Indexado y etiquetado masivo en el borde de una red de cámaras: al soportar 51 FPS por dispositivo, una flota de nodos QCS6490 puede etiquetar miles de imágenes por minuto sin enviar datos a la nube.

## Benchmarks y rendimiento

El autor publica un único punto de medida:

| Hardware | Precision | Binario | Throughput | Latencia mediana | Coseno vs FP32 |
|---|---|---:|---:|---:|---:|
| QCS6490 DragonWing (Hexagon HTP v68, burst) | W8A16 | 23,92 MB | 51,69 FPS | 19,346 ms | 0,988940 |

No se han publicado resultados de benchmarks adicionales (top-1/top-5 en ImageNet, comparativas con FP32, etc.) en la información disponible. El autor remite a `BENCHMARKS.md` del repositorio para el desglose completo de precisión y detalles.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el binario de contexto ocupa 23,92 MB; el consumo real de memoria depende del runtime QNN y del búfer de entrada/salida, no disponible en la información proporcionada.
- GPU recomendadas: no aplica; el artefacto está compilado específicamente para NPU Hexagon HTP v68.
- SoC compatibles: Qualcomm QCS6490 DragonWing (verificado por el autor). Otros SoC con HTP v68 podrían ser compatibles, pero no hay datos publicados.
- ¿Cabe en GPU de consumo? No es su objetivo: no se ha compilado para CUDA, ROCm ni Metal. En CPU se podría ejecutar el ONNX subyacente si se dispusiera del grafo no compilado, pero no está incluido en este repositorio.
- Opciones de despliegue: `onnxruntime` + `onnxruntime-qnn` (backend QNN), con el script `run_edge_vision_qc.py` incluido. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de visión).
- Latencia y throughput: 19,346 ms de latencia mediana y 51,69 FPS en QCS6490 DragonWing en modo burst, según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Hardware objetivo | Rendimiento publicado |
|---|---|---|---|---|---|
| Xylolabs/convnextv2-nano-1k-224-QC | no disponible (variante nano) | 1x3x224x224 | Apache-2.0 | Hexagon HTP v68 | 51,69 FPS, 19,346 ms, coseno 0,988940 vs FP32 |
| facebook/convnextv2-nano-1k-224 | no disponible | 1x3x224x224 | Apache-2.0 | GPU/CPU generica | no disponible en esta ficha |
| Otras variantes ConvNeXt V2 (tiny, base) | mayores que nano | 1x3x224x224 | Apache-2.0 | GPU/CPU generica | no disponible en esta ficha |
| Clasificadores edge tipo MobileNetV3 / EfficientNet-Lite | no disponible | 224x224 | Apache-2.0 / otras | CPU/NPU movil | no disponible en esta ficha |

La comparativa se limita a señalar que este artefacto es una versión cuantizada y compilada para NPU de un modelo público de Facebook; no hay datos suficientes en la información proporcionada para comparar precisión top-1 frente a MobileNetV3, EfficientNet-Lite u otras alternativas edge.

## Limitaciones y advertencias

- Es un artefacto de despliegue, no un modelo nuevo: hereda los sesgos y limitaciones de `facebook/convnextv2-nano-1k-224` entrenado en ImageNet-1K, incluyendo sesgos de clase y de dominio propios de ese dataset.
- Riesgo de alucinación en sentido figurado: como clasificador, puede asignar una clase con alta confianza a imágenes fuera de distribución; no hay mecanismo de abstención.
- Entrada fija 1x3x224x224: no admite resoluciones variables ni lotes mayores sin recompilar el contexto QNN.
- Dependencia fuerte de hardware: el binario está compilado para HTP v68 en modo burst; en otros SoC Qualcomm o en GPU/CPU no funcionará tal cual.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se debe conservar el aviso de copyright y el fichero NOTICE del modelo original.
- Marcas registradas: Qualcomm, Dragonwing y Hexagon son marcas de Qualcomm Incorporated; el proyecto es comunitario y no está respaldado por Qualcomm.
- No hay información publicada sobre precisión top-1/top-5 tras la cuantización W8A16, solo la similitud coseno frente a FP32; conviene validar la precisión en el dominio de aplicación antes de producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un artefacto muy reciente y sin validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/convnextv2-nano-1k-224-QC
- Modelo original: https://huggingface.co/facebook/convnextv2-nano-1k-224/tree/5fd38629f575
- Repositorio de assets del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: `BENCHMARKS.md` dentro del repositorio de Hugging Face
- Aviso de licencia: `NOTICE` dentro del repositorio de Hugging Face
- Script de ejecución: `run_edge_vision_qc.py` dentro del repositorio de Hugging Face
