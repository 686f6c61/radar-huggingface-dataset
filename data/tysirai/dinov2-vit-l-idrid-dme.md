# tysirai/DINOv2-ViT-L-IDRiD-DME

## Resumen

DINOv2-ViT-L-IDRiD-DME es un modelo de clasificación multiclase de imagen médica publicado por TysirAI el 23 de diciembre de 2026. Clasifica retinografías en tres grados de riesgo de edema macular diabético (grados 0 a 2) según el protocolo del dataset IDRiD. No es un modelo entrenado desde cero: combina un encoder DINOv2 ViT-L/14 congelado (pesos originales de timm, `vit_large_patch14_dinov2.lvd142m`) con una cabeza lineal de regresión logística ajustada sobre las 413 imágenes del split de entrenamiento oficial de IDRiD.

El modelo se distribuye como un grafo alojado en la librería `tysirai` que carga los pesos del encoder desde su repositorio original en el commit `4741e1ca` y verifica su SHA-256; el repositorio de este modelo solo contiene la cabeza lineal. El tamaño del repositorio es de 0,0 GB, coherente con que los pesos del backbone no se copian aquí.

Su relevancia es acotada pero concreta: ofrece una línea base reproducible y evaluada con protocolo público (quadratic kappa de 0,736, accuracy de 0,786 sobre el split de test de IDRiD) para clasificación de edema macular diabético, con licencia Apache-2.0 en código y pesos, y una advertencia explícita de uso solo para investigación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-L/14) DINOv2 + cabeza lineal (regresión logística) |
| Parámetros totales | No disponible el recuento exacto; el backbone es la variante L de DINOv2 con parche de 14×14. El recuento de parámetros del autor está sin verificar y no permite inferir tamaño de pesos ni VRAM |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | No aplica (modelo de visión); el backbone DINOv2 ViT-L/14 usa resolución de entrada de imágenes de 142,8M de muestras de preentrenamiento |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (clasificación de imágenes, sin componente lingüístico) |
| Licencia | Apache-2.0 (código y pesos); datos de entrenamiento no públicos, IDRiD con licencia CC-BY-4.0 |
| Formato de pesos | safetensors (cabeza lineal); el backbone se carga desde `timm/vit_large_patch14_dinov2.lvd142m` en el commit `4741e1cafbf45415e77074bb0cb42dba76c8684a` |

## Arquitectura y entrenamiento

La arquitectura es un codificador visual DINOv2 (ViT-Large, parche de 14×14, preentrenado de forma autosupervisada sobre LVD-142M según Oquab et al., TMLR 2024) con el residuo congelado, seguido de una cabeza de clasificación lineal en forma de regresión logística de scikit-learn ajustada sobre características estandarizadas (la estandarización se pliega dentro de la cabeza), con C = 0,1. El hiperparámetro C se seleccionó maximizando quadratic kappa sobre 41 de las 413 imágenes del split oficial de entrenamiento de IDRiD (semilla 0), ya que el split oficial no dispone de partición de validación. El encoder permanece congelado durante todo el entrenamiento, de modo que no hay ajuste fino del backbone.

El entrenamiento de la cabeza se hizo sobre el conjunto `tysirai/IDRiD-Cls@v1` (split train) y se evaluó sobre el mismo protocolo de test. Las imágenes de preentrenamiento del backbone fueron LVD-142M, un conjunto de imágenes naturales (no médicas), lo que implica un dominio de preentrenamiento distinto al de retinografías. La receta de ajuste está documentada en `src/tysirai/packs/retina/recipes/dinov2-vitl-idrid-dme-v1.yaml`. Los pesos del encoder no están alojados por TysirAI: el grafo carga `model.safetensors` de `timm/vit_large_patch14_dinov2.lvd142m` en el commit indicado y comprueba su SHA-256, por lo que el repositorio solo contiene la cabeza lineal.

## Capacidades

- Clasificación multiclase de retinografías en tres grados de riesgo de edema macular diabético de IDRiD (0 a 2).
- Inferencia por lotes sobre imágenes (`images` como entrada de tipo `image`), con salidas `cls:logits` (Tensor B×C), `cls:probs` (opcional) y `cls:label` (Tensor B, entero de 64 bits, opcional).
- Extracción de características visuales a partir del encoder DINOv2 ViT-L/14 congelado (implícita en la arquitectura, no expuesta como salida en la interfaz descrita).
- No dispone de capacidades de generación de texto, razonamiento lingüístico, código, matemáticas, tool calling ni agentes.
- No dispone de capacidades multilingües ni de modo de razonamiento.
- La interfaz se consume mediante la librería `tysirai` (`tysirai.load("hf://tysirai/DINOv2-ViT-L-IDRiD-DME@v1")`).

## Casos de uso

- Evaluación comparativa de pipelines de clasificación de retinopatía diabética: sirve como línea base reproducible con quadratic kappa de 0,736 y accuracy de 0,786 sobre el protocolo `retina/idrid-dme@v1`, útil para contrastar mejoras frente a encoders médicos específicos (RETFound, EVA-X) o modelos de mayor tamaño.
- Selección de hiperparámetros y validación del protocolo IDRiD: el modelo documenta cómo elegir C maximizando quadratic kappa sobre una partición interna del split de entrenamiento cuando el split oficial carece de validación; este patrón se replica en otros modelos de la misma familia.
- Investigación en aprendizaje con pocos datos sobre imágenes médicas: la combinación de un backbone congelado de dominio natural y una cabeza lineal ajustada sobre 413 imágenes permite estudiar la transferencia de DINOv2 a retinografía sin coste de ajuste fino.
- Prototipado clínico en entornos de laboratorio: la salida `cls:probs` permite ordenar casos por probabilidad de grado de edema macular y analizar la calibración del clasificador, siempre dentro de un entorno de investigación.
- Integración en cuadros de mando de benchmarking de modelos de retina: los resultados se registran en el espacio `tysirai/Retina-IDRiD-DME-Leaderboard-results` (revisión 2026.1), de modo que el modelo puede compararse automáticamente con otras variantes del mismo tablero.
- Análisis de robustez y sesgo del preentrenamiento en dominio natural frente a dominio médico: al tener el backbone congelado y la cabeza lineal, se pueden cuantificar de forma aislada los efectos de la cabeza sobre el rendimiento del encoder en retinografías.
- Auditoría de reproducibilidad: la carga verificada por SHA-256 del backbone en un commit fijo y la receta pública permiten reproducir la inferencia y verificar la correspondencia con los resultados declarados (tolerancias atol 0,01 en logits y 0,001 en probabilidades).

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (todos con `verified: false`):

| Tarea | Dataset | Split | Métrica | Valor |
|---|---|---|---|---|
| medical/classification/multiclass | IDRiD (`tysirai/IDRiD-Cls`, rev. v1) | test | quadratic_kappa | 0,74 |
| medical/classification/multiclass | IDRiD (`tysirai/IDRiD-Cls`, rev. v1) | test | accuracy | 78,64 |
| medical/classification/multiclass | IDRiD (`tysirai/IDRiD-Cls`, rev. v1) | test | balanced_accuracy | 68,75 |
| medical/classification/multiclass | IDRiD (`tysirai/IDRiD-Cls`, rev. v1) | test | f1_macro | 68,08 |

La model card añade mayor precisión en la nota textual: quadratic kappa 0,736 con intervalo del 95 % de 0,605 a 0,845, accuracy 0,786, balanced accuracy 0,688 y macro F1 0,681, sobre el protocolo `retina/idrid-dme@v1`.

Resultados en la media agregada del tablero `retina/idrid-dme@v1 average` (revisión 2026.1):

| Métrica | Valor |
|---|---|
| accuracy, average | 78,64 |
| balanced_accuracy, average | 68,75 |
| f1_macro, average | 68,08 |
| quadratic_kappa, average | 0,74 |

Fuente de ambos bloques: `https://huggingface.co/datasets/tysirai/Retina-IDRiD-DME-Leaderboard-results/tree/2026.1`, ejecución `324de2554a8bb8dd`. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. La model card advierte explícitamente que el recuento de parámetros sin verificar no debe usarse para inferir tamaño de pesos ni VRAM, y el repositorio de este modelo (0,0 GB) solo contiene la cabeza lineal, no el backbone.
- El backbone se carga en tiempo de ejecución desde `timm/vit_large_patch14_dinov2.lvd142m`, por lo que el consumo de memoria real vendrá determinado por ese encoder (ViT-Large/14) más la cabeza lineal; el valor concreto no está publicado.
- GPU recomendadas: no disponible en la información proporcionada.
- ¿Cabe en GPU consumer?: no disponible. No se ha publicado el requisito de memoria del encoder cargado.
- Opciones de despliegue: la interfaz documentada es la librería `tysirai` (`tysirai.load("hf://tysirai/DINOv2-ViT-L-IDRiD-DME@v1")`, `model(images=images)`). No se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un clasificador de imágenes.
- Latencia y throughput estimados: no disponibles. La única referencia de fidelidad publicada es la tolerancia numérica de la salida (`cls:logits` atol 0,01; `cls:probs` atol 0,001), no una medida de rendimiento.
- Tamaño del repositorio del modelo: 0,0 GB (solo cabeza lineal; los pesos del backbone no se copian).

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Tarea | Contexto / entrada | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| tysirai/DINOv2-ViT-L-IDRiD-DME | ViT-L/14 DINOv2 congelado + cabeza lineal | No disponible (backbone ViT-L, recuento sin verificar) | Clasificación de edema macular diabético IDRiD (3 clases) | Imagen (resolución del backbone) | quadratic kappa 0,736; accuracy 0,786 en test IDRiD | Apache-2.0 (código y pesos) | Hugging Face; backbone en `timm/vit_large_patch14_dinov2.lvd142m` |
| timm/vit_large_patch14_dinov2.lvd142m | ViT-L/14 autosupervisado | No disponible en la información | Extracción de características visuales generales | Imagen | No aplica (modelo base sin cabeza) | Apache-2.0 | Hugging Face (repositorio de timm) |
| Otros modelos de clasificación de DME sobre IDRiD | No disponible | No disponible | Clasificación DME | Imagen | No disponible en la información | No disponible | No disponible |

No se dispone en la información proporcionada de resultados de modelos competidores sobre el mismo protocolo `retina/idrid-dme@v1`; el tablero `tysirai/Retina-IDRiD-DME-Leaderboard-results` (revisión 2026.1) es la referencia para realizar esa comparación.

## Limitaciones y advertencias

- Uso exclusivamente de investigación: la model card indica explícitamente "Research use only; not for diagnosis". No es un dispositivo médico ni debe emplearse en decisiones clínicas.
- Riesgo de alucinación y errores de clasificación: con balanced accuracy de 0,688 y macro F1 de 0,681 el rendimiento en clases menos representativas es sensiblemente inferior al de accuracy global (0,786), lo que indica desequilibrio de clases y riesgo de falsos negativos en grados raros.
- Intervalo de confianza amplio: el quadratic kappa de 0,736 tiene un intervalo del 95 % de 0,605 a 0,845, por lo que la evaluación tiene una incertidumbre considerable sobre el conjunto de test.
- Sin partición de validación oficial: el hiperparámetro C se eligió maximizando quadratic kappa sobre solo 41 imágenes del split de entrenamiento, lo que introduce riesgo de sobreajuste en la selección.
- Backbone entrenado en dominio natural (LVD-142M), no en retinografía, y congelado; no hay ajuste fino del codificador al dominio médico.
- Dependencia externa en tiempo de ejecución: el grafo carga los pesos del encoder desde el repositorio de timm en un commit concreto y verifica su SHA-256; si ese artefacto cambia o no está accesible, la carga del modelo falla.
- Licencia de datos: los datos de entrenamiento son no públicos; el dataset IDRiD tiene licencia CC-BY-4.0, que impone obligaciones de atribución adicionales si se redistribuye el material derivado.
- Idiomas: sin aplicación (modelo de imagen); no debe asumirse soporte multilingüe ni de texto.
- Despliegue: la interfaz depende de la librería `tysirai`; no hay formatos estándar (ONNX, GGUF) publicados para uso en otros runtimes.
- Recuento de parámetros sin verificar: cualquier cálculo de recursos a partir del campo de parámetros del autor es no fiable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/DINOv2-ViT-L-IDRiD-DME
- Dataset de evaluación del tablero: https://huggingface.co/datasets/tysirai/Retina-IDRiD-DME-Leaderboard-results/tree/2026.1
- Backbone DINOv2 ViT-L/14 (timm): https://huggingface.co/timm/vit_large_patch14_dinov2.lvd142m
- Pesos del backbone (commit fijado): https://huggingface.co/timm/vit_large_patch14_dinov2.lvd142m/resolve/4741e1cafbf45415e77074bb0cb42dba76c8684a/model.safetensors
- Paper DINOv2: Oquab et al., "DINOv2: Learning Robust Visual Features without Supervision", TMLR 2024
- Código original de DINOv2: https://github.com/facebookresearch/dinov2
- Receta de entrenamiento citada en la model card: `src/tysirai/packs/retina/recipes/dinov2-vitl-idrid-dme-v1.yaml` (no publicada como enlace directo en la información disponible)
