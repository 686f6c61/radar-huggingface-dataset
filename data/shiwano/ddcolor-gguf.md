# shiwano/ddcolor-gguf

## Resumen

`shiwano/ddcolor-gguf` es una conversion a formato GGUF del modelo de coloreado automatico de imagenes DDColor, en su variante "tiny" (`piddnad/ddcolor_paper_tiny`), publicada por el usuario shiwano para su uso con el motor de inferencia `imaging.cpp`. El modelo recibe una fotografia en escala de grises y predice valores de croma plausibles en el espacio de color Lab, que se recombinan con la luminancia original para generar una imagen RGB coloreada.

La relevancia practica de esta variante no esta en la mejora del algoritmo original, sino en el empaquetado: los pesos se distribuyen en GGUF en dos precisiones (F16 y F32) y se pueden ejecutar sin dependencias de PyTorch mediante `imaging.cpp`. La tarea expuesta es `image.colorize`, que escribe una imagen RGB8 a la resolucion de entrada.

El modelo es muy pequeno (55 millones de parametros segun los metadatos del Hub) y el repositorio ocupa 0,3 GB, lo que lo hace viable en equipos sin GPU dedicada. Se distribuye bajo licencia Apache 2.0. En el momento de esta ficha el repositorio registra 0 descargas y 0 likes, por lo que se trata de una publicacion reciente y practicamente sin validacion comunitaria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de doble decodificador para coloreado de imagenes (segun el articulo DDColor, ICCV 2023); los detalles internos exactos de la variante tiny no estan disponibles en la informacion proporcionada |
| Parametros totales | 55.005.110 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de imagen; prediccion de croma a 512 x 512 pixeles) |
| Tipos de cuantizacion | F16 y F32 (no se ofrecen cuantizaciones enteras como Q8 o Q4) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (ficheros `ddcolor-tiny-f16.gguf` y `ddcolor-tiny-f32.gguf`); pesos originales en `pytorch_model.bin` |
| Tamano de fichero | F16: 110.418.368 bytes; F32: 220.046.720 bytes |
| Tarea (pipeline) | image-to-image (`image.colorize`) |
| Resolucion de prediccion | 512 x 512 para el croma; la salida final usa las dimensiones de la imagen de entrada |

## Arquitectura y entrenamiento

DDColor es un modelo de coloreado de imagenes presentado en el articulo "DDColor: Towards Photo-Realistic Image Colorization via Dual Decoders" (Xiaoyang Kang et al., ICCV 2023). La arquitectura se basa en dos decodificadores que trabajan de forma conjunta para estimar el color a partir de la luminancia. El modelo predice el croma en el espacio de color Lab a 512 x 512 y el pipeline de inferencia reescala ese croma y lo combina con la componente de luminancia original, de modo que la imagen final conserva la nitidez y las dimensiones de la entrada.

En cuanto al empaquetado, el script de conversion `scripts/convert/ddcolor.py` de `imaging.cpp` evalua la normalizacion espectral y la normalizacion por lotes en modo inferencia, separa las proyecciones de atencion y el kernel de refinamiento y omite tensores no utilizados. En la variante F16, las convoluciones y las capas lineales se almacenan en F16 mientras el resto de tensores permanece en F32; la variante F32 guarda todos los tensores en F32. No se dispone de informacion sobre el numero de tokens o imagenes de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada.

## Capacidades

- Coloreado automatico de fotografias en escala de grises (conversion de luminancia a croma en espacio Lab).
- Prediccion de croma a 512 x 512 pixeles, con reescalado posterior al tamano de la imagen de entrada.
- Salida en RGB8 a las dimensiones originales de la imagen.
- Ejecucion mediante linea de comandos con `imaging.cpp` (`imaging-cli`).
- Capacidad de procesamiento por lotes o de pipeline dentro de `imaging.cpp` (no detallada en la informacion disponible).
- No soporta generacion de texto, razonamiento, codigo, matemeticas, tool calling, agentes ni vision multimodal en el sentido habitual de los modelos de lenguaje.
- No se documenta soporte multilingue ni modo de razonamiento (no aplica a un modelo de imagen).

## Casos de uso

- Restauracion de archivos fotograficos historicos: digitalizacion de fondos con imagenes en blanco y negro donde se necesita una propuesta de color para catalogacion o exposicion. El modelo es adecuado porque el F16 ocupa unos 110 MB y puede ejecutarse en cualquier equipo con `imaging.cpp`.
- Digitalizacion de prensa y documentos: procesado por lotes de escaneos en gris para obtener versiones coloreadas de apoyo en visualizacion editorial, manteniendo la resolucion original gracias al reescalado del croma.
- Herramienta de escritorio o linea de comandos para usuarios finales: integracion de `imaging-cli -m ddcolor-tiny-f16.gguf -i photo.png -o output/colorized` en un menu contextual o script de arrastrar y soltar, sin necesidad de instalar PyTorch ni CUDA.
- Pipelines de procesamiento de imagen en servidores sin GPU: el tamano reducido del modelo y la ausencia de dependencias pesadas permiten procesar lotes en maquinas modestas con CPU.
- Previsualizacion rapida en flujos de edicion fotografica: generacion de una propuesta de color antes de un retoque manual posterior en un editor, usando `imaging.cpp` como paso previo.
- Investigacion y comparacion de tecnicas de coloreado: el modelo sirve como linea base ligera frente a versiones mas grandes de DDColor u otros modelos de coloreado, con reproducibilidad garantizada por los hashes SHA-256 publicados.
- Integracion en aplicaciones de archivo y memoria digital: generacion de miniaturas coloreadas para catalogos y galerias web a partir de originales en blanco y negro.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el F16 ocupa 110.418.368 bytes (aproximadamente 105 MB) en disco; en memoria de inferencia hay que anadir activaciones y tensores intermedios para una entrada de 512 x 512, aunque no se publican cifras exactas. El F32 ocupa 220.046.720 bytes (aproximadamente 210 MB).
- GPU recomendadas: no se especifican; dado el tamano, cualquier GPU moderna con al menos 1-2 GB de VRAM es suficiente en la practica.
- Cabe en GPU de consumo: si, en modelos como RTX 3060, RTX 4060 o superiores; tambien es viable en CPU.
- Opciones de despliegue: `imaging.cpp` (unico motor mencionado en la model card); el formato GGUF tambien es compatible con herramientas basadas en ggml/llama.cpp, aunque la arquitectura `ddcolor-tiny` debe estar soportada por la build correspondiente.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| shiwano/ddcolor-gguf (DDColor tiny, GGUF) | 55.005.110 | croma a 512 x 512 | Apache 2.0 | Hub de Hugging Face, formato GGUF |
| piddnad/ddcolor_paper_tiny | no disponible (mismo modelo base) | croma a 512 x 512 | Apache 2.0 | Hub de Hugging Face, pesos PyTorch |
| DDColor completo | no disponible en la informacion proporcionada | no disponible | Apache 2.0 (segun el proyecto original) | Repositorio del proyecto DDColor |

No se dispone de datos de rendimiento comparativos entre las variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Las predicciones de color pueden diferir de los colores historicos reales de la fotografia; la model card lo advierte explicitamente.
- El modelo predice croma a 512 x 512 aunque la imagen de entrada tenga otra resolucion, por lo que el detalle de color en imagenes de alta resolucion queda limitado por ese reescalado.
- No hay cuantizaciones enteras (Q8, Q4, etc.), solo F16 y F32; el ahorro de memoria respecto al original es limitado.
- No se documentan sesgos conocidos ni comportamiento en dominios especificos (retratos, paisajes, documentos) en la informacion disponible.
- Es una publicacion con 0 descargas y 0 likes en el momento de la ficha: no existe validacion comunitaria de calidad ni de estabilidad.
- Requiere una build de `imaging.cpp` que soporte la arquitectura `ddcolor-tiny`; no se garantiza compatibilidad con otras herramientas GGUF.
- La conversion depende de un revision concreta de `piddnad/ddcolor_paper_tiny` (`cf9fd99c1d7472689ec7413441c1b799a51866a3`); cambios en el modelo original invalidarian los hashes publicados.
- Uso comercial permitido por Apache 2.0, pero no se detalla la procedencia exacta de los datos de entrenamiento del modelo original en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shiwano/ddcolor-gguf
- Modelo base: https://huggingface.co/piddnad/ddcolor_paper_tiny
- Pesos originales (revision fija): https://huggingface.co/piddnad/ddcolor_paper_tiny/resolve/cf9fd99c1d7472689ec7413441c1b799a51866a3/pytorch_model.bin
- Implementacion de imaging.cpp: https://github.com/shiwano/imaging.cpp
- Implementacion original de DDColor: https://github.com/piddnad/DDColor/tree/2adb63f2656ac41cbdf7b894cddd94121a3faf13
- Articulo DDColor (ICCV 2023): https://arxiv.org/abs/2212.11613
- Licencia Apache 2.0: ./LICENSE (en el repositorio de Hugging Face)
