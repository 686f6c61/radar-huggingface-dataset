# phungthanhtu/rafdb-fer-supervised-100

## Resumen

`phungthanhtu/rafdb-fer-supervised-100` es un clasificador de expresiones faciales publicado por el autor phungthanhtu como checkpoint de control dentro de un estudio de aprendizaje semisupervisado sobre RAF-DB. Concretamente, es la variante supervisada pura: un ResNet-18 entrenado unicamente con 100 imagenes etiquetadas mediante entropia cruzada, sin explotar las 12.171 imagenes sin etiquetar disponibles en el conjunto de entrenamiento.

El modelo resuelve una tarea de clasificacion de 7 clases de emociones basicas (sorpresa, miedo, asco, felicidad, tristeza, ira y neutral) sobre rostros alineados de 224x224 pixeles. Su relevancia es metodologica: sirve como linea base para medir cuanto aporta el aprendizaje semisupervisado, pseudoetiquetado o metodos de adaptacion como AdaCM frente a un entrenamiento supervisado con muy pocas etiquetas. Con solo 100 ejemplos etiquetados, alcanza un 48,17 % de exactitud en test y un macro-F1 de 43,48 %, resultados que evidencian la dificultad del regimen de baja supervision.

Arquitectonicamente es una red convolucional estandar (ResNet-18 preentrenada en MS-Celeb-1M), sin capacidades generativas ni multimodales: es un clasificador de imagenes de proposito especifico. El repositorio ocupa aproximadamente 0 GB y se distribuye como checkpoint PyTorch (`model.pt`) acompanado de codigo autonomo de carga e inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 convolucional (CNN), preentrenada en MS-Celeb-1M |
| Parametros totales | no disponible (ResNet-18 estandar, ~11,2 M habituales; no confirmado en la model card) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 224x224) |
| Tipos de cuantizacion | no disponible (solo checkpoint PyTorch en `model.pt`) |
| Idiomas soportados | no aplica (clasificacion de imagenes) |
| Licencia | other (etiquetada como `license:other`; RAF-DB es de uso no comercial para investigacion) |
| Formato de pesos | PyTorch (`model.pt`, sin clases serializadas con pickle) |

Datos adicionales del checkpoint:

| Campo | Valor |
|---|---|
| Entrenamiento supervisado | 100 imagenes etiquetadas de RAF-DB (12.171 sin etiquetar no usadas) |
| Semilla | 5 |
| Exactitud en test | 48,17 % |
| Macro-F1 | 43,48 % |
| ECE (10 bins) | 0,458 |
| Clases | Surprise, Fear, Disgust, Happiness, Sadness, Anger, Neutral |
| Preprocesado | Resize lado corto a 224, ToTensor, normalizacion ImageNet (media [0.485, 0.456, 0.406], std [0.229, 0.224, 0.225]) |
| Aumento en entrenamiento | Random resized crops y RandAugment (no usados en inferencia) |

## Arquitectura y entrenamiento

El backbone es un ResNet-18 preentrenado en MS-Celeb-1M, una base de datos de identidades faciales, lo que proporciona al modelo representaciones utiles de rasgos faciales antes del ajuste fino. Sobre esa base se anade una cabeza de clasificacion de 7 clases y se entrena con entropia cruzada estandar durante un esquema de entrenamiento (scheduler) fijo, descrito como "same backbone and schedule" que las variantes semisupervisadas del estudio.

El entrenamiento usa unicamente 100 imagenes etiquetadas de RAF-DB; las 12.171 imagenes sin etiquetar del conjunto de entrenamiento no se emplean en esta variante, lo que la convierte en el control supervisado puro. El autor indica que este checkpoint corresponde a la fila `100` del informe, y que las demas presupuestos (400, 2000 y 4000 etiquetas) se publican como `phungthanhtu/rafdb-fer-supervised-{100,400,2000,4000}`, con todas las semillas del estudio en `phungthanhtu/rafdb-fer-checkpoints`. Esta variante corresponde solo a la semilla 5.

No consta informacion sobre numero de tokens, composicion del dataset mas alla de RAF-DB, uso de RLHF/DPO ni tecnicas de regularizacion especificas adicionales, salvo el pipeline de aumento (random resized crops y RandAugment) y el preprocesado de inferencia indicado en la model card.

## Capacidades

- Clasificacion de expresiones faciales en 7 clases: sorpresa, miedo, asco, felicidad, tristeza, ira y neutral.
- Entrada de imagen RGB de rostros alineados del tipo RAF-DB, normalizados a 224x224.
- Inferencia en modo eval sin dependencias del pipeline de entrenamiento (`model.load` descarga pesos, reconstruye la red y devuelve el modelo en eval; `predict` realiza la clasificacion).
- Demostracion por linea de comandos incluida (`example.py`).
- No dispone de generacion de texto, razonamiento, codigo, matemeticas, vision generativa, tool calling, agentes, capacidades multilingues ni modos de pensamiento; es un clasificador de imagenes de proposito unico.

## Casos de uso

- Linea base experimental en investigacion de aprendizaje semisupervisado: comparar el rendimiento de un ResNet-18 supervisado con 100 etiquetas frente a metodos como pseudoetiquetado o AdaCM, usando exactitud, macro-F1 y ECE como metricas de referencia.
- Estudio de calibracion de confianza: su ECE de 0,458 (10 bins) permite analizar el sobreajuste de confianza en regimenes de baja supervision, un caso concreto para evaluar tecnicas de calibracion como temperature scaling.
- Deteccion de confusiones entre clases en entornos academicos: el modelo se muestra debil en miedo, tristeza y neutral, por lo que sirve para analizar matrices de confusion y disenar estrategias de anotacion dirigida.
- Demostraciones educativas de clasificacion de emociones sobre imagenes de test de RAF-DB, ejecutando `example.py` para mostrar el flujo completo de carga, preprocesado e inferencia.
- Ablacion de aumento de datos y preprocesado: permite reproducir el efecto de random resized crops y RandAugment en entrenamiento frente a la inferencia determinista (sin aumentos), comparando con las variantes de mayor presupuesto de etiquetas.
- Evaluacion de despliegue ligero de CNN en CPU o GPU de consumo para prototipos de reconocimiento de emociones en investigacion, dado el tamano reducido del checkpoint PyTorch.
- Reproduccion de resultados del informe del autor: verificar las cifras publicadas (48,17 % acc, 43,48 % macro-F1) para la fila `100` con semilla 5 frente a los demas checkpoints del estudio.

## Benchmarks y rendimiento

| Metrica | Valor (semilla 5) |
|---|---|
| Exactitud en test (RAF-DB) | 48,17 % |
| Macro-F1 | 43,48 % |
| ECE (10 bins) | 0,458 |

"No se han publicado resultados de benchmarks adicionales en la informacion disponible." No existen datos comparativos con otros modelos en la informacion proporcionada mas alla de la referencia a las otras variantes del mismo estudio (`supervised-400`, `supervised-2000`, `supervised-4000` y las variantes semisupervisadas como `adacm-100`).

## Requisitos de hardware

- VRAM estimada para inferencia: reducida, propia de ResNet-18 a 224x224; no se especifica en la informacion disponible, pero el checkpoint PyTorch esta pensado para ejecutarse en modo eval en GPU o CPU.
- GPU recomendadas: no disponible de forma explicita; al tratarse de ResNet-18, es viable en GPU de consumo como RTX 4090, RTX 3090 o incluso GPU integradas y CPU, aunque el autor no publica estas recomendaciones.
- Cabe en GPU de consumo: si, por arquitectura (ResNet-18) y flujo de carga providedo en `model.py` (`load`/`predict`).
- Opciones de despliegue: PyTorch nativo mediante `model.load` y `example.py`; el autor no menciona exportaciones a ONNX, TorchScript, vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `rafdb-fer-supervised-100` (este) | ResNet-18 (~11,2 M habituales, no confirmado) | 224x224, 7 clases | 48,17 % acc, 43,48 % macro-F1, ECE 0,458 (100 etiquetas, seed 5) | other (investigacion no comercial, RAF-DB) | Hugging Face `phungthanhtu/...` |
| `rafdb-fer-supervised-400` | ResNet-18 (mismo backbone) | 224x224, 7 clases | no disponible en la informacion | other | Hugging Face `phungthanhtu/rafdb-fer-supervised-400` |
| `rafdb-fer-supervised-2000` | ResNet-18 (mismo backbone) | 224x224, 7 clases | no disponible en la informacion | other | Hugging Face `phungthanhtu/rafdb-fer-supervised-2000` |
| `rafdb-fer-supervised-4000` | ResNet-18 (mismo backbone) | 224x224, 7 clases | no disponible en la informacion | other | Hugging Face `phungthanhtu/rafdb-fer-supervised-4000` |

No se dispone de resultados de modelos externos comparables (por ejemplo, otras arquitecturas entrenadas sobre RAF-DB) en la informacion proporcionada; las alternativas listadas son las variantes del mismo estudio del autor.

## Limitaciones y advertencias

- Entrenado con solo 100 imagenes etiquetadas: rendimiento bajo (48,17 % de exactitud para 7 clases) y alta confusion entre clases, especialmente miedo, tristeza y neutral.
- ECE de 0,458: la calibracion de confianza es pobre, por lo que no se deben interpretar las probabilidades de salida como confianza fiable sin recalibracion.
- Uso previsto: investigacion sobre rostros alineados del tipo RAF-DB; no se recomienda su uso sobre personas en produccion, segun la propia model card.
- Licencia `other` con restricciones derivadas de RAF-DB (uso no comercial para investigacion); revisar terminos antes de cualquier uso derivado.
- Sesgos conocidos: no se documentan sesgos demograficos, pero el modelo hereda los del dataset RAF-DB y el preentrenamiento MS-Celeb-1M (posibles sesgos de genero, edad, etnia); la informacion disponible no los cuantifica.
- Riesgo de alucinacion: no aplica en sentido generativo, pero si existe riesgo de predicciones erroneas con alta confianza sobre imagenes fuera de dominio o rostros no alineados.
- Preprocesado obligatorio: el autor especifica resize del lado corto a 224, ToTensor y normalizacion ImageNet; desviarse de este pipeline afecta al rendimiento.
- Semilla unica (5) en este repositorio: los resultados pueden variar entre semillas; el estudio completo esta en `phungthanhtu/rafdb-fer-checkpoints`.
- No soporta otros idiomas ni modalidades (solo clasificacion de imagenes faciales); no es un modelo generativo ni un VLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/phungthanhtu/rafdb-fer-supervised-100
- Variantes del estudio (supervisado): https://huggingface.co/phungthanhtu/rafdb-fer-supervised-400 , https://huggingface.co/phungthanhtu/rafdb-fer-supervised-2000 , https://huggingface.co/phungthanhtu/rafdb-fer-supervised-4000
- Checkpoints con todas las semillas: https://huggingface.co/phungthanhtu/rafdb-fer-checkpoints
- Variante semisupervisada referenciada en la model card: https://huggingface.co/phungthanhtu/rafdb-fer-adacm-100
- Paper, blog, repositorio de codigo o demo adicionales: no disponibles en la informacion proporcionada
