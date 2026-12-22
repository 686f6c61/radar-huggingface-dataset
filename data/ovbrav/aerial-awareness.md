# ovbrav/aerial-awareness

## Resumen

Aerial-awareness es un detector de objetos basado en RF-DETR Large, desarrollado por el usuario ovbrav, especializado en la deteccion de personas y vehiculos en imagenes termicas (infrarrojas) capturadas desde drones. El modelo parte del checkpoint COCO-pretrained de RF-DETR Large de Roboflow (Apache-2.0) y se ha entrenado exclusivamente con el split de entrenamiento oficial del dataset HIT-UAV: 2.029 imagenes termicas con 8.533 personas etiquetadas, tomadas a altitudes de entre 60 y 130 metros.

La propuesta practica es servir de apoyo a equipos de busqueda y rescate: en lugar de revisar horas de video, el detector genera una lista corta de ubicaciones candidatas que un revisor humano verifica. El modelo se distribuye como pesos de inferencia en formato `.pth` (136,6 MB) y se integra con la libreria `rfdetr` en su version 1.13.1. Su relevancia radica en que aborda un nicho poco cubierto (deteccion termica aerea para salvamento) con una evaluacion honesta en conjuntos externos no vistos durante el entrenamiento.

Es importante senalar que el propio autor advierte que, en metraje de busqueda externo, el modelo pierde la mayoria de personas con un umbral de baja tasa de falsas alarmas, por lo que un resultado vacio nunca debe interpretarse como zona despejada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR Large (transformer detector, input resolution 896) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos `.pth` de inferencia) |
| Idiomas soportados | no disponible (no es modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.pth` (PyTorch, inference only, sin estado de optimizador) |

Datos adicionales del artefacto:

| Parametro | Valor |
|---|---|
| Tamano del archivo | 136,6 MB |
| SHA-256 | `34fed7e71ababb7fb18aca00509edd8264897eff747653f5c05c8fe8d185d9fd` |
| Tamano del repo | 0,1 GB |
| Clases utiles | `person`, `bicycle`, `car`, `other_vehicle` |
| Clases sin ejemplos de entrenamiento | `motorcycle`, `van`, `truck`, `bus`, `animal` |
| Libreria | `rfdetr` (pip install rfdetr==1.13.1) |
| Dataset de entrenamiento | HIT-UAV (split oficial de entrenamiento) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura RF-DETR Large, un detector basado en transformer con resolucion de entrada de 896 pixeles. Se inicializa desde el checkpoint publico COCO-pretrained de RF-DETR Large (Apache-2.0) y se afina sobre el split de entrenamiento oficial de HIT-UAV: 2.029 imagenes termicas con 8.533 personas etiquetadas, capturadas a altitudes de 60 a 130 metros. La seleccion de la mejor epoca se realizo con las 290 imagenes de validacion del propio dataset. No se emplearon otros datos de drones durante el entrenamiento.

El pipeline de inferencia recomendado por el autor incluye una estrategia de *tiling* con recortes solapados de 320 pixeles ampliados, pensada para detectar personas pequenas. Los conjuntos AIResQ, WiSARD y MONET se usaron unicamente para pruebas o para fijar ajustes (nunca para entrenar), y el tamano de tile y el modelo se eligieron sobre MONET antes de la evaluacion final en AIResQ y WiSARD. El modelo se distribuye como `hituav_only`, la variante desplegada del proyecto `aerial-awareness` en GitHub, que anade tiling con zoom, agrupacion de alarmas por ubicacion en el suelo y planificacion de busqueda multi-dron.

## Capacidades

- Deteccion de personas en imagenes termicas (infrarrojas) aereas tomadas desde dron.
- Deteccion de vehiculos: `bicycle`, `car` y `other_vehicle` (las clases `motorcycle`, `van`, `truck`, `bus` y `animal` existen en la lista pero no tienen ejemplos de entrenamiento y deben ignorarse).
- Inferencia por fotograma individual con salida de cajas (`xyxy`), confianza y clase.
- Soporte de tiling con recortes solapados de 320 pixeles para mejorar la deteccion de personas pequenas.
- Umbral de confianza configurable (0,57 por defecto segun MONET; el autor recomienda ajustarlo en datos propios).
- Integracion con la libreria `rfdetr` y carga directa desde Hugging Face mediante `hf_hub_download`.
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Busqueda y rescate con dron: el modelo procesa fotogramas termicos y devuelve una lista corta de candidatos (personas y vehiculos) para que un operador humano los verifique, reduciendo horas de revision de video a una lista de ubicaciones priorizadas.
- Investigacion de vida silvestre y desastres: deteccion de presencia humana o vehicular en zonas de dificil acceso a partir de vuelos termicos, siempre con revision humana de cada deteccion.
- Triage de metraje aereo en operaciones de emergencia: con el modo tiled (recortes de 320 px) se mejora la sensibilidad a personas pequenas, util en vuelos a 60-130 m de altitud como los del dataset HIT-UAV.
- Integracion en pipelines de vision con `rfdetr`: carga de pesos desde Hugging Face y llamada a `model.predict()` con umbral ajustable, apto para prototipos y sistemas de alerta en tiempo casi real.
- Agrupacion de alarmas por ubicacion en el suelo: combinado con el codigo del repo GitHub, las detecciones se agrupan en puntos en el terreno para guiar a un equipo de rescate hacia zonas concretas.
- Planificacion de busqueda multi-dron: el proyecto asociado usa las detecciones como entrada para coordinar la cobertura de varias aeronaves sobre una zona de busqueda.
- Investigacion metodologica en deteccion termica aerea: el modelo y sus evaluaciones (con intervalos de confianza por vuelo) sirven como referencia reproducible para comparar metodos en HIT-UAV, AIResQ y WiSARD.

## Benchmarks y rendimiento

Person AP50 (average precision con 50% de solapamiento de caja; 1,0 es perfecto), con intervalos de confianza del 95% obtenidos por remuestreo de vuelos completos:

| Test | Person AP50 | Notas |
|---|---|---|
| AIResQ (1.988 fotogramas, metraje real con organizaciones de rescate) | 0,449 [0,350, 0,633] tiled; 0,310 [0,152, 0,520] frame completo | Nunca visto en entrenamiento |
| WiSARD (4.833 fotogramas, bosque, nieve y noche, Washington) | 0,362 [0,253, 0,487] tiled; 0,427 [0,324, 0,540] frame completo | Nunca visto en entrenamiento; no es metraje real de rescate |
| HIT-UAV test oficial (579 imagenes) | 0,951 [0,920, 0,965] frame completo | Optimista: las imagenes de test provienen de los mismos vuelos que las de entrenamiento |

Datos adicionales de rendimiento:

- A 1 caja falsa por cada 10 fotogramas, el modelo con tiling encuentra aproximadamente 1 persona de cada 4 en AIResQ (0,25) y 1 de cada 5 en WiSARD (0,20). Esos umbrales se fijaron en cada conjunto de test.
- No es una prueba ciega: el modelo y el tamano de tile se eligieron sobre MONET y se documentaron antes de la ejecucion final en AIResQ y WiSARD, pero el modelo ya se habia puntuado en ambos el dia anterior.
- Tres modelos hermanos entrenados con dias de captura completos de HIT-UAV excluidos obtienen 0,842 [0,785, 0,880] agrupado (0,937, 0,769 y 0,575 por fold). Esa es la cifra mas justa para el metodo, pero no es la puntuacion de este archivo, que entreno con imagenes de todos los dias de captura.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. El archivo de pesos ocupa 136,6 MB (inference only) y la resolucion de entrada es 896, por lo que la huella de memoria es moderada, pero no se publican cifras de VRAM.
- GPU recomendadas: no disponible. No se especifican modelos concretos (A100, H100, RTX 4090, etc.).
- Compatibilidad con GPU consumer: no disponible de forma explicita; el tamano del checkpoint (136,6 MB) sugiere que es viable en GPU consumer, pero no hay confirmacion en la informacion.
- Opciones de despliegue: libreria `rfdetr` (version 1.13.1) con PyTorch; carga de pesos via `hf_hub_download` o ruta local. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de vision).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han publicado comparativas directas con otros modelos en la informacion disponible. Como referencia contextual, el modelo se basa en RF-DETR Large de Roboflow (Apache-2.0) y se evalua frente a los conjuntos HIT-UAV, AIResQ y WiSARD, pero no se ofrecen cifras de modelos alternativos de deteccion termica aerea.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ovbrav/aerial-awareness (RF-DETR Large) | no disponible | no aplica | Person AP50 0,449 en AIResQ (tiled); 0,951 en HIT-UAV test | Apache-2.0 | Hugging Face |
| RF-DETR Large (Roboflow, base COCO) | no disponible | no aplica | no disponible en la informacion | Apache-2.0 | github.com/roboflow/rf-detr |
| Alternativas de deteccion termica aerea | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- En metraje de busqueda externo (no visto en entrenamiento) el modelo pierde la mayoria de personas con un umbral de baja tasa de falsas alarmas; un resultado vacio nunca significa que la zona este despejada.
- Se esperan fallos en personas de menos de unos 10 pixeles de altura, bajo arboles, vistas de lado a corta distancia o cuando el suelo tiene una temperatura similar a la de una persona.
- Se esperan falsas alarmas en rocas calientes y animales.
- Los objetos calientes deben aparecer brillantes en la imagen (white-hot); el modelo no esta disenado para polaridad invertida.
- Las clases `motorcycle`, `van`, `truck`, `bus` y `animal` existen en la lista pero no tienen ejemplos de entrenamiento: deben ignorarse.
- El umbral de 0,57 produce 1 caja falsa por cada 10 fotogramas en MONET, pero en AIResQ y WiSARD la misma tasa requirio aproximadamente 0,75 y 0,78; hay que ajustar el umbral en datos propios.
- La puntuacion de 0,951 en HIT-UAV test es optimista porque las imagenes de test provienen de los mismos vuelos que las de entrenamiento.
- La evaluacion en AIResQ y WiSARD no es una prueba ciega (el modelo ya se habia puntuado en ambos el dia anterior).
- No esta hecho ni probado para seguir o identificar personas, vigilar multitudes, protestas o fronteras, para targeting ni para acciones sin revision humana; el autor pide no usarlo para ello.
- Licencia Apache-2.0 en los pesos: uso comercial permitido, pero debe conservarse el archivo `NOTICE` que acredita a RF-DETR y HIT-UAV al redistribuir los pesos.
- El codigo del repo GitHub es MIT; los datos de entrenamiento (HIT-UAV) son CC BY 4.0 en GitHub y CC0 en Zenodo, y no se incluyen imagenes en el repo.
- Sesgos conocidos: no disponibles de forma explicita; el entrenamiento se limita a imagenes termicas de HIT-UAV a 60-130 m de altitud.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ovbrav/aerial-awareness
- Repositorio GitHub del proyecto: https://github.com/ovbrav/aerial-awareness
- Resultados detallados: https://github.com/ovbrav/aerial-awareness/blob/main/results/HEADLINE.md
- RF-DETR (Roboflow): https://github.com/roboflow/rf-detr
- Paper HIT-UAV: https://doi.org/10.1038/s41597-023-02066-6
