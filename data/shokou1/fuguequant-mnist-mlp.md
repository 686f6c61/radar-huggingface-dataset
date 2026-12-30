# Shokou1/FugueQuant-MNIST-MLP

## Resumen

FugueQuant-MNIST-MLP es una version cuantizada del clasificador MLP de dacorvo/mnist-mlp, un modelo totalmente conectado para reconocimiento de digitos manuscritos de 28 × 28 pixeles en escala de grises. Lo publica el usuario Shokou1 en Hugging Face, pero el desarrollo tecnico pertenece al proyecto FugueQuant (repositorio ShokouP/FugueQuant, version v0.2), cuyo formato de archivo portable `.fq` permite almacenar los pesos en 141.401 bytes frente a los 1.077.824 bytes del `model.safetensors` original.

El modelo resuelve un unico problema: clasificacion de imagenes de digitos MNIST (10 clases). Su relevancia no reside en la capacidad predictiva, sino en ser un ejemplo autocontenido de cuantizacion reproducible: incluye comandos para descargar y verificar el digest SHA-256 del archivo, reconstruir el archivo `.fq` desde el checkpoint original y ejecutar la inferencia en CPU con Python 3.10+ y NumPy, sin GPU ni codigo remoto del modelo.

La cuantizacion es deliberadamente sin perdida controlada: el autor indica que la conversion altera la representacion de los pesos sin entrenamiento ni ejemplos de calibracion. Es, por tanto, un artefacto de demostracion e investigacion sobre formatos de pesos, no un clasificador listo para produccion. La extraccion de parametros no esta disponible en la informacion proporcionada: la model card no apunta una arquitectura MLP de tamaños de capa que permita derivar el numero exacto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MLP totalmente conectado (clasificador de imagenes 28 x 28 en escala de grises) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible (no es un modelo de texto; la entrada es una imagen fija de 28 x 28) |
| Tipos de cuantizacion | cuantizacion con codificador basado en roles incluido en FugueQuant (formato `.fq`); esquema numerico exacto no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin componente linguistico) |
| Licencia | apache-2.0 |
| Formato de pesos | `.fq` (archivo portable de FugueQuant, 141.401 bytes); el modelo base usa `safetensors` |

Datos adicionales del artefacto:

| Archivo | Tamano en bytes | SHA-256 |
|---|---:|---|
| `model.safetensors` (original) | 1.077.824 | `59dfd2968fc0c60192c8e41ecff29f9271ec625684c9c3368ceae4166d089aec` |
| `model.fq` (cuantizado) | 141.401 | `0e6fc66c8619c4739d9ff4be1db9407cc914c141ea2cc79df40673f83ecd853c` |

Tamano del repositorio declarado: 0.0 GB. Descargas: 0. Likes: 0. Creado y actualizado el 2026-12-30.

## Arquitectura y entrenamiento

La arquitectura es un perceptron multicapa (MLP) que actua como clasificador de digitos manuscritos sobre imagenes de 28 × 28 pixeles. La model card no detalla el numero de capas, el ancho de las capas ocultas, la funcion de activacion ni la normalizacion aplicada; unicamente confirma que es un clasificador totalmente conectado. El checkpoint de origen es dacorvo/mnist-mlp, fijado a la revision `7ed1e96d182395fd7380ea8495b9eb2364ce9dc1`.

La innovacion del artefacto no es el entrenamiento (heredado del checkpoint original, del que no consta ningun dato de dataset, epocas, tokens ni metodo de optimizacion), sino el proceso de cuantizacion. FugueQuant aplica un codificador basado en roles a los tensores del `model.safetensors` y genera un archivo `.fq` que contiene unicamente tensores, sin codigo ni calibracion. El proceso es con perdida: la model card lo declara explicitamente. No hay evidencia de RLHF, DPO ni ajuste fino posterior; el repositorio es una transformacion de formato reproducible mediante un comando que verifica el digest de entrada y el digest de referencia de la salida.

La ejecucion se realiza con las funciones NumPy especificas del modelo incluidas en `fuguequant/play.py`, que aceptan entradas personalizadas. El ejemplo integrado dibuja trazos con NumPy y puede clasificarlos de forma erronea, segun advierte el autor.

## Capacidades

- Clasificacion de imagenes de digitos manuscritos: entrada de 28 × 28 en escala de grises, salida de 10 clases (0-9).
- Inferencia en CPU con NumPy, sin GPU ni dependencias de codigo remoto del modelo.
- Formato de pesos portable (`.fq`) con verificacion de integridad SHA-256.
- Reproduccion del archivo cuantizado a partir del checkpoint original fijado por revision.
- Ejecucion de demostracion con entrada sintetica generada con NumPy.
- No soporta tool calling ni function calling.
- No es un modelo de agentes ni de razonamiento multi-paso.
- No tiene capacidad multilingue ni de generacion de texto, codigo, matematicas o audio.
- No dispone de modo de pensamiento ni de capacidades de vision general fuera de la clasificacion MNIST.

## Casos de uso

- Evaluacion de formatos de cuantizacion: sirve como banco de pruebas de tamano minimo para comparar la relacion de compresion (1.077.824 -> 141.401 bytes, aproximadamente 7,6x) y la perdida de precision del codificador basado en roles de FugueQuant antes de aplicarlo a modelos mayores.
- Integracion continua de pipelines de cuantizacion: el flujo de reconstruccion con verificacion de digests puede incluirse en tests de CI para detectar regresiones en el codificador o en el formato `.fq`.
- Inferencia embebida en entornos sin GPU: al ejecutarse solo con Python 3.10+ y NumPy y ocupar 141.401 bytes de pesos, cabe en dispositivos o contenedores con restricciones severas de memoria y sin acelerador.
- Docencia sobre cuantizacion de redes neuronales: el ejemplo autocontenido permite ilustrar la diferencia entre pesos en `safetensors` y cuantizados, el papel de los digests y la perdida asociada sin entrenamiento ni calibracion.
- Prototipado de lectores de digitos en formularios: con datos representativos y una evaluacion previa, podria usarse como primera aproximacion para reconocer digitos de 28 × 28 en una aplicacion de escritorio.
- Pruebas de portabilidad de formatos: valida que un archivo `.fq` generado en un entorno se puede reconstruir y verificar de forma determinista en otro entorno con las mismas herramientas.
- Demostraciones de inferencia minima: el comando `python -m fuguequant.play mlp mlp.fq --download` sirve para mostrar un ciclo completo de descarga, verificacion y ejecucion en entornos de formacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No constan metricas de precision o exactitud sobre el conjunto MNIST (test set), tampoco valores de latencia o throughput. El autor advierte que las identidades de clase del ejemplo ilustran unicamente la ejecucion y que, antes de cualquier despliegue, hay que evaluar sobre datos representativos.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB de VRAM; la inferencia declarada se ejecuta en CPU. El archivo de pesos ocupa 141.401 bytes.
- GPU recomendadas: no aplica; no se requiere GPU de ningun tipo.
- Cabe en GPU consumer: si, cualquier GPU o incluso CPU optaria; no es un requisito.
- Requisitos de software: Python 3.10+, NumPy y el paquete `fuguequant` v0.2 (`pip install "fuguequant @ git+https://github.com/ShokouP/FugueQuant.git@v0.2"`). Para reconstruir el archivo tambien se necesitan `safetensors` y `ml_dtypes`.
- Opciones de despliegue: no constan integraciones con vLLM, llama.cpp, Ollama ni TGI; el metodo documentado es la ejecucion con `fuguequant` y funciones NumPy del proyecto.
- Latencia y throughput estimados: no disponibles. Por el tamano del modelo se espera ejecucion en milisegundos en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Formato de pesos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FugueQuant-MNIST-MLP (Shokou1) | no disponible | imagen 28 x 28 | `.fq` (141.401 B) | Apache-2.0 | repositorio Hugging Face con 0 descargas |
| dacorvo/mnist-mlp (modelo base) | no disponible | imagen 28 x 28 | `safetensors` (1.077.824 B) | Apache-2.0 | repositorio publico en Hugging Face, revision fijada |
| Otros clasificadores MLP de MNIST publicados | no disponible | imagen 28 x 28 | no disponible | variable | no disponible |

No se dispone de datos de rendimiento comparativo entre estas opciones; la unica diferencia medible documentada es el tamano del archivo de pesos y la presencia de mecanismos de verificacion por digest en el artefacto cuantizado.

## Limitaciones y advertencias

- La conversion es con perdida: la representacion de los pesos cambia sin entrenamiento ni calibracion, por lo que la precision del clasificador puede degradarse respecto al checkpoint original y no esta cuantificada.
- El ejemplo integrado genera trazos con NumPy y puede misclasificarlos, tal como advierte la model card; no debe usarse como prueba de calidad.
- No hay resultados de evaluacion sobre MNIST publicados en este repositorio, por lo que no puede asumirse ningun nivel de exactitud.
- El modelo solo reconoce digitos de 28 × 28 en escala de grises; no generaliza a otras resoluciones, color ni tareas de vision.
- El archivador `.fq` solo contiene tensores; la carga requiere las funciones NumPy especificas del proyecto FugueQuant, lo que introduce dependencia de una version concreta (v0.2) del paquete.
- No consta soporte de cuantizacion alternativa (GGUF, ONNX, etc.) para este artefacto.
- Sesgos conocidos: no disponibles; el dataset MNIST es de digitos manuscritos y no se ha documentado ninguna analisis de sesgo por estilo de escritura, origen o demografia.
- Riesgo de alucinacion: no aplica en sentido estricto por no ser un modelo generativo, pero si existe riesgo de clasificar erróneamente una entrada con seguridad alta al no haber calibracion.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion; la model card remite a `LICENSE` y `NOTICE` para atribucion y cambios. Debe conservarse el aviso de modificacion respecto al modelo base.
- Para produccion: no se recomienda desplegar sin evaluar primero sobre un conjunto representativo de digitos reales y verificar el efecto de la cuantizacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Shokou1/FugueQuant-MNIST-MLP
- Modelo base: https://huggingface.co/dacorvo/mnist-mlp
- Checkpoint original fijado: https://huggingface.co/dacorvo/mnist-mlp/tree/7ed1e96d182395fd7380ea8495b9eb2364ce9dc1
- Archivo original `model.safetensors`: https://huggingface.co/dacorvo/mnist-mlp/resolve/7ed1e96d182395fd7380ea8495b9eb2364ce9dc1/model.safetensors
- Codigo y ejemplos de FugueQuant: https://github.com/ShokouP/FugueQuant
- Tutorial paso a paso: https://github.com/ShokouP/FugueQuant/blob/v0.2/docs/TUTORIAL.md
- Tutorial en chino: https://github.com/ShokouP/FugueQuant/blob/v0.2/docs/TUTORIAL.zh-CN.md
- Funciones NumPy de inferencia: https://github.com/ShokouP/FugueQuant/blob/v0.2/fuguequant/play.py
