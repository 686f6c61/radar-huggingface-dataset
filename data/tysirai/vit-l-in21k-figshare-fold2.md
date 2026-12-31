# tysirai/ViT-L-IN21k-Figshare-fold2

## Resumen

`tysirai/ViT-L-IN21k-Figshare-fold2` es un modelo de clasificación de imágenes médicas publicado por TysirAI el 27 de diciembre de 2026. Se trata de una sonda lineal (linear probe) entrenada sobre el encoder congelado `timm/vit_large_patch16_224.augreg_in21k_ft_in1k`, un Vision Transformer de 24 bloques y parche de 16x16 preentrenado en ImageNet-21k y ajustado en ImageNet-1k. La tarea concreta es clasificación multiclase en tres categorías de tumor cerebral: meningioma, glioma y tumor pituitario.

El modelo forma parte de una validación cruzada de cinco particiones: esta es la correspondiente a `fold2`, entrenada con los splits fold1, fold3, fold4 y fold5 del conjunto `tysirai/Figshare-Brain-Tumor-Cls@v1` (2.385 filas). El encoder no se copia en el repositorio: la librería `tysirai` lo carga desde su repositorio original en un commit fijado y verifica su SHA-256. El repositorio solo aloja la cabeza lineal.

Su relevancia es metodológica: ilustra un patrón de publicación reproducible con pesos externos anclados por commit, receta de entrenamiento versionada en YAML, métricas de fidelidad numérica y una evaluación honesta limitada a la partición no vista. No obstante, la model card restringe explícitamente su uso a investigación y advierte de que no sirve para diagnóstico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-Large, patch 16, resolución 224) con cabeza de regresión logística lineal |
| Parametros totales | no disponible (no se declara el recuento; el encoder ViT-Large ronda los 304 M, dato no confirmado en la ficha) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen de 224x224 píxeles) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de imagen, sin texto) |
| Licencia | Apache-2.0 (código y pesos); datos de entrenamiento: términos de acceso de ImageNet y CC-BY-4.0 para Figshare |
| Formato de pesos | safetensors (cabeza lineal en el repo); el encoder se descarga de `timm/vit_large_patch16_224.augreg_in21k_ft_in1k` en el commit `0930ab3308b84cb2ae091a4a80703c459412a4c7` |

Interfaz declarada: entrada `images` (tipo `image`, tensor B x 3 x H x W); salidas `cls:logits` (B x C), `cls:probs` (opcional) y `cls:label` (int64, opcional). Conjunto de fidelidad `fidelity` con tolerancias: `cls:probs` atol 1e-4 / rtol 0; `cls:logits` atol 1e-3 / rtol 0; `cls:label` atol 0 / rtol 0.

## Arquitectura y entrenamiento

El backbone es `vit_large_patch16_224.augreg_in21k_ft_in1k`, descrito en el artículo de Steiner et al. *How to train your ViT? Data, Augmentation, and Regularization in Vision Transformers* (TMLR 2022) y distribuido por `timm` con licencia Apache-2.0. El encoder se carga congelado y se extraen características (`enc:features`); sobre ellas se ajusta una regresión logística multiclase de scikit-learn con estandarización plegada en la cabeza.

La cabeza se seleccionó con la receta `probe/1` (`src/tysirai/packs/brain/recipes/vitl-in21k-figshare-v1.yaml`). El hiperparámetro C se eligió entre {1e-5, 1e-4, 1e-3, 1e-2, 0.1, 1, 10} maximizando balanced accuracy sobre 247 filas (10 % de los pacientes de los splits fold1, fold3, fold4 y fold5, agrupando por paciente) con semilla 0; resultó C = 0,01, con balanced accuracy de 0,9206 en esa validación. Tras la selección, la cabeza se reentrenó con las 2.385 filas completas de los cuatro splits. El ajuste se ejecutó en una NVIDIA L4 con CUDA 13.0, PyTorch 2.14.1+cu130 y Python 3.12.16. La model card indica que el ajuste no registró un commit que contenga su código.

## Capacidades

- Clasificación multiclase de imágenes médicas en tres categorías de tumor cerebral: meningioma, glioma y tumor pituitario.
- Salida de logits, probabilidades por clase y etiqueta predicha.
- Extracción de características con el encoder ViT-Large `vit_large_patch16_224.augreg_in21k_ft_in1k`.
- Indiferencia a la resolución de entrada declarada en la interfaz (tensor B x 3 x H x W), aunque el encoder está preentrenado a 224x224.
- No soporta texto, tool calling, agentes ni capacidades multimodales más allá de la imagen.

## Casos de uso

- Investigación en clasificación de tumores cerebrales: sirve como línea base reproducible para comparar encoders congelados de dominio general (ViT preentrenado en ImageNet) frente a encoders específicos de imagen médica, usando la misma receta de sonda lineal.
- Validación metodológica de pipelines de clasificación médica: permite auditar cómo se separa por paciente la validación del hiperparámetro, un detalle habitual cuando hay varias imágenes por sujeto.
- Estudio de protocolos de validación cruzada: al publicarse las cinco particiones como modelos separados (este es `fold2`), se puede reproducir el flujo completo de entrenamiento fuera de la partición evaluada y detectar fugas de datos.
- Prototipado rápido de clasificadores de imagen con bajo coste de entrenamiento: como el encoder está congelado y solo se ajusta una regresión logística de 3 clases, reentrenar sobre un conjunto etiquetado nuevo requiere solo inferencia de características más un ajuste lineal, ejecutable en minutos en una GPU de gama media.
- Docencia y formación en evaluación de modelos médicos: el repositorio muestra buenas prácticas concretas (commit fijado, SHA-256 del encoder, tolerancias de fidelidad numérica, intervalos de confianza por remuestreo de cortes).
- Análisis de sesgos y de robustez en imágenes clínicas: los falsos positivos y la calibración de probabilidades en cada clase se pueden estudiar sobre un modelo cuyo entrenamiento está completamente documentado.

## Benchmarks y rendimiento

Métricas declaradas por el autor sobre la partición de test de `fold2` (protocolo `brain/figshare-fold2@v1`):

| Métrica | Valor |
|---|---|
| Balanced accuracy | 0,893 (intervalo del 95 %: 0,866 a 0,916) |
| Accuracy | 0,906 |
| Macro F1 | 0,898 |
| Balanced accuracy en la selección de C (247 filas, 10 % de los pacientes) | 0,9206 |

El intervalo del 95 % se obtiene remuestreando cortes (slices); la model card advierte de que remuestrear pacientes completos daría un intervalo más ancho. No se han publicado resultados de benchmarks comparativos (MMLU, HumanEval y similares no aplican a un clasificador de imagen) ni frente a otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio ocupa 0,0 GB porque solo contiene la cabeza lineal; hay que descargar el encoder ViT-Large aparte.
- GPU recomendadas: el autor entrenó en una NVIDIA L4. Para ViT-Large a 224x224 se recomienda una GPU con al menos 16 GB de VRAM en FP16, aunque este dato no se afirma en la ficha.
- GPU de consumo: la información no confirma que quepa en tarjetas consumer concretas; no disponible.
- Opciones de despliegue: la ruta documentada es la librería `tysirai` con `tysirai.load("hf://tysirai/ViT-L-IN21k-Figshare-fold2@v1")`; el encoder subyacente se puede servir con cualquier runtime compatible con `timm`/PyTorch (vLLM, TGI, llama.cpp y Ollama no aplican a un clasificador de imagen).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Licencia | Estado |
|---|---|---|---|---|
| `tysirai/ViT-L-IN21k-Figshare-fold2` | no disponible | imagen 224x224 | Apache-2.0 | disponible en HF (196 descargas, 0 likes) |
| `tysirai/ViT-L-IN21k-Figshare` (fold1) | no disponible | imagen 224x224 | Apache-2.0 | disponible; es la partición fold1 del mismo protocolo |
| `timm/vit_large_patch16_224.augreg_in21k_ft_in1k` | no disponible | imagen 224x224 | Apache-2.0 | disponible; backbone sin cabeza médica |
| Otros clasificadores de tumores cerebrales | no disponible | no disponible | no disponible | no disponible |

La comparación directa con otros clasificadores públicos de tumores cerebrales no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Uso exclusivamente de investigación: la model card indica explícitamente que no es para diagnóstico médico.
- No evaluar esta partición sobre otra: el modelo se entrenó con fold1, fold3, fold4 y fold5, por lo que puntuarlo en esas particiones produce resultados inflados.
- El intervalo de confianza del 89,3 % de balanced accuracy está calculado remuestreando cortes, no pacientes; la propia ficha avisa de que con remuestreo por paciente sería más ancho.
- El código de ajuste no está asociado a un commit concreto, lo que reduce la trazabilidad completa del entrenamiento.
- El encoder no se distribuye en este repositorio y se descarga en tiempo de ejecución desde `timm`; cualquier cambio de disponibilidad o de integridad de esos pesos afecta al modelo.
- La selección del hiperparámetro C se hizo con solo 247 filas, por lo que puede no ser óptima para otra distribución de datos.
- Sesgos conocidos y riesgo de alucinación: no disponibles en la información proporcionada; en un clasificador de imagen el riesgo relevante es de falsos positivos y negativos, no de alucinación textual.
- Idiomas soportados: no aplica; el modelo solo procesa imágenes.
- Restricciones de licencia: código y pesos bajo Apache-2.0, pero los datos de entrenamiento están sujetos a los términos de acceso de ImageNet y a CC-BY-4.0 de Figshare; conviene revisar esas condiciones antes de cualquier uso derivado.

## Enlaces

- Modelo en Hugging Face: <https://huggingface.co/tysirai/ViT-L-IN21k-Figshare-fold2>
- Encoder de origen: <https://huggingface.co/timm/vit_large_patch16_224.augreg_in21k_ft_in1k>
- Paper de referencia (Steiner et al., TMLR 2022): <https://arxiv.org/abs/2106.10270>
- Código original de ViT: <https://github.com/google-research/vision_transformer>
- Receta de entrenamiento: <https://github.com/tysirai/tysirai/blob/20add00e96d2bb6aa59a0245eaa68650f29c4f85/src/tysirai/packs/brain/recipes/vitl-in21k-figshare-v1.yaml>
- Ejemplo de uso: <https://github.com/tysirai/examples/blob/samples-v1/samples/brain/meningioma.jpg>
- Dataset de entrenamiento: <https://huggingface.co/tysirai/Figshare-Brain-Tumor-Cls>
- Modelo fold1: <https://huggingface.co/tysirai/ViT-L-IN21k-Figshare>
