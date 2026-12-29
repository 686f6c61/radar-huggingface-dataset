# tysirai/DINOv2-ViT-L-RFMiD

## Resumen

DINOv2-ViT-L-RFMiD es un modelo de clasificación de imágenes retinales desarrollado por TysirAI (tysirai) y publicado en Hugging Face con licencia Apache-2.0. Se trata de un modelo de la familia DINOv2 con backbone ViT-L (Vision Transformer Large) ajustado para clasificación multietiqueta de patologías oculares sobre el conjunto de datos RFMiD (Retinal Fundus Multi-Disease Image Dataset). El modelo se distribuye como modelo alojado en el ecosistema `tysirai`, con pesos en formato safetensors.

El problema que resuelve es la detección simultánea de múltiples enfermedades retinales a partir de una imagen de fondo de ojo, una tarea clínica en la que un paciente puede presentar varias patologías a la vez. Su relevancia actual reside en que reporta resultados de AUROC por patología sobre el split de test de RFMiD, con un AUROC medio de 86,73 y valores superiores al 95 en varias condiciones (DR: 95,75; MH: 97,22; MyA: 99,04; CSr: 96,86; EDN: 97,68; RS: 97,11).

El modelo tiene tags de `medical/classification/multilabel` e `image-classification`, con 339 descargas registradas y actualizado el 29 de diciembre de 2026. La información pública sobre arquitectura interna, datos de entrenamiento y proceso de ajuste es muy limitada: la model card deriva de un YAML generado por la propia plataforma y no detalla hiperparámetros ni procedimiento de fine-tuning.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DINOv2 con backbone ViT-L (Vision Transformer Large); la arquitectura exacta de la cabeza de clasificación multietiqueta no está detallada |
| Parametros totales | no disponible (tamaño del repo 0.0 GB; no se infiere de la etiqueta) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; resolución de entrada no especificada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin idioma natural asociado) |
| Licencia | Apache-2.0 (código y pesos) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea como backbone DINOv2 con un Vision Transformer Large (ViT-L), una arquitectura de extracción de características visuales auto-supervisada. Sobre esa base se ha añadido una cabeza de clasificación multietiqueta orientada a patologías retinales del dataset RFMiD. La model card no especifica la dimensión de la salida, el número exacto de etiquetas, la resolución de entrada ni si se aplicó alguna técnica de aumento de datos o regularización concreta.

No hay información pública sobre el número de tokens/imágenes de entrenamiento, la composición del dataset de ajuste, ni sobre el uso de técnicas como RLHF, DPO o aprendizaje contrastivo específico. La propia model card indica que los datos de entrenamiento no son públicos, mientras que el dataset RFMiD original se distribuye bajo CC-BY-4.0. Los pesos y el código se publican bajo Apache-2.0. Tampoco se documentan innovaciones técnicas destacables (atención lineal, decodificación especulativa, etc.).

## Capacidades

- Clasificación multietiqueta de imágenes retinales del dataset RFMiD, devolviendo logits y probabilidades por etiqueta (`multilabel:logits`, `multilabel:probs`).
- Detección simultánea de múltiples patologías oculares en una misma imagen.
- Inferencia a través de la librería `tysirai`, cargando el modelo con `tysirai.load("hf://tysirai/DINOv2-ViT-L-RFMiD@v1")`.
- Entrada de tipo imagen en formato tensor (1, 3, H, W) RGB.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso: es exclusivamente un clasificador de visión.
- Sin capacidades multilingües documentadas (no aplica a texto).

## Casos de uso

- Cribado automatizado de retinopatía diabética: el modelo reporta AUROC de 95,75 para DR sobre el test de RFMiD, lo que permite priorizar revisiones oftalmológicas en programas de cribado masivo.
- Detección de múltiples patologías en un único estudio: al ser multietiqueta, puede señalar la presencia simultánea de varias condiciones (por ejemplo, DR, MH y EDN) en una misma retinografía, reduciendo el número de inferencias necesarias.
- Triage en consultas de oftalmología: integrar el modelo en un pipeline previo a la revisión humana para clasificar retinografías por riesgo según las probabilidades devueltas.
- Investigación clínica retrospectiva: aplicar el modelo a cohortes de imágenes retinales anonimizadas para etiquetar automáticamente casos y acelerar estudios epidemiológicos.
- Control de calidad de datasets: usar las etiquetas predichas para detectar imágenes mal etiquetadas o inconsistentes en conjuntos propios antes de entrenar otros modelos.
- Prototipado con la librería `tysirai`: el ejemplo oficial de la model card (cargar una imagen de muestra y obtener logits/probs) sirve como base para integrar el modelo en cuadernos de experimentación de forma rápida.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo sobre el split `test` (revisión v1) del dataset `tysirai/RFMiD-Cls` (no verificados; `verified: false`). El model-index también referencia la fuente `TysirAI retina-rfmid board 2026.1, run 9bbc3a03c60e5133`.

| Métrica (AUROC) | Valor |
|---|---|
| auroc_mean | 86,73 |
| auroc_dr | 95,75 |
| auroc_armd | 92,97 |
| auroc_mh | 97,22 |
| auroc_dn | 80,59 |
| auroc_mya | 99,04 |
| auroc_brvo | 91,35 |
| auroc_tsln | 92,60 |
| auroc_erm | 67,62 |
| auroc_ls | 92,71 |
| auroc_ms | 86,64 |
| auroc_csr | 96,86 |
| auroc_odc | 77,10 |
| auroc_crvo | 95,62 |
| auroc_tv | 77,82 |
| auroc_ah | 91,87 |
| auroc_odp | 87,66 |
| auroc_ode | 89,55 |
| auroc_st | 93,81 |
| auroc_aion | 74,57 |
| auroc_pt | 87,50 |
| auroc_rt | 74,14 |
| auroc_rs | 97,11 |
| auroc_crs | 88,11 |
| auroc_edn | 97,68 |
| auroc_rpec | 77,36 |
| auroc_mhl | 81,00 |
| auroc_rp | 86,83 |
| auroc_other | 57,43 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que el modelo no es de lenguaje.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repo se registra como 0.0 GB y la etiqueta de parámetros está sin verificar, por lo que no se puede inferir con fiabilidad.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no determinada con los datos publicados; al ser un ViT-L, cabría esperar requisitos de memoria relativamente altos, pero no hay confirmación oficial.
- Opciones de despliegue: la model card solo documenta la carga mediante la librería `tysirai` (`tysirai.load("hf://tysirai/DINOv2-ViT-L-RFMiD@v1")`). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de comparación con otros modelos de clasificación retinal (por ejemplo, otros backbones ViT o CNN ajustados sobre RFMiD), ni el leaderboard referenciado incluye una tabla de comparativas en el material disponible.

## Limitaciones y advertencias

- Los resultados de benchmark están marcados como no verificados (`verified: false`); deben tratarse como declarados por el autor y no validados de forma independiente.
- Rendimiento desigual por patología: el AUROC medio es 86,73, pero desciende a 57,43 en `aoROC_other` y 67,62 en `erm`, lo que indica clases con muy baja fiabilidad.
- Modelo clínico: cualquier uso en contexto médico requiere validación externa y supervisión profesional; no está documentado ningún proceso de certificación regulatoria.
- No se han documentado sesgos, tasas de falsos positivos/negativos ni calibración de probabilidades.
- La información sobre datos de entrenamiento es pública; la composición del dataset de ajuste no se detalla, lo que impide evaluar posibles riesgos de fuga o de sesgos de dominio.
- Licencia Apache-2.0 permite uso comercial, pero el dataset de origen RFMiD se distribuye bajo CC-BY-4.0 y los datos de entrenamiento no son públicos; conviene revisar condiciones de atribución en productos derivados.
- La model card está generada automáticamente desde un YAML (`tysirai_card.yaml`); puede carecer de detalles técnicos esenciales para producción.
- No hay soporte de texto, generación ni agentes: el modelo es estrictamente una cabeza de clasificación sobre DINOv2.

## Enlaces

- Hugging Face: https://huggingface.co/tysirai/DINOv2-ViT-L-RFMiD
- Leaderboard de resultados referenciado: https://huggingface.co/datasets/tysirai/Retina-RFMiD-Leaderboard-results/tree/2026.1
- Ejemplo de imagen de entrada (retina/diabetic-retinopathy.jpg): https://github.com/tysirai/examples/blob/samples-v1/samples/retina/diabetic-retinopathy.jpg
- Repositorio de ejemplos y licencias: https://github.com/tysirai/examples/blob/samples-v1/samples/README.md
