# tysirai/ViT-L-IN21k-RFMiD-Risk

## Resumen

ViT-L-IN21k-RFMiD-Risk es un modelo de clasificación de imágenes médicas publicado por TysirAI el 23 de diciembre de 2026 en Hugging Face. Consiste en un codificador Vision Transformer ViT-Large preentrenado en ImageNet-21k y ajustado en ImageNet-1k (procedente de `timm/vit_large_patch16_224.augreg_in21k_ft_in1k`) sobre el que se ha entrenado una cabeza lineal de regresión logística para estimar el riesgo de enfermedad retiniana (normal frente a anormal) sobre el conjunto RFMiD.

El modelo se distribuye como un grafo alojado en la librería `tysirai`: la carpeta del repositorio contiene únicamente la cabeza lineal (con el escalado estándar plegado), mientras que los pesos del codificador se cargan dinámicamente desde el repositorio de `timm` en el commit `0930ab33` con verificación de SHA-256. El tamaño del repositorio es de 0.0 GB, coherente con este esquema.

Su relevancia radica en que ofrece un punto de partida reproducible y de bajo coste de entrenamiento (una sonda lineal sobre 1.920 imágenes, con el codificador congelado) para tamizado de riesgo retiniano, con métricas declaradas de AUROC 0,970 y accuracy 0,922 sobre el split de test oficial de RFMiD. El autor lo etiqueta explícitamente como uso de investigación y no para diagnóstico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Large, patch 16, resolución 224) con cabeza lineal de regresión logística |
| Parametros totales | No disponible (el recuento de parámetros no está verificado y el repo solo aloja la cabeza) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (modelo de imagen; entrada 224x224 implícita del codificador) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (clasificación de imagen, sin componente textual) |
| Licencia | Apache-2.0 (código y pesos); datos de entrenamiento: ImageNet terms of access y CC-BY-4.0 (RFMiD) |
| Formato de pesos | safetensors (cabeza); codificador cargado desde `timm/vit_large_patch16_224.augreg_in21k_ft_in1k` |

## Arquitectura y entrenamiento

El modelo es una sonda lineal (`probe/1` de TysirAI) sobre el codificador `tysirai/ViT-L-IN21k@v1`, que corresponde a `timm/vit_large_patch16_224.augreg_in21k_ft_in1k` (ViT-Large/16 con aumentación y regularización *augreg*, preentrenado en ImageNet-21k y ajustado en ImageNet-1k, según el paper de Steiner et al., TMLR 2022). El codificador se mantiene congelado y proporciona la salida `enc:features`; sobre esas características se ajusta una regresión logística de scikit-learn con estandarización plegada en la cabeza.

El ajuste se realizó sobre las 1.920 filas del split oficial de entrenamiento de `tysirai/RFMiD-Cls@v1`, con regularización C = 0,01 seleccionada por AUROC sobre el split de validación (640 filas, AUROC 0,9405) entre los valores 1e-05, 0,0001, 0,001, 0,01, 0,1, 1 y 10. Semilla 0. El cálculo se ejecutó en una GPU NVIDIA L4 con CUDA 13.0, PyTorch 2.14.1+cu130 y Python 3.12.16. La receta de entrenamiento está publicada en el repositorio `tysirai/tysirai` (ruta `src/tysirai/packs/retina/recipes/vitl-in21k-rfmid-risk-v1.yaml`), aunque el autor indica que el ajuste no registró un commit que contenga su código. La tarea es de clasificación multiclase de riesgo en el marco `medical/classification/multiclass`, con salida binaria normal/anormal según las notas de la model card. No consta uso de RLHF ni DPO, al ser un modelo discriminativo de visión.

## Capacidades

- Clasificación de imágenes de retina en clases de riesgo (normal frente a anormal) con salidas `cls:logits`, `cls:probs` y `cls:label`.
- Extracción de características de imagen mediante el codificador ViT-Large (`enc:features`).
- Clasificación multiclase dentro del espacio de etiquetas de RFMiD según la tarea declarada.
- Inferencia por lotes: los tensores de salida tienen dimensión `(B, C)`.
- Soporte de tool calling / function calling: no aplica (modelo de visión, sin interfaz de texto).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no aplica.
- Capacidades especiales: verificación de integridad SHA-256 de los pesos externos del codificador; conjunto de fidelidad con tolerancias `atol` 0,01 y `rtol` 0 para `cls:logits`, y `atol` 0,001 para `cls:probs`.

## Casos de uso

- Tamizado de riesgo retiniano en investigación clínica: el modelo asigna probabilidad de anormalidad a cada imagen de fondo de ojo, lo que permite priorizar revisión manual en cohortes de estudio con un AUROC declarado de 0,970.
- Selección previa en pipelines de anotación: al ser una sonda lineal sobre un codificador congelado, se puede ejecutar como filtro barato para descartar imágenes normales antes de modelos más costosos o de la revisión de especialistas.
- Extracción de características para modelos secundarios: la salida `enc:features` permite entrenar clasificadores adicionales (por ejemplo, subtipos de patología) sin volver a pasar las imágenes por la red más de una vez.
- Validación de infraestructura de despliegue médico: el grafo `tysirai` con pesos externos verificados por SHA-256 sirve para probar reproducibilidad y trazabilidad de artefactos en entornos regulados de investigación.
- Reproducción de experimentos: la receta publicada (C, semilla, splits y hardware) permite replicar el ajuste en una GPU de 24 GB como la L4, útil para estudiar el efecto de la sonda lineal sobre representaciones ViT.
- Referencia en estudios comparativos de modelos de visión médica: las métricas sobre el split de test oficial de RFMiD (accuracy 0,922, balanced accuracy 0,904, macro F1 0,887) ofrecen una línea base documentada frente a otros clasificadores.
- Demostración integrada mediante el ejemplo publicado: el fragmento de código de la model card carga una imagen de retinopatía diabética y devuelve logits y etiqueta, adecuado para material docente sobre clasificación médica.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el split de test de `tysirai/RFMiD-Cls` (revisión v1) y promedio del tablero `retina/rfmid-risk@v1` (revisión 2026.1):

| Metrica | Valor | Verificado |
|---|---|---|
| AUROC | 96,98 | No |
| Accuracy | 92,19 | No |
| Balanced accuracy | 90,40 | No |
| F1 macro | 88,69 | No |

La model card detalla además el AUROC como 0,970 con intervalo del 95 % de 0,958 a 0,981, accuracy 0,922, balanced accuracy 0,904 y macro F1 0,887. En el split de validación, la selección de C entregó un AUROC de 0,9405.

No se han publicado resultados de benchmarks adicionales (por ejemplo, MMLU, HumanEval o GSM8K, que no aplican) ni comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- El repositorio no contiene los pesos del codificador (0.0 GB), por lo que el modelo necesita descargar `model.safetensors` de `timm/vit_large_patch16_224.augreg_in21k_ft_in1k`; el tamaño exacto de esos pesos no figura en la información disponible.
- VRAM estimada para inferencia: no disponible de forma explícita; el codificador ViT-Large/16 en precisión completa es del orden de varios GB, pero el dato no está documentado en la ficha del modelo, por lo que no se da una cifra. El entrenamiento se validó en una NVIDIA L4 (24 GB) con CUDA 13.0.
- GPU recomendadas: NVIDIA L4 confirmada en el entrenamiento; no se listan otras GPU en la información disponible.
- ¿Cabe en GPU de consumo? No disponible (no hay presupuesto de VRAM publicado).
- Opciones de despliegue: librería `tysirai` (carga vía `tysirai.load("hf://tysirai/ViT-L-IN21k-RFMiD-Risk@v1")`); al tratarse de un grafo sobre un ViT de `timm`, también sería posible reutilizar el codificador con PyTorch, aunque el modelo base no documenta despliegue con vLLM, llama.cpp, Ollama o TGI (son herramientas de modelos de lenguaje y no aplican a este modelo de visión).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tarea | Metricas en RFMiD | Licencia | Disponibilidad |
|---|---|---|---|---|
| tysirai/ViT-L-IN21k-RFMiD-Risk | Clasificación de riesgo retiniano | AUROC 96,98; acc 92,19; bal. acc 90,40; F1 macro 88,69 (declaradas, no verificadas) | Apache-2.0 | Hugging Face, vía librería `tysirai` |
| timm/vit_large_patch16_224.augreg_in21k_ft_in1k | Clasificación de imágenes naturales | No disponible | Apache-2.0 | Hugging Face / timm |
| tysirai/ViT-L-IN21k@v1 | Codificador base del modelo | No disponible | No disponible en la información proporcionada | Hugging Face |

No se dispone de comparativas con otros modelos entrenados específicamente en RFMiD en la información proporcionada; por tanto, la comparación de rendimiento con alternativas de la misma categoría se considera no disponible.

## Limitaciones y advertencias

- Uso exclusivamente de investigación: la model card indica "Research use only; not for diagnosis". No debe emplearse como dispositivo médico ni para decisión clínica.
- Los resultados de benchmarks están marcados como no verificados en el model-index; no han sido reproducidos independientemente.
- El ajuste se realizó sobre solo 1.920 imágenes de entrenamiento y 640 de validación; la variabilidad con cohortes externas no está documentada.
- Los pesos del codificador no se alojan en el repositorio: el modelo depende de la disponibilidad del commit `0930ab33` de `timm` y de la verificación SHA-256; si ese artefacto cambia, la carga falla.
- La cabeza es una regresión logística sobre características congeladas; no se especifica ni la composición de clases ni el equilibrio del split de test más allá de las métricas reportadas.
- Datos de entrenamiento sujetos a las condiciones de acceso de ImageNet y a la licencia CC-BY-4.0 de RFMiD; su reutilización puede requerir cumplir esas condiciones.
- No hay información sobre sesgos demográficos ni de adquisición (cámaras, poblaciones) ni sobre intervalos de confianza para métricas distintas del AUROC.
- La receta de ajuste no registró el commit del código que la ejecutó, lo que limita la reproducibilidad exacta.
- No aplica la advertencia de etiquetas think ni de contenido textual: el modelo no es un modelo de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/ViT-L-IN21k-RFMiD-Risk
- Codificador timm: https://huggingface.co/timm/vit_large_patch16_224.augreg_in21k_ft_in1k
- Pesos del codificador (commit): https://huggingface.co/timm/vit_large_patch16_224.augreg_in21k_ft_in1k/resolve/0930ab3308b84cb2ae091a4a80703c459412a4c7/model.safetensors
- Tablero de resultados: https://huggingface.co/datasets/tysirai/Retina-RFMiD-Risk-Leaderboard-results/tree/2026.1
- Receta de entrenamiento: https://github.com/tysirai/tysirai/blob/3597db0bee40d5711dae50bff8b0a9d1a791afef/src/tysirai/packs/retina/recipes/vitl-in21k-rfmid-risk-v1.yaml
- Ejemplos de código: https://github.com/tysirai/examples/blob/samples-v1/samples/README.md
- Imagen de ejemplo: https://raw.githubusercontent.com/tysirai/examples/samples-v1/samples/retina/diabetic-retinopathy.jpg
- Paper: Steiner et al., How to train your ViT? Data, Augmentation, and Regularization in Vision Transformers, TMLR 2022
- Código original: https://github.com/google-research/vision_transformer
