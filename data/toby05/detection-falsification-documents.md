# Toby05/detection-falsification-documents

## Resumen
Toby05/detection-falsification-documents es un repositorio de un proyecto estudiantil que compara clasicos de machine learning (SVM, Random Forest) con modelos de deep learning (CNN y ResNet-18 con transfer learning) para la deteccion de documentos falsificados. El autor reporta resultados sobre un conjunto de 276 imagenes, con AUC de hasta 0,7694 para el SVM y un F1-score maximo de 0,7059 para ResNet-18. No se trata de un modelo generativo de lenguaje, sino de un proyecto de vision por computador con modelos clasicos y convolucionales; el repositorio no contiene pesos exportados (0,0 GB) ni pipeline declarado. La relevancia practica es limitada y puramente academica o demostrativa: sirve como referencia metodologica de comparativa de enfoques y advierte explicitamente de que no debe usarse para decidir la autenticidad de un documento real.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | No aplica como modelo generativo: incluye SVM y Random Forest (machine learning clasico), CNN propia y ResNet-18 con transfer learning |
| Parametros totales | No disponible (0,0 GB en el repositorio; sin pesos publicados) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de vision por entrada de imagen) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | No disponible (el repositorio no contiene pesos) |

## Arquitectura y entrenamiento
El proyecto agrupa cuatro enfoques sobre la misma tarea binaria de deteccion de falsificacion de documentos: dos clasicos (SVM y Random Forest) y dos de deep learning (una CNN entrenada desde cero y una ResNet-18 entrenada mediante transfer learning). No se documenta el diseno de la CNN, el dataset de preentrenamiento de la ResNet-18, ni hiperparametros como numero de epocas, tasa de aprendizaje, aumentos de datos o particion train/test.

Los datos de entrenamiento y evaluacion se reducen a 276 imagenes. El autor indica que un clasificador basado unicamente en la compresion JPEG obtiene un AUC de 0,500, es decir, rendimiento equivalente al azar, lo que sugiere que las diferencias de compresion no explican por si solas las etiquetas. No se reporta si hubo validacion cruzada, ajuste de umbral ni analisis de significancia estadistica con un tamano muestral tan pequeno.

## Capacidades
- Clasificacion binaria de imagenes para detectar documentos presuntamente falsificados (entrenada y evaluada con 276 imagenes).
- Comparativa interna entre modelos clasicos y modelos convolucionales sobre la misma tarea y metrica.
- No dispone de capacidades de generacion de texto, razonamiento simbolico, codigo ni matematicas.
- No tiene soporte de tool calling ni function calling.
- No tiene soporte de agentes ni de razonamiento en multiples pasos.
- No hay capacidades multilingues declaradas ni procesamiento de texto o audio.

## Casos de uso
- Prototipo academico de comparativa de modelos: usar el repositorio como plantilla metodologica para medir accuracy, F1, precision, recall y AUC de SVM, Random Forest, CNN y ResNet-18 sobre un pequeno conjunto de imagenes etiquetadas.
- Practicas docentes de vision por computador: ejemplo de pipeline clasico frente a transfer learning en un curso con datos limitados.
- Demostraciones de baseline en un laboratorio: emplear un AUC de 0,500 con compresion JPEG como linea base para mostrar que una caracteristica sencilla no resuelve la tarea.
- Estudio preliminar de viabilidad: evaluar cuanto aporta el deep learning cuando solo se dispone de unas cientos de imagenes etiquetadas, antes de invertir en infraestructura de datos.
- Benchmark interno de juguetes o pruebas de integracion de un pipeline de clasificacion de imagenes, verificando el flujo de entrenamiento y evaluacion con un problema de dos clases.
- Estudio critico sobre sesgos muestrales: analizar como un conjunto de 276 imagenes limita la generalizacion de un detector de falsificaciones antes de plantear recopilacion de datos a mayor escala.

## Benchmarks y rendimiento
Resultados publicados por el autor sobre 276 imagenes:

| Modelo | Familia | Accuracy | F1-score | Precision | Recall | AUC |
|---|---|---|---|---|---|---|
| SVM | Machine learning clasico | 0,6739 | 0,6939 | 0,6538 | 0,7391 | 0,7694 |
| Random Forest | Machine learning clasico | 0,5652 | 0,6296 | 0,5484 | 0,7391 | 0,6654 |
| CNN | Deep learning | 0,6304 | 0,6792 | 0,6 | 0,7826 | 0,7108 |
| ResNet18 (transfer learning) | Deep learning | 0,6739 | 0,7059 | 0,6429 | 0,7826 | 0,7051 |
| Compresion JPEG (solo caracteristica) | Linea base | no disponible | no disponible | no disponible | no disponible | 0,500 |

## Requisitos de hardware
- No disponible: el repositorio no publica pesos (0,0 GB), por lo que no es posible inferir requisitos de VRAM, GPU recomendada ni latencia reales.
- Orientativo segun la arquitectura declarada: una ResNet-18 en inferencia a 224x224 consume tipicamente menos de 1 GB de VRAM en FP32, aunque esto es una estimacion general y no un dato del repositorio.
- SVM y Random Forest pueden ejecutarse unicamente en CPU, si el autor llega a publicar los modelos entrenados.
- Opciones de despliegue: no disponibles; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (este ultimo no aplica al tratarse de modelos no generativos).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
No disponible. El repositorio no publica pesos, licencia ni documentacion suficiente para compararlo con otros detectores de falsificacion de documentos; las unicas referencias internas son los resultados cruzados entre cuatro modelos del propio proyecto.

| Aspecto | Toby05/detection-falsification-documents | Alternativas equivalentes |
|---|---|---|
| Tipo | Proyecto estudiantil de clasificacion binaria de imagenes | No disponible |
| Parametros | No disponible (sin pesos) | No disponible |
| Contexto | No aplica (vision) | No disponible |
| Rendimiento | Mejor AUC 0,7694 (SVM); mejor F1 0,7059 (ResNet-18) sobre 276 imagenes | No disponible |
| Licencia | No disponible | No disponible |
| Disponibilidad | Solo repositorio sin pesos | No disponible |

## Limitaciones y advertencias
- El propio autor advierte: "Ne pas utiliser pour decider de l'authenticite d'un document reel". No debe emplearse en decisiones reales de autenticidad documental.
- El conjunto de evaluacion es muy pequeno (276 imagenes), por lo que las metricas tienen alta varianza y baja generalizacion.
- El AUC maximo ronda 0,77 y las precisiones de 0,6 a 0,65 implican una tasa significativa de falsos positivos y falsos negativos.
- El conjunto de evaluacion es muy pequeno (276 imagenes), por lo que las metricas tienen alta varianza y baja generalizacion.
- No se documentan sesgos conocidos, pero con ese tamano muestral cualquier sesgo de recopilacion (tipos de documento, idiomas, calidad de escaneo, fabricantes de escaner) puede dominar el modelo.
- No se puede verificar reproducibilidad: el repositorio no contiene pesos ni pipeline, y no se especifican particiones de datos ni semillas.
- La licencia no esta declarada, por lo que no se puede asumir uso comercial ni redistribucion.
- No hay soporte para multiples idiomas, texto, audio ni tareas fuera de la clasificacion binaria de imagenes.
- No apto para produccion sin acceso al codigo, pesos, dataset y evaluacion independiente.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Toby05/detection-falsification-documents
- No se han encontrado otros enlaces (paper, blog, demo o repositorio de codigo) en la informacion disponible.
