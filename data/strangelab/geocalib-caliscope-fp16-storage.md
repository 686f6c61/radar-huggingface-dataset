# strangelab/geocalib-caliscope-fp16-storage

## Resumen

`strangelab/geocalib-caliscope-fp16-storage` es un grafo ONNX compacto de 60,65 MB que sustituye a la red de campos de 118,22 MB utilizada por Caliscope 0.12.0 para la estimacion de la direccion vertical (gravedad) en procesos de calibracion de camaras. El modelo deriva del export ONNX deterministico de la red pinhole de GeoCalib publicado por el autor de Caliscope (`mprib/geocalib-fields-onnx`) y ha sido reempaquetado por el usuario strangelab almacenando los pesos de mayor tamano en float16 y restaurandolos a float32 durante el computo.

La relevancia de esta variante es practica: reduce aproximadamente a la mitad el espacio en disco del modelo original sin alterar de forma medible el resultado de la estimacion. Segun la model card, sobre cuatro videos Pose2Sim capturados con una plataforma calibrada Qualisys, las estimaciones compacta y original difirieron como maximo 0,0024 grados entre las cuatro camaras, con un error de entre 0,8 y 1,8 grados frente a la referencia independiente.

No se trata de un modelo de lenguaje ni de un modelo generativo: es una red neuronal especializada en vision por computador para calibracion de camaras, empaquetada como artefacto ONNX listo para integrarse en el ecosistema Caliscope. El repositorio ocupa 0,1 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal GeoCalib (pinhole) exportada a ONNX; pesos grandes almacenados en float16 y restaurados a float32 en computo |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | Almacenamiento float16 con computo en float32 |
| Idiomas soportados | no aplica |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`geocalib_fields.onnx`) |

## Arquitectura y entrenamiento

El modelo es una exportacion ONNX de la red de campos de GeoCalib, un sistema de calibracion de camaras basado en optimizacion differentiable que estima parametros intrinsecos y la direccion de la gravedad a partir de una sola imagen. La variante aqui publicada corresponde a la red pinhole utilizada por Caliscope para la ruta de estimacion vertical con focales ya calibradas. No se dispone de informacion sobre el numero de parametros, el volumen de datos de entrenamiento ni la composicion del dataset en la informacion proporcionada.

La innovacion tecnica de este artefacto concreto es el esquema de almacenamiento mixto: los tensores de mayor tamano se guardan en float16 para reducir el peso del fichero de 118,22 MB a 60,65 MB, y se convierten a float32 antes de las operaciones, de modo que el computo se mantiene en precision completa. El export original procede del autor de Caliscope y es deterministico. No consta informacion sobre RLHF, DPO ni tecnicas de decodificacion especulativa, que no aplican a este tipo de modelo.

## Capacidades

- Estimacion de la direccion vertical (gravedad) en imagenes de calibracion de camaras.
- Estimacion de parametros intrinsecos de camara en el marco de GeoCalib (red pinhole).
- Integracion directa con la API `estimate_vertical` de Caliscope 0.12.0.
- Ejecucion via ONNX Runtime, sin dependencia de frameworks de deep learning completos.
- Compatibilidad con el flujo de calibracion multi-camara de Caliscope.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo de lenguaje.
- No dispone de modo thinking, vision general, audio ni generacion de texto.

## Casos de uso

- Calibracion de plataformas multi-camara en captura de movimiento: el modelo estima la direccion vertical de cada camara a partir de las focales ya calibradas, integrandose en el pipeline de Caliscope para rigs de varias camaras.
- Analisis biomecanico con Pose2Sim: al reducir el peso del artefacto a la mitad, se simplifica el despliegue en entornos donde el espacio de almacenamiento o el ancho de banda de distribucion es limitado.
- Despliegue en contenedores o imagenes Docker de calibracion: el fichero ONNX de 60,65 MB se incorpora facilmente a imagenes ligeras que ejecutan Caliscope con ONNX Runtime.
- Validacion cruzada de calibraciones: la baja discrepancia (maximo 0,0024 grados) frente a los pesos originales permite sustituir el modelo sin recalibrar ni reajustar umbrales del solver.
- Procesado por lotes de videos de calibracion: la inferencia ONNX puede ejecutarse en CPU o GPU dentro de pipelines automatizados que procesan conjuntos de videos de referencia.
- Reproducibilidad en investigacion: al ser un export deterministico con licencia Apache 2.0, facilita la replicacion de experimentos de calibracion en publicaciones y auditorias.
- Entornos con restricciones de descarga: el menor tamano del fichero reduce el coste de distribucion a equipos remotos o de campo.

## Benchmarks y rendimiento

La model card reporta una validacion sobre cuatro videos Pose2Sim de una plataforma calibrada con Qualisys:

| Metrica | Resultado |
|---|---|
| Diferencia maxima compacto vs. original (4 camaras) | 0,0024 grados |
| Error frente a referencia independiente (ambos formatos) | 0,8 a 1,8 grados |
| Tamano del fichero compacto | 60,65 MB |
| Tamano del fichero original | 118,22 MB |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el fichero ONNX ocupa 60,65 MB, por lo que la huella de memoria es muy reducida y compatible con practicamente cualquier GPU.
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime (CUDA); tambien funciona en CPU.
- Cabe en GPU de consumo: si, en cualquier GPU consumer moderna e incluso en equipos sin GPU dedicada mediante ejecucion en CPU.
- Opciones de despliegue: ONNX Runtime (via Caliscope 0.12.0), integracion mediante el downloader de Caliscope o instalacion manual del fichero en `MODELS_DIR`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Tamano | Licencia | Uso |
|---|---|---|---|---|
| strangelab/geocalib-caliscope-fp16-storage | ONNX fp16/float32 | 60,65 MB | Apache 2.0 | Caliscope (vertical con focales calibradas) |
| mprib/geocalib-fields-onnx | ONNX float32 | 118,22 MB | no disponible en la informacion | Caliscope (modelo base original) |
| GeoCalib (cvg/GeoCalib) | Red original (PyTorch) | no disponible | no disponible en la informacion | Calibracion general de camaras |

La comparativa se limita al linaje directo del modelo, ya que no se dispone de datos de otras alternativas especializadas en la misma tarea dentro de la informacion proporcionada.

## Limitaciones y advertencias

- La validacion reportada cubre unicamente la ruta de estimacion vertical con focales calibradas; no se ha verificado el comportamiento en otras rutas de calibracion.
- El error frente a la referencia independiente (0,8 a 1,8 grados) es el mismo que el del modelo original, por lo que la sustitucion no mejora la precision, solo reduce el tamano.
- El instalador oficial de Caliscope sigue apuntando a los pesos originales; la sustitucion requiere instalar el fichero manualmente en `MODELS_DIR` con el nombre `geocalib_fields.onnx`.
- Si se restaura el modelo original o se elimina el reemplazo, es necesario volver a ejecutar la estimacion vertical.
- No se dispone de informacion sobre sesgos, riesgos de alucinacion (no aplica a un modelo de vision) ni limitaciones de idioma.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base y de GeoCalib upstream antes de redistribuir.
- El repositorio no registra descargas ni likes, por lo que no existe evidencia de uso en produccion por parte de la comunidad.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/strangelab/geocalib-caliscope-fp16-storage)
- [Modelo base ONNX (mprib/geocalib-fields-onnx)](https://huggingface.co/mprib/geocalib-fields-onnx/tree/c4982590dedf8e532a37db7174289e90fa53b6a6)
- [GeoCalib y paper (GitHub cvg/GeoCalib)](https://github.com/cvg/GeoCalib)
- [Guia de scripting de Caliscope](https://mprib.github.io/caliscope/scripting/)
- [Videos de prueba y referencia Pose2Sim](https://github.com/perfanalytics/pose2sim/tree/main/Pose2Sim/Demo_SinglePerson)
