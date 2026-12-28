# tysirai/ViT-L-IN21k-Figshare-fold2

## Resumen

`tysirai/ViT-L-IN21k-Figshare-fold2` es un modelo de clasificacion multiclase de imagenes medicas publicado por TysirAI el 27 de diciembre de 2026. Se trata de un clasificador de tumores cerebrales construido sobre un encoder Vision Transformer Large preentrenado en ImageNet-21k y afinado en ImageNet-1k (checkpoint `timm/vit_large_patch16_224.augreg_in21k_ft_in1k`), al que se anade una cabeza lineal para distinguir tres tipos de tumor: meningioma, glioma y tumor pituitario.

La arquitectura es la de un ViT-L con parches de 16x16 y resolucion de entrada de 224x224. El encoder se mantiene congelado y la cabeza es una regresion logistica de scikit-learn sobre caracteristicas estandarizadas, con regularizacion C = 0.01. El modelo forma parte de una validacion cruzada de cinco particiones, y esta version corresponde concretamente a la particion (fold) 2.

Su relevancia es acotada pero clara: a diferencia de los LLM de proposito general, aqui se publica un modelo especializado de vision medica con protocolo de evaluacion reproducible, datos de entrenamiento trazables (dataset Figshare de tumores cerebrales en Hugging Face) y metricas de validacion declaradas. Es util para desarrolladores e investigadores que necesitan un baseline de clasificacion de imagenes medicas con licencia permisiva (Apache-2.0) y una interfaz programatica declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer Large (ViT-L), parches 16x16, resolucion 224x224, con cabeza lineal de regresion logistica estandarizada |
| Parametros totales | no disponible (pesos del encoder no alojados en el repo; el parametro de recuento no esta verificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision por imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento: terminos de acceso de ImageNet y CC-BY-4.0 (Figshare) |
| Formato de pesos | safetensors (encoder cargado desde `timm/vit_large_patch16_224.augreg_in21k_ft_in1k`, commit `0930ab3308b84cb2ae091a4a80703c459412a4c7`; la carpeta del modelo contiene la cabeza lineal) |

## Arquitectura y entrenamiento

El backbone es el ViT-L de Steiner et al. ("How to train your ViT? Data, Augmentation, and Regularization in Vision Transformers", TMLR 2022), preentrenado primero en ImageNet-21k y afinado despues en ImageNet-1k. Sobre ese encoder congelado se entrena una cabeza de clasificacion multiclase para tres clases de tumor cerebral (meningioma, glioma y tumor pituitario) usando el dataset `tysirai/Figshare-Brain-Tumor-Cls@v1`.

El procedimiento de ajuste es una regresion logistica de scikit-learn sobre caracteristicas estandarizadas, con la estandarizacion doblada dentro de la cabeza y C = 0.01. El hiperparametro C se selecciono maximizando balanced accuracy sobre 247 filas (10 % de los pacientes) de las particiones fold1, fold3, fold4 y fold5 con semilla 0, y la cabeza final se ajusto sobre las 2385 filas de esas cuatro particiones. Las particiones de entrenamiento son fold1, fold3, fold4 y fold5; la particion fold2 queda fuera del entrenamiento y se emplea para evaluar. No hay RLHF ni DPO, al no tratarse de un modelo generativo.

## Capacidades

- Clasificacion multiclase de imagenes de resonancia magnetica cerebral en tres categorias: meningioma, glioma y tumor pituitario.
- Salida de logits por clase (`cls:logits`, tensor B x C).
- Salida opcional de probabilidades (`cls:probs`) y etiqueta predicha (`cls:label`).
- Interfaz programatica en Python mediante la libreria `tysirai`: carga desde `hf://tysirai/ViT-L-IN21k-Figshare-fold2@v1` y llamada `model(images=images)`.
- Inferencia por lotes sobre imagenes (dimenson de batch B).
- No dispone de tool calling, generacion de texto, capacidades de agente ni soporte multilingue, al no ser un modelo de lenguaje.

## Casos de uso

- Investigacion academica en clasificacion de tumores cerebrales: el modelo sirve como baseline reproducible con protocolo de validacion cruzada explicitado y particiones identificadas, lo que permite comparar metodos de ajuste fino sobre el mismo encoder ViT-L.
- Prototipado de pipelines de vision medica: la interfaz `model(images=images)` con logits, probabilidades y etiqueta permite integrar el modelo en notebooks y pruebas de concepto de clasificacion sin escribir codigo de inferencia desde cero.
- Evaluacion de tecnicas de adaptacion con encoder congelado: al separar encoder (cargado desde timm) y cabeza lineal (regresion logistica), resulta util para medir el rendimiento de clasificadores lineales sobre representaciones ViT-L frente a ajuste completo.
- Audicion de datos medicos: el modelo permite reproducir el entrenamiento sobre el dataset Figshare de tumores cerebrales y comprobar el efecto de particiones, tamaños de muestra y estandarizacion en metricas como balanced accuracy y macro F1.
- Docencia y formacion en machine learning aplicado: el flujo completo (encoder preentrenado, ajuste de una cabeza, validacion cruzada con seleccion de hiperparametros por balanced accuracy) resulta un ejemplo didactico autocontenido.
- Benchmarking interno de infraestructura de servido de modelos de vision: dado su interfaz simple y pesos embebidos en safetensors, puede emplearse para validar despliegues de inferencia de ViT-L en entornos TysirAI.

## Benchmarks y rendimiento

Metricas declaradas por el autor para la particion fold2 (protocolo `brain/figshare-fold2@v1`):

| Metrica | Valor | Intervalo 95 % |
|---|---|---|
| Balanced accuracy | 0.893 | 0.866 a 0.916 (remuestreando cortes; un tablero que remuestrea pacientes completos daria un intervalo mas ancho) |
| Accuracy | 0.906 | no disponible |
| Macro F1 | 0.898 | no disponible |

No se han publicado resultados comparativos frente a otros modelos (MMLU, HumanEval, GSM8K u otros benchmarks) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio tiene un tamano de 0.0 GB porque los pesos del encoder no se copian en el repo y se cargan desde `huggingface.co/timm/...`; no hay datos de consumo de VRAM publicados.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por la arquitectura ViT-L y la resolucion 224x224 se puede asumir que la inferencia requiere una GPU con memoria suficiente para el encoder, pero no hay cifras verificadas.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: libreria `tysirai` mediante `tysirai.load("hf://tysirai/ViT-L-IN21k-Figshare-fold2@v1")`; el encoder se carga desde el repositorio timm fijado a un commit concreto. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/ViT-L-IN21k-Figshare-fold2 | no disponible | imagen 224x224 | balanced accuracy 0.893 (fold2) | Apache-2.0 | Hugging Face, 0 descargas |
| timm/vit_large_patch16_224.augreg_in21k_ft_in1k | no disponible en la informacion dada | imagen 224x224 | no disponible | Apache-2.0 | Hugging Face, encoder base sin cabeza medica |
| tysirai/ViT-L-IN21k-Figshare (fold1) | no disponible | imagen 224x224 | no disponible en la informacion dada | Apache-2.0 | Hugging Face, otra particion del mismo protocolo |
| Otros clasificadores de tumores cerebrales | no disponible | imagenes medicas | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Uso exclusivamente de investigacion: la model card indica explicitamente "Research use only; not for diagnosis". No debe emplearse en decisiones clinicas.
- La particion fold2 no debe evaluarse con datos de otras particiones: el modelo se entreno sobre fold1, fold3, fold4 y fold5, por lo que puntuar sobre esas particiones produce fuga de datos y resultados inflados.
- El intervalo de confianza del 0.893 de balanced accuracy se calculo remuestreando cortes, no pacientes completos; el propio autor advierte que un intervalo por paciente seria mas ancho, lo que sugiere que la variabilidad real es mayor que la reportada.
- Los pesos del encoder no estan alojados en el repositorio: dependen de la disponibilidad del commit fijado `0930ab3308b84cb2ae091a4a80703c459412a4c7` en `timm/vit_large_patch16_224.augreg_in21k_ft_in1k` y de una comprobacion SHA-256.
- Dataset subyacente (Figshare) sujeto a licencia CC-BY-4.0; ImageNet bajo sus terminos de acceso. Las condiciones de reutilizacion de los datos son independientes de la licencia Apache-2.0 del modelo.
- Al tratarse de un clasificador con encoder congelado y una regresion logistica, su capacidad de adaptacion a dominios o clases distintas de las tres (meningioma, glioma y tumor pituitario) es muy limitada.
- No hay informacion sobre sesgos, composicion demografica del dataset, rendimiento por subgrupos, calibracion de probabilidades ni comportamiento fuera de dominio.
- El vector de conocimientos de la model card no esta verificado y no se ha publicado pipeline de Hugging Face asociado al repositorio.
- Riesgo de alucinacion no aplica en sentido generativo, pero las probabilidades de clase son las de una regresion logistica y deben interpretarse con cautela como medidas de confianza.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/ViT-L-IN21k-Figshare-fold2
- Encoder timm (checkpoint base): https://huggingface.co/timm/vit_large_patch16_224.augreg_in1k_ft_in1k
- Commit del encoder: https://huggingface.co/timm/vit_large_patch16_224.augreg_in1k_ft_in1k/commit/0930ab3308b84cb2ae091a4a80703c459412a4c7
- Dataset de entrenamiento: tysirai/Figshare-Brain-Tumor-Cls@v1 (referenciado en la model card; enlace directo no disponible)
- Modelo equivalente para la particion fold1: tershai/ViT-L-IN21k-Figshare (nombre citado como `tysirai/ViT-L-IN21k-Figshare`; enlace directo no disponible)
- Codigo original del Vision Transformer: https://github.com/google-research/vision_transformer
- Paper de referencia: Steiner et al., "How to train your ViT? Data, Augmentation, and Regularization in Vision Transformers", TMLR 2022 (enlace directo no disponible)
