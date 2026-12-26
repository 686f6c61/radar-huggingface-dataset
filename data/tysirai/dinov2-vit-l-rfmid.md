# tysirai/DINOv2-ViT-L-RFMiD

## Resumen

DINOv2-ViT-L-RFMiD es un modelo de clasificación multilabel de imágenes médicas de retina publicado por Tysirai (usuario `tysirai`) el 23 de diciembre de 2026. Se construye sobre el backbone DINOv2 ViT-Large (ViT-L, patch 14) preentrenado de forma auto-supervisada por Meta AI sobre el conjunto LVD-142M y se ajusta específicamente sobre el dataset RFMiD (Retinal Fundus Multi-disease Image Dataset) para predecir simultáneamente hasta 29 patologías oculares a partir de fotografías de fondo de ojo.

El modelo se distribuye como un artefacto "hosted" de la librería propietaria `tysirai`, con pesos en formato safetensors y licencia Apache-2.0 tanto para código como para pesos. La tarea declarada es `medical/classification/multilabel`, con una interfaz de entrada de imagen y salida de tensores `multilabel:logits` y `multilabel:probs` de forma `(B, K)`.

Es relevante porque combina un backbone de visión auto-supervisado de última generación (DINOv2 ViT-L) con ajuste fino en una tarea clínica concreta (detección multi-enfermedad en retinografía), reportando un AUROC medio de 86,73 en el split de test del RFMiD. Su adopción práctica está limitada por la dependencia de la librería propietaria `tysirai` y por la ausencia de verificación independiente de las métricas declaradas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ViT-Large (DINOv2, patch size 14) con cabeza de clasificación multilabel |
| Parámetros totales | no disponible (recuento sin verificar en el repo; no se infiere) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; no aplica ventana de texto) |
| Tipos de cuantización | no disponible (pesos safetensors sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (tarea de visión, sin componente lingüístico) |
| Licencia | Apache-2.0 (código y pesos); datos de entrenamiento: no públicos, RFMiD con CC-BY-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El backbone es el ViT-Large de DINOv2 (Oquab et al., TMLR 2024), un Vision Transformer auto-supervisado entrenado sin etiquetas sobre el dataset LVD-142M. Sobre este backbone preentrenado, Tysirai añade una cabeza de clasificación multilabel y la ajusta sobre el RFMiD, un conjunto de retinografías etiquetadas con múltiples patologías oculares (retinopatía diabética, degeneración macular asociada a la edad, oclusión venosa, etc.).

La información disponible no detalla el número de tokens de ajuste, la composición exacta del dataset de entrenamiento (más allá de la referencia al RFMiD y a `tysirai/RFMiD-Cls`), ni si se emplearon técnicas de regularización, pérdida focal, ponderación por clase, RLHF/DPO u otras. Tampoco se documentan innovaciones técnicas específicas más allá del propio preentrenamiento auto-supervisado de DINOv2.

## Capacidades

- Clasificación multilabel de imágenes de fondo de ojo (retinografías) en hasta 29 clases de patología.
- Salida de logits y probabilidades por clase (`multilabel:logits`, `multilabel:probs`), apta para umbralización independiente por patología.
- Aprovechamiento de las representaciones visuales densas de DINOv2 ViT-L, que capturan estructura y textura retinal sin necesidad de anotaciones durante el preentrenamiento.
- Inferencia por lotes (forma `(B, K)` en las salidas).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generación de texto: es exclusivamente un modelo de clasificación de imagen.
- Capacidades multilingües: no aplica (modelo de visión).
- Capacidades especiales (thinking mode, audio, vídeo): no disponibles.

## Casos de uso

- Cribado automatizado de retinopatía diabética: el modelo produce una probabilidad por imagen para `dr` (AUROC declarado 95,75 en test RFMiD), utilizable como primera fase de triaje para priorizar revisiones oftalmológicas.
- Sistemas de ayuda al diagnóstico en oftalmología: al emitir probabilidades independientes para 29 patologías, permite resaltar hallazgos concurrentes (patología múltiple en el mismo ojo) y derivar el caso a especialistas.
- Investigación epidemiológica: procesar lotes de retinografías de un estudio de cohortes para estimar prevalencia por patología usando los logits/probs por clase, con un AUROC medio de 86,73.
- Integración en pipelines de imagen médica: encaja como cabeza de clasificación sobre fotografías de fondo de ojo ya segmentadas o normalizadas, mediante la API `tysirai.load(...)`.
- Validación comparativa de modelos oftalmológicos: útil como referencia en un leaderboard interno (el autor lo reporta contra el tablero `TysirAI retina-rfmid board 2026.1`).
- Auditoría y monitorización de equidad: al exponer probabilidades por clase, permite ajustar umbrales por patología según la prevalencia local y analizar curvas ROC en subpoblaciones.
- Prototipado de aplicaciones clínicas de bajo coste: al partir de un backbone DINOv2 ViT-L ampliamente estudiado, se puede reutilizar la representación para otras tareas retinianas mediante fine-tuning ligero.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de RFMiD (revisión v1), sin verificación independiente (`verified: false`):

| Métrica | Valor |
|---|---|
| AUROC medio (`auroc_mean`) | 86,73 |
| `auroc_mya` | 99,04 |
| `auroc_edn` | 97,68 |
| `auroc_mh` | 97,22 |
| `auroc_rs` | 97,11 |
| `auroc_csr` | 96,86 |
| `auroc_dr` | 95,75 |
| `auroc_crvo` | 95,62 |
| `auroc_st` | 93,81 |
| `auroc_armd` | 92,97 |
| `auroc_ls` | 92,71 |
| `auroc_tsln` | 92,60 |
| `auroc_ah` | 91,87 |
| `auroc_brvo` | 91,35 |
| `auroc_ode` | 89,55 |
| `auroc_crs` | 88,11 |
| `auroc_odp` | 87,66 |
| `auroc_pt` | 87,50 |
| `auroc_rp` | 86,83 |
| `auroc_ms` | 86,64 |
| `auroc_mhl` | 81,00 |
| `auroc_dn` | 80,59 |
| `auroc_tv` | 77,82 |
| `auroc_rpec` | 77,36 |
| `auroc_odc` | 77,10 |
| `auroc_aion` | 74,57 |
| `auroc_rt` | 74,14 |
| `auroc_erm` | 67,62 |
| `auroc_other` | 57,43 |

Fuente: `https://huggingface.co/datasets/tysirai/Retina-RFMiD-Leaderboard-results/tree/2026.1`, ejecución `9bbc3a03c60e5133`. No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; al tratarse de un ViT-L con pesos safetensors sin cuantizar, el autor no publica el tamaño del artefacto (repo de 0.0 GB reportado, lo que sugiere que los pesos no están realmente subidos o su tamaño es despreciable, probablemente porque es un modelo "hosted").
- GPU recomendadas: no disponibles.
- Cabe en GPU de consumo: no confirmado; dependerá del tamaño real de los pesos, que no está disponible.
- Opciones de despliegue: la documentada es la librería `tysirai` (`tysirai.load("hf://tysirai/DINOv2-ViT-L-RFMiD@v1")`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI (modelo de visión, no de texto).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han encontrado comparativas publicadas en la información disponible. Como referencia estructural, el backbone DINOv2 ViT-L es el mismo que el de `facebook/dinov2-large` o `timm/vit_large_patch14_dinov2.lvd142m`, pero este checkpoint está ajustado específicamente a RFMiD y no se dispone de sus métricas comparadas con modelos alternativos de clasificación retiniana.

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/DINOv2-ViT-L-RFMiD | no disponible | no aplica | Clasificación multilabel retiniana (29 clases) | Apache-2.0 | Hosted en TysirAI |
| facebook/dinov2-large (backbone) | ~300M aprox. según arquitectura ViT-L (no reportado en la ficha) | no aplica | Extracción de características visuales | Apache-2.0 (repo oficial) | Hugging Face / GitHub |
| timm/vit_large_patch14_dinov2.lvd142m | no disponible | no aplica | Backbone visual | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Métricas auto-declaradas y sin verificación independiente (`verified: false`); el AUROC medio de 86,73 no ha sido reproducido por terceros.
- Rendimiento muy desigual por clase: mientras que `mya` alcanza 99,04 y `edn` 97,68, clases como `other` (57,43), `erm` (67,62) o `rt` (74,14) son claramente débiles y poco fiables para cribado clínico.
- Dependencia de la librería propietaria `tysirai`: no se documenta exportación a formatos estándar como ONNX, TransformerScript o torchscript, lo que puede limitar la portabilidad.
- Tamaño del repositorio reportado como 0.0 GB, lo que sugiere que los pesos no están incluidos directamente y que la inferencia requiere el servicio alojado; esto plantea dudas sobre reproducibilidad offline.
- Dataset de entrenamiento no público (salvo la referencia a `tysirai/RFMiD-Cls`), lo que impide auditar sesgos, composición demográfica o posibles fugas entre splits.
- No hay información sobre sesgos por etnia, edad o tipo de cámara retinal, factores críticos en modelos oftalmológicos.
- El dataset RFMiD está bajo CC-BY-4.0 y requiere atribución si se reutiliza.
- Es un modelo exclusivamente de visión: no procesa texto ni mantiene conversación.
- No debe usarse como herramienta de diagnóstico clínico sin validación regulatoria adicional; es un componente de investigación o apoyo, no un dispositivo médico certificado.
- No se documentan restricciones comerciales adicionales más allá de las de Apache-2.0, pero conviene revisar las condiciones del servicio hosted de TysirAI si se utiliza en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/DINOv2-ViT-L-RFMiD
- Dataset de resultados del leaderboard: https://huggingface.co/datasets/tysirai/Retina-RFMiD-Leaderboard-results/tree/2026.1
- Dataset de clasificación: https://huggingface.co/datasets/tysirai/RFMiD-Cls
- Paper DINOv2: Oquab et al., DINOv2: Learning Robust Visual Features without Supervision, TMLR 2024
- Código original DINOv2: https://github.com/facebookresearch/dinov2
- Pesos originales del backbone (timm): https://huggingface.co/timm/vit_large_patch14_dinov2.lvd142m/resolve/4741e1cafbf45415e77074bb0cb42dba76c8684a/model.safetensors
