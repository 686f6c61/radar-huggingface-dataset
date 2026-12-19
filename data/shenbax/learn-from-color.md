# shenbax/learn-from-color

## Resumen

Learn from Color, Deploy without it es un modelo de segmentacion open-vocabulary de nubes de puntos LiDAR desarrollado por shenbax (K. Shenbagaraj). El modelo toma un unico escaneo LiDAR calibrado (rango y reflectividad) junto con consultas de texto del usuario y predice mascaras independientes sobre una rejilla angular de 128 x 1.024. El objetivo es permitir segmentacion semantica abierta en robotica sin depender de etiquetas de color en despliegue, de ahi el nombre.

El checkpoint publicado es el estudiante congelado empleado en la evaluacion de transferencia de cinco clases del articulo asociado. Incorpora pesos de Meta DINOv3 y utiliza embeddings de consulta generados con SigLIP2 giant-opt patch16-384. Se distribuye como un unico fichero TorchScript (`learn-from-color.pt`) que incluye red, parametros y embeddings de prompt integrados, con ejecucion en BF16 sobre CUDA.

Su relevancia radica en que aborda la segmentacion LiDAR open-vocabulary, una tarea dificil por la escasez de anotaciones y la variabilidad de sensores, y lo hace con un modelo compacto (repo de 1,8 GB) y un protocolo de evaluacion reproducible en tres datasets publicos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal TorchScript (estudiante) sobre rejilla angular 128 x 1.024; incorpora pesos DINOv3 y embeddings SigLIP2 para consultas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada: un escaneo LiDAR calibrado; rejilla 128 x 1.024) |
| Tipos de cuantizacion | no disponible (ejecucion BF16 en CUDA) |
| Idiomas soportados | no disponible (consultas de texto en lenguaje natural; idioma no especificado) |
| Licencia | other (license_name: dinov3, con LICENSE.md adjunto) |
| Formato de pesos | TorchScript (`learn-from-color.pt`) |

## Arquitectura y entrenamiento

El modelo es un estudiante congelado que opera sobre una representacion angular de 128 x 1.024, tomando como entrada rango calibrado y reflectividad de un unico escaneo LiDAR. Predice mascaras independientes por consulta de texto, permitiendo que las consultas se solapen. Las consultas novedosas se codifican mediante SigLIP2 giant-opt patch16-384 (revision `a713301b217d38485fb2204c808367d10bc3cc40`) y el estudiante incorpora pesos de Meta DINOv3. El fichero exportado integra red, parametros y embeddings de prompt.

El entrenamiento sigue el paradigma "learn from color, deploy without it": se emplea informacion de color durante el aprendizaje y se prescinde de ella en despliegue. El checkpoint corresponde al estudiante congelado usado en la evaluacion compartida de cinco clases del articulo. La procedencia del checkpoint es `b0fff7bbea0aa4900e5020fe29f2bce2a62f4e0e66411244970290c66882ffe9`. No se dispone de datos sobre numero de tokens, composicion del dataset ni uso de RLHF/DPO.

## Capacidades

- Segmentacion open-vocabulary de nubes de puntos LiDAR mediante consultas de texto.
- Prediccion de mascaras independientes y solapables sobre rejilla angular 128 x 1.024.
- Procesamiento de un unico escaneo calibrado con rango y reflectividad.
- Ejecucion en BF16 sobre CUDA.
- Exportacion serializada en TorchScript con embeddings de prompt integrados.
- No se documentan capacidades de generacion de texto, codigo, matematicas, vision 2D, tool calling ni agentes.

## Casos de uso

- Segmentacion semantica en robotica movil: el modelo permite consultar objetos por texto (por ejemplo, "vehiculo" o "peaton") sobre escaneos LiDAR en tiempo de ejecucion sin reentrenamiento, gracias a su naturaleza open-vocabulary.
- Percepcion en vehiculos autonomos: con un unico escaneo calibrado y ejecucion BF16 en CUDA, puede integrarse en pipelines de percepcion para generar mascaras por clase consultada en rejillas angulares de 128 x 1.024.
- Transferencia entre sensores y datasets: el protocolo de cinco clases evaluado en PandaSet, GOOSE y SemanticPOSS indica que el modelo puede reutilizarse en dominios con formatos de grabacion distintos, util cuando no se dispone de anotaciones propias.
- Anotacion asistida de datos LiDAR: las mascaras open-vocabulary pueden servir como preetiquetado para acelerar la creacion de datasets de segmentacion.
- Analisis de escenas en interiores y exteriores: las consultas de texto permiten adaptar la taxonomia sin reentrenar, adecuado para estudios con clases cambiantes.
- Prototipado en investigacion: el fichero TorchScript unico con embeddings integrados facilita la reproduccion de la evaluacion de cinco clases del articulo.
- Integracion en clientes de inferencia: el cliente descarga por separado los ficheros de SigLIP2, lo que permite desplegar el estudiante con dependencias externas controladas.

## Benchmarks y rendimiento

Resultados publicados en la model card bajo el protocolo de evaluacion de cinco clases (mIoU):

| Dataset | mIoU (5 clases) |
|---|---|
| PandaSet | 71,30 % |
| GOOSE | 55,13 % |
| SemanticPOSS | 59,09 % |

Pruebas de humo de formato de grabacion (tres pruebas, tres consultas cada una): la exportacion serializada difiere de la implementacion de investigacion en como maximo 0,0063 en puntuacion sigmoide, y hasta 4 de 393.216 decisiones de umbral por fotograma cambian a 0,5. Estas cifras describen la evaluacion de cinco clases y no miden la precision con prompts arbitrarios.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 1,8 GB y la ejecucion es en BF16 sobre CUDA.
- GPU recomendadas: no disponible; se requiere CUDA por la ejecucion BF16.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: ejecucion via TorchScript en CUDA; el cliente de inferencia descarga por separado los ficheros de SigLIP2 giant-opt patch16-384.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- Las cifras de mIoU corresponden a la evaluacion de cinco clases y no miden la precision con prompts arbitrarios.
- Objetos finos, retornos dispersos y configuraciones de sensor no familiares pueden degradar la calidad de las mascaras.
- El modelo acepta un unico escaneo calibrado; no se documenta soporte multi-escaneo ni temporal.
- La licencia es "other" con license_name dinov3 y LICENSE.md adjunto; deben revisarse las restricciones de uso comercial derivadas de los pesos DINOv3 y de SigLIP2.
- El cliente de inferencia depende de la descarga externa de ficheros SigLIP2 en una revision concreta, lo que introduce una dependencia de red y de version.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion en consultas de texto.
- El modelo no genera texto ni codigo; su uso esta restringido a segmentacion de nubes de puntos.

## Enlaces

- Hugging Face: https://huggingface.co/shenbax/learn-from-color
- Proyecto y articulo: https://k-shenbagaraj.github.io/learn-from-color/
- Grabaciones Ouster: https://k-shenbagaraj.github.io/learn-from-color/data/
- Codigo: https://github.com/k-shenbagaraj/learn-from-color
- Revision de SigLIP2 referenciada: `a713301b217d38485fb2204c808367d10bc3cc40`
