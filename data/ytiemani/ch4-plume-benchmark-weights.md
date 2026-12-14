# ytiemani/ch4-plume-benchmark-weights

## Resumen

CH4 plume segmentation benchmark weights es un conjunto de cinco modelos de segmentación de imágenes publicados por Yves Tiemani (usuario `ytiemani` en Hugging Face) para la detección de penachos de metano sintéticos en imágenes Sentinel-2 L1C. No se trata de un modelo de lenguaje, sino de un paquete de pesos PyTorch con cinco arquitecturas de segmentación semántica (Attention U-Net, DeepLabV3+, U-Net, PhysTAUNet y U-Net++) entrenadas sobre parches de 128x128 píxeles con 14 canales de entrada, construidos a partir de una escena de evento y una escena de referencia anterior del mismo lugar.

El interés del paquete es metodológico: los penachos se inyectan de forma artificial atenuando la banda B12 de imágenes reales, de modo que cada etiqueta de entrenamiento es exacta por construcción. Esto permite comparar arquitecturas de segmentación en igualdad de condiciones sobre un problema de teledetección concreto, sin depender de anotaciones manuales ambiguas. El repositorio ocupa 0,1 GB e incluye los cinco checkpoints con sus métricas de test F1 a nivel de píxel.

Es relevante ahora porque la detección de emisiones de metano desde satélite es un área activa (regulación de emisiones, verificación de inventarios) y porque el autor publica simultáneamente el código del benchmark y una demo interactiva, lo que facilita la reproducibilidad y la comparación con futuros trabajos. Los modelos son pequeños (entre 1,33 M y 3,75 M de parámetros) y la licencia MIT permite reutilización sin restricciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cinco arquitecturas de segmentacion: Attention U-Net, DeepLabV3+, U-Net, PhysTAUNet (U-Net dual-encoder con informacion fisica) y U-Net++ |
| Parametros totales | 1,97 M (Attention U-Net), 1,33 M (DeepLabV3+), 1,93 M (U-Net), 3,75 M (PhysTAUNet), 1,93 M (U-Net++) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; entrada fija de parches de 128x128 pixeles con 14 canales |
| Tipos de cuantizacion | No disponible (checkpoints PyTorch en precision original) |
| Idiomas soportados | No aplica (modelo de vision) |
| Licencia | MIT |
| Formato de pesos | Checkpoints PyTorch (`.pt`) con diccionario de claves `model`, `config` y `best_f1` |

## Arquitectura y entrenamiento

El paquete contiene cinco redes de segmentacion convolucional clasicas adaptadas a una entrada de 14 canales. La entrada se construye combinando una escena de evento y una escena de referencia anterior del mismo lugar, lo que permite al modelo comparar la radiancia antes y durante el evento. La inyeccion de penachos se realiza atenuando la banda B12 de imagenes Sentinel-2 L1C reales, de modo que la mascara de segmentacion es exacta y no depende de etiquetado humano. PhysTAUNet es la variante mas grande y la unica con un diseno fisicamente informado: un U-Net de doble codificador que procesa por separado la escena de evento y la de referencia.

El entrenamiento se realizo sobre escenas Sentinel-2 de 2023 a 2025 y la evaluacion se hizo con 2.048 penachos sinteticos sobre escenas de test no vistas, con umbral de 0,5 a nivel de pixel. El autor no detalla en la model card el numero de tokens ni la composicion exacta del dataset, ni si se aplico RLHF o DPO (no aplica en segmentacion). La innovacion principal es el pipeline de inyeccion sintetica de penachos, atribuido a Sonachi Mogbogu, que garantiza etiquetas perfectas y permite generar volumen de entrenamiento a escala.

## Capacidades

- Segmentacion binaria de penachos de metano sinteticos en parches Sentinel-2 L1C de 128x128 pixeles.
- Entrada multimodal a nivel de canales: combinacion de escena de evento y escena de referencia en un tensor de 14 canales.
- Comparacion de cinco arquitecturas bajo el mismo protocolo de entrenamiento y evaluacion.
- Salida de mascara de segmentacion a nivel de pixel con umbral configurable (0,5 en la evaluacion publicada).
- Carga sencilla mediante `ch4demo.core.load_model` desde el repositorio de la aplicacion.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo thinking, vision general, audio ni generacion de texto.

## Casos de uso

- Benchmark academico de segmentacion en teledeteccion: usar los cinco checkpoints como linea base reproducible para comparar nuevas arquitecturas sobre el mismo dataset sintetico de penachos.
- Estudio del pipeline de inyeccion sintetica: reutilizar el metodo de atenuacion de la banda B12 para generar datasets etiquetados de penachos en otras regiones o fechas.
- Prototipado de demo interactiva: desplegar la aplicacion Streamlit del autor o integrar `ch4demo/core.py` en una interfaz propia para explorar predicciones sobre escenas concretas.
- Analisis de falsos positivos: emplear la pestana de limite de deteccion de la demo para caracterizar la tasa de falsos positivos en parches sin penacho (44 % a 81 %) antes de plantear cualquier uso operativo.
- Investigacion sobre modelos fisicamente informados: comparar PhysTAUNet con las variantes U-Net estandar para evaluar si la separacion de codificadores aporta ventaja en este dominio.
- Docencia y formacion: ilustrar un flujo completo de segmentacion semantica con datos satelitales, etiquetas sinteticas y metricas F1 a nivel de pixel en un curso de vision por computador o teledeteccion.
- Generacion de datos de aumento: usar el inyector de penachos para aumentar datasets existentes de Sentinel-2 con etiquetas exactas antes de entrenar otros modelos.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card. Test F1 a nivel de pixel, umbral 0,5, sobre 2.048 penachos sinteticos en escenas de test no vistas.

| Modelo | Parametros | Test F1 |
|---|---|---|
| Attention U-Net | 1,97 M | 0,455 |
| DeepLabV3+ | 1,33 M | 0,445 |
| U-Net | 1,93 M | 0,437 |
| PhysTAUNet | 3,75 M | 0,436 |
| U-Net++ | 1,93 M | 0,419 |

No se han publicado en la informacion disponible resultados frente a modelos externos ni metricas adicionales (precisión, recall, IoU).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en todos los casos, dado el tamano de los modelos (1,33 M a 3,75 M de parametros) y la entrada de 128x128x14.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060, RTX 4090, A100 o H100 son mas que suficientes. La inferencia funciona tambien en CPU sin problema practico.
- Cabe en cualquier GPU de consumo actual e incluso en dispositivos embebidos con PyTorch.
- Opciones de despliegue: PyTorch nativo mediante `ch4demo.core.load_model`; exportacion a TorchScript u ONNX no documentada pero viable por el tipo de arquitecturas. No se proporcionan pesos GGUF ni integracion con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano de los modelos se espera un throughput muy alto en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye comparaciones con otros modelos de segmentacion de penachos de metano ni con lineas base de teledeteccion (por ejemplo, modelos de segmentacion genericos o detectores de metano publicados). La unica comparacion interna es entre las cinco arquitecturas del propio paquete, recogida en la tabla de benchmarks.

## Limitaciones y advertencias

- Entrenados y evaluados exclusivamente con penachos sinteticos: los resultados no dicen nada sobre penachos de metano reales.
- Todos los parches de entrenamiento contenian un penacho; sobre parches sin penacho los modelos marcan metano en entre el 44 % y el 81 % de los casos. No deben usarse como detectores tal cual.
- El F1 maximo publicado es 0,455 (Attention U-Net), lo que indica un rendimiento modesto incluso en el dominio sintetico.
- No hay informacion sobre sesgos geograficos, estacionales o de cobertura nubosa del dataset de entrenamiento.
- La licencia MIT permite uso comercial, pero las imagenes Sentinel-2 subyacentes son datos Copernicus modificados y su reutilizacion debe respetar los terminos de Copernicus.
- No aptos para produccion en monitorizacion de emisiones sin un reentrenamiento y validacion con datos reales y una calibracion del umbral de decision.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso o validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/ytiemani/ch4-plume-benchmark-weights
- Demo interactiva: https://ch4-plume-explorer.streamlit.app
- Codigo de la aplicacion: https://github.com/landrytiemani/ch4-plume-explorer
- Codigo del benchmark: https://github.com/landrytiemani/ch4-plume-synthetic-benchmark
