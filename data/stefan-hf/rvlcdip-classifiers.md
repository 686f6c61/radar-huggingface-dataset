# stefan-hf/rvlcdip-classifiers

## Resumen

RVL-CDIP document classifiers es una coleccion de modelos de clasificacion de imagenes de documentos desarrollada por el usuario stefan-hf, publicada en Hugging Face bajo licencia MIT. El repositorio agrupa siete clasificadores de imagen (AlexNet, GoogLeNet, ResNet-50, ResNeXt-50 32x4d, SqueezeNet 1.0, VGG-16 y DiT-base), doce lineas base de SVM lineal (TF-IDF sobre texto OCR, embeddings CLIP y fusion multimodal) y modelos de texto (BERT, RoBERTa) y de layout (LayoutLM, LayoutLMv3), todos entrenados sobre el corpus RVL-CDIP de 16 categorias de documentos.

El objetivo central del trabajo es estudiar el llamado shortcut learning o aprendizaje por atajos: los numeros Bates estampados en la mayoria de las paginas del corpus original estan correlacionados con la categoria del documento y permiten a los modelos alcanzar precisiones artificialmente altas sin aprender la tarea real. Para aislar este efecto, el autor entrena cada arquitectura en cuatro condiciones que cruzan etiquetas originales o corregidas con imagenes que conservan o eliminan (blanquean) los codigos de identificacion.

La relevancia practica es doble: por un lado ofrece una referencia metodologica para auditar modelos de clasificacion documental frente a atajos espurios; por otro, publica checkpoints listos para usar en produccion con un script de carga propio (`rvlcdip_models.py`) y una version en formato `transformers` para DiT-base. El repositorio ocupa 13 GB e incluye pesos en safetensors y PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (AlexNet, GoogLeNet, ResNet-50, ResNeXt-50 32x4d, SqueezeNet 1.0, VGG-16), transformer de vision (DiT-base), SVM lineal, BERT, RoBERTa, LayoutLM, LayoutLMv3 |
| Parametros totales | no disponible (depende de cada checkpoint; se indica el tamano en disco: desde 3 MB para SqueezeNet hasta 537 MB para VGG-16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagenes; entrada fija de 224 x 224 pixeles) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision de entrenamiento) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors y PyTorch; DiT-base tambien en layout `transformers` |

## Arquitectura y entrenamiento

El repositorio combina tres familias de modelos. La primera son CNNs clasicas de torchvision (AlexNet, GoogLeNet, ResNet-50, ResNeXt-50 32x4d, SqueezeNet 1.0, VGG-16) adaptadas a 16 clases de salida. La segunda es DiT-base, un transformer de vision con parcheo de imagen, que es el checkpoint mas preciso de todos. La tercera son lineas base de SVM lineal sobre caracteristicas TF-IDF del texto OCR, sobre embeddings CLIP ViT-L/14-336 y sobre fusion de ambas, ademas de modelos de texto (BERT, RoBERTa) y de layout (LayoutLM, LayoutLMv3) entrenados sobre el mismo corpus.

Todos los modelos se entrenaron sobre una copia desidentificada del corpus RVL-CDIP, en la que los datos personales se sustituyeron por valores sinteticos. El preprocesado es comun: conversion a escala de grises, redimensionado bilineal a 224 x 224, replicacion a tres canales y normalizacion. Cada checkpoint se libera en cuatro variantes segun la combinacion de etiquetas (originales o corregidas) e imagenes (con codigos Bates conservados o blanqueados). Los codigos se localizaron con el detector `stefan-hf/yolov8n-rvlcdip-idcodes`. El checkpoint publicado es siempre la semilla 42, elegida a priori y no por puntuacion; se reporta tambien la media de tres semillas. No se documenta el numero de tokens de entrenamiento ni el uso de RLHF o DPO, dado que son modelos discriminativos.

## Capacidades

- Clasificacion de imagenes de documentos en 16 categorias de RVL-CDIP (cartas, memorandos, facturas, formularios, informes, curriculos, etc.).
- Deteccion implicita de atajos: las variantes `codes-removed` permiten medir cuanto depende el modelo de los codigos Bates.
- Clasificacion basada en texto OCR mediante las lineas base TF-IDF + SVM lineal.
- Clasificacion basada en layout mediante LayoutLM y LayoutLMv3.
- Clasificacion multimodal por fusion de texto OCR e imagen en los modelos `svm_*` de fusion.
- Carga programatica mediante `rvlcdip_models.py` y, para DiT-base, mediante `AutoModelForImageClassification`.
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso: son modelos discriminativos de una sola pasada.
- Capacidades multilingues: no documentadas.

## Casos de uso

- Clasificacion automatica de expedientes en digitalizacion masiva: ResNet-50 o DiT-base etiquetan paginas escaneadas en 16 categorias con precision in-domain superior al 94 %, adecuado para triaje previo a OCR semantico.
- Auditoria de sesgo por atajos: entrenar o evaluar con las variantes `codes-removed` permite comprobar si un pipeline depende de numeros Bates u otras marcas de identificacion en lugar del contenido.
- Despliegue en dispositivos con recursos limitados: SqueezeNet 1.0 ocupa 3 MB y alcanza 92,46 % en etiquetas corregidas con codigos, lo que lo hace viable en CPU o GPUs de gama baja.
- Validacion de pipelines OCR: la linea base TF-IDF + SVM sobre texto OCR (4,1 MB, 93,40 % en etiquetas corregidas) sirve como referencia barata frente a modelos de vision.
- Investigacion sobre shortcut learning: las cuatro condiciones de entrenamiento permiten estudiar la transferencia entre dominios (RVL-CDIP frente a RVL-CDIP-N) y cuantificar la degradacion al eliminar el atajo.
- Clasificacion de documentos con estructura: LayoutLM y LayoutLMv3 explotan la disposicion espacial del texto, utiles en formularios y facturas donde el orden de los campos importa.
- Prototipado rapido de clasificadores documentales: el script de carga y los config.json con mapa de etiquetas y normalizacion reducen el tiempo de integracion en notebooks y servicios.

## Benchmarks y rendimiento

Precision de test (%) del checkpoint liberado (semilla 42); entre parentesis, media de tres semillas. Los modelos con etiquetas originales se evaluan sobre 39.999 paginas y los de etiquetas corregidas sobre 36.446, por lo que ambas mitades no son directamente comparables.

| Modelo | Original, codigos conservados | Original, codigos eliminados | Corregidas, codigos conservados | Corregidas, codigos eliminados | Tamano |
|---|---|---|---|---|---|
| AlexNet | 89,21 (89,30) | 88,41 (88,52) | 92,85 (92,82) | 92,73 (92,73) | 228 MB |
| GoogLeNet | 89,34 (89,25) | 88,52 (88,50) | 93,19 (93,15) | 92,91 (92,97) | 23 MB |
| ResNet-50 | 91,01 (90,85) | 90,21 (90,20) | 94,26 (94,31) | 94,28 (94,19) | 94 MB |
| ResNeXt-50 (32x4d) | 91,48 (91,33) | 90,48 (90,63) | 94,64 (94,69) | 94,56 (94,52) | 92 MB |
| SqueezeNet 1.0 | 88,70 (88,66) | 87,74 (87,69) | 92,46 (92,59) | 92,50 (92,46) | 3 MB |
| VGG-16 | 91,18 (91,27) | 90,74 (90,81) | 94,61 (94,62) | 94,46 (94,42) | 537 MB |
| DiT-base | 92,69 (92,76) | 92,20 (92,19) | 95,94 (95,92) | 95,74 (95,81) | 343 MB |

Evaluacion de los modelos con etiquetas corregidas en ambas condiciones de test y en RVL-CDIP-N (1.002 paginas nuevas):

| Modelo | kept → kept | kept → removed | removed → kept | removed → removed | RVL-CDIP-N, kept | RVL-CDIP-N, removed |
|---|---|---|---|---|---|---|
| AlexNet | 92,85 | 91,54 | 92,37 | 92,73 | 73,6 | 69,7 |
| GoogLeNet | 93,19 | 92,62 | 92,72 | 92,91 | 77,9 | 71,5 |
| ResNet-50 | 94,26 | 93,71 | 94,19 | 94,28 | 79,2 | 77,0 |
| ResNeXt-50 (32x4d) | 94,64 | 94,10 | 94,45 | 94,56 | 80,8 | 76,2 |
| SqueezeNet 1.0 | 92,46 | 91,57 | 92,32 | 92,50 | 77,0 | 75,0 |
| VGG-16 | 94,61 | 93,75 | 94,25 | 94,46 | 78,5 | 77,8 |
| DiT-base | 95,94 | 95,37 | 95,71 | 95,74 | 87,1 | 83,9 |

Lineas base SVM (una sola ejecucion; liblinear es determinista):

| Modelo | Entrada | Original, codigos conservados | Original, codigos eliminados | Corregidas, codigos conservados | Corregidas, codigos eliminados | Tamano |
|---|---|---|---|---|---|---|
| TF-IDF + SVM lineal | Texto OCR | 88,95 | 88,78 | 93,40 | 93,35 | 4,1 MB |
| TF-IDF + tokens de escritura manual + SVM | Texto OCR | 89,77 | 89,72 | 94,65 | 94,64 | 4,1 MB |
| SVM lineal sobre embeddings CLIP ViT-L/14-336 | Imagen | 87,47 | 87,44 | 93,77 | 93,59 | 0,1 MB |

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para todos los checkpoints individuales en precision de entrenamiento; SqueezeNet 1.0 requiere apenas unos MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1650, T4, RTX 3060) es suficiente; para lotes grandes se recomienda A100 o H100 por throughput, no por memoria.
- Cabe en GPU de consumo: si, en todas las tarjetas modernas, e incluso en CPU para SqueezeNet, GoogLeNet y las lineas base SVM.
- Opciones de despliegue: PyTorch nativo con `rvlcdip_models.py`; `transformers` con `AutoModelForImageClassification` para DiT-base; exportacion a ONNX o TorchScript para servir en CPU. No se documenta soporte de vLLM, llama.cpp ni Ollama, que no aplican a clasificadores discriminativos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Precision en RVL-CDIP | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DiT-base (este repo) | no disponible | 224 x 224 | 95,94 % (corregidas, codigos conservados) | MIT | Hugging Face, formato `transformers` |
| ResNet-50 (este repo) | no disponible | 224 x 224 | 94,26 % (corregidas, codigos conservados) | MIT | Hugging Face |
| TF-IDF + SVM (este repo) | no disponible | texto OCR | 93,40 % (corregidas, codigos conservados) | MIT | Hugging Face |
| LayoutLMv3 (este repo) | no disponible | texto + layout | no disponible en la informacion proporcionada | MIT | Hugging Face |

No se dispone de datos de benchmarks de terceros para comparar con modelos externos de clasificacion documental; la comparativa se limita a los checkpoints del propio repositorio.

## Limitaciones y advertencias

- Sesgo por atajos: los modelos entrenados con codigos Bates conservados aprenden correlaciones espurias; en RVL-CDIP-N pierden entre 1 y 6 puntos frente a los `codes-removed`, y su precision cae hasta 87,1 % en el mejor caso (DiT-base) frente a mas del 95 % in-domain.
- Degradacion fuera de dominio: todos los modelos sufren una caida notable en RVL-CDIP-N (por ejemplo, AlexNet baja a 69,7-73,6 %), lo que desaconseja usarlos sin reentrenamiento en corpus distintos.
- Etiquetas: las dos mitades de la tabla de resultados usan conjuntos de test distintos (39.999 frente a 36.446 paginas), por lo que no deben compararse directamente.
- Semilla unica: el checkpoint publicado es la semilla 42; la variabilidad entre semillas es pequena pero existe (hasta 0,3 puntos).
- Idiomas: no se documenta el soporte multilingue; el corpus RVL-CDIP es predominantemente en ingles.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion ni sobre el cumplimiento normativo en el tratamiento de documentos con datos personales.
- Los modelos fueron entrenados sobre una copia desidentificada; no se garantiza que generalicen a documentos con datos personales reales sin un paso adicional de anonimizacion.
- Riesgo de alucinacion: no aplica en sentido generativo, pero si de clasificacion erronea confiada; se recomienda umbral de confianza y revision humana en categorias criticas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stefan-hf/rvlcdip-classifiers
- Dataset de codigos de identificacion: https://huggingface.co/datasets/stefan-hf/rvlcdip-id-codes
- Dataset redactado: https://huggingface.co/datasets/stefan-hf/rvlcdip-redact
- Detector de codigos Bates: https://huggingface.co/stefan-hf/yolov8n-rvlcdip-idcodes
