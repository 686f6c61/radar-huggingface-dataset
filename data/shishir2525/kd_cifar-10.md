# shishir2525/KD_CIFAR-10

## Resumen

KD_CIFAR-10 es un repositorio de Hugging Face publicado por el usuario shishir2525 que documenta un ejercicio de aprendizaje sobre destilacion de conocimiento (knowledge distillation) aplicado al conjunto de datos CIFAR-10. No se trata de un modelo de lenguaje ni de un modelo generativo, sino de un experimento de clasificacion de imagenes en el que un estudiante (una CNN pequena) aprende a imitar las salidas de un profesor (un ResNet-20 preentrenado para CIFAR-10). El objetivo es didactico: ilustrar el flujo completo de entrenamiento por destilacion, desde la carga del profesor hasta la evaluacion del estudiante.

El modelo profesor es un ResNet-20 preentrenado obtenido del repositorio chenyaofo/pytorch-cifar-models, mientras que el estudiante es una CNN de diseno propio que produce 10 logits, uno por cada clase de CIFAR-10. El conjunto de datos son imagenes RGB de 32x32 pixeles repartidas en 10 clases. La destilacion combina una perdida de entropia cruzada sobre etiquetas duras con una divergencia KL sobre las distribuciones suavizadas del profesor (soft targets), ponderadas por los hiperparametros alpha y temperatura.

El repositorio tiene caracter de material de aprendizaje y no presenta resultados de benchmarks publicados, ni metricas de precision, ni pesos verificables en el momento de la consulta (tamano del repo de 0.0 GB, cero descargas y cero likes). Su relevancia es, por tanto, formativa: sirve como plantilla reproducible para quien quiera entender la mecanica de la destilacion sobre un dataset clasico y ligero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Profesor: ResNet-20 (chenyaofo/pytorch-cifar-models); estudiante: CNN pequena de diseno propio con 10 logits de salida |
| Parametros totales | no disponible (la model card no especifica el numero de parametros del estudiante) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada fija de 3x32x32) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (clasificacion de imagenes, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | PyTorch (.pth, state_dict con posible estado del optimizador y epoca) |

## Arquitectura y entrenamiento

La arquitectura del profesor es un ResNet-20 preentrenado para CIFAR-10, cargado con pretrained=True desde el repositorio chenyaofo/pytorch-cifar-models. El estudiante es una CNN pequena definida por el autor, con salida de 10 logits correspondientes a las clases de CIFAR-10. Profesor y estudiante pueden tener arquitecturas distintas siempre que sus salidas sean compatibles (aqui, ambos producen 10 logits), lo que encaja en un esquema de destilacion basada en respuesta.

El entrenamiento sigue el flujo clasico: el profesor se mantiene en modo evaluacion y congelado, se calculan sus logits sin gradientes, se calculan los logits del estudiante, se combina la perdida de destilacion (divergencia KL sobre las distribuciones suavizadas por temperatura, multiplicada por temperatura al cuadrado) con la entropia cruzada sobre etiquetas reales, ponderadas por alpha, y se actualiza unicamente el estudiante. Los valores de ejemplo son temperatura=4.0 y alpha=0.5, explicitamente presentados como punto de partida y no como configuracion optima. El dataset es CIFAR-10 (10 clases, imagenes de 32x32 RGB) y el preprocesamiento debe ser coherente entre profesor y estudiante y coincidir con el usado al entrenar el profesor. No se documentan numero de tokens, composicion del dataset mas alla de CIFAR-10, ni tecnicas de RLHF/DPO, que no aplican a este tipo de modelo.

## Capacidades

- Clasificacion de imagenes de 32x32 RGB en las 10 clases de CIFAR-10 (avion, automovil, pajaro, gato, ciervo, perro, rana, caballo, barco, camion).
- Destilacion de conocimiento respuesta-a-respuesta desde un profesor ResNet-20 hacia una CNN estudiante.
- Entrenamiento reproducible con perdida combinada de entropia cruzada y divergencia KL con temperatura ajustable.
- Guardado y reanudacion del entrenamiento mediante checkpoints .pth con estado del estudiante y del optimizador.
- Evaluacion comparativa profesor-estudiante sobre el mismo conjunto de test.
- No soporta tool calling, agentes, razonamiento multi-paso, capacidades multilingues ni vision de proposito general: es un clasificador de imagenes de dominio cerrado.

## Casos de uso

- Docencia y aprendizaje de destilacion de conocimiento: el repositorio sirve como plantilla paso a paso para que estudiantes implementen y comprendan la perdida combinada soft/hard y el papel de la temperatura y alpha.
- Prototipado rapido de clasificadores ligeros: la CNN estudiante puede servir de base para tareas de clasificacion de imagenes de baja resolucion en entornos con recursos limitados, aunque requeriria reentrenamiento sobre el dominio objetivo.
- Experimentacion con hiperparametros: permite comparar configuraciones de temperatura, alpha, optimizador y numero de epocas manteniendo una linea base con entropia cruzada pura.
- Benchmark de infraestructura: al ser un modelo pequeno, es util para medir latencia y throughput en GPU o CPU y validar pipelines de inferencia antes de escalar a modelos mayores.
- Educacion en vision por computador: ilustra el flujo completo de carga de un profesor preentrenado, preprocesamiento coherente y evaluacion en un conjunto de test reservado.
- Reproducibilidad y control de versiones de experimentos: el esquema de checkpoints con epoca y estado del optimizador facilita reanudar y auditar entrenamientos en un contexto de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se incluyen numeros de benchmark porque no han sido proporcionados, y sugiere medir precision en test, numero de parametros y throughput o latencia comparando profesor y estudiante sobre el mismo conjunto de test y dispositivo.

## Requisitos de hardware

- VRAM estimada: no disponible; al tratarse de una CNN pequena para imagenes de 32x32, la huella de memoria es muy reducida y cabe con holgura en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU consumer moderna (por ejemplo, RTX 3060, RTX 4090) es suficiente; tambien es viable entrenar y evaluar en CPU para este tamano de modelo.
- Cabe en GPU consumer: si, con margen amplio, dado el tamano reducido del estudiante y del profesor ResNet-20.
- Opciones de despliegue: PyTorch nativo (recomendado por la libreria declarada); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles; la model card recomienda medirlos con modo evaluacion, inference mode, warm-up y sincronizacion de CUDA, registrando hardware, batch size, preprocesamiento y metodo de medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KD_CIFAR-10 (shishir2525) | no disponible | 3x32x32 | no disponible | MIT | Hugging Face (repo de 0.0 GB, 0 descargas) |
| Profesor ResNet-20 (chenyaofo/pytorch-cifar-models) | no disponible en la informacion | 3x32x32 | no disponible | no disponible en la informacion | Repositorio de modelos preentrenados de chenyaofo |
| Otras CNN para CIFAR-10 | no disponible | 3x32x32 | no disponible | variable | no disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Proyecto de aprendizaje: la propia model card lo describe como ejercicio didactico, no como modelo listo para produccion.
- Sin metricas publicadas: no hay precision en test ni comparacion cuantitativa con el profesor, por lo que no puede evaluarse su calidad real.
- Repositorio vacio en la practica: tamano de 0.0 GB, cero descargas y cero likes en el momento de la consulta; no se confirma la presencia de pesos entrenados.
- Dependencia del preprocesamiento: una normalizacion incorrecta o distinta a la usada al entrenar el profesor puede degradar la precision aunque el codigo sea correcto.
- Reproducibilidad fragil: los resultados dependen de semillas, arquitectura del estudiante, duracion del entrenamiento, optimizador y hardware.
- Dominio cerrado: solo clasifica las 10 clases de CIFAR-10 y no generaliza a otras tareas de vision ni a texto.
- Licencia MIT para el codigo del repositorio, pero deben verificarse por separado las licencias del dataset CIFAR-10 y de los pesos del profesor preentrenado antes de redistribuir artefactos.
- Sin soporte multilingue, tool calling ni razonamiento: no es un modelo de lenguaje y no debe evaluarse como tal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shishir2525/KD_CIFAR-10
- Repositorio del profesor preentrenado: https://github.com/chenyaofo/pytorch-cifar-models (referenciado en la model card)
- Dataset CIFAR-10: https://www.cs.toronto.edu/~kriz/cifar.html (referencia estandar del dataset citado)
