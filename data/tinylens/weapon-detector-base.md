# tinylens/weapon-detector-base

## Resumen

tinylens/weapon-detector-base es un modelo de deteccion de objetos especializado en localizar armas de fuego (pistolas, rifles y escopetas) y cuchillos (incluidos cuchillos de cocina y dagas) en fotografias. Lo desarrolla tinylens y se distribuye bajo licencia Apache-2.0. Es un fine-tuning del detector D-FINE small de COCO, con 10.249.905 parametros totales, lo que lo situa en la categoria de detectores ligeros aptos para inferencia en CPU.

El modelo resuelve un problema acotado: indicar donde aparece un objeto con forma de arma en una imagen, sin emitir juicios sobre intencion, amenaza o legalidad. Su relevancia practica esta en que ofrece una precision notable (AP de 62,09 para armas y 64,30 para cuchillos en su conjunto de evaluacion) con un coste computacional muy bajo: 15 MB en ONNX int8 y unos 55 ms por imagen en CPU. Esto lo hace viable para filtrado de contenido, moderacion de imagenes y triaje previo en pipelines de vision.

La arquitectura subyacente es D-FINE, un detector transformer con decodificacion de cajas, y el modelo se ofrece en dos formatos: pesos safetensors para transformers y ONNX (fp32 e int8) para despliegue con ONNX Runtime. El contexto de entrenamiento se limita a las clases de armas de Open Images V7, por lo que su dominio de aplicacion son fotografias cotidianas, no imagenes de vigilancia, rayos X ni escenas nocturnas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | D-FINE (detector transformer con decodificacion de cajas) |
| Parametros totales | 10.249.905 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 640x640) |
| Tipos de cuantizacion | fp32 y int8 (ONNX); safetensors en fp32 |
| Idiomas soportados | no aplica (modelo de deteccion de imagenes) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (fp32 e int8) |

## Arquitectura y entrenamiento

El modelo parte de ustc-community/dfine-small-coco, un detector D-FINE small preentrenado en COCO con 10,3 M de parametros y licencia Apache-2.0. D-FINE es una familia de detectores basada en transformers que refina las cajas mediante decodificacion iterativa; en este caso se ha realizado un fine-tuning a 640x640 durante 4000 pasos con batch de 16, optimizador AdamW, learning rate 0,0002 y 400 pasos de warmup. La aumentacion incluye recortes aleatorios del 70-100 % por lado en la mitad de las imagenes y volteos horizontales. Se conservo el checkpoint con mejor AP de validacion.

El conjunto de entrenamiento son 4152 imagenes del split de train de Open Images V7 en las que la presencia o ausencia de armas o cuchillos esta verificada por humanos, con 3118 cajas de armas y 1363 cajas de cuchillos. Las anotaciones de Open Images son CC BY 4.0 sobre imagenes CC BY 2.0. La cuantizacion int8 almacena los pesos de convolucion y multiplicacion matricial como int8 simetrico por canal de salida (DequantizeLinear) y calcula en fp32. El entrenamiento se realizo en una unica RTX 5070 Ti. No se menciona uso de RLHF ni DPO, algo esperable en un detector.

## Capacidades

- Deteccion de objetos de dos clases: arma de fuego (fusiona Handgun, Rifle y Shotgun de Open Images) y cuchillo (fusiona Knife, Kitchen knife y Dagger).
- Salida de hasta 300 detecciones por imagen con puntuaciones sigmoideas por clase y cajas en formato centro x, centro y, ancho, alto relativos a la imagen.
- Inferencia en CPU eficiente: 55 ms por imagen con ONNX Runtime, tambien disponible en int8 con perdida minima de precision.
- Integracion nativa con transformers mediante DFineForObjectDetection y AutoImageProcessor, sin codigo remoto.
- Despliegue en navegador mediante la demo de Hugging Face Spaces, sin subida de imagenes.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un detector de vision.

## Casos de uso

- Moderacion de contenido en plataformas: filtrar automaticamente imagenes subidas por usuarios que contengan armas o cuchillos y derivarlas a revision humana, usando el modelo int8 de 15 MB para procesar lotes grandes en CPU sin GPU dedicada.
- Triaje en pipelines de vision para seguridad: como primera etapa de bajo coste que descarta imagenes sin armas antes de pasar a un modelo mas pesado o a un revisor humano, aprovechando sus 55 ms por imagen en CPU.
- Analisis forense de imagenes: localizar y contar armas o cuchillos en conjuntos de fotografias cotidianas aportadas como evidencia, con cajas delimitadoras exportables para documentacion.
- Filtrado en marketplaces y clasificados: detectar anuncios de venta que incluyan imagenes con armas o cuchillos para aplicar politicas de la plataforma, con umbral de puntuacion ajustable (por ejemplo 0,4) segun la tolerancia a falsos positivos.
- Investigacion en vision por computador: servir de baseline ligero y reproducible (Apache-2.0) para experimentos de deteccion de armas, con pesos safetensors y ONNX disponibles y evaluacion documentada.
- Aplicaciones offline en dispositivos: desplegar el modelo int8 con ONNX Runtime en equipos sin GPU o en el navegador para clasificar imagenes localmente sin enviar datos a un servidor, gracias a sus 15 MB.
- Etiquetado asistido: preanotar imagenes con cajas de armas y cuchillos para acelerar la creacion de datasets propios, revisando despues las detecciones con umbral bajo.

## Benchmarks y rendimiento

Evaluacion con AP estilo COCO (IoU 0,50:0,95) y AP50 por clase sobre imagenes de test de Open Images V7 (382 imagenes y 483 cajas para armas; 267 imagenes y 354 cajas para cuchillos). Tiempos de CPU medidos con ONNX Runtime (modelos propios) o PyTorch (comparados).

| Modelo | Parametros | Licencia | AP armas (AP50) | AP cuchillos (AP50) | ms/imagen CPU |
|---|---|---|---|---|---|
| weapon-detector-small, fp32 ONNX | 3,7 M | Apache-2.0 | 55,77 (70,05) | 63,52 (69,36) | 23 |
| weapon-detector-small, int8 ONNX | 3,7 M | Apache-2.0 | 55,62 (70,00) | 62,55 (68,40) | 22 |
| weapon-detector-base, fp32 ONNX | 10,2 M | Apache-2.0 | 62,09 (75,42) | 64,30 (70,07) | 55 |
| weapon-detector-base, int8 ONNX | 10,2 M | Apache-2.0 | 61,99 (75,22) | 63,92 (69,69) | 55 |
| akhil0238 YOLOv8n | 3,0 M | MIT | 31,56 (53,35) | 8,27 (18,97) | 12 |
| lag25 LibreYOLO9P2-s | 7,8 M | no declarada | 0,01 (0,02) | 0,00 (0,00) | 108 |
| D-FINE small (COCO, cuchillo) | 10,3 M | Apache-2.0 | n/a | 41,21 (46,04) | 70 |
| D-FINE nano (COCO, cuchillo) | 3,8 M | Apache-2.0 | n/a | 39,93 (46,31) | 32 |

El modelo int8 supera a todos los comparados en AP y AP50 para ambas clases. Los margenes son amplios (mas de 20 puntos en varios casos), aunque el conjunto de test es pequeno y el modelo se entreno con el split de train de Open Images, por lo que tiene ventaja en este dominio. akhil0238 YOLOv8n y D-FINE nano son mas rapidos en CPU (12 ms y 32 ms frente a 55 ms).

## Requisitos de hardware

- VRAM estimada: no requiere GPU; el modelo int8 ocupa 15 MB y el fp32 45 MB, por lo que cabe en cualquier dispositivo.
- GPU recomendadas: opcional. Cualquier GPU consumer (RTX 4090, RTX 5070 Ti, etc.) acelera la inferencia, pero no es necesaria.
- Cabe en GPU consumer y en CPU: si, con margen amplio; 55 ms por imagen en CPU con ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (recomendado para produccion en CPU), transformers con DFineForObjectDetection, navegador via Spaces. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a detectores de vision.
- Latencia y throughput: 55 ms por imagen en CPU para ambas variantes (fp32 e int8); el modelo small hermano baja a 22-23 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Clases | AP armas | AP cuchillos | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| tinylens/weapon-detector-base | 10,2 M | arma, cuchillo | 62,09 | 64,30 | Apache-2.0 | safetensors, ONNX, demo |
| tinylens/weapon-detector-small | 3,7 M | arma, cuchillo | 55,77 | 63,52 | Apache-2.0 | safetensors, ONNX |
| akhil0238 YOLOv8n | 3,0 M | arma, cuchillo | 31,56 | 8,27 | MIT | best.pt |
| D-FINE small COCO | 10,3 M | 80 clases COCO | n/a | 41,21 | Apache-2.0 | transformers |

Frente a su hermano small, el base gana unos 6 puntos de AP en armas a cambio de duplicar la latencia en CPU. Frente a YOLOv8n, la diferencia es muy amplia en ambas clases. Frente a D-FINE COCO sin fine-tuning, la mejora en cuchillos es de mas de 20 puntos de AP.

## Limitaciones y advertencias

- No juzga intencion, amenaza ni legalidad: solo localiza objetos con forma de arma; cualquier decision posterior requiere revision humana.
- Riesgo de falsos positivos y negativos en dominios distintos al de entrenamiento (fotografia cotidiana de Flickr); no se ha evaluado en vigilancia, rayos X, vision nocturna ni imagenes sinteticas.
- El conjunto de test es pequeno (unos cientos de imagenes por clase) y el modelo se entreno con el split de train de Open Images, por lo que las cifras de benchmark estan sesgadas a su favor.
- La entrada ONNX se redimensiona a 640x640 sin mantener la relacion de aspecto, lo que puede distorsionar objetos muy alargados.
- No soporta idiomas ni texto: es exclusivamente un detector de imagenes; no hay capacidades de razonamiento, codigo ni agentes.
- Licencia Apache-2.0 permite uso comercial, pero las imagenes y anotaciones de Open Images tienen sus propias condiciones (CC BY 2.0 y CC BY 4.0) que conviene revisar si se redistribuyen datos.
- El uso en contextos de seguridad o vigilancia puede estar sujeto a normativa local sobre tratamiento de imagenes y datos personales; el modelo no sustituye una evaluacion de cumplimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tinylens/weapon-detector-base
- Modelo hermano small: https://huggingface.co/tinylens/weapon-detector-small
- Demo en navegador: https://huggingface.co/spaces/tinylens/weapon-detector
- Modelo base D-FINE small COCO: https://huggingface.co/ustc-community/dfine-small-coco
- Modelo base D-FINE nano COCO: https://huggingface.co/ustc-community/dfine-nano-coco
- Comparado akhil0238 YOLOv8n: https://huggingface.co/akhil0238/Weapon_Detection
- Comparado lag25 LibreYOLO9P2-s: https://huggingface.co/lag25/libreyolo9p2-s-thieves-gun-knife-mask
