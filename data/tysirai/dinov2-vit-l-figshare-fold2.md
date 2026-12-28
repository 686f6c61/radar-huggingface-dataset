# tysirai/DINOv2-ViT-L-Figshare-fold2

## Resumen

DINOv2-ViT-L-Figshare-fold2 es un clasificador multiclase de imagenes medicas publicado por TysirAI bajo el identificador `tysirai/DINOv2-ViT-L-Figshare-fold2`. Combina un encoder ViT-L/14 preentrenado con DINOv2 (`timm/vit_large_patch14_dinov2.lvd142m`, congelado) y una cabeza lineal de regresion logistica entrenada para distinguir tres tipos de tumor cerebral (meningioma, glioma y tumor pituitario) sobre el conjunto de datos Figshare Brain Tumor.

El modelo es una sonda de validacion cruzada: corresponde al pliegue 2 de un protocolo de cinco pliegues (`brain/figshare-fold2@v1`), entrenado con los pliegues 1, 3, 4 y 5 (2385 filas) y evaluado sobre fold 2, donde obtiene una balanced accuracy de 0,884 (IC 95 %: 0,857-0,908), una accuracy de 0,895 y un macro F1 de 0,887. Los pesos del encoder no se alojan en el repositorio: se cargan desde `timm` en un commit fijado y su integridad se verifica mediante SHA-256.

El repositorio tiene un tamano de 0,0 GB y registra 0 descargas y 0 likes en el momento de la consulta. No es un modelo de proposito general: es un artefacto de investigacion para clasificacion de imagenes medicas, marcado explicitamente como uso de investigacion y no apto para diagnostico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-L/14 con preentrenamiento DINOv2 (encoder congelado) + cabeza lineal de regresion logistica (scikit-learn) |
| Parametros totales | no disponible (el recuento de parametros no esta verificado y no debe inferirse del tamano del repo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; el parcheo es de 14x14 y la resolucion de entrada no se detalla en la informacion proporcionada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea de clasificacion de imagenes; no aplica procesamiento de texto) |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento: no publicos, CC-BY-4.0 (Figshare) |
| Formato de pesos | safetensors (cabeza lineal en el repo; encoder cargado desde `timm/vit_large_patch14_dinov2.lvd142m` en commit `4741e1cafbf45415e77074bb0cb42dba76c8684a`) |

## Arquitectura y entrenamiento

El modelo sigue un enfoque de *linear probing*. El encoder es un ViT-L/14 de DINOv2, preentrenado de forma auto-supervisada sobre LVD-142M (imagenes naturales) segun Oquab et al. (TMLR 2024). Durante el ajuste para la tarea medica el encoder permanece congelado; solo se entrena una cabeza de clasificacion implementada como regresion logistica de scikit-learn sobre caracteristicas estandarizadas (la estandarizacion se integra en la cabeza), con C = 1 seleccionado por balanced accuracy sobre 247 filas del 10 % de los pacientes de los pliegues 1, 3, 4 y 5 (semilla 0).

La cabeza final se ajusta sobre las 2385 filas de los pliegues 1, 3, 4 y 5 del conjunto `tysirai/Figshare-Brain-Tumor-Cls@v1`, sin incluir el pliegue de evaluacion (fold 2). El protocolo de entrenamiento se define en la receta `src/tysirai/packs/brain/recipes/dinov2-vitl-figshare-v1.yaml` y la version del protocolo es `brain/figshare-fold2@v1`. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de ajuste fino del encoder. Los pesos del encoder no se copian al repositorio: el grafo los carga desde `timm` en el commit fijado y comprueba su SHA-256.

## Capacidades

- Clasificacion multiclase de imagenes: recibe un lote de imagenes (`images`, tipo `image`) y devuelve logits (`cls:logits`, tensor `(B, C)`), probabilidades (`cls:probs`, opcional) y etiqueta predicha (`cls:label`, int64, opcional).
- Especificidad de dominio: las tres clases modeladas son meningioma, glioma y tumor pituitario, segun la informacion de la model card.
- Interfaz programatica: carga mediante `tysirai.load("hf://tysirai/DINOv2-ViT-L-Figshare-fold2@v1")` y ejecucion con `model(images=images)`.
- Verificacion de fidelidad numerica: la model card declara tolerancias `atol`/`rtol` de 0,0001/0 para `cls:probs`, 0,001/0 para `cls:logits` y 0/0 para `cls:label` frente al conjunto de fidelidad `fidelity`.
- No se describen capacidades de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes, vision-lenguaje, audio ni modo de razonamiento extendido.

## Casos de uso

- Clasificacion de imagenes de RM cerebral en investigacion oncológica: el modelo asigna una imagen a una de las tres clases tumorales con un balanced accuracy de 0,884 en su pliegue de evaluacion, util como linea base reproducible en estudios de comparacion de arquitecturas.
- Validacion de pipelines de extraccion de caracteristicas: al usar un encoder DINOv2 congelado y una cabeza lineal, permite comprobar de extremo a extremo el flujo de carga desde `timm`, verificacion SHA-256 e inferencia de la libreria TysirAI.
- Generacion de etiquetas preliminares para curaduria de datasets: las probabilidades de salida (`cls:probs`) permiten priorizar revisiones manuales de casos de baja confianza en conjuntos nuevos.
- Evaluacion de generalizacion entre pliegues: el modelo sirve como referencia para cuantificar la varianza por paciente en protocolos de validacion cruzada, dado que la model card advierte de que el intervalo de confianza por pacientes es mas amplio que el obtenido remuestreando cortes.
- Benchmarking de modelos de vision medicos: sus metricas publicadas (balanced accuracy, accuracy, macro F1) permiten comparar frente a otros encoders o cabezas bajo el mismo conjunto Figshare.
- Docencia y reproduccion experimental: el diseno (encoder congelado mas regresion logistica con C = 1) es lo bastante simple como para reproducir la receta completa a partir de la YAML citada y las particiones del dataset.

## Benchmarks y rendimiento

| Metrica | Valor (fold 2) | Intervalo / notas |
|---|---|---|
| Balanced accuracy | 0,884 | IC 95 %: 0,857 - 0,908; remuestreando cortes |
| Accuracy | 0,895 | no disponible |
| Macro F1 | 0,887 | no disponible |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, al tratarse de un modelo de clasificacion de imagenes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El recuento de parametros no esta verificado y la informacion recibida advierte de no inferir tamano de pesos ni VRAM a partir del recuento ni del tamano del repositorio (0,0 GB, que solo contiene la cabeza lineal).
- GPU recomendadas: no disponible. La arquitectura ViT-L/14 de DINOv2 sugiere que conviene una GPU con memoria suficiente para un backbone de vision de gran tamano, pero no se proporcionan medidas concretas.
- Ajuste en GPU de consumo: no disponible.
- Opciones de despliegue: la via documentada es la libreria `tysirai` con `tysirai.load("hf://tysirai/DINOv2-ViT-L-Figshare-fold2@v1")`; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye resultados de modelos alternativos bajo el mismo protocolo de evaluacion.

## Limitaciones y advertencias

- Uso exclusivamente de investigacion: la model card indica explicitamente que no es apta para diagnostico.
- Pliegue especifico: este modelo es la sonda del fold 2 y no debe evaluarse con otro pliegue, porque fue entrenado con ellos (los pliegues 1, 3, 4 y 5).
- Intervalos de confianza: el IC 95 % reportado se obtiene remuestreando cortes; un tablero que remuestree pacientes completos producira intervalos mas amplios.
- Datos de entrenamiento no publicos en el propio repositorio, con licencia CC-BY-4.0 de Figshare; hay que respetar los terminos de ese conjunto para cualquier redistribucion o uso derivado.
- Dependencia de pesos externos: el encoder se carga desde `timm` en un commit fijado y se verifica por SHA-256; si ese repositorio cambia o no esta accesible, el modelo no puede ejecutarse tal cual.
- Clases cerradas: solo cubre tres tipos tumorales (meningioma, glioma, tumor pituitario); cualquier imagen fuera de esas clases se forzara a una de ellas.
- Alcance reducido del repositorio: 0 descargas y 0 likes, sin pipeline de inferencia declarado, lo que indica una validacion comunitaria practicamente nula.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero las predicciones pueden ser erroneas y no deben interpretarse como hallazgos clinicos.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/DINOv2-ViT-L-Figshare-fold2
- Encoder original (timm): https://huggingface.co/timm/vit_large_patch14_dinov2.lvd142m (commit `4741e1cafbf45415e77074bb0cb42dba76c8684a`)
- Codigo original de DINOv2: https://github.com/facebookresearch/dinov2
- Paper DINOv2: Oquab et al., DINOv2: Learning Robust Visual Features without Supervision, TMLR 2024
- Sonda del fold 1: `tysirai/DINOv2-ViT-L-Figshare`
- Conjunto de datos de entrenamiento: `tysirai/Figshare-Brain-Tumor-Cls@v1`
