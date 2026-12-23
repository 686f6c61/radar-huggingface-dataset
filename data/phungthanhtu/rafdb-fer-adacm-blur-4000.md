# phungthanhtu/rafdb-fer-adacm-blur-4000

## Resumen

`phungthanhtu/rafdb-fer-adacm-blur-4000` es un checkpoint de reconocimiento de expresiones faciales (FER) entrenado con el metodo Ada-CM en regimen semi-supervisado sobre el conjunto RAF-DB. Lo publica el usuario de Hugging Face phungthanhtu como parte de un estudio de ablacion sobre presupuestos de datos etiquetados: esta version concreta corresponde al presupuesto de 4000 imagenes etiquetadas, combinadas con 8271 imagenes no etiquetadas del split de entrenamiento de RAF-DB.

El modelo emplea una ResNet-18 preentrenada en MS-Celeb-1M a resolucion 224x224 y clasifica cada rostro alineado en una de siete emociones basicas (sorpresa, miedo, asco, felicidad, tristeza, ira y neutral). La innovacion del metodo es la adicion de un desenfoque gaussiano (sigma entre 0.1 y 1.0, con probabilidad 0.5) a la vista fuerte de las imagenes no etiquetadas, lo que actua como perturbacion de consistencia en el aprendizaje semi-supervisado.

Su relevancia es acotada pero clara: sirve como referencia reproducible para investigacion en FER con pocas etiquetas, con metricas publicadas (82.07% de accuracy de test, 75.07% de macro-F1 y ECE de 0.123) y pesos finales EMA del seed 5. No es un modelo de proposito general ni multilingue: es un clasificador de vision de dominio especifico, orientado exclusivamente a investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet-18 (CNN) preentrenada en MS-Celeb-1M, entrada 224x224 |
| Parametros totales | no disponible (ResNet-18 estandar, aproximadamente 11,7 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (clasificador de imagenes) |
| Licencia | other (RAF-DB restringido a investigacion no comercial) |
| Formato de pesos | `model.pt` (PyTorch, pesos + config + nombres de clase + metricas, sin clases serializadas) |

## Arquitectura y entrenamiento

La red es una ResNet-18 estandar con backbone preentrenado en MS-Celeb-1M, adaptada a clasificacion de 7 clases sobre rostros alineados de 224x224 pixeles. El entrenamiento sigue el esquema Ada-CM (aprendizaje semi-supervisado con consistencia adaptativa) y se ejecuta sobre 4000 imagenes etiquetadas mas 8271 imagenes no etiquetadas del split de entrenamiento de RAF-DB. La variante publicada aqui anade un desenfoque gaussiano con sigma en el rango 0.1-1.0 y probabilidad 0.5 a la vista fuerte de las imagenes no etiquetadas, como aumento de datos en la rama de consistencia.

El preprocesado de entrenamiento incluye random resized crops y RandAugment; en inferencia no se aplica ninguno de los dos. La normalizacion es la estandar de ImageNet (media [0.485, 0.456, 0.406], desviacion [0.229, 0.224, 0.225]) tras redimensionar el lado corto a 224. Los pesos publicados son los pesos EMA finales del seed 5. No se documenta en la model card el uso de RLHF, DPO ni tecnicas de decodificacion especulativa, que no aplican a este tipo de modelo.

## Capacidades

- Clasificacion de expresiones faciales en 7 clases: `Surprise`, `Fear`, `Disgust`, `Happiness`, `Sadness`, `Anger`, `Neutral`.
- Inferencia sobre imagenes de rostro alineado con el mismo formato que RAF-DB.
- Carga autonoma mediante `model.load()` desde el Hub, que descarga los pesos, reconstruye la red y la devuelve en modo eval sin depender del pipeline de entrenamiento.
- API de prediccion incluida en `model.py` (`predict()`) y demo de linea de comandos en `example.py`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un clasificador de vision puro.
- No dispone de modo thinking, vision generativa, audio ni generacion de texto.

## Casos de uso

- Investigacion en aprendizaje semi-supervisado: el checkpoint reproduce la fila de presupuesto 4000 del estudio, por lo que sirve como linea base para comparar metodos de consistencia o aumentos de datos bajo el mismo protocolo y split.
- Analisis de emociones en conjuntos academicos: aplicable a corpus de caras alineadas con distribucion similar a RAF-DB para obtener etiquetas de 7 clases y estudiar confusiones entre clases.
- Generacion de pseudo-etiquetas para entrenamiento posterior: al ser un modelo semi-supervisado con ECE moderado (0.123), puede usarse para etiquetar imagenes no etiquetadas en un pipeline de destilacion o autoentrenamiento dentro de un entorno de investigacion.
- Evaluacion de calibracion: las metricas de ECE publicadas permiten usar el modelo como caso de estudio en tecnicas de calibracion de clasificadores de vision.
- Benchmark de robustez a perturbaciones: la variante con desenfoque gaussiano en la vista fuerte permite comparar el efecto de perturbaciones de consistencia frente a los checkpoints sin blur del mismo autor.
- Reproduccion de experimentos: el repositorio fija el seed 5 y publica los demas presupuestos (100, 400, 2000, 4000), lo que facilita replicar curvas de rendimiento frente al numero de etiquetas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Accuracy de test | 82.07% |
| Macro-F1 | 75.07% |
| ECE (10 bins) | 0.123 |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos en la model card; solo se ofrecen estas tres metricas del checkpoint.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, del orden de 1-2 GB para un lote pequeno a 224x224 con ResNet-18 en precision completa; no se publican cifras oficiales.
- GPU recomendadas: cualquier GPU consumer reciente es suficiente (RTX 3060, RTX 4090); tambien funciona en CPU para inferencia por imagen.
- Cabe sin problemas en GPU consumer de gama baja y en entornos sin GPU.
- Opciones de despliegue: el repositorio solo documenta PyTorch (`torch`, `torchvision`, `pillow`, `huggingface_hub`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto/Entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `rafdb-fer-adacm-blur-4000` | ResNet-18 | ~11,7 M (no disponible en card) | Imagen 224x224 | 82.07% acc, 75.07% macro-F1 | other (RAF-DB no comercial) | Hugging Face |
| `rafdb-fer-adacm-blur-2000` | ResNet-18 | no disponible | Imagen 224x224 | no disponible en esta ficha | other | Hugging Face |
| `rafdb-fer-adacm-blur-100` | ResNet-18 | no disponible | Imagen 224x224 | no disponible en esta ficha | other | Hugging Face |

El autor publica variantes del mismo metodo con distintos presupuestos de etiquetas (`100`, `400`, `2000`, `4000`) y todos los seeds en `phungthanhtu/rafdb-fer-checkpoints`. No se dispone de datos de benchmarks de modelos externos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo se entreno con solo 4000 imagenes etiquetadas; segun la propia model card, es mas debil en las clases `Fear`, `Sadness` y `Neutral`, que son las mas confundidas en el informe.
- Uso previsto exclusivamente de investigacion sobre rostros alineados similares a RAF-DB; no debe emplearse en produccion con personas reales.
- La licencia de RAF-DB es no comercial, por lo que el checkpoint hereda esa restriccion y no es apto para uso comercial.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de clasificacion erronea en emociones sutiles o mal representadas en el conjunto de entrenamiento.
- El ECE de 0.123 indica una calibracion moderada; las probabilidades de salida no deben interpretarse como confianza exacta sin recalibracion.
- El checkpoint publicado corresponde unicamente al seed 5; la variabilidad entre seeds debe consultarse en el repositorio de checkpoints del autor.
- No se documentan sesgos demograficos, de genero, edad o etnia; dado el tamano del conjunto etiquetado, es esperable un sesgo de dominio hacia la distribucion de RAF-DB.
- No hay soporte multilingue ni de texto: cualquier uso fuera de clasificacion de imagenes de rostro alineado queda fuera de su ambito.

## Enlaces

- Hugging Face: https://huggingface.co/phungthanhtu/rafdb-fer-adacm-blur-4000
- Repositorio de todos los seeds: https://huggingface.co/phungthanhtu/rafdb-fer-checkpoints
- Variante con presupuesto 2000: https://huggingface.co/phungthanhtu/rafdb-fer-adacm-blur-2000
- Variante con presupuesto 400: https://huggingface.co/phungthanhtu/rafdb-fer-adacm-blur-400
- Variante con presupuesto 100: https://huggingface.co/phungthanhtu/rafdb-fer-adacm-blur-100
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
