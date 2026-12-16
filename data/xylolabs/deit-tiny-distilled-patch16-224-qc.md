# Xylolabs/deit-tiny-distilled-patch16-224-QC

## Resumen

`Xylolabs/deit-tiny-distilled-patch16-224-QC` es una compilación cuantizada en binarios de contexto QNN del modelo `facebook/deit-tiny-distilled-patch16-224`, un Vision Transformer destilado (Data-efficient image Transformer, DeiT) de 5,7 millones de parámetros para clasificación de imágenes en ImageNet-1K con entrada fija de 1x3x224x224 píxeles. El autor, Xylolabs, distribuye el modelo como artefacto ONNX empaquetado para la NPU Hexagon de Qualcomm (QNN EP de ONNX Runtime), en una build estática W8A16 (pesos de 8 bits, activaciones de 16 bits).

La relevancia práctica reside en que permite ejecutar un clasificador ViT en hardware de borde con aceleración NPU, sin necesidad de convertir ni compilar el grafo en el dispositivo destino. Según la model card, en un QCS6490 DragonWing (Hexagon HTP v68, modo `burst`) el binario de 13,86 MB alcanza 77,94 FPS con una latencia mediana de 12,830 ms y una similitud coseno de 0,997496 frente al modelo FP32.

El repo es una comunidad independiente, no afiliada a Qualcomm, y hereda la licencia Apache-2.0 del modelo base de Facebook.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (DeiT-tiny, patch 16, destilado por un teacher CNN) |
| Parametros totales | 5,7 M (modelo base `facebook/deit-tiny-distilled-patch16-224`; no se detalla en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada de imagen fija 1x3x224x224 |
| Tipos de cuantizacion | W8A16 estático (pesos INT8, activaciones FP16) |
| Idiomas soportados | no aplica (clasificación de imágenes; etiquetas de ImageNet-1K en inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (binario de contexto QNN para Hexagon HTP v68) |

## Arquitectura y entrenamiento

El modelo base es un DeiT-tiny: un transformer de visión con 12 capas, dimensión de embedding 192, 3 cabezas de atención y tamaño de parche 16x16, que procesa imágenes de 224x224 píxeles y produce 1.000 clases de ImageNet-1K. La variante "distilled" se entrenó con destilación por conocimiento desde un teacher convolucional, lo que permite obtener precisión competitiva sin pretraining masivo ni datasets externos de gran escala.

El artefacto distribuido aquí no es el checkpoint original, sino el resultado de compilar el grafo para la NPU Hexagon mediante el backend QNN de ONNX Runtime, con cuantización estática W8A16. La model card no detalla el dataset de calibración, el número de tokens de entrenamiento ni el proceso de compilación (versión de QNN SDK, opciones de HTP). El binario de contexto ocupa 13,86 MB.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet-1K.
- Inferencia de entrada fija: 1x3x224x224 (RGB normalizado según el preprocesado estándar de DeiT).
- Aceleración en NPU Qualcomm Hexagon (HTP v68 en la configuración medida).
- Ejecución vía ONNX Runtime con el execution provider `onnxruntime-qnn`.
- Sin capacidades de generación de texto, razonamiento, código, visión abierta (VQA) ni tool calling: es un clasificador cerrado.
- No soporta prompts, agentes ni conversación multi-turno.

## Casos de uso

- Clasificación de imágenes en dispositivos de borde con NPU Qualcomm: el binario W8A16 está compilado para Hexagon HTP v68 y se ejecuta a 77,94 FPS en QCS6490, lo que permite clasificar flujos de vídeo en tiempo real sin GPU dedicada.
- Control de calidad industrial en línea de producción: con 12,830 ms de latencia mediana, el modelo puede inspeccionar piezas a velocidades de decenas de unidades por segundo en hardware embebido.
- Moderación o etiquetado automático de imágenes en cámaras IP: el clasificador de 1.000 clases sirve como filtro previo para detectar categorías de interés antes de enviar la imagen a un modelo mayor en la nube.
- Clasificación offline en dispositivos sin conectividad: al ser un modelo de 13,86 MB, cabe en memoria y almacenamiento de SoCs de bajo consumo y funciona sin red.
- Prototipado de pipelines de visión en Android/Linux embebido con ONNX Runtime: el script `run_edge_vision_qc.py` incluido permite validar precisión y throughput con un dataset NPZ de evaluación.
- Benchmarking de aceleradores NPU: el modelo sirve como referencia ligera para comparar configuraciones de QNN (modo `burst`, versiones de HTP, cuantizaciones) con una métrica objetiva de similitud coseno frente a FP32.
- Filtrado previo en sistemas de videovigilancia o domótica: clasificar escenas o presencia de objetos concretos antes de activar modelos de detección más costosos.

## Benchmarks y rendimiento

| Hardware | Precision | Binary | Throughput | Median latency | Cosine vs FP32 |
| --- | --- | ---: | ---: | ---: | ---: |
| QCS6490 DragonWing | W8A16 | 13.86 MB | 77.94 FPS | 12.830 ms | 0.997496 |

Medido en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, entrada 1x3x224x224). No se publican en la model card resultados de precisión Top-1/Top-5 en ImageNet-1K ni comparativas con el checkpoint FP32 original más allá de la similitud coseno indicada. El autor remite a `BENCHMARKS.md` para el desglose completo de precisión, no incluido en la información disponible.

## Requisitos de hardware

- NPU Qualcomm Hexagon HTP v68 (la build está compilada específicamente para esta arquitectura; no es portable a otros HTP sin recompilación).
- Dispositivo de referencia: QCS6490 DragonWing.
- Tamaño del binario de contexto: 13,86 MB, apto para SoCs con poca memoria.
- No requiere GPU dedicada; la inferencia se ejecuta en la NPU Hexagon.
- Despliegue mediante `onnxruntime` + `onnxruntime-qnn` (Python), con el script `run_edge_vision_qc.py` incluido en el repo.
- No se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de imagen).
- Throughput y latencia medidos: 77,94 FPS y 12,830 ms de mediana en el hardware de referencia.
- No se dispone de datos de VRAM ni de consumo energético en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| `Xylolabs/deit-tiny-distilled-patch16-224-QC` | 5,7 M (base) | 1x3x224x224 | Apache-2.0 | ONNX QNN (Hexagon HTP v68) | W8A16, 77,94 FPS en QCS6490 |
| `facebook/deit-tiny-distilled-patch16-224` | 5,7 M | 1x3x224x224 | Apache-2.0 | PyTorch / safetensors | Modelo base FP32 sin compilar para NPU |
| `facebook/deit-small-distilled-patch16-224` | 22 M | 1x3x224x224 | Apache-2.0 | PyTorch / safetensors | Mayor precisión, mayor coste de cómputo |
| `google/vit-base-patch16-224` | 86 M | 1x3x224x224 | Apache-2.0 | PyTorch / safetensors | Referencia ViT clásica, sin destilación ni build NPU |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El binario está compilado para Hexagon HTP v68; no funcionará en otras generaciones de HTP ni en GPUs o CPUs sin recompilación del grafo.
- La cuantización W8A16 introduce una desviación respecto al FP32 (coseno 0,997496 en el test medido); no se detalla el impacto en Top-1/Top-5.
- Es un clasificador cerrado de 1.000 clases de ImageNet; no genera texto ni responde preguntas sobre la imagen.
- No se especifica el dataset de calibración de la cuantización, por lo que el sesgo hacia las clases de ImageNet-1K puede amplificarse en dominios fuera de distribución.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto reciente y sin validación comunitaria.
- Proyecto comunitario independiente, no afiliado ni respaldado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- Licencia Apache-2.0 heredada del modelo base; se recomienda revisar el archivo `NOTICE` del repo para obligaciones de atribución.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/deit-tiny-distilled-patch16-224-QC
- Modelo base: https://huggingface.co/facebook/deit-tiny-distilled-patch16-224/tree/488ad407f8f6
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de benchmarks del autor: `BENCHMARKS.md` (en el repo de Hugging Face)
- Script de inferencia: `run_edge_vision_qc.py` (incluido en el repo de Hugging Face)
- ONNX Runtime QNN EP: https://onnxruntime.ai/docs/execution-providers/QNN-ExecutionProvider.html
