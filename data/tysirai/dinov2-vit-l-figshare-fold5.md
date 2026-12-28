# tysirai/DINOv2-ViT-L-Figshare-fold5

## Resumen

DINOv2-ViT-L-Figshare-fold5 es un modelo de clasificación multiclase de imagenes medicas publicado por TysirAI. Se construye sobre el encoder visual DINOv2 ViT-L/14 preentrenado por Meta AI (Oquab et al., TMLR 2024) y anade una cabeza lineal de regresion logistica entrenada sobre el conjunto de datos Figshare Brain Tumor Cls para distinguir tres tipos de tumor cerebral: meningioma, glioma y tumor pituitario.

El modelo es un "probe" congelado: el encoder no se ajusta durante el entrenamiento, solo se entrena la cabeza de clasificacion sobre caracteristicas estandarizadas. El paquete publicado incluye unicamente la cabeza lineal; los pesos del encoder se cargan en tiempo de ejecucion desde el repositorio de timm `vit_large_patch14_dinov2.lvd142m` en un commit fijado y con verificacion SHA-256.

Es relevante para evaluar la viabilidad de reutilizar caracteristicas visuales auto-supervisadas de proposito general en tareas de clasificacion medica con pocos datos etiquetados. El fold5 forma parte de una validacion cruzada de cinco particiones: cada probe se entrena sin el fold sobre el que se evalua, por lo que no debe puntuarse en otro fold.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder ViT-L/14 DINOv2 congelado + cabeza lineal (regresion logistica) |
| Parametros totales | No disponible (el repo de pesos mide 0,0 GB; aloja solo la cabeza lineal) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada de imagen; DINOv2 ViT-L/14 usa parches de 14x14) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (tarea de vision) |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento: no publicos, CC-BY-4.0 (Figshare) |
| Formato de pesos | safetensors (cabeza lineal); encoder cargado externamente desde timm en commit fijado |

## Arquitectura y entrenamiento

El encoder es un Vision Transformer de DINOv2 ViT-L/14 preentrenado de forma auto-supervisada sobre el dataset LVD-142M (imagenes naturales). Durante el entrenamiento de esta tarea el encoder permanece congelado y solo se ajusta la cabeza. La cabeza es una regresion logistica de scikit-learn sobre caracteristicas estandarizadas, con la estandarizacion plegada dentro de la cabeza y C = 0,01, seleccionado por balanced accuracy sobre 256 filas del 10% de los pacientes de los folds 1 a 4 (semilla 0). Tras la seleccion, se ajusta sobre las 2421 filas totales de los cuatro folds.

El conjunto de entrenamiento es `tysirai/Figshare-Brain-Tumor-Cls@v1`, derivado de datos Figshare bajo licencia CC-BY-4.0 (datos de entrenamiento no publicos segun la model card). La receta de entrenamiento es `probe/1` con configuracion `src/tysirai/packs/brain/recipes/dinov2-vitl-figshare-v1.yaml`. El protocolo es `brain/figshare-fold5@v1`.

## Capacidades

- Clasificacion multiclase de imagenes medicas en tres categorias: meningioma, glioma y tumor pituitario.
- Salida por lotes con logits (`cls:logits`, forma B x C), probabilidades (`cls:probs`, opcional) y etiqueta predicha (`cls:label`, opcional, int64).
- Extraccion de caracteristicas a traves del encoder DINOv2 ViT-L/14.
- Inferencia en modo probe con pesos del encoder verificados por SHA-256 en tiempo de carga.
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Prototipado de clasificacion de tumores cerebrales a partir de imagenes de RM: carga las caracteristicas DINOv2 del encoder y aplica la cabeza lineal para obtener la probabilidad de cada clase, util como linea base rapida frente a modelos entrenados desde cero.
- Evaluacion de la calidad de caracteristicas visuales auto-supervisadas: mide la balanced accuracy del probe en el fold5 (0,871) frente a otros encoders ViT para decidir que backbone conviene para una tarea medica concreta.
- Investigacion de validacion cruzada: compara resultados entre los cinco probes de la serie (folds 1 a 5) para medir varianza entre particiones en un conjunto de datos pequeno.
- Generacion de pseudoetiquetas en un pipeline de anotacion: usa las probabilidades del modelo para priorizar imagenes a revisar manualmente por un radiologo.
- Docencia y analisis metodologico: sirve como ejemplo reproducible de ajuste de una cabeza lineal sobre un encoder congelado, con todos los hiperparametros documentados en la model card.
- Prueba de concepto de integracion de modelos hosted de TysirAI: la interfaz `tysirai.load("hf://tysirai/DINOv2-ViT-L-Figshare-fold5@v1")` permite evaluar el flujo de carga y las salidas de un modelo de vision en la plataforma.

## Benchmarks y rendimiento

Resultados publicados en la model card para el proxy fold5 (protocolo `brain/figshare-fold5@v1`):

| Metrica | Valor | Notas |
|---|---|---|
| Balanced accuracy | 0,871 | Intervalo del 95%: 0,844 a 0,897, remuestreando cortes (un tablero que remuestrea pacientes completos daria un intervalo mas ancho) |
| Accuracy | 0,883 | No disponible el intervalo de confianza |
| Macro F1 | 0,870 | No disponible el intervalo de confianza |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) por tratarse de una tarea de clasificacion de vision; los parametros de la comparativa con otros modelos no estan disponibles en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 0,0 GB y solo contiene la cabeza lineal; el encoder DINOv2 ViT-L/14 se carga externamente, por lo que el consumo real depende de ese backbone.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: TysirAI (carga via `tysirai.load` con URI `hf://tysirai/DINOv2-ViT-L-Figshare-fold5@v1`). vLLM, llama.cpp, Ollama y TGI no son aplicables a esta tarea de vision y no se mencionan en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DINOv2-ViT-L-Figshare-fold5 | Cabeza lineal (pesos del encoder externos) | No disponible | Apache-2.0 | Hugging Face / TysirAI |
| DINOv2-ViT-L-Figshare (fold1) | Cabeza lineal (encoder externo) | No disponible | Apache-2.0 | Hugging Face / TysirAI |
| Probes analogs de la serie fold2, fold3 y fold4 | Cabeza lineal (encoder externo) | No disponible | Apache-2.0 | No verificada en la informacion proporcionada |
| timm/vit_large_patch14_dinov2.lvd142m | ViT-L/14 (tamano no disponible) | No disponible | Apache-2.0 | Hugging Face (commit fijado) |

Los modelos similares disponibles son las otras particiones de la misma serie de cross-validation. No se dispone de comparativa cuantitativa frente a otros clasificadores entrenados sobre el mismo conjunto de datos.

## Limitaciones y advertencias

- Uso solo para investigacion; la model card indica explicitamente que no debe usarse para diagnostico.
- El modelo se ha entrenado sobre los folds 1 a 4 y se evalua en el fold5. No debe puntuarse en los folds 1 a 4, ya que forman parte del entrenamiento.
- El intervalo de confianza de la balanced accuracy se calcula remuestreando cortes, no pacientes completos; un protocolo que remuestree pacientes dara un intervalo mas ancho.
- Solo cubre tres clases (meningioma, glioma y tumor pituitario); no es una herramienta general para cualquier patologia cerebral.
- El encoder no esta alojado en el repositorio del modelo; la carga depende de que `timm/vit_large_patch14_dinov2.lvd142m` este disponible en el commit fijado y supere la verificacion SHA-256.
- Los datos de entrenamiento originales no son publicos; la licencia Figshare CC-BY-4.0 impone condiciones de atribucion que conviene revisar antes de reutilizar los derivados.
- La cabeza es una regresion logistica simple, sin calibracion especifica ni capacidad de segmentacion; las probabilidades no estan validadas para uso clinico cuantitativo.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/DINOv2-ViT-L-Figshare-fold5
- Repositorio del encoder timm: https://huggingface.co/timm/vit_large_patch14_dinov2.lvd142m
- Codigo original DINOv2: https://github.com/facebookresearch/dinov2
- Paper DINOv2: Oquab et al., DINOv2: Learning Robust Visual Features without Supervision, TMLR 2024
- Dataset de entrenamiento: tysirai/Figshare-Brain-Tumor-Cls@v1 (Figshare, CC-BY-4.0)
