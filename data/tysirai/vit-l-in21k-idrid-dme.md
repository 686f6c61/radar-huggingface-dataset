# tysirai/ViT-L-IN21k-IDRiD-DME

## Resumen

`tysirai/ViT-L-IN21k-IDRiD-DME` es un clasificador de imágenes de retina para la detección y graduación del edema macular diabético (DME) en tres niveles (grado 0 a 2), construido sobre un Vision Transformer grande. Lo publica TysirAI como modelo alojado (kind: hosted) con una interfaz propia de inferencia basada en la librería `tysirai` y pesos del encoder cargados externamente desde el repositorio de `timm`.

Técnicamente no entrena un ViT completo: congela el encoder `vit_large_patch16_224.augreg_in21k_ft_in1k` (preentrenado en ImageNet-21k y ajustado en ImageNet-1k, arquitectura ViT-L con parches de 16x16 y resolución 224x224) y le añade una única cabeza lineal de regresión logística ajustada con la receta `probe/1` sobre las 413 imágenes del split oficial de entrenamiento de IDRiD. El resultado es un modelo de clasificación multiclase muy ligero de entrenar y de inferir, con resultados declarados de kappa cuadrático 0,69, accuracy 74,76 %, balanced accuracy 60,56 % y F1 macro 60,47 % en el split de test de IDRiD.

Es relevante ahora porque muestra un patrón de publicación reproducible para modelos médicos de nicho: interfaz tipada (`images` → `cls:logits`, `cls:probs`, `cls:label`), control de fidelidad numérica (tolerancias `atol`/`rtol` declaradas), verificación por SHA-256 de los pesos externos y un tablero público de resultados (`Retina-IDRiD-DME-Leaderboard-results@2026.1`). Su licencia Apache-2.0 en código y pesos facilita la experimentación, aunque el propio autor restringe el uso a investigación.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-L, patch 16x16, 224x224) congelado + cabeza lineal de regresión logística |
| Parametros totales | No disponible de forma explícita; el encoder es ViT-L/16 de timm (~304 M) y la cabeza lineal es de tamaño reducido |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (clasificación de imagen); entrada de 224x224 píxeles por parche de 16x16 |
| Tipos de cuantizacion | No disponible; el repo contiene solo la cabeza lineal y el encoder se carga en `safetensors` |
| Idiomas soportados | No aplica (visión) |
| Licencia | Apache-2.0 (código y pesos); datos de entrenamiento: términos de acceso de ImageNet y CC-BY-4.0 (IDRiD) |
| Formato de pesos | `safetensors` (cabeza lineal en el repo; encoder externo en `timm/vit_large_patch16_224.augreg_in21k_ft_in1k` al commit `0930ab33`) |

## Arquitectura y entrenamiento

El modelo es un ViT-L/16 en configuración `augreg_in21k_ft_in1k`: preentrenado con aumento de datos y regularización sobre ImageNet-21k y posteriormente fine-tuneado en ImageNet-1k, siguiendo el trabajo de Steiner et al. («How to train your ViT? Data, Augmentation, and Regularization in Vision Transformers», TMLR 2022). El encoder se mantiene congelado durante la adaptación al dominio clínico y no se aloja en el repositorio del modelo: el grafo lo descarga desde `timm` en el commit fijado y verifica su SHA-256.

La adaptación a IDRiD es una sonda lineal: sobre las características estandarizadas del encoder se ajusta una regresión logística de scikit-learn (estandarización plegada en la cabeza, C = 1) con las 413 imágenes del split oficial de entrenamiento de IDRiD. Al no existir split de validación oficial, el valor de C se eligió por kappa cuadrático sobre 41 de esas imágenes con semilla 0. No hay datos publicados de refinamiento por RLHF/DPO, aumento de datos aplicado en la adaptación ni número de tokens de entrenamiento adicionales, ya que solo se entrena la cabeza. La receta está en `src/tysirai/packs/retina/recipes/vitl-in21k-idrid-dme-v1.yaml`.

## Capacidades

- Clasificación multiclase de imágenes de fondo de retina en tres grados de riesgo de edema macular diabético (IDRiD DME, grado 0 a 2).
- Salidas tipadas: `cls:logits` (Tensor BxC), `cls:probs` (probabilidades, opcional) y `cls:label` (índice int64, opcional).
- Inferencia por lotes sobre entradas de imagen mediante `tysirai.load("hf://tysirai/ViT-L-IN21k-IDRiD-DME@v1")` y llamada `model(images=images)`.
- Extracción implícita de representaciones visuales a través del encoder ViT-L/16 congelado (útil si se reutiliza el backbone).
- Sin capacidades de generación de texto, razonamiento, código, tool calling, agentes, visión generalista, audio ni modo de pensamiento: es exclusivamente un clasificador de imágenes.

## Casos de uso

- Cribado inicial de retinopatía diabética en telemedicina: el modelo recibe fotografías de fondo de ojo de 224x224 y devuelve una probabilidad por grado de DME; su coste de inferencia reducido (una pasada por un ViT-L ya congelado) permite procesar lotes grandes en una campaña de cribado y priorizar las derivaciones a oftalmología.
- Triage en programas de salud pública: con kappa cuadrático 0,69 y balanced accuracy 60,56 %, puede servir como filtro de segunda lectura que señale casos con probabilidad alta de DME grado 1 o 2 para revisión humana, nunca para decisión clínica automática.
- Análisis retrospectivo de cohortes de imágenes almacenadas: aplicable a archivos históricos de retinografía para etiquetar automáticamente estudios con grado de DME y habilitar estudios epidemiológicos o control de calidad de claims.
- Validación comparativa en modelos de investigación oftalmológica: útil como baseline de sonda lineal sobre ViT-L/16 para medir si un nuevo backbone (ViT-MAE, DINOv2, RETFound) mejora la clasificación de DME con los mismos splits y métricas (kappa cuadrático, F1 macro, balanced accuracy).
- Integración en pipelines de MLOps de imagen médica: la interfaz tipada, la tolerancia de fidelidad documentada (`atol` 0,01 para logits y 0,001 para probs) y la verificación por SHA-256 facilitan pruebas de regresión y despliegue reproducible.
- Educación y auditoría de modelos médicos: el modelo sirve como ejemplo canónico de cómo publicar un resultado reproductible con receta, pesos externos verificados y una tarjeta generada desde un YAML de configuración.
- Uso en aplicaciones de investigación asistida por ordenador: en un notebook, clasificar un directorio de retinografías con etiqueta y probabilidad por imagen y exportar CSV para análisis estadístico.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (dataset IDRiD, split test, revisión v1; run `afde8c9f46fc51e6` del tablero `tysirai/Retina-IDRiD-DME-Leaderboard-results@2026.1`). Las métricas figuran como no verificadas (`verified: false`).

| Metrica | Valor | Dataset y split |
|---|---|---|
| Kappa cuadrático | 0,69 (0,685; IC 95 % 0,541 a 0,811 segun notas) | IDRiD test, revisión v1 |
| Accuracy | 74,76 % | IDRiD test, revisión v1 |
| Balanced accuracy | 60,56 % | IDRiD test, revisión v1 |
| F1 macro | 60,47 % | IDRiD test, revisión v1 |
| Kappa cuadrático (promedio) | 0,69 | retina/idrid-dme@v1 average, tablero 2026.1 |
| Accuracy (promedio) | 74,76 % | retina/idrid-dme@v1 average, tablero 2026.1 |
| Balanced accuracy (promedio) | 60,56 % | retina/idrid-dme@v1 average, tablero 2026.1 |
| F1 macro promedio | 60,47 % | retina/idrid-dme@v1 average, tablero 2026.1 |

No hay resultados comparativos con otros modelos publicados en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información del modelo. Al no alojarse el encoder en el repositorio y declarar el recuento de parámetros sin verificar, no se puede inferir un consumo exacto; de forma general, un ViT-L/16 en precisión reducida de entrada suele requerir del orden de varios GB de VRAM, pero se trata de una estimación no respaldada por la tarjeta.
- GPU recomendadas: no disponibles. La tarjeta no enumera GPU soportadas ni probadas.
- Ejecución en GPU de consumo: no confirmada. El tamaño del encoder (ViT-L/16 de timm) sugiere que puede caber en GPUs de consumo modernas en fp16, pero no hay dato oficial.
- Despliegue: la interfaz documentada es la librería `tysirai` (`tysirai.load("hf://tysirai/ViT-L-IN21k-IDRiD-DME@v1")`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo visual.
- Latencia y throughput: no disponibles.
- Dependencias: descarga del `model.safetensors` de `timm/vit_large_patch16_224.augreg_in21k_ft_in1k` en el commit `0930ab33`, con verificación de SHA-256; es necesario acceso de red al primer uso.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la información disponible. Como referencia de la misma familia, el propio modelo comparte encoder con `timm/vit_large_patch16_224.augreg_in21k_ft_in1k` (Apache-2.0, clasificador de ImageNet-1k con 1 000 clases) y con el ViT-L/16 original de Google Research (Apache-2.0), pero no hay datos de rendimiento de estos en IDRiD para establecer una comparación cuantitativa.

| Modelo | Tarea | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tysirai/ViT-L-IN21k-IDRiD-DME | Clasificación DME (3 clases) | No disponible | Imagen 224x224 | Apache-2.0 | Hugging Face (tarjeta presente) |
| timm/vit_large_patch16_224.augreg_in21k_ft_in1k | Clasificación ImageNet-1k | ~304 M (ViT-L/16) | Imagen 224x224 | Apache-2.0 | Hugging Face / timm |
| Google Research ViT-L/16 (original) | Clasificación ImageNet-21k | ~304 M (ViT-L/16) | Imagen 224x224 | Apache-2.0 | GitHub / Hugging Face |
| Alternativas específicas de DME | Clasificación DME | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Uso restringido: la propia tarjeta indica «Research use only; not for diagnosis». No debe utilizarse para diagnóstico clínico ni para decisiones de tratamiento.
- Rendimiento modesto en clases desbalanceadas: balanced accuracy 60,56 % y F1 macro 60,47 % frente a accuracy 74,76 %, lo que indica que dos clases se detectan peor que la clase mayoritaria. En cribados con prevalencia baja el número de falsos negativos puede ser alto.
- Tamaño de entrenamiento muy reducido: la cabeza se ajustó con 413 imágenes de IDRiD y el hiperparámetro C se seleccionó sobre 41 de ellas; no hay split de validación independiente, por lo que el riesgo de sobreajuste es apreciable.
- Validación externa inexistente: no hay resultados en datasets distintos de IDRiD; la generalización a otras cámaras, poblaciones o protocolos de captura no está medida.
- Métricas no verificadas: el autor marca `verified: false` en todas las métricas y el intervalo de confianza del kappa (0,541 a 0,811) es amplio.
- Dependencia de despliegue: los pesos del encoder no se alojan en el repositorio, por lo que la reproducibilidad depende de la disponibilidad de `timm/vit_large_patch16_224.augreg_in21k_ft_in1k` en el commit `0930ab33` y de la correcta verificación de SHA-256.
- Licencia de datos: los datos de entrenamiento tienen términos de acceso de ImageNet y CC-BY-4.0 (IDRiD), que deben respetarse aunque los pesos sean Apache-2.0.
- Idiomas: no aplica, pero no hay soporte para texto ni para otras modalidades; no es un modelo multimodal generalista.
- Entrada fija de 224x224: la resolución de las retinografías se reduce o recorta antes de la inferencia, lo que puede afectar a lesiones pequeñas.
- Sesgo de dominio: el entrenamiento con 413 imágenes de una única cohorte clínica no permite garantizar equidad entre subgrupos demográficos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/ViT-L-IN21k-IDRiD-DME
- Tablero de resultados (dataset): https://huggingface.co/datasets/tysirai/Retina-IDRiD-DME-Leaderboard-results/tree/2026.1
- Dataset de clasificación IDRiD: https://huggingface.co/datasets/tysirai/IDRiD-Cls
- Encoder en timm: https://huggingface.co/timm/vit_large_patch16_224.augreg_in21k_ft_in1k
- Peso del encoder en el commit fijado: https://huggingface.co/timm/vit_large_patch16_224.augreg_in21k_ft_in1k/resolve/0930ab3308b84cb2ae091a4a80703c459412a4c7/model.safetensors
- Código original del ViT (Google Research): https://github.com/google-research/vision_transformer
- Paper de referencia: Steiner et al., How to train your ViT? Data, Augmentation, and Regularization in Vision Transformers, TMLR 2022
