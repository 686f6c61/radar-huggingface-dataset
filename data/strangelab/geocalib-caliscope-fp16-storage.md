# strangelab/geocalib-caliscope-fp16-storage

## Resumen

`geocalib-caliscope-fp16-storage` es una version compacta en ONNX del modelo de estimacion de gravedad y calibracion de camara GeoCalib, empaquetada especificamente para su uso dentro de Caliscope 0.12.0. Lo publica el usuario `strangelab` como modelo derivado y cuantizado de `mprib/geocalib-fields-onnx`, el export ONNX determinista del autor original de Caliscope. No es un modelo de lenguaje: es una red neuronal de vision que estima la direccion "hacia arriba" (vertical) en imagenes de camaras ya calibradas focalmente.

El problema que resuelve es el tamano del fichero de pesos. La red "field" original ocupa 118,22 MB; esta version la reduce a 60,65 MB almacenando los pesos grandes en float16 y restaurandolos a float32 durante la computacion. Segun las mediciones del autor, la estimacion vertical resultante difiere como maximo 0,0024 grados respecto a los pesos originales en cuatro camaras de un rig calibrado con Qualisys, con un error frente a la referencia independiente de aproximadamente 0,8 a 1,8 grados en ambos formatos.

Su relevancia es practica: permite sustituir el fichero `geocalib_fields.onnx` dentro de una instalacion de Caliscope sin tocar codigo, reduciendo a la mitad la descarga del modelo en pipelines de captura de movimiento multi-camara.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de vision GeoCalib (modulo "field" para estimacion de gravedad), exportada a ONNX; no es un transformer de lenguaje |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | float16 para almacenamiento de pesos grandes, con restauracion a float32 para computo |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (fichero `geocalib_fields.onnx`, 60,65 MB) |

## Arquitectura y entrenamiento

El modelo es una exportacion ONNX determinista de la red GeoCalib de GeoCalib (cvg/GeoCalib), concretamente el modulo "field" de la red pinhole. GeoCalib aborda la calibracion de camara desde una perspectiva de optimizacion: en lugar de predecir parametros de camara de forma directa, la red estima un campo de direcciones de gravedad que un solver posterior explota junto con la calibracion focal existente para determinar cual es la direccion vertical de la escena.

Esta variante no reentrena la red: parte del export ONNX de `mprib/geocalib-fields-onnx` y aplica un reempaquetado de precision donde los pesos de mayor tamano se guardan en float16 y se convierten de vuelta a float32 en tiempo de ejecucion. El resultado es un grafo ONNX de 60,65 MB frente a los 118,22 MB del original, con una diferencia maxima de 0,0024 grados en la estimacion vertical sobre el conjunto de prueba del autor. No se dispone de informacion sobre datos de entrenamiento, numero de tokens o proceso de ajuste, ya que el modelo hereda el entrenamiento del GeoCalib original y esta ficha no documenta esos detalles.

## Capacidades

- Estimacion de la direccion vertical (gravedad) en imagenes de camaras con longitud focal conocida.
- Integracion directa con el solver de Caliscope 0.12.0 mediante la API Python `estimate_vertical`.
- Ejecucion en ONNX Runtime, con soporte para almacenamiento en float16 y computo en float32.
- Sustitucion drop-in del fichero de pesos original sin modificar el codigo de Caliscope.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues: es un modelo puramente de vision para calibracion.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Captura de movimiento multi-camara con Caliscope: sustituir el fichero `geocalib_fields.onnx` en la carpeta de modelos para reducir el tamano de descarga de 118,22 MB a 60,65 MB sin cambiar el pipeline de estimacion vertical.
- Despliegue en entornos con ancho de banda limitado: alojar el modelo en un servidor interno o en un rig de captura con conectividad reducida, donde ahorrar casi 60 MB por instalacion es relevante.
- Procesamiento por lotes de videos Pose2Sim: ejecutar `estimate_vertical` sobre grabaciones de varias camaras en un rig calibrado, aprovechando que el error frente a la referencia independiente (0,8 a 1,8 grados) es equivalente al de los pesos originales.
- Validacion de calibracion en laboratorio: usar la estimacion vertical como comprobacion cruzada de la orientacion de camaras en un rig calibrado con Qualisys u otro sistema de referencia.
- Contenedores y despliegues reproducibles: incluir el modelo en una imagen Docker o en un paquete de instalacion de Caliscope con un fichero de pesos mas ligero y verificable.
- Pruebas de regresion de software: comparar las salidas de esta version compacta con los pesos originales para detectar cambios en el solver de Caliscope entre versiones.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo en el model-index de la model card (no verificados):

| Metrica | Valor |
|---|---|
| Field network (MB) | 60,65 |
| Reference Field network (MB) | 118,22 |
| Largest vertical deviation from stock (degrees) | 0,0024 |
| Error frente a referencia independiente, ambos formatos | aproximadamente 0,8 a 1,8 grados |

Tarea evaluada: `camera-calibration`. Conjunto de prueba: `strangelab-caliscope-vertical`, descrito como "Strange Lab test — Caliscope 0.12.0 vertical estimation with known focal length. Four cameras on one calibrated rig." Fuente: "Strange Lab measurements and limitations".

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el fichero de pesos ocupa 60,65 MB, por lo que el consumo de memoria es bajo y cabe en cualquier GPU consumer.
- GPU recomendadas: no disponible; al ser un modelo ONNX de vision de ~60 MB, puede ejecutarse en CPU o en GPU consumer (por ejemplo, RTX 3060 o superiores) sin problemas.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con soporte ONNX Runtime, e incluso en CPU.
- Opciones de despliegue: ONNX Runtime dentro de Caliscope 0.12.0; el modelo se carga como fichero `geocalib_fields.onnx` en la carpeta `MODELS_DIR` de Caliscope.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tamano | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| `strangelab/geocalib-caliscope-fp16-storage` | 60,65 MB (ONNX) | Estimacion vertical con focal conocida (Caliscope) | apache-2.0 | Hugging Face |
| `mprib/geocalib-fields-onnx` | 118,22 MB (ONNX) | Estimacion vertical con focal conocida (Caliscope) | apache-2.0 | Hugging Face |
| GeoCalib original (cvg/GeoCalib) | no disponible | Calibracion de camara y gravedad | no disponible | GitHub |

La diferencia principal frente al modelo base es el tamano (60,65 MB frente a 118,22 MB) con una desviacion maxima de 0,0024 grados. No se dispone de comparativas con otros modelos de calibracion de camara en la informacion proporcionada.

## Limitaciones y advertencias

- Las mediciones de rendimiento (0,0024 grados de desviacion maxima y 0,8 a 1,8 grados de error frente a la referencia) estan declaradas por el autor y marcadas como no verificadas.
- La evaluacion cubre unicamente el camino de estimacion vertical con focal calibrada de Caliscope 0.12.0; no se documentan otros modos de uso.
- El conjunto de prueba se limita a cuatro camaras de un unico rig calibrado con Qualisys, por lo que la generalizacion a otros rigs o condiciones no esta demostrada.
- La sustitucion del fichero de pesos es manual: hay que localizar la carpeta de modelos de Caliscope y reemplazar `geocalib_fields.onnx`; el descargador oficial sigue apuntando a los pesos originales.
- No es un modelo de lenguaje: no tiene capacidades de texto, codigo, agentes ni multilingues, y no debe evaluarse con benchmarks como MMLU o HumanEval.
- La licencia apache-2.0 permite uso comercial, pero se recomienda revisar las referencias upstream incluidas en el paquete (GeoCalib y el export ONNX de Caliscope).
- No se dispone de informacion sobre sesgos, alucinacion o limitaciones de idioma, ya que el modelo no procesa texto.

## Enlaces

- Hugging Face: https://huggingface.co/strangelab/geocalib-caliscope-fp16-storage
- Modelo base ONNX: https://huggingface.co/mprib/geocalib-fields-onnx/tree/c4982590dedf8e532a37db7174289e90fa53b6a6
- GeoCalib y paper: https://github.com/cvg/GeoCalib
- Guia de scripting de Caliscope: https://mprib.github.io/caliscope/scripting/
- Videos de prueba y referencia Pose2Sim: https://github.com/perfanalytics/pose2sim/tree/main/Pose2Sim/Demo_SinglePerson
- Mediciones y limitaciones del autor: https://huggingface.co/strangelab/geocalib-caliscope-fp16-storage/blob/6e97150235a76997e6a0ae17b6958e017ba2000e/README.md
