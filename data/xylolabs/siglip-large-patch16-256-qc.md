# Xylolabs/siglip-large-patch16-256-QC

## Resumen

`Xylolabs/siglip-large-patch16-256-QC` es una version cuantizada del modelo de vision-lenguaje SigLIP de Google (`google/siglip-large-patch16-256`, commit `d0da9f876e7d`), empaquetada como context binaries QNN para la NPU Hexagon de Qualcomm. El modelo original es un dual encoder entrenado con perdida sigmoidea que permite clasificacion de imagenes zero-shot emparejando embeddings de imagen y de texto. Esta variante conserva los dos encoders: uno de vision a resolucion 256x256 y otro de texto con 64 tokens de contexto.

La relevancia de esta ficha es que permite ejecutar SigLIP-large en hardware Qualcomm (por ejemplo, el SoC QCS6490 DragonWing con Hexagon HTP v68) sin GPU ni servidor, con cuantizacion W8A16 y una perdida de fidelidad muy pequena (coseno de 0.9982 en vision y 0.9997 en texto frente al modelo original). El repo pesa 0.8 GB y se distribuye en formato ONNX/QNN, no en safetensors ni GGUF.

Es un proyecto comunitario de Xylolabs, no afiliado ni respaldado por Qualcomm, con licencia Apache-2.0 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dual encoder SigLIP (ViT + encoder de texto) |
| Parametros totales | no disponible (repo de 0.8 GB en binarios cuantizados) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 64 tokens para el encoder de texto; vision a 256x256 |
| Tipos de cuantizacion | W8A16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX / QNN context binaries (onnxruntime-qnn) |

## Arquitectura y entrenamiento

El modelo base `google/siglip-large-patch16-256` es un dual encoder de tipo SigLIP: un Vision Transformer con patch de 16x16 a 256x256 y un encoder de texto transformer, ambos proyectados a un espacio comun y entrenados con una perdida sigmoidea (sigmoid loss) en lugar de softmax contrastivo. Esta variante no reentrena el modelo: toma los pesos del checkpoint `d0da9f876e7d` y los convierte a binarios QNN compilados para la NPU Hexagon, con cuantizacion W8A16.

Los dos componentes se empaquetan por separado: el encoder de vision ocupa 387.4 MB y el de texto 333.6 MB. Los detalles de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF) no estan disponibles en la informacion proporcionada.

## Capacidades

- Clasificacion de imagenes zero-shot mediante comparacion de embeddings imagen-texto.
- Generacion de embeddings de imagen (256x256) y de texto (hasta 64 tokens) para busqueda y recuperacion multimodal.
- Ejecucion en NPU Qualcomm Hexagon mediante onnxruntime-qnn, sin GPU dedicada.
- Soporte de idioma ingles unicamente en el encoder de texto.
- No dispone de generacion de texto autoregresiva, tool calling, capacidades de agente ni vision generativa: es un modelo de representacion, no un VLM generativo.

## Casos de uso

- Clasificacion de imagenes en el borde (edge): etiquetar fotos de camara en un dispositivo con SoC Qualcomm usando prompts de texto como clases; el encoder de vision a 256x256 tarda 228.40 ms (4.4 FPS) en QCS6490, adecuado para tareas de baja frecuencia.
- Busqueda visual en dispositivo: indexar embeddings de imagen y consultar con texto en ingles; el encoder de texto procesa 64 tokens en 49.98 ms (20.0 QPS), lo que permite consultas interactivas.
- Filtrado de contenido en camaras IoT: descartar o marcar imagenes por categoria zero-shot sin enviar datos a la nube, aprovechando la ejecucion local en Hexagon.
- Moderacion de imagenes en kioscos o terminales industriales: clasificar capturas contra un conjunto de etiquetas definidas por texto, con latencia por debajo de 250 ms por imagen.
- Organizacion automatica de bibliotecas fotograficas en dispositivos moviles: generar embeddings y agrupar por similitud semantica con consultas en ingles.
- Prototipado de pipelines multimodales en hardware Qualcomm: validar arquitecturas de retrieval imagen-texto antes de portar a produccion, usando el script `run_siglip2_qc.py` incluido en el repo.

## Benchmarks y rendimiento

Medido en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`):

| Componente | Hardware | Precision | Binario | Latencia / Velocidad | Paridad |
|---|---|---|---|---|---|
| Vision (256x256) | QCS6490 DragonWing | W8A16 | 387.4 MB | 228.40 ms (4.4 FPS) | cos 0.9982 |
| Texto (64 tokens) | QCS6490 DragonWing | W8A16 | 333.6 MB | 49.98 ms (20.0 QPS) | cos 0.9997 |

No se han publicado resultados de benchmarks estandar (ImageNet zero-shot, COCO retrieval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido tradicional; el modelo esta pensado para NPU Hexagon. Los binarios suman aproximadamente 721 MB (387.4 MB vision + 333.6 MB texto).
- GPU recomendadas: no aplica; el objetivo es la NPU Qualcomm Hexagon (HTP v68 en QCS6490 DragonWing).
- Cabe en consumer GPU: no esta optimizado para GPU; el formato QNN es especifico de Qualcomm.
- Opciones de despliegue: onnxruntime con el proveedor onnxruntime-qnn; el repo incluye `run_siglip2_qc.py` para inferencia.
- Latencia y throughput: 228.40 ms (4.4 FPS) para vision y 49.98 ms (20.0 QPS) para texto en QCS6490 en modo `burst`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/siglip-large-patch16-256-QC | no disponible (0.8 GB en binarios) | 64 tokens texto; 256x256 vision | ONNX / QNN | apache-2.0 | Hugging Face |
| google/siglip-large-patch16-256 | no disponible | 64 tokens texto; 256x256 vision | safetensors (modelo original) | apache-2.0 | Hugging Face |
| google/siglip-base-patch16-256 | no disponible | 64 tokens texto; 256x256 vision | safetensors | apache-2.0 | Hugging Face |

La diferencia clave frente al modelo base es el formato y el hardware objetivo: esta variante esta cuantizada a W8A16 y compilada para Hexagon, mientras que el original se ejecuta en GPU/CPU con safetensors. No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles en el encoder de texto; las etiquetas y consultas deben formularse en ese idioma.
- Ventana de texto limitada a 64 tokens, insuficiente para descripciones largas o prompts complejos.
- No es un modelo generativo: no produce texto ni responde preguntas; solo genera embeddings y puntuaciones de similitud.
- La cuantizacion W8A16 introduce una pequena perdida de fidelidad (coseno 0.9982 en vision, 0.9997 en texto) que puede afectar a tareas de clasificacion fina.
- Dependencia de hardware Qualcomm Hexagon: no se ejecuta en GPU NVIDIA/AMD ni en CPU convencional sin el runtime QNN.
- Riesgo de sesgo heredado del dataset de entrenamiento del modelo base; no se documenta en la informacion disponible.
- Proyecto comunitario no afiliado a Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon son propiedad de Qualcomm Incorporated.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar el archivo NOTICE del repo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/siglip-large-patch16-256-QC
- Modelo base: https://huggingface.co/google/siglip-large-patch16-256/tree/d0da9f876e7d
- Benchmarks: https://huggingface.co/Xylolabs/siglip-large-patch16-256-QC/blob/main/BENCHMARKS.md
- Repositorio de assets: https://github.com/XylolabsInc/tensix-bfp-gptq
