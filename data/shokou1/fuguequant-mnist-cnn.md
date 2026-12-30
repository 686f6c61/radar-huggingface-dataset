# Shokou1/FugueQuant-MNIST-CNN

## Resumen

FugueQuant-MNIST-CNN es un checkpoint cuantizado del modelo `cmaeti/mnist-cnn`, una red convolucional para clasificacion de digitos manuscritos en imagenes de 28 x 28 pixeles en escala de grises (MNIST). Lo publica el usuario Shokou1 como ejemplo de aplicacion del formato de archivo portable FugueQuant, que empaqueta los pesos en un unico fichero de 613.987 bytes (frente a los 4.800.128 bytes del `mnist-cnn.safetensors` original) y permite ejecutar la inferencia en CPU con Python 3.10+ y NumPy, sin codigo remoto ni GPU.

El modelo hereda la arquitectura CNN del checkpoint base y no incorpora entrenamiento adicional: la conversion aplicada por FugueQuant es lossy y cambia unicamente la representacion de los pesos, sin recalibracion ni ejemplos de calibracion. Su relevancia es practica y demostrativa: sirve como referencia minima para validar el pipeline de cuantizacion FugueQuant de extremo a extremo (descarga, verificacion SHA-256, ejecucion del ejemplo sintetico y reconstruccion desde el original). El repositorio tiene 0 descargas y 0 likes en el momento de la consulta y un tamano de 0.0 GB declarado por Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (red convolucional para clasificacion de imagenes 28 x 28 en escala de grises) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | FugueQuant (archivo `.fq` con codificador por roles; cuantizacion con perdida) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | FugueQuant `.fq` (fichero unico); el original esta en safetensors |

Datos adicionales verificables: el fichero `model.fq` ocupa 613.987 bytes (SHA-256 `2883094eeea67104b2111fb9d2541fc8ed8edafdd077d74dc8a42490274a8a9b`) y el `mnist-cnn.safetensors` original de `cmaeti/mnist-cnn` ocupa 4.800.128 bytes (SHA-256 `ee8326a4b31466822379c10921f77d2e56dc6dea6a35fc2c49230e3393ae00e2`). La reduccion de tamano es de aproximadamente 7,8x.

## Arquitectura y entrenamiento

La arquitectura corresponde al checkpoint base `cmaeti/mnist-cnn`, una red convolucional disenada para clasificar digitos manuscritos de 28 x 28 pixeles monocromo. No hay informacion disponible sobre el numero de capas, canales, kernel sizes ni hiperparametros de entrenamiento en la informacion proporcionada.

El proceso de cuantizacion FugueQuant no realiza entrenamiento ni usa ejemplos de calibracion: toma los tensores del `safetensors` original y aplica un codificador generico basado en roles ("default role-based encoder"). El archivo resultante contiene unicamente tensores, sin codigo de modelo; la ejecucion requiere las funciones NumPy especificas de FugueQuant incluidas en `fuguequant/play.py`. El flujo de reconstruccion permite regenerar el archivo y compararlo contra el digest de referencia, lo que hace la conversion auditable de forma reproducible.

## Capacidades

- Clasificacion de imagenes: prediccion de la clase (digito 0-9) para entradas de 28 x 28 pixeles en escala de grises.
- Ejecucion en CPU: inferencia con Python 3.10+ y NumPy, sin GPU ni dependencias de frameworks de deep learning.
- Formato portable y autocontenido: un unico archivo `.fq` con verificacion de integridad SHA-256 integrada en el comando de ejemplo.
- Reconstruccion desde el checkpoint original: el pipeline permite reconstruir el archivo cuantizado a partir de `mnist-cnn.safetensors` y validar el digest.
- Generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling, agentes, thinking mode, audio y multilingue: no aplica o no disponible en la informacion proporcionada.

## Casos de uso

- Prueba de humo del pipeline FugueQuant: ejecutar `python -m fuguequant.play cnn cnn.fq --download` para validar en una maquina CPU domestica que la descarga, la verificacion SHA-256 y la inferencia funcionan de extremo a extremo.
- Validacion de reproducibilidad de archivos cuantizados: reconstruir `rebuilt.fq` desde el safetensors original y comparar su digest con el de referencia para comprobar que la cuantizacion es determinista.
- Prototipado de clasificacion de digitos en entornos sin GPU: usar la red como primer paso en una demo de reconocimiento de digitos ESCANEADOS o formularios, evitando instalar CUDA.
- Empleo como referencia de comparacion de tamano: medir la relacion 4.800.128 bytes frente a 613.987 bytes (7,8x) como cota superior de compresion para el formato FugueQuant en modelos pequenos.
- Integracion en tests de regresion de software: incluir el modelo y el SHA-256 fijado en una suite de CI para detectar cambios accidentales en el codificador de roles.
- Ejemplo didactico sobre cuantizacion: documentar en cursos o talleres tecnicos la diferencia entre representar pesos en safetensors (float) y en un formato cuantizado portable, con numeros reales de tamano y digest.
- Pipeline de entrada por NumPy: alimentar el modelo con tensores propios mediante las funciones de `fuguequant/play.py` para clasificar lotes de imagenes 28 x 28 en CPU, siempre tras evaluar sobre datos representativos del dominio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; el modelo esta pensado para ejecutarse en CPU con NumPy.
- GPU recomendadas: no aplica; el autor indica explicitamente que no se necesita GPU.
- Cabe en cualquier CPU: memoria por debajo de 1 MB solo para los pesos; el consumo adicional depende del runtime de Python y NumPy.
- Opciones de despliegue: `fuguequant` v0.2 instalado desde el repositorio GitHub (`git+https://github.com/ShokouP/FugueQuant.git@v0.2`) y ejecutado con `python -m fuguequant.play cnn cnn.fq`. No hay soporte publicado para vLLM, llama.cpp, Ollama ni TGI, dado que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles.
- Dependencias: Python 3.10+, NumPy; `safetensors` y `ml_dtypes` solo para la reconstruccion desde el checkpoint original.

## Comparativa con modelos similares

| Modelo | Tamano del fichero | Contexto | Uso de GPU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FugueQuant-MNIST-CNN (este modelo) | 613.987 bytes (`.fq`) | no aplica | No | Apache-2.0 | Hugging Face, 0 descargas |
| `cmaeti/mnist-cnn` (modelo base) | 4.800.128 bytes (`.safetensors`) | no aplica | No especificado | Apache-2.0 | Hugging Face |

No hay informacion disponible sobre otras alternativas comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La conversion FugueQuant es lossy: introduce error en los pesos sin recalibracion ni ejemplos de calibracion. El propio autor advierte de que debe evaluarse sobre datos representativos antes de un despliegue.
- Las NO etiquetas de clase del ejemplo sintetico son solo ilustrativas; no constituyen una medicion de precision.
- El archivo contiene exclusivamente tensores: no incluye preprocesado, normalizacion ni codigo de inferencia, por lo que cualquier integracion requiere replicar el tratamiento de entradas del checkpoint base.
- No hay informacion disponible sobre sesgos, riesgo de alucinacion, idiomas o rendimiento en clases concretas.
- Modelo de juguete en terminos de tamano y alcance (clasificacion de digitos MNIST): no es adecuado para reconocimiento de caracteres en produccion sin evaluacion ni reentrenamiento.
- Repositorio con 0 descargas y 0 likes, y actualizacion el mismo dia de creacion: no hay evidencia publica de uso ni de validacion por terceros.
- Licencia Apache-2.0 del upstream; consultar `LICENSE` y `NOTICE` del repositorio para la atribucion y los cambios declarados.

## Enlaces

- Hugging Face: https://huggingface.co/Shokou1/FugueQuant-MNIST-CNN
- Checkpoint base: https://huggingface.co/cmaeti/mnist-cnn
- Checkpoint base (revision fijada): https://huggingface.co/cmaeti/mnist-cnn/tree/dd00ea6fffad752ea2dd9cebceebd95fa9cfbc95
- Peso original safetensors: https://huggingface.co/cmaeti/mnist-cnn/resolve/dd00ea6fffad752ea2dd9cebceebd95fa9cfbc95/mnist-cnn.safetensors
- Codigo y ejemplos de FugueQuant: https://github.com/ShokouP/FugueQuant
- Tutorial paso a paso: https://github.com/ShokouP/FugueQuant/blob/v0.2/docs/TUTORIAL.md
- Tutorial en chino: https://github.com/ShokouP/FugueQuant/blob/v0.2/docs/TUTORIAL.zh-CN.md
- Funciones NumPy especificas del modelo: https://github.com/ShokouP/FugueQuant/blob/v0.2/fuguequant/play.py
