# qualcomm/SigLIP2

## Resumen

SigLIP2 es un modelo vision-lenguaje desarrollado originalmente por Google que calcula puntuaciones de similitud coseno entre imagenes y textos. Esta ficha describe la version publicada por Qualcomm en su repositorio `qualcomm/SigLIP2`, un artefacto derivado del checkpoint `google/siglip2-base-patch16-224` y optimizado para ejecutarse en dispositivos con aceleradores Qualcomm (Snapdragon y Dragonwing). El modelo no se distribuye como pesos PyTorch entrenables, sino como exportaciones compiladas (ONNX, QNN_DLC y TFLITE) listas para desplegar en NPU.

La relevancia de esta publicacion es de despliegue, no de investigacion: permite ejecutar clasificacion zero-shot de imagenes, busqueda imagen-texto y moderacion de contenido en movil, PC con Snapdragon o hardware embebido, con latencias del orden de 2 a 12 ms por imagen en el codificador visual. El checkpoint base emplea una arquitectura transformer de tipo ViT con parches de 16x16 y resolucion de entrada de 224x224, y se distribuye bajo licencia Apache 2.0.

Conviene subrayar que el repositorio no aporta datos de rendimiento en tareas de clasificacion (accuracy, recall), solo metricas de inferencia por chipset. Para evaluar calidad zero-shot debe consultarse el modelo original de Google y el paper asociado (arXiv:2502.14786).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer vision-lenguaje (ViT con parches 16x16 para el codificador de imagen; codificador de texto emparejado) |
| Parametros totales | no disponible (el checkpoint base es `siglip2-base`, tamano "base"; el numero exacto no se indica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 64 tokens para la secuencia de texto; imagen de entrada 224x224 |
| Tipos de cuantizacion | float y w8a16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | no disponible (modelo multimodal imagen-texto; la model card no declara lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX, QNN_DLC (Qualcomm AI Engine Direct), TFLITE; no se publican safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base SigLIP2 sigue la familia SigLIP: un codificador de imagen tipo Vision Transformer con parches de 16x16 sobre entradas de 224x224 y un codificador de texto independiente, entrenados con una funcion de perdida sigmoidea sobre pares imagen-texto en lugar del contraste softmax usado en CLIP. Esa perdida sigmoidea permite entrenar con lotes mas grandes y mejora la calidad en clasificacion zero-shot. La variante publicada por Qualcomm mantiene esa topologia y solo cambia el formato de exportacion.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones adicionales del checkpoint base. La model card de Qualcomm unicamente documenta el proceso de compilacion y perfilado mediante Qualcomm AI Hub Workbench (QAIRT 2.51, ONNX Runtime 1.30.0) y el tamano de cada submodelo: codificador de imagen de 352 MB en float y 92,8 MB en w8a16; codificador de texto de 1,05 GB en float y 461 MB en w8a16.

## Capacidades

- Clasificacion de imagenes zero-shot mediante comparacion de similitud coseno entre la imagen y un conjunto de prompts textuales.
- Busqueda y recuperacion imagen-texto sin fine-tuning especifico de la tarea.
- Moderacion de contenido y filtrado semantico de imagenes por descripcion textual.
- Extraccion de embeddings de imagen y de texto para indexacion y similitud vectorial.
- Ejecucion en NPU de Qualcomm con precision float o w8a16, con latencias de milisegundos.
- Soporte de exportacion a medida (pesos fine-tuneados, formas de entrada personalizadas, dispositivo y runtime objetivo) mediante la libreria `ai-hub-models`.
- No se documenta soporte de tool calling, razonamiento multi-paso, agentes, audio ni modo thinking; no es un modelo generativo de texto.

## Casos de uso

- Clasificacion zero-shot en aplicaciones moviles: etiquetar fotos del carrete en el propio dispositivo usando el codificador de imagen en la NPU (3-12 ms por imagen segun chipset), sin enviar datos a la nube.
- Moderacion de contenido en subida de imagenes: comparar cada imagen contra un conjunto de descripciones prohibidas y bloquear por umbral de similitud antes de almacenarla, aprovechando la latencia inferior a 15 ms.
- Busqueda visual en galerias locales: indexar embeddings de imagen y consultar por texto en lenguaje natural, con el codificador de texto ejecutandose en el dispositivo (secuencia de 64 tokens, suficiente para consultas cortas).
- Filtrado inteligente en camara o apps de edicion: detectar en tiempo real si la escena contiene categorias concretas (documentos, alimentos, personas) y activar modos de captura automaticos.
- Etiquetado asistido en pipelines de datos: preetiquetar grandes lotes de imagenes en hardware Qualcomm de bajo consumo antes de la revision humana, reduciendo coste frente a inferencia en GPU en la nube.
- Despliegue en dispositivos embebidos y IoT (Dragonwing QCS6490, IQ-8275, IQ-9075): clasificacion en camaras inteligentes o equipos industriales con presupuesto de memoria reducido gracias a los 92,8 MB del codificador visual en w8a16.
- Prototipado de sistemas de recomendacion visual: generar embeddings de producto y de descripcion textual para similitud en catalogos de comercio electronico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (ImageNet zero-shot, retrieval, etc.) en la informacion disponible. La model card solo incluye metricas de inferencia del codificador de imagen. Muestra representativa:

| Chipset | Runtime | Precision | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad |
|---|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 Mobile | ONNX | float | 2,796 | 0-165 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | float | 3,317 | 0-166 | NPU |
| Snapdragon X2 Elite | ONNX | float | 3,524 | 2-2 | NPU |
| Snapdragon 8 Gen 3 Mobile | ONNX | float | 5,805 | 0-302 | NPU |
| Snapdragon X Elite | ONNX | float | 8,616 | 181-181 | NPU |
| Snapdragon 8 Gen 1 Mobile | ONNX | float | 12,829 | 1-297 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | w8a16 | 2,107 | 0-193 | NPU |
| Snapdragon 8 Elite For Galaxy Mobile | ONNX | w8a16 | 2,826 | 0-192 | NPU |
| Snapdragon X Elite | ONNX | w8a16 | 5,544 | 90-90 | NPU |
| Snapdragon 8 Gen 3 Mobile | ONNX | w8a16 | 3,672 | 0-295 | NPU |
| Snapdragon 8 Gen 1 Mobile | ONNX | w8a16 | 7,074 | 2-288 | NPU |
| Dragonwing QCS6490 | ONNX | w8a16 | 18,506 | 3-6 | NPU |

## Requisitos de hardware

- VRAM: no aplica en el sentido de GPU de escritorio; el modelo esta pensado para memoria unificada de SoC. En float, el codificador de imagen ocupa 352 MB y el de texto 1,05 GB; en w8a16, 92,8 MB y 461 MB respectivamente.
- GPU recomendadas: no se documentan GPU de NVIDIA o AMD; el objetivo son NPU Hexagon de Snapdragon (8 Gen 1, 8 Gen 3, 8 Elite, 8 Elite Gen 5, 8 Elite Gen 6, X Elite, X2 Elite) y SoC Dragonwing (QCS6490, QCS8550, QCS8450, IQ-8275, IQ-9075, IQ-X7181, Q-8750).
- Cabe en hardware de consumo: si, en moviles y portatiles con Snapdragon; no se proporcionan datos para GPU consumer tipo RTX 4090.
- Opciones de despliegue: ONNX Runtime (1.30.0) sobre QAIRT 2.51, QNN_DLC con Qualcomm AI Engine Direct, y TFLITE; la compilacion y el perfilado se realizan con Qualcomm AI Hub Workbench y la libreria `ai-hub-models` v0.68.0.
- Latencia y throughput: 2,1-18,5 ms por imagen en el codificador visual segun chipset y precision; no se aportan cifras de throughput del codificador de texto ni de pipelines completos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| qualcomm/SigLIP2 (esta ficha) | base (no disponible el numero exacto) | texto 64 tokens; imagen 224x224 | Apache 2.0 | ONNX, QNN_DLC, TFLITE optimizados para NPU Qualcomm | Solo inferencia preexportada; sin pesos PyTorch |
| google/siglip2-base-patch16-224 | base | texto 64 tokens; imagen 224x224 | Apache 2.0 | Pesos originales en Hugging Face (formato PyTorch) | Checkpoint de referencia del que deriva esta version |
| CLIP (variantes base de OpenAI) | base | texto 77 tokens; imagen 224x224 | MIT (variantes abiertas) | Pesos PyTorch, ONNX | Usa perdida softmax; habitualmente peor en zero-shot que SigLIP |
| SigLIP (primera generacion) | base / large | texto 64 tokens; imagen 224x224 | Apache 2.0 | Pesos PyTorch, ONNX | Predecesor; SigLIP2 introduce mejoras en la perdida y el entrenamiento |

Los datos de rendimiento comparado entre estas alternativas no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio contiene artefactos de inferencia compilados, no pesos entrenables; no es posible reentrenar ni hacer fine-tuning directamente sobre estos ficheros.
- Dependencia de hardware Qualcomm: los formatos QNN_DLC estan atados a QAIRT 2.51 y a la NPU Hexagon; el uso en otras plataformas requiere las exportaciones ONNX o TFLITE.
- La secuencia de texto esta limitada a 64 tokens, lo que restringe prompts largos o descripciones muy detalladas en clasificacion zero-shot.
- No se documentan sesgos conocidos ni tasas de alucinacion; al ser un modelo de similitud y no generativo, el riesgo se traslada a falsos positivos o negativos en clasificacion y moderacion.
- No se declara lista de idiomas soportados; el rendimiento multilingue en los prompts de texto no esta verificado en esta publicacion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base subyacente y las herramientas de Qualcomm (QAIRT, AI Hub Workbench) pueden tener terminos propios que deben revisarse por separado.
- Las metricas de latencia corresponden solo al codificador de imagen; el coste del codificador de texto y del pipeline de comparacion no se cuantifica.
- No se proporcionan resultados de calidad (accuracy, recall, mAP) que permitan validar el modelo para produccion sin una evaluacion propia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/qualcomm/SigLIP2
- Modelo base en Hugging Face: https://huggingface.co/google/siglip2-base-patch16-224
- Paper de SigLIP2 (arXiv): https://arxiv.org/abs/2502.14786
- Pagina del modelo en Qualcomm AI Hub: https://aihub.qualcomm.com/models/siglip2
- Libreria ai-hub-models (GitHub): https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/siglip2
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Web de Qualcomm: https://www.qualcomm.com/
