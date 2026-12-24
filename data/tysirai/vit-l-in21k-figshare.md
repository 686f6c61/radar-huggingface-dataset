# tysirai/ViT-L-IN21k-Figshare

## Resumen

tysirai/ViT-L-IN21k-Figshare v1 es un clasificador de imagenes medicas multiclase publicado por TysirAI sobre el backbone ViT-Large preentrenado en ImageNet-21k y afinado en ImageNet-1k (timm/vit_large_patch16_224.augreg_in21k_ft_in1k). El modelo resuelve la clasificacion de tipo de tumor cerebral en tres clases: meningioma, glioma y tumor de hipofisis. Se distribuye como modelo "hosted" dentro de la libreria tysirai, con una interfaz declarada de entrada `images` y salidas `cls:logits`, `cls:probs` y `cls:label`.

Tecnicamente es un caso de *linear probing*: el encoder ViT-L/16 permanece congelado y sobre sus caracteristicas se ha ajustado una regresion logistica estandarizada (scikit-learn, C=0,01) como cabeza de clasificacion. El repositorio no aloja los pesos del encoder, sino solo la cabeza lineal; el grafo carga los pesos de ViT-L desde el repositorio de timm en un commit fijado y verifica su SHA-256.

Su relevancia es acotada pero clara: demuestra un flujo reproducible de adaptacion de un backbone generico de vision a una tarea medica concreta con muy pocos parametros entrenables, y publica metricas de validacion por paciente (balanced accuracy 0,935 en el fold 1). Es un modelo de investigacion, no un dispositivo medico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Large, patch 16, resolucion 224) con cabeza lineal de regresion logistica |
| Parametros totales | no disponible (el repo no declara recuento; el encoder ViT-L se carga externamente desde timm) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen de 224x224 con parches de 16) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (tarea de vision, sin componente de lenguaje) |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento: ImageNet terms of access y CC-BY-4.0 (Figshare) |
| Formato de pesos | safetensors (la cabeza lineal en el repo; el encoder se referencia desde timm con commit fijado y verificacion SHA-256) |

## Arquitectura y entrenamiento

El backbone es un Vision Transformer grande con parches de 16x16 sobre imagenes de 224x224, en la variante `augreg_in21k_ft_in1k` de timm: preentrenamiento en ImageNet-21k con aumento de datos y regularizacion (AugReg), seguido de afinado en ImageNet-1k. La referencia metodologica es Steiner et al., "How to train your ViT? Data, Augmentation, and Regularization in Vision Transformers" (TMLR 2022), con codigo original en google-research/vision_transformer.

El ajuste a la tarea medica es un probe lineal: el encoder se congela y se entrena una regresion logistica sobre caracteristicas estandarizadas, con la estandarizacion plegada dentro de la cabeza. La regularizacion se selecciono con C = 0,01 maximizando balanced accuracy sobre 269 filas (10 % de los pacientes de los folds 2 a 5, semilla 0); despues la cabeza se reentreno sobre las 2522 filas de los cuatro folds. Los datos de ajuste proceden de tysirai/Figshare-Brain-Tumor-Cls@v1. No se menciona RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Clasificacion multiclase de imagenes medicas en tres categorias: meningioma, glioma y tumor de hipofisis.
- Salida de logits por clase (`cls:logits`), probabilidades opcionales (`cls:probs`) y etiqueta predicha opcional (`cls:label`), con tensor de forma (B, C) para lotes.
- Inferencia por lotes (dimension B en la interfaz de entrada/salida).
- Carga de pesos verificada por SHA-256 desde el repositorio de timm en un commit fijado.
- No soporta tool calling, agentes, razonamiento multi-paso, generacion de texto ni capacidades multilingues: es un clasificador de vision puro.

## Casos de uso

- Triaje experimental de estudios de RM cerebral en investigacion: el modelo asigna una de tres clases de tumor a cada imagen y permite priorizar revision humana en conjuntos de datos de Figshare en lugar de revisar todas las imagenes manualmente.
- Validacion de pipelines de clasificacion medica: sirve como linea base reproducible con balanced accuracy documentada (0,935 en fold 1) frente a la cual comparar otros backbones o estrategias de ajuste.
- Experimentos de *linear probing* en vision medica: al mantener el encoder congelado y publicar solo la cabeza, permite medir cuanto de la tarea se resuelve con caracteristicas genericas de ImageNet-21k sin reentrenar el backbone.
- Docencia y formacion en aprendizaje profundo aplicado: ejemplo completo de adaptacion de un ViT preentrenado a una tarea medica con particion por paciente y metricas con intervalos de confianza.
- Auditoria de reproducibilidad: el pin de commit y la comprobacion SHA-256 de los pesos del encoder, junto con el conjunto de fidelidad declarado (atol 0,001 en logits, 0,0001 en probabilidades), facilitan verificar que dos ejecuciones producen las mismas salidas.
- Prototipado de sistemas de segunda opinion en entornos de investigacion: integrable via `tysirai.load("hf://tysirai/ViT-L-IN21k-Figshare@v1")` para generar probabilidades por clase que un investigador puede revisar antes de cualquier uso adicional.

## Benchmarks y rendimiento

Datos publicados en la model card (protocolo brain/figshare@v1, fold 1, evaluacion por paciente):

| Metrica | Valor |
|---|---|
| Balanced accuracy | 0,935 (intervalo del 95 %: 0,912 a 0,955) |
| Accuracy | 0,935 |
| Macro F1 | 0,925 |

Conjunto de fidelidad declarado:

| Salida | atol | rtol |
|---|---|---|
| `cls:probs` | 0,0001 | 0 |
| `cls:logits` | 0,001 | 0 |
| `cls:label` | 0 | 0 |

No se han publicado comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El backbone es un ViT-L/16 a 224x224, pero el repositorio no declara recuento de parametros ni tamanos de pesos, y las instrucciones indican no inferirlos.
- GPU recomendadas: no disponibles.
- Cabeza lineal: al ser una regresion logistica sobre caracteristicas del encoder, su huella en memoria es minima comparada con el backbone; no se dan cifras concretas.
- Opciones de despliegue: la via documentada es la libreria `tysirai` con carga desde `hf://tysirai/ViT-L-IN21k-Figshare@v1` y descarga verificada del encoder desde timm. No se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de vision de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia estructural, el encoder subyacente es timm/vit_large_patch16_224.augreg_in21k_ft_in1k (Apache-2.0, mismo commit fijado), pero no hay cifras publicadas aqui para comparar balanced accuracy, contexto o latencia frente a alternativas.

## Limitaciones y advertencias

- Uso exclusivo en investigacion: la model card indica explicitamente "Research use only; not for diagnosis". No debe emplearse en decision clinica.
- Sesgos: no se documentan analisis de sesgo por sexo, edad, equipo de adquisicion ni centro; los datos provienen de un unico conjunto de Figshare.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si existe riesgo de falsos positivos y negativos en la clasificacion; las probabilidades deben interpretarse con cautela y con la incertidumbre del intervalo publicado (0,912 a 0,955 de balanced accuracy en fold 1).
- Contexto e idioma: el modelo no procesa texto ni tiene capacidades multilingues; solo acepta imagenes.
- Licencia: Apache-2.0 para codigo y pesos; el uso de los datos de entrenamiento queda sujeto a los terminos de acceso de ImageNet y a CC-BY-4.0 para Figshare, lo que puede condicionar la redistribucion de derivados.
- Dependencia externa: los pesos del encoder no se alojan en el repo del modelo; si el commit fijado en timm deja de estar disponible o cambia, la carga falla o la verificacion SHA-256 no pasa.
- Tamano del repositorio: 0.0 GB, coherente con que solo contiene la cabeza lineal; no debe asumirse que el modelo completo esta empaquetado aqui.
- Sin descargas ni likes registrados en el momento de la consulta; no hay evidencia de uso comunitario ni de mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/ViT-L-IN21k-Figshare
- Encoder de referencia (timm): https://huggingface.co/timm/vit_large_patch16_224.augreg_in21k_ft_in1k
- Commit fijado del encoder: `0930ab3308b84cb2ae091a4a80703c459412a4c7`
- Codigo original de ViT: https://github.com/google-research/vision_transformer
- Paper: Steiner et al., How to train your ViT? Data, Augmentation, and Regularization in Vision Transformers, TMLR 2022
- Conjunto de datos de ajuste: tysirai/Figshare-Brain-Tumor-Cls@v1 (referenciado en la model card)
