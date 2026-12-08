# nidl-neurospin/neuro-simclr-resnet18

## Resumen

Neuro-SimCLR ResNet-18 es un modelo fundacional auto-supervisado para resonancia magnetica cerebral T1 en 3D, desarrollado por el grupo NIDL de NeuroSpin (CEA). Se trata de un encoder 3D ResNet-18 de 33,2 millones de parametros (33.465.408 en el checkpoint safetensors) entrenado con el marco contrastivo SimCLR sobre 44.958 volumenes de RM T1 de 18.759 pacientes procedentes de 11 conjuntos de datos publicos, que abarcan tanto participantes sanos como pacientes con diversas enfermedades neurologicas.

El modelo no genera texto ni imagenes: es un extractor de caracteristicas que produce un vector de 512 dimensiones por volumen cerebral. Su proposito es servir como base preentrenada que pueda afinarse o congelarse para tareas downstream de neuroimagen (prediccion de edad, diagnostico de enfermedades neurologicas, segmentacion, etc.), reduciendo la necesidad de grandes cohortes etiquetadas. La relevancia actual radica en la escasez de modelos fundacionales 3D especificos para RM cerebral y en que este se ha entrenado con una diversidad de patologias poco habitual en modelos previos.

El checkpoint distribuido en Hugging Face es el original de los autores, renombrado segun los modulos de la libreria nidl sin ningun otro cambio, e incluye tanto el encoder como la cabeza de proyeccion. La entrada esperada es un volumen de forma 1 x 150 x 192 x 192, con preprocesamiento especifico (reorientacion, recorte y estandarizacion de los voxeles del cerebro).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 3D (red neuronal convolucional) con cabeza de proyeccion SimCLR |
| Parametros totales | 33.465.408 (33,2 M en el encoder) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision 3D, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de imagen medica) |
| Licencia | other (los autores no declaran licencia para los pesos; el codigo original es MIT) |
| Formato de pesos | safetensors |
| Dimension de caracteristicas | 512 |
| Forma de entrada | 1 x 150 x 192 x 192 |
| Preprocesamiento | NeuroSimCLRPreprocessing (reorientacion, recorte, estandarizacion) |
| Libreria | nidl (estimador `nidl.estimators.ssl.SimCLR`) |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

La arquitectura es un ResNet-18 adaptado a convoluciones 3D, que actua como encoder dentro del marco de aprendizaje contrastivo SimCLR. El entrenamiento se realizo de forma auto-supervisada sobre 44.958 volumenes de RM T1 cerebral de 18.759 pacientes, agregados de 11 conjuntos de datos publicos que cubren participantes sanos y multiples enfermedades neurologicas. Esta diversidad patologica es una de las principales innovaciones del trabajo, ya que los modelos fundacionales previos de neuroimagen solian entrenarse con cohortes mas homogeneas.

El pipeline de preprocesamiento esperado parte de imagenes T1 con eliminacion de craneo (skull-stripping) preparadas con TurboPrep: registro rigido a la plantilla MNI152 ICBM 2009c simetrica (193 x 229 x 193 a 1 mm) y normalizacion de intensidad. El transformador `NeuroSimCLRPreprocessing` reorienta los volumenes, los recorta a 150 x 192 x 192 y estandariza los voxeles del cerebro. Los volumenes en otra rejilla de 1 mm pueden rellenarse con ceros hasta la rejilla de la plantilla mediante `padding`. No se detalla en la informacion disponible el numero total de tokens ni la composicion exacta del dataset ni si se empleo RLHF o DPO (no aplicable en un modelo contrastivo).

## Capacidades

- Extraccion de caracteristicas de RM cerebral T1 en 3D: produce un vector de 512 dimensiones por volumen, utilizable como representacion para tareas downstream.
- Aprendizaje auto-supervisado contrastivo: el encoder se entreno con SimCLR, lo que permite aprovechar senales sin etiquetas.
- Afinamiento supervisado: el estimador admite `fit` para ajustar el modelo a tareas concretas.
- Inferencia sobre caracteristicas congeladas: permite entrenar clasificadores ligeros (por ejemplo, regresion ridge) sobre las caracteristicas extraidas.
- Procesamiento de volumenes en lote mediante `DataLoader` de PyTorch.
- Preprocesamiento integrado para reorientacion, recorte y estandarizacion de volumenes.
- Soporte de padding para volumenes en rejillas de 1 mm distintas a la plantilla.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues (no es un modelo de lenguaje).
- No dispone de modo thinking, vision 2D, audio ni generacion de texto.

## Casos de uso

- Prediccion de edad cerebral: congelar el encoder, extraer las caracteristicas de 512 dimensiones y entrenar una regresion (por ejemplo, ridge) para estimar la edad del sujeto. En el conjunto de test de OpenBHB (757 participantes) se reporta un MAE de 4,39 anos y un R2 de 0,74, lo que demuestra la utilidad directa de las caracteristicas.
- Clasificacion de enfermedades neurologicas: usar las caracteristicas como entrada a un clasificador supervisado para distinguir entre cohortes sanas y patologicas, aprovechando que el preentrenamiento incluyo multiples enfermedades.
- Biomarcadores de neurodesarrollo y envejecimiento: emplear las representaciones para estudiar diferencias estructurales asociadas a la edad o a condiciones clinicas en estudios poblacionales.
- Preentrenamiento para segmentacion o deteccion: inicializar un modelo de segmentacion 3D con el encoder preentrenado y afinarlo con anotaciones especificas, reduciendo el coste de etiquetado.
- Recuperacion de imagenes similares (image retrieval): indexar las caracteristicas de 512 dimensiones para buscar volumenes cerebrales morfologicamente parecidos en grandes bases de datos.
- Investigacion en aprendizaje auto-supervisado: servir como linea base reproducible para comparar metodos contrastivos en neuroimagen 3D, dado que los pesos originales estan disponibles y son cargables estrictamente.
- Preprocesamiento en pipelines clinicos de investigacion: integrar la extraccion de caracteristicas en flujos de analisis de cohortes con preprocesamiento TurboPrep estandarizado.

## Benchmarks y rendimiento

| Tarea | Conjunto de test | Metrica | Resultado |
|---|---|---|---|
| Prediccion de edad (regresion ridge sobre caracteristicas congeladas) | OpenBHB (757 participantes) | MAE | 4,39 anos |
| Prediccion de edad (regresion ridge sobre caracteristicas congeladas) | OpenBHB (757 participantes) | R2 | 0,74 |

Nota: las imagenes de OpenBHB son quasi-raw, rellenadas con ceros hasta la rejilla de la plantilla pero no preparadas con TurboPrep, por lo que el rendimiento en datos preparados con TurboPrep podria diferir. No se han publicado en la informacion disponible resultados de benchmarks comparativos con otros modelos (MMLU, HumanEval, GSM8K no aplican a este modelo).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 33,2 M de parametros en el encoder y entradas de 1 x 150 x 192 x 192, la inferencia en precision completa requiere varios GB de memoria por lote pequeno, principalmente por el volumen de activaciones.
- GPU recomendadas: no disponible en la informacion proporcionada; por el tamano del modelo, una GPU consumer con suficiente memoria (por ejemplo, RTX 3090 o RTX 4090) deberia ser suficiente para inferencia en lotes pequenos, aunque no se confirma en la documentacion.
- Cabe en GPU consumer: probablemente si para inferencia con lotes pequenos, aunque el dato no esta confirmado.
- Opciones de despliegue: libreria nidl (con `nidl[hub]`), PyTorch y DataLoader; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de vision 3D).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos comparativos con otros modelos fundacionales de RM cerebral 3D (por ejemplo, otros encoders auto-supervisados de neuroimagen). La comparativa se limita a lo siguiente:

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Neuro-SimCLR ResNet-18 | 33,2 M (encoder) | 1 x 150 x 192 x 192 | MAE 4,39 anos en edad (OpenBHB) | other (sin licencia declarada para pesos) | Hugging Face (nidl-neurospin) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia: los autores no declaran licencia para los pesos; el codigo original es MIT. El uso comercial de los pesos queda en una situacion juridica ambigua y requiere consultar el repositorio original.
- Dependencia estricta del preprocesamiento: el modelo espera volumenes T1 con eliminacion de craneo, registro a la plantilla MNI152 ICBM 2009c y normalizacion de intensidad con TurboPrep; desviarse de este pipeline puede degradar el rendimiento.
- Forma de entrada fija: los volumenes deben recortarse a 150 x 192 x 192; volumenes en otras rejillas de 1 mm requieren padding a la plantilla.
- Dominio limitado: solo RM cerebral T1; no es aplicable a otras modalidades (T2, FLAIR, difusion) ni a otras regiones anatomicas sin validacion adicional.
- Riesgo de sesgo: el entrenamiento se basa en 11 conjuntos publicos, cuya composicion demografica y de patologias no se detalla en la informacion disponible; pueden existir sesgos de poblacion.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero las representaciones pueden producir predicciones poco fiables fuera de la distribucion de entrenamiento.
- Sin benchmarks comparativos publicados en la informacion disponible, lo que dificulta situar el modelo frente a alternativas.
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling, agentes ni capacidades multilingues.
- Uso clinico: no debe emplearse como herramienta diagnostica sin validacion externa y supervision profesional.

## Enlaces

- Hugging Face: https://huggingface.co/nidl-neurospin/neuro-simclr-resnet18
- Paper (arXiv): https://arxiv.org/abs/2509.10620
- Codigo y pesos originales: https://github.com/emilykaczmarek/3D-Neuro-SimCLR
- Documentacion de nidl: https://neurospin-deepinsight.github.io/nidl
- Ejemplo de pipeline en OpenBHB: https://neurospin-deepinsight.github.io/nidl/auto_examples/plot_pretrained_openbhb.html
- TurboPrep: https://github.com/LemuelPuglisi/turboprep
