# novetic/pixel-i1

## Resumen

Novetic Pixel i1 es un generador condicional de imagenes en escala de grises de 8 x 8 pixeles que sintetiza digitos manuscritos a partir de un digito objetivo y una semilla. Lo desarrolla novetic y se publica como lanzamiento de investigacion 1.0 bajo licencia Apache 2.0. No es un modelo de lenguaje ni un transformer: el autor lo describe como un generador que utiliza ocho componentes gaussianos aprendidos por digito con covarianza regularizada.

El modelo resuelve una tarea muy acotada: muestrear una rejilla de 8 x 8 con intensidades de 0 a 16 correspondiente a un digito solicitado, de forma reproducible mediante semilla. No acepta prompts de texto, no produce fotografias y no ofrece pipeline de Transformers ni demo alojada; la inferencia se realiza con codigo local propio incluido en el repositorio.

Su relevancia es limitada y de caracter experimental: el propio autor advierte que la evaluacion mide la legibilidad para un clasificador, no la calidad visual para personas, y que el proxy de reconocimiento no demuestra calidad de imagen, privacidad ni novedad. El paquete se distribuye con codigo de inferencia y entrenamiento propio y depende de datos del repositorio UCI Optical Recognition of Handwritten Digits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Generador condicional con ocho componentes gaussianos aprendidos por digito y covarianza regularizada; no es un transformer ni un modelo de lenguaje |
| Parametros totales | 332.880 (metadatos del Hub); el autor no detalla el desglose por componente |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; no procesa texto ni secuencias |
| Tipos de cuantizacion | No disponible; los pesos se distribuyen en safetensors |
| Idiomas soportados | No disponible; el modelo no procesa lenguaje natural |
| Licencia | Apache 2.0 (codigo y pesos); los datasets originales conservan sus propias licencias |
| Formato de pesos | safetensors, con codigo de inferencia local en Python (model.py) |

## Arquitectura y entrenamiento

La arquitectura no es un transformer ni un modelo autorregresivo. Segun la model card, se trata de un generador condicional que muestrea digitos en escala de grises de 8 x 8 con intensidades entre 0 y 16, usando ocho componentes gaussianos aprendidos por digito con covarianza regularizada. La salida es una rejilla numerica de 8 x 8, no una imagen de alta resolucion ni una fotografia.

El entrenamiento se realizo sobre 3.823 ejemplos de `optdigits.tra` del dataset Optical Recognition of Handwritten Digits de UCI (Alpaydin y Kaynak, CC BY 4.0), reservando `optdigits.tes` como split de referencia separado. El codigo de entrenamiento se incluye en el repositorio (`model.py` y `requirements.txt`), verifica los datos y se niega a sobrescribir pesos existentes; las ejecuciones de referencia usaron dos hilos de OpenBLAS y OpenMP en CPU. No se mencionan RLHF, DPO ni tecnicas de alineacion, y no se indica el numero de tokens ni de pasos de entrenamiento.

## Capacidades

- Generacion condicional de digitos manuscritos en rejillas de 8 x 8 pixeles en escala de grises, con intensidades de 0 a 16.
- Reproducibilidad mediante semilla: la misma semilla produce la misma rejilla.
- Generacion de 1.000 rejillas distintas en el rango de semillas 1000-1999, segun la evaluacion del autor.
- No acepta prompts de texto ni produce fotografias.
- No dispone de tool calling, function calling, soporte de agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues ni de vision, audio o thinking mode.
- La model card menciona ejemplos de audio que requieren un `digit.wav` propio, pero no se documenta una capacidad de audio del modelo.

## Casos de uso

- Generacion de datos sinteticos para pruebas de pipelines de vision: el modelo puede producir rejillas de 8 x 8 etiquetadas por digito para validar clasificadores o preprocesados sin depender de imagenes reales.
- Aumento de datos en experimentos docentes: con 1.000 rejillas distintas documentadas, sirve para ampliar conjuntos pequenos en practicas de aprendizaje automatico sobre digitos.
- Pruebas de reproducibilidad de muestreo: al ser determinista por semilla, permite verificar que un pipeline de inferencia devuelve siempre la misma salida para una entrada dada.
- Validacion de clasificadores de referencia: el autor usa un clasificador de tres vecinos sobre MNIST convertido para medir legibilidad (868 de 1.000 aciertos), por lo que el modelo puede emplearse como generador de casos de prueba para evaluar clasificadores propios.
- Experimentos de generacion condicional en entornos sin GPU: la inferencia es local en CPU con Python 3.12 y dependencias ligeras, adecuada para aulas o laboratorios con recursos limitados.
- Estudio de modelos generativos no neuronales: como generador gaussiano condicional, sirve para comparar enfoques parametricos frente a redes generativas en tareas de baja dimension.
- Integracion en scripts de investigacion: el paquete no requiere servicio alojado ni clave de API, por lo que se puede invocar desde scripts locales mediante `from model import generate`.

## Benchmarks y rendimiento

| Evaluacion | Resultado | Notas |
|---|---|---|
| Clasificador de tres vecinos sobre 1.797 filas de referencia UCI (semillas 0-499) | 495 de 500 reconocidos | 500 rejillas distintas, sin coincidencias exactas con el entrenamiento |
| Clasificador de tres vecinos sobre 10.000 ejemplos MNIST convertidos (semillas 1000-1999) | 868 de 1.000 reconocidos | 1.000 rejillas distintas |
| Conversion anterior con estiramiento cuadrado sobre el split de test de MNIST | 594 de 1.000 reconocidos | El reconocimiento depende del preprocesado de referencia |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo tiene 332.880 parametros y la inferencia de referencia se ejecuto en CPU.
- GPU recomendadas: no disponible; el autor no documenta requisitos de GPU.
- Cabe en GPU de consumo: si, por el tamano reducido del modelo, aunque no se especifican modelos concretos.
- Opciones de despliegue: inferencia local con Python 3.12 y las dependencias de `requirements.txt`; no se ofrece pipeline de Transformers, demo alojada ni integracion con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles; las ejecuciones de referencia usaron dos hilos de OpenBLAS y OpenMP en CPU.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (generadores gaussianos condicionales de digitos en 8 x 8) ni datos de rendimiento de alternativas.

## Limitaciones y advertencias

- La evaluacion mide legibilidad para un clasificador, no calidad visual para personas; el propio autor lo advierte de forma explicita.
- El proxy de reconocimiento no demuestra calidad de imagen, privacidad ni novedad.
- La salida es una rejilla de 8 x 8 con intensidades de 0 a 16; no es una imagen de alta resolucion ni una fotografia.
- No acepta prompts de texto, por lo que no sirve para tareas de lenguaje natural.
- El reconocimiento depende del preprocesado de referencia: con una conversion distinta (estiramiento cuadrado sobre el split de test de MNIST) el resultado baja de 868 a 594 aciertos sobre 1.000.
- Los pesos distribuidos usan solo datos de UCI; no se incluyen imagenes de MNIST en el paquete.
- El paquete usa codigo de inferencia local propio y no proporciona demo alojada ni pipeline de Transformers.
- Licencia Apache 2.0 para codigo y pesos, pero los datasets originales conservan sus propias licencias (UCI CC BY 4.0; MNIST con su licencia correspondiente).
- El modelo tiene 0 descargas y 0 likes en el Hub en el momento de la consulta, y el repositorio ocupa 0.0 GB, lo que sugiere un lanzamiento muy reciente y sin validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/novetic/pixel-i1
- Notas de lanzamiento: https://huggingface.co/novetic/pixel-i1/blob/main/RELEASE_NOTES.md
- Archivos y versiones: https://huggingface.co/novetic/pixel-i1/tree/main
- Dataset UCI Optical Recognition of Handwritten Digits: https://doi.org/10.24432/C50P49
- Descarga del dataset UCI: https://archive.ics.uci.edu/static/public/80/optical+recognition+of+handwritten+digits.zip
- Imagenes MNIST: https://ossci-datasets.s3.amazonaws.com/mnist/train-images-idx3-ubyte.gz
- Etiquetas MNIST: https://ossci-datasets.s3.amazonaws.com/mnist/train-labels-idx1-ubyte.gz
