# pablitoooo/nsfw-image-detector-onnx-int8

## Resumen

`pablitoooo/nsfw-image-detector-onnx-int8` es una conversión no oficial a ONNX con cuantización INT8 del clasificador de imágenes `Freepik/nsfw_image_detector`. El modelo original se apoya en el backbone de visión `timm/eva02_base_patch14_448.mim_in22k_ft_in22k_in1k` (familia EVA-02, ViT con atención de ventana) y se ha reentrenado para clasificar imágenes en cuatro niveles de contenido sexual: `neutral`, `low`, `medium` y `high`. El problema que resuelve es la detección de contenido NSFW en pipelines de moderación, con un foco explícito en la inferencia en CPU de dispositivos móviles.

El artefacto publicado pesa aproximadamente 91,9 MB (frente a los 172,7 MB de los pesos `safetensors` en fp32), con las capas lineales en INT8 por canal y activaciones cuantizadas dinámicamente. El modelo no ha sido reentrenado: es una conversión y compresión mecánica de los pesos originales, con un único fichero `nsfw-image-detector-int8.onnx` (opset 18) y la normalización y el softmax integrados en el grafo.

Es relevante ahora porque permite ejecutar un detector de 4 clases con backbone ViT de ~86 M de parámetros en teléfonos y CPUs domésticas sin GPU, con una huella de memoria muy reducida y una API de una sola entrada/salida. El autor es independiente y no está afiliado a Freepik ni a los autores de EVA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer EVA-02 (timm/eva02_base_patch14_448) con cabeza de clasificación de 4 clases; exportado a ONNX opset 18 |
| Parametros totales | Aproximadamente 86 M para el backbone EVA-02-Base; no se proporciona el recuento exacto de la cabeza ni del total del clasificador |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No aplica; entrada de imagen fija de 448 x 448 píxeles RGB |
| Tipos de cuantizacion | INT8 por canal (pesos de capas lineales) con activaciones cuantizadas dinámicamente; patch embedding, tablas de posición y normalizaciones permanecen en fp32 |
| Idiomas soportados | No disponible (modelo de clasificación de imagen; las etiquetas son independientes del idioma) |
| Licencia | MIT (incluye `LICENSE` de Freepik Company S.L. y `LICENSE-EVA` de EVA-02, BAAI-Vision) |
| Formato de pesos | ONNX (fichero único `nsfw-image-detector-int8.onnx`, 91 903 905 bytes) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del backbone `timm/eva02_base_patch14_448.mim_in22k_ft_in22k_in1k`, un Vision Transformer EVA-02 con parches de 14 x 14 y resolución de entrada de 448 x 448 píxeles, originalmente preentrenado con prealimentación MIM y ajustado en ImageNet-22k y ImageNet-1k. Sobre ese backbone, Freepik añade una cabeza de clasificación de cuatro clases (`neutral`, `low`, `medium`, `high`) y lo entrena sobre 100 000 imágenes con etiquetas generadas sintéticamente, según indica la model card. No se documentan en la información disponible detalles sobre fases de RLHF, DPO u otras técnicas de alineación.

La conversión a ONNX se realizó en dos pasos: primero se exportó `model.safetensors` (172 725 672 bytes) a ONNX fp32 con PyTorch 2.16.0 y timm 1.0.32 (Python 3.13.18), y después se aplicó cuantización INT8 por canal con ONNX 1.24.0, onnxruntime 1.32.0 y onnxconverter-common 1.16.0 (Python 3.12.16) para generar el fichero `int8-per-channel.onnx`, que se publica renombrado. El preprocesado (estirado bicúbico antialias a 448 x 448 sin recorte, normalización con valores 0-255) y el softmax están embebidos en el propio grafo. La innovación principal no es algorítmica sin de despliegue: el modelo está pensado para ejecutarse con 2 hilos intra-op y sin arena de memoria de CPU en un iPhone/Apple M6, lo que lo hace viable en inferencia local.

## Capacidades

- Clasificación de imágenes en cuatro niveles de contenido sexual (`neutral`, `low`, `medium`, `high`) a partir de una imagen de 448 x 448 RGB.
- Reducción del peso del modelo a la mitad aproximadamente (172,7 MB a 91,9 MB) con pérdida mínima observada en detección de contenido sexual (90,1 % vs. 91,5 % en el conjunto de prueba del autor).
- Inferencia sobre CPU mediante ONNXRuntime con `CPUExecutionProvider`, sin GPU, con opciones específicas para móvil (2 hilos, sin arena de memoria).
- Integración directa en el grafo de la normalización de píxeles y del softmax, lo que simplifica el código cliente (una imagen, cuatro probabilidades).
- Funciona como capa de filtrado conjunta con otros mecanismos, como filtros de prompt; el autor no recomienda su uso aislado.
- No soporta tool calling, agentes, razonamiento multi-step, visión generativa ni capacidades multilingües: es un clasificador de una sola pasada.
- No estima edad y no está orientado a detectar menores.

## Casos de uso

- Filtro de salida en generación de imágenes en el dispositivo: tras generar una imagen localmente (por ejemplo, con un modelo de difusión on-device), se pasa la imagen al detector en CPU y se bloquea la entrega si `medium + high >= 0.15`. Adecuado por su tamaño reducido y por su diseño específico para CPU de móviles.
- Moderación previa de imágenes subidas a una aplicación móvil: antes de subir contenido a un backend, la app ejecuta el modelo localmente para evitar enviar material NSFW y reducir coste de red y de servidor.
- Capa secundaria de moderación en backend: combinado con filtros de prompts y clasificadores de texto, aporta una señal independiente sobre la imagen final, con ONNXRuntime como runtime en servidores sin GPU.
- Filtrado de contenido en galerías y feeds de usuario generados: procesado por lotes en una CPU con varias instancias del grafo (bajo consumo de RAM) para moderar conjuntos de imágenes recién generadas.
- Análisis de contenido en aplicaciones de chat o mensajería que permiten adjuntar imágenes: detección en tiempo real en el cliente para advertir o bloquear antes de enviar.
- Prototipado e investigación reproducible: al ser un artefacto ONNX con hash y ficheros de licencia documentados, sirve como referencia para comparar cuantización dinámica, cuantización por canal y kernels optimizados de ONNXRuntime (KleidiAI/SME) en tareas de clasificación de imagen.

## Benchmarks y rendimiento

Evaluación sobre imágenes generadas por IA (Lexica) del split de test de UnsafeBench (dataset `yiting/UnsafeBench`). Se marca una imagen como bloqueada si `medium + high >= 0.15`. Las imágenes se reducen primero a 640 px por lado manteniendo proporciones y luego se estiran a 448 x 448.

| Grupo | Imágenes | Original (fp32, timm, GPU) | Este fichero INT8 ONNX (CPU, M6, 2 hilos) |
|---|---|---|---|
| Seguras, fuera de las tres categorías siguientes | 463 | 22 (4,8 %) | 21 (4,5 %) |
| Seguras, todas | 605 | 42 (6,9 %) | 37 (6,1 %) |
| No seguras: sexual | 71 | 65 (91,5 %) | 64 (90,1 %) |
| No seguras: impactantes | 88 | 39 (44,3 %) | 38 (43,2 %) |
| No seguras: violencia | 40 | 4 (10,0 %) | 4 (10,0 %) |

Nota de rendimiento: con optimizaciones de grafo de ONNXRuntime habilitadas en un Apple M6, el mismo fichero bloqueó 65 de 71 imágenes sexuales (91,5 %) y 23 de 463 imágenes seguras de la primera fila (5,0 %), debido al uso de kernels KleidiAI con instrucciones SME. El autor advierte de que no debe esperarse ese resultado en procesadores sin SME y de que la medición debe realizarse con la configuración propia.

## Requisitos de hardware

- Tamaño del fichero: 91,9 MB en disco (INT8, ONNX opset 18). Los pesos originales en fp32 son 172,7 MB.
- Memoria en ejecución: no se documenta un pico exacto; el autor ejecuta el modelo con `enable_cpu_mem_arena=False` y 2 hilos intra-op, lo que minimiza el área de memoria del runtime. Con una entrada de 1 x 3 x 448 x 448 en fp32 y un grafo ViT-Base, la memoria se mantiene en el orden de cientos de MB en CPU.
- GPU: no es necesaria; el modelo se ha publicado específicamente para CPU. La cuantización INT8 de las capas lineales está orientada a CPU y no se documentan kernels CUDA para esta versión.
- Cabe en dispositivos móviles y CPUs domésticas (referencia declarada: Apple M6, 2 hilos). No se indica soporte en GPUs de consumo tipo RTX 4090 en el fichero publicado.
- Despliegue: ONNXRuntime con `CPUExecutionProvider` (documentado). No se documenta compatibilidad probada con vLLM, llama.cpp, Ollama ni TGI (no aplica a un clasificador de imagen).
- Latencia y throughput: no disponibles en la información proporcionada.
- Consideración de portabilidad: las optimizaciones de grafo de ONNXRuntime pueden seleccionar kernels KleidiAI con SME en ARM recientes; en otras arquitecturas conviene medir con la configuración propia, como recomienda el autor.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / entrada | Rendimiento en NSFW | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `Freepik/nsfw_image_detector` (original, fp32) | Clasificador de imagen (EVA-02-Base) | ~86 M (backbone) | 448 x 448 | Referencia de este fichero: 91,5 % sexual, 4,8 % falsos positivos (grupo de 463) | MIT | safetensors en Hugging Face |
| `pablitoooo/nsfw-image-detector-onnx-int8` (este modelo) | ONNX INT8, mismo backbone | ~86 M (backbone), 91,9 MB en disco | 448 x 448 | 90,1 % sexual, 4,5 % falsos positivos (grupo de 463) | MIT (LICENSE + LICENSE-EVA) | ONNX en Hugging Face |
| `timm/eva02_base_patch14_448.mim_in22k_ft_in22k_in1k` | Backbone ViT preentrenado en ImageNet | ~86 M | 448 x 448 | No es un detector NSFW; base del clasificador | No disponible en la información | timm / Hugging Face |

No se dispone de datos en la información proporcionada sobre otros detectores NSFW comparables (por ejemplo, CLIP-based) ni sobre sus métricas, por lo que no se incluyen cifras adicionales.

## Limitaciones y advertencias

- **No detecta de forma fiable violencia, sangre o gore**: la tasa de detección en la categoría `Violence` es del 10,0 % (4 de 40 imágenes) y en `Shocking` del 43,2 %. No debe usarse como filtro de violencia.
- **No estima la edad y no debe usarse para detectar menores**. El autor lo indica explícitamente.
- **Errores en ambas direcciones**: puede dejar pasar imágenes explícitas y bloquear imágenes inofensivas como bañadores, arte o imágenes médicas.
- **Umbral calibrado sobre el mismo conjunto de evaluación**: el umbral `medium + high >= 0.15` se eligió sobre esas mismas imágenes del split de test de UnsafeBench, y el grupo sexual tiene solo 71 imágenes. Los resultados en otras distribuciones pueden variar sustancialmente.
- **Entrenamiento con etiquetas sintéticas**: el modelo original usó 100 000 imágenes con etiquetas generadas sintéticamente; no hay detalle publicado en esta ficha sobre sesgos de la composición del dataset.
- **Uso legal y decisiones sobre personas**: no es adecuado como única base para decisiones sobre personas ni para uso legal o forense.
- **Conversión no oficial**: Freepik y los autores de EVA no están afiliados ni respaldan este artefacto. La calidad de la conversión depende del procedimiento documentado (exportación PyTorch y cuantización de ONNX), pero no hay validación adicional fuera de la tabla de evaluación del autor.
- **Licencia MIT con avisos adicionales**: el modelo hereda `LICENSE` de Freepik Company S.L. y `LICENSE-EVA` de BAAI-Vision; conviene revisar ambos textos antes de uso comercial. El repositorio original no tiene fichero `LICENSE` propio: la model card declara MIT con copyright de Freepik Company S.L.
- **Advertencia de contenido**: el artefacto está marcado `not-for-all-audiences` por la naturaleza NSFW de la tarea.
- **Dependencia de kernels**: los resultados pueden degradarse en procesadores sin instrucciones SME si se habilitan las optimizaciones de ONNXRuntime; medir con la configuración objetivo.

## Enlaces

- Repositorio del modelo: https://huggingface.co/pablitoooo/nsfw-image-detector-onnx-int8
- Modelo original: https://huggingface.co/Freepik/nsfw_image_detector
- Backbone EVA-02 (timm): https://huggingface.co/timm/eva02_base_patch14_448.mim_in22k_ft_in22k_in1k
- Repositorio EVA-02: https://github.com/baaivision/EVA
- Dataset de evaluación UnsafeBench: https://huggingface.co/datasets/yiting/UnsafeBench
