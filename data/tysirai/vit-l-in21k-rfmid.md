# tysirai/ViT-L-IN21k-RFMiD

## Resumen

ViT-L-IN21k-RFMiD es un modelo de clasificación de imágenes multietiqueta publicado por TysirAI para el cribado automatizado de patologías de retina. Se construye sobre un Vision Transformer de tamano grande (ViT-L) preentrenado en ImageNet-21k y ajustado sobre el conjunto RFMiD (Retinal Fundus Multi-disease Image Dataset), que cubre 28 hallazgos clínicos en imágenes de fondo de ojo.

El modelo resuelve un problema concreto: detectar de forma conjunta varias enfermedades retinianas en una misma imagen, algo habitual en cribado oftalmológico donde un paciente puede presentar retinopatía diabética, edema macular y otras condiciones simultáneamente. Su relevancia radica en que ofrece un AUROC medio de 88,01 en el conjunto de test declarado, con resultados muy altos en patologías prevalentes como retinopatía diabética (95,34), degeneración macular asociada a la edad (94,48) o membrana epirretiniana (97,65).

La arquitectura es de tipo transformer de visión (ViT-L), con licencia Apache-2.0 para código y pesos, y se distribuye como modelo alojado en el formato nativo de la librería `tysirai` con pesos en safetensors. El contexto de aplicacion es investigación y desarrollo clínico, no diagnostico autónomo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-L), preentrenado en ImageNet-21k y ajustado en RFMiD |
| Parametros totales | No disponible (el recuento del repo no esta verificado y no se infiere del tamano) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada de imagen; resolucion no especificada en la informacion) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de vision) |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento: ImageNet terms of access y CC-BY-4.0 para RFMiD |
| Formato de pesos | safetensors; modelo alojado via libreria `tysirai` (cargado con `hf://tysirai/ViT-L-IN21k-RFMiD@v1`) |

## Arquitectura y entrenamiento

El modelo parte de un backbone ViT-L preentrenado en ImageNet-21k (indicado en el identificador `ViT-L-IN21k`) y se ajusta de forma supervisada sobre el conjunto RFMiD para una tarea de clasificación multietiqueta con 28 clases de patologia retiniana. La entrada esperada es una imagen RGB; la salida incluye `multilabel:logits` y `multilabel:probs` segun el ejemplo de la model card.

No se dispone en la informacion proporcionada del numero de tokens, composicion exacta del dataset de ajuste, regimen de hiperparametros ni del uso de tecnicas como RLHF o DPO (no aplicables a un modelo de clasificacion visual). Tampoco se documenta el metodo de agregacion multietiqueta (por ejemplo, funciones de perdida como focal loss o BCE) ni si hubo tecnicas de augmentacion especificas. Los resultados declarados en el model-index estan marcados como `verified: false`, es decir, no verificados de forma independiente.

## Capacidades

- Clasificacion multietiqueta de imagenes de fondo de ojo en 28 hallazgos clinicos de RFMiD.
- Salida de logits y probabilidades por etiqueta, apta para umbralizacion personalizada por patologia.
- Procesamiento de imagenes RGB mediante la libreria `tysirai` (carga con `tysirai.load`).
- Inferencia sobre lotes (batch) de imagenes, dado que el ejemplo usa tensores de forma `(1, 3, H, W)`.
- No incluye generacion de texto, razonamiento, tool calling, capacidades de agente, vision-lenguaje, audio ni modo de razonamiento explicito; es exclusivamente un clasificador visual.

## Casos de uso

- Cribado inicial de retinopatía diabética: usar la probabilidad de la clase `dr` como indicador de derivacion preferente. El modelo reporta AUROC 95,34 en esa clase, por encima del umbral habitual de utilidad clinica en estudios preliminares.
- Hasta de deteccion simultanea de comorbilidades: al ser multietiqueta, una sola pasada detecta a la vez retinopatía, edema macular, oclusiones venosas y otras condiciones, reduciendo coste de inferencia frente a una bateria de clasificadores binarios.
- Priorizacion en programas de tamizaje poblacional: desplegar en un pipeline que procese lotes de imagenes y ordene casos por probabilidad agrupada para revision manual, aprovechando el AUROC medio de 88,01 como referencia orientativa.
- Investigacion epidemiologica: clasificar cohorts históricas de fondo de ojo para estimar prevalencia de las 28 patologias y correlacionarlas con variables clinicas.
- Filtro previo en datasets de imagen medica: etiquetar automaticamente subconjuntos de imagenes retinianas y descartar las que no son validas o no contienen patologia relevante.
- Analisis de rendimiento en validacion de camaras y dispositivos: evaluar la variabilidad de las probabilidades del modelo ante distintos equipos de adquisicion, usando la clase `other` y el AUROC medio como metrica de estabilidad.
- Apoyo a anotacion: generar etiquetas preliminares multietiqueta sobre nuevas imagenes para que un oftalmologo las revise, acelerando la construccion de conjuntos de datos etiquetados.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` sobre el conjunto de test de `tysirai/RFMiD-Cls` (revision v1) y en el board `TysirAI retina-rfmid board 2026.1`, run `bc6272511729651a`. Todas las metricas estan marcadas como no verificadas (`verified: false`).

| Metrica | AUROC (%) |
|---|---|
| Media (auroc_mean) | 88,01 |
| Retinopatia diabetica (dr) | 95,34 |
| Degeneracion macular asociada a la edad (armd) | 94,48 |
| Membrana epirretiniana (mh) | 97,65 |
| Drusen (dn) | 81,17 |
| Miopia (mya) | 99,65 |
| Oclusion de rama venosa retiniana (brvo) | 95,55 |
| TSLN | 95,57 |
| ERM | 74,71 |
| Lattice/LS | 94,49 |
| Macular scar (ms) | 86,62 |
| CSR | 91,72 |
| ODC | 83,07 |
| CRVO | 94,38 |
| TV | 69,59 |
| AH | 99,46 |
| ODP | 82,31 |
| ODE | 90,94 |
| ST | 59,56 |
| AION | 88,29 |
| PT | 76,10 |
| RT | 90,71 |
| RS | 96,92 |
| CRS | 89,09 |
| EDN | 97,21 |
| RPEC | 85,50 |
| MHL | 90,95 |
| RP | 98,98 |
| Other | 64,26 |

No se han publicado resultados de benchmarks sobre MMLU, HumanEval, GSM8K ni otras tareas generales, al no ser aplicables a un clasificador de imagen. No se dispone de comparaciones con otros modelos RFMiD en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion proporcionada; no se infiere a partir del recuento de parametros ni del tamano del repo (0,0 GB).
- GPU recomendadas: no disponibles; dependeran del backbone ViT-L y de la resolucion de imagen de entrada, datos no especificados.
- Cabida en GPU consumer: no disponible.
- Opciones de despliegue: la model card solo documenta el uso a traves de la libreria `tysirai` con `tysirai.load("hf://tysirai/ViT-L-IN21k-RFMiD@v1")`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (ni son aplicables a un clasificador de vision de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de una comparativa con otros modelos de clasificacion de fondo de ojo (por ejemplo, variantes ViT-B o Swin ajustadas en RFMiD) en la informacion proporcionada.

| Modelo | Parametros | Contexto | AUROC medio RFMiD | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ViT-L-IN21k-RFMiD | no disponible | no disponible | 88,01 (no verificado) | Apache-2.0 | Hugging Face via `tysirai` |
| Alternativas equivalentes | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Las metricas del model-index estan marcadas como `verified: false`: no han sido verificadas de forma independiente y deben tratarse como declaraciones del autor.
- Clases con AUROC bajo: `st` (59,56), `other` (64,26), `tv` (69,59) y `erm` (74,71). En esas patologias el modelo es poco fiable para cribado.
- El rendimiento esta medido sobre un unico dataset (RFMiD) y un unico split de test; no hay evidencia de generalizacion a otras poblaciones, camaras o resoluciones.
- No se documentan sesgos demograficos ni de adquisicion; la ausencia de esta informacion es una laguna relevante para uso clinico.
- No se especifican la resolucion de entrada ni el preprocesado exacto; usar un preprocesado distinto al de entrenamiento puede degradar el rendimiento.
- La licencia Apache-2.0 permite uso comercial de codigo y pesos, pero los datos de entrenamiento (ImageNet terms of access y RFMiD CC-BY-4.0) imponen condiciones propias que deben respetarse.
- El modelo es un clasificador de investigacion, no un dispositivo medico; no debe presentarse como diagnostico autonomo sin validacion regulatoria y supervision profesional.
- El tamano real de los pesos no es verificable a partir del repositorio (0,0 GB), por lo que el despliegue requiere descargar los artefactos reales desde la plataforma `tysirai` y validar requisitos de memoria en el entorno objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/ViT-L-IN21k-RFMiD
- Dataset de resultados del leaderboard: https://huggingface.co/datasets/tysirai/Retina-RFMiD-Leaderboard-results/tree/2026.1
- Ejemplo de imagen de entrada (GitHub): https://github.com/tysirai/examples/blob/samples-v1/samples/retina/diabetic-retinopathy.jpg
- Ejemplos y licencias del repositorio: https://github.com/tysirai/examples/blob/samples-v1/samples/README.md
