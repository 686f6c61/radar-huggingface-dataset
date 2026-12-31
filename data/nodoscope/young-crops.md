# nodoscope/young-crops

## Resumen

Young crops (nodoscope/young-crops) es un modelo de deteccion de objetos especializado en contar plantas jovenes de maiz, remolacha azucarera y girasol en fotografias tomadas desde arriba, tipicamente con drones. Lo desarrolla nodoscope y se distribuye como un unico fichero ONNX de inferencia que no requiere GPU. Parte de D-FINE S preentrenado en COCO y se ha ajustado con 17.368 plantas anotadas manualmente en 165 fotos de 22 campos.

El modelo resuelve el problema del recuento de plantas (stand count) en agricultura de precision: estimar la densidad de cultivo a partir de imagenes aereas de alta resolucion. Su relevancia practica esta en que funciona en un portatil, procesa una imagen de 640x640 en unos 0,2 segundos con 150 MB de memoria y alcanza un F1 medio de 0,86 en ocho campos no vistos durante el entrenamiento.

Es un modelo pequeno y muy orientado a un dominio concreto, con limitaciones explicitas documentadas por el autor: requiere resolucion de unos 2 mm por pixel, fotos cenitales y plantas de mas de 10 cm de diametro, y no distingue entre cultivos ni descarta todas las malas hierbas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | D-FINE S (detector transformer-based con distribucion de refinamiento; fine-tune de ustc-community/dfine-small-coco) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de vision, entrada de imagen 640x640) |
| Tipos de cuantizacion | ONNX sin cuantizar documentada; no se indican variantes cuantizadas |
| Idiomas soportados | no disponible (no aplica, tarea de vision) |
| Licencia | Apache-2.0 (tambien para uso comercial) |
| Formato de pesos | ONNX (`young-crops.onnx`) mas `young-crops.json` con metadatos para Nodoscope |

## Arquitectura y entrenamiento

El modelo es un fine-tune de D-FINE S, un detector de objetos basado en transformers con un mecanismo de refinamiento de distribucion de cajas (D-FINE, arXiv:2410.13842). La entrada es una imagen RGB de 640x640 normalizada a flotantes entre 0 y 1 con dimensiones NCHW, y la salida son cajas delimitadoras y puntuaciones de confianza por objeto.

El ajuste se realizo sobre 17.368 plantas anotadas en 165 fotografias de 22 campos, con resoluciones de 2,5 y 3 mm por pixel. Las fuentes de datos son dos conjuntos publicados bajo CC BY 4.0: el dataset de David et al. sobre deteccion y conteo de plantas desde UAVs (Zenodo 4890370) y MatchPlant (Zenodo 14856123). Los scripts de entrenamiento estan en la carpeta `training/` del repositorio de Nodoscope.

## Capacidades

- Deteccion y conteo de plantas jovenes de maiz, remolacha azucarera y girasol en imagenes cenitales.
- Salida de cajas delimitadoras con puntuacion de confianza por planta, apta para aplicar un umbral (el ejemplo del autor usa 0,6).
- Funcionamiento sobre CPU sin GPU mediante ONNXRuntime: 0,2 s por imagen de 640x640 en un Ryzen 9 5900HS con 150 MB de memoria.
- Integracion con la aplicacion Nodoscope mediante la plantilla "Count young crop plants", que calcula el tamano de pixel, trocea la foto, mapea el conteo y compara con recuentos manuales.
- Correccion del sesgo de conteo mediante el ajuste "Fit to counts by hand" de Nodoscope usando dos fotos contadas manualmente por campo.
- No realiza clasificacion de especie de cultivo ni vision general, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Estadistica de nascencia en parcelas de maiz: el modelo procesa fotos cenitales de dron y devuelve el numero de plantas, permitiendo estimar la densidad de siembra y detectar fallos de nascencia con un sesgo tipico del 10 % por foto, reducible al 4 % con dos recuentos manuales de calibracion.
- Seguimiento fenologico temprano en remolacha azucarera: con fotos a 2,5 mm por pixel se obtienen conteos con F1 de 0,96 a 0,98 en campos conocidos, utiles para comparar fechas de siembra y decisiones de resiembra.
- Monitorizacion de girasol en ensayos agronomicos: el conteo automatico sustituye el recuento manual de parcelas experimentales, aunque el autor advierte que en campos no vistos el error puede llegar al 15 % o al 30 %.
- Inventario de cultivos con drones: el bajo consumo de memoria (150 MB) y el procesado en CPU permiten ejecutar el modelo a bordo o en portatiles de campo para procesar vuelos completos por troceado de imagenes.
- Integracion en pipelines de analisis agricola: la salida ONNX estandar (cajas y puntuaciones) se puede encadenar con herramientas de teledeteccion o GIS para generar mapas de densidad de plantas por parcela.
- Validacion de calidad de siembra en servicios de agricultura de precision: el modelo sirve como primer filtro automatico que el tecnico contrasta con dos fotos contadas a mano antes de emitir un informe.
- Investigacion y docencia en vision por computador: al ser Apache-2.0 y de ejecucion sencilla en CPU, es un ejemplo reproducible de fine-tune de D-FINE sobre datos abiertos CC BY 4.0.

## Benchmarks y rendimiento

Evaluacion sobre 51 fotos de ocho campos (7.455 plantas anotadas), ninguno usado en entrenamiento; siete campos en ubicaciones desconocidas y uno en otra parte de un campo conocido.

| Campo | Fotos | Plantas | Mediana de diametro | F1 | Sesgo del total | Error por foto |
|---|---|---|---|---|---|---|
| Remolacha, Bucy, primera fecha | 7 | 634 | 13 cm | 0,98 | correcto | 0,9 % |
| Remolacha, Bucy, segunda fecha | 6 | 558 | 24 cm | 0,96 | 4 % bajo | 4,3 % |
| Girasol, Riviere | 8 | 634 | 24 cm | 0,94 | 1 % alto | 3,5 % |
| Maiz, MatchPlant | 9 | 3.503 | 19 cm | 0,90 | 2 % alto | 2,1 % |
| Maiz, Menainville | 6 | 620 | 12 cm | 0,87 | 5 % bajo | 5,6 % |
| Girasol, Terres Inovia | 4 | 385 | 11 cm | 0,80 | 15 % bajo | 14,6 % |
| Maiz, Blois | 7 | 579 | 12 cm | 0,79 | 19 % bajo | 19,6 % |
| Maiz, Hermine | 4 | 542 | 8 cm | 0,67 | 30 % bajo | 30,3 % |

Resumen: F1 medio de 0,86 entre campos y error medio de conteo del 10 % por foto, que baja al 4 % tras calibrar con dos fotos contadas a mano por campo. No se han publicado resultados de benchmarks en la informacion disponible para comparaciones con otros modelos.

## Requisitos de hardware

- Inferencia en CPU: 0,2 s por imagen de 640x640 en un Ryzen 9 5900HS, con 150 MB de memoria; no necesita GPU.
- GPU: no se especifican recomendaciones; ONNXRuntime puede ejecutar el grafo en CPU o GPU, pero el modelo esta documentado para CPU.
- GPU de consumo: compatible con cualquier equipo mediante ONNXRuntime en CPU; no hay datos de aceleracion en RTX 4090, A100 o H100.
- Despliegue: ONNXRuntime en Python (ejemplo en la model card) o dentro de la aplicacion Nodoscope; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia: aproximadamente 0,2 s por imagen de 640x640 en CPU; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nodoscope/young-crops | no disponible (D-FINE S) | imagen 640x640, 2 mm/px recomendado | F1 medio 0,86 en 8 campos; error de conteo del 10 % | Apache-2.0 | Hugging Face, repo ONNX |
| ustc-community/dfine-small-coco (modelo base) | no disponible | imagen 640x640 | deteccion general COCO, no especializada en plantas | no disponible en la informacion | Hugging Face |
| D-FINE (implementacion original, Peterande) | varias tallas (S, M, L, X) | imagen 640x640 | COCO; no conteo de plantas jovenes | no disponible en la informacion | GitHub |
| Detectores especializados en conteo de plantas (Plant detection from UAVs, David et al.) | no disponible | imagenes UAV de alta resolucion | no disponible | CC BY 4.0 (datos) | Zenodo |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada; la comparativa se limita a la relacion de fine-tune con D-FINE S y a los datasets fuente.

## Limitaciones y advertencias

- Sesgo de conteo: en campos no vistos el conteo puede ser casi perfecto o quedarse un tercio por debajo; el autor recomienda contar a mano dos o tres fotos por campo antes de confiar en el resultado.
- Tamano minimo de planta: funciona con plantas separables de mas de unos 10 cm de diametro; en plantas de 6 a 8 cm detecta solo la mitad (caso del campo Hermine, F1 0,67 y error del 30 %).
- Resolucion de entrada: exige unos 2 mm por pixel; probado con 2,5 a 5 mm por pixel. Fotos oblicuas o de menor resolucion degradan el resultado.
- Confusion de especies: no indica que cultivo es cada planta y confunde algunas malas hierbas con cultivos.
- Cobertura geografica y de cultivos: entrenado solo con campos de Francia y uno de Estados Unidos, y solo con maiz, remolacha azucarera y girasol.
- Riesgo de falsos positivos y negativos derivado de la oclusion entre plantas y del umbral de confianza elegido (el ejemplo recomienda 0,6).
- Licencia Apache-2.0 permite uso comercial, pero si se usa en una publicacion deben citarse D-FINE, el trabajo sobre los tres cultivos y MatchPlant segun indica el autor.
- En produccion conviene usar la plantilla de Nodoscope y el ajuste con recuentos manuales; no se documentan garantias de rendimiento fuera de las condiciones descritas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nodoscope/young-crops
- Repositorio Nodoscope: https://github.com/nodoscope/nodoscope
- Plantilla de conteo de plantas: https://nodoscope.github.io/docs/templates/count-plants/
- Metodologia de benchmarks: https://nodoscope.github.io/docs/benchmarks/
- D-FINE (codigo): https://github.com/Peterande/D-FINE
- Paper D-FINE: https://doi.org/10.48550/arXiv.2410.13842
- Dataset de deteccion de plantas con UAV (David et al.): https://zenodo.org/records/4890370
- Dataset MatchPlant: https://doi.org/10.5281/zenodo.14856123
- Paper de los tres cultivos: https://doi.org/10.1101/2021.04.27.441631
- Paper MatchPlant: https://doi.org/10.1016/j.atech.2026.102421
