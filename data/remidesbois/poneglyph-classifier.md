# Remidesbois/Poneglyph-Classifier

## Resumen

Poneglyph-Classifier es un clasificador de imagenes basado en MobileNetV3-Large, publicado por el desarrollador Remidesbois, que etiqueta las paginas de un tomo de manga en cuatro categorias: portada (`cover`), pagina narrativa (`story_page`), anexos (`annexe`: SBS, fan art, notas del autor, publicidad, paginas en blanco) y sumario (`summary`). Su proposito es filtrar las paginas no narrativas antes de ejecutar OCR o deteccion de globos y paneles, de modo que dichas etapas no procesen contenido irrelevante.

El modelo se distribuye como ONNX estatico en FP32 de 16,8 MB, con entrada fija de 224x224 RGB y salida de 4 logits, por lo que es apto para inferencia en CPU o en navegador via onnxruntime-web. Se ha entrenado sobre el dataset auditado `pagetype_v2`, compuesto por 129 volumenes y 26 849 paginas (One Piece Glenat T01-T100 mas 29 volumenes de otras series), con particion por volumen y evaluacion sobre 2 985 paginas de test.

Es relevante porque sustituye a una version anterior MobileNetV3-Small (6 MB) que, sobre el mismo conjunto de test, obtenia un macro-F1 de 0,7805 frente al 0,9426 de esta version, con una reduccion notable de eliminaciones erroneas de anexos. No se especifican parametros totales ni longitud de contexto, al tratarse de un modelo de vision de clasificacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNetV3-Large (`mobilenetv3_large_100.ra_in1k`, timm), red convolucional de vision para clasificacion de imagenes |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija 224x224 RGB) |
| Tipos de cuantizacion | no disponible (solo se distribuye ONNX FP32 y checkpoint PyTorch) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | ONNX (estatico, opset 17, FP32) y PyTorch (`final.pt`) |

## Arquitectura y entrenamiento

La arquitectura es MobileNetV3-Large, en concreto la variante `mobilenetv3_large_100.ra_in1k` de timm, preentrenada en ImageNet. El grafo ONNX es estatico, FP32 y de batch 1 (tamano 16,8 MB, opset 17), con tensor de entrada `input` de forma `[1, 3, 224, 224]` y tensor de salida `logits` de forma `[1, 4]`. El orden de clases es `['cover', 'story_page', 'annexe', 'summary']`. El preprocesado consiste en redimensionar el lado corto a 256, recorte central a 224x224 y normalizacion ImageNet (media `[0.485, 0.456, 0.406]`, desviacion `[0.229, 0.224, 0.225]`).

El ajuste fino parte de los pesos de ImageNet y se ejecuta durante 10 epocas con batch 256, BF16, AdamW (tasa 4e-4 en el backbone y 2e-3 en la cabeza), planificador coseno y entropia cruzada ponderada por clase (numero efectivo elevado a -0,45), con semilla 42 y aumento geometrico y fotometrico ligero (rotacion +-2 grados, traslacion, zoom, contraste y brillo). La particion se hace por volumen: 106 volumenes de entrenamiento (22 277 paginas), 8 de validacion (1 587 paginas) y 15 de test (2 985 paginas: One Piece Glenat T07, T12, T19, T27, T35, T44, T53, T61, T72, T81, T93 y T100, Berserk T20, Bleach T40 y Naruto T30). La seleccion de checkpoint se realiza maximizando macro-F1 de validacion, con mejor resultado en la epoca 10 (macro-F1 0,9672 y exactitud 98,42%).

## Capacidades

- Clasificacion de imagenes en 4 clases: `cover`, `story_page`, `annexe` y `summary`.
- Identificacion de paginas narrativas frente a paginas no narrativas para etapas previas de OCR y deteccion.
- Deteccion de anexos (SBS, fan art, notas del autor, bonus, anuncios, blancos, creditos, previews) con umbral de probabilidad configurable.
- Seleccion de la pagina de sumario por volumen: 14 de 14 aciertos con p >= 0,80 y 0 falsos candidatos en test.
- Inferencia en CPU con onnxruntime y en entorno web con onnxruntime-web (WASM); WebGPU no se midio en esta version.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues, al ser un clasificador de vision.

## Casos de uso

- Limpieza de tomos antes de OCR: eliminar automaticamente paginas con probabilidad de anexo superior al umbral (0,90 en evaluacion; 0,99 en el importador de Poneglyph) para que el OCR y la deteccion de globos solo procesen paginas narrativas.
- Indexacion de paginas de sumario: localizar el indice o tabla de contenidos de cada volumen con alta precision (100 % en test) para construir metadatos de capitulos sin intervencion manual.
- Deteccion de portadas y separadores de capitulo: marcar `cover` para organizar galerias, generar miniaturas o segmentar el tomo en inicio y cuerpo narrativo.
- Clasificacion batch en bibliotecas de manga: procesar miles de imagenes en CPU con un modelo de 16,8 MB y baja latencia (19 ms por inferencia en WASM de una sola hebra), integrable en pipelines de ingesta.
- Preprocesado en el navegador: al soportar onnxruntime-web sobre WASM, permite filtrar paginas en cliente sin backend, util en visores web de manga o herramientas de lectura.
- Enrutado de paginas a modelos especializados: enviar `story_page` al detector de paneles (poneglyph-readernet), `annexe` a router de descarte y `summary` a extraccion de indice.
- Validacion de calidad de escaneos y assets: alertar de paginas atipicas o jackers incorrectos que se clasifican de forma ambigua.

## Benchmarks y rendimiento

Resultados sobre el test reservado de 2 985 paginas con el modelo ONNX FP32:

| Metrica | Valor |
|---|---|
| Macro-F1 | 0,9426 |
| Exactitud | 97,15 % |
| Anexos eliminados automaticamente con p(annexe) > 0,90 | 288 / 311 (92,60 %) |
| Eliminaciones erroneas de paginas no anexas con ese umbral | 13 (0,49 %) |
| Sumarios correctamente seleccionados (p >= 0,80, mejor pagina por volumen) | 14 / 14, 0 falsos candidatos |

| Clase | Soporte | Precision | Recall | F1 |
|---|---:|---:|---:|---:|
| `cover` | 204 | 84,08 % | 82,84 % | 0,835 |
| `story_page` | 2 455 | 98,57 % | 98,49 % | 0,985 |
| `annexe` | 311 | 94,30 % | 95,82 % | 0,951 |
| `summary` | 15 | 100,00 % | 100,00 % | 1,000 |

Matriz de confusion (filas = verdad, columnas = prediccion; orden cover/story_page/annexe/summary): `[[169, 26, 9, 0], [28, 2418, 9, 0], [4, 9, 298, 0], [0, 0, 0, 15]]`.

Comparacion con la version anterior MobileNetV3-Small (v1) sobre la misma particion de test: macro-F1 0,7805, 67 eliminaciones erroneas de anexos con umbral 0,90 y 238 de 311 anexos eliminados correctamente. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: al ser un modelo de 16,8 MB en FP32, el uso de memoria por inferencia es minimo (decenas de MB, incluyendo buffers de procesado de imagen).
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Cualquier GPU consumer puede servir como acelerador, aunque no se aportan mediciones con GPU ni con WebGPU.
- Cabe en cualquier GPU consumer e incluso en dispositivos sin GPU, y tambien en navegador via onnxruntime-web WASM.
- Despliegue soportado: onnxruntime (CPUExecutionProvider) y onnxruntime-web (WASM) verificados; el checkpoint PyTorch `final.pt` tambien se ofrece, pero no se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI al no ser un modelo de lenguaje.
- Latencia y throughput: aproximadamente 19 ms por inferencia de una sola hebra en WASM bajo Node. No se han publicado datos de throughput en CPU nativa o GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Poneglyph-Classifier (MobileNetV3-Large, v2) | no disponible (16,8 MB ONNX) | imagen fija 224x224 RGB | Macro-F1 test 0,9426; exactitud 97,15 % | MIT | Hugging Face |
| Poneglyph v1 (MobileNetV3-Small) | no disponible (6 MB) | imagen fija; entrenado sobre One Piece T01-T06 | Macro-F1 test 0,7805; 67 eliminaciones erroneas | MIT (declarada en el repositorio original) | Sustituido por la v2 |
| Modelo de 5 clases (cabeza de 5 salidas en busqueda de arquitectura) | no disponible | no disponible | Inferior a esta version segun COMPARISON.md | no disponible | No distribuido |
| pagetype_v4_op (variante solo One Piece) | no disponible | no disponible | No supera a este modelo | no disponible | No distribuido |

## Limitaciones y advertencias

- El conjunto de test abarca 12 volumenes de One Piece Glenat y 3 volumenes de otras series (2 455 paginas de historia, 311 de anexo, 204 de portada/titulo y 15 de sumario), por lo que las metricas de `cover`, `summary` y series distintas de One Piece tienen incertidumbre amplia.
- Con umbral de autoeliminacion de anexos 0,90, los errores residuales se concentran en paginas de titulo de capitulo de diseno atipico (por ejemplo, titulos negros de Berserk T20), una pagina narrativa casi vacia y una solapa de sobrecubierta. El importador de Poneglyph usa un umbral mas conservador de 0,99.
- El recorte central fijo de 224x224 a partir de un redimensionado a lado corto 256 implica perdida de informacion en paginas con contenido relevante en los bordes.
- Las fronteras entre `cover` y `annexe` dependen de la convencion de etiquetado: las paginas y dobles paginas de titulo de capitulo se cuentan como `cover`.
- El clasificador no agrupa por volumen ni mantiene estado: las decisiones por pagina pueden beneficiarse de logicas de agregacion externas (por ejemplo, seleccionar como sumario la mejor pagina por probabilidad).
- La licencia MIT se declara en los metadatos del repositorio original; conviene verificar atribuciones al usar los pesos.
- Riesgo de alucinacion: no aplica a su tarea de clasificacion, pero si existe riesgo de etiquetado erroneo en paginas atipicas.
- Sesgos: el dataset tiene predominancia de One Piece Glenat; el rendimiento en otras series y estilos puede degradarse.

## Enlaces

- Hugging Face: https://huggingface.co/Remidesbois/Poneglyph-Classifier
- Modelo relacionado de deteccion de globos y paneles: https://huggingface.co/Remidesbois/poneglyph-readernet
- Modelo relacionado de OCR de globos: https://huggingface.co/Remidesbois/poneglyph-trocr-large-fr
- Modelo relacionado de recuperacion de paginas: https://huggingface.co/Remidesbois/poneglyph-f2llm-v2-160m-retrieval
- Codigo de entrenamiento: `docker_scripts/train_pagetype_classifier/train_v3.py` en el repositorio Poneglyph
- Documentacion de comparativa de arquitecturas: `poneglyph-datasets/pagetype_v3/COMPARISON.md`
- Documentacion del entrenamiento: `docker_scripts/train_pagetype_classifier/README.md`
