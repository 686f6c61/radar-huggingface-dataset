# racineai/Racine-Lidar-F

## Resumen

Racine-Lidar-F es un modelo de segmentacion semantica 3D para nubes de puntos LiDAR aereo, desarrollado por Racine.ai y publicado bajo la licencia de investigacion Racine Research License v1.0. Su proposito es clasificar cada punto de los escaneos LiDAR HD del Institut National de l'Information Geographique et Forestiere (IGN) frances en siete clases: suelo, vegetacion, edificio, agua, puente, estructura permanente y otros. El modelo se entrena sobre el dataset IGNF/FRACTAL, compuesto por 100.000 teselas que cubren unos 250 km² de territorio frances.

La relevancia de este modelo radica en su mejora medible frente a la linea base oficial del IGN (Myria3D), con un incremento de 4,6 puntos porcentuales en mIoU sobre el split de test oficial de FRACTAL y mejoras especialmente marcadas en clases minoritarias como puente (+7,7 pp) y estructura permanente (+12,2 pp). Ademas, en modo rapido procesa una tesela en 151 ms sobre una A100, lo que supone una aceleracion de 2,85x respecto a Myria3D.

No se dispone de informacion publica sobre el numero de parametros, la arquitectura interna concreta ni la longitud de contexto, ya que la model card no detalla estos aspectos. El repositorio ocupa 0,9 GB y los pesos se distribuyen en formato PyTorch (checkpoint cargado via `torch.load`), con un `config.json` que referencia el checkpoint del modo rapido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de segmentacion de nubes de puntos; la model card no especifica la familia) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (opera sobre teselas de nube de puntos, no sobre secuencias de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (segun metadatos; la tarea es geometrica, no linguistica) |
| Licencia | Racine Research License v1.0 (uso comercial requiere licencia de Racine.ai) |
| Formato de pesos | checkpoint PyTorch (`.pt`/`.pth` cargado con `torch.load`), mas `config.json` |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo (familia, numero de capas, mecanismos de atencion o agregacion de vecindades). Se trata de un modelo de segmentacion semantica 3D que opera sobre nubes de puntos LiDAR aereo y clasifica cada punto en una de siete clases. El checkpoint se distribuye en formato PyTorch y se carga mediante `torch.load` con `weights_only=False`, lo que sugiere que el fichero contiene no solo pesos sino tambien estructura o metadatos del modelo.

El entrenamiento se realiza sobre el dataset IGNF/FRACTAL, que comprende 100.000 teselas y 250 km² de cobertura en Francia, con un split de test oficial de 10.000 teselas y 966 millones de puntos. La model card menciona dos modos de inferencia: un modo rapido con un unico modelo y un modo ensemble completo que alcanza el 82,1% de mIoU a 1,8 s por tesela. No se especifican el numero de tokens de entrenamiento (no aplica), la composicion exacta del dataset mas alla de las siete clases, ni si se emplearon tecnicas de refinamiento como RLHF o DPO (no procede en esta tarea).

## Capacidades

- Segmentacion semantica 3D de nubes de puntos LiDAR aereo en siete clases: suelo, vegetacion, edificio, agua, puente, estructura permanente y otros.
- Procesamiento de ficheros `.laz` y `.copc.laz` de extremo a extremo mediante el script `infer_fractal.py`.
- Dos modos de inferencia: modo rapido (un unico modelo, 151 ms/tesela en A100) y modo ensemble (82,1% mIoU, 1,8 s/tesela).
- Orientado a escaneos LiDAR HD del IGN frances, con posible generalizacion a otros vuelos LiDAR aereo de caracteristicas similares (no confirmado en la model card).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente perceptivo de segmentacion.
- No dispone de capacidades multilingues, vision 2D, audio ni modo de razonamiento extendido.

## Casos de uso

- Cartografia automatica de ocupacion del suelo: el modelo clasifica cada punto LiDAR en suelo, vegetacion, edificio, agua y estructuras, lo que permite generar mapas tematicos a escala regional a partir de vuelos LiDAR HD del IGN sin etiquetado manual.
- Gemelos digitales urbanos: la clase edificio (IoU 94,0%) y estructura permanente (75,7%) permiten reconstruir volumetrias de inmuebles y mobiliario urbano para simulaciones de inundacion, soleamiento o planificacion.
- Gestion forestal y agricola: la clase vegetacion (IoU 95,2%) facilita la delimitacion de masas arboreas, el calculo de altura de dosel y el seguimiento de cambios en la cobertura vegetal a lo largo de vuelos sucesivos.
- Infraestructura hidraulica y riesgo de inundacion: la clase agua (IoU 90,5%) y la deteccion de puentes (72,9%) permiten inventariar cauces, superficies inundables y obras de paso para estudios hidrologicos.
- Inventario de infraestructuras viarias: la clase puente y estructura permanente posibilita catalogar pasos elevados y obras de ingenieria civil a partir de LiDAR aereo, con la mejora de +7,7 pp y +12,2 pp respectivamente frente a Myria3D.
- Prototipado interno en investigacion geoespacial: la licencia permite uso gratuito para investigacion, evaluacion y prototipos internos, lo que lo hace adecuado para laboratorios que trabajen con FRACTAL o con datos LiDAR del IGN.
- Control de calidad de vuelos LiDAR: al comparar la clasificacion del modelo con la de Myria3D se pueden detectar teselas anomalas o vuelos con problemas de calibracion.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test oficial de FRACTAL (10.000 teselas, 966 millones de puntos). No verificados de forma independiente (`verified: false`).

| Metrica | IGN Myria3D | Racine-Lidar-F | Delta |
|---|---|---|---|
| mIoU | 77,5% | 82,1% | +4,6 pp |
| Overall accuracy | 96,1% | 96,9% | +0,8 pp |
| IoU suelo | 91,9% | 93,7% | +1,8 pp |
| IoU vegetacion | 93,8% | 95,2% | +1,4 pp |
| IoU edificio | 90,4% | 94,0% | +3,6 pp |
| IoU agua | 90,1% | 90,5% | +0,4 pp |
| IoU puente | 65,2% | 72,9% | +7,7 pp |
| IoU estructura permanente | 63,5% | 75,7% | +12,2 pp |
| IoU otros | 47,5% | 52,7% | +5,2 pp |

Rendimiento de inferencia declarado: modo rapido 151 ms/tesela en A100 (2,85x mas rapido que Myria3D a 430 ms/tesela); modo ensemble completo 1,8 s/tesela con 82,1% mIoU.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card. El repositorio ocupa 0,9 GB, lo que sugiere que el checkpoint en precision completa cabe holgadamente en GPUs de consumo, aunque no se confirma el pico de memoria durante la inferencia sobre teselas de gran tamano.
- GPU recomendadas: A100 segun los datos de latencia publicados (151 ms/tesela en modo rapido). No se aportan mediciones sobre otras GPU.
- Cabe en GPU de consumo: probablemente si, dado el tamano del repositorio, pero no confirmado por el autor.
- Opciones de despliegue: inferencia nativa en PyTorch mediante `infer_fractal.py` y `torch.load`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: 151 ms/tesela (modo rapido) y 1,8 s/tesela (modo ensemble) sobre A100, segun el autor.

## Comparativa con modelos similares

| Modelo | Desarrollador | Tarea | mIoU (FRACTAL) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Racine-Lidar-F | Racine.ai | Segmentacion semantica 3D LiDAR aereo (7 clases) | 82,1% | Racine Research License v1.0 | Hugging Face |
| IGN Myria3D (FRACTAL-LidarHD_7cl_randlanet) | IGN | Segmentacion semantica 3D LiDAR aereo (7 clases) | 77,5% | no disponible en la informacion | Hugging Face (IGNF) |
| Otros modelos de segmentacion LiDAR aereo | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa documentada es frente a Myria3D del IGN, sobre el mismo split de test de FRACTAL. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Resultados de benchmarks declarados por el autor y marcados como no verificados (`verified: false`); no han sido reproducidos de forma independiente.
- Entrenado exclusivamente sobre LiDAR HD del IGN frances y el dataset FRACTAL; el rendimiento sobre otros vuelos, paises o sensores no esta documentado.
- La clase "otros" obtiene el IoU mas bajo (52,7%), lo que indica dificultad para clasificar puntos atipicos o ambiguos.
- La clase puente (72,9%) y estructura permanente (75,7%) siguen por debajo del resto de clases mayoritarias, aunque mejoran claramente a Myria3D.
- Licencia Racine Research License v1.0: uso gratuito solo para investigacion, evaluacion y prototipos internos; cualquier uso comercial u operativo requiere licencia expresa de Racine.ai.
- No se documentan sesgos especificos, pero al ser un modelo geoespacial entrenado en Francia puede presentar sesgo geografico hacia paisajes, materiales y tipologias constructivas francesas.
- Riesgo de alucinacion no aplica en el sentido linguistico, pero si existe riesgo de clasificacion erronea de puntos en clases minoritarias o en zonas con solapamiento geometrico (por ejemplo, vegetacion sobre edificios).
- No se especifican requisitos minimos de hardware ni limites de tamano de tesela; el usuario debe validar el consumo de memoria en su propio entorno.
- El modelo no procesa texto ni mantiene conversaciones: cualquier caso de uso debe plantearse como un paso de un pipeline geoespacial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/racineai/Racine-Lidar-F
- Sitio de Racine.ai: https://racine.ai
- Contacto para licencia comercial: https://racine.ai/contact
- Dataset IGNF/FRACTAL: https://huggingface.co/datasets/IGNF/FRACTAL
- Modelo base IGN Myria3D en Hugging Face: https://huggingface.co/IGNF/FRACTAL-LidarHD_7cl_randlanet
- LiDAR HD del IGN: https://geoservices.ign.fr/lidarhd
- Demo en video: https://huggingface.co/racineai/Racine-Lidar-F/resolve/main/assets/demo.mp4
- Script de inferencia: https://huggingface.co/racineai/Racine-Lidar-F/blob/main/infer_fractal.py
- Articulo relacionado (KarstConduitCatalogue, ESSD 2025): https://essd.copernicus.org/articles/17/4671/2025/
