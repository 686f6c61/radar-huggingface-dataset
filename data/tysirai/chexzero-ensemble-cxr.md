# tysirai/CheXzero-Ensemble-CXR

## Resumen

CheXzero-Ensemble-CXR es un modelo de clasificación multietiqueta de radiografías de tórax publicado por el usuario tysirai dentro del ecosistema TysirAI. Reconstruye un ensemble basado en CheXzero, el método de detección de patologías mediante aprendizaje autosupervisado presentado por Tiu et al. (Nature Biomedical Engineering, 2022, repositorio rajpurkarlab/CheXzero). El modelo recibe una imagen de radiografía de tórax y devuelve probabilidades por etiqueta para 14 hallazgos clínicos (atelectasia, cardiomegalia, derrame, infiltración, masa, nódulo, neumonía, neumotórax, consolidación, edema, enfisema, fibrosis, engrosamiento pleural y hernia).

Su relevancia práctica es limitada pero concreta: se oferece como un punto de partida reproducible para investigación en clasificación de radiografía de tórax sobre el conjunto NIH ChestX-ray14, con pesos derivados de la colección original de CheXzero y métricas declaradas por el autor con AUROC medio de 69,57. El repositorio no contiene los pesos originales: estos deben regenerarse localmente antes del primer uso. El tamaño del repositorio es de 0,0 GB, lo que confirma que solo se publican metadatos y definiciones, no artefactos binarios.

Es un artefacto de nicho, orientado a desarrolladores e investigadores médicos que quieran reproducir o comparar modelos multilabel sobre CXR, no un producto listo para producción clínica. La ausencia de licencia definida y de una model card completa con detalles de arquitectura reduce su utilidad fuera de entornos experimentales controlados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (ensemble reconstruido a partir de CheXzero, segun la lineage de la model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se declara arquitectura MoE) |
| Longitud de contexto | no aplica (modelo de vision para clasificacion de imagen) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles (entrada unicamente de imagen) |
| Licencia | unknown (codigo Apache-2.0; pesos unknown; datos de entrenamiento PhysioNet Credentialed Health Data License 1.5.0) |
| Formato de pesos | no disponible; no se publican binarios, requiere reconstruccion con `tysirai models rebuild` a partir de 10 ficheros originales alojados en Google Drive |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna ni el proceso de entrenamiento del ensemble. Se declara como un artefacto de tipo `rebuild` en el ecosistema TysirAI, que reconstruye el modelo a partir de diez ficheros originales enlazados en Google Drive (coleccion de pesos CheXzero del repositorio rajpurkarlab/CheXzero, commit 5c341db0fe0db2f663a2c136c7120a8b303f1d11). La tarea declarada es clasificacion multietiqueta de imagen medica y el dataset de entrenamiento referenciado es MIMIC-CXR, ademas de la evaluacion sobre NIH ChestX-ray14.

Fuera de la lineage, no se indica numero de tokens de entrenamiento, composicion del dataset, ni si hubo ajuste con RLHF/DPO o tecnicas de aprendizaje autosupervisado especificas. La metodologia subyacente de CheXzero (contrastive learning imagen-texto, descrito en el paper de Tiu et al.) es el contexto bibliografico al que apunta la card, pero no se explicita como se construye el ensemble ni que combinacion de modelos originales contiene.

## Capacidades

- Clasificacion multietiqueta de radiografias de torax en 14 hallazgos: atelectasia, cardiomegalia, derrame, infiltracion, masa, nodulo, neumonia, neumotorax, consolidacion, edema, enfisema, fibrosis, engrosamiento pleural y hernia.
- Entrada: imagen RGB (tensor de forma `(1, 3, H, W)`).
- Salida: `multilabel:probs`, tensor `(B, K)` con probabilidades por etiqueta.
- Interfaz Python a traves de la libreria `tysirai` y carga por `hf://tysirai/CheXzero-Ensemble-CXR@v1`.
- Requiere reconstruccion local a partir de los 10 ficheros originales en Google Drive antes del primer uso.
- No se declaran capacidades de generacion de texto, vision general, audio, tool calling ni agentes.

## Casos de uso

- Investigacion reproducible en clasificacion de CXR: permite reconstruir un ensemble sobre NIH ChestX-ray14 y contrastar resultados con la linea base CheXzero sin partir de cero el pipeline de datos.
- Benchmarking de modelos multilabel sobre radiografia de torax: el modelo se puede usar como referencia de comparacion frente a otros clasificadores sobre el split `test` de NIH14.
- Prototipado de un modulo de triaje experimental: integrandolo en notebooks o pipelines de investigacion para generar probabilidades por patologia ante una radiografia frontal PA.
- Evaluacion de modelos medical/multilabel en entornos academicos: su interfaz estandarizada (imagen de entrada, probabilidades por etiqueta) simplifica la incorporacion en scripts de evaluacion.
- Estudio de tecnicas de ensemble en vision medica: al ser un ensemble reconstruido a partir de varios pesos CheXzero, permite analizar el efecto del ensamblado sobre las AUROC por patologia.
- Reproducibilidad y trazabilidad en laboratorios con datos credentialed: la share de lineage (paper, codigo original, pesos originales) facilita citar y auditar el origen experimental del modelo.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (`model-index`) sobre el split `test` de NIH14 (dataset `tysirai/NIH-ChestXray14-Cls`, revision v1). Ninguna de las metricas esta verificada (`verified: false`). Se replican tambien en el leaderboard `tysirai/Chest-X-ray-Leaderboard-results` revision 2026.2 (run 46574419f829f7d0).

| Etiqueta | AUROC |
|---|---|
| Atelectasis | 71,04 |
| Cardiomegaly | 83,35 |
| Consolidation | 70,06 |
| Edema | 81,98 |
| Effusion | 79,27 |
| Emphysema | 56,48 |
| Fibrosis | 57,00 |
| Hernia | 68,63 |
| Infiltration | 69,64 |
| Mass | 62,63 |
| Nodule | 60,51 |
| Pleural thickening | 68,74 |
| Pneumonia | 68,52 |
| Pneumothorax | 76,17 |
| **Media** | **69,57** |

No se publican resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repositorio no publica pesos ni especifica el numero de parametros del ensemble.
- GPU recomendadas: no disponible en la card. La clase de tarea (clasificacion de imagen CXR) suele ejecutarse en GPUs de gama media, pero no hay datos del autor que lo confirmen.
- Encaje en GPU consumer: no disponible.
- Opciones de despliegue: carga via `tysirai.load("hf://tysirai/CheXzero-Ensemble-CXR@v1")` tras reconstruir el modelo con `tysirai models rebuild`. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI (no aplican a esta tarea).
- Latencia y throughput: no disponibles.
- Nota operativa: antes del primer uso hay que descargar 10 ficheros originales desde Google Drive y reconstruir el modelo. No hay binarios alojados en Hugging Face (tamano del repo: 0,0 GB).

## Comparativa con modelos similares

No hay comparativas publicadas en la informacion proporcionada. Se indican las alternativas mas cercanas por categoria (clasificacion multilabel de CXR) sin datos cuantitativos verificados:

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/CheXzero-Ensemble-CXR | no disponible | no aplica (vision) | AUROC medio 69,57 en NIH14 (autor) | unknown | solo definicion, pesos por reconstruccion |
| CheXzero (original, rajpurkarlab) | no disponible | no aplica (vision) | no disponible en la informacion | no disponible | pesos en Google Drive enlazados |
| Otros clasificadores multilabel CXR | no disponible | no aplica (vision) | no disponible | no disponible | no disponible |

La comparativa cuantitativa queda pendiente de datos externos; no se han usado fuentes fuera de la informacion proporcionada.

## Limitaciones y advertencias

- Licencia de pesos no definida (`weights: unknown`): no hay autorizacion explicita de uso comercial ni de redistribucion.
- Ausencia de model card completa: no se especifican arquitectura, parametros, dataset efectivo de entrenamiento ni composicion del ensemble.
- Metricas no verificadas: el autor marca `verified: false` en todas las AUROC.
- Riesgo de alucinacion o falsos negativos/positivos relevante en contexto clinico: el ejemplo de la propia card advierte explicitamente que "no es un diagnostico".
- Benchmarks con valores bajos en emphysema (56,48) y fibrosis (57,00), lo que indica un rendimiento debil en esas patologias dentro de NIH14.
- El modelo requiere reconstruccion local con ficheros alojados en Google Drive, con riesgo de enlaces ropark o cambios de acceso; no hay copia de pesos en el repositorio de Hugging Face.
- Datos de entrenamiento bajo PhysioNet Credentialed Health Data License 1.5.0: uso restringido a sujetos con credenciales PhysioNet para los datos originales.
- Tarea estrictamente de vision: sin soporte de texto, agentes ni tool calling.
- Sin idiomas declarados (no aplica; la entrada es imagen).
- No apto para uso clinico real sin validacion externa, recalibracion y supervision profesional.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/CheXzero-Ensemble-CXR
- Dataset de evaluacion: https://huggingface.co/datasets/tysirai/NIH-ChestXray14-Cls
- Leaderboard: https://huggingface.co/datasets/tysirai/Chest-X-ray-Leaderboard-results/tree/2026.2
- Paper: Tiu et al., "Expert-level detection of pathologies from unannotated chest X-ray images via self-supervised learning", Nature Biomedical Engineering, 2022 (rajpurkarlab/CheXzero)
- Codigo original: https://github.com/rajpurkarlab/CheXzero/tree/5c341db0fe0db2f663a2c136c7120a8b303f1d11
- Pesos originales (carpeta Google Drive): https://drive.google.com/drive/folders/1makFLiEMbSleYltaRxw81aBhEDMpVwno
- Ficheros originales para reconstruccion (uno por linea, en orden):
  - https://drive.google.com/file/d/1bGFF8e--30SLZzDhJAL0qLOLhsq5Ff-7
  - https://drive.google.com/file/d/1xmCrWThAhq7-nPB77Jgaft_KLYcPMuJ_
  - https://drive.google.com/file/d/1S1qkcx0XDW0CRUDvZvpt_kChCNZ3VM2E
  - https://drive.google.com/file/d/1YCV_8fHTBzMMX3DKzhsBLK4Czrp03ju-
  - https://drive.google.com/file/d/1UptppovinnBS7zl_5OvTj9v7UObCNllA
  - https://drive.google.com/file/d/1IEdILq06WgbVMBIz2DSyu8oDSJEGlSvh
  - https://drive.google.com/file/d/1Q2klR1TE6-GxqTR9C8-r5Y3XxygtPRVt
  - https://drive.google.com/file/d/1ubtwzK0QPXJBMnRpab3pf1VLgOMqBwtA
  - https://drive.google.com/file/d/1GmsTIzNbICY9yhcVgxUCxXz4dggwbT4F
  - https://drive.google.com/file/d/1P3D5qukxg3oX88LrAJwRb_03h59O9jdk
- Ejemplo de imagen de entrada: https://github.com/tysirai/examples/blob/samples-v1/samples/cxr/chest-pa.jpg
- README de ejemplos y licencias: https://github.com/tysirai/examples/blob/samples-v1/samples/README.md
