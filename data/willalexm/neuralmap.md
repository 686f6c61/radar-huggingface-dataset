# willalexm/neuralmap

## Resumen

NeuralMap es un modelo de compresion neuronal de mapas desarrollado por Will Matthews (usuario de Hugging Face `willalexm`, repositorio GitHub `WillMatthews/NeuralMap`). No es un modelo de lenguaje, sino un autoencoder espacial con cuantizacion escalar finita (FSQ) que comprime la totalidad del mapa mundial de OpenStreetMap en los niveles de zoom 0 a 9 (349.525 teselas, 68,7 GB en RGB crudo) en un unico fichero PyTorch de 212,5 MB (`map_atlas.pt`) que decodifica teselas al vuelo.

La relevancia del modelo reside en su ratio de compresion: 323 veces frente a RGB crudo y 4,2 veces frente a PNG, manteniendo 37,41 dB de PSNR y 0,9486 de SSIM en las teselas activas. Combina una indice quadtree con deduplicacion de teselas solidas (océano, hielo y tierra de un solo color, el 71,5% del globo, resueltas sin perdida mediante una paleta de 5 colores), latentes FSQ de 4 bits empaquetados (2.048 bytes por tesela activa) y un decodificador neuronal compartido de 3,6 millones de parametros.

El modelo esta pensado para servir mapas renderizados en aplicaciones con restricciones de almacenamiento o ancho de banda, sustituyendo la descarga de teselas PNG por la generacion local a partir de un atlas comprimido. Se entrena en aproximadamente 24 minutos en una unica RTX 2060 Super y la inferencia ronda los 6 ms por tesela en esa misma GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder espacial con FSQ (Finite Scalar Quantization) + atlas de latentes neuronales; decodificador CNN residual condicionado por zoom mediante FiLM, con bloques ConvNeXt 7x7 y upsampling PixelShuffle inicializado con ICNR |
| Parametros totales | 3,6 millones (solo el decodificador; los latentes son datos comprimidos, no parametros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje); latente espacial de 4 x 32 x 32 por tesela |
| Tipos de cuantizacion | FSQ de 4 bits (16 niveles, 2 valores por byte) para latentes; decodificador en fp16 |
| Idiomas soportados | No aplica (modelo de vision/mapas); etiquetas de texto renderizadas en las teselas segun OpenStreetMap Carto |
| Licencia | ODbL 1.0 (datos OpenStreetMap) y CC-BY-SA 2.0 (cartografia OSM Carto) |
| Formato de pesos | PyTorch (`.pt`); atlas unico `map_atlas.pt` de 212,5 MB |

## Arquitectura y entrenamiento

NeuralMap se compone de tres piezas empaquetadas en un unico fichero. Primero, un indice quadtree de 1,4 MB que indexa las 349.525 teselas de los zooms 0 a 9 y resuelve las 249.966 teselas solidas (71,5% del globo) de forma exacta mediante una paleta de 5 colores en menos de 0,1 ms. Segundo, los latentes FSQ empaquetados de 203,9 MB: cada una de las 99.559 teselas no solidas se codifica en un latente espacial de 4 x 32 x 32 cuantizado a 4 bits (16 niveles, 2.048 bytes por tesela activa). Tercero, un decodificador neuronal compartido de 7,2 MB en fp16.

El decodificador es una CNN residual de 3,6 millones de parametros condicionada por el nivel de zoom mediante capas FiLM, con bloques bottleneck ConvNeXt de kernel 7x7 y upsampling PixelShuffle inicializado con ICNR. Se entrena con una perdida compuesta de L1, MSE, SSIM gaussiano, L1 de gradiente multiescala y L1 de borde, usando pesos EMA; el entrenamiento completo tarda unos 24 minutos en una RTX 2060 Super. El modelo se entrena sobre teselas raster estandar de OpenStreetMap.

## Capacidades

- Compresion y reconstruccion de teselas de mapa de OpenStreetMap en zooms 0 a 9 (349.525 teselas del globo completo).
- Deduplicacion sin perdida de teselas solidas (oceano, hielo, tierra uniforme) mediante paleta de 5 colores.
- Decodificacion condicionada por zoom: un unico decodificador compartido sirve todos los niveles 0-9.
- Renderizado de teselas individuales bajo demanda (`render_tile_uint8`) a ~6 ms por tesela en RTX 2060 Super.
- Generacion de mapas navegables mediante el visor interactivo Leaflet incluido en el repositorio.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo de compresion de imagenes.

## Casos de uso

- Visualizacion de mapas offline en aplicaciones moviles o de escritorio: el atlas de 212,5 MB sustituye a 891 MB de PNG o 68,7 GB de RGB, permitiendo empaquetar el mapa mundial completo en una app sin conexion y decodificar teselas al vuelo.
- Servidores de teselas con recursos limitados: en lugar de almacenar y servir PNG, el servidor decodifica teselas desde el atlas a ~168 teselas por segundo en una RTX 2060 Super, reduciendo almacenamiento y ancho de banda.
- Sistemas embebidos o edge con poca capacidad de disco: el decodificador de 7,2 MB y los latentes de 2.048 bytes por tesela activa permiten desplegar mapas globales en dispositivos con almacenamiento restringido.
- Prototipado rapido de visores cartograficos: el script `serve.py` levanta un visor Leaflet lado a lado con la verdad de referencia, util para evaluar calidad de reconstruccion por zona y zoom.
- Investigacion en compresion neuronal de imagenes: el esquema FSQ + atlas de latentes + decodificador condicionado por zoom sirve como referencia reproducible para experimentos de compresion con cuantizacion de 4 bits.
- Archivado de cartografia historica o de bajo coste: los latentes FSQ empaquetados pueden almacenarse a largo plazo con un ratio de 323x frente a RGB, con la posibilidad futura de codificacion entropica sin perdida para reducir aun mas el tamano.
- Generacion de mapas base para simuladores o videojuegos: la decodificacion rapida por tesela permite generar mapas de fondo bajo demanda sin incluir assets de imagen en el binario.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tamano del atlas (z0-z9, globo completo) | 212,5 MB (decodificador 7,2 MB + latentes 203,9 MB + indice 1,4 MB) |
| Ratio de compresion | 323x frente a RGB crudo (68,7 GB); 4,2x frente a PNG (891 MB) |
| Teselas activas (99.559) | 37,41 dB PSNR / 0,9486 SSIM |
| Teselas solidas oceano/hielo (249.966) | Exactas (sin perdida) |
| Latencia de inferencia (RTX 2060 Super, fp16) | 5,94 ms por tesela (~168 teselas/s) |

Desglose por nivel de zoom (teselas activas):

| Zoom | Teselas | PSNR medio | PSNR mediana | P10 PSNR | SSIM medio | L1 medio |
|---:|---:|---:|---:|---:|---:|---:|
| z=0 | 1 | 37,85 dB | 37,85 dB | 37,85 dB | 0,9791 | 0,0031 |
| z=1 | 4 | 39,03 dB | 38,66 dB | 35,66 dB | 0,9748 | 0,0030 |
| z=2 | 15 | 41,18 dB | 40,43 dB | 36,54 dB | 0,9833 | 0,0022 |
| z=3 | 50 | 41,12 dB | 40,15 dB | 32,12 dB | 0,9840 | 0,0026 |
| z=4 | 176 | 38,72 dB | 36,85 dB | 27,32 dB | 0,9682 | 0,0048 |
| z=5 | 200 | 37,06 dB | 35,28 dB | 25,68 dB | 0,9455 | 0,0076 |
| z=6 | 200 | 37,35 dB | 36,65 dB | 26,55 dB | 0,9429 | 0,0073 |
| z=7 | 200 | 37,84 dB | 35,87 dB | 27,92 dB | 0,9449 | 0,0072 |
| z=8 | 200 | 35,84 dB | 35,18 dB | 26,11 dB | 0,9351 | 0,0083 |
| z=9 | 200 | 36,58 dB | 35,42 dB | 25,77 dB | 0,9455 | 0,0084 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el decodificador son 3,6 millones de parametros en fp16 (7,2 MB) mas los latentes de la tesela en curso.
- GPU recomendadas: RTX 2060 Super (referencia medida, 5,94 ms/tesela), cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) con margen sobrado; tambien funciona en CPU segun el codigo de ejemplo (`cuda if available else cpu`).
- Cabe en cualquier GPU consumer: si, incluida la gama baja, dado el reducido tamano del decodificador.
- Opciones de despliegue: PyTorch nativo (script `serve.py` con visor Leaflet); no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: ~5,94 ms/tesela y ~168 teselas/s en RTX 2060 Super en fp16; las teselas solidas se resuelven en menos de 0,1 ms sin pasar por el decodificador.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. Como referencia cualitativa, la alternativa convencional es el almacenamiento de teselas PNG de OpenStreetMap (891 MB para el mismo conjunto, 4,2x mas grande que NeuralMap, pero sin perdida) o RGB crudo (68,7 GB). No se han identificado en la informacion disponible otros atlas neuronales de compresion de mapas con los que comparar parametros, contexto o licencia.

## Limitaciones y advertencias

- Etiquetas de texto urbano pequenas: con 2.048 bytes por tesela activa, las etiquetas de ciudad o calle de 7-9 px en las teselas z9 mas densas se difuminan en garabatos; costas, rios, fronteras, parques y autopistas se preservan fielmente.
- Perdida de calidad en zoom alto: el PSNR medio cae a 35,84 dB en z8 y el percentil 10 baja a 25,68 dB en z5, lo que indica teselas con reconstruccion notablemente peor en zonas densas.
- Licencia: los datos derivan de OpenStreetMap (ODbL 1.0) y la cartografia de OSM Carto (CC-BY-SA 2.0); el uso comercial exige cumplir ambas licencias, incluida la atribucion y, en el caso de ODbL, posibles obligaciones de compartir-al-igual sobre bases de datos derivadas.
- No es un modelo de lenguaje: no admite prompts, tool calling, agentes ni razonamiento; cualquier uso fuera de compresion y renderizado de mapas queda fuera de su alcance.
- Dependencia de la cartografia OSM Carto: el estilo visual esta fijado por los datos de entrenamiento y no se puede cambiar sin reentrenar.
- Mejoras pendientes anunciadas por el autor: codificacion entropica sin perdida sobre los latentes de 4 bits (esperado ~2x menos tamano sin perdida de calidad), variantes de menor tamano (~110 MB, ~60 MB, ~34 MB) y entrenamiento mas largo para detalle urbano mas nitido; estas versiones aun no estan disponibles.
- El repositorio de Hugging Face no registra descargas ni likes y el pipeline no esta definido, por lo que el soporte de la comunidad es practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/willalexm/neuralmap
- Codigo y visor interactivo (GitHub): https://github.com/WillMatthews/NeuralMap
- Licencia ODbL 1.0: https://opendatacommons.org/licenses/odbl/
- Licencia CC-BY-SA 2.0: https://creativecommons.org/licenses/by-sa/2.0/
- OpenStreetMap: https://www.openstreetmap.org/
