# Remidesbois/Poneglyph-Classifier

## Resumen

Poneglyph-Classifier es un clasificador de imagenes basado en MobileNetV3-Small, desarrollado por Remidesbois, que etiqueta las paginas de un volumen de manga de One Piece en cuatro categorias: portada, pagina narrativa, anexo (SBS, fan art, notas del autor, bonus) y resumen. El objetivo es filtrar automaticamente las paginas no narrativas antes de ejecutar OCR o deteccion de globos de dialogo en un pipeline de digitalizacion de manga.

El modelo se distribuye como un ONNX estatico de aproximadamente 6 MB en FP32, pensado tanto para inferencia en navegador con `onnxruntime-web` como en backend con `onnxruntime`. Se entreno sobre los volumenes 1 a 6 de One Piece (1.219 paginas) y se evaluo sobre el tomo 7, completamente reservado, obteniendo un 99,49 % de accuracy (195/196) y un macro-F1 de 0,9845.

Su relevancia radica en que resuelve un paso previo y barato en pipelines de vision para manga: descartar tapas, indices y paginas de extras con un modelo de 6 MB y baja latencia, evitando que los modelos de OCR y deteccion procesen paginas que no contienen narrativa. La principal limitacion es que esta especializado en un unico manga y en un preprocesado muy concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV3-Small (CNN de vision) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de clasificacion de imagen) |
| Tipos de cuantizacion | no disponible (se distribuye en FP32; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (clasificacion de imagen; etiquetas en ingles) |
| Licencia | MIT |
| Formato de pesos | ONNX (FP32) y checkpoint PyTorch (`final.pt`) |

Otros datos tecnicos relevantes:

| Parametro | Valor |
|---|---|
| Entrada | `[1, 3, 224, 224]` RGB, tensor `input` |
| Salida | `[1, 4]` logits, tensor `logits` |
| Orden de clases | `['cover', 'story_page', 'annexe', 'summary']` |
| Preprocesado | Resize del lado corto a 256, center crop 224x224, normalizacion ImageNet (mean `[0.485, 0.456, 0.406]`, std `[0.229, 0.224, 0.225]`) |
| Tamano del repo | 0,0 GB (segun Hugging Face) |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

La arquitectura es MobileNetV3-Small, una red convolucional ligera disenada para inferencia en dispositivos con recursos limitados. El modelo recibe una imagen RGB de 224x224 y devuelve cuatro logits, uno por clase. El preprocesado es parte del contrato del modelo: se redimensiona el lado corto a 256 y se aplica un center crop de 224x224, de modo que en paginas de manga en formato vertical el recorte cubre solo la zona central de la pagina. La precision reportada solo es valida con ese preprocesado exacto.

El entrenamiento se realizo sobre los volumenes 1 a 6 de One Piece, con 1.219 paginas etiquetadas y validadas manualmente al 100 %: 1.013 de `story_page`, 147 de `annexe`, 53 de `cover` y 6 de `summary`. Se usaron 8 epocas (3 de warm-up), batch size 64, learning rate 3e-4, weight decay 1e-4 y semilla 42. El modelo final se selecciono a partir de una ejecucion previa de seleccion con el tomo 7 reservado (mejor epoca: 8) y despues se reentreno con todos los datos etiquetados excluyendo el tomo 7 durante las mismas 8 epocas. No se documentan el optimizador, las tecnicas de aumento de datos, el reparto de pesos de perdida para compensar el fuerte desbalance de clases ni si el backbone se inicializo con pesos de ImageNet (se usa normalizacion ImageNet, pero no se confirma la inicializacion preentrenada).

## Capacidades

- Clasificacion de imagenes de paginas de manga en cuatro clases: `cover`, `story_page`, `annexe` y `summary`.
- Deteccion de paginas no narrativas (tapas, indices, SBS, fan art, notas del autor, bonus) para filtrarlas antes de OCR y deteccion.
- Inferencia en navegador mediante `onnxruntime-web` y en backend mediante `onnxruntime`.
- Ejecucion en CPU con un modelo ONNX de aproximadamente 6 MB en FP32.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision generativa, tool calling, agentes ni capacidades multilingues: es un clasificador de imagen de cuatro clases.
- No dispone de modo de pensamiento ni de salida de texto libre.

## Casos de uso

- Filtrado previo en pipelines de digitalizacion de manga: el clasificador descarta tapas, indices y paginas de extras antes de invocar modelos de deteccion de globos y OCR, reduciendo el coste computacional y los falsos positivos en paginas sin narrativa.
- Deteccion automatica de portadas en bibliotecas CBZ: al procesar un volumen, las paginas etiquetadas como `cover` se pueden usar para generar miniaturas o metadatos de portada sin intervencion manual.
- Separacion de paginas de anexos para catalogacion: las paginas `annexe` (SBS, fan art, notas del autor) se pueden enrutar a un flujo distinto o excluirse de la transcripcion narrativa.
- Limpieza de corpus para entrenamiento de modelos de vision: al construir un dataset de paginas narrativas, el clasificador permite eliminar automaticamente portadas y resumenes con un modelo de 6 MB ejecutable en CPU.
- Inferencia en navegador para herramientas de lectura: gracias al ONNX y a `onnxruntime-web`, un visor web puede clasificar paginas localmente en el cliente sin enviar imagenes a un servidor.
- Control de calidad en pipelines de OCR: si el OCR devuelve texto vacio o anomalo, el clasificador permite comprobar si la pagina era realmente narrativa o si se trato de una portada o un anexo mal procesado.
- Enrutado de paginas en un sistema de gestion documental de manga: las paginas `summary` (indice o resumen del volumen) se pueden dirigir a un modulo de extraccion de capitulos, mientras que las `story_page` siguen el flujo de lectura.

## Benchmarks y rendimiento

Evaluacion sobre el tomo 7 de One Piece (196 paginas), completamente reservado durante el entrenamiento:

| Metrica | Valor |
|---|---|
| Accuracy | 99,49 % (195/196) |
| Macro-F1 | 0,9845 |
| Validation loss | 0,0476 |

Metricas por clase en el tomo 7:

| Clase | Soporte | Precision | Recall | F1 |
|---|---|---|---|---|
| `annexe` | 22 | 100,0 % | 100,0 % | 1,000 |
| `summary` | 1 | 100,0 % | 100,0 % | 1,000 |
| `story_page` | 164 | 99,39 % | 100,0 % | 0,997 |
| `cover` | 9 | 100,0 % | 88,89 % | 0,941 |

Matriz de confusion (tomo 7):

```
               Predicted
               cover   story_page   annexe   summary
cover            8         1           0        0
story_page       0       164           0        0
annexe           0         0          22        0
summary          0         0           0        1
```

El unico error es una pagina `cover` predicha como `story_page`. Como referencia, un predictor de clase mayoritaria obtendria un 83,7 % (164/196) en el tomo 7. No se reportan baselines externos ni comparaciones con otras arquitecturas. Los valores de `metrics.json` corresponden a la ejecucion de seleccion con el tomo 7 reservado; los pesos publicados se reentrenaron con todos los datos etiquetados excluyendo el tomo 7, y no se almacena una puntuacion separada del modelo reentrenado sobre el tomo 7.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un ONNX FP32 de aproximadamente 6 MB, el modelo cabe holgadamente en memoria de CPU o GPU.
- GPU recomendadas: no se especifican; el modelo esta pensado para ejecucion en CPU mediante `CPUExecutionProvider` de ONNX Runtime.
- Cabe en GPU consumer: si, en cualquier GPU consumer, aunque no es necesario; tambien se ejecuta en CPU.
- Opciones de despliegue: `onnxruntime` en Python, `onnxruntime-web` en navegador, y carga del checkpoint `final.pt` con PyTorch para reentrenamiento o inferencia en ese framework.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de comparaciones con otros clasificadores de tipo de pagina de manga en la informacion proporcionada. Como referencia interna del propio proyecto, el autor menciona otros modelos de la familia Poneglyph (deteccion de globos y orden de lectura, OCR de globos y recuperacion de paginas), pero no se aportan datos comparativos de rendimiento.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Poneglyph-Classifier (MobileNetV3-Small) | no disponible (ONNX de ~6 MB) | no aplica | 99,49 % accuracy, macro-F1 0,9845 en tomo 7 | MIT | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo esta entrenado exclusivamente con volumenes de One Piece (tomos 1 a 6); su generalizacion a otros mangas, editoriales o formatos de pagina no esta evaluada.
- La evaluacion se realizo sobre un unico tomo reservado (196 paginas), con solo 9 ejemplos de `cover`, 1 de `summary` y 22 de `annexe`; las metricas por clase con soporte tan bajo tienen alta incertidumbre.
- El fuerte desbalance de clases (83 % de `story_page`) implica que las clases minoritarias estan representadas por muy pocos ejemplos (62 `cover` y 7 `summary` en total).
- La precision reportada solo es valida con el preprocesado exacto (resize del lado corto a 256, center crop 224x224 y normalizacion ImageNet); en paginas verticales el recorte cubre solo la zona central.
- No se documentan el optimizador, el aumento de datos, el reparto de pesos de perdida ni la inicializacion del backbone, lo que dificulta la reproducibilidad.
- Los pesos publicados se reentrenaron con todos los datos etiquetados excluyendo el tomo 7, pero no se almacena una evaluacion separada de esos pesos reentrenados sobre el tomo 7.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de clasificacion erronea en paginas atipicas (el unico error observado fue una portada clasificada como pagina narrativa).
- Licencia MIT: permite uso comercial, modificacion y redistribucion con atribucion; no obstante, el contenido de las imagenes de manga utilizadas para entrenar puede estar sujeto a derechos de autor independientes de la licencia del modelo.
- El modelo tiene 0 descargas y 0 likes en Hugging Face, por lo que no cuenta con validacion de la comunidad.
- El modelo no proporciona texto, por lo que no tiene capacidades multilingues ni de generacion.

## Enlaces

- Hugging Face: https://huggingface.co/Remidesbois/Poneglyph-Classifier
- Modelo relacionado (deteccion de globos y orden de lectura): https://huggingface.co/Remidesbois/poneglyph-readernet
- Modelo relacionado (OCR de globos): https://huggingface.co/Remidesbois/poneglyph-trocr-large-fr
- Modelo relacionado (recuperacion de paginas): https://huggingface.co/Remidesbois/poneglyph-f2llm-v2-160m-retrieval
