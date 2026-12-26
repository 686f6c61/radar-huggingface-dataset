# Vergissme/yolo26m-clothing-shoes-seg

## Resumen

YOLO26m Wearing v3 es un modelo de segmentacion de instancias basado en Ultralytics YOLO26m-seg, afinado por el usuario Vergissme para extraer de fotografias de cuerpo completo la ropa (una unica mascara agregada para todas las prendas) y cada zapato como instancia independiente. Resuelve el problema de human parsing aplicado a moda: obtener recortes limpios de un outfit completo y de los zapatos por separado sin depender de un modelo generico con etiquetas de vestimenta y calzado inexistentes.

Segun la model card, sobre 106 imagenes de test alcanza un mask AP del 81,85 % en ropa y del 37,21 % en zapatos. El checkpoint se distribuye en formato PyTorch (.pt) bajo licencia AGPL-3.0, con un tamano de repositorio de 0,1 GB, y se infiere con la libreria `ultralytics` (version recomendada 8.4.52) en Python 3.12, con ajustes recomendados de `imgsz=896` y `conf=0.40`.

Es relevante porque el modelo stock YOLO26m-seg carece de etiquetas equivalentes para ropa y zapatos, y porque el autor publica evaluacion, codigo fuente y pesos verificables por SHA-256, lo que facilita su uso en pipelines de moda, e-commerce o edicion de imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26m-seg (Ultralytics YOLO26, segmentacion de instancias), afinado |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; no hay contexto textual) |
| Tipos de cuantizacion | no disponible (solo se menciona checkpoint PyTorch .pt; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | no disponible (etiquetas de clase en ingles: `wearing`, `shoes`) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (.pt), archivo `yolo26m-wearing-v3-seg.pt` |

## Arquitectura y entrenamiento

El modelo parte de Ultralytics YOLO26m-seg (modelo base `Ultralytics/YOLO26`), una arquitectura YOLO de deteccion y segmentacion de instancias, y se ha afinado para dos clases: `0 wearing` (region de ropa agregada, que puede incluir chaqueta, camisa, pantalones y accesorios) y `1 shoes` (cada zapato visible puede generar su propia mascara). La etapa final de entrenamiento se realizo a tamano de imagen 768; para inferencia se recomienda tamano 896 y umbral de confianza 0,40.

La model card indica que las imagenes y anotaciones de terceros usadas para entrenar no se incluyen en la release y conservan sus propios terminos; no se detallan el numero de tokens (no aplica), la composicion exacta del dataset ni si hubo tecnicas de RLHF/DPO (no disponibles). Como innovacion practica, el modelo agrupa todas las prendas superiores e inferiores en una sola region mientras separa los zapatos por instancia, algo no cubierto por el YOLO26m-seg stock.

## Capacidades

- Segmentacion de instancias en fotografias de cuerpo completo: una mascara agregada para la ropa (`wearing`) y mascaras independientes por zapato (`shoes`).
- Salida de alta resolucion con `retina_masks=True`, generando PNG binarios por instancia a resolucion completa.
- Inferencia en CPU o GPU mediante la libreria `ultralytics` y descarga desde Hugging Face con `huggingface_hub`.
- Exportacion de overlay visual y de recortes aislados del outfit con zapatos.
- No hay capacidades de generacion de texto, tool calling, agentes, vision general fuera de las dos clases entrenadas ni multimodalidad textual.

## Casos de uso

- Extraccion de outfit en e-commerce: recortar automaticamente la ropa de una foto de producto o de modelo para generar fondos transparentes y fichas de catalogo; el modelo entrega una sola mascara de ropa lista para composicion.
- Segmentacion de calzado por instancia: separar el zapato izquierdo y el derecho en una foto de cuerpo entero para inventarios o pruebas de hemline; util por la clase `shoes` con mascaras independientes.
- Edicion de imagen y pruebas de vestuario: aislar la ropa y los zapatos para sustituirlos por otros en montajes publicitarios o pruebas de styling.
- Human parsing en research de vision: usar el modelo como baseline de segmentacion de prendas y zapatos en estudios de moda o rehabilitacion, con evaluacion publicada y codigo reproducible.
- Pipelines de automatizacion de catalogos: proceso por lotes con la API `YOLO.predict`, guardando PNG por instancia, integrado en un flujo de ETL de imagenes.
- Control de calidad en fotografia de producto: comprobar que la ropa o los zapatos estan completos en la imagen comparando las mascaras generadas con plantillas o umbrales de cobertura.
- Prototipos de realidad aumentada: obtener mascaras de prendas y calzado para superponer efectos o anotaciones en apps de moda.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre 106 imagenes de test:

| Clase | Instancias | Mask AP | F1 a IoU 0,50 | Recall a IoU 0,75 |
|---|---:|---:|---:|---:|
| Clothing (`wearing`) | 106 | 81,85 % | 99,06 % | 96,23 % |
| Shoes (`shoes`) | 204 | 37,21 % | 81,98 % | 45,59 % |

A confianza 0,40 e IoU >= 0,50 el modelo acerto 105 de 106 regiones de ropa y 166 de 204 zapatos. El mask AP promedia umbrales IoU de 0,50 a 0,95 en pasos de 0,05, partiendo de confianza 0,05. La model card menciona una comparacion con RF-DETR Seg Medium sobre las mismas dos clases, pero los valores no aparecen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; por el tamano del checkpoint (repositorio de 0,1 GB, variante `m` de YOLO26) y la resolucion recomendada de 896 px, cabe previsiblemente en GPU consumer, pero no se documenta cifra exacta.
- GPU recomendadas: no disponibles; la model card incluye un ejemplo funcional en CPU (`device="cpu"`), lo que indica que el modelo puede ejecutarse sin GPU para pruebas.
- Opciones de despliegue: libreria `ultralytics` 8.4.52 en Python 3.12, con `huggingface_hub` para descarga; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO26m Wearing v3 (este) | no disponible | no aplica | Mask AP 81,85 % ropa; 37,21 % zapatos | AGPL-3.0 | Hugging Face, .pt |
| Ultralytics YOLO26m-seg (base) | no disponible | no aplica | no dispone de etiquetas equivalentes de ropa y zapatos | AGPL-3.0 | Hugging Face (`Ultralytics/YOLO26`) |
| RF-DETR Seg Medium | no disponible | no aplica | comparado en las mismas dos clases; valores no disponibles | no disponible | no disponible |

## Limitaciones y advertencias

- El rendimiento en zapatos es bajo en comparacion con la ropa (mask AP 37,21 % y recall a IoU 0,75 del 45,59 %); conviene revisar los bordes del calzado antes de componer, especialmente en zapatos pequenos.
- El modelo agrupa todas las prendas en una sola clase `wearing`: no distingue chaqueta, camisa, pantalones o accesorios por separado.
- No hay datos sobre sesgos, dominios de entrenamiento ni generalizacion fuera de fotografias de cuerpo completo; el dataset de evaluacion es pequeno (106 imagenes).
- Riesgo de alucinacion de mascaras o instancias falsas no cuantificado en la model card.
- La licencia AGPL-3.0 impone obligaciones de copyleft en uso comercial y distribucion; las imagenes y anotaciones de terceros usadas en entrenamiento no se incluyen y conservan sus propios terminos.
- El checkpoint debe verificarse por SHA-256 (hash indicado en la model card) antes de su uso en produccion.
- No se documentan cuantizaciones ni formatos adicionales al `.pt`, lo que limita el despliegue en entornos que requieran ONNX, TensorRT o motores ligeros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Vergissme/yolo26m-clothing-shoes-seg
- Model card en chino: https://huggingface.co/Vergissme/yolo26m-clothing-shoes-seg/blob/main/README.zh-CN.md
- Licencia: https://huggingface.co/Vergissme/yolo26m-clothing-shoes-seg/blob/main/LICENSE
- Atribucion y cambios: https://huggingface.co/Vergissme/yolo26m-clothing-shoes-seg/blob/main/NOTICE.md
- Checksums SHA-256: https://huggingface.co/Vergissme/yolo26m-clothing-shoes-seg/blob/main/SHA256SUMS
- Codigo fuente correspondiente: https://github.com/wang1415926/yolo26-person-wearing/tree/v1.0.0-rc.1
- Guia de entrenamiento y validacion: https://github.com/wang1415926/yolo26-person-wearing/blob/v1.0.0-rc.1/TRAINING.md
- Release en GitHub: https://github.com/wang1415926/yolo26-person-wearing/releases/tag/v1.0.0-rc.1
- Benchmark detallado (CSV): https://github.com/wang1415926/yolo26-person-wearing/blob/v1.0.0-rc.1/benchmarks/wearing.csv
- Modelo base: https://huggingface.co/Ultralytics/YOLO26
