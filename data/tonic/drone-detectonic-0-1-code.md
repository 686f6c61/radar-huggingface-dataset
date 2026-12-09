# Tonic/drone-detectonic-0.1-code

## Resumen

drone-detectonic-0.1-code es un modelo publicado en Hugging Face por el usuario Tonic bajo el identificador `Tonic/drone-detectonic-0.1-code`. Por la nomenclatura del repositorio y los formatos de pesos incluidos (TensorFlow/Keras, TFLite y ONNX), se trata presumiblemente de un modelo de deteccion de drones orientado a despliegue en dispositivos, aunque no se dispone de documentacion oficial que lo confirme. El repositorio tiene un tamano de 59,1 GB, lo que sugiere la presencia de multiples artefactos de pesos y posiblemente checkpoints intermedios o variantes exportadas.

El modelo esta alojado con acceso restringido (gated), por lo que es necesario aceptar condiciones en Hugging Face antes de poder descargarlo. No se ha publicado informacion sobre la arquitectura interna, el numero de parametros, la longitud de contexto ni los datos de entrenamiento. La busqueda web realizada no devuelve ningun resultado relacionado con este modelo concreto: los enlaces encontrados corresponden a entidades homonimas sin relacion (la plataforma medica Tonic App, el centro de neuroimagen ToNIC de Inserm y la bebida agua tonica).

Por tanto, esta ficha se limita a documentar los metadatos disponibles en Hugging Face y a marcar explicitamente como "no disponible" cualquier dato tecnico no confirmado. No debe interpretarse ningun apartado como una especificacion verificada del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo incluye artefactos TFLite y ONNX, que suelen implicar optimizaciones de cuantizacion, pero no se especifica) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | TensorFlow/Keras (tf-keras), TFLite y ONNX |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo. La libreria declarada es `tf-keras`, y los tags del repositorio incluyen `tflite` y `onnx`, lo que indica que el modelo se distribuye en formato TensorFlow/Keras junto con exportaciones a TensorFlow Lite (orientadas a inferencia en movil y edge) y a ONNX (orientadas a interoperabilidad con runtimes como ONNX Runtime). Esta combinacion es habitual en modelos de vision por computador pensados para despliegue en produccion, pero no confirma que se trate de un modelo de vision ni de ninguna arquitectura concreta.

No hay datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni innovaciones tecnicas. El nombre del repositorio sugiere una tarea de deteccion de drones, pero no se dispone de model card, paper ni documentacion que lo verifique.

## Capacidades

- No se ha publicado una descripcion oficial de las capacidades del modelo.
- El nombre del repositorio sugiere deteccion de drones, presumiblemente sobre imagen o audio, pero no esta confirmado.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

Dado que no se dispone de documentacion sobre la tarea, las entradas o las salidas del modelo, no es posible enumerar casos de uso concretos y verificables. Cualquier aplicacion practica que se propusiera seria especulativa. Los unicos elementos objetivos son:

- Despliegue en dispositivos edge mediante la exportacion TFLite incluida en el repositorio, si el modelo resulta ser de vision o audio y el artefacto TFLite corresponde a la variante operativa.
- Integracion en pipelines con ONNX Runtime mediante el artefacto ONNX, sujeto a la misma incertidumbre sobre la tarea.
- Evaluacion interna por parte de terceros que acepten las condiciones de acceso y puedan inspeccionar la model card y los archivos del repositorio.

Para el resto de escenarios (deteccion de drones en vigilancia, monitorizacion de espacio aereo, sistemas anti-dron, etc.) no hay informacion que permita confirmar que el modelo sea adecuado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible, al desconocerse el numero de parametros y la arquitectura.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el repositorio incluye artefactos TFLite (TensorFlow Lite, para movil y edge) y ONNX (ONNX Runtime). Tambien es posible cargar los pesos Keras con TensorFlow. No se confirma compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos de lenguaje y no encajan con los formatos publicados.
- Latencia y throughput estimados: no disponible.
- Nota: el repositorio ocupa 59,1 GB, un tamano considerable que conviene tener en cuenta para el almacenamiento antes de descargarlo.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables porque no se ha podido determinar la tarea, el tamano ni la arquitectura de este modelo.

## Limitaciones y advertencias

- Ausencia total de model card y documentacion: no se puede verificar la tarea, las entradas, las salidas ni el rendimiento.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar; las condiciones concretas no estan disponibles en la informacion proporcionada.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido. No debe utilizarse en produccion sin aclarar este punto.
- Riesgo de alucinacion y sesgos: no evaluable sin documentacion ni resultados de evaluacion.
- El nombre del repositorio sugiere deteccion de drones, pero no hay confirmacion oficial; no debe asumirse esa funcionalidad.
- La busqueda web no arroja resultados relacionados: los enlaces encontrados corresponden a entidades homonimas sin relacion con el modelo.
- El tamano del repositorio (59,1 GB) implica un coste de almacenamiento y descarga significativo.

## Enlaces

- Hugging Face: https://huggingface.co/Tonic/drone-detectonic-0.1-code
- No se han encontrado papers, blogs, repositorios ni demos relacionados en la busqueda web realizada.
