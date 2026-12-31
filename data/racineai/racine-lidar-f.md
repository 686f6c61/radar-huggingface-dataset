# racineai/Racine-Lidar-F

## Resumen

Racine-Lidar-F es un modelo de segmentacion semantica 3D para nubes de puntos LiDAR aereo, desarrollado por Racine.ai y entrenado sobre el conjunto de datos IGNF/FRACTAL (100.000 teselas, 250 km² distribuidos por Francia). Clasifica cada punto de una nube LiDAR HD del IGN en siete clases: suelo, vegetacion, edificio, agua, puente, estructura permanente y otros.

El modelo se distribuye como un ensemble de dos redes (arquitectura tipo LitePT/Point Transformer) con cuatro vistas del entorno, y ofrece un modo rapido con una sola red y una sola vista. En la particion de test oficial de FRACTAL (10.000 parches, 966 millones de puntos etiquetados) alcanza un mIoU del 84,68 % y una exactitud global del 97,11 %, por encima de la linea base RandLA-Net del IGN (77,51 % mIoU) y de un Point Transformer V3 publico (84,04 % mIoU).

Es relevante ahora porque la version 2 corrige artefactos de retornos anomalos (hasta 670 m bajo el terreno), reduce el coste de inferencia (86 s y 8 GB de VRAM en un tile de 1 km x 1 km, 27,7 millones de puntos) y proporciona un script de inferencia end-to-end sobre ficheros LAZ, lo que facilita su integracion en flujos de gemelo digital del territorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de redes neuronales para segmentacion de nubes de puntos (LitePT y vistas multiples; variante con Point Transformer V3) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa parches de 50 m x 50 m; teselas mayores se dividen en cuadrados de 50 m) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en safetensors, libreria PyTorch) |
| Idiomas soportados | en (etiquetas y documentacion del autor) |
| Licencia | racine-research-license (licencia propia del autor, en LICENSE.md) |
| Formato de pesos | safetensors (repo de 0,9 GB, libreria pytorch) |

## Arquitectura y entrenamiento

Racine-Lidar-F es un sistema de segmentacion semantica de nubes de puntos LiDAR aereo. Combinando la informacion de la model card y los enlaces declarados, el modelo emplea una red de la familia LitePT (repositorio prs-eth/LitePT) y un esquema de ensemble con vistas multiples del entorno; la version 2 usa dos redes y cuatro vistas, frente a tres redes y ocho vistas en la version 1. Existe tambien una variante `fast` (una red, una vista, un pase en lugar de ocho) y un sistema `Racine-Lidar-F-PTv3` que promedia las probabilidades del modelo con las de un Point Transformer V3 publico bajo licencia MIT.

El entrenamiento se realizo sobre IGNF/FRACTAL (100.000 teselas, 250 km² en Francia) con nubes LiDAR HD del IGN, incluyendo color RGB e infrarrojo cercano. La version 2 se reentreno con un peso mas suave sobre las clases raras, descarto retornos anomalos (artefactos de sensor hasta 670 m bajo el terreno) y midio alturas respecto al punto minimo, normalizando las entradas (normales hacia arriba constantes, RGB en [0, 1], altura sobre el minimo de celda de 2 m dividida por 100, retornos divididos por 5 y log-intensidad escalada por su percentil 99). El pipeline de inferencia usa `flash_attn` si esta instalado. No se especifica en la informacion disponible el numero total de tokens (puntos) de entrenamiento ni el uso detallado de RLHF/DPO, algo que en esta tarea no aplica de forma estandar.

## Capacidades

- Segmentacion semantica de nubes de puntos LiDAR aereo en 7 clases: ground, vegetation, building, water, bridge, permanent structure y other.
- Procesamiento de nubes LiDAR HD del IGN con atributos de color RGB e infrarrojo cercano.
- Modo `fast` (una red, una vista) orientado a grandes extensiones y modo completo en ensemble de dos redes y cuatro vistas.
- Variante combinada `with-ptv3` que promedia probabilidades con un Point Transformer V3 publico (MIT).
- Procesamiento de ficheros LAZ/LAS de entrada y salida (`infer_fractal.py`), con teselas mayores de un parche FRACTAL recortadas en cuadrados de 50 m sin artefactos visibles de union.
- Inferencia de extremo a extremo (lectura, inferencia y escritura) sobre tiles de 1 km x 1 km (27,7 millones de puntos) en 86 s y 8 GB de VRAM en modo completo, y 25 s y 2 GB en modo `fast`.
- Soporte de librerias: torch, spconv, torch_scatter, laspy[lazrs], numpy, scipy, einops, timm, addict, safetensors, huggingface_hub; Python 3.10 o superior.
- No incluye generacion de texto, razonamiento simbolico, tool calling ni capacidades de lenguage natural; no es un modelo generativo.

## Casos de uso

- Generacion de gemelos digitales del territorio: clasificar nubes LiDAR HD del IGN para obtener capas vectoriales y raster de suelo, edificios, vegetacion y agua que alimenten visores 3D y analisis urbanistico, con un mIoU de 84,68 % en FRACTAL.
- Modelos digitales del terreno y de superficies: la clase ground obtiene un IoU del 93,9 %, lo que permite extraer superficies del terreno y normalizar alturas de objetos con fiabilidad para cartografia y estudios hidrogeomorfologicos.
- Inventario forestal y seguimiento de vegetacion: con un IoU del 95,3 % en vegetation, el modelo sirve para estimar cobertura arborea, altura de dosel y cambios estacionales a partir de teselas LiDAR HD.
- Gestion de riesgos hidricos: la clase water (IoU 93,6 %) permite cartografiar humedales y cauces, util para modelizacion de inundaciones y seguimiento de masas de agua.
- Inspeccion de infraestructuras lineales: las clases bridge (IoU 78,5 %) y permanent structure (IoU 77,0 %) permiten inventariar puentes y estructuras permanentes sobre grandes extensiones, con la advertencia de limitaciones en viaductos muy altos.
- Procesado por lotes de coberturas nacionales: el modo `fast` a 25 s y 2 GB de VRAM por tile de 1 km hace viable procesar cientos de tiles en una unica GPU para actualizar cartografia a nivel departamental o nacional.
- Integracion en pipelines de control de calidad geoespacial: usando `infer_fractal.py` con ficheros LAZ, el modelo se puede encadenar con herramientas de validacion de la clasificacion del IGN para detectar discrepancias en clases conflictivas (other, bridge, permanent structure).

## Benchmarks y rendimiento

Resultados declarados por el autor en la particion de test oficial de FRACTAL (10.000 parches, 966 millones de puntos etiquetados). Todas las metricas en porcentaje.

| Metrica | RandLA-Net (IGN) | Point Transformer V3 | Racine-Lidar-F fast | Racine-Lidar-F | Racine-Lidar-F-PTv3 |
|---|---|---|---|---|---|
| mIoU | 77,51 | 84,04 | 83,60 | 84,68 | 85,45 |
| Exactitud global | 96,11 | 96,68 | 96,80 | 97,11 | 97,14 |
| Other | 50,1 | 56,6 | 57,8 | 60,2 | 60,8 |
| Ground | 92,0 | 93,0 | 93,2 | 93,9 | 94,0 |
| Vegetation | 93,9 | 94,7 | 94,9 | 95,3 | 95,4 |
| Building | 90,6 | 94,4 | 93,9 | 94,3 | 94,6 |
| Water | 90,4 | 89,8 | 92,9 | 93,6 | 93,6 |
| Bridge | 64,0 | 81,4 | 78,0 | 78,5 | 80,0 |
| Permanent Structure | 61,7 | 78,4 | 74,4 | 77,0 | 79,9 |

Notas: la columna `Racine-Lidar-F-PTv3` promedio de dos sistemas (el modelo con un Point Transformer V3 publico) y queda fuera de la comparacion de mejores modelos por fila. La version 1 del modelo obtuvo 82,1 % de mIoU y 96,9 % de exactitud global. El autor indica que, al dividir un tile de 1 km en cuadrados de 50 m sin solapamiento, el 7,19 % de los puntos a menos de 1 m de una juntura difiere de la referencia del IGN, frente al 7,04 % en lineas desplazadas 25 m respecto a las junturas, sin artefactos visibles.

## Requisitos de hardware

- VRAM estimada: 8 GB en modo completo (`ensemble`, dos redes y cuatro vistas) y 2 GB en modo `fast` sobre un tile de 1 km x 1 km con 27,7 millones de puntos.
- GPU recomendadas: NVIDIA RTX PRO 6000 fue el hardware usado por el autor para las mediciones; no se han publicado requisitos para A100 o H100.
- Cabida en GPU consumer: si, la huella de 2 GB en modo `fast` y 8 GB en modo completo entra en GPU consumer con 8-12 GB de VRAM, sin que el autor haya detallado modelos concretos.
- Opciones de despliegue: inferencia directa con Python mediante `infer_fractal.py` (torch, spconv, torch_scatter, laspy[lazrs], safetensors, huggingface_hub); no se indica soporte de vLLM, llama.cpp, Ollama o TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: 86 s end-to-end (lectura y escritura incluidas) para 27,7 millones de puntos en modo completo, 25 s en modo `fast`, sobre NVIDIA RTX PRO 6000.
- Dependencias opcionales: `flash_attn` si esta instalado; entorno virtual Python 3.10+; para la variante `with-ptv3` es necesario clonar Pointcept.

## Comparativa con modelos similares

| Modelo | Tipo | mIoU FRACTAL (%) | Exactitud global (%) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Racine-Lidar-F | Ensemble LitePT, 2 redes, 4 vistas | 84,68 | 97,11 | racine-research-license | Hugging Face, repo 0,9 GB |
| Racine-Lidar-F fast | 1 red, 1 vista | 83,60 | 96,80 | racine-research-license | Mismo repo |
| Point Transformer V3 (publico) | Transformer de nubes de puntos | 84,04 | 96,68 | MIT | Hugging Face (hughbertlongshanks/ptv3_fractal_pretrain_02m) |
| RandLA-Net (IGN) | Red de segmentacion de nubes de puntos | 77,51 | 96,11 | No disponible | Hugging Face (IGNF/FRACTAL-LidarHD_7cl_randlanet) |

Comparativa por clase en puntos clave: Racine-Lidar-F supera a PTv3 en mIoU global, exactitud global, Other, Ground, Vegetation, Water y Permanent Structure, pero PTv3 es mejor en Building (94,4 frente a 94,3) y Bridge (81,4 frente a 78,5). Frente a RandLA-Net (IGN), Racine-Lidar-F mejora todas las clases, especialmente Bridge (+14,5 puntos), Permanent Structure (+15,3) y Other (+10,1). No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia `racine-research-license` (no comercial ni abierta por defecto): es imprescindible revisar LICENSE.md antes de cualquier uso en produccion o comercial.
- Limitacion conocida en viaductos muy altos: el autor menciona una limitacion especifica en viaductos muy altos (texto truncado en la informacion disponible).
- La clase Other tiene el IoU mas bajo (60,2 %), lo que implica confusion con clases estructurales o vegetacion en objetos anomalos o poco representados.
- El modo `fast` penaliza ligeramente el rendimiento (mIoU 83,60 frente a 84,68; Bridge 78,0 frente a 78,5) y no es equivalente al ensemble completo.
- La variante `Racine-Lidar-F-PTv3` no es plenamente de Racine.ai: depende tambien de un modelo publico Point Transformer V3 bajo MIT y requiere clonar Pointcept; su uso esta sujeto tambien a la licencia del tercero.
- La inferencia depende de atributos especificos de LiDAR HD del IGN (color RGB e infrarrojo cercano); nubes sin esas bandas no se procesan correctamente.
- El modelo trabaja por parches de hasta 50 m x 50 m (dividiendo teselas mayores), de modo que en zonas con objetos que cruzan muchas junturas puede haber efectos residuales, aunque el autor reporta 7,19 % frente a 7,04 % de discrepancias cerca de junturas.
- Los resultados de benchmark estan declarados por el autor y marcados como no verificados en model-index; no hay evaluacion independiente publica.
- Idiomas soportados limitados a `en` en la model card; la documentacion del modelo no esta en castellano.
- El modelo no es generativo ni tiene modo conversacional, tool calling ni razonamiento multilenguaje; su uso es exclusivamente geoespacial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/racineai/Racine-Lidar-F
- Autor: https://racine.ai
- Conjunto de datos: https://huggingface.co/datasets/IGNF/FRACTAL
- Datos LiDAR HD del IGN: https://geoservices.ign.fr/lidarhd
- Repositorio LitePT: https://github.com/prs-eth/LitePT
- Repositorio Pointcept (necesario para la variante with-ptv3): https://github.com/Pointcept/Pointcept
- RandLA-Net (IGN) de referencia: https://huggingface.co/IGNF/FRACTAL-LidarHD_7cl_randlanet
- Point Transformer V3 (publico) de referencia: https://huggingface.co/hughbertlongshanks/ptv3_fractal_pretrain_02m
- Video de demo: https://huggingface.co/racineai/Racine-Lidar-F/resolve/main/assets/demo.mp4
- Ejemplos visuales: https://huggingface.co/racineai/Racine-Lidar-F/blob/main/assets/examples.jpg
- Cortes verticales: https://huggingface.co/racineai/Racine-Lidar-F/blob/main/assets/slices.jpg
- Matriz de confusion: https://huggingface.co/racineai/Racine-Lidar-F/blob/main/assets/confusion_matrix.png
- Licencia: https://huggingface.co/racineai/Racine-Lidar-F/blob/main/LICENSE.md
