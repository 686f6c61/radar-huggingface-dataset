# Xylolabs/siglip-base-patch16-224-QC

## Resumen

siglip-base-patch16-224-QC es una versión cuantizada del modelo SigLIP base de Google (parche de 16x16 píxeles, resolución de entrada de 224x224), distribuida por Xylolabs como binarios de contexto QNN para la NPU Hexagon de Qualcomm. El modelo conserva la tarea original de clasificación de imágenes zero-shot mediante emparejamiento imagen-texto con similitud coseno, pero empaquetada en formato ONNX Runtime con el proveedor de ejecución onnxruntime-qnn.

La versión cuantizada incluye dos componentes: un codificador visual para entradas de 224x224 y un codificador de texto con ventana de 64 tokens, ambos en precisión W8A16 (pesos de 8 bits, activaciones de 16 bits). El repositorio ocupa 0,3 GB y está pensado para despliegue en hardware Qualcomm, no para GPU convencional.

Su relevancia radica en que permite ejecutar SigLIP en dispositivos con NPU Hexagon (por ejemplo, la plataforma QCS6490 DragonWing) con latencias de decenas de milisegundos, lo que habilita clasificación zero-shot en el borde sin depender de la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SigLIP (vision transformer + text encoder), cuantizado a QNN para Hexagon NPU |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 64 tokens de texto (codificador de texto) |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX / QNN context binaries (onnxruntime-qnn) |

## Arquitectura y entrenamiento

El modelo base google/siglip-base-patch16-224 es un modelo de visión-lenguaje con arquitectura SigLIP: un codificador visual tipo ViT con parches de 16x16 sobre imágenes de 224x224 y un codificador de texto, entrenados conjuntamente con una función de pérdida sigmoidea sobre pares imagen-texto. La versión QC no reentrena el modelo; aplica cuantización W8A16 y compila los grafos a binarios de contexto QNN para la NPU Hexagon.

Los binarios publicados son dos: el codificador visual (153,1 MB) y el codificador de texto para 64 tokens (97,1 MB). No se dispone de información sobre el dataset de entrenamiento original ni sobre detalles de calibración de la cuantización en la información proporcionada.

## Capacidades

- Clasificación de imágenes zero-shot mediante etiquetas de texto arbitrarias.
- Emparejamiento imagen-texto por similitud coseno (recuperación y ranking).
- Codificación visual de imágenes a 224x224 píxeles.
- Codificación de texto en inglés hasta 64 tokens.
- Ejecución en NPU Qualcomm Hexagon mediante onnxruntime-qnn.
- No soporta tool calling, agentes ni razonamiento multi-paso (no es un modelo generativo de lenguaje).
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Clasificación zero-shot en dispositivos de borde: el modelo puede etiquetar imágenes con categorías definidas en tiempo de inferencia (sin reentrenamiento) ejecutándose en la NPU Hexagon a 12,7 FPS en QCS6490, adecuado para cámaras industriales o IoT.
- Filtrado y moderación de contenido visual: comparar imágenes contra descripciones textuales de contenido no permitido en pipelines locales, evitando enviar imágenes a la nube.
- Búsqueda visual por texto en catálogos: indexar imágenes con el codificador visual y consultar con el codificador de texto (hasta 64 tokens) para recuperación semántica en aplicaciones de inventario o comercio electrónico.
- Automatización de etiquetado en robótica y drones: clasificación rápida de escenas o objetos en plataformas con SoC Qualcomm, donde la latencia de 78,59 ms por imagen es suficiente para bucles de percepción.
- Verificación de calidad en líneas de producción: comparar la imagen capturada con descripciones de defectos o productos esperados, con inferencia local y sin conexión.
- Prototipado de sistemas de visión en hardware Qualcomm: validar pipelines de clasificación zero-shot antes de portar a modelos más grandes o a producción, aprovechando la paridad coseno de 0,9951 (visión) y 0,9974 (texto) respecto al modelo original.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo burst):

| Componente | Hardware | Precision | Binario | Latencia / velocidad | Paridad |
|---|---|---|---:|---|---:|
| Vision (224x224) | QCS6490 DragonWing | W8A16 | 153,1 MB | 78,59 ms (12,7 FPS) | cos 0,9951 |
| Texto (64 tokens) | QCS6490 DragonWing | W8A16 | 97,1 MB | 18,17 ms (55,0 QPS) | cos 0,9974 |

No se han publicado resultados de benchmarks estándar (ImageNet zero-shot, COCO, etc.) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Qualcomm Hexagon (probado en QCS6490 DragonWing, HTP v68).
- VRAM/RAM estimada: no disponible; el repositorio ocupa 0,3 GB y los binarios son 153,1 MB (visión) y 97,1 MB (texto).
- GPU recomendadas: no aplica; el modelo está compilado para QNN/Hexagon, no para CUDA.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: onnxruntime con onnxruntime-qnn; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 78,59 ms por imagen (12,7 FPS) en visión y 18,17 ms por consulta de 64 tokens (55,0 QPS) en texto, sobre QCS6490.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto texto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| siglip-base-patch16-224-QC | no disponible | 64 tokens | ONNX/QNN | apache-2.0 | Hugging Face (Xylolabs) |
| google/siglip-base-patch16-224 | no disponible | 64 tokens | safetensors (PyTorch) | apache-2.0 | Hugging Face (Google) |
| CLIP ViT-B/32 | no disponible | 77 tokens | PyTorch/ONNX | MIT (según versión) | Hugging Face (OpenAI) |

La diferencia principal frente al modelo base es el formato de despliegue (QNN para Hexagon frente a PyTorch) y la cuantización W8A16, con una pérdida de paridad coseno mínima (0,9951 en visión). Frente a CLIP, SigLIP emplea pérdida sigmoidea en lugar de softmax contrastivo y ventana de texto más corta (64 tokens).

## Limitaciones y advertencias

- Ventana de texto muy corta (64 tokens): las etiquetas o descripciones largas se truncan.
- Solo inglés: no hay soporte multilingüe.
- Modelo de clasificación/embeddings, no generativo: no sirve para chat, razonamiento ni generación de texto.
- Riesgo de alucinación en el sentido de falsos positivos en clasificación zero-shot cuando las etiquetas son ambiguas o muy similares entre sí.
- Sesgos heredados del modelo base google/siglip-base-patch16-224, no documentados en la información disponible.
- Restricción de hardware: los binarios QNN están compilados para Hexagon HTP v68; no son portables a GPU NVIDIA/AMD ni a CPU sin reconversión.
- Licencia Apache-2.0 permite uso comercial, pero se debe respetar el NOTICE del repositorio.
- Proyecto comunitario independiente: no está afiliado ni respaldado por Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- No se han publicado detalles de calibración de la cuantización ni de degradación en dominios distintos al evaluado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/siglip-base-patch16-224-QC
- Modelo base: https://huggingface.co/google/siglip-base-patch16-224
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/Xylolabs/siglip-base-patch16-224-QC/blob/main/BENCHMARKS.md
- NOTICE (referenciado en la model card): https://huggingface.co/Xylolabs/siglip-base-patch16-224-QC/blob/main/NOTICE
