# phungthanhtu/rafdb-fer-adacm-2000

## Resumen

`phungthanhtu/rafdb-fer-adacm-2000` es un checkpoint de reconocimiento de expresiones faciales (FER) publicado por el usuario phungthanhtu en Hugging Face. Implementa el metodo Ada-CM (adaptive confidence margin), una aproximacion de aprendizaje semi-supervisado que combina 2000 imagenes etiquetadas de RAF-DB con 10.271 imagenes no etiquetadas del mismo conjunto de entrenamiento. El resultado es un clasificador de 7 emociones basicas (sorpresa, miedo, asco, felicidad, tristeza, ira y neutro) con una precision de test del 80,64 % y un macro-F1 del 73,22 %.

El modelo emplea una ResNet-18 preentrenada en MS-Celeb-1M, con entrada de 224x224 pixeles, y se distribuye como pesos finales con media movil exponencial (EMA) de la semilla 5 del estudio. Forma parte de una familia de checkpoints por presupuesto de etiquetas (`{100,400,2000,4000}`) y de un repositorio con todas las semillas (`phungthanhtu/rafdb-fer-checkpoints`), lo que lo convierte en una referencia reproducible para investigacion sobre FER con pocas etiquetas.

Su relevancia actual reside en que permite evaluar cuanta precision se obtiene con solo 2000 imagenes etiquetadas frente a metodos totalmente supervisados, y en que el repositorio incluye codigo autonomo (`model.py`, `example.py`) para cargar y predecir sin depender del pipeline de entrenamiento. Es un modelo de investigacion, no un componente listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN ResNet-18 (preentrenada en MS-Celeb-1M), entrada 224x224 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, sin contexto de texto) |
| Tipos de cuantizacion | no disponible (solo pesos PyTorch en `model.pt`) |
| Idiomas soportados | no aplica (clasificacion de imagenes; etiquetas en ingles) |
| Licencia | other (RAF-DB restringido a investigacion no comercial) |
| Formato de pesos | PyTorch (`model.pt` con pesos, config, nombres de clase y metricas) |

## Arquitectura y entrenamiento

La red es una ResNet-18 preentrenada en MS-Celeb-1M y ajustada sobre RAF-DB a 224x224. El entrenamiento sigue el esquema Ada-CM (adaptive confidence margin): se parte de 2000 imagenes etiquetadas y se anaden 10.271 imagenes no etiquetadas del split de entrenamiento de RAF-DB, usando pseudoetiquetas con un margen de confianza adaptativo. El checkpoint publicado corresponde a los pesos EMA finales de la semilla 5.

Como preprocesado de entrenamiento se aplicaron random resized crops y RandAugment; en inferencia no se usa ninguno de los dos. La normalizacion es la estandar de ImageNet: `mean=[0.485, 0.456, 0.406]` y `std=[0.229, 0.224, 0.225]`, tras redimensionar el lado corto a 224 y aplicar `ToTensor`. No se documenta uso de RLHF, DPO ni tecnicas de decodificacion especulativa, al no tratarse de un modelo generativo.

## Capacidades

- Clasificacion de expresiones faciales en 7 clases: `Surprise`, `Fear`, `Disgust`, `Happiness`, `Sadness`, `Anger`, `Neutral`.
- Prediccion sobre imagenes de cara alineadas del mismo tipo que RAF-DB, a 224x224.
- Carga autonoma mediante `model.load(repo_id)` y prediccion con `model.predict(net, path)`, sin necesidad del pipeline de entrenamiento.
- Demo de linea de comandos incluida (`example.py`).
- Pesos acompanados de configuracion, nombres de clase y metricas dentro de `model.pt`, sin clases serializadas con pickle.
- No soporta tool calling, agentes, razonamiento multi-paso, texto, audio ni vision general: es exclusivamente un clasificador de imagenes.

## Casos de uso

- Revision de literatura en FER semi-supervisado: sirve como punto de referencia reproducible (semilla 5, 2000 etiquetas) para comparar metodos de pseudoetiquetado en RAF-DB con la misma particion.
- Estudio de calibracion de confianza: el checkpoint publica ECE de 0,134 en 10 bins, util para analizar si las pseudoetiquetas de Ada-CM mejoran o degradan la calibracion frente a entrenamiento supervisado.
- Analisis de errores por clase: al ser debil en miedo, tristeza y neutro, permite estudiar confusiones entre esas clases y disenar estrategias de muestreo activo.
- Prototipado academico de demos de reconocimiento emocional: con `example.py` se puede clasificar una cara alineada en local para validar hipotesis antes de escalar a un dataset mayor.
- Evaluacion de preentrenamiento facial: comparar el efecto de MS-Celeb-1M frente a otros preentrenamientos (ImageNet) manteniendo el mismo backbone y presupuesto de etiquetas.
- Generacion de pseudoetiquetas para conjuntos no etiquetados: el modelo puede etiquetar caras alineadas de un corpus propio como paso previo a un ciclo de autoentrenamiento, siempre en contexto de investigacion.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precision de test (RAF-DB) | 80,64 % |
| Macro-F1 | 73,22 % |
| ECE (10 bins) | 0,134 |

No se han publicado resultados de benchmarks adicionales (por ejemplo, MMLU, HumanEval o GSM8K) en la informacion disponible, ya que el modelo no es de texto ni generativo. Tampoco se ofrecen comparativas numericas con otros metodos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para una ResNet-18 a 224x224 en fp32 se situa en el orden de cientos de MB a 1 GB, aunque el dato no esta publicado.
- GPU recomendadas: no disponible; cualquier GPU con soporte CUDA es suficiente por el tamano del backbone.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU consumer con CUDA (por ejemplo, series GTX 10xx en adelante), aunque no se documenta una lista oficial.
- Opciones de despliegue: PyTorch nativo mediante `model.py` y `example.py`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Backbone | Etiquetas usadas | Precision test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `phungthanhtu/rafdb-fer-adacm-2000` | ResNet-18 (MS-Celeb-1M) | 2000 + 10.271 sin etiquetar | 80,64 % | other (no comercial) | Hugging Face |
| `phungthanhtu/rafdb-fer-adacm-100` | ResNet-18 | 100 + no etiquetadas | no disponible en esta ficha | other | Hugging Face |
| `phungthanhtu/rafdb-fer-adacm-400` | ResNet-18 | 400 + no etiquetadas | no disponible en esta ficha | other | Hugging Face |
| `phungthanhtu/rafdb-fer-adacm-4000` | ResNet-18 | 4000 + no etiquetadas | no disponible en esta ficha | other | Hugging Face |

Las cifras de los presupuestos 100, 400 y 4000 no aparecen en la informacion proporcionada; solo se confirma su publicacion como repositorios independientes. No se dispone de comparativas con modelos externos de FER en la informacion disponible.

## Limitaciones y advertencias

- Entrenado con solo 2000 imagenes etiquetadas: es mas debil en miedo, tristeza y neutro, las clases mas confundidas segun el informe asociado.
- Licencia `other` ligada a RAF-DB, que restringe el uso a investigacion no comercial; no debe usarse sobre personas en produccion.
- Requiere caras alineadas similares a las de RAF-DB; el rendimiento fuera de esa distribucion no esta evaluado.
- No es un modelo de proposito general: no procesa texto, audio ni imagenes no faciales.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si hay riesgo de predicciones sobreconfiadas; el ECE de 0,134 indica una calibracion imperfecta.
- Sesgos demograficos y de iluminacion no cuantificados en la documentacion disponible.
- El repositorio ocupa 0,0 GB segun los metadatos; verificar la integridad de los pesos al descargar.

## Enlaces

- Hugging Face: https://huggingface.co/phungthanhtu/rafdb-fer-adacm-2000
- Repositorio con todas las semillas: https://huggingface.co/phungthanhtu/rafdb-fer-checkpoints
- Presupuesto 100 etiquetas: https://huggingface.co/phungthanhtu/rafdb-fer-adacm-100
- Presupuesto 400 etiquetas: https://huggingface.co/phungthanhtu/rafdb-fer-adacm-400
- Presupuesto 4000 etiquetas: https://huggingface.co/phungthanhtu/rafdb-fer-adacm-4000
