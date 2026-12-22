# Vieeeen/otflow-shap-cifar10-1rf-100k

## Resumen

OTFlow-SHAP on CIFAR-10 es un paquete de checkpoints publicado por el usuario Vieeeen que permite reproducir el pipeline de explicabilidad OTFlow-SHAP sobre el conjunto de datos CIFAR-10. Incluye dos componentes separados: un modelo de flujo rectificado (Rectified Flow, 1-RF) con arquitectura NCSN++ que actua como campo de velocidad, y un clasificador ResNet-18 preentrenado en CIFAR-10 de forma independiente. El explainer OTFlow-SHAP no se distribuye como pesos, sino que se ejecuta mediante el codigo del repositorio de GitHub asociado.

Este lanzamiento es relevante porque los pesos originales del paper se perdieron; el autor reentreno el flujo desde cero en cuatro GPU NVIDIA GH200 y lo detuvo en 100.000 pasos de los 300.000 planificados, por lo que el checkpoint lleva la marca `complete=False`. El paquete pesa 0,3 GB y esta pensado para investigacion en IA explicable (XAI), no para inferencia generativa de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NCSN++ (campo de velocidad para Rectified Flow) + ResNet-18 (clasificador) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision sobre imagenes de 32x32) |
| Tipos de cuantizacion | no disponible (checkpoints en precision de entrenamiento, `.pth` y `.bin`) |
| Idiomas soportados | no disponible (modelo de vision, no linguistico) |
| Licencia | MIT (modelo); ResNet-18 MIT; ficheros NCSN++ Apache 2.0 |
| Formato de pesos | PyTorch: `ema_100000.pth` (flujo) y `classifier/pytorch_model.bin` (clasificador) |

## Arquitectura y entrenamiento

El componente principal es un modelo de flujo rectificado con backbone NCSN++, entrenado sobre las 50.000 imagenes del split de entrenamiento de CIFAR-10 a 32x32 pixeles. El entrenamiento se realizo con batch global de 512 (128 por GPU) en cuatro NVIDIA GH200, con decaimiento EMA de 0.9999. Se detuvo en 100.000 pasos de un plan de 300.000, de ahi el flag `complete=False` en el checkpoint; los pesos EMA son los destinados a inferencia. Los ficheros fuente de NCSN++ conservan la atribucion a Google Research y la licencia Apache 2.0.

El clasificador es un ResNet-18 preentrenado en CIFAR-10 por Eduardo Dadalto, usado sin reentrenamiento ni ajuste fino. El explainer OTFlow-SHAP es un componente separado que combina el flujo rectificado con Gradientes Integrados (Integrated Gradients) para atribuir predicciones; no se distribuye como checkpoint, sino como codigo en el repositorio de GitHub. El fichero `model_config.json` registra arquitectura, preprocesado, hashes de checkpoints y la revision fijada del clasificador.

## Capacidades

- Generacion de imagenes 32x32 mediante integracion del campo de velocidad (Rectified Flow, 1-RF).
- Clasificacion de imagenes CIFAR-10 en 10 clases mediante el ResNet-18 incluido.
- Explicabilidad de atribuciones: soporte para OTFlow-SHAP y para Gradientes Integrados estandar (Standard IG) como linea base.
- Evaluacion con protocolos de deletion (Zero y Blur) en modo logit y modo probabilidad.
- Reutilizacion: el explainer puede emparejarse con otros modelos de Rectified Flow o de optimal transport flow entrenados en otros datasets.
- No soporta texto, tool calling, agentes, vision general ni capacidades multilingues.

## Casos de uso

- Investigacion en XAI sobre vision: ejecutar OTFlow-SHAP frente a Standard IG en CIFAR-10 con el pipeline incluido, usando las 482 imagenes filtradas (probabilidad > 0.8) para comparar AUC de deletion.
- Reproduccion de resultados del paper: el paquete permite reconstruir la comparativa de deletion Zero y Blur en modo logit y probabilidad, aunque con el checkpoint reentrenado en lugar del original.
- Desarrollo de metodos de atribucion: usar el flujo y el clasificador como banco de pruebas para nuevas tecnicas de explicabilidad basadas en flujos rectificados.
- Transferencia a otros dominios: emparejar el explainer con un Rectified Flow entrenado en el dataset objetivo (por ejemplo, imagenes medicas o industriales) y reutilizar el codigo de atribucion.
- Docencia y formacion: ejemplo autocontenido de 0,3 GB para ilustrar la relacion entre transporte optimo, flujos rectificados y Gradientes Integrados.
- Validacion de robustez de explicaciones: medir la estabilidad de atribuciones ante perturbaciones (deletion Zero y Blur) en un subconjunto controlado de CIFAR-10.
- Benchmarking de pipelines XAI: comparar coste computacional y calidad de atribucion entre metodos sobre un modelo de vision pequeno y reproducible.

## Benchmarks y rendimiento

Resultados de deletion AUC (media ± desviacion estandar de la muestra) sobre 482 imagenes de test de CIFAR-10 (seed 42, probabilidad de clase predicha > 0,8, incluyendo 14 mal clasificadas). Menor es mejor.

### Logit deletion (protocolo del paper)

| Metodo | Deletion Zero ↓ | Deletion Blur ↓ |
|---|---:|---:|
| Standard IG | 1,1383 ± 2,0219 | 3,9792 ± 2,8823 |
| OTFlow-SHAP | **0,9091 ± 1,9255** | **2,5988 ± 3,2074** |

### Probability deletion

| Metodo | Deletion Zero ↓ | Deletion Blur ↓ |
|---|---:|---:|
| Standard IG | 0,1749 ± 0,1924 | 0,4226 ± 0,2749 |
| OTFlow-SHAP | **0,1609 ± 0,1788** | **0,3031 ± 0,2943** |

En este subconjunto, OTFlow-SHAP obtuvo AUC medio inferior a Standard IG en Zero y Blur bajo ambos modos de puntuacion. No se han publicado resultados de benchmarks adicionales (por ejemplo, FID o exactitud del clasificador) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; por el tamano del repo (0,3 GB) y el uso de imagenes 32x32, cabe con holgura en GPU consumer.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; el entrenamiento se realizo en cuatro NVIDIA GH200, pero la inferencia no requiere ese hardware.
- Cabe en GPU consumer: si, practicamente cualquier GPU moderna (RTX 3060 o superior) es suficiente.
- Opciones de despliegue: PyTorch (el paquete se distribuye como checkpoints `.pth` y `.bin` con `library_name: pytorch`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos de la misma categoria en la informacion proporcionada. Como referencia interna, el unico punto de comparacion documentado es Standard IG frente a OTFlow-SHAP sobre el mismo clasificador ResNet-18 y el mismo flujo reentrenado (ver seccion de benchmarks). Otras alternativas de flujos rectificados para CIFAR-10 o de metodos de atribucion como Grad-CAM, SHAP clasico o Integrated Gradients no aparecen evaluadas en la model card.

## Limitaciones y advertencias

- Los pesos originales del paper se perdieron; este checkpoint es un reentrenamiento detenido en 100.000 de 300.000 pasos (`complete=False`), por lo que no reproduce exactamente los resultados publicados.
- El clasificador es un ResNet-18 preentrenado por un tercero y no se ha ajustado; su comportamiento condiciona todas las atribuciones.
- Los resultados de deletion se calcularon sobre un subconjunto filtrado de 482 imagenes (probabilidad > 0,8), no sobre el test completo de CIFAR-10, lo que limita la generalizacion de las cifras.
- Las desviaciones estandar reportadas son grandes en relacion con las medias (por ejemplo, 0,9091 ± 1,9255 en Deletion Zero logit), lo que indica alta variabilidad entre imagenes.
- Modelo de vision limitado a 32x32 y 10 clases; no es apto para tareas generativas de proposito general ni para imagenes de mayor resolucion sin reentrenamiento.
- Restricciones de licencia: el modelo es MIT, pero los ficheros NCSN++ conservan Apache 2.0 con atribucion a Google Research; hay que respetar ambas licencias en uso comercial.
- No se proporcionan garantias de robustez frente a datos fuera de distribucion ni sesgos especificos documentados.
- El explainer OTFlow-SHAP depende del codigo del repositorio de GitHub; sin ese codigo los checkpoints por si solos no reproducen el pipeline completo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Vieeeen/otflow-shap-cifar10-1rf-100k
- Clasificador ResNet-18 de Eduardo Dadalto: https://huggingface.co/edadaltocg/resnet18_cifar10/tree/ccacbae365101b9bfa45e1f17f4acac30c2601b2
- Busqueda de modelos Rectified Flow en Hugging Face: https://huggingface.co/models?search=rectified%20flow
- Busqueda de modelos optimal transport flow en Hugging Face: https://huggingface.co/models?search=optimal%20transport%20flow
- Repositorio OTFlow-SHAP en GitHub: no disponible (la model card lo menciona sin enlace directo)
- Paper original: no disponible en la informacion proporcionada
