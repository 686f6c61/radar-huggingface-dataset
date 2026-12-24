# phungthanhtu/rafdb-fer-adacm-400

## Resumen

Ada-CM aplicado a RAF-DB es un checkpoint de reconocimiento de expresiones faciales (FER) publicado por el usuario phungthanhtu. Emplea una ResNet-18 preentrenada en MS-Celeb-1M y entrenada con el metodo Adaptive Confidence Margin (Ada-CM), una tecnica de aprendizaje semisupervisado, sobre el conjunto RAF-DB con solo 400 imagenes etiquetadas y 11.871 imagenes sin etiquetar del split de entrenamiento. La entrada es una cara alineada de 224x224 y la salida cubre siete clases: Surprise, Fear, Disgust, Happiness, Sadness, Anger y Neutral.

El modelo es relevante como referencia experimental dentro de un estudio comparativo de presupuestos de etiquetas, con variantes publicadas para 100, 400, 2000 y 4000 imagenes etiquetadas. Con 400 etiquetas alcanza un 74,28 % de exactitud en test, un macro-F1 de 64,89 % y un ECE de 0,181 en 10 bins (seed 5). Es, por tanto, un artefacto de investigacion, no un modelo listo para produccion.

El repositorio incluye los pesos (model.pt), una definicion de red independiente (model.py) con funciones load() y predict(), y un script de demo (example.py). No se trata de un modelo multimodal ni de lenguaje: no hay generacion de texto, tool calling ni capacidades de agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (CNN convolucional), preentrenada en MS-Celeb-1M, resolucion de entrada 224x224 |
| Parametros totales | no disponible (no se publica el recuento exacto; corresponde a una ResNet-18 estandar modificada para 7 clases) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision sobre una imagen) |
| Tipos de cuantizacion | no disponible (checkpoint en PyTorch; no se publican versiones cuantizadas) |
| Idiomas soportados | no disponible (no aplica: no es un modelo de lenguaje) |
| Licencia | other (RAF-DB permitido solo para investigacion no comercial; no usar sobre personas en produccion) |
| Formato de pesos | PyTorch (model.pt con pesos, config, nombres de clases y metricas; sin clases pickled) |

## Arquitectura y entrenamiento

El backbone es una ResNet-18 preentrenada en MS-Celeb-1M y adaptada a una tarea de clasificacion de 7 clases sobre imagenes de 224x224. El entrenamiento usa el metodo Ada-CM (Adaptive Confidence Margin), que combina 400 imagenes etiquetadas de RAF-DB con 11.871 imagenes sin etiquetar del split de entrenamiento; las etiquetas para el resto del split no se usaron. Las metricas publicadas corresponden a los pesos finales con EMA (average de pesos exponencial) y a la semilla 5.

El preprocesado de entrenamiento incluye random resized crops y RandAugment; en inferencia se redimensiona el lado corto a 224, se aplica ToTensor y se normaliza con media [0.485, 0.456, 0.406] y desviacion [0.229, 0.224, 0.225]. No se mencionan tecnicas como decodificacion especulativa, atencion lineal ni destilacion; el resto de innovacion se limita a la estrategia semisupervisada Ada-CM y al uso de EMA para los pesos finales.

## Capacidades

- Clasificacion de expresiones faciales en 7 categorias: Surprise, Fear, Disgust, Happiness, Sadness, Anger y Neutral.
- Aprendizaje semisupervisado efectivo con muy pocos datos etiquetados (400 caras, frente a 11.871 sin etiquetar).
- Inferencia sobre caras alineadas del mismo tipo que las de RAF-DB, con pipeline de preprocesado fijo (resize a 224, normalizacion ImageNet).
- Salida puntuada probabilistica por clase, con calibracion medida (ECE 0,181 en 10 bins).
- Pesos finales de EMA y una semilla concreta (seed 5), lo que permite reproducibilidad del resultado experimental.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling, agentes multi-paso ni capacidades multilingues.

## Casos de uso

- Investigacion academica en FER semisupervisado: usar el modelo como baseline de 400 etiquetas frente a las variantes de 100, 2000 y 4000 para caracterizar la curva de rendimiento frente al presupuesto de anotacion.
- Validacion de metodos de etiquetado activo o pseudoetiquetado: comparar la precision de Ada-CM con su propio margen de confianza frente a otros metodos sobre el mismo backbone ResNet-18.
- Analisis de calibracion y confianza: el ECE reportado (0,181) permite estudiar el comportamiento de los umbrales de confianza en clasificacion de 7 clases, util en investigacion sobre incertidumbre.
- Reproduccion de experimentos: el checkpoint con seed 5 y su configuracion embebida permiten repetir los numeros del informe sin reentrenar.
- Estudio de confusion entre clases: el autor indica que el modelo es mas debil en fear, sadness y neutral; el modelo sirve para analizar matrices de confusion y sesgos entre esas categorias.
- Demos de investigacion sobre imagenes alineadas de RAF-DB: el script example.py permite obtener predicciones rapidas en local para inspeccion cualitativa.
- Prototipado de pipelines de preprocesado facial: al estar encapsulada la red con load() y predict(), se puede evaluar la sensibilidad del modelo a cambios en el pipeline de resize y normalizacion.

## Benchmarks y rendimiento

Unicos resultados publicados en la informacion disponible (RAF-DB test, seed 5, 400 etiquetas):

| Metrica | Valor |
|---|---|
| Exactitud en test | 74,28 % |
| Macro-F1 | 64,89 % |
| ECE (10 bins) | 0,181 |
| Imagenes etiquetadas | 400 |
| Imagenes sin etiquetar | 11.871 |
| Semilla | 5 |

No se han publicado resultados de benchmarks adicionales (por ejemplo MMLU, HumanEval o GSM8K, que no aplican) ni comparativas numericas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entorno a 1-2 GB para pesos en fp32 (una ResNet-18 con 7 clases); el dato exacto de consumo no se publica.
- GPU recomendadas: cualquiera con 2 GB o mas de VRAM; sirven A100, H100, RTX 4090, RTX 3090, T4, V100 o incluso GPUs integradas recientes.
- Cabe en GPU de consumo: si, desde GTX 1050 Ti / RTX 2060 en adelante, y tambien en CPU para una sola imagen.
- Opciones de despliegue: PyTorch puro con model.load() y model.predict(); no se publican exportaciones a ONNX, TorchScript, vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision de este tamano).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de comparativas numericas con otros modelos en la informacion proporcionada.

| Modelo | Backbone | Etiquetas usadas | Exactitud (RAF-DB) | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| phungthanhtu/rafdb-fer-adacm-400 | ResNet-18 | 400 | 74,28 % | no aplica | other (uso no comercial) | Hugging Face |
| phungthanhtu/rafdb-fer-adacm-100 | ResNet-18 | 100 | no disponible | no aplica | other | Hugging Face |
| phungthanhtu/rafdb-fer-adacm-2000 | ResNet-18 | 2000 | no disponible | no aplica | other | Hugging Face |
| phungthanhtu/rafdb-fer-adacm-4000 | ResNet-18 | 4000 | no disponible | no aplica | other | Hugging Face |

Las propias variantes de presupuesto tienen un enlace en la model card, pero los valores de exactitud del resto de filas no figuran en la informacion disponible.

## Limitaciones y advertencias

- Uso previsto exclusivamente de investigacion sobre caras alineadas del mismo dominio que RAF-DB; la model card prohibe expresamente su uso sobre personas en produccion.
- Licencia RAF-DB restringida a investigacion no comercial: revisar el termino "other" en el repo antes de cualquier uso.
- Entrenado con solo 400 imagenes etiquetadas: rendimiento mas debil en fear, sadness y neutral, las clases mas confundidas segun el informe.
- ECE de 0,181 indica una calibracion moderadamente mediocre; no conviene usar las probabilidades como umbrales estrictos sin recalibrar.
- Sesgos de dominio: si la cara no esta alineada o procede de otro dataset, el rendimiento no esta garantizado; el preprocesado debe replicarse exactamente.
- No es un modelo lingüistico ni multimodal: no genera texto, no admite prompts ni tool calling.
- Un unico checkpoint de una semilla (seed 5) en este repo; para variabilidad entre semillas hay que usar phungthanhtu/rafdb-fer-checkpoints.
- No hay datos de evaluacion sobre genero, edad o etnia, por lo que no se puede descartar un sesgo demografico en las predicciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/phungthanhtu/rafdb-fer-adacm-400
- Repositorio de checkpoints por semilla: https://huggingface.co/phungthanhtu/rafdb-fer-checkpoints
- Variantes de presupuesto de etiquetas: https://huggingface.co/phungthanhtu/rafdb-fer-adacm-100 , https://huggingface.co/phungthanhtu/rafdb-fer-adacm-2000 , https://huggingface.co/phungthanhtu/rafdb-fer-adacm-4000
- Paper de RAF-DB y paper de Ada-CM: no disponibles en la informacion proporcionada
- Demo online, blog o repositorio adicionales: no disponibles en la informacion proporcionada
